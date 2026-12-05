"""Exercise 09 — paper results vs the backtest (Lessons 47–48, 64).

Run:  uv run python ex09_paper_vs_backtest.py [--journal PATH] [--synthetic]
Default journal: ../sheets/sample_trade_journal.csv (FICTIONAL sample).
Point --journal at your own CSV (same columns as sheets/trade_journal_template.csv).
Output: output/ex09_paper_stats.json
Mostly independent: the code computes the numbers; you write the interpretation.
"""

# %% Part A — Load the journal
import argparse
import json
from pathlib import Path

import numpy as np

from finlearn import journal
from finlearn.config import ACCOUNT_EQUITY, OUTPUT_DIR, SHEETS_DIR

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true", help="accepted for run_all.py; this script reads a CSV")
parser.add_argument("--journal", default=str(SHEETS_DIR / "sample_trade_journal.csv"))
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

path = Path(args.journal)
df = journal.load_journal(path)
is_sample = path.name == "sample_trade_journal.csv"
print(f"{len(df)} trades in {path.name}" + (" (FICTIONAL SAMPLE)" if is_sample else ""))

# %% Part B — Process statistics
adherence = journal.adherence_pct(df)
rstats = journal.r_stats(df)
slip = journal.slippage_bps(df)
equity = journal.paper_equity(df, ACCOUNT_EQUITY)
dd = journal.max_drawdown_pct(equity)
print(f"rule adherence: {adherence:.1f} %  (go-live default needs ≥ 90 %)")
print(f"closed trades: {rstats['n_closed']}  mean R {rstats['mean_r']:+.2f}  total R {rstats['total_r']:+.2f}")
print(f"average fill vs planned entry: {slip:+.1f} bps (negative = better than planned)")
print(f"realised-equity max drawdown: {dd:.2f} %")

# %% Part C — Where does the paper mean R sit in the backtest's distribution?
bt_file = OUTPUT_DIR / "ex08_validation.json"
if bt_file.exists():
    reference_r = np.array(json.loads(bt_file.read_text())["trade_r"])
    reference = "backtest trades from ex08"
else:
    reference_r = journal.closed_trades(df)["r_calc"].to_numpy()
    reference = "the journal's own trades (run ex08 first for a real comparison)"
n = max(rstats["n_closed"], 1)
dist = journal.bootstrap_mean_r(reference_r, n)
percentile = float((dist <= rstats["mean_r"]).mean() * 100)
lo, hi = np.percentile(dist, [5, 95])
print(f"reference: {reference}")
print(f"with {n} trades, 90 % of backtest-like averages fall in [{lo:+.2f}, {hi:+.2f}] R")
print(f"paper mean R {rstats['mean_r']:+.2f} sits at the {percentile:.0f}th percentile")
# Between roughly the 5th and 95th percentile = "consistent with the backtest". That does not prove an edge:
# with this few trades the range is wide. Outside it = investigate fills, rule breaches, or a changed market.

# %% Part D — Save
result = {
    "journal": str(path),
    "fictional_sample": is_sample,
    "n_trades": int(len(df)),
    "adherence_pct": adherence,
    **rstats,
    "avg_slippage_bps": slip,
    "realised_max_dd_pct": dd,
    "kill_switch_hit": bool(dd <= -10.0),
    "reference": reference,
    "bootstrap_90pct_range": [float(lo), float(hi)],
    "paper_mean_r_percentile": percentile,
}
(OUTPUT_DIR / "ex09_paper_stats.json").write_text(json.dumps(result, indent=2))
print("saved output/ex09_paper_stats.json")

# %% Self-check
if is_sample:
    # Hand-computed in tools/build_sheets.py: 10 of 12 trades followed the rules, 9 are closed.
    assert abs(adherence - 100 * 10 / 12) < 1e-9, adherence
    assert rstats["n_closed"] == 9
    assert abs(rstats["total_r"] - (96 / 58 - 66.5 / 60 + 52 / 45 + 1 - 1.85 - 48 / 44 - 48.5 / 43.5 + 30 / 43 - 47 / 40.5)) < 1e-9
    assert abs(dd - (4938 / 5125.5 - 1) * 100) < 1e-9
assert 0 <= percentile <= 100 and np.isfinite(adherence)
print("SELF-CHECK PASSED: ex09")
