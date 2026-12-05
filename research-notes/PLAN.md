# Quant swing-trading learning plan + Bun reader site

## Context
Run the research brief `quant-swing-trading-plan-agent-brief.md` (repo root; read it fully before starting — §5 source rules, §7 curriculum, §8 honesty, §9 platforms, §10 go-live, §12 deliverables, §14 QA, §15 hard rules are all binding). Output: a verified, cited 70-lesson curriculum as Markdown under `trading-plan/`, plus runnable Python exercises, spreadsheets, and images, and a small Bun + TypeScript website. The site lists chapters as accordions in a left sidebar, with sections underneath, and keeps reading progress in `localStorage`.

Confirmed learner parameters (user answers, 18 Nov 2026):
- Physically based in Germany; tax residency Germany.
- Start date Wed **18 Nov 2026**. Learning is **self-paced**: the curriculum is organised by topic chapters, not dated weeks. Dates appear only in a suggested calendar.
- Realistic capital €5,000.
- Python level: beginner-to-intermediate.
- Exercises are `.py` files with `# %%` cells.
- Other brief defaults stand: US equities and ETFs, long-only; free resources preferred; English.

Repo state: `/Users/miguelangelchavarria/Dev/finlearn` is an empty git repo (branch `main`, no commits) that holds only the brief. Toolchain verified: bun 1.4.0, uv 0.9.7, system python 3.14.

## Final layout
```
README.md                       # how to run the site + exercises (short)
package.json, tsconfig.json, .gitignore, bun.lock
src/server.ts                   # Bun.serve
src/content.ts                  # toc, rendering, link rewriting, safe path resolve
src/content.test.ts
src/__fixtures__/plan/...       # tiny md tree for tests
src/client/index.html, app.ts, progress.ts, progress.test.ts, styles.css
scripts/check-plan.ts           # automated §14 checks
research-notes/                 # audit trail, not rendered: <area>.md, lesson-map.md, quiz-chNN.md
trading-plan/
  00_README_and_assumptions.md
  01_plan_overview.md
  02_chapters/ch01-foundations-and-setup.md … ch10-consolidation-and-go-live.md
  04_resources_catalog.md
  05_platform_comparison.md
  06_data_and_tools.md
  07_paper_trading_protocol.md
  08_trade_journal_template.md
  09_quizzes_and_answer_keys.md
  10_go_live_checklist.md
  11_base_rates_and_risks.md
  12_glossary.md
  unverified_candidates.md
  images/*.png, *.svg
  sheets/*.csv, *.xlsx
  exercises/ (uv project; see Step 3)
```
This deliberately departs from §12: the two date-based files `02_daily_plan_weeks_01-05.md` and `03_daily_plan_weeks_06-10.md` are replaced by ten topic chapter files in `02_chapters/`, at the user's request. The `03_` slot stays unused. `00_README` must state this departure.

Chapter file slugs (exact):
`ch01-foundations-and-setup`, `ch02-returns-statistics-volatility`, `ch03-risk-and-position-sizing`, `ch04-strategy-families`, `ch05-backtesting`, `ch06-validation-and-overfitting`, `ch07-process-and-execution`, `ch08-psychology-and-discipline`, `ch09-portfolio-level-thinking`, `ch10-consolidation-and-go-live`.

## Approach

### Step 0 — Scaffold (main agent)
- `.gitignore` covers: `node_modules/`, `trading-plan/exercises/.venv/`, `trading-plan/exercises/data/cache/`, `trading-plan/exercises/output/`, `__pycache__/`, `.DS_Store`.
- Create these empty directories: `research-notes/`, `trading-plan/02_chapters/`, `trading-plan/images/`, `trading-plan/sheets/`, `trading-plan/exercises/`.

### Step 1 — Wave A: spawn 8 subagents in one `task` batch
They are independent. Each one receives the brief path and this plan file (copy this plan into `research-notes/PLAN.md` first, so subagents can read it from the repo). No agent runs repo-wide checks mid-flight.

#### 1a. Six research agents (web_search + read only; write only their own `research-notes/<area>.md`)
Shared rules for every research agent:
- Apply brief §5.1 to every item. Fetch the page during this run and record the access date.
- Never invent chapters, page numbers, timestamps, or statistics.
- A book's chapters may be cited only if a table of contents was actually seen (publisher page, Google Books, O'Reilly/Wiley listing, or the author's site). If no TOC was seen, mark the book `Partially verified`.
- Every empirical, regulatory, tax, or fee claim needs ≥2 independent sources, one of them Tier 1 where possible (§5.4).
- Note file format:
  ```
  # <Area> research notes
  ## Catalog rows
  | ID | Title | Author/Host | Type | Tier | URL/ISBN | Date | Cost | Duration/Pages | Chapters/Timestamps used | Learning outcome(s) | Why chosen | Conflicts of interest | Cross-checked by | Verified on | Status |
  ## Verified facts
  - F-<PREFIX>-NN: <fact in own words, with numbers exactly as in source> — sources: <ID> <URL> (accessed YYYY-MM-DD); <ID2> …
  ## Lesson coverage
  - L08: <ID> <chapter/section> (≈ N min reading) — fit note
  ## Unverified candidates
  - <name> — <reason>
  ```
- IDs use one area prefix and a two-digit counter, so parallel agents cannot collide.
- In each ID's first table cell, write `<a id="<lowercase-id>"></a>` followed by the ID, e.g. `<a id="bk-01"></a>BK-01`.
- Coverage must address the 70-lesson list in Step 5. Lessons in positions 1–5 of each chapter need ≥1 Tier 1/2 read that fits in ≤45 min (specify exact chapters, sections, or page ranges).

| Agent | File / prefix | Scope (seed items from brief §13 must be verified or rejected) |
|---|---|---|
| BooksResearch | `books.md` / `BK-` | Carver *Systematic Trading* & *Leveraged Trading*; Clenow *Following the Trend* & *Stocks on the Move*; Chan *Quantitative Trading*; Aronson *Evidence-Based TA*; Tharp; Kaufman; López de Prado *AFML* (optional deep dive); Schwager *Market Wizards*; Kahneman *Thinking, Fast and Slow*. Also look for **free legal** Tier 2 texts for stats/Python (e.g. *Python for Data Analysis* 3rd ed. open-access web edition, OpenIntro Statistics); verify these too. Record ISBN, edition, publisher URL, price, and the legal free route (library / sample / author site). |
| PapersResearch | `papers.md` / `PA-` | Base rates: Barber & Odean 2000 "Trading Is Hazardous…"; Barber, Lee, Liu & Odean (Taiwan day traders); Chague, De-Losso & Giovannetti (Brazil). Strategies: Jegadeesh & Titman 1993; Moskowitz, Ooi & Pedersen 2012; Hurst, Ooi & Pedersen trend century; short-term reversal (Jegadeesh 1990 / Lehmann 1990); PEAD (Bernard & Thomas); Daniel & Moskowitz momentum crashes. Validation: Harvey, Liu & Zhu 2016; Bailey & López de Prado DSR 2014 and PBO; Sullivan, Timmermann & White 1999; Lo 2002 Sharpe statistics. Decay: McLean & Pontiff 2016. Behaviour: Kahneman & Tversky 1979; Odean 1998 disposition; Barber & Odean 2008 attention. Record DOI, journal, year, and an open-access URL (SSRN/NBER/author) if one exists. Facts: headline findings with exact numbers from abstracts or tables seen. |
| OfficialResearch | `official.md` / `OF-` | SEC Investor.gov order types, margin, short sale; FINRA margin, current **PDT rule status** (verify whether the 2025–26 amendment proposals took effect), US T+1 settlement; **NYSE holidays and early closes for 18 Nov 2026 – 28 Feb 2027** from nyse.com plus a second source (Nasdaq/Cboe); FOMC 2026/2027 meeting dates (federalreserve.gov); an official earnings-calendar source; BaFin investor education; ESMA (incl. CFD retail-loss disclosures as base-rate evidence); PRIIPs Regulation (EU) 1286/2014 KID rule and whether EU retail can buy US-domiciled ETFs (EUR-Lex + BaFin or broker docs); EU T+1 timetable. German tax: EStG §20 (incl. the share-loss offsetting restriction), §32d, §43a, Sparerpauschbetrag, Solidaritätszuschlag, church tax, Verlustverrechnungstopf, plus current status of the derivatives loss-limit rule (gesetze-im-internet.de + BMF/BZSt). Write the tax facts so they can be swapped out if the learner moves abroad. |
| PlatformsResearch | `platforms.md` / `PF-` | Alpaca paper, IBKR paper (and LYNX if relevant for DE), TradingView paper, Schwab thinkorswim paperMoney, QuantConnect paper, Webull paper; add any EU-available demo account found (e.g. Saxo). For each platform, record every §9 field **for a German resident**: free?, KYC/deposit needed, markets, order types, shorting, API, data delay, reset rules, configurable virtual capital, fill simulation, restrictions. Also collect **live** German-broker awareness facts (fees, FX, US-stock access, tax-reporting "steuereinfach") for ≥3 brokers. |
| DataToolsResearch | `tools.md` / `TL-` | yfinance (latest version/date, and Yahoo terms: personal use, no redistribution); Stooq CSV endpoint (does it work without a key today?); Tiingo and Alpha Vantage free tiers; FRED; pandas/numpy/matplotlib/scipy/statsmodels docs; **backtesting.py** (last release date, license, Python 3.12 support); vectorbt (OSS vs PRO), backtrader (maintenance), QuantConnect LEAN; uv install docs; VS Code Python/Jupyter `# %%` cell support. Data-quality facts: adjusted vs. raw prices, survivorship bias in current-constituent lists. |
| CoursesMediaResearch | `courses-media.md` / `CO-` (university courses, Tier 2) and `AV-` (Tier 3 video/podcast) | MIT OCW (e.g. 18.S096 Topics in Mathematics with Applications in Finance, 15.401), Coursera/edX from accredited universities (e.g. Yale "Financial Markets"), free audit status. Tier 3: **specific** episodes or videos only (Flirting with Models, Top Traders Unplugged, Better System Trader, Chat With Traders, conference talks by Harvey or López de Prado), each with title, speaker, date, URL, and duration; timestamps only if a transcript or chapter list was seen. At most 1 AV item per chapter. |

#### 1b. WebsiteBuilder agent: owns everything outside `trading-plan/` and `research-notes/` (spec in Step 2)
#### 1c. ExercisesBuilder agent: owns `trading-plan/exercises/`, `trading-plan/sheets/`, `trading-plan/images/` (spec in Step 3)

### Step 2 — Website (WebsiteBuilder)
Zero runtime dependencies. Markdown rendering uses the built-in `Bun.markdown.html(md, { headings: { ids: true } })`. This was verified on bun 1.4.0: it supports GFM tables and task lists, generates slug ids (`"Day 1 — Mon"` → `day-1-mon`, duplicates get `-1`), and passes raw HTML through (`<details>`, `<a id>`). Link rewriting uses the built-in `HTMLRewriter`, which was also verified.

- `package.json`:
  - `"name":"finlearn","private":true,"type":"module"`
  - scripts: `dev: "bun --hot src/server.ts"`, `start: "bun src/server.ts"`, `test: "bun test src"`, `check: "bun scripts/check-plan.ts"`
  - devDependency `@types/bun` (install with `bun add -d @types/bun`).
- `tsconfig.json`: Bun defaults plus `"lib":["ESNext","DOM","DOM.Iterable"]`, `"strict":true`, `"noEmit":true`, `"moduleResolution":"bundler"`, `"module":"Preserve"`, `"types":["bun"]`.
- `src/content.ts` exports:
  - `CONTENT_ROOT = path.resolve(import.meta.dir, "../trading-plan")`
  - `type Section = { id: string; title: string }`
  - `type ChapterMeta = { id: string; path: string; title: string; sections: Section[] }`
  - `type Toc = { groups: { title: "Start here" | "Chapters" | "Reference"; chapters: ChapterMeta[] }[] }`
  - `loadToc(root = CONTENT_ROOT): Promise<Toc>`
  - `renderChapter(id: string, root = CONTENT_ROOT): Promise<{ id: string; title: string; html: string } | null>`
  - `rewriteLinks(html: string, chapterPath: string, knownIds: Set<string>): string`
  - `resolveContentPath(root: string, rel: string): string | null`
- `loadToc` / `renderChapter` details:
  - Discover files with `new Bun.Glob("**/*.md")` under root. Exclude anything under `exercises/.venv/`, `exercises/output/`, `exercises/data/`, and `node_modules/`.
  - Chapter `id` = relative POSIX path without `.md`, e.g. `02_chapters/ch03-risk-and-position-sizing`, `exercises/README`.
  - Grouping: `00_*`/`01_*` → "Start here"; `02_chapters/*` → "Chapters"; everything else → "Reference". Within each group, sort by path.
  - Title = text of the first `# ` line; fall back to the filename.
  - Sections = every `<h2 id="…">…</h2>` in the rendered HTML, extracted with the regex `/<h2 id="([^"]+)">([\s\S]*?)<\/h2>/g`. Strip tags from the title and decode `&amp; &lt; &gt; &quot; &#39;`.
  - Read files on every request (no cache) so edits show up live.
- `rewriteLinks` rules (HTMLRewriter):
  - `a[href]` with `http:`, `https:`, or `mailto:` → keep, and add `target="_blank" rel="noopener"`.
  - `#frag` → `#/c/${encodeURIComponent(chapterId)}/${encodeURIComponent(frag)}`.
  - Relative href → split off `#frag`, then resolve with `path.posix.join(path.posix.dirname(chapterPath), href)`:
    - Result escapes root → leave the href and add `class="broken-link"`.
    - Result is a `.md` whose id is in `knownIds` → `#/c/<enc id>[/<enc frag>]`.
    - Anything else → `/files/<resolved>`.
  - `img[src]` relative → `/files/<resolved>`.
- `resolveContentPath`: `path.resolve(root, rel)`. Return `null` unless the result equals root or starts with `root + path.sep`.
- `src/server.ts`:
  - `import index from "./client/index.html"`; `Bun.serve({ port: Number(process.env.PORT ?? 3000), routes: { … } })`. Routes:
    - `"/": index`
    - `"/api/toc"` → `Response.json(await loadToc())`
    - `"/api/chapter"` → reads the query param `id`. Missing or unknown id → `Response.json({ error: "not found" }, { status: 404 })`.
    - `"/files/*"` → `decodeURIComponent(pathname.slice(7))` → `resolveContentPath`. Null or non-existent file (`await Bun.file(p).exists()`) → 404; otherwise `new Response(Bun.file(p))`.
  - Log `Listening on http://localhost:<port>`.
- `src/client/progress.ts` (pure, unit-tested):
  - `STORAGE_KEY = "finlearn:progress:v1"`
  - `type Progress = { version: 1; done: Record<string, string /* ISO date */>; last: { chapter: string; section: string | null } | null }`
  - `emptyProgress()`
  - `parseProgress(raw: string | null): Progress` — invalid JSON or wrong shape → `emptyProgress()`.
  - `sectionKey(chapterId, sectionId) = \`${chapterId}#${sectionId}\``
  - `toggleDone(p, key, now = new Date()): Progress` — immutable.
  - `setLast(p, chapter, section): Progress`
  - `chapterCount(p, ch: { id: string; sections: Section[] }): { done: number; total: number }` — counts only sections that currently exist.
  - `loadProgress(storage: Pick<Storage,"getItem">)`, `saveProgress(storage: Pick<Storage,"setItem">, p)`
- `src/client/app.ts`:
  - Fetch `/api/toc`, then build the sidebar. Per group: an `<h3>`. Per chapter: `<details class="chapter" data-id>` with a `<summary>` containing the title and a `done/total` badge. Per section: `<li>` with a checkbox (toggles done) and a link to `#/c/<enc id>/<enc section>`.
  - Header: overall `N / M sections complete` and a "Reset progress" button (guarded by `confirm()`).
  - Hash router on `hashchange` and initial load:
    - `#/c/<id>[/<section>]`. If there is no hash, use `progress.last`, else the first "Start here" chapter.
    - Fetch the chapter via `/api/chapter?id=<enc id>` (memoise in a `Map`). Put the HTML in `<main>`.
    - Wrap each `table` in `div.table-wrap`. After each `h2`, append a "Mark complete" toggle button bound to the same key as the sidebar checkbox.
    - Open that chapter's `<details>`. Scroll to the section id (or the top of the page).
  - Scroll-spy: an `IntersectionObserver` on `main h2` highlights the active sidebar section. It saves `last` via `setLast` (debounced 500 ms) and updates the hash with `history.replaceState`, so no `hashchange` fires.
  - Every progress change → `saveProgress(localStorage, p)` and re-render the badges.
- `src/client/styles.css`:
  - Two-column layout: sidebar 300px, sticky and scrollable; content max-width 820px.
  - `prefers-color-scheme` light/dark via CSS variables.
  - `.table-wrap { overflow-x: auto }`. Style `details`/`summary` (they also hide quiz answers).
  - Below 800px, the sidebar becomes a toggleable drawer (header button).
  - Done sections get a check style; the active section is highlighted.
- Tests:
  - `src/content.test.ts` uses fixture `src/__fixtures__/plan/`:
    - `00_README_and_assumptions.md`, which links `02_chapters/ch01-x.md#lesson-1-a` and `sheets/t.csv`
    - `02_chapters/ch01-x.md`, with `## Overview`, `## Lesson 1 — A & B`, `## Lesson 1 — A & B` (duplicate) and `![i](../images/f.png)`
    - `exercises/output/skip.md`
  - Assert in `content.test.ts`:
    - groups and order; `skip.md` is excluded
    - section ids `overview`, `lesson-1-a-b`, `lesson-1-a-b-1`; the title is decoded to `Lesson 1 — A & B`
    - the md link becomes `#/c/02_chapters%2Fch01-x/lesson-1-a-b`; the csv link becomes `/files/sheets/t.csv`; the img becomes `/files/images/f.png`
    - `resolveContentPath(root, "../package.json") === null`
    - `renderChapter("nope") === null`
  - `src/client/progress.test.ts`:
    - corrupt JSON → empty
    - toggling twice removes the key
    - `chapterCount` ignores orphan keys
    - a save/load round trip with a `Map`-backed fake storage
- `scripts/check-plan.ts`: automated §14 checks over `trading-plan/` (spec in Step 5). It uses its own parsing, not the server.
- Root `README.md`: covers `bun install`, `bun run dev` (http://localhost:3000), `bun test`, `bun run check`, and the exercises commands from Step 3. It notes that progress lives in the browser's localStorage per origin, so the port must stay the same.

### Step 3 — Exercises, sheets, images (ExercisesBuilder)
- `trading-plan/exercises/` setup:
  - Contents: `pyproject.toml` (`requires-python = "==3.12.*"`) and `.python-version` = `3.12`.
  - Dependencies: `numpy`, `pandas`, `matplotlib`, `scipy`, `statsmodels`, `yfinance`, `openpyxl`, `backtesting`.
  - Commit `uv.lock`. Run with `uv sync` and `uv run python <script>` from that directory.
  - Python 3.12 rather than 3.14, so that numba-free scientific wheels and backtesting.py install cleanly.
- `finlearn/` package:
  - `config.py`:
    - `ACCOUNT_EQUITY = 5000.0`, `ACCOUNT_CCY = "USD"`. The paper account is $5,000 notional; FX is ignored and explained in L3/L67.
    - `RISK_PER_TRADE = 0.0075`, `MAX_POSITIONS = 5`, `MAX_POSITION_PCT = 0.20`, `MAX_HEAT = 0.04`, `KILL_SWITCH_DD = 0.10`.
    - `COMMISSION_PER_ORDER = 1.0`, `SLIPPAGE_BPS = 10`.
    - `START = "2005-01-01"`, `IS_END = "2016-12-31"` (out-of-sample runs from 2017 to the latest data).
  - `data.py`:
    - `load_universe()` reads `data/universe.csv`.
    - `load_prices(tickers, start, end=None)` uses yfinance `download(auto_adjust=True)` → a dict of OHLCV DataFrames. It caches per-ticker CSVs in `data/cache/`. A network failure raises `RuntimeError("Download failed for <ticker>: <reason> — rerun with --synthetic")`; there is no silent fallback.
    - `synthetic_prices(n_tickers, n_days, mu, sigma, seed, t_df=None)` generates OHLCV via GBM, with optional Student-t shocks.
  - `metrics.py`: simple/log returns, annualised vol, max drawdown, CAGR, Sharpe (rf = 0), Sortino, Calmar, win rate, payoff ratio, expectancy in R, probabilistic Sharpe ratio, deflated Sharpe ratio (Bailey & López de Prado 2014 formula).
  - `sizing.py`: `fixed_fractional_shares(equity, risk_pct, entry, stop)`, `atr(df, n=20)`, `atr_shares(equity, risk_pct, entry, atr_value, mult)`, `kelly_fraction(p, b)`, `portfolio_heat(positions)`.
  - `backtest.py`: `run_s1(prices, spy, params, costs) -> (equity: pd.Series, trades: pd.DataFrame)`, which implements S1 (Step 4) as a daily loop.
    - Signals on the close of t; fills at the open of t+1 (`× (1 + slippage)` on buys, `× (1 − slippage)` on sells) plus commission. Stops are checked on the close; a triggered stop exits at the next open.
    - A ticker is eligible only with ≥ 252 bars.
    - Also provide `vector_sma_trend(df, n=200, cost_bps)`, a vectorised single-asset rule, for the ex07 comparison.
  - `journal.py`: loads the journal CSV (columns in Step 4), computes adherence %, realised R stats, slippage vs. planned entry, and the disposition metric (median hold days of winners vs. losers).
- `data/universe.csv` (`ticker,name,sector`), 40 names:
  - Tech/Comm: AAPL, MSFT, NVDA, AMZN, GOOGL, META, AVGO, ORCL, CRM, ADBE, CSCO, AMD
  - Financials: JPM, BAC, WFC, GS, V, MA
  - Health: UNH, JNJ, LLY, MRK, ABBV, PFE
  - Energy: XOM, CVX, COP
  - Staples: PG, KO, PEP, WMT, COST
  - Discretionary: HD, MCD, NKE
  - Industrials: CAT, HON, UNP, GE
  - Utilities: NEE
  - Benchmark/regime filter: SPY, loaded separately.
  - The README must flag this list as survivorship-biased (today's winners).
- Scripts:
  - Every script takes `argparse --synthetic` and writes to `output/`.
  - Cells are marked `# %% Part X — <title>`. Chapter writers will cite these part titles.
  - Each script ends with assertions and prints `SELF-CHECK PASSED: exNN`. In synthetic mode the asserts must test the stated property. In real mode they assert sane shapes and no NaN in the outputs.

| Script | Lessons | Content / self-check |
|---|---|---|
| ex01_setup_check.py | L6 | Print versions; load SPY (synthetic: generated); plot `output/ex01_spy.png`. |
| ex02_returns_volatility.py | L8–L13 (Project 1) | 10 tickers: simple vs. log returns, annualised vol, skew/kurtosis, Jarque-Bera, lag-1..5 autocorrelation (statsmodels), max drawdown, expectancy demo. Synthetic: estimated annual vol within 10% of input sigma; log return sum equals log(P_end/P_start) to 1e-9. |
| ex03_position_sizing.py | L15–L18, L20 | Sizing functions and a heat table. Asserts: equity 5000, risk 1%, entry 50, stop 47.5 → 20 shares; Kelly p=0.55, b=1 → 0.10; heat of 5 × 0.75% = 3.75%. |
| ex04_risk_of_ruin.py | L19–L20 (Project 2) | Monte Carlo of R-multiple sequences: P(drawdown ≥ 30%) vs. risk per trade 0.5–5%, saved as a plot. Asserts: probability non-decreasing in risk %; for ±1R coin flip with fixed-size bets, matches the gambler's-ruin closed form within 0.02. |
| ex05_strategy_signals.py | L22–L27, L44 | Signals for four families (6-1 momentum rank, 200-day trend filter, pullback in uptrend with RSI(2) < 10 above SMA200, 55-day breakout). Real mode: today's S1 candidates with entry limit, ATR stop and shares for $5,000 → `output/ex05_candidates.csv`. Assert: truncating data after date D leaves signals before D unchanged. |
| ex06_backtest_v1.py | L29–L31, L33–L34 (Project 3) | Run S1 with costs; write metrics → `output/ex06_metrics.json`, trades → csv, equity png. Asserts: no-look-ahead truncation test; doubling costs lowers final equity; zero-signal run has flat equity. |
| ex07_backtestingpy_compare.py | L32 | SMA200 trend on SPY: own vectorised vs. backtesting.py. Assert total returns within 2 percentage points (synthetic). If backtesting.py fails to install or run, drop this script, keep the vectorised half in ex06 Part "vectorised vs event-driven", and log the reason in `research-notes/tools.md` "Unverified". |
| ex08_validation.py | L36–L41 (Project 4) | IS/OOS split; walk-forward over lookback {63, 126, 189, 252} × top_n {3, 5, 8}; sensitivity heatmap png; bootstrap of trade R → drawdown distribution; DSR; regime split (SPY above/below SMA200) → `output/ex08_validation.json`. Asserts: DSR decreases as the number of trials increases; on pure-noise synthetic data, the best-of-N in-sample Sharpe exceeds its mean OOS Sharpe. |
| ex09_paper_vs_backtest.py | L47–L48, L64 | Read a journal CSV (default `../sheets/sample_trade_journal.csv`, `--journal` flag) → adherence %, realised R, slippage, percentile of paper mean R within the bootstrap distribution from ex08 (or from sample trades if that output is missing) → `output/ex09_paper_stats.json`. Asserts on the sample journal: exact adherence and closed-trade count computed by hand when writing the sample. |
| ex10_bias_audit.py | L50–L55 | From the journal: disposition metric, rule breaches by emotion tag, trades after losses vs. after wins. Asserts on the sample with hand-computed values. |
| ex11_portfolio_risk.py | L57–L62 | Correlation matrix of current holdings/universe (60-day vs. 1-year), sector exposure, stress windows 2008-09-01→2008-11-30, 2020-02-19→2020-03-23, 2022-01-03→2022-10-12 for SPY and the S1 equity curve. Synthetic assert: correlation matrix symmetric with unit diagonal. |
| ex12_final_report.py | L64, L69 | Assemble `output/final_report.md` from the ex06/ex08/ex09 JSON. Auto-evaluate the computable go-live items (closed trades ≥ 20, adherence ≥ 90%, kill-switch not hit); all others read `LEARNER TO COMPLETE`. |

- `tools/build_sheets.py` (openpyxl) writes into `../sheets/`:
  - `trade_journal_template.csv`: header only, columns from Step 4.
  - `sample_trade_journal.csv`: 12 rows, file-level first row comment is not allowed in CSV, so add a `data_note` column whose value is `FICTIONAL SAMPLE`.
  - `position_sizing_calculator.xlsx`: input cells for equity, risk %, entry, stop, ATR, ATR multiple and max position %, with formulas for both sizing methods; an 8-row heat table; a Kelly block.
  - `paper_trading_fallback.xlsx`: sheets `Rules`, `Positions` (manual EOD close → formula for unrealised P&L and R), `Closed trades`, `Weekly review`.
- `tools/make_figures.py` (seed 42, synthetic only, so no data-licence issue) writes into `../images/`:
  - `fat-tails-vs-normal.png`
  - `drawdown-recovery.png`
  - `kelly-growth-curve.png` (p = 0.55, b = 1; mark full and half Kelly)
  - `risk-of-ruin-vs-risk-per-trade.png`
  - `small-sample-expectancy.png` (win-rate spread after 10/30/100 trades, true p = 0.5)
  - `overfitting-is-vs-oos.png`
- Hand-write `images/order-lifecycle.svg` (trader → broker → venue/market maker → clearing → T+1 settlement) and `images/stop-vs-stop-limit-gap.svg` (a gap through the stop: the stop fills lower, the stop-limit stays unfilled). Use a white background rect, grays, and one accent colour.
- `run_all.py [--synthetic|--real]`:
  - Runs each `exNN` via `subprocess` (`sys.executable`, 600 s timeout each), then both tools.
  - Upserts the matching mode section of `TEST_LOG.md`: date, Python version, package versions via `importlib.metadata`, PASS/FAIL per script, and the stderr tail for failures.
  - Exit 1 on any failure.
- `exercises/README.md`:
  - How to run (`uv sync`; `uv run python run_all.py --synthetic`; open the files in VS Code for cell mode).
  - A table of scripts with their lessons and **tested status taken from TEST_LOG.md**. Real-mode failures are marked "untested (real data)" with the reason.
  - Data limitations: adjusted prices, survivorship bias, Yahoo terms (personal use).
- ExercisesBuilder runs both `run_all.py --synthetic` and `run_all.py --real` before finishing.
  - If yfinance fails in real mode: try adding `source="stooq"` to `load_prices`, using the CSV endpoint `https://stooq.com/q/d/l/?s=<ticker>.us&i=d`.
  - If that fails too, leave real mode documented as untested.

### Step 4 — Fixed trading rules used across exercises, protocol, and chapters
These are learner-editable defaults. Every writer copies them verbatim from here.
- **Strategy S1 (paper-traded from L22)**:
  - Universe: `data/universe.csv`.
  - Regime: new entries only if SPY close > SMA200.
  - Every 20 trading days, starting from the first paper trade: rank the universe by the 126-day return, skipping the last 5 days. Target the top 5.
  - Entry: a limit order at signal close × 1.005, DAY time-in-force, placed before the next open; unfilled → skip.
  - Initial stop: entry − 2.5 × ATR(20), as a GTC stop order.
  - Size: min(0.75% equity / stop distance, 20% equity / price) whole shares.
  - Exits:
    - stop hit;
    - at a rebalance, the name has dropped out of the top 10;
    - forced exit after 30 trading days (≈ 6 weeks; re-entry allowed at the next rebalance if the name is still top 5);
    - before earnings unless the position is ≥ +1R. No new entry if earnings fall within 5 trading days.
  - Limits: max 5 positions, heat ≤ 4%. Kill-switch: paper equity −10% from peak → no new entries, then review.
  - Expected paper rebalance dates if paper trading starts 2026-12-09 (L22 on the suggested calendar): 2026-12-09 and 2027-01-08. Recompute against the verified NYSE calendar. Expected closed trades by L70: ≈ 3–10. State this honestly.
- **Journal columns** (CSV, `08_…md`, xlsx, and `journal.py` must match exactly):
  `trade_id,strategy,ticker,setup,signal_date,entry_date,planned_entry,fill_price,shares,initial_stop,planned_risk,exit_rule,exit_date,exit_price,exit_reason,fees,r_multiple,rule_followed,rule_breach_note,emotion_entry,emotion_exit,earnings_in_hold,notes,data_note`
- **Go-live defaults (10_go_live_checklist.md)**:
  - ≥ 90% of exercises done; final exam ≥ 24/30.
  - Per-trade risk ≤ 0.75%; heat ≤ 4%; kill-switch −10%.
  - ≥ 20 closed paper trades with rule adherence ≥ 90%. This is expected to *not* be met by L70, so the default outcome is "not yet — continue paper trading S1 until 20 closed trades". Say so.
  - Micro-live plan: 25% of intended capital (€1,250), risk 0.5% per trade, max 3 positions. Scale to 50% only after 20 live trades with adherence ≥ 90% and drawdown < 10%. Pause at −10% from peak; stop and do a full review at −20%.
  - Each default needs a one-line justification. Outcomes: `go (micro-size)` / `not yet` / `no`.
- **Platform recommendation rule (05)**:
  - Primary = Alpaca paper if a paper-only signup from Germany is verified; else IBKR paper.
  - Backup = the next verified platform with US stocks plus an API.
  - Fallback = `sheets/paper_trading_fallback.xlsx` with EOD prices.
  - If virtual capital cannot be set to $5,000, size every trade off a $5,000 notional tracked in the journal and ignore the excess buying power.

### Step 5 — Integrate research (main agent, after Wave A)
1. Merge every `## Catalog rows` table into `trading-plan/04_resources_catalog.md`:
   - The schema header comes from brief §12.
   - One `##` section per type: Books, Papers, Official & regulatory, University courses, Data & tools, Platforms, Video & podcasts (optional). Keep the IDs; sort by ID.
   - Put a short intro on the verification standard and tiers above the tables.
2. Merge all `## Unverified candidates` into `trading-plan/unverified_candidates.md` (grouped by area, with reasons).
3. Write `research-notes/lesson-map.md`: for each of the 70 lessons, the chosen Read (catalog ID + exact chapter/section + minutes) and the optional Watch/Listen (AV ID or none).
   - Rules: positions 1–5 use a Verified Tier 1/2 item that fits the budget, preferring free items. Positions 6–7 may be `none`.
   - If no Verified item exists for a lesson, write `none — no verified resource (see unverified_candidates.md)`. List these lessons for the README.

Lesson list (chapter = 7 lessons; position 6 = project + quiz ≤ 180 min; position 7 = light review ≤ 30 min; positions 1–5 ≤ 90 min):
- **Ch1 Foundations & setup**:
  - L1 How a trade travels (exchanges, brokers, market makers, routing, T+1)
  - L2 Order types, time-in-force, gaps
  - L3 Costs: spread, commission, FX, slippage, liquidity
  - L4 Margin, leverage, short selling (awareness; why no leverage here)
  - L5 Base rates of retail traders; swing vs. other styles; education-not-advice
  - L6 Project: environment (uv, ex01), paper account opened (per 05), glossary v1, Quiz 1
  - L7 Light review
- **Ch2 Returns, statistics & volatility**:
  - L8 Simple vs. log returns, compounding
  - L9 Distributions and fat tails
  - L10 Volatility estimation and clustering
  - L11 Autocorrelation and random-walk tests
  - L12 Expectancy, win rate vs. payoff, small samples
  - L13 Project 1 (ex02) + drawdown, Quiz 2
  - L14 Light review
- **Ch3 Risk & position sizing**:
  - L15 R-multiples and stop-loss types
  - L16 Fixed-fractional and ATR sizing
  - L17 Kelly and fractional Kelly
  - L18 Portfolio heat, correlation, gap/earnings risk
  - L19 Risk of ruin and drawdown math
  - L20 Project 2 (ex03, ex04, xlsx), draft risk rules, Quiz 3
  - L21 Light review
- **Ch4 Strategy families for 4–6 weeks**:
  - L22 Time-series momentum/trend + write S1 rules + **first paper trades**
  - L23 Cross-sectional momentum/relative strength
  - L24 Pullback-in-uptrend and short-term reversal
  - L25 Breakouts; post-earnings drift (awareness)
  - L26 Why edges exist and decay
  - L27 Project: one-page spec per family (ex05), trades logged, Quiz 4
  - L28 Light review + journal check
- **Ch5 Backtesting**:
  - L29 Data, adjustments, free-source limits
  - L30 Look-ahead and survivorship bias
  - L31 Cost and slippage modelling
  - L32 Vectorised vs. event-driven (ex07)
  - L33 Metrics
  - L34 Project 3 (ex06), Quiz 5
  - L35 Light review
- **Ch6 Validation & overfitting**:
  - L36 IS/OOS and walk-forward
  - L37 Parameter sensitivity
  - L38 Multiple testing and data snooping
  - L39 Backtest overfitting, PBO, deflated Sharpe
  - L40 Monte Carlo on trades; regimes
  - L41 Project 4 (ex08) "evidence or noise?", Quiz 6
  - L42 Light review
- **Ch7 Process & execution**:
  - L43 Trading plan v1
  - L44 Pre-trade checklist and screening (ex05 real mode)
  - L45 Event calendar: earnings, FOMC, holidays/early closes
  - L46 Journaling and weekly review
  - L47 Paper fills vs. backtest (ex09)
  - L48 Project: plan v1 + journal review, Quiz 7
  - L49 Light review
- **Ch8 Psychology & discipline**:
  - L50 Prospect theory, loss aversion
  - L51 Disposition effect
  - L52 Overconfidence and over-trading
  - L53 Recency, FOMO, attention
  - L54 Rule adherence, process vs. outcome, losing streaks
  - L55 Project: bias self-audit (ex10), Quiz 8
  - L56 Light review
- **Ch9 Portfolio-level thinking**:
  - L57 Diversification and correlation in practice
  - L58 Exposure limits and concentration
  - L59 Market-regime filters
  - L60 Drawdown management and kill-switch
  - L61 Attribution and stress tests (2008/2020/2022)
  - L62 Project: portfolio risk report (ex11) + updated rules, Quiz 9
  - L63 Light review
- **Ch10 Consolidation & go-live**:
  - L64 Honest performance report, paper vs. backtest (ex09, ex12)
  - L65 Regulation awareness (BaFin/ESMA, PRIIPs/US ETFs, PDT status, settlement)
  - L66 German tax awareness (modular for a move abroad)
  - L67 Broker selection for Germany
  - L68 Base rates revisited; micro-live plan or "not yet" plan
  - L69 Project 5: final report (ex12), go-live checklist, **Final exam**
  - L70 Light: decision memo and next steps

Image placement:
- L1 `order-lifecycle.svg`
- L2 `stop-vs-stop-limit-gap.svg`
- L9 `fat-tails-vs-normal.png`
- L12 `small-sample-expectancy.png`
- L17 `kelly-growth-curve.png`
- L19 `drawdown-recovery.png` + `risk-of-ruin-vs-risk-per-trade.png`
- L39 `overfitting-is-vs-oos.png`

### Step 6 — Wave C: spawn 7 writer agents in one batch
Inputs for all writers:
- Paths: brief, `research-notes/PLAN.md`, `research-notes/*.md`, `lesson-map.md`, `04_resources_catalog.md`, the exercise scripts (cite their real `# %% Part` titles), `images/`, `sheets/`.

Rules for all writers:
- Write in your own words; no long quotes.
- Every factual claim cites a catalog ID as a link `[BK-03](../04_resources_catalog.md#bk-03)`; from top-level files the path is `04_resources_catalog.md#bk-03`.
- Do not add new resources. If one is truly needed, verify it per §5.1 and append it to the relevant `research-notes/<area>.md`, with the next free ID for that prefix, and to `04_resources_catalog.md`.
- No hype; no profit claims; state limitations wherever results appear.

Chapter file template (exact):
```
# Chapter N — <Theme>

## Overview
<one paragraph> 
**Learning objectives:** LOx — …; LOy — …
**Milestone:** …
**Difficulty:** …
**Time summary:** <table: Lesson | Core min | Optional min; total core ≤ 660>

## Lesson K — <topic>
**Objective:** …
**Learning outcomes:** LO2, LO6
**Difficulty:** Beginner | Intermediate | Advanced
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [ID](../04_resources_catalog.md#id) *Title*, Author — <chapter/section> — <ISBN/URL> — <cost; free legal route>
**Watch / Listen (optional, ≈ 20 min):** [AV-..](…) … | none
**Exercise (≈ 30 min):** `exercises/exNN_….py` Part X — task; expected output file; self-check
**Trading practice (≈ 0 min):** none | task (from L22 on)
**Journal prompt (≈ 5 min):** …
**Total time:** 80 min   **Sources verified on:** YYYY-MM-DD
**Suggested date:** <weekday DD Mon YYYY>

### Notes
<250–450 words; citations; images via ![alt](../images/x.png)>

### Optional deep dive
<optional; never counted>
```
- Total = the sum of every `(≈ N min)` label that is not marked `optional`.
- Suggested date of lesson n = 2026-11-18 + (n − 1) days.
- From L22 on, trading practice is mandatory and references `07_paper_trading_protocol.md`.
- Ch1 and Ch10 must carry the §8 honesty content and link `11_base_rates_and_risks.md`.

Writer agents:
1. ChapterWriter-A: ch01, ch02.
2. ChapterWriter-B: ch03, ch04.
3. ChapterWriter-C: ch05, ch06.
4. ChapterWriter-D: ch07, ch08.
5. ChapterWriter-E: ch09, ch10.
   - Each chapter writer also writes `research-notes/quiz-chNN.md`: 10 questions (mix of multiple choice and short calculation) tied to that chapter's lessons, with answers in `<details><summary>Answer</summary>\n\n…\n\n</details>`. Writer E writes the quiz for ch01–ch09 only, plus `research-notes/final-exam.md`: 30 questions spanning LO1–LO10, pass mark 24.
6. ReferenceWriter-1: `05_platform_comparison.md` (table, recommendation per the Step 4 rule, setup steps with verified links, fallback), `06_data_and_tools.md` (environment setup, data-source table with terms and limits, library choice rationale), `07_paper_trading_protocol.md` (S1 rules verbatim, capital, pre-trade checklist, per-trade journal requirements, weekly review template, backtest comparison, holiday/early-close table, expected trade count), `08_trade_journal_template.md` (column definitions, links to the csv/xlsx, one worked fictional example).
7. ReferenceWriter-2: `10_go_live_checklist.md` (Step 4 defaults with justifications; returns "not yet" with a concrete next-step list), `11_base_rates_and_risks.md` (§8 sections: retail outcomes, edge decay, leverage/margin, paper-trading limits, "not trading is valid", education not advice, implications; ≥ 2 sources per empirical claim), `12_glossary.md` (`## A`… letter sections; every term links the lesson that introduces it).

### Step 7 — Assemble (main agent)
- `09_quizzes_and_answer_keys.md`:
  - `# Quizzes and answer keys`
  - Then `## Quiz 1 — <theme>` … `## Quiz 9`, then `## Final exam`, copied from `research-notes/quiz-*.md` and `final-exam.md`.
  - Each quiz ends with a "What I still don't understand" prompt.
- `01_plan_overview.md` contains:
  - the chapter summary table (theme, LOs, milestone, core minutes);
  - the LO coverage table (lesson numbers, from `bun run check -- --json`);
  - the suggested calendar table (L1–L70 with dates 2026-11-18 → 2027-01-26; mark position-6 lessons "needs ~3 h");
  - the verified NYSE closures and early closes in the window, cited with OF IDs;
  - an explanation of the time budget (weekdays 90 / project 180 / light 30 per chapter cycle; self-paced).
- `00_README_and_assumptions.md` contains:
  1. the assumptions/parameters table, at the top;
  2. remaining `[CONFIRM]` items (long-only instruments, free-resource budget, English);
  3. the departures from the brief (topic chapters instead of dated week files; dates are suggestions; paper account $5,000 USD notional);
  4. how to use the site and files;
  5. the §14 checklist, ticked with evidence (check-script output summary, `exercises/TEST_LOG.md`, lessons that have no verified resource);
  6. the education-not-advice disclaimer.

### `scripts/check-plan.ts` spec (written by WebsiteBuilder in Step 2)
It parses `trading-plan/` and exits 1 on any error. Checks:
1. Exactly 10 files in `02_chapters/`. Lessons are numbered 1–70 consecutively, with lessons 7(c−1)+1 … 7c in chapter c.
2. Each lesson has all of these labels: `**Objective:**`, `**Learning outcomes:**`, `**Difficulty:**`, `**Notes (`, `**Read (`, `**Watch / Listen (`, `**Exercise (`, `**Trading practice (`, `**Journal prompt (`, `**Total time:**`, `**Sources verified on:**`, `**Suggested date:**`.
3. Time: parse labels with `/\*\*([^*]+?) \((optional, )?≈ (\d+) min\):\*\*/g`. The sum of the non-optional values must equal `**Total time:** N min`. Budget by position: 1–5 ≤ 90, 6 ≤ 180, 7 ≤ 30. Chapter total ≤ 660.
4. Catalog IDs (`/\b(BK|PA|OF|CO|TL|PF|AV)-\d{2}\b/`) used anywhere in `trading-plan/**/*.md` must exist in `04_resources_catalog.md`. IDs used in chapter files must have Status `Verified`. Read lines in positions 1–5 cite ≥ 1 non-AV ID, or the literal `none — no verified resource`, which counts as a warning, not an error.
5. LO1–LO10 are each covered by ≥ 1 lesson.
6. Suggested date = 2026-11-18 + (n − 1).
7. Every relative link in all md files resolves to an existing file.

Output: a human summary, or JSON with `--json`, containing `{ lessons, chapters: [{ id, coreMinutes }], loCoverage: { LO1: [n…] }, warnings, errors }`.

## Critical files & anchors
- `quant-swing-trading-plan-agent-brief.md`: §5.1, §5.4, §7.2, §8, §10, §14, §15 are binding for all content agents.
- `src/content.ts`: `loadToc` / `rewriteLinks`. The hash route format `#/c/<encodeURIComponent(id)>/<encodeURIComponent(section)>` must match `app.ts` exactly.
- `src/client/progress.ts`: `STORAGE_KEY` and the `sectionKey` format. Changing either orphans saved progress.
- `trading-plan/exercises/finlearn/backtest.py`: `run_s1`. The t+1-open execution is the look-ahead guarantee that ex05/ex06 assert.
- `scripts/check-plan.ts`: the time-label regex. Its format must match the chapter template exactly.

## Verification
Run from the repo root unless stated otherwise.
1. `bun install && bun test` → all of `content.test.ts` and `progress.test.ts` pass.
2. `bun run check` → exit 0; it reports 70 lessons, 10 chapters each ≤ 660 core minutes, and LO1–LO10 covered. Any `none — no verified resource` warnings are listed in `00_README`.
3. In `trading-plan/exercises`: `uv sync && uv run python run_all.py --synthetic` → every script prints `SELF-CHECK PASSED` and exits 0. Then `uv run python run_all.py --real` → PASS, or failures documented as untested in `exercises/README.md`. `TEST_LOG.md` contains both sections.
4. Start the server with `PORT=3000 bun run start` (as a long-lived service named `finlearn-site`, ready on port 3000), then:
   - `curl -s localhost:3000/api/toc | jq '.groups | map(.title)'` → `["Start here","Chapters","Reference"]`
   - `curl -s localhost:3000/api/toc | jq '.groups[1].chapters | length, (map(.sections | length) | unique)'` → `10` and `[8]` (Overview + 7 lessons)
   - `curl -s 'localhost:3000/api/chapter?id=02_chapters%2Fch03-risk-and-position-sizing' | jq -r .html | grep -c '#/c/04_resources_catalog/'` → ≥ 1
   - `curl -sI localhost:3000/files/images/kelly-growth-curve.png` → 200, `image/png`
   - `curl -s -o /dev/null -w '%{http_code}' 'localhost:3000/files/..%2Fpackage.json'` → 404
   - `curl -s -o /dev/null -w '%{http_code}' 'localhost:3000/api/chapter?id=nope'` → 404
   - `curl -s localhost:3000/` → HTML that references the bundled client script
5. Manual UI acceptance is left to the user; per the user's preference, take no screenshots or browser captures. Steps for the user: open http://localhost:3000, expand a chapter, click a lesson, mark it complete, reload → the checkmark and last position persist.
6. Spot-check honesty with grep over `trading-plan/`: no matches for `guarantee|guaranteed returns|you will make|passive income`, except inside text that warns against them.

## Assumptions & contingencies
- The schedule is self-paced: the user said chapter structure must not depend on time. The suggested calendar lives only in `01_plan_overview.md` and on the per-lesson `Suggested date` line. If the user wants dates removed entirely, delete the `Suggested date` label and check 6.
- The paper account uses a $5,000 USD notional for €5,000 capital (FX ignored for simplicity; explained in L3/L67).
- Instruments: US large-cap stocks, long-only. ETFs appear only as the SPY regime filter, because PRIIPs may block US ETFs for EU retail investors. Lesson L65 states the verified status.
- If a seed platform cannot be verified for Germany, it moves to `unverified_candidates.md`, and the Step 4 recommendation rule picks the next option.
- If research finds no verified free source for a lesson, the lesson uses `none — no verified resource`, and its Notes say so. A source is never fabricated.
