"""Loading real (free) daily prices and generating synthetic ones.

Real data comes from Yahoo Finance via the `yfinance` library (personal,
non-commercial use only; do not redistribute the downloaded files) or, as a
fallback, from Stooq's free CSV endpoint. Prices are *adjusted* for splits
and dividends, which is what you want for return calculations but not for
reading historical quotes. Download failures raise an error: there is no
silent fallback to synthetic data.
"""

from __future__ import annotations

import io
import urllib.request
from datetime import date

import numpy as np
import pandas as pd

from .config import CACHE_DIR, DATA_DIR, START

OHLCV = ["Open", "High", "Low", "Close", "Volume"]


def load_universe() -> pd.DataFrame:
    """The 40-stock study universe (ticker, name, sector).

    WARNING: this is a list of *today's* large, successful companies. Testing
    a strategy on it in the past is survivorship-biased (Lesson 30).
    """
    return pd.read_csv(DATA_DIR / "universe.csv")


def _download_yahoo(ticker: str, start: str, end: str | None) -> pd.DataFrame:
    import yfinance as yf

    df = yf.download(
        ticker, start=start, end=end, auto_adjust=True, progress=False, multi_level_index=False, threads=False
    )
    if df is None or df.empty:
        raise ValueError("no rows returned")
    return df


def _download_stooq(ticker: str, start: str, end: str | None) -> pd.DataFrame:
    url = f"https://stooq.com/q/d/l/?s={ticker.lower()}.us&i=d"
    with urllib.request.urlopen(url, timeout=30) as resp:
        text = resp.read().decode("utf-8")
    if not text.startswith("Date"):
        raise ValueError(f"unexpected response from Stooq: {text[:80]!r}")
    df = pd.read_csv(io.StringIO(text), parse_dates=["Date"], index_col="Date")
    df = df.loc[start:end] if end else df.loc[start:]
    if df.empty:
        raise ValueError("no rows returned")
    return df


def load_prices(
    tickers: list[str], start: str = START, end: str | None = None, source: str = "yahoo"
) -> dict[str, pd.DataFrame]:
    """Daily adjusted OHLCV per ticker, cached as CSV in data/cache/.

    A cache file is reused only on the day it was written, so reruns on the
    same day are fast and offline, while the next day picks up new bars.
    """
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    download = {"yahoo": _download_yahoo, "stooq": _download_stooq}[source]
    out: dict[str, pd.DataFrame] = {}
    for ticker in tickers:
        cache = CACHE_DIR / f"{ticker}_{source}_{start}_{end or 'latest'}.csv"
        fresh = cache.exists() and date.fromtimestamp(cache.stat().st_mtime) == date.today()
        if fresh:
            df = pd.read_csv(cache, parse_dates=["Date"], index_col="Date")
        else:
            try:
                df = download(ticker, start, end)
            except Exception as exc:  # network errors, empty responses, parse errors
                raise RuntimeError(f"Download failed for {ticker}: {exc} — rerun with --synthetic") from exc
            df = df[OHLCV].dropna(subset=["Close"])
            df.index = pd.DatetimeIndex(df.index).tz_localize(None)
            df.index.name = "Date"
            df.to_csv(cache)
        out[ticker] = df[OHLCV].astype(float)
    return out


def synthetic_prices(
    n_tickers: int,
    n_days: int,
    mu: float = 0.07,
    sigma: float = 0.25,
    seed: int = 42,
    t_df: float | None = None,
    start: str = START,
    prefix: str = "SYN",
) -> dict[str, pd.DataFrame]:
    """Geometric Brownian motion OHLCV with known parameters.

    mu, sigma: annual drift and volatility of log returns.
    t_df: if set, shocks are Student-t with that many degrees of freedom
    (scaled to unit variance) to mimic fat tails.
    Opens differ from the previous close by a small random gap, and highs and
    lows bracket the open and close, so the bars look like real daily bars.
    """
    rng = np.random.default_rng(seed)
    index = pd.bdate_range(start=start, periods=n_days, name="Date")
    dt = 1 / 252
    out: dict[str, pd.DataFrame] = {}
    for i in range(n_tickers):
        if t_df is None:
            z = rng.standard_normal(n_days)
        else:
            z = rng.standard_t(t_df, n_days) * np.sqrt((t_df - 2) / t_df)
        log_ret = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z
        log_ret[0] = 0.0
        close = 100 * np.exp(np.cumsum(log_ret))
        prev_close = np.concatenate([[close[0]], close[:-1]])
        open_ = prev_close * np.exp(rng.normal(0, 0.002, n_days))
        spread = np.abs(rng.normal(0, 0.006, n_days))
        high = np.maximum(open_, close) * (1 + spread)
        low = np.minimum(open_, close) * (1 - spread)
        volume = rng.integers(1_000_000, 5_000_000, n_days).astype(float)
        out[f"{prefix}{i + 1:02d}"] = pd.DataFrame(
            {"Open": open_, "High": high, "Low": low, "Close": close, "Volume": volume}, index=index
        )
    return out


def market_data(
    synthetic: bool, tickers: list[str] | None = None, start: str = START, n_synthetic: int = 40, seed: int = 42
) -> tuple[dict[str, pd.DataFrame], pd.DataFrame]:
    """(stock prices, SPY) for the exercises, real or synthetic.

    Synthetic mode: `n_synthetic` GBM stocks (drift 7 %, vol 30 %) and a
    calmer synthetic "SPY" (drift 7 %, vol 18 %), about 21 years of business days.
    """
    if synthetic:
        n_days = 252 * 21
        stocks = synthetic_prices(n_synthetic, n_days, mu=0.07, sigma=0.30, seed=seed, start=start)
        spy = synthetic_prices(1, n_days, mu=0.07, sigma=0.18, seed=seed + 1000, start=start, prefix="SPY")["SPY01"]
        return stocks, spy
    tickers = tickers if tickers is not None else load_universe()["ticker"].tolist()
    try:
        prices = load_prices(tickers + ["SPY"], start=start)
    except RuntimeError as yahoo_error:
        print(f"Yahoo download failed ({yahoo_error}); trying Stooq …")
        prices = load_prices(tickers + ["SPY"], start=start, source="stooq")
    spy = prices.pop("SPY")
    return prices, spy
