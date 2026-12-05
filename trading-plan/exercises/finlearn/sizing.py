"""Position sizing: fixed-fractional (R-based), ATR-based, Kelly, portfolio heat."""

from __future__ import annotations

import math
from collections.abc import Iterable

import pandas as pd


def fixed_fractional_shares(equity: float, risk_pct: float, entry: float, stop: float) -> int:
    """Whole shares so that hitting the stop loses about `risk_pct` of equity.

    shares = floor(equity × risk_pct / (entry − stop)). Long positions only.
    Example: 5000 × 1 % / (50 − 47.5) = 50 / 2.5 = 20 shares.
    """
    if stop >= entry:
        raise ValueError("for a long position the stop must be below the entry")
    return math.floor(equity * risk_pct / (entry - stop))


def atr(df: pd.DataFrame, n: int = 20) -> pd.Series:
    """Average True Range: simple n-day mean of the true range.

    True range = max(high − low, |high − previous close|, |low − previous close|),
    so overnight gaps count as range. (Wilder's original uses a smoothed mean;
    the simple mean is easier to check by hand and differs only slightly.)
    """
    prev_close = df["Close"].shift(1)
    tr = pd.concat(
        [df["High"] - df["Low"], (df["High"] - prev_close).abs(), (df["Low"] - prev_close).abs()], axis=1
    ).max(axis=1)
    return tr.rolling(n).mean()


def atr_shares(equity: float, risk_pct: float, entry: float, atr_value: float, mult: float) -> int:
    """Fixed-fractional sizing with the stop placed `mult` × ATR below entry."""
    return fixed_fractional_shares(equity, risk_pct, entry, entry - mult * atr_value)


def kelly_fraction(p: float, b: float) -> float:
    """Kelly bet fraction for win probability p and win/loss payoff ratio b.

    f* = p − (1 − p) / b. Example: p = 0.55, b = 1 → 0.10 (10 % of capital).
    Real edges are uncertain, so practitioners bet a fraction (e.g. half) of f*.
    """
    return p - (1 - p) / b


def portfolio_heat(positions: Iterable[dict], equity: float) -> float:
    """Total open initial risk as a fraction of equity.

    Each position is a dict with `shares`, `entry` and `stop`; its risk is
    shares × (entry − stop): what you lose if every stop is hit at once
    (gaps can make it worse).
    """
    return sum(p["shares"] * max(p["entry"] - p["stop"], 0.0) for p in positions) / equity
