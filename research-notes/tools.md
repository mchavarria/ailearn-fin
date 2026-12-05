# Data & tools research notes

## Catalog rows
| ID | Title | Author/Host | Type | Tier | URL/ISBN | Date | Cost | Duration/Pages | Chapters/Timestamps used | Learning outcome(s) | Why chosen | Conflicts of interest | Cross-checked by | Verified on | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <a id="tl-01"></a>TL-01 | yfinance (PyPI package + GitHub README) | Ran Aroussi (maintainer), open-source; GitHub ranaroussi/yfinance | Library docs | 1 | https://pypi.org/project/yfinance/ ; https://github.com/ranaroussi/yfinance | v1.8.0 uploaded 2026-11-03 | Free (Apache-2.0) | README ≈ 5 min | README "IMPORTANT" disclaimer box; "Legal Stuff"; NOTE on `auto_adjust=True` | LO5 | Data loader used by `finlearn/data.py` (`download(auto_adjust=True)`) | Not affiliated with Yahoo (README says so). Maintainer accepts GitHub sponsorship. | TL-03, TL-04 | 2026-11-18 | Verified |
| <a id="tl-02"></a>TL-02 | yfinance docs: "Price adjustment" | yfinance project docs (ranaroussi.github.io) | Library docs | 1 | https://ranaroussi.github.io/yfinance/advanced/price_adjustment.html | No date on page; library v1.8.0 | Free | ≈ 3 min | Whole page (short) | LO5 | States exactly what `auto_adjust` does to OHLC | None | TL-05, TL-10 | 2026-11-18 | Verified |
| <a id="tl-03"></a>TL-03 | Yahoo Terms of Service | Yahoo Inc. / Yahoo International Ltd (Yahoo Finance LLC for US Finance) | Terms (official) | 1 | https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html | Refers to the version dated 15 May 2025 or later (§14.2) | Free | ≈ 15 min (§2 only) | §2.4 (member conduct, items 9–10), §2.5 (use of services), §2.8 (ownership and reuse) | LO5 | Primary source on personal / non-commercial use and redistribution | Data owner | TL-01, TL-04 | 2026-11-18 | Verified |
| <a id="tl-04"></a>TL-04 | Yahoo Developer API Terms of Use | Yahoo Inc. | Terms (official) | 1 | https://legal.yahoo.com/us/en/yahoo/terms/product-atos/apiforydn/index.html | "REV 3-2022" | Free | ≈ 10 min | Rate-limit note; §1(g) "YOU SHALL NOT" items 4–6 | LO5 | One of the three Yahoo terms pages that the yfinance README links | Data owner | TL-03 | 2026-11-18 | Verified (date > 5 yrs not flagged; REV 2022 is current per page) |
| <a id="tl-05"></a>TL-05 | "What is the adjusted close?" (SLN28256) | Yahoo Help | Vendor help doc | 1 | https://help.yahoo.com/kb/SLN28256.html | No date shown | Free | ≈ 8 min | "Multipliers"; "Sample calculation" tables | LO5, LO2 | Worked example of split and dividend multipliers | Data vendor | TL-02, TL-10 | 2026-11-18 | Verified |
| <a id="tl-06"></a>TL-06 | Stooq daily CSV endpoint `q/d/l/?s=spy.us&i=d` | Stooq (stooq.com / stooq.pl) | Data endpoint | — | https://stooq.com/q/d/l/?s=spy.us&i=d | Fetched 2026-11-18 | Free (an API key now appears to be required) | — | — | LO5 | Planned fallback data source (PLAN Step 3) | Unknown | TL-07 | 2026-11-18 | Unverified |
| <a id="tl-07"></a>TL-07 | "Stooq now requires API key — Documentation update needed" (issue #1012) | pandas-datareader GitHub, user @smorelosmx | Community issue report | 3 | https://github.com/pydata/pandas-datareader/issues/1012 | Opened 2026-04-13 | Free | ≈ 2 min | Whole issue | LO5 | Second source on the Stooq key requirement | None | TL-06 | 2026-11-18 | Partially verified (a single user's report) |
| <a id="tl-08"></a>TL-08 | Tiingo plans and limits (official `llms-full.txt`; pricing/limits sections) | Tiingo Inc. | Vendor doc | 1 | https://www.tiingo.com/llms-full.txt (pricing page https://www.tiingo.com/about/pricing is JS-rendered and showed no content) | Statements "current as of 2026-08-18" | Starter $0; Power $30/mo or $300/yr | ≈ 5 min | Plan-types table; limits table; reset rules; internal/personal-use licence lines | LO5 | Free API-key alternative with clear limits | Vendor describing its own product | TL-09 | 2026-11-18 | Verified |
| <a id="tl-09"></a>TL-09 | "Tiingo pricing and alternatives" | Finks (finks.ai) | Third-party comparison page | 3 | https://finks.ai/api/compare/tiingo | Prices "checked 20 Oct 2026" | Free | ≈ 5 min | "What Tiingo costs" table; Alpha Vantage blurb | LO5 | Independent cross-check of Tiingo and Alpha Vantage limits | Finks sells a competing data API | TL-08, TL-10 | 2026-11-18 | Partially verified (used only as a cross-check) |
| <a id="tl-10"></a>TL-10 | Alpha Vantage Support/FAQ + Premium page | Alpha Vantage Inc. | Vendor doc | 1 | https://www.alphavantage.co/support/ ; https://www.alphavantage.co/premium/ | No date shown | Free key: 25 requests/day; premium from $49.99/mo | ≈ 8 min | FAQ "usage/frequency limits"; FAQ "raw and adjusted … adjustment method"; plan list | LO5 | Free-tier limits; second source on split + dividend adjustment | Vendor; sells premium | TL-09, TL-05 | 2026-11-18 | Verified |
| <a id="tl-11"></a>TL-11 | FRED API: API Keys page + FRED® API Terms of Use | Federal Reserve Bank of St. Louis | Official API docs | 1 | https://fred.stlouisfed.org/docs/api/api_key.html ; https://fred.stlouisfed.org/docs/api/terms_of_use.html | No date shown | Free (API key needs a free fredaccount login) | ≈ 12 min | API Keys bullets; Terms: "Property Rights", "Requirements", "API Key" | LO5 | Macro / risk-free series; terms are clear | None (public institution) | — (single official owner) | 2026-11-18 | Verified |
| <a id="tl-12"></a>TL-12 | pandas 3.1.1 documentation | pandas Development Team (NumFOCUS) | Library docs | 1 | https://pandas.pydata.org/docs/reference/api/pandas.Series.pct_change.html ; https://pandas.pydata.org/docs/user_guide/window.html ; https://pandas.pydata.org/docs/user_guide/timeseries.html | pandas 3.1.1 uploaded 2026-11-04 | Free (BSD-3) | Pages ≈ 5 / 30 / 20 min (sections used) | `Series.pct_change`; Windowing: "Overview", "Rolling window", "Exponentially weighted window"; Time series: "Overview", "Time Series-related instance methods", "Resampling" | LO2, LO5 | Core returns, rolling-volatility and shift tools for ex02/ex05/ex06 | None | PyPI JSON https://pypi.org/pypi/pandas/json | 2026-11-18 | Verified |
| <a id="tl-13"></a>TL-13 | NumPy v2.5 manual: `numpy.log` | NumPy developers | Library docs | 1 | https://numpy.org/doc/stable/reference/generated/numpy.log.html | numpy 2.5.5 uploaded 2026-11-15 | Free (BSD-3) | ≈ 3 min | Whole page | LO2 | Log returns | None | PyPI JSON https://pypi.org/pypi/numpy/json | 2026-11-18 | Verified |
| <a id="tl-14"></a>TL-14 | SciPy v1.18.0 manual: `scipy.stats.jarque_bera` + tutorial "Jarque-Bera goodness of fit test" | SciPy developers | Library docs | 1 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.jarque_bera.html ; https://docs.scipy.org/doc/scipy/tutorial/stats/hypothesis_jarque_bera.html | Docs v1.18.0; PyPI latest 1.18.1 uploaded 2026-08-21 | Free (BSD) | ≈ 5 + 15 min | Reference page (description, Notes); tutorial (whole page) | LO2 | Normality and fat-tail test used in ex02 | None | PyPI JSON https://pypi.org/pypi/scipy/json | 2026-11-18 | Verified |
| <a id="tl-15"></a>TL-15 | statsmodels 0.15.0 docs: `tsa.stattools.acf` + `stats.diagnostic.acorr_ljungbox` | statsmodels developers | Library docs | 1 | https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.acf.html ; https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_ljungbox.html | statsmodels 0.15.0 uploaded 2026-08-27 | Free (BSD) | ≈ 10 + 10 min | acf: Parameters (nlags, alpha, bartlett_confint), Notes; Ljung-Box: Parameters, Returns, Notes | LO2 | Autocorrelation and random-walk tests in ex02 | None | PyPI JSON https://pypi.org/pypi/statsmodels/json | 2026-11-18 | Verified |
| <a id="tl-16"></a>TL-16 | Matplotlib "Quick start guide" | Matplotlib developers | Library docs | 1 | https://matplotlib.org/stable/users/explain/quick_start.html | Docs 3.11.2; PyPI 3.11.2 uploaded 2026-09-11 | Free | ≈ 25 min | Opening sections (Figure/Axes basics) | LO2, LO5 | Plotting for all exercises | None | PyPI JSON https://pypi.org/pypi/matplotlib/json | 2026-11-18 | Verified |
| <a id="tl-17"></a>TL-17 | backtesting.py (PyPI, GitHub, CHANGELOG, CI, "Quick Start User Guide") | Zach Lûster (kernc), open-source | Library docs | 1 | https://pypi.org/project/backtesting/ ; https://github.com/kernc/backtesting.py ; https://kernc.github.io/backtesting.py/doc/examples/Quick%20Start%20User%20Guide.html | v0.6.6 released 2026-07-22 | Free (AGPL-3.0) | Quick Start ≈ 25 min (sections used) | Quick Start: intro, "Data", "Strategy", "Backtesting" (stats output); CHANGELOG 0.6.6; `.github/workflows/ci.yml` | LO5, LO2 | Event-driven comparison in ex07 (L32) | Maintainer has GitHub Sponsors. Not a signal seller. | PyPI + GitHub (same project) | 2026-11-18 | Verified |
| <a id="tl-18"></a>TL-18 | vectorbt (community edition) + "VectorBT vs PRO" page | Oleg Polakow | Library docs | 1 | https://pypi.org/project/vectorbt/ ; https://vectorbt.dev/getting-started/upgrade/ | v1.2.1 uploaded 2026-11-11 | OSS free (Apache 2.0 + Commons Clause, "fair-code"); PRO = paid membership | ≈ 10 min | "VectorBT vs PRO" table; "Getting access"; PyPI License section | LO5 | Awareness: vectorised alternative; OSS vs PRO | Author sells PRO memberships; the README promotes PRO | PyPI + project site | 2026-11-18 | Verified |
| <a id="tl-19"></a>TL-19 | backtrader | Daniel Rodriguez (GitHub mementum/backtrader) | Library | 1 | https://pypi.org/project/backtrader/ ; https://github.com/mementum/backtrader | Last release 1.9.78.123 on 2023-04-19; last master commit the same day | Free (GPL-3.0) | — | README "Features" only | LO5 | Awareness only: maintenance status. Not recommended. | None found | PyPI + GitHub commits API | 2026-11-18 | Verified (flag: no release or commit for >3.5 years) |
| <a id="tl-20"></a>TL-20 | QuantConnect LEAN engine (GitHub) | QuantConnect Corp. | Open-source engine | 1 | https://github.com/QuantConnect/Lean | Last commit 2026-11-17 | Free (Apache-2.0) | README ≈ 10 min | README "features", CLI install (`pip install lean`) | LO5 | Awareness: professional event-driven engine | QuantConnect sells cloud subscriptions and data | GitHub commits API | 2026-11-18 | Verified |
| <a id="tl-21"></a>TL-21 | QuantConnect docs: "Research Guide" | QuantConnect Corp. | Platform docs | 1 | https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/research-guide | Page "modified: 2026-11-18" | Free | ≈ 20 min | "Overfitting", "Look-ahead Bias", "Survivorship Bias" | LO5, LO6 | Clear, free explanation of the three core backtest biases | Commercial platform; "measure our success by the live trading profits" of users | TL-29, TL-30, TL-25 | 2026-11-18 | Verified |
| <a id="tl-22"></a>TL-22 | QuantConnect docs: Reality Modeling › Slippage › "Key Concepts" | QuantConnect Corp. | Platform docs | 1 | https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/slippage/key-concepts | Modified 2026-11-18 | Free | ≈ 12 min | "Introduction", "Factors Impacting Slippage", "Default Behavior" | LO5, LO1 | Shows that slippage is zero unless you model it | As TL-21 | TL-24 | 2026-11-18 | Verified |
| <a id="tl-23"></a>TL-23 | QuantConnect docs: "Walk Forward Optimization" | QuantConnect Corp. | Platform docs | 1 | https://www.quantconnect.com/docs/v2/writing-algorithms/optimization/walk-forward-optimization | Modified 2026-11-18 | Free | ≈ 15 min | "Introduction", "Benefits", "Optimization Frequency"; skim of step 9 (shift(1) note) | LO5, LO6 | Concise walk-forward definition with a look-ahead-safe example | As TL-21 | TL-21 | 2026-11-18 | Verified |
| <a id="tl-24"></a>TL-24 | QuantConnect docs: Live Trading › "Reconciliation" | QuantConnect Corp. | Platform docs | 1 | https://www.quantconnect.com/docs/v2/cloud-platform/live-trading/reconciliation | Modified 2026-11-18 | Free | ≈ 25 min | "Differences From Data", "Differences From Modeling", "Differences From Brokerage" | LO7, LO5 | Systematic list of why backtest and live/paper results diverge | As TL-21 | TL-22 | 2026-11-18 | Verified |
| <a id="tl-25"></a>TL-25 | QuantConnect docs: US Equity › "Corporate Actions" | QuantConnect Corp. | Platform docs | 1 | https://www.quantconnect.com/docs/v2/writing-algorithms/securities/asset-classes/us-equity/corporate-actions | Modified 2026-11-18 | Free | ≈ 12 min | "Splits", "Dividends", "Delistings" | LO5 | How adjusted and raw data modes treat splits and dividends | As TL-21 | TL-02, TL-05 | 2026-11-18 | Verified |
| <a id="tl-26"></a>TL-26 | QuantConnect docs: "Glossary" | QuantConnect Corp. | Platform docs | 1 | https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/glossary | Fetched 2026-11-18 | Free | ≈ 20 min (entries used) | Entries: drawdown, expectancy, compounding annual return, Probabilistic Sharpe ratio, Sharpe ratio, Sortino ratio, win rate, loss rate, profit loss ratio | LO2 | Formula-level metric definitions | As TL-21 | TL-17 | 2026-11-18 | Verified |
| <a id="tl-27"></a>TL-27 | uv docs: "Installing uv" + "Working on projects" | Astral Software | Tool docs | 1 | https://docs.astral.sh/uv/getting-started/installation/ ; https://docs.astral.sh/uv/guides/projects/ | uv 0.13.9 uploaded 2026-11-17 (PyPI) | Free | ≈ 8 + 12 min | Install: "Standalone installer", "Homebrew"; Projects: "Project structure", "Managing dependencies", "Running commands" | LO5 | Environment setup for L6 (`uv sync`, `uv run`) | None (Astral is a company; tool is free) | PyPI JSON https://pypi.org/pypi/uv/json | 2026-11-18 | Verified |
| <a id="tl-28"></a>TL-28 | VS Code docs: "Python Interactive window" | Microsoft | Tool docs | 1 | https://code.visualstudio.com/docs/python/jupyter-support-py | Page date "02/04/2026" | Free | ≈ 12 min | "Jupyter code cells", "Using the Python Interactive window", "Variables Explorer and Data Viewer" | LO5 | Explains the `# %%` cell format used by every exercise | Microsoft product | — | 2026-11-18 | Verified |
| <a id="tl-29"></a>TL-29 | Shumway, T. (1997) "The Delisting Bias in CRSP Data", *Journal of Finance* 52(1): 327–340 | Tyler Shumway (BYU; earlier Univ. of Michigan) | Peer-reviewed paper | 1 | DOI 10.1111/j.1540-6261.1997.tb03818.x ; free: https://scholarsarchive.byu.edu/facpub/9278 | 1997 | Free via BYU ScholarsArchive; Wiley/JSTOR paywalled | 14 pp | Abstract (seen) | LO5 | Peer-reviewed evidence that dropped (delisted) stocks bias return data | None | TL-30, TL-21 | 2026-11-18 | Verified |
| <a id="tl-30"></a>TL-30 | Brown, Goetzmann, Ibbotson & Ross (1992) "Survivorship Bias in Performance Studies", *Review of Financial Studies* 5(4): 553–580 | NYU / Columbia / Yale authors | Peer-reviewed paper | 1 | Free copy: https://terpconnect.umd.edu/~wermers/ftpsite/FAME/Brown_Goetzmann_Ibbotson_Ross.pdf (OUP page returned HTTP 403) | 1992 | Free copy on a UMD faculty site; OUP/JSTOR paywalled | 28 pp | Abstract + intro pp. 553–555 | LO5, LO6 | Classic demonstration that survivor-only samples manufacture apparent predictability | None | TL-29, TL-21 | 2026-11-18 | Verified |

## Verified facts
- F-TL-01: The latest yfinance release is 1.8.0, uploaded to PyPI on 2026-11-03 under the Apache-2.0 licence. The README says yfinance is not affiliated with, endorsed or vetted by Yahoo, Inc., is meant for research and education, and that "the Yahoo! finance API is intended for personal use only". — sources: TL-01 https://pypi.org/pypi/yfinance/json (accessed 2026-11-18); TL-01 https://github.com/ranaroussi/yfinance (accessed 2026-11-18)
- F-TL-02: Yahoo's Terms of Service forbid several relevant uses:
  - collecting data from the Services by automated means (scrapers, data-gathering tools) without Yahoo's express prior permission (§2.4 item 9);
  - building a database or feed that substitutes for the Services (§2.4 item 10);
  - commercial use unless expressly stated (§2.5);
  - reproducing, distributing or redistributing any part without written permission (§2.8).

  Yahoo's Developer API Terms add that rate limits are applied at Yahoo's sole discretion, and that you may not sell, share or derive income from the APIs. Implication: yfinance data is for personal study only. Never commit or share the cached CSVs. Automated access may itself conflict with §2.4 item 9. — sources: TL-03 https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html (accessed 2026-11-18); TL-04 https://legal.yahoo.com/us/en/yahoo/terms/product-atos/apiforydn/index.html (accessed 2026-11-18); TL-01 https://github.com/ranaroussi/yfinance (accessed 2026-11-18)
- F-TL-03: By default (`auto_adjust=True`), yfinance's `history()` and `download()` return Open/High/Low/Close adjusted for both splits and dividends. There is then no separate "Adj Close" column. With `auto_adjust=False` you get Yahoo's split-adjusted OHLC plus an "Adj Close" column that also accounts for dividends. — sources: TL-02 https://ranaroussi.github.io/yfinance/advanced/price_adjustment.html (accessed 2026-11-18); TL-01 https://github.com/ranaroussi/yfinance (accessed 2026-11-18)
- F-TL-04: Yahoo builds its adjusted close from split and dividend multipliers, "adhering to CRSP standards".
  - Split multipliers: a 2-for-1 split multiplies pre-split data by 0.5; a 1-for-5 reverse split multiplies it by 5.
  - Dividend multiplier: 1 − dividend / previous close. Example: $0.08 against a $24.96 close → 0.9968.

  Alpha Vantage likewise adjusts OHLCV for splits and cash dividends ("industry standard"), and many of its endpoints also offer raw, unadjusted data. — sources: TL-05 https://help.yahoo.com/kb/SLN28256.html (accessed 2026-11-18); TL-10 https://www.alphavantage.co/support/ (accessed 2026-11-18)
- F-TL-05: Adjusted prices can create look-ahead bias. QuantConnect cites Wang et al. (2014): a portfolio of the 25 lowest-priced S&P stocks looked far better when ranked on adjusted prices than on raw prices. QuantConnect's US-equity data modes treat dividends differently. In ADJUSTED / TOTAL_RETURN mode, dividends are folded into price. In RAW / SPLIT_ADJUSTED mode, they are paid into cash on the ex-date. Implication: rank and filter on what was knowable at the time; use adjusted series for return maths. — sources: TL-21 https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/research-guide (accessed 2026-11-18); TL-25 https://www.quantconnect.com/docs/v2/writing-algorithms/securities/asset-classes/us-equity/corporate-actions (accessed 2026-11-18)
- F-TL-06: Survivorship bias means testing only on securities that survived to the end of the sample. QuantConnect warns that backtesting today's index constituents "most likely" beats the index, because past underperformers dropped out and winners were added. In Wang et al. (2014), the low-volatility result even reverses sign between point-in-time and current S&P 500 constituents. Brown, Goetzmann, Ibbotson & Ross show that a survivor-truncated sample can create the appearance of performance predictability. Shumway finds that correct delisting returns are missing in CRSP for most stocks delisted for negative reasons since 1962, and that the omitted returns are large. Implication: the 40-name `universe.csv` (today's large caps) is survivorship-biased. — sources: TL-21 https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/research-guide (accessed 2026-11-18); TL-30 https://terpconnect.umd.edu/~wermers/ftpsite/FAME/Brown_Goetzmann_Ibbotson_Ross.pdf (accessed 2026-11-18); TL-29 https://scholarsarchive.byu.edu/facpub/9278 (accessed 2026-11-18)
- F-TL-07: The Stooq endpoint did not return CSV in this run.
  - Fetching `https://stooq.com/q/d/l/?s=spy.us&i=d` on 2026-11-18 returned an HTML page saying "This site requires JavaScript to verify your browser", with a SHA-256 proof-of-work script. The `stooq.pl` mirror returned the same.
  - A pandas-datareader issue opened 2026-04-13 reports that since March 2026 Stooq requires an API key and returns an HTML instructions page instead of CSV.
  - [INFERENCE] The PLAN's keyless Stooq fallback for `load_prices` will probably fail.
  — sources: TL-06 https://stooq.com/q/d/l/?s=spy.us&i=d (accessed 2026-11-18); TL-07 https://github.com/pydata/pandas-datareader/issues/1012 (accessed 2026-11-18)
- F-TL-08: Tiingo's free Starter plan ($0) allows 500 unique symbols per month, 50 requests per hour, 1,000 requests per day and 1 GB of bandwidth per month, for internal/personal use only. Daily limits reset at midnight EST. Power costs $30/month or $300/year for individuals. — sources: TL-08 https://www.tiingo.com/llms-full.txt (accessed 2026-11-18); TL-09 https://finks.ai/api/compare/tiingo (accessed 2026-11-18)
- F-TL-09: Alpha Vantage's free key allows 25 API requests per day ("standard API usage limit"). Premium plans start at $49.99/month for 75 requests/minute. Realtime and 15-minute-delayed US market data are premium-only. — sources: TL-10 https://www.alphavantage.co/premium/ (accessed 2026-11-18); TL-10 https://www.alphavantage.co/support/ (accessed 2026-11-18); TL-09 https://finks.ai/api/compare/tiingo (accessed 2026-11-18)
- F-TL-10: Rules for using the FRED API:
  - Every FRED API request needs an API key (a 32-character lower-case alphanumeric string). Keys are requested after logging into a free fredaccount.stlouisfed.org account.
  - Third-party-owned series may only be used beyond personal use with the owner's permission. Copyrighted series say "Copyright" in their notes.
  - Applications must show the notice "This product uses the FRED® API but is not endorsed or certified by the Federal Reserve Bank of St. Louis."
  — sources: TL-11 https://fred.stlouisfed.org/docs/api/api_key.html (accessed 2026-11-18); TL-11 https://fred.stlouisfed.org/docs/api/terms_of_use.html (accessed 2026-11-18)
- F-TL-11: Current versions and minimum Python on PyPI (2026-11-18). All of them allow Python 3.12, so the PLAN's `==3.12.*` pin is compatible.

  | Package | Version | Uploaded | Requires Python |
  |---|---|---|---|
  | pandas | 3.1.1 | 2026-11-04 | ≥ 3.11 |
  | numpy | 2.5.5 | 2026-11-15 | ≥ 3.12 |
  | scipy | 1.18.1 | 2026-08-21 | ≥ 3.12 |
  | statsmodels | 0.15.0 | 2026-08-27 | ≥ 3.10 |
  | matplotlib | 3.11.2 | 2026-09-11 | ≥ 3.11 |
  | backtesting | 0.6.6 | 2026-07-22 | ≥ 3.9 |

  — sources: TL-12 https://pypi.org/pypi/pandas/json (accessed 2026-11-18); TL-13 https://pypi.org/pypi/numpy/json (accessed 2026-11-18); TL-14 https://pypi.org/pypi/scipy/json (accessed 2026-11-18); TL-15 https://pypi.org/pypi/statsmodels/json (accessed 2026-11-18); TL-16 https://pypi.org/pypi/matplotlib/json (accessed 2026-11-18); TL-17 https://pypi.org/pypi/backtesting/json (accessed 2026-11-18)
- F-TL-12: backtesting.py basics:
  - Version 0.6.6 (2026-07-22), licence AGPL-3.0.
  - Its CI builds on Python 3.12 as the non-experimental matrix entry, runs a Windows job on 3.14, and tests pre-release dependencies on 3.13.
  - 0.6.6 fixed a read-only-array error with pandas 3.0 and the CAGR / annualised-return calculations.
  — sources: TL-17 https://raw.githubusercontent.com/kernc/backtesting.py/master/CHANGELOG.md (accessed 2026-11-18); TL-17 https://raw.githubusercontent.com/kernc/backtesting.py/master/.github/workflows/ci.yml (accessed 2026-11-18)
- F-TL-13: backtesting.py fills new orders at the next bar's open, or at the current bar's close if `trade_on_close=True`. It works on one tradeable asset at a time and "doesn't really support stock picking … or multi-asset portfolio rebalancing". So it suits the single-asset SPY SMA200 check in ex07, but the multi-name S1 strategy needs the own event loop in `backtest.py`. — sources: TL-17 https://kernc.github.io/backtesting.py/doc/examples/Quick%20Start%20User%20Guide.html (accessed 2026-11-18); TL-17 https://github.com/kernc/backtesting.py (accessed 2026-11-18)
- F-TL-14: vectorbt (community edition) 1.2.1 was uploaded 2026-11-11 and requires Python ≥ 3.11 and < 3.15. It is "fair-code" under Apache 2.0 with Commons Clause: free to use, but you may not sell products that are primarily the software. VectorBT PRO is a paid membership with a private repository. It adds limit orders, leverage, cross-validation tooling and other features. Individual memberships cover personal, non-commercial use. — sources: TL-18 https://pypi.org/pypi/vectorbt/json (accessed 2026-11-18); TL-18 https://vectorbt.dev/getting-started/upgrade/ (accessed 2026-11-18)
- F-TL-15: backtrader's latest PyPI release is 1.9.78.123, uploaded 2023-04-19. The latest commit on the mementum/backtrader master branch is the same release commit, dated 2023-04-19. Licence: GPL-3.0. — sources: TL-19 https://pypi.org/pypi/backtrader/json (accessed 2026-11-18); TL-19 https://api.github.com/repos/mementum/backtrader/commits?per_page=1 (accessed 2026-11-18)
- F-TL-16: QuantConnect LEAN is an event-driven engine (C# with Python support) under Apache-2.0. Its latest master commit is dated 2026-11-17. The LEAN CLI installs with `pip install lean` and runs local backtests through Docker. — sources: TL-20 https://github.com/QuantConnect/Lean (accessed 2026-11-18); TL-20 https://api.github.com/repos/QuantConnect/Lean/commits?per_page=1 (accessed 2026-11-18)
- F-TL-17: Backtests assume no slippage unless you model it. In QuantConnect, the default brokerage model uses `NullSlippageModel`, i.e. zero slippage. Its Reconciliation page also lists modelling gaps:
  - backtest orders fill immediately, and limit orders fill as soon as the limit price is touched;
  - market impact is not modelled;
  - small accounts trading whole shares cannot hit exact target weights.
  — sources: TL-22 https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/slippage/key-concepts (accessed 2026-11-18); TL-24 https://www.quantconnect.com/docs/v2/cloud-platform/live-trading/reconciliation (accessed 2026-11-18)
- F-TL-18: Walk-forward optimisation periodically re-fits parameters on a trailing window and then trades them forward. Optimising more often fits recent data better; optimising less often reduces the chance of overfitting. QuantConnect's Overfitting guidance recommends walk-forward optimisation, live paper trading, and testing on other markets. It notes that "best" factors chosen in-sample "almost always" underperform out-of-sample. — sources: TL-23 https://www.quantconnect.com/docs/v2/writing-algorithms/optimization/walk-forward-optimization (accessed 2026-11-18); TL-21 https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/research-guide (accessed 2026-11-18)
- F-TL-19: Metric definitions:
  - QuantConnect computes the Sharpe ratio with a 0% risk-free rate by default.
  - Its Sortino ratio uses downside deviation, so upside volatility is not penalised.
  - Its Probabilistic Sharpe Ratio is the probability that the estimated Sharpe exceeds a benchmark, using sample length, skewness and kurtosis (Bailey & López de Prado 2012).
  - backtesting.py's stats output reports Sharpe, Sortino, Calmar, max drawdown, win rate, expectancy, SQN and a Kelly criterion.
  — sources: TL-26 https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/glossary (accessed 2026-11-18); TL-17 https://kernc.github.io/backtesting.py/doc/examples/Quick%20Start%20User%20Guide.html (accessed 2026-11-18)
- F-TL-20: The Jarque-Bera test uses sample skewness and kurtosis. Its statistic is only asymptotically chi-squared with 2 degrees of freedom; SciPy's reference page says the test works only for "a large enough number of data samples (>2000)". The tutorial shows `monte_carlo_test` as the alternative for small samples. — sources: TL-14 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.jarque_bera.html (accessed 2026-11-18); TL-14 https://docs.scipy.org/doc/scipy/tutorial/stats/hypothesis_jarque_bera.html (accessed 2026-11-18)
- F-TL-21: statsmodels defaults and notes:
  - `acf` defaults to `nlags = min(10*log10(nobs), nobs-1)` and includes lag 0. With `alpha` set, it returns Bartlett-formula confidence intervals.
  - `acorr_ljungbox` defaults to `min(10, nobs // 5)` lags, demeans the data, and always returns a DataFrame (`lb_stat`, `lb_pvalue`).
  - The docs note that Ljung-Box has better finite-sample properties than Box-Pierce.
  — sources: TL-15 https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.acf.html (accessed 2026-11-18); TL-15 https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_ljungbox.html (accessed 2026-11-18)
- F-TL-22: In pandas 3.1.1, `pct_change` returns a fractional change, not a percentage (multiply by 100 for percent), and `fill_method` must be `None`. Rolling windows look back from the current observation and label the right edge by default. `min_periods` defaults to the window length for fixed windows. — sources: TL-12 https://pandas.pydata.org/docs/reference/api/pandas.Series.pct_change.html (accessed 2026-11-18); TL-12 https://pandas.pydata.org/docs/user_guide/window.html (accessed 2026-11-18)
- F-TL-23: uv basics (latest version 0.13.9, uploaded 2026-11-17):
  - `uv.lock` holds exact resolved versions and should be checked into version control.
  - `.python-version` sets the project's default Python.
  - Before every `uv run`, uv checks that the lockfile and environment are up to date.
  - The macOS install options include the standalone `curl` installer and `brew install uv`.
  — sources: TL-27 https://docs.astral.sh/uv/guides/projects/ (accessed 2026-11-18); TL-27 https://docs.astral.sh/uv/getting-started/installation/ (accessed 2026-11-18)
- F-TL-24: In VS Code, a `# %%` comment marks a Jupyter-like cell in a `.py` file; the Python extension then shows Run Cell / Run Below / Run Above. Running cells locally needs an environment with IPyKernel installed, chosen via "Python: Select Interpreter". — sources: TL-28 https://code.visualstudio.com/docs/python/jupyter-support-py (accessed 2026-11-18); TL-27 https://docs.astral.sh/uv/guides/projects/ (accessed 2026-11-18)

## Lesson coverage
- L6: Read all three; total ≈ 30 min.
  - TL-27 "Installing uv" → "Standalone installer" / "Homebrew" (≈ 8 min).
  - TL-27 "Working on projects" → "Project structure", "Managing dependencies", "Running commands" (≈ 12 min).
  - TL-28 "Jupyter code cells" + "Using the Python Interactive window" (≈ 10 min).

  Fit: exactly the `uv sync` / `uv run` / `# %%` workflow of ex01. Note `ipykernel` must be in the environment for cell mode (F-TL-24).
- L8: Total ≈ 30 min.
  - TL-12 `Series.pct_change` reference (≈ 5 min).
  - TL-13 `numpy.log` (≈ 3 min).
  - TL-12 Time series guide → "Overview" + "Time Series-related instance methods" (shift) (≈ 20 min).

  Fit: the code side of simple vs. log returns; pair with a book chapter for the theory.
- L9: Total ≈ 20 min.
  - TL-14 `scipy.stats.jarque_bera` reference (≈ 5 min).
  - TL-14 tutorial "Jarque-Bera goodness of fit test" (≈ 15 min).

  Fit: normality and fat-tail testing for ex02. Stresses the >2000-observation caveat.
- L10: TL-12 "Windowing operations" → "Overview", "Rolling window", "Exponentially weighted window" (≈ 30 min). Fit: rolling and EWMA volatility estimation.
- L11: Total ≈ 20 min.
  - TL-15 `acf` (Parameters + Notes) (≈ 10 min).
  - TL-15 `acorr_ljungbox` (Parameters, Returns, Notes) (≈ 10 min).

  Fit: lag-1..5 autocorrelation and random-walk tests in ex02.
- L29: Total ≈ 40 min.
  - TL-02 "Price adjustment" (≈ 3 min).
  - TL-05 "What is the adjusted close?" (≈ 8 min).
  - TL-10 FAQ adjustment answer + usage limits (≈ 4 min).
  - TL-01 README disclaimer + TL-03 §2.4–2.8 (≈ 15 min).
  - TL-08 limits table (≈ 5 min).
  - TL-11 Terms "Property Rights" (≈ 5 min).

  Fit: adjustments plus the terms and limits of free sources. Mention the Stooq status (F-TL-07).
- L30: Total ≈ 35 min.
  - TL-21 "Look-ahead Bias" + "Survivorship Bias" (≈ 12 min).
  - TL-29 abstract (≈ 3 min).
  - TL-30 abstract + intro pp. 553–555 (≈ 20 min).

  Fit: directly supports the survivorship warning on `universe.csv`.
- L31: Total ≈ 25 min.
  - TL-22 "Introduction", "Factors Impacting Slippage", "Default Behavior" (≈ 12 min).
  - TL-24 "Differences From Modeling" (≈ 13 min).

  Fit: why the 10 bps slippage + $1 commission defaults exist.
- L32: Total ≈ 35 min.
  - TL-17 Quick Start → intro, "Data", "Strategy", "Backtesting" (≈ 25 min).
  - TL-18 "VectorBT vs PRO" table (≈ 10 min).

  Fit: event-driven (`next()` per bar, fill at next open) vs. vectorised; ex07. The single-asset limitation is noted (F-TL-13).
- L33: Total ≈ 25 min.
  - TL-26 Glossary entries: drawdown, expectancy, compounding annual return, Sharpe ratio, Sortino ratio, Probabilistic Sharpe ratio, win rate, loss rate, profit loss ratio (≈ 20 min).
  - TL-17 Quick Start stats output `Out[5]` (≈ 5 min).

  Fit: metric definitions matching `metrics.py`.
- L36: Total ≈ 25 min.
  - TL-23 "Introduction", "Benefits", "Optimization Frequency" (≈ 15 min).
  - TL-21 "Overfitting" (≈ 10 min).

  Fit: the concepts behind IS/OOS and walk-forward in ex08.
- L47: TL-24 "Reconciliation", whole page (≈ 25 min). Fit: a checklist of why paper fills and backtest results differ (data, modelling, brokerage) for ex09.

## Unverified candidates
- Stooq CSV endpoint (`https://stooq.com/q/d/l/?s=<ticker>.us&i=d`):
  - On 2026-11-18 it returned a JavaScript browser-verification / proof-of-work page, not CSV, on both .com and .pl.
  - A community report (TL-07) says an API key has been required since March 2026.
  - It cannot be relied on as the keyless fallback in PLAN Step 3.
- Tiingo pricing page (https://www.tiingo.com/about/pricing and /pricing) is rendered client-side and showed no content to the fetcher. Limits were instead verified from Tiingo's official `llms-full.txt` (TL-08).
- WRDS "Adjusted Prices for Stock Splits and Dividends" support article — it redirected to a WRDS login wall, so the content could not be seen.
- CRSP "Calculations & Index Methodologies" PDF (crsp.org) — the fetch returned empty text, so no section could be verified.
- Brown et al. (1992) on the OUP site (academic.oup.com) — HTTP 403 (Cloudflare). Only the UMD-hosted copy was read.
- backtrader as a teaching tool — it exists, but there has been no release or commit since 2023-04-19 (F-TL-15). Not recommended for new learners.
- VectorBT PRO — a paid membership with private docs; contents not verifiable without paying. Not needed for this curriculum.

## Unverified