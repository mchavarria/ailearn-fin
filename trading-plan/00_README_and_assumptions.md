# README and assumptions

A self-paced, 70-lesson course in quantitative swing trading (positions held about 4–6 weeks). It covers market mechanics, statistics, risk, strategy research, backtesting, validation, paper trading, psychology and a final go / not yet / no decision. Every external resource was checked on 2026-11-18 and is listed in [04_resources_catalog.md](04_resources_catalog.md).

> **Education only.** This course is not financial, tax or legal advice, and it does not tell you to trade real money. Backtest and paper results describe the past under stated assumptions and are never predictions. For decisions about your own money and taxes, consider a licensed financial advisor and a German tax professional (Steuerberater). Deciding not to trade real money is a valid and respected outcome ([11_base_rates_and_risks.md](11_base_rates_and_risks.md)).

## 1. Assumptions and parameters

| Parameter | Value used | Status |
|---|---|---|
| Physical location and tax residency | Germany (learner, 18 Nov 2026). Tax content is a module you can replace if you move abroad ([L66](02_chapters/ch10-consolidation-and-go-live.md)) | Confirmed |
| Start date | Wed 18 Nov 2026 | Confirmed |
| Pace | Self-paced, organised by topic chapters. Dates are suggestions only ([01_plan_overview.md](01_plan_overview.md)) | Confirmed |
| Realistic capital | €5,000. The paper account uses a **$5,000 USD notional**, and FX is ignored for simplicity ([L3](02_chapters/ch01-foundations-and-setup.md), [L67](02_chapters/ch10-consolidation-and-go-live.md)) | Confirmed |
| Python level | Beginner to intermediate. Exercises are `.py` files with `# %%` cells | Confirmed |
| Trading style | Rules-based swing trading, holds up to 30 trading days (strategy S1, [07_paper_trading_protocol.md](07_paper_trading_protocol.md)) | Fixed by the brief |
| Market | US large-cap stocks. SPY is used only as a data filter for the market regime | Default |
| Instruments | Stocks, long only. No leverage, no shorting, no options (awareness only) | **[CONFIRM]** |
| Paper platform | Alpaca paper (primary), IBKR paper (backup), spreadsheet fallback ([05_platform_comparison.md](05_platform_comparison.md)) | Chosen by rule; confirm at signup that a German address is accepted |
| Risk defaults | 0.75 % risk per trade, at most 5 positions, at most 20 % of equity per position, heat ≤ 4 %, kill-switch at −10 % from peak | Learner-editable defaults |
| Resource budget | Free first. Paid books show a price and a library route | **[CONFIRM]** |
| Language | English resources. Some German official pages are used for German tax and BaFin topics | **[CONFIRM]** |
| Time budget | About 90 min per study lesson, about 3 h per project lesson, about 30 min per light review | Default from the brief |

## 2. Open [CONFIRM] items

Change any of these and the rest of the plan still works:

- **Long-only stocks.** If you want ETFs, note that EU retail clients usually cannot buy US-domiciled ETFs such as SPY because no KID exists for them ([OF-19](04_resources_catalog.md#of-19), [OF-20](04_resources_catalog.md#of-20)). UCITS equivalents would be needed. Shorting and options stay out of scope.
- **Free-resource budget.** Several reads are paid books (BK-05, BK-07, BK-09, BK-11). Each lesson lists a free legal route (library), and most lessons are fully free.
- **English only.** German official sources are used where only they exist (EStG, BaFin). Their key points are summarised in English in the lessons.
- **Alpaca signup from Germany.** The docs say "anyone globally" ([PF-01](04_resources_catalog.md#pf-01)) but do not name Germany. Confirm at signup. If it fails, use the backup or the fallback ([05_platform_comparison.md](05_platform_comparison.md)).

## 3. Departures from the brief

- **Topic chapters instead of dated week files.** The learner asked for a structure that does not depend on dates. So the two files `02_daily_plan_weeks_01-05.md` and `03_daily_plan_weeks_06-10.md` from brief §12 are replaced by ten chapter files in [`02_chapters/`](02_chapters/ch01-foundations-and-setup.md), with seven lessons each. The `03_` slot is unused. Each lesson keeps every field of the brief's daily format (§7.2), plus learning outcomes, difficulty and a suggested date.
- **Dates are suggestions.** Lesson *n* is suggested for 18 Nov 2026 + (n − 1) days, so L1 falls on Wed 18 Nov 2026 and L70 on Tue 26 Jan 2027. That runs every day of the week, and the weekly rhythm of the brief is kept by position in the chapter, not by weekday ([01_plan_overview.md](01_plan_overview.md)). Only the paper-trading actions follow the real market calendar.
- **Paper capital in USD.** The paper account is $5,000 USD notional, which stands in for €5,000. FX costs and currency effects on German taxable gains are taught separately ([L3](02_chapters/ch01-foundations-and-setup.md), [L66](02_chapters/ch10-consolidation-and-go-live.md)).
- **Quizzes and the final exam are in one file** ([09_quizzes_and_answer_keys.md](09_quizzes_and_answer_keys.md)), as in §12. They are taken in each chapter's project lesson.

## 4. How to use this plan

- **Read in the browser.** From the repository root run `bun install`, then `bun run dev`, and open <http://localhost:3000>. The left sidebar lists the chapters as accordions, with lessons underneath. Tick a lesson, or press "Mark complete" under its heading. Progress is saved in your browser (localStorage), so keep using the same address and port.
- **Or read the Markdown directly.** Start with [01_plan_overview.md](01_plan_overview.md), then [Chapter 1](02_chapters/ch01-foundations-and-setup.md).
- **Exercises.** Open a terminal in `trading-plan/exercises` and run `uv sync`, then `uv run python run_all.py --synthetic`. Open the `exNN_*.py` files in VS Code to run them cell by cell ([exercises/README.md](exercises/README.md)).
- **Paper trading** starts in Lesson 22. Follow [07_paper_trading_protocol.md](07_paper_trading_protocol.md) and log every trade with [08_trade_journal_template.md](08_trade_journal_template.md).
- **Reference files:**
  - [04 resources catalog](04_resources_catalog.md)
  - [05 platforms](05_platform_comparison.md)
  - [06 data and tools](06_data_and_tools.md)
  - [10 go-live checklist](10_go_live_checklist.md)
  - [11 base rates and risks](11_base_rates_and_risks.md)
  - [12 glossary](12_glossary.md)
  - [unverified candidates](unverified_candidates.md)
- **Spreadsheets:**
  - [position_sizing_calculator.xlsx](sheets/position_sizing_calculator.xlsx)
  - [paper_trading_fallback.xlsx](sheets/paper_trading_fallback.xlsx)
  - [trade_journal_template.csv](sheets/trade_journal_template.csv)
  - [sample_trade_journal.csv](sheets/sample_trade_journal.csv) (fictional)

## 5. Quality checks (brief §14)

Status as of 2026-11-18. `bun run check` (`scripts/check-plan.ts`) automates the structural checks. Its last run reported 70 lessons in 10 chapters, chapter core totals of 521–635 minutes (cap 660), LO1–LO10 all covered, 0 errors, and 1 warning (L46).

- [x] **Every resource in the lessons is in the catalog with `Status = Verified`.** The checker fails if a chapter cites an ID that is missing or not `Verified`. One lesson has no verified resource and says so: **L46 Journaling and weekly review** (`none — no verified resource`; it uses the course's own protocol and journal files).
- [x] **Every URL was fetched during the research run.** Each catalog row records its access date (2026-11-18). Paywalled items are marked in the Cost column. Items that failed (dead links, login walls, 403/404) are in [unverified_candidates.md](unverified_candidates.md). One example: Stooq's CSV endpoint now shows a browser check instead of data ([TL-06](04_resources_catalog.md#tl-06)).
- [x] **No lesson exceeds its time budget, and the chapter totals are correct.** The checker sums every non-optional `(≈ N min)` label and compares the sum with `Total time`. It also enforces the caps: positions 1–5 ≤ 90 minutes, position 6 ≤ 180, position 7 ≤ 30, and each chapter ≤ 660 ([01_plan_overview.md](01_plan_overview.md)).
- [x] **Every learning outcome LO1–LO10 is covered.** The lesson numbers for each outcome are listed in [01_plan_overview.md](01_plan_overview.md#learning-outcome-coverage).
- [x] **Exercises were run.** All 12 exercises and both tools pass in synthetic mode and on real data (Python 3.12.12, 2026-11-18). The log is [exercises/TEST_LOG.md](exercises/TEST_LOG.md). Real-mode results depend on that day's free data.
- [x] **Regulatory, tax and platform claims have two sources, with access dates.** The paired sources are recorded in `research-notes/official.md` and `research-notes/platforms.md` ("Verified facts"). Where only one source exists, this is stated: FOMC dates come from the Fed alone, and the church-tax rates per state come from one Tier 3 source ([OF-29](04_resources_catalog.md#of-29), Partially verified).
- [x] **Market holidays and early closes were verified against the official calendar.** Sources: NYSE ([OF-09](04_resources_catalog.md#of-09)), Nasdaq for 2026 ([OF-10](04_resources_catalog.md#of-10)), and NYSE Group's announcement for 2027 ([OF-11](04_resources_catalog.md#of-11)). Nasdaq's 2027 calendar was not yet published, so recheck it in December 2026.
- [x] **The base-rates section is honest, and the go-live checklist can return "not yet".** It defaults to "not yet", because only about 3–10 paper trades will be closed by late January 2027 ([10_go_live_checklist.md](10_go_live_checklist.md)).
- [x] **No claim of guaranteed or expected profits appears anywhere.** A text search of every Markdown file for "guarantee", "guaranteed returns", "you will make" and "passive income" found only warnings, such as "a stop is not a guaranteed exit price".
- [x] **Open questions and assumptions are listed at the top of this README.** See sections 1–2.

### Known limitations
- The backtest universe is 40 of today's large US companies, which is survivorship-biased ([exercises/README.md](exercises/README.md)). Free Yahoo data are for personal use only ([TL-03](04_resources_catalog.md#tl-03)). S1's earnings rule is not simulated in the backtest.
- Paper fills are optimistic: no market impact, and on Alpaca no dividends ([PF-01](04_resources_catalog.md#pf-01)).
- US pattern-day-trader rules are being replaced by intraday margin standards that took effect on 4 June 2026. Brokers may phase them in until 20 October 2027 ([OF-05](04_resources_catalog.md#of-05), [OF-06](04_resources_catalog.md#of-06)). This does not affect S1, which uses multi-week holds and a cash account.
- German tax rules were checked against the current law text on 2026-11-18 ([OF-23](04_resources_catalog.md#of-23)–[OF-30](04_resources_catalog.md#of-30)). Tax law changes, so recheck before filing.
