"""Exercise 08 — Project 4: is the S1 backtest evidence or noise? (Lessons 36–41)

Run:  uv run python ex08_validation.py [--synthetic]
Output: output/ex08_validation.json, output/ex08_sensitivity.png, output/ex08_bootstrap_dd.png
Semi-guided: run it, then write the one-page "evidence or noise?" verdict (Lesson 41).
"""

# %% Part A — Load data and define the parameter grid
import argparse
import itertools
import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from finlearn import metrics
from finlearn.backtest import Costs, S1Params, run_s1, vector_sma_trend
from finlearn.config import IS_END, OUTPUT_DIR, RISK_PER_TRADE
from finlearn.data import market_data, synthetic_prices

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

prices, spy = market_data(args.synthetic)
LOOKBACKS, TOP_NS = [63, 126, 189, 252], [3, 5, 8]
GRID = list(itertools.product(LOOKBACKS, TOP_NS))
# Note: with 0.75 % risk per trade the 4 % heat cap allows at most 5 positions,
# so top_n = 8 behaves almost like top_n = 5. Spotting such interactions is part of validation.


def params_for(lookback: int, top_n: int) -> S1Params:
    return S1Params(lookback=lookback, top_n=top_n, max_positions=top_n, exit_rank=2 * top_n)


def grid_returns(prices, spy) -> dict[tuple[int, int], pd.Series]:
    """Daily returns of S1 for every grid point (each run uses only past data at each date)."""
    return {g: run_s1(prices, spy, params_for(*g), Costs())[0].pct_change().fillna(0.0) for g in GRID}


rets = grid_returns(prices, spy)
print(f"ran {len(GRID)} parameter sets")

# %% Part B — In-sample / out-of-sample split
is_mask = rets[GRID[0]].index <= IS_END
is_sharpe = {g: metrics.sharpe(r[is_mask]) for g, r in rets.items()}
oos_sharpe = {g: metrics.sharpe(r[~is_mask]) for g, r in rets.items()}
best = max(is_sharpe, key=is_sharpe.get)
default = (126, 5)
print(f"best in-sample {best}: IS Sharpe {is_sharpe[best]:.2f} → OOS Sharpe {oos_sharpe[best]:.2f}")
print(f"default {default}:      IS Sharpe {is_sharpe[default]:.2f} → OOS Sharpe {oos_sharpe[default]:.2f}")
# Question: how much did the best in-sample choice lose out of sample?

# %% Part C — Parameter sensitivity heatmap (in-sample Sharpe)
heat = pd.DataFrame(
    [[is_sharpe[(lb, n)] for n in TOP_NS] for lb in LOOKBACKS], index=LOOKBACKS, columns=TOP_NS
)
fig, ax = plt.subplots(figsize=(5, 4))
im = ax.imshow(heat.values, cmap="RdYlGn", aspect="auto")
ax.set_xticks(range(len(TOP_NS)), TOP_NS)
ax.set_yticks(range(len(LOOKBACKS)), LOOKBACKS)
ax.set_xlabel("top_n")
ax.set_ylabel("lookback (days)")
for i, j in itertools.product(range(len(LOOKBACKS)), range(len(TOP_NS))):
    ax.text(j, i, f"{heat.values[i, j]:.2f}", ha="center", va="center")
fig.colorbar(im, label="in-sample Sharpe")
ax.set_title("Sensitivity" + (" — SYNTHETIC" if args.synthetic else ""))
fig.savefig(OUTPUT_DIR / "ex08_sensitivity.png", dpi=120, bbox_inches="tight")
plt.close(fig)
print(heat.round(2))
# A robust idea shows a smooth plateau, not one bright cell surrounded by poor ones.

# %% Part D — Walk-forward: pick on 3 years, trade the next year, roll forward
index = rets[GRID[0]].index
years = sorted(set(index.year))
wf_parts, wf_log = [], []
for test_year in years[4:]:
    train = (index.year >= test_year - 3) & (index.year < test_year)
    test = index.year == test_year
    pick = max(GRID, key=lambda g: metrics.sharpe(rets[g][train]))
    wf_parts.append(rets[pick][test])
    wf_log.append({"test_year": int(test_year), "picked": list(pick), "test_sharpe": metrics.sharpe(rets[pick][test])})
wf = pd.concat(wf_parts)
wf_sharpe = metrics.sharpe(wf)
print(f"walk-forward Sharpe ({years[4]}–{years[-1]}): {wf_sharpe:.2f}")
print(pd.DataFrame(wf_log).to_string(index=False))

# %% Part E — Deflated Sharpe ratio: correcting for the number of trials
best_is = rets[best][is_mask]
sr_daily = {g: metrics.sharpe(r[is_mask], periods=1) for g, r in rets.items()}
var_sr = float(np.var(list(sr_daily.values()), ddof=1))
skew, kurt = float(stats.skew(best_is)), float(stats.kurtosis(best_is, fisher=False))
dsr = metrics.deflated_sharpe_ratio(sr_daily[best], len(best_is), skew, kurt, len(GRID), var_sr)
dsr_by_trials = {n: metrics.deflated_sharpe_ratio(sr_daily[best], len(best_is), skew, kurt, n, var_sr) for n in (2, 5, 12, 50, 200)}
print(f"DSR of the best in-sample set after {len(GRID)} trials: {dsr:.3f}")
print("DSR if you had tried more variants:", {k: round(v, 3) for k, v in dsr_by_trials.items()})
# DSR is a probability: below ~0.95 the result is not convincing at the 5 % level.

# %% Part F — Monte Carlo on trades: what drawdowns could the same trades produce?
_, trades = run_s1(prices, spy, S1Params(), Costs())
trade_r = trades["r_multiple"].to_numpy()
rng = np.random.default_rng(3)
samples = rng.choice(trade_r, size=(10_000, 100), replace=True)
eq = np.cumprod(1 + RISK_PER_TRADE * samples, axis=1)
eq = np.concatenate([np.ones((len(eq), 1)), eq], axis=1)
boot_dd = (eq / np.maximum.accumulate(eq, axis=1) - 1).min(axis=1)
dd_pct = {f"p{q}": float(np.percentile(boot_dd, 100 - q)) for q in (50, 90, 95, 99)}
print("bootstrapped max drawdown over 100 trades:", {k: f"{v:.1%}" for k, v in dd_pct.items()})
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(boot_dd * 100, bins=60)
ax.set_xlabel("max drawdown over 100 resampled trades (%)")
ax.set_title("Same trades, different order")
fig.savefig(OUTPUT_DIR / "ex08_bootstrap_dd.png", dpi=120, bbox_inches="tight")
plt.close(fig)

# %% Part G — Regimes: how does S1 do when SPY is above vs below its 200-day average?
default_ret = rets[default]
regime = (spy["Close"] > spy["Close"].rolling(200).mean()).reindex(default_ret.index)
regime_stats = {
    name: {"days": int(mask.sum()), "ann_return": float(default_ret[mask].mean() * 252), "sharpe": metrics.sharpe(default_ret[mask])}
    for name, mask in {"spy_above_sma200": regime, "spy_below_sma200": ~regime}.items()
}
print(regime_stats)

# %% Part H — Control experiment: searching through pure noise
# 100 trend rules, each on its own random-walk price series with zero drift: no rule has an edge.
N_NOISE = 100
noise = synthetic_prices(N_NOISE, len(spy), mu=0.0, sigma=0.20, seed=99, start=str(spy.index[0].date()))
noise_rets = {t: vector_sma_trend(df, n=200, cost_bps=10)["ret"] for t, df in noise.items()}
noise_is = {t: metrics.sharpe(r[r.index <= IS_END]) for t, r in noise_rets.items()}
noise_oos = {t: metrics.sharpe(r[r.index > IS_END]) for t, r in noise_rets.items()}
noise_best = max(noise_is, key=noise_is.get)
print(
    f"noise: best IS Sharpe of {N_NOISE} rules {noise_is[noise_best]:.2f}; same rule OOS {noise_oos[noise_best]:.2f};"
    f" mean OOS of all rules {np.mean(list(noise_oos.values())):.2f}"
)
print("The best of many tries looks good in-sample even when there is nothing to find.")

# %% Part I — Save
result = {
    "mode": "synthetic" if args.synthetic else "real",
    "is_end": IS_END,
    "best_is_params": {"lookback": best[0], "top_n": best[1]},
    "is_sharpe": {f"{lb}_{n}": v for (lb, n), v in is_sharpe.items()},
    "oos_sharpe": {f"{lb}_{n}": v for (lb, n), v in oos_sharpe.items()},
    "walk_forward_sharpe": wf_sharpe,
    "walk_forward_log": wf_log,
    "deflated_sharpe": dsr,
    "dsr_by_trials": {str(k): v for k, v in dsr_by_trials.items()},
    "bootstrap_max_dd_100_trades": dd_pct,
    "regimes": regime_stats,
    "noise_best_is_sharpe": noise_is[noise_best],
    "noise_mean_oos_sharpe": float(np.mean(list(noise_oos.values()))),
    "trade_r": [float(x) for x in trade_r],
}
(OUTPUT_DIR / "ex08_validation.json").write_text(json.dumps(result, indent=2))
print("saved output/ex08_validation.json")

# %% Self-check
dsr_values = list(dsr_by_trials.values())
assert all(a >= b for a, b in zip(dsr_values, dsr_values[1:])), "DSR must fall as the number of trials rises"
assert dsr_values[0] > dsr_values[-1]
assert len(trade_r) > 0 and np.isfinite(trade_r).all() and np.isfinite(wf_sharpe)
if args.synthetic:
    assert noise_is[noise_best] > np.mean(list(noise_oos.values())), "best-of-N on noise should beat its OOS average"
print("SELF-CHECK PASSED: ex08")
