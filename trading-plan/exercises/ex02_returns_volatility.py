"""Exercise 02 — Project 1: return and volatility statistics of 10 stocks (Lessons 8–13).

Run:  uv run python ex02_returns_volatility.py [--synthetic]
Output: output/ex02_stats.csv, output/ex02_returns_hist.png
Guided: read each part, run it, then answer the question in the comment.
"""

# %% Part A — Load prices
import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.stattools import acf

from finlearn import metrics
from finlearn.config import OUTPUT_DIR
from finlearn.data import load_prices, synthetic_prices

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

TICKERS = ["AAPL", "MSFT", "NVDA", "JPM", "JNJ", "XOM", "PG", "HD", "CAT", "NEE"]
TRUE_SIGMA = 0.30  # synthetic mode only: the volatility we feed the generator
if args.synthetic:
    # 5 stocks with normal shocks and 5 with fat-tailed Student-t(4) shocks.
    prices = synthetic_prices(5, 2520, mu=0.07, sigma=TRUE_SIGMA, seed=1)
    prices |= synthetic_prices(5, 2520, mu=0.07, sigma=TRUE_SIGMA, seed=2, t_df=4, prefix="FAT")
else:
    prices = load_prices(TICKERS, start="2010-01-01")
close = pd.DataFrame({t: df["Close"] for t, df in prices.items()}).dropna()
print(close.tail(3))

# %% Part B — Simple vs log returns
# Simple returns compound by multiplying; log returns add up.
simple = close.pct_change().dropna()
logr = np.log(close).diff().dropna()
first = close.columns[0]
print(f"{first}: mean daily simple {simple[first].mean():.5f}, log {logr[first].mean():.5f}")
growth_from_simple = (1 + simple[first]).prod()
growth_from_log = np.exp(logr[first].sum())
print(f"Total growth: product of (1+r) = {growth_from_simple:.6f}, exp(sum of log r) = {growth_from_log:.6f}")
# Question: why is the mean log return always a bit below the mean simple return?

# %% Part C — Annualised volatility
vol = logr.std() * np.sqrt(252)
rolling_vol = logr.rolling(63).std() * np.sqrt(252)
print("Annualised volatility:\n", vol.round(3))
print("Range of 63-day rolling vol (min / max):")
print(pd.DataFrame({"min": rolling_vol.min(), "max": rolling_vol.max()}).round(3))
# Question: is volatility constant? (Real data: compare 2020 with 2017.)

# %% Part D — Distribution shape and fat tails
shape = pd.DataFrame(
    {
        "skew": logr.skew(),
        "excess_kurtosis": logr.kurt(),  # 0 for a normal distribution
        "jarque_bera_p": [stats.jarque_bera(logr[c]).pvalue for c in logr],
        "worst_day": logr.min(),
        "worst_day_in_sd": logr.min() / logr.std(),
    }
)
print(shape.round(3))
# A tiny Jarque-Bera p-value means "not normal". Real stocks: expect tiny p-values.

# %% Part E — Autocorrelation (is yesterday informative about today?)
rows = {}
for c in logr:
    ac = acf(logr[c], nlags=5, fft=True)[1:]
    lb_p = acorr_ljungbox(logr[c], lags=[5])["lb_pvalue"].iloc[0]
    rows[c] = list(ac) + [lb_p]
autocorr = pd.DataFrame(rows, index=[f"lag{k}" for k in range(1, 6)] + ["ljung_box_p"]).T
print(autocorr.round(3))
# Typical daily autocorrelations are close to zero: returns are hard to predict from returns.
# Now try squared returns: acf(logr[c]**2) — volatility clusters even when returns don't.

# %% Part F — Drawdowns
mdd = {c: metrics.max_drawdown(close[c]) for c in close}
print("Max drawdown:", {k: f"{v:.1%}" for k, v in mdd.items()})

# %% Part G — Expectancy and small samples
# A strategy that wins 40 % of the time can still have positive expectancy:
p_win, avg_win, avg_loss = 0.40, 2.0, 1.0  # in R
expectancy = p_win * avg_win - (1 - p_win) * avg_loss
print(f"Expectancy = {p_win}×{avg_win} − {1 - p_win}×{avg_loss} = {expectancy:+.2f} R per trade")
rng = np.random.default_rng(0)
for n in (10, 30, 100):
    sample_means = np.where(rng.random((5000, n)) < p_win, avg_win, -avg_loss).mean(axis=1)
    lo, hi = np.percentile(sample_means, [5, 95])
    print(f"  after {n:3d} trades, 90 % of observed averages lie in [{lo:+.2f}, {hi:+.2f}] R")
# With 10 trades the observed average often has the wrong sign. That is why paper results prove little.

# %% Part H — Save results
table = pd.DataFrame({"ann_vol": vol, "max_drawdown": pd.Series(mdd)}).join(shape).join(autocorr)
out_csv = OUTPUT_DIR / "ex02_stats.csv"
table.round(5).to_csv(out_csv)
fig, ax = plt.subplots(figsize=(8, 4))
z = (logr[first] - logr[first].mean()) / logr[first].std()
ax.hist(z, bins=100, density=True, alpha=0.6, label=f"{first} daily log returns (standardised)")
grid = np.linspace(-6, 6, 400)
ax.plot(grid, stats.norm.pdf(grid), label="normal distribution")
ax.set_yscale("log")
ax.set_ylim(1e-4, 1)
ax.legend()
out_png = OUTPUT_DIR / "ex02_returns_hist.png"
fig.savefig(out_png, dpi=120, bbox_inches="tight")
plt.close(fig)
print("saved", out_csv, "and", out_png)

# %% Self-check
assert table.shape[0] == 10 and not table.isna().any().any(), "10 tickers with no missing statistics"
if args.synthetic:
    rel_err = (vol - TRUE_SIGMA).abs() / TRUE_SIGMA
    assert (rel_err < 0.10).all(), f"estimated vol should be within 10 % of {TRUE_SIGMA}: {vol.round(3).to_dict()}"
    for c in close:
        exact = np.log(close[c].iloc[-1] / close[c].iloc[0])
        assert abs(logr[c].sum() - exact) < 1e-9, "log returns must add up to the total log return"
print("SELF-CHECK PASSED: ex02")
