# Writer context (shared facts for Wave C writers)

Read this together with `research-notes/PLAN.md` (Step 4 = fixed rules, Step 6 = chapter template and writer rules), `research-notes/lesson-map.md` (the Read and Watch choice for every lesson) and the relevant `research-notes/<area>.md` files (verified facts, with numbers).

## Hard rules (brief §5, §8, §15)
- Never invent resources, chapters, pages, timestamps, statistics or URLs. Cite only catalog IDs that exist in `trading-plan/04_resources_catalog.md`.
- Chapter files may cite only IDs whose Status is `Verified`. Partially verified items must not appear in chapter files at all; mention them in reference files only if useful, and label them.
- Every factual claim (regulation, tax, fees, empirical findings, statistics) carries a catalog-ID citation. Use the numbers from the `## Verified facts` sections of the research notes. Do not use numbers from memory.
- Write in your own words. Do not quote long passages. No hype, no profit claims, no "you will make". Never present backtest or paper results as predictions. State limitations wherever results appear.
- Never tell the learner to trade real money. "Not trading" is a valid outcome.
- This is education, not financial, tax or legal advice.
- Audience: a motivated beginner, Python beginner-to-intermediate, living in Germany, €5,000 realistic capital, US large-cap stocks, long-only, self-paced. Plain English. Short sentences.

## Link conventions
- From a chapter file (`trading-plan/02_chapters/chNN-….md`):
  - catalog: `[BK-12](../04_resources_catalog.md#bk-12)` (lowercase anchor)
  - images: `![alt](../images/x.png)`
  - exercises: `../exercises/ex02_returns_volatility.py`
  - sheets: `../sheets/x.xlsx`
  - other docs: `../07_paper_trading_protocol.md`
- From top-level files (`trading-plan/NN_….md`): `[BK-12](04_resources_catalog.md#bk-12)`, `images/x.png`, `exercises/…`, `sheets/…`.
- Only link files that exist or will exist in the final layout (PLAN.md "Final layout"). The files `01_…` through `12_…` and `unverified_candidates.md` will all exist.
- Link the exercise file path in text as a Markdown link where useful, e.g. ``[`ex02`](../exercises/ex02_returns_volatility.py)``.

## Chapter template details (must match `scripts/check-plan.ts`)
- Lesson heading: `## Lesson K — <topic>` (em dash, K = global lesson number 1–70).
- Each lesson must contain, in this order, these exact bold labels:
  `**Objective:**`, `**Learning outcomes:**`, `**Difficulty:**`, `**Notes (≈ N min):**`, `**Read (≈ N min):**`, `**Watch / Listen (optional, ≈ N min):**`, `**Exercise (≈ N min):**`, `**Trading practice (≈ N min):**`, `**Journal prompt (≈ N min):**`, `**Total time:** N min   **Sources verified on:** 2026-11-18`, `**Suggested date:** <Wkd DD Mon YYYY>`.
- Time labels are parsed with `/\*\*([^*]+?) \((optional, )?≈ (\d+) min\):\*\*/g`. Write them exactly like `**Read (≈ 35 min):**`. The `≈` character is required, there is a space before `(`, and `min):**` closes the label. Only the Watch/Listen label carries `optional, `. Total time = the sum of the other five labels. Use `≈ 0 min` when an item is "none".
- Do not put any other `(≈ N min)` bold labels before the `### Notes` heading of a lesson. Inside the Notes text, never use the pattern `**Something (≈ N min):**`.
- Budgets: positions 1–5 ≤ 90, position 6 ≤ 180, position 7 ≤ 30, chapter total ≤ 660. Position = (K − 1) mod 7 + 1. Recommended splits are in `lesson-map.md`.
- `**Learning outcomes:**` lists LO IDs such as `LO2, LO6`. LO1–LO10 are defined in brief §4.
- `**Difficulty:**` is one of Beginner / Intermediate / Advanced.
- Suggested date of lesson n = Wed 18 Nov 2026 + (n − 1) days, e.g. L1 `Wed 18 Nov 2026`, L22 `Wed 09 Dec 2026`, L70 `Tue 26 Jan 2027`. Use a 3-letter weekday and a two-digit day.
- Every chapter starts with `# Chapter N — <Theme>`, then `## Overview` containing: one paragraph; `**Learning objectives:**`; `**Milestone:**`; `**Difficulty:**`; `**Time summary:**` followed by a table `| Lesson | Core min | Optional min |` with one row per lesson and a total row.
- Each lesson has `### Notes` (250–450 words, with citations) and may have `### Optional deep dive`.
- The h2 headings in a chapter file are exactly `## Overview` plus the 7 `## Lesson K — …` headings. No other h2 headings: use h3 or lower for anything else. The website shows the h2s as sections.
- Read lines in positions 1–5 cite at least one non-AV catalog ID, or the literal text `none — no verified resource` (only L46).
- From Lesson 22 on, `**Trading practice**` is a real task (≥ 10 min on rebalance days, otherwise a short monitoring task) and links `../07_paper_trading_protocol.md`.
- Chapters 1 and 10 must include the brief §8 honesty content (base rates, edge decay, leverage and margin risk with no leverage used here, paper-trading limits, "you may decide not to trade real money", education not advice, no predictions) and link `../11_base_rates_and_risks.md`.

## Fixed trading rules — copy verbatim from PLAN.md Step 4
S1, journal columns, go-live defaults and the platform rule are in PLAN.md Step 4. Do not change any numbers.

## Computed calendar facts (verified against OF-09/OF-10/OF-11/OF-13)
- Market closures in the window: Thu 26 Nov 2026 (Thanksgiving), Fri 25 Dec 2026, Fri 01 Jan 2027, Mon 18 Jan 2027 (MLK), Mon 15 Feb 2027 (Washington's Birthday). Early closes at 1:00 p.m. ET: Fri 27 Nov 2026 and Thu 24 Dec 2026. There is no early close on 31 Dec 2026.
- FOMC: 8–9 Dec 2026 (with Summary of Economic Projections); 26–27 Jan 2027 (OF-13).
- S1 paper rebalance dates, counting 20 NYSE trading days from the first paper trade on Wed 09 Dec 2026 (L22): **Wed 09 Dec 2026** (signal; orders for Thu 10 Dec), **Fri 08 Jan 2027** (signal; orders for Mon 11 Jan), **Mon 08 Feb 2027** (after L70). The count skips 25 Dec and 01 Jan.
- Note: the first rebalance (09 Dec 2026) falls on the second day of the December FOMC meeting. Say only that it is an FOMC day (OF-13). Do not state an announcement time, because it was not verified.
- Forced time exit for an entry on Thu 10 Dec 2026: counting 30 NYSE trading days (with 25 Dec, 01 Jan and 18 Jan closed), the exit signal comes at the close of Tue 26 Jan 2027 and the exit fills at the open of Wed 27 Jan 2027, one day after L70. So by L70 the only closed trades are those stopped out and those that left the top 10 at the 08 Jan rebalance. Expect roughly 0–6 closed trades by L70, plus up to 5 time exits on 27 Jan, so about 3–10 in total by the end of January. Say plainly that this is far too few to prove anything.
- With $5,000 and 0.75 % risk ($37.50 per trade), one share of a high-priced, volatile stock can exceed the risk budget or the 20 % cap. Example from the real-data `ex05` run on 2026-11-17 data: LLY (close $1,415.55, ATR(20) $46.92) → 0 shares; ABBV → 2 shares. Some top-5 names will be skipped for this reason. That is a real constraint of a small account.

## Exercise facts (all scripts tested on 2026-11-18; see exercises/TEST_LOG.md)
- Run: `cd trading-plan/exercises && uv sync && uv run python <script> [--synthetic]`. All 12 scripts pass in synthetic and real mode.
- Cell titles (cite exactly, e.g. "`ex02` Part C — Annualised volatility"):
  - ex01_setup_check.py: Part A — Versions; Part B — Load SPY; Part C — Plot. Output `output/ex01_spy.png`.
  - ex02_returns_volatility.py: Part A — Load prices; Part B — Simple vs log returns; Part C — Annualised volatility; Part D — Distribution shape and fat tails; Part E — Autocorrelation (is yesterday informative about today?); Part F — Drawdowns; Part G — Expectancy and small samples; Part H — Save results. Outputs `output/ex02_stats.csv`, `output/ex02_returns_hist.png`. Self-check (synthetic): estimated vol within 10 % of 0.30; log returns add up to the total log return within 1e-9.
  - ex03_position_sizing.py: Part A — Fixed-fractional sizing by hand; Part B — ATR-based stops and sizes for real (or synthetic) stocks; Part C — Kelly and fractional Kelly; Part D — Portfolio heat; Part E — Save. Self-check: 5000 × 1 % / (50 − 47.5) = 20 shares; Kelly(0.55, 1) = 0.10; heat of 5 × 0.75 % = 3.75 %.
  - ex04_risk_of_ruin.py: Part A — A trade-outcome model in R (45 % wins at +1.8R, losses −1R, expectancy +0.26R); Part B — Fixed-fractional equity paths and their drawdowns; Part C — Plot; Part D — Check against the gambler's-ruin formula (p = 0.53, lose 30 % before gaining 30 % at 3 % fixed bets: formula 0.2312 vs simulation 0.2298). Outputs `output/ex04_risk_of_ruin.csv/png`.
  - ex05_strategy_signals.py: Part A — Load data; Part B — Signal definitions (all use data up to and including day t only); Part C — Today's S1 candidates with entry limit, ATR stop and size for $5,000; Part D — Save; Part E — Look-ahead test: cutting off the future must not change the past. Output `output/ex05_candidates.csv`.
  - ex06_backtest_v1.py: Part A — Load data; Part B — Run S1 with costs; Part C — Metrics; Part D — Plots; Part E — Save; Part F — Sanity tests every backtest should pass. Outputs `output/ex06_metrics.json`, `ex06_trades.csv`, `ex06_equity.png`.
  - ex07_backtestingpy_compare.py: Part A — Load SPY; Part B — Vectorised version (whole columns at once); Part C — Event-driven version with backtesting.py (one bar at a time); Part D — Compare and save. Synthetic run: 0.03 percentage-point difference with fill-at-close; fill-at-next-open differs more.
  - ex08_validation.py: Part A — Load data and define the parameter grid; Part B — In-sample / out-of-sample split; Part C — Parameter sensitivity heatmap (in-sample Sharpe); Part D — Walk-forward: pick on 3 years, trade the next year, roll forward; Part E — Deflated Sharpe ratio: correcting for the number of trials; Part F — Monte Carlo on trades: what drawdowns could the same trades produce?; Part G — Regimes: how does S1 do when SPY is above vs below its 200-day average?; Part H — Control experiment: searching through pure noise; Part I — Save. Output `output/ex08_validation.json`.
  - ex09_paper_vs_backtest.py: Part A — Load the journal; Part B — Process statistics; Part C — Where does the paper mean R sit in the backtest's distribution?; Part D — Save. Flag `--journal PATH`.
  - ex10_bias_audit.py: Part A — Load the journal; Part B — Disposition effect: do you hold losers longer than winners?; Part C — Which emotions come with rule breaches?; Part D — Behaviour after wins vs after losses; Part E — Save.
  - ex11_portfolio_risk.py: Part A — Load data and current holdings; Part B — Correlation: recent (60 days) vs longer (1 year); Part C — Sector exposure of open positions (valued at fill price); Part D — Stress windows for SPY and the S1 backtest; Part E — Save.
  - ex12_final_report.py: Part A — Load earlier results; Part B — Automatic go-live items (defaults from 10_go_live_checklist.md); Part C — Write the report. Output `output/final_report.md`.
- Real-data run on 2026-11-18 (data to 2026-11-17). This is an illustration of what the learner may see, not a forecast. The numbers change as data change.
  - S1 2005-01-03 → 2026-11-17 with costs: total return +93.5 %, CAGR 3.1 %, annual vol 8.5 %, Sharpe 0.40, max drawdown −17.0 %, 624 trades, win rate 49.5 %, payoff 1.36, expectancy +0.18 R, average hold 23 trading days, fees $1,248.
  - SPY buy-and-hold over the same period: +804.5 %, max drawdown −55.2 %.
  - ex08: best in-sample parameters lookback 189 / top_n 5; walk-forward Sharpe 0.50; deflated Sharpe ratio 0.87 (below 0.95, so not convincing); bootstrapped 95th-percentile max drawdown over 100 trades −15.1 %.
  - Caveats to repeat: survivorship-biased universe (today's large caps), free adjusted data, no earnings rule simulated, stops checked on closes.
- Sample journal `sheets/sample_trade_journal.csv` (FICTIONAL): 12 trades, 9 closed, adherence 10/12 = 83.3 %, mean R −0.20, total R −1.82, realised max drawdown −3.66 %, winners' median hold 30.5 days vs losers' 7 days. Breaches: T05 ignored its stop (hoped for a rebound); T08 took profit early. So the sample yields "not yet".
- Sheets: `sheets/trade_journal_template.csv` (header only), `sheets/sample_trade_journal.csv`, `sheets/position_sizing_calculator.xlsx` (sheet "Calculator": inputs B3:B9, method 1 fixed-fractional, method 2 ATR stop, 8-row heat table E3:I15, Kelly block E18:F23), `sheets/paper_trading_fallback.xlsx` (sheets Rules, Positions, Closed trades, Weekly review).
- Images (`trading-plan/images/`): `order-lifecycle.svg` (L1), `stop-vs-stop-limit-gap.svg` (L2), `fat-tails-vs-normal.png` (L9), `small-sample-expectancy.png` (L12), `kelly-growth-curve.png` (L17), `drawdown-recovery.png` and `risk-of-ruin-vs-risk-per-trade.png` (L19), `overfitting-is-vs-oos.png` (L39). All figures are generated from synthetic data (seed 42); say so in the caption.

## Platform decision (from research-notes/platforms.md "Recommendation note")
- Primary: Alpaca paper (Paper Only Account). Anyone globally can sign up with an email; no KYC or deposit; initial capital can be set to $5,000 when creating a new paper account (PF-01; the $5,000 setting comes from PF-06 and PF-07, which are Partially verified, so confirm at signup). IEX-only data in the basic feed (PF-04). Paper fills ignore dividends, fees, market impact and latency (PF-01). Margin buying power must be ignored.
- Backup: IBKR paper. It requires a funded live account first (PF-08, PF-09). The IBKR Free Trial needs no funding but has delayed data and no API (PF-10).
- Fallback: `sheets/paper_trading_fallback.xlsx` with end-of-day prices.
- Other options: QuantConnect paper needs a paid live node (PF-26/PF-27); TradingView paper has no GTC and no API (PF-20, PF-23); Webull EU has no personal API paper account (PF-30–PF-32); Saxo offers a 20-day demo (PF-33/PF-34; note PF-33 is Partially verified).
