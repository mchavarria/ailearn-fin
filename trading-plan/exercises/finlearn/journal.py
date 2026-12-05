"""Reading the trade journal and computing process statistics.

Column meanings are documented in 08_trade_journal_template.md. Conventions:
- planned_risk = shares × (fill_price − initial_stop), in USD: the loss if the
  initial stop fills exactly at its price.
- r_multiple = (shares × (exit_price − fill_price) − fees) / planned_risk.
- rule_followed is "yes" or "no" for the whole trade (entry, sizing, exit).
- Hold days are calendar days from entry_date to exit_date.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

COLUMNS = [
    "trade_id",
    "strategy",
    "ticker",
    "setup",
    "signal_date",
    "entry_date",
    "planned_entry",
    "fill_price",
    "shares",
    "initial_stop",
    "planned_risk",
    "exit_rule",
    "exit_date",
    "exit_price",
    "exit_reason",
    "fees",
    "r_multiple",
    "rule_followed",
    "rule_breach_note",
    "emotion_entry",
    "emotion_exit",
    "earnings_in_hold",
    "notes",
    "data_note",
]
DATE_COLUMNS = ["signal_date", "entry_date", "exit_date"]
NUMBER_COLUMNS = ["planned_entry", "fill_price", "shares", "initial_stop", "planned_risk", "exit_price", "fees", "r_multiple"]


def load_journal(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"journal is missing columns: {missing}")
    for c in DATE_COLUMNS:
        df[c] = pd.to_datetime(df[c].replace("", None), errors="coerce")
    for c in NUMBER_COLUMNS:
        df[c] = pd.to_numeric(df[c].replace("", None), errors="coerce")
    df["rule_followed"] = df["rule_followed"].str.strip().str.lower()
    return df


def closed_trades(df: pd.DataFrame) -> pd.DataFrame:
    out = df[df["exit_date"].notna()].copy()
    out["pnl"] = out["shares"] * (out["exit_price"] - out["fill_price"]) - out["fees"]
    out["r_calc"] = out["pnl"] / out["planned_risk"]
    out["hold_days"] = (out["exit_date"] - out["entry_date"]).dt.days
    return out


def adherence_pct(df: pd.DataFrame) -> float:
    """Share of logged trades (open and closed) where every rule was followed."""
    return float((df["rule_followed"] == "yes").mean() * 100) if len(df) else float("nan")


def r_stats(df: pd.DataFrame) -> dict[str, float]:
    r = closed_trades(df)["r_calc"]
    return {
        "n_closed": int(len(r)),
        "mean_r": float(r.mean()) if len(r) else float("nan"),
        "median_r": float(r.median()) if len(r) else float("nan"),
        "total_r": float(r.sum()),
        "win_rate": float((r > 0).mean()) if len(r) else float("nan"),
    }


def slippage_bps(df: pd.DataFrame) -> float:
    """Average fill vs planned entry in basis points (negative = better than planned)."""
    filled = df[df["fill_price"].notna() & df["planned_entry"].notna()]
    return float(((filled["fill_price"] / filled["planned_entry"] - 1) * 1e4).mean())


def disposition(df: pd.DataFrame) -> dict[str, float]:
    """Median hold (calendar days) of winners vs losers.

    Losers held much longer than winners is the classic disposition-effect
    pattern (Odean 1998): selling winners too early, riding losers.
    """
    c = closed_trades(df)
    wins, losses = c[c["pnl"] > 0], c[c["pnl"] <= 0]
    return {
        "median_hold_winners": float(wins["hold_days"].median()) if len(wins) else float("nan"),
        "median_hold_losers": float(losses["hold_days"].median()) if len(losses) else float("nan"),
        "n_winners": int(len(wins)),
        "n_losers": int(len(losses)),
    }


def breaches_by(df: pd.DataFrame, column: str) -> dict[str, int]:
    """Number of rule breaches per value of an emotion (or other) tag."""
    breaches = df[df["rule_followed"] == "no"]
    return {str(k): int(v) for k, v in breaches[column].value_counts().sort_index().items()}


def after_outcome(df: pd.DataFrame) -> dict[str, dict[str, int]]:
    """Group trades by the result of the most recent trade closed before their entry.

    Labels: "after_win", "after_loss", "none" (no earlier closed trade).
    Useful for spotting revenge trading or overconfidence after a streak.
    """
    c = closed_trades(df)
    out: dict[str, dict[str, int]] = {}
    for _, row in df.sort_values("entry_date").iterrows():
        earlier = c[c["exit_date"] < row["entry_date"]]
        if earlier.empty:
            label = "none"
        else:
            last = earlier.sort_values("exit_date", kind="stable").iloc[-1]
            label = "after_win" if last["pnl"] > 0 else "after_loss"
        bucket = out.setdefault(label, {"trades": 0, "breaches": 0})
        bucket["trades"] += 1
        bucket["breaches"] += int(row["rule_followed"] == "no")
    return out


def paper_equity(df: pd.DataFrame, start_equity: float) -> pd.Series:
    """Equity after each closed trade (realised P&L only, ordered by exit date)."""
    c = closed_trades(df).sort_values("exit_date", kind="stable")
    eq = start_equity + c["pnl"].cumsum()
    return pd.concat([pd.Series([start_equity]), eq.reset_index(drop=True)], ignore_index=True)


def max_drawdown_pct(equity: pd.Series) -> float:
    return float((equity / equity.cummax() - 1).min() * 100) if len(equity) else 0.0


def bootstrap_mean_r(r: np.ndarray, n_trades: int, n_samples: int = 10_000, seed: int = 7) -> np.ndarray:
    """Distribution of the average R over `n_trades` trades drawn (with replacement) from `r`."""
    rng = np.random.default_rng(seed)
    return rng.choice(r, size=(n_samples, n_trades), replace=True).mean(axis=1)
