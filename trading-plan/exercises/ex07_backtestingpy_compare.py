"""Exercise 07 — vectorised vs event-driven backtest of one rule (Lesson 32).

Rule: hold SPY while its close is above the 200-day average, otherwise cash.
We test it twice: with our own vectorised pandas code and with the
event-driven library backtesting.py. Same rule, same costs → results should match.
Run:  uv run python ex07_backtestingpy_compare.py [--synthetic]
Output: output/ex07_compare.json, output/ex07_compare.png
"""

# %% Part A — Load SPY
import argparse
import json
import warnings

import matplotlib.pyplot as plt
import pandas as pd
from backtesting import Backtest, Strategy

from finlearn.backtest import vector_sma_trend
from finlearn.config import OUTPUT_DIR
from finlearn.data import market_data

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

_, spy = market_data(args.synthetic, tickers=[])
COST_BPS = 10

# %% Part B — Vectorised version (whole columns at once)
vec = vector_sma_trend(spy, n=200, cost_bps=COST_BPS)
# backtesting.py closes any open trade one bar before the data ends (finalize_trades),
# so both engines are compared up to the second-to-last bar.
vec_total = float(vec["equity"].iloc[-2] - 1)
print(f"vectorised: total return {vec_total:.2%}, days invested {vec['position'].mean():.0%}")


# %% Part C — Event-driven version with backtesting.py (one bar at a time)
class SmaTrend(Strategy):
    n = 200

    def init(self):
        self.sma = self.I(lambda c: pd.Series(c).rolling(self.n).mean().to_numpy(), self.data.Close)

    def next(self):
        above = self.data.Close[-1] > self.sma[-1]
        if above and not self.position:
            self.buy()
        elif not above and self.position:
            self.position.close()


def run_bt(trade_on_close: bool) -> pd.Series:
    # Large cash so whole-share rounding does not distort the comparison.
    bt = Backtest(
        spy, SmaTrend, cash=1e9, commission=COST_BPS / 1e4, trade_on_close=trade_on_close, finalize_trades=True
    )
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return bt.run()


# trade_on_close=True fills at the signal bar's close, like the vectorised version.
stats_close = run_bt(trade_on_close=True)
# Default (False) fills at the next bar's open: closer to what you can actually do.
stats_open = run_bt(trade_on_close=False)


def total_to_penultimate(stats: pd.Series) -> float:
    eq = stats["_equity_curve"]["Equity"]
    return float(eq.iloc[-2] / eq.iloc[0] - 1)


bt_close_total = total_to_penultimate(stats_close)
bt_open_total = total_to_penultimate(stats_open)
print(f"backtesting.py, fill at close:     {bt_close_total:.2%} ({stats_close['# Trades']} trades)")
print(f"backtesting.py, fill at next open: {bt_open_total:.2%}")
# Question: which assumption matches S1's rules (signal at close, order for the next open)?

# %% Part D — Compare and save
diff_pp = abs(vec_total - bt_close_total) * 100
result = {
    "vectorised_total_return": vec_total,
    "backtestingpy_close_fill_total_return": bt_close_total,
    "backtestingpy_next_open_total_return": bt_open_total,
    "difference_pp_close_fill": diff_pp,
    "mode": "synthetic" if args.synthetic else "real",
}
(OUTPUT_DIR / "ex07_compare.json").write_text(json.dumps(result, indent=2))
eq_bt = stats_close["_equity_curve"]["Equity"]
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(vec.index, vec["equity"], label="vectorised")
ax.plot(eq_bt.index, eq_bt / eq_bt.iloc[0], label="backtesting.py (fill at close)", ls="--")
ax.set_yscale("log")
ax.legend()
ax.set_title("SMA200 trend rule on SPY" + (" — SYNTHETIC" if args.synthetic else ""))
fig.savefig(OUTPUT_DIR / "ex07_compare.png", dpi=120, bbox_inches="tight")
plt.close(fig)
print(f"difference: {diff_pp:.2f} percentage points; saved output/ex07_compare.json")

# %% Self-check
assert vec["equity"].notna().all()
if args.synthetic:
    assert diff_pp < 2.0, f"engines disagree by {diff_pp:.2f} pp"
print("SELF-CHECK PASSED: ex07")
