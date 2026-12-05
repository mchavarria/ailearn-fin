"""Exercise 01 — check that your Python environment works (Lesson 6).

Run:  uv run python ex01_setup_check.py            (real data, needs internet)
      uv run python ex01_setup_check.py --synthetic (offline)
In VS Code, click "Run Cell" above each `# %%` line to run step by step.
"""

# %% Part A — Versions
import argparse
import importlib.metadata as md
import platform

import matplotlib.pyplot as plt

from finlearn.config import OUTPUT_DIR
from finlearn.data import market_data

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true", help="use generated prices instead of downloading")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

print("Python", platform.python_version())
for pkg in ["numpy", "pandas", "matplotlib", "scipy", "statsmodels", "yfinance", "openpyxl", "backtesting"]:
    print(f"  {pkg:12s} {md.version(pkg)}")

# %% Part B — Load SPY
# Real mode downloads daily SPY prices (adjusted for splits and dividends).
# Synthetic mode generates a random price path with known properties.
_, spy = market_data(args.synthetic, tickers=[])
print(spy.tail())
print(f"{len(spy)} daily bars from {spy.index[0].date()} to {spy.index[-1].date()}")

# %% Part C — Plot
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(spy.index, spy["Close"], lw=1)
ax.set_yscale("log")  # equal vertical distance = equal % change
ax.set_title("SPY close (log scale)" + (" — SYNTHETIC" if args.synthetic else ", adjusted"))
ax.grid(alpha=0.3)
out = OUTPUT_DIR / "ex01_spy.png"
fig.savefig(out, dpi=120, bbox_inches="tight")
plt.close(fig)
print("saved", out)

# %% Self-check
assert len(spy) > 1000, "expected many years of daily data"
assert spy["Close"].notna().all() and (spy["Close"] > 0).all()
assert out.exists()
print("SELF-CHECK PASSED: ex01")
