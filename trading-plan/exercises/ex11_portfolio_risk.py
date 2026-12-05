"""Exercise 11 — portfolio risk report (Lessons 57–62).

Run:  uv run python ex11_portfolio_risk.py [--journal PATH] [--synthetic]
Output: output/ex11_portfolio_risk.json, output/ex11_correlation.png
Independent: use the numbers to update your written risk rules (Lesson 62).
"""

# %% Part A — Load data and current holdings
import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from finlearn import journal, metrics
from finlearn.backtest import Costs, S1Params, run_s1
from finlearn.config import ACCOUNT_EQUITY, OUTPUT_DIR, SHEETS_DIR
from finlearn.data import load_universe, market_data

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
parser.add_argument("--journal", default=str(SHEETS_DIR / "sample_trade_journal.csv"))
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

prices, spy = market_data(args.synthetic)
universe = load_universe()
book = journal.load_journal(Path(args.journal))
open_pos = book[book["exit_date"].isna()]
print(f"open positions in the journal: {open_pos['ticker'].tolist()}")

# %% Part B — Correlation: recent (60 days) vs longer (1 year)
close = pd.DataFrame({t: df["Close"] for t, df in prices.items()}).reindex(spy.index)
rets = close.pct_change(fill_method=None)
corr_60 = rets.iloc[-60:].corr()
corr_1y = rets.iloc[-252:].corr()


def avg_pairwise(c: pd.DataFrame) -> float:
    vals = c.to_numpy()
    return float(vals[~np.eye(len(c), dtype=bool)].mean())


print(f"average pairwise correlation: 60-day {avg_pairwise(corr_60):.2f}, 1-year {avg_pairwise(corr_1y):.2f}")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
for ax, (title, c) in zip(axes, [("60-day", corr_60), ("1-year", corr_1y)]):
    im = ax.imshow(c.values, vmin=-1, vmax=1, cmap="RdBu_r")
    ax.set_title(f"{title} correlation" + (" — SYNTHETIC" if args.synthetic else ""))
    ax.set_xticks([])
    ax.set_yticks([])
fig.colorbar(im, ax=axes, shrink=0.8)
fig.savefig(OUTPUT_DIR / "ex11_correlation.png", dpi=120, bbox_inches="tight")
plt.close(fig)
# Question: in a sell-off, correlations tend to rise. What does that do to "5 different stocks"?

# %% Part C — Sector exposure of open positions (valued at fill price)
pos = open_pos.merge(universe, on="ticker", how="left").fillna({"sector": "Unknown"})
pos["value"] = pos["shares"] * pos["fill_price"]
sector = (pos.groupby("sector")["value"].sum() / ACCOUNT_EQUITY).sort_values(ascending=False)
print("sector exposure (% of equity):")
print((sector * 100).round(1).to_string())
print(f"cash: {100 - sector.sum() * 100:.1f} %")

# %% Part D — Stress windows for SPY and the S1 backtest
equity, _ = run_s1(prices, spy, S1Params(), Costs())
spy_eq = spy["Close"]
WINDOWS = {
    "2008 crisis": ("2008-09-01", "2008-11-30"),
    "2020 COVID crash": ("2020-02-19", "2020-03-23"),
    "2022 bear market": ("2022-01-03", "2022-10-12"),
}
stress = {}
for name, (a, b) in WINDOWS.items():
    row = {}
    for label, series in [("spy", spy_eq), ("s1", equity)]:
        w = series.loc[a:b]
        row[f"{label}_return"] = float(w.iloc[-1] / w.iloc[0] - 1) if len(w) > 1 else float("nan")
        row[f"{label}_max_dd"] = metrics.max_drawdown(w) if len(w) > 1 else float("nan")
    stress[name] = row
print(pd.DataFrame(stress).T.map(lambda v: f"{v:.1%}").to_string())
if args.synthetic:
    print("(synthetic data: the dates are labels only; no real crisis is in this data)")

# %% Part E — Save
result = {
    "mode": "synthetic" if args.synthetic else "real",
    "avg_pairwise_corr_60d": avg_pairwise(corr_60),
    "avg_pairwise_corr_1y": avg_pairwise(corr_1y),
    "sector_exposure": sector.to_dict(),
    "stress": stress,
}
(OUTPUT_DIR / "ex11_portfolio_risk.json").write_text(json.dumps(result, indent=2))
print("saved output/ex11_portfolio_risk.json and ex11_correlation.png")

# %% Self-check
for c in (corr_60, corr_1y):
    assert np.allclose(c.values, c.values.T, equal_nan=True), "correlation matrix must be symmetric"
    assert np.allclose(np.diag(c.values), 1.0), "diagonal must be 1"
assert all(np.isfinite(v) for row in stress.values() for v in row.values()), "stress windows must have data"
print("SELF-CHECK PASSED: ex11")
