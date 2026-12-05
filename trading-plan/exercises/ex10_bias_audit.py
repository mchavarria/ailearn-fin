"""Exercise 10 — bias self-audit from your journal (Lessons 50–55).

Run:  uv run python ex10_bias_audit.py [--journal PATH] [--synthetic]
Default journal: ../sheets/sample_trade_journal.csv (FICTIONAL sample).
Output: output/ex10_bias_audit.json
Independent: the numbers are prompts, not verdicts. Write your audit in your own words.
"""

# %% Part A — Load the journal
import argparse
import json
from pathlib import Path

from finlearn import journal
from finlearn.config import OUTPUT_DIR, SHEETS_DIR

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true", help="accepted for run_all.py; this script reads a CSV")
parser.add_argument("--journal", default=str(SHEETS_DIR / "sample_trade_journal.csv"))
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

path = Path(args.journal)
df = journal.load_journal(path)
is_sample = path.name == "sample_trade_journal.csv"

# %% Part B — Disposition effect: do you hold losers longer than winners?
disp = journal.disposition(df)
print(
    f"median hold: winners {disp['median_hold_winners']} days (n={disp['n_winners']}), "
    f"losers {disp['median_hold_losers']} days (n={disp['n_losers']})"
)
# S1's stops cut losers early, so rule-following should make losers *shorter*.
# A loser held long usually means a stop was ignored. Check the breach notes.

# %% Part C — Which emotions come with rule breaches?
by_entry = journal.breaches_by(df, "emotion_entry")
by_exit = journal.breaches_by(df, "emotion_exit")
print("breaches by emotion at entry:", by_entry)
print("breaches by emotion at exit: ", by_exit)
for _, row in df[df["rule_followed"] == "no"].iterrows():
    print(f"  {row['trade_id']} {row['ticker']}: {row['rule_breach_note']}")

# %% Part D — Behaviour after wins vs after losses
after = journal.after_outcome(df)
print("trades grouped by the previous closed trade:", after)
# Questions: do you trade more, or break more rules, after a loss (revenge) or after a win (overconfidence)?

# %% Part E — Save
result = {"journal": str(path), "fictional_sample": is_sample, "disposition": disp,
          "breaches_by_emotion_entry": by_entry, "breaches_by_emotion_exit": by_exit, "after_outcome": after}
(OUTPUT_DIR / "ex10_bias_audit.json").write_text(json.dumps(result, indent=2))
print("saved output/ex10_bias_audit.json")

# %% Self-check
if is_sample:
    # Hand-computed in tools/build_sheets.py
    assert disp["median_hold_winners"] == 30.5 and disp["median_hold_losers"] == 7.0
    assert by_entry == {"calm": 1, "excited": 1}
    assert after == {
        "none": {"trades": 5, "breaches": 1},
        "after_win": {"trades": 4, "breaches": 1},
        "after_loss": {"trades": 3, "breaches": 0},
    }
assert sum(v["trades"] for v in after.values()) == len(df)
print("SELF-CHECK PASSED: ex10")
