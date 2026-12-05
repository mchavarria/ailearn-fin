"""Generate the teaching figures in ../images/ from synthetic data only (seed 42).

Run from trading-plan/exercises:  uv run python tools/make_figures.py
No market data is used, so there is no data-licence question.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
IMAGES = Path(__file__).resolve().parents[2] / "images"
ACCENT, GRAY = "#2357c6", "#777777"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "font.size": 10})


def save(fig, name: str) -> None:
    fig.savefig(IMAGES / name, dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("wrote", IMAGES / name)


def fat_tails(rng: np.random.Generator) -> None:
    df = 3
    sample = rng.standard_t(df, 200_000) * np.sqrt((df - 2) / df)  # unit variance
    x = np.linspace(-8, 8, 600)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(sample, bins=300, density=True, color=ACCENT, alpha=0.35, label="fat-tailed returns (Student-t, 3 df)")
    ax.plot(x, stats.norm.pdf(x), color=GRAY, lw=2, label="normal distribution, same variance")
    ax.set_yscale("log")
    ax.set_ylim(1e-5, 1)
    ax.set_xlim(-8, 8)
    ax.set_xlabel("daily return in standard deviations")
    ax.set_ylabel("density (log scale)")
    ax.set_title("Fat tails: extreme days are far more common than the normal curve says")
    ax.legend(loc="upper right")
    save(fig, "fat-tails-vs-normal.png")


def drawdown_recovery() -> None:
    dd = np.linspace(0.01, 0.8, 200)
    gain = 1 / (1 - dd) - 1
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(dd * 100, gain * 100, color=ACCENT, lw=2)
    for d in (0.1, 0.2, 0.3, 0.5):
        g = 1 / (1 - d) - 1
        ax.plot(d * 100, g * 100, "o", color=GRAY)
        ax.annotate(f"−{d:.0%} needs +{g:.0%}", (d * 100, g * 100), xytext=(6, -12), textcoords="offset points")
    ax.set_xlabel("drawdown (%)")
    ax.set_ylabel("gain needed to get back to the peak (%)")
    ax.set_title("Losses and the gain needed to recover them are not symmetric")
    ax.grid(alpha=0.3)
    save(fig, "drawdown-recovery.png")


def kelly_curve() -> None:
    p, b = 0.55, 1.0
    f = np.linspace(0, 0.3, 400)
    g = p * np.log1p(b * f) + (1 - p) * np.log1p(-f)
    f_star = p - (1 - p) / b
    g_max = p * np.log1p(b * f_star) + (1 - p) * np.log1p(-f_star)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(f * 100, g * 100, color=ACCENT, lw=2)
    ax.axhline(0, color=GRAY, lw=0.8)
    for frac, label in [(f_star, "full Kelly 10 %"), (f_star / 2, "half Kelly 5 %")]:
        gv = p * np.log1p(b * frac) + (1 - p) * np.log1p(-frac)
        ax.plot(frac * 100, gv * 100, "o", color=GRAY)
        ax.annotate(f"{label}\n{gv / g_max:.0%} of max growth", (frac * 100, gv * 100), xytext=(8, -28), textcoords="offset points")
    ax.set_xlabel("fraction of capital bet per trade (%)")
    ax.set_ylabel("expected log growth per bet (%)")
    ax.set_title("Kelly growth curve, p = 0.55, b = 1: betting 2 × Kelly gives zero growth")
    ax.grid(alpha=0.3)
    save(fig, "kelly-growth-curve.png")


def risk_of_ruin(rng: np.random.Generator) -> None:
    p_win, win_r, loss_r, n_trades, n_paths = 0.45, 1.8, -1.0, 100, 20_000
    outcomes = np.where(rng.random((n_paths, n_trades)) < p_win, win_r, loss_r)
    risks = np.arange(0.005, 0.0501, 0.005)
    probs = []
    for r in risks:
        eq = np.concatenate([np.ones((n_paths, 1)), np.cumprod(1 + r * outcomes, axis=1)], axis=1)
        probs.append(((eq / np.maximum.accumulate(eq, axis=1) - 1).min(axis=1) <= -0.30).mean())
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(risks * 100, np.array(probs) * 100, "o-", color=ACCENT)
    ax.axvline(0.75, color=GRAY, ls="--")
    ax.annotate("S1: 0.75 %", (0.75, max(probs) * 80), xytext=(5, 0), textcoords="offset points")
    ax.set_xlabel("risk per trade (% of equity)")
    ax.set_ylabel("chance of a ≥ 30 % drawdown in 100 trades (%)")
    ax.set_title("Same positive-expectancy system (+0.26 R/trade), different bet size")
    ax.grid(alpha=0.3)
    save(fig, "risk-of-ruin-vs-risk-per-trade.png")


def small_samples(rng: np.random.Generator) -> None:
    fig, ax = plt.subplots(figsize=(7, 4))
    ns = [10, 30, 100]
    data = [rng.binomial(n, 0.5, 20_000) / n * 100 for n in ns]
    parts = ax.violinplot(data, showextrema=False)
    for body in parts["bodies"]:
        body.set_facecolor(ACCENT)
        body.set_alpha(0.35)
    for i, d in enumerate(data, start=1):
        lo, hi = np.percentile(d, [5, 95])
        ax.vlines(i, lo, hi, color=GRAY, lw=3)
        ax.annotate(f"90 %: {lo:.0f}–{hi:.0f} %", (i, hi), xytext=(8, 0), textcoords="offset points")
    ax.axhline(50, color=GRAY, ls="--", lw=1)
    ax.set_xticks([1, 2, 3], [f"{n} trades" for n in ns])
    ax.set_ylabel("observed win rate (%)")
    ax.set_title("True win rate 50 %: what you might observe after a few trades")
    save(fig, "small-sample-expectancy.png")


def overfitting(rng: np.random.Generator) -> None:
    n_strats, n_is, n_oos = 200, 252 * 5, 252 * 3
    r = rng.normal(0, 0.01, (n_strats, n_is + n_oos))  # zero true edge
    is_r, oos_r = r[:, :n_is], r[:, n_is:]
    is_sr = is_r.mean(axis=1) / is_r.std(axis=1) * np.sqrt(252)
    oos_sr = oos_r.mean(axis=1) / oos_r.std(axis=1) * np.sqrt(252)
    best = int(np.argmax(is_sr))
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(is_sr, oos_sr, s=12, color=GRAY, alpha=0.6, label="200 strategies with no edge")
    ax.scatter(is_sr[best], oos_sr[best], s=80, color=ACCENT, label=f"best in-sample: IS {is_sr[best]:.2f}, OOS {oos_sr[best]:.2f}")
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set_xlabel("in-sample Sharpe (5 years)")
    ax.set_ylabel("out-of-sample Sharpe (next 3 years)")
    ax.set_title("Pick the best of many backtests and it will look skilful")
    ax.legend(loc="lower right", fontsize=8)
    save(fig, "overfitting-is-vs-oos.png")


def main() -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    fat_tails(rng)
    drawdown_recovery()
    kelly_curve()
    risk_of_ruin(rng)
    small_samples(rng)
    overfitting(rng)


if __name__ == "__main__":
    main()
