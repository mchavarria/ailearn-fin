"""Exercise 12 — Project 5: assemble the final report (Lessons 64, 69).

Run after ex06, ex08 and ex09:  uv run python ex12_final_report.py [--synthetic]
Output: output/final_report.md
The script fills in what it can compute. Everything else says LEARNER TO COMPLETE.
"""

# %% Part A — Load earlier results
import argparse
import json
from datetime import date

from finlearn.config import KILL_SWITCH_DD, OUTPUT_DIR

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true", help="accepted for run_all.py; reads earlier outputs")
args, _ = parser.parse_known_args()

needed = ["ex06_metrics.json", "ex08_validation.json", "ex09_paper_stats.json"]
missing = [f for f in needed if not (OUTPUT_DIR / f).exists()]
if missing:
    raise SystemExit(f"Run these exercises first: {missing}")
bt = json.loads((OUTPUT_DIR / "ex06_metrics.json").read_text())
val = json.loads((OUTPUT_DIR / "ex08_validation.json").read_text())
paper = json.loads((OUTPUT_DIR / "ex09_paper_stats.json").read_text())

# %% Part B — Automatic go-live items (defaults from 10_go_live_checklist.md)
TODO = "LEARNER TO COMPLETE"
auto = {
    "≥ 20 closed paper trades": paper["n_closed"] >= 20,
    "rule adherence ≥ 90 %": paper["adherence_pct"] >= 90,
    f"kill-switch (−{KILL_SWITCH_DD:.0%} from peak) not hit": not paper["kill_switch_hit"],
}
manual = [
    "≥ 90 % of exercises done and final exam ≥ 24/30",
    "written trading plan v1 exists (universe, entries, exits, sizing, limits, review cadence)",
    "per-trade risk ≤ 0.75 %, heat ≤ 4 %, kill-switch −10 % written into the plan",
    "backtest includes costs, OOS and walk-forward; limitations stated",
    "paper results broadly consistent with the backtest, or differences understood",
    "I can state my expected worst-case drawdown and could lose the whole stake",
    "broker, fees, regulation (PRIIPs, settlement) and German tax researched with Tier 1 sources",
    "micro-live plan written: €1,250, 0.5 % risk, max 3 positions, pause −10 %, stop −20 %",
]
all_auto_pass = all(auto.values())
verdict = "not yet" if not all_auto_pass else TODO + " (computable items pass; now complete the rest honestly)"

# %% Part C — Write the report
def pct(x: float) -> str:
    return f"{x:.1%}"


lines = [
    f"# Final report — generated {date.today().isoformat()}",
    "",
    "> Education only, not financial advice. Backtest and paper results describe the past under stated assumptions; they are not predictions.",
    "",
    f"Data mode: **{bt['mode']}**" + (" (synthetic prices: numbers are a pipeline test, not evidence)" if bt["mode"] == "synthetic" else ""),
    "",
    "## 1. Backtest (ex06, with costs)",
    "",
    "| Metric | S1 | SPY buy & hold |",
    "|---|---|---|",
    f"| Period | {bt['start']} → {bt['end']} | same |",
    f"| Total return | {pct(bt['total_return'])} | {pct(bt['spy_buy_hold_total_return'])} |",
    f"| CAGR | {pct(bt['cagr'])} | — |",
    f"| Max drawdown | {pct(bt['max_drawdown'])} | {pct(bt['spy_buy_hold_max_drawdown'])} |",
    f"| Sharpe | {bt['sharpe']:.2f} | — |",
    f"| Trades / win rate / expectancy | {bt['n_trades']} / {pct(bt['win_rate'])} / {bt['expectancy_r']:+.2f} R | — |",
    "",
    "## 2. Validation (ex08)",
    "",
    f"- Best in-sample parameters: lookback {val['best_is_params']['lookback']}, top_n {val['best_is_params']['top_n']}",
    f"- Walk-forward Sharpe: {val['walk_forward_sharpe']:.2f}",
    f"- Deflated Sharpe ratio (12 trials): {val['deflated_sharpe']:.3f} (below 0.95 = not convincing)",
    f"- Bootstrapped max drawdown over 100 trades, 95th percentile: {pct(val['bootstrap_max_dd_100_trades']['p95'])}",
    "",
    "## 3. Paper trading (ex09)",
    "",
    f"- Journal: `{paper['journal']}`" + (" — FICTIONAL SAMPLE, replace with your own journal" if paper["fictional_sample"] else ""),
    f"- Closed trades: {paper['n_closed']}; mean R {paper['mean_r']:+.2f}; adherence {paper['adherence_pct']:.1f} %",
    f"- Average fill vs plan: {paper['avg_slippage_bps']:+.1f} bps; realised max drawdown {paper['realised_max_dd_pct']:.2f} %",
    f"- Paper mean R percentile within the backtest bootstrap: {paper['paper_mean_r_percentile']:.0f}",
    "",
    "## 4. Go-live checklist",
    "",
    *[f"- [{'x' if ok else ' '}] {item} — {'PASS' if ok else 'FAIL'} (computed)" for item, ok in auto.items()],
    *[f"- [ ] {item} — {TODO}" for item in manual],
    "",
    f"**Outcome:** {verdict}",
    "",
    "## 5. What I learned and what I will do next",
    "",
    TODO,
    "",
]
out = OUTPUT_DIR / "final_report.md"
out.write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines[:12]))
print("…\nsaved", out)

# %% Self-check
text = out.read_text(encoding="utf-8")
assert "## 4. Go-live checklist" in text and TODO in text
if paper["fictional_sample"]:
    assert paper["n_closed"] < 20 and "**Outcome:** not yet" in text, "the sample journal must yield 'not yet'"
print("SELF-CHECK PASSED: ex12")
