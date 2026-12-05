# Data and tools

How to set up the exercise environment, where the price data comes from and what its terms allow, why the course uses these libraries, and what free data cannot tell you. All facts were checked on 2026-11-18. IDs link to [04_resources_catalog.md](04_resources_catalog.md). IDs marked **†** are *Partially verified*: a single unofficial report, used only as an indication. `[INFERENCE]` marks my own reasoning.

## Environment setup

The exercises live in [`exercises/`](exercises/README.md). The folder is a uv project pinned to Python 3.12 (`requires-python = "==3.12.*"` in [`exercises/pyproject.toml`](exercises/pyproject.toml)). All the libraries it uses accept Python 3.12 ([TL-12](04_resources_catalog.md#tl-12), [TL-13](04_resources_catalog.md#tl-13), [TL-14](04_resources_catalog.md#tl-14), [TL-15](04_resources_catalog.md#tl-15), [TL-16](04_resources_catalog.md#tl-16), [TL-17](04_resources_catalog.md#tl-17)).

1. **Install uv.** On macOS, use either the standalone installer command shown on the uv install page or `brew install uv` ([TL-27](04_resources_catalog.md#tl-27), https://docs.astral.sh/uv/getting-started/installation/).
2. **Create the environment:**
   ```sh
   cd trading-plan/exercises
   uv sync
   ```
   This builds `.venv` from the exact versions in `uv.lock`. Keep `uv.lock` in version control. `.python-version` sets the project's Python, and before every `uv run`, uv checks that the lockfile and the environment are up to date ([TL-27](04_resources_catalog.md#tl-27), https://docs.astral.sh/uv/guides/projects/).
3. **Check that everything works:**
   ```sh
   uv run python run_all.py --synthetic   # offline, generated data
   uv run python run_all.py --real        # downloads free daily data
   ```
   Each script prints `SELF-CHECK PASSED: exNN`. `run_all.py` records the results in [`exercises/TEST_LOG.md`](exercises/TEST_LOG.md). On 2026-11-18, all 12 scripts passed in both modes on Python 3.12.12 with numpy 2.5.5, pandas 3.1.1, matplotlib 3.11.2, scipy 1.18.1, statsmodels 0.15.0, yfinance 1.8.0, openpyxl 3.1.5 and backtesting 0.6.6.
4. **Run cells in VS Code.** Every exercise is a `.py` file split into cells by `# %%` comments. In VS Code, the Python extension shows **Run Cell / Run Below / Run Above** above each cell. Running cells needs an environment with **IPyKernel** installed, which you choose with "Python: Select Interpreter" ([TL-28](04_resources_catalog.md#tl-28), https://code.visualstudio.com/docs/python/jupyter-support-py). The project already lists `ipykernel` as a dependency, so `uv sync` installs it. Open the `trading-plan/exercises` folder, install the Python and Jupyter extensions, and select `.venv` as the interpreter.
5. **Where files go.** Results go to `exercises/output/`. Downloaded prices are cached in `exercises/data/cache/` and reused only on the day they were downloaded. Both folders are git-ignored. Do not commit or share the cached CSVs (see the Yahoo terms below).

Shared settings are in [`exercises/finlearn/config.py`](exercises/finlearn/config.py):

- account $5,000 (USD notional);
- risk 0.75% per trade, max 5 positions, 20% max per position, heat ≤ 4%, kill-switch at −10%;
- costs of $1 per order and 10 bps slippage;
- data from 2005-01-01, in-sample to 2016-12-31.

## Data sources

| Source | Access | Free limits | Terms that matter | Prices | Role in this course |
|---|---|---|---|---|---|
| **Yahoo Finance via yfinance** | Python library, no key. v1.8.0, 2026-11-03, Apache-2.0 ([TL-01](04_resources_catalog.md#tl-01)) | Rate limits at Yahoo's sole discretion ([TL-04](04_resources_catalog.md#tl-04)) | yfinance is not affiliated with Yahoo and says Yahoo's API is for personal use only ([TL-01](04_resources_catalog.md#tl-01)). Yahoo's ToS forbid automated data collection without prior permission (§2.4 item 9), building a substitute database (§2.4 item 10), commercial use (§2.5) and redistribution (§2.8) ([TL-03](04_resources_catalog.md#tl-03)). The API terms forbid selling, sharing or earning from the APIs ([TL-04](04_resources_catalog.md#tl-04)) | `auto_adjust=True` (the default) returns OHLC adjusted for splits and dividends, with no separate "Adj Close" ([TL-02](04_resources_catalog.md#tl-02)) | **Primary** for real mode (`finlearn/data.py`). Personal study only |
| **Stooq CSV endpoint** | Formerly keyless CSV download | — | A community report says an API key has been required since March 2026, and that the endpoint returns an HTML page instead of CSV ([TL-07](04_resources_catalog.md#tl-07)†). The research run's own fetch on 2026-11-18 got a browser-verification page, not CSV (see [unverified_candidates.md](unverified_candidates.md)) | — | Coded as a fallback in `finlearn/data.py`, but **expect it to fail**. If Yahoo fails, use `--synthetic` |
| **Tiingo** | Free API key | Starter $0: 500 unique symbols/month, 50 requests/hour, 1,000 requests/day, 1 GB/month. Daily limits reset at midnight EST. Power: $30/month or $300/year ([TL-08](04_resources_catalog.md#tl-08), [TL-09](04_resources_catalog.md#tl-09)†) | Internal/personal use only ([TL-08](04_resources_catalog.md#tl-08)) | Not checked here | Not built into the exercises. A key-based alternative with clear personal-use terms. The 41 symbols (40 names + SPY) fit within 500 `[INFERENCE]` |
| **Alpha Vantage** | Free API key | 25 requests/day. Premium from $49.99/month (75 requests/minute). Real-time and 15-min-delayed US data are premium only ([TL-10](04_resources_catalog.md#tl-10), [TL-09](04_resources_catalog.md#tl-09)†) | See the vendor's terms | Adjusted for splits and cash dividends. Raw data is also available on many endpoints ([TL-10](04_resources_catalog.md#tl-10)) | Not used. At 25 requests/day, a first full download of 41 symbols takes two days `[INFERENCE]` |
| **FRED** (St. Louis Fed) | Free API key (32 characters) after a free fredaccount login ([TL-11](04_resources_catalog.md#tl-11)) | Not stated on the pages read | Series owned by third parties need the owner's permission beyond personal use. Applications must show the notice that they use the FRED® API but are not endorsed or certified by the St. Louis Fed ([TL-11](04_resources_catalog.md#tl-11)) | Macro and interest-rate series | Not used. Sharpe ratios in the exercises use a 0% risk-free rate, as QuantConnect does by default ([TL-26](04_resources_catalog.md#tl-26)) |

**An honest note on yfinance.** The course downloads daily bars for 41 symbols through yfinance for personal, non-commercial study. It caches them for the day so that it does not download again. Yahoo's ToS forbid automated collection without permission ([TL-03](04_resources_catalog.md#tl-03)), so using yfinance at all may conflict with that clause. Read the terms and decide for yourself. If you are not comfortable with that, run the exercises with `--synthetic`, or adapt `finlearn/data.py` to a key-based source such as Tiingo ([TL-08](04_resources_catalog.md#tl-08)). The scripts never switch to synthetic data silently: a failed download stops with `RuntimeError("Download failed for <ticker>: … — rerun with --synthetic")`.

## Library choices

| Library | Version and licence | Why it is used | Watch out for |
|---|---|---|---|
| pandas | 3.1.1 (2026-11-04), BSD-3 ([TL-12](04_resources_catalog.md#tl-12)) | Returns, rolling windows, date shifting | `pct_change` returns a fraction, not a percentage, and `fill_method` must be `None`. Rolling windows look back and label the right edge. `min_periods` defaults to the window length ([TL-12](04_resources_catalog.md#tl-12)) |
| NumPy | 2.5.5 (2026-11-15), BSD-3 ([TL-13](04_resources_catalog.md#tl-13)) | Log returns, Monte Carlo | — |
| SciPy | 1.18.1 (2026-08-21), BSD ([TL-14](04_resources_catalog.md#tl-14)) | Jarque-Bera normality test (ex02) | The statistic is only asymptotically chi-squared. SciPy says the test needs more than 2,000 samples ([TL-14](04_resources_catalog.md#tl-14)) |
| statsmodels | 0.15.0 (2026-08-27), BSD ([TL-15](04_resources_catalog.md#tl-15)) | Autocorrelation and Ljung-Box tests (ex02) | `acf` includes lag 0. `acorr_ljungbox` defaults to `min(10, nobs // 5)` lags ([TL-15](04_resources_catalog.md#tl-15)) |
| Matplotlib | 3.11.2 (2026-09-11) ([TL-16](04_resources_catalog.md#tl-16)) | Every chart | — |
| openpyxl | 3.1.5 (from `TEST_LOG.md`) | Builds the `.xlsx` sheets | — |
| **backtesting.py** | 0.6.6 (2026-07-22), **AGPL-3.0**. CI tests Python 3.12 ([TL-17](04_resources_catalog.md#tl-17)) | An independent event-driven check of a simple SPY SMA200 rule in `ex07` (Lesson 32) | It handles one asset at a time and "doesn't really support stock picking" or portfolio rebalancing ([TL-17](04_resources_catalog.md#tl-17)). So S1 runs on the course's own loop, `run_s1` in [`exercises/finlearn/backtest.py`](exercises/finlearn/backtest.py). It fills at the next bar's open unless `trade_on_close=True`. AGPL is a copyleft licence: read it before reusing the code in anything you share |
| vectorbt (not used) | 1.2.1 (2026-11-11), Apache 2.0 + Commons Clause ("fair-code"). PRO is a paid membership with a private repository ([TL-18](04_resources_catalog.md#tl-18)) | — | Features such as limit orders and cross-validation tools are in PRO ([TL-18](04_resources_catalog.md#tl-18)). Plain pandas teaches the same vectorised idea without a paywall |
| backtrader (not used) | Last release 1.9.78.123 and last commit both on 2023-04-19. GPL-3.0 ([TL-19](04_resources_catalog.md#tl-19)) | — | No release or commit for more than 3.5 years. Not recommended for new learners |
| QuantConnect LEAN (not used) | Apache-2.0. Last commit 2026-11-17. C# engine with Python support. CLI via `pip install lean`, local backtests through Docker ([TL-20](04_resources_catalog.md#tl-20)) | — | A professional event-driven engine, but heavy for a beginner. Paper deployment on QuantConnect needs a paid live node ([PF-26](04_resources_catalog.md#pf-26), [PF-27](04_resources_catalog.md#pf-27)) |

**Why write our own S1 loop?** The loop is short enough to read line by line. Its look-ahead guarantee is simple: decide at the close of day t, fill at the open of day t+1. `ex05` and `ex06` test this by cutting off future data and checking that the past does not change. Off-the-shelf libraries either do not support a ranked multi-stock portfolio (backtesting.py, [TL-17](04_resources_catalog.md#tl-17)) or put key features behind a paywall (vectorbt PRO, [TL-18](04_resources_catalog.md#tl-18)).

## Data-quality limits

### Adjusted prices

- yfinance's default output is adjusted for splits and dividends ([TL-02](04_resources_catalog.md#tl-02)). Yahoo builds the adjustment from multipliers "adhering to CRSP standards". A 2-for-1 split multiplies earlier prices by 0.5. A dividend multiplies them by 1 − dividend / previous close; for example, $0.08 against a $24.96 close gives 0.9968 ([TL-05](04_resources_catalog.md#tl-05)). Alpha Vantage adjusts in a similar way ([TL-10](04_resources_catalog.md#tl-10)).
- **Consequence 1.** Old adjusted prices do not match the prices that actually traded. They are right for computing returns, but wrong for anything that depends on the price level ([TL-21](04_resources_catalog.md#tl-21), [TL-25](04_resources_catalog.md#tl-25)).
- **Consequence 2.** QuantConnect cites a study in which ranking low-priced stocks on adjusted rather than raw prices made a portfolio look much better ([TL-21](04_resources_catalog.md#tl-21)). Rank and filter only on information that was available at the time. S1 ranks on returns, which split adjustment does not distort `[INFERENCE]`.
- **Consequence 3.** In the backtest, whole-share sizing for a $5,000 account uses adjusted, mostly lower, historical prices. Past share counts are therefore not what you could really have bought `[INFERENCE]`.

### Survivorship bias

- Survivorship bias means testing only on securities that survived to the end of the sample. QuantConnect warns that a backtest on today's index members will most likely beat the index, because past losers dropped out and winners were added ([TL-21](04_resources_catalog.md#tl-21)).
- Brown, Goetzmann, Ibbotson and Ross show that a sample cut down to survivors can create the appearance of predictable performance ([TL-30](04_resources_catalog.md#tl-30)). Shumway finds that the correct returns of stocks delisted for negative reasons are missing in CRSP for most such stocks, and that the missing returns are large ([TL-29](04_resources_catalog.md#tl-29)).
- **The course universe is survivorship-biased.** [`exercises/data/universe.csv`](exercises/data/universe.csv) lists 40 of *today's* large US companies across 10 sectors. SPY is loaded separately as the regime filter. Testing these names from 2005 assumes you knew in 2005 which firms would still be large in 2026. Every backtest number in the course is inflated by this to an unknown degree. Lesson 30 in [Chapter 5](02_chapters/ch05-backtesting.md) covers this.

### Other gaps

- **No earnings calendar in the data.** The backtest therefore cannot simulate S1's earnings rule (see `backtest.py`).
- **Stops in the backtest** are checked on daily closes and filled at the next open. Intraday stop fills are not modelled.
- **No slippage unless you model it.** Backtest engines usually assume zero slippage. QuantConnect's default slippage model is zero ([TL-22](04_resources_catalog.md#tl-22)), and its reconciliation guide lists further gaps: fills are immediate, limits fill as soon as they are touched, there is no market impact, and whole shares cannot hit exact target weights ([TL-24](04_resources_catalog.md#tl-24)). The course adds $1 per order and 10 bps per fill as a rough allowance, not a measurement.
- **Platform data differs.** The Alpaca paper data feed is IEX-only ([PF-04](04_resources_catalog.md#pf-04)). See [05_platform_comparison.md](05_platform_comparison.md#data-feed-caveats-iex).

Synthetic mode uses random prices with known properties. It checks that the code is correct. It says nothing about markets.
