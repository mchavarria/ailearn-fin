"""Exercise 04 — Project 2: risk of ruin and drawdowns by simulation (Lessons 19–20).

Run:  uv run python ex04_risk_of_ruin.py [--synthetic]
Output: output/ex04_risk_of_ruin.csv, output/ex04_risk_of_ruin.png
This exercise uses simulated trade outcomes only, so --synthetic changes nothing.
"""

# %% Part A — A trade-outcome model in R
import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from finlearn.config import OUTPUT_DIR

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

# A modest system: 45 % winners averaging +1.8R, losers −1R → expectancy +0.26R.
P_WIN, WIN_R, LOSS_R = 0.45, 1.8, -1.0
N_TRADES, N_PATHS, DD_LIMIT = 100, 20_000, 0.30
rng = np.random.default_rng(42)
outcomes = np.where(rng.random((N_PATHS, N_TRADES)) < P_WIN, WIN_R, LOSS_R)  # same draws for every risk level
print(f"Expectancy: {P_WIN * WIN_R + (1 - P_WIN) * LOSS_R:+.2f} R per trade")


# %% Part B — Fixed-fractional equity paths and their drawdowns
def max_drawdowns(risk: float) -> np.ndarray:
    """Max drawdown per path when each trade risks `risk` of current equity."""
    equity = np.cumprod(1 + risk * outcomes, axis=1)
    equity = np.concatenate([np.ones((N_PATHS, 1)), equity], axis=1)
    return (equity / np.maximum.accumulate(equity, axis=1) - 1).min(axis=1)


risk_levels = np.round(np.arange(0.005, 0.0501, 0.005), 4)
rows = []
for risk in risk_levels:
    dd = max_drawdowns(risk)
    rows.append({"risk_per_trade": risk, "p_dd_ge_30pct": float((dd <= -DD_LIMIT).mean()), "median_max_dd": float(np.median(dd))})
table = pd.DataFrame(rows)
print(table.to_string(index=False, formatters={"risk_per_trade": "{:.1%}".format, "median_max_dd": "{:.1%}".format}))
# Question: S1 risks 0.75 % per trade. What does the table say about 3 % or 5 %?

# %% Part C — Plot
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(table["risk_per_trade"] * 100, table["p_dd_ge_30pct"] * 100, marker="o")
ax.set_xlabel("risk per trade (% of equity)")
ax.set_ylabel(f"P(max drawdown ≥ {DD_LIMIT:.0%}) over {N_TRADES} trades (%)")
ax.set_title("Same edge, different bet size")
ax.grid(alpha=0.3)
fig.savefig(OUTPUT_DIR / "ex04_risk_of_ruin.png", dpi=120, bbox_inches="tight")
plt.close(fig)
table.to_csv(OUTPUT_DIR / "ex04_risk_of_ruin.csv", index=False)


# %% Part D — Check against the gambler's-ruin formula
# Fixed-size bets of 1 unit, win +1 with probability p, lose 1 otherwise.
# Start with k units; stop at 0 (ruin) or at N units (target).
# P(ruin) = ((q/p)^k − (q/p)^N) / (1 − (q/p)^N),  q = 1 − p   (p ≠ 0.5)
def ruin_closed_form(p: float, k: int, n: int) -> float:
    if p == 0.5:
        return 1 - k / n
    x = (1 - p) / p
    return (x**k - x**n) / (1 - x**n)


def ruin_simulated(p: float, k: int, n: int, paths: int = 20_000, max_steps: int = 20_000) -> float:
    sim = np.random.default_rng(1)
    pos = np.full(paths, k)
    alive = np.ones(paths, dtype=bool)
    for _ in range(max_steps):
        if not alive.any():
            break
        step = np.where(sim.random(alive.sum()) < p, 1, -1)
        pos[alive] += step
        alive &= (pos > 0) & (pos < n)
    return float((pos <= 0).mean())


# Example: risk 3 % of the starting $5,000 per trade (fixed $150), ruin = losing 30 % (k = 10 bets),
# target = +30 % (N = 20). Coin flip with a small edge: p = 0.53.
p, k, n = 0.53, 10, 20
closed, simulated = ruin_closed_form(p, k, n), ruin_simulated(p, k, n)
print(f"P(lose 30 % before gaining 30 %): formula {closed:.4f}, simulation {simulated:.4f}")

# %% Self-check
probs = table["p_dd_ge_30pct"].to_numpy()
assert np.all(np.diff(probs) >= -0.005), "probability of a deep drawdown should not fall as risk rises"
assert probs[-1] > probs[0]
assert abs(closed - simulated) < 0.02, "simulation should match the closed form"
print("SELF-CHECK PASSED: ex04")
