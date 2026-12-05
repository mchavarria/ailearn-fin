"""Return, risk and performance statistics used throughout the exercises.

Conventions: daily data, 252 trading days per year, risk-free rate = 0.
Drawdowns are reported as negative fractions (-0.25 = 25 % below the peak).
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats

PERIODS = 252
EULER_GAMMA = 0.5772156649015329


def simple_returns(prices: pd.Series) -> pd.Series:
    """r_t = P_t / P_{t-1} - 1."""
    return prices.pct_change().dropna()


def log_returns(prices: pd.Series) -> pd.Series:
    """r_t = ln(P_t / P_{t-1}); log returns add up over time."""
    return np.log(prices).diff().dropna()


def annualised_vol(returns: pd.Series, periods: int = PERIODS) -> float:
    return float(returns.std(ddof=1) * math.sqrt(periods))


def drawdown_series(equity: pd.Series) -> pd.Series:
    """Fraction below the running peak at each date (0 at new highs)."""
    return equity / equity.cummax() - 1


def max_drawdown(equity: pd.Series) -> float:
    return float(drawdown_series(equity).min())


def cagr(equity: pd.Series, periods: int = PERIODS) -> float:
    years = (len(equity) - 1) / periods
    if years <= 0 or equity.iloc[0] <= 0:
        return float("nan")
    return float((equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1)


def sharpe(returns: pd.Series, periods: int = PERIODS) -> float:
    sd = returns.std(ddof=1)
    return float(returns.mean() / sd * math.sqrt(periods)) if sd > 0 else 0.0


def sortino(returns: pd.Series, periods: int = PERIODS) -> float:
    downside = math.sqrt(float((np.minimum(returns, 0) ** 2).mean()))
    return float(returns.mean() / downside * math.sqrt(periods)) if downside > 0 else float("nan")


def calmar(equity: pd.Series, periods: int = PERIODS) -> float:
    mdd = max_drawdown(equity)
    return cagr(equity, periods) / abs(mdd) if mdd < 0 else float("nan")


def win_rate(r_multiples: pd.Series) -> float:
    return float((r_multiples > 0).mean()) if len(r_multiples) else float("nan")


def payoff_ratio(r_multiples: pd.Series) -> float:
    """Average win divided by the size of the average loss."""
    wins, losses = r_multiples[r_multiples > 0], r_multiples[r_multiples <= 0]
    if wins.empty or losses.empty or losses.mean() == 0:
        return float("nan")
    return float(wins.mean() / abs(losses.mean()))


def expectancy_r(r_multiples: pd.Series) -> float:
    """Average R per trade = win_rate × avg_win − loss_rate × |avg_loss|."""
    return float(r_multiples.mean()) if len(r_multiples) else float("nan")


def probabilistic_sharpe_ratio(sr: float, sr_benchmark: float, n_obs: int, skew: float, kurtosis: float) -> float:
    """Probability that the true (per-period) Sharpe exceeds `sr_benchmark`.

    sr and sr_benchmark are *per-period* (not annualised) Sharpe ratios.
    kurtosis is the ordinary (Pearson) kurtosis: 3 for a normal distribution.
    Formula from Bailey & López de Prado (2012/2014).
    """
    denom = math.sqrt(max(1 - skew * sr + (kurtosis - 1) / 4 * sr**2, 1e-12))
    return float(stats.norm.cdf((sr - sr_benchmark) * math.sqrt(n_obs - 1) / denom))


def expected_max_sharpe(n_trials: int, var_trial_sr: float) -> float:
    """SR0: the Sharpe you would expect from the best of `n_trials` skill-less trials."""
    if n_trials < 2:
        return 0.0
    z1 = stats.norm.ppf(1 - 1 / n_trials)
    z2 = stats.norm.ppf(1 - 1 / (n_trials * math.e))
    return math.sqrt(var_trial_sr) * ((1 - EULER_GAMMA) * z1 + EULER_GAMMA * z2)


def deflated_sharpe_ratio(
    sr: float, n_obs: int, skew: float, kurtosis: float, n_trials: int, var_trial_sr: float
) -> float:
    """Deflated Sharpe ratio (Bailey & López de Prado, 2014).

    PSR evaluated against SR0, the expected maximum Sharpe of `n_trials`
    independent strategies with zero true Sharpe. More trials → higher SR0 →
    lower DSR: searching harder makes the same backtest less convincing.
    All Sharpe inputs are per-period, not annualised.
    """
    sr0 = expected_max_sharpe(n_trials, var_trial_sr)
    return probabilistic_sharpe_ratio(sr, sr0, n_obs, skew, kurtosis)


def summary(equity: pd.Series, trades: pd.DataFrame | None = None) -> dict[str, float]:
    """Headline metrics for an equity curve (and its trades, if given)."""
    rets = simple_returns(equity)
    out = {
        "start": str(equity.index[0].date()),
        "end": str(equity.index[-1].date()),
        "final_equity": float(equity.iloc[-1]),
        "total_return": float(equity.iloc[-1] / equity.iloc[0] - 1),
        "cagr": cagr(equity),
        "annual_vol": annualised_vol(rets),
        "sharpe": sharpe(rets),
        "sortino": sortino(rets),
        "max_drawdown": max_drawdown(equity),
        "calmar": calmar(equity),
    }
    if trades is not None:
        r = trades["r_multiple"] if len(trades) else pd.Series(dtype=float)
        out |= {
            "n_trades": int(len(trades)),
            "win_rate": win_rate(r),
            "payoff_ratio": payoff_ratio(r),
            "expectancy_r": expectancy_r(r),
            "avg_hold_days": float(trades["hold_days"].mean()) if len(trades) else float("nan"),
        }
    return out
