"""Strategy S1 backtest (daily, event-driven) and a vectorised single-asset rule.

S1 in one paragraph (full rules: 07_paper_trading_protocol.md):
every 20 trading days, if SPY closes above its 200-day average, rank the
universe by the 126-day return that skips the last 5 days and target the top
5. Each entry is a DAY limit order at signal close × 1.005; the initial stop is
entry − 2.5 × ATR(20); size = min(0.75 % of equity / stop distance, 20 % of
equity / price) whole shares. Exit when the stop is hit, when a name drops out
of the top 10 at a rebalance, or after 30 trading days. Max 5 positions,
portfolio heat ≤ 4 %, kill-switch at −10 % from the equity peak.

No look-ahead, by construction: every decision uses data up to the close of
day t and is executed at the open of day t+1. Exercises 05 and 06 check this
by truncating the data and confirming that nothing before the cut changes.

Known simplifications (state them whenever you show results):
- No earnings data, so the earnings rule of S1 is not simulated.
- Stops are checked on the close and filled at the next open (gaps included),
  not intraday.
- In the backtest, the kill-switch pauses new entries for `kill_pause_days`
  and then resets the peak, standing in for "stop and review".
- Prices are dividend-adjusted closes from free data; the universe is
  today's large caps (survivorship bias).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import pandas as pd

from . import config
from .sizing import atr


@dataclass(frozen=True)
class S1Params:
    lookback: int = 126
    skip: int = 5
    top_n: int = 5
    exit_rank: int = 10
    rebalance_every: int = 20
    atr_n: int = 20
    atr_mult: float = 2.5
    limit_buffer: float = 0.005
    max_hold: int = 30
    risk_per_trade: float = config.RISK_PER_TRADE
    max_position_pct: float = config.MAX_POSITION_PCT
    max_positions: int = config.MAX_POSITIONS
    max_heat: float = config.MAX_HEAT
    kill_switch_dd: float = config.KILL_SWITCH_DD
    kill_pause_days: int = 20
    regime_sma: int = 200
    min_bars: int = 252
    initial_equity: float = config.ACCOUNT_EQUITY


@dataclass(frozen=True)
class Costs:
    commission: float = config.COMMISSION_PER_ORDER
    slippage_bps: float = config.SLIPPAGE_BPS

    def scaled(self, factor: float) -> Costs:
        return Costs(self.commission * factor, self.slippage_bps * factor)


TRADE_COLUMNS = [
    "ticker",
    "signal_date",
    "entry_date",
    "limit_price",
    "entry_price",
    "shares",
    "initial_stop",
    "exit_signal_date",
    "exit_date",
    "exit_price",
    "exit_reason",
    "fees",
    "pnl",
    "r_multiple",
    "hold_days",
]


def _panel(prices: dict[str, pd.DataFrame], index: pd.DatetimeIndex, field: str) -> np.ndarray:
    return np.column_stack([prices[t][field].reindex(index).to_numpy(dtype=float) for t in prices])


def run_s1(
    prices: dict[str, pd.DataFrame],
    spy: pd.DataFrame,
    params: S1Params = S1Params(),
    costs: Costs = Costs(),
) -> tuple[pd.Series, pd.DataFrame]:
    """Simulate S1. Returns (daily mark-to-market equity, closed trades)."""
    tickers = list(prices)
    index = pd.DatetimeIndex(spy.index)
    n_days, n = len(index), len(tickers)
    open_ = _panel(prices, index, "Open")
    low = _panel(prices, index, "Low")
    close = _panel(prices, index, "Close")
    atr_m = np.column_stack(
        [atr(prices[t].reindex(index), params.atr_n).to_numpy(dtype=float) for t in tickers]
    ) if n else np.empty((n_days, 0))
    bars = np.cumsum(~np.isnan(close), axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        lagged = np.roll(close, params.skip, axis=0)
        base = np.roll(close, params.skip + params.lookback, axis=0)
        score = lagged / base - 1
    score[: params.skip + params.lookback] = np.nan
    spy_close = spy["Close"].to_numpy(dtype=float)
    spy_sma = spy["Close"].rolling(params.regime_sma).mean().to_numpy(dtype=float)
    regime_on = spy_close > spy_sma  # NaN SMA → False

    slip = costs.slippage_bps / 1e4
    cash = params.initial_equity
    positions: dict[int, dict] = {}  # column → position
    pending_entries: list[dict] = []
    pending_exits: dict[int, tuple[str, int]] = {}  # column → (reason, signal day)
    trades: list[dict] = []
    equity = np.empty(n_days)
    peak = params.initial_equity
    paused_until = -1
    last_close = np.full(n, np.nan)

    for t in range(n_days):
        # 1) Execute yesterday's decisions at today's open.
        for j, (reason, sig_t) in list(pending_exits.items()):
            px = open_[t, j]
            if math.isnan(px):
                continue  # no bar today; try again tomorrow
            pos = positions.pop(j)
            del pending_exits[j]
            fill = px * (1 - slip)
            proceeds = pos["shares"] * fill - costs.commission
            cash += proceeds
            fees = pos["fees"] + costs.commission
            pnl = pos["shares"] * (fill - pos["entry_price"]) - fees
            risk = pos["shares"] * (pos["entry_price"] - pos["initial_stop"])
            trades.append(
                {
                    "ticker": tickers[j],
                    "signal_date": index[pos["signal_t"]],
                    "entry_date": index[pos["entry_t"]],
                    "limit_price": pos["limit"],
                    "entry_price": pos["entry_price"],
                    "shares": pos["shares"],
                    "initial_stop": pos["initial_stop"],
                    "exit_signal_date": index[sig_t],
                    "exit_date": index[t],
                    "exit_price": fill,
                    "exit_reason": reason,
                    "fees": fees,
                    "pnl": pnl,
                    "r_multiple": pnl / risk if risk > 0 else float("nan"),
                    "hold_days": t - pos["entry_t"],
                }
            )
        for order in pending_entries:
            j = order["col"]
            px, lo = open_[t, j], low[t, j]
            if math.isnan(px):
                continue
            if px <= order["limit"]:
                fill = min(px * (1 + slip), order["limit"])
            elif lo <= order["limit"]:
                fill = order["limit"]  # price traded down to the limit during the day
            else:
                continue  # unfilled DAY order → skip
            cost = order["shares"] * fill + costs.commission
            if cost > cash:
                continue  # never borrow: no margin in this plan
            cash -= cost
            positions[j] = {
                "shares": order["shares"],
                "entry_price": fill,
                "initial_stop": fill - order["stop_dist"],
                "limit": order["limit"],
                "signal_t": order["signal_t"],
                "entry_t": t,
                "fees": costs.commission,
            }
        pending_entries = []

        # 2) Mark to market at today's close.
        valid = ~np.isnan(close[t])
        last_close[valid] = close[t, valid]
        equity[t] = cash + sum(p["shares"] * last_close[j] for j, p in positions.items())
        if equity[t] > peak:
            peak = equity[t]
        if equity[t] <= peak * (1 - params.kill_switch_dd) and t > paused_until:
            paused_until = t + params.kill_pause_days
            peak = equity[t]  # "review done": measure the next drawdown from here

        # 3) Decide at today's close; orders go out for tomorrow's open.
        if t == n_days - 1:
            break
        for j, pos in positions.items():
            if j in pending_exits:
                continue
            c = close[t, j]
            if not math.isnan(c) and c <= pos["initial_stop"]:
                pending_exits[j] = ("stop", t)
            elif t - pos["entry_t"] >= params.max_hold:
                pending_exits[j] = ("time", t)

        is_rebalance = t >= params.min_bars and (t - params.min_bars) % params.rebalance_every == 0
        if not is_rebalance:
            continue
        eligible = (bars[t] >= params.min_bars) & ~np.isnan(score[t]) & ~np.isnan(atr_m[t]) & valid
        order_idx = [j for j in np.argsort(-np.where(eligible, score[t], -np.inf)) if eligible[j]]
        rank = {j: r for r, j in enumerate(order_idx)}
        for j in positions:
            if j not in pending_exits and rank.get(j, n) >= params.exit_rank:
                pending_exits[j] = ("rank", t)

        if not regime_on[t] or t <= paused_until or params.top_n == 0:
            continue
        staying = [j for j in positions if j not in pending_exits]
        slots = params.max_positions - len(staying)
        heat = sum(positions[j]["shares"] * (positions[j]["entry_price"] - positions[j]["initial_stop"]) for j in staying)
        for j in order_idx[: params.top_n]:
            if slots <= 0:
                break
            if j in positions:
                continue
            limit = close[t, j] * (1 + params.limit_buffer)
            stop_dist = params.atr_mult * atr_m[t, j]
            if stop_dist <= 0:
                continue
            shares = min(
                math.floor(params.risk_per_trade * equity[t] / stop_dist),
                math.floor(params.max_position_pct * equity[t] / limit),
            )
            if shares < 1 or heat + shares * stop_dist > params.max_heat * equity[t]:
                continue
            pending_entries.append({"col": j, "limit": limit, "stop_dist": stop_dist, "shares": shares, "signal_t": t})
            heat += shares * stop_dist
            slots -= 1

    trades_df = pd.DataFrame(trades, columns=TRADE_COLUMNS)
    return pd.Series(equity, index=index, name="equity"), trades_df


def vector_sma_trend(df: pd.DataFrame, n: int = 200, cost_bps: float = config.SLIPPAGE_BPS) -> pd.DataFrame:
    """Vectorised single-asset trend rule: hold while close > SMA(n), else cash.

    The signal at the close of day t sets the position held from close t to
    close t+1 (hence the shift). Every change of position costs `cost_bps`.
    Returns a frame with columns position, ret (strategy daily return), equity.
    """
    close = df["Close"]
    signal = (close > close.rolling(n).mean()).astype(float)
    position = signal.shift(1).fillna(0.0)
    asset_ret = close.pct_change().fillna(0.0)
    turnover = position.diff().abs().fillna(position.abs())
    ret = position * asset_ret - turnover * cost_bps / 1e4
    return pd.DataFrame({"position": position, "ret": ret, "equity": (1 + ret).cumprod()})
