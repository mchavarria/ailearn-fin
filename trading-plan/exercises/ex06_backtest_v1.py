"""Exercise 06 — Project 3: first full backtest of S1 with costs (Lessons 29–31, 33–34).

Run:  uv run python ex06_backtest_v1.py [--synthetic]
Output: output/ex06_metrics.json, output/ex06_trades.csv, output/ex06_equity.png
A backtest describes the past under stated assumptions; it is not a forecast.
"""

# %% Part A — Load data
import argparse
import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from finlearn import metrics
from finlearn.backtest import Costs, S1Params, run_s1
from finlearn.config import ACCOUNT_EQUITY, OUTPUT_DIR
from finlearn.data import market_data

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

prices, spy = market_data(args.synthetic)
print(f"{len(prices)} stocks, {spy.index[0].date()} → {spy.index[-1].date()}")

# %% Part B — Run S1 with costs
params, costs = S1Params(), Costs()
equity, trades = run_s1(prices, spy, params, costs)
print(f"Costs: ${costs.commission:.2f} per order + {costs.slippage_bps:g} bps slippage per fill")
print(trades.tail(5)[["ticker", "entry_date", "entry_price", "exit_date", "exit_price", "exit_reason", "r_multiple"]])

# %% Part C — Metrics
summary = metrics.summary(equity, trades)
spy_equity = spy["Close"] / spy["Close"].iloc[0] * ACCOUNT_EQUITY
summary["spy_buy_hold_total_return"] = float(spy_equity.iloc[-1] / spy_equity.iloc[0] - 1)
summary["spy_buy_hold_max_drawdown"] = metrics.max_drawdown(spy_equity)
summary["exit_reasons"] = trades["exit_reason"].value_counts().to_dict()
summary["total_fees"] = float(trades["fees"].sum())
summary["mode"] = "synthetic" if args.synthetic else "real"
for k, v in summary.items():
    print(f"  {k:28s} {v:.4f}" if isinstance(v, float) else f"  {k:28s} {v}")
print(
    "Limitations: survivorship-biased universe, adjusted free data, no earnings rule, "
    "stops checked on closes, no market impact. Treat these numbers as a description, not a prediction."
)

# %% Part D — Plots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
ax1.plot(equity.index, equity, label="S1 (with costs)")
ax1.plot(spy_equity.index, spy_equity, label="SPY buy & hold", alpha=0.7)
ax1.set_yscale("log")
ax1.legend()
ax1.set_title("S1 backtest" + (" — SYNTHETIC DATA" if args.synthetic else " — free adjusted data, survivorship-biased universe"))
ax2.fill_between(equity.index, metrics.drawdown_series(equity) * 100, 0, alpha=0.5)
ax2.set_ylabel("drawdown %")
fig.savefig(OUTPUT_DIR / "ex06_equity.png", dpi=120, bbox_inches="tight")
plt.close(fig)

# %% Part E — Save
trades.to_csv(OUTPUT_DIR / "ex06_trades.csv", index=False)
equity.to_csv(OUTPUT_DIR / "ex06_equity.csv")
(OUTPUT_DIR / "ex06_metrics.json").write_text(json.dumps(summary, indent=2, default=str))
print("saved output/ex06_metrics.json, ex06_trades.csv, ex06_equity.csv, ex06_equity.png")

# %% Part F — Sanity tests every backtest should pass
# 1) No look-ahead: rerun with all data after a cut-off removed; nothing before the cut may change.
cut = spy.index[int(len(spy) * 0.6)]
eq_cut, _ = run_s1({t: df.loc[:cut] for t, df in prices.items()}, spy.loc[:cut], params, costs)
lookahead_gap = float((eq_cut - equity.loc[:cut]).abs().max())
print(f"max equity difference before {cut.date()} with future removed: {lookahead_gap}")
# 2) Costs matter: doubling them must lower the final equity.
eq_2x, _ = run_s1(prices, spy, params, costs.scaled(2))
print(f"final equity: costs ×1 {equity.iloc[-1]:,.0f}, costs ×2 {eq_2x.iloc[-1]:,.0f}")
# 3) No signals → no trades → flat equity.
eq_none, trades_none = run_s1(prices, spy, S1Params(top_n=0), costs)

# %% Self-check
assert lookahead_gap == 0.0, "future data changed past results: look-ahead bias"
assert eq_2x.iloc[-1] < equity.iloc[-1], "higher costs must reduce final equity"
assert len(trades_none) == 0 and np.allclose(eq_none, ACCOUNT_EQUITY), "no signals must mean flat equity"
assert len(trades) > 0 and equity.notna().all() and not trades["r_multiple"].isna().any()
print("SELF-CHECK PASSED: ex06")
