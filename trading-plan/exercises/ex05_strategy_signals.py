"""Exercise 05 — signals for four strategy families + today's S1 candidates (Lessons 22–27, 44).

Run:  uv run python ex05_strategy_signals.py [--synthetic]
Output: output/ex05_signal_counts.csv, output/ex05_candidates.csv
Semi-guided: the signal code is given; your job is the one-page spec per family (Lesson 27).
"""

# %% Part A — Load data
import argparse

import numpy as np
import pandas as pd

from finlearn.config import ACCOUNT_EQUITY, MAX_POSITION_PCT, OUTPUT_DIR, RISK_PER_TRADE
from finlearn.data import market_data
from finlearn.sizing import atr

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

prices, spy = market_data(args.synthetic)
print(f"{len(prices)} stocks, {len(spy)} days, last date {spy.index[-1].date()}")


# %% Part B — Signal definitions (all use data up to and including day t only)
def rsi(close: pd.Series, n: int = 2) -> pd.Series:
    """Wilder-style RSI with exponential smoothing (alpha = 1/n)."""
    delta = close.diff()
    up = delta.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    down = (-delta.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / down)


def signals(prices: dict[str, pd.DataFrame], spy: pd.DataFrame) -> dict[str, pd.DataFrame]:
    close = pd.DataFrame({t: df["Close"] for t, df in prices.items()}).reindex(spy.index)
    high = pd.DataFrame({t: df["High"] for t, df in prices.items()}).reindex(spy.index)
    sma200 = close.rolling(200).mean()
    momentum = close.shift(5) / close.shift(5 + 126) - 1  # 6-month return, skipping the last week
    rsi2 = close.apply(rsi)
    return {
        # 1) Cross-sectional momentum: rank 1 = strongest 126-day return (skip 5 days)
        "momentum_rank": momentum.rank(axis=1, ascending=False),
        # 2) Time-series trend filter: price above its 200-day average
        "trend_filter": (close > sma200).astype(float).where(sma200.notna()),
        # 3) Pullback in an uptrend: above SMA200 and 2-day RSI below 10
        "pullback": ((close > sma200) & (rsi2 < 10)).astype(float).where(sma200.notna()),
        # 4) Breakout: close above the highest high of the previous 55 days
        "breakout": (close > high.shift(1).rolling(55).max()).astype(float).where(high.shift(1).rolling(55).count() == 55),
        # Regime filter used by S1
        "spy_regime": pd.DataFrame({"SPY": (spy["Close"] > spy["Close"].rolling(200).mean()).astype(float)}),
    }


sig = signals(prices, spy)
last = spy.index[-1]
counts = pd.Series(
    {
        "stocks above SMA200": int(sig["trend_filter"].loc[last].sum()),
        "pullback setups today": int(sig["pullback"].loc[last].sum()),
        "55-day breakouts today": int(sig["breakout"].loc[last].sum()),
        "SPY regime on (1 = yes)": int(sig["spy_regime"].loc[last, "SPY"]),
    }
)
print(counts.to_string())
# Question: how often does each family fire per year? Try sig["pullback"].sum().sum() / years.

# %% Part C — Today's S1 candidates with entry limit, ATR stop and size for $5,000
rank_today = sig["momentum_rank"].loc[last].dropna().sort_values()
top5 = rank_today.head(5).index
rows = []
for t in top5:
    df = prices[t]
    close_t = float(df["Close"].loc[last])
    a = float(atr(df, 20).loc[last])
    limit = close_t * 1.005
    stop = limit - 2.5 * a
    shares = min(int(ACCOUNT_EQUITY * RISK_PER_TRADE // (2.5 * a)), int(ACCOUNT_EQUITY * MAX_POSITION_PCT // limit))
    rows.append(
        {
            "signal_date": last.date(),
            "ticker": t,
            "rank": int(rank_today[t]),
            "close": round(close_t, 2),
            "entry_limit": round(limit, 2),
            "atr20": round(a, 2),
            "initial_stop_if_filled_at_limit": round(stop, 2),
            "shares": shares,
            "risk_usd": round(shares * 2.5 * a, 2),
            "regime_on": bool(sig["spy_regime"].loc[last, "SPY"]),
        }
    )
candidates = pd.DataFrame(rows)
print(candidates.to_string(index=False))
too_small = candidates.loc[candidates["shares"] == 0, "ticker"].tolist()
if too_small:
    print(f"0 shares for {too_small}: one share would risk more than 0.75 % of $5,000 or exceed 20 %. S1 skips them.")
print("Before ordering: check earnings dates (no entry within 5 trading days) — see Lesson 45.")
print("This list is a mechanical screen for paper trading, not a recommendation.")

# %% Part D — Save
counts.to_csv(OUTPUT_DIR / "ex05_signal_counts.csv", header=["value"])
candidates.to_csv(OUTPUT_DIR / "ex05_candidates.csv", index=False)
print("saved output/ex05_candidates.csv")

# %% Part E — Look-ahead test: cutting off the future must not change the past
cut = spy.index[len(spy) // 2]
sig_cut = signals({t: df.loc[:cut] for t, df in prices.items()}, spy.loc[:cut])
for name in sig:
    a, b = sig[name].loc[: cut - pd.Timedelta(days=1)], sig_cut[name].loc[: cut - pd.Timedelta(days=1)]
    pd.testing.assert_frame_equal(a, b, check_freq=False, obj=name)
print(f"Signals before {cut.date()} are identical with and without later data: no look-ahead.")

# %% Self-check
assert len(candidates) == 5 and not candidates.drop(columns="regime_on").isna().any().any()
assert (candidates["risk_usd"] <= ACCOUNT_EQUITY * RISK_PER_TRADE + 1e-9).all()
assert set(sig["trend_filter"].stack().dropna().unique()) <= {0.0, 1.0}
print("SELF-CHECK PASSED: ex05")
