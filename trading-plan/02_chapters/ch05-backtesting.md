# Chapter 5 — Backtesting

## Overview
A backtest replays a written rule over past prices to show how the rule would have behaved under the assumptions you set. It describes the past. It is never a forecast. In this chapter you build the first full backtest of strategy S1 with costs ([`ex06`](../exercises/ex06_backtest_v1.py)). You learn how free price data are adjusted and what they leave out. You learn the two classic ways a backtest can cheat: look-ahead bias and survivorship bias. You compare a vectorised engine with an event-driven one on a simple rule ([`ex07`](../exercises/ex07_backtestingpy_compare.py)), and you define the metrics you will report. Paper trading of S1 keeps running alongside the lessons. The next rebalance signal is on Fri 08 Jan 2027, so between 16 and 22 Dec 2026 the daily task is to watch your stops and keep the journal up to date ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)).

**Learning objectives:** LO5 — build a costed backtest of S1 in Python that avoids look-ahead bias and states its survivorship bias; LO2 — compute and interpret CAGR, volatility, Sharpe, Sortino, Calmar, maximum drawdown, win rate, payoff ratio and expectancy; LO6 — say what one backtest can and cannot show; LO7 — keep the daily paper-trading routine for S1.

**Milestone:** `ex06` passes its self-check in synthetic and real mode. You have written a one-page "Backtest report v1" for S1 that lists every limitation and compares S1 honestly with SPY buy-and-hold. Quiz 5 is done.

**Difficulty:** Intermediate

**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L29 Data, adjustments and free-source limits | 86 | 0 |
| L30 Look-ahead and survivorship bias | 87 | 0 |
| L31 Cost and slippage modelling | 80 | 0 |
| L32 Vectorised vs event-driven backtests | 85 | 0 |
| L33 Performance metrics | 86 | 7 |
| L34 Project 3: S1 backtest v1 + Quiz 5 | 165 | 0 |
| L35 Light review | 30 | 0 |
| **Total** | **619** | **7** |

### Paper-trading calendar for this chapter
| Date | Market (NYSE) | S1 task |
|---|---|---|
| Wed 16 – Fri 18 Dec 2026 | Normal sessions | Daily check of stops and journal |
| Sat 19 – Sun 20 Dec 2026 | Closed (weekend) | Weekly review; prepare for the holiday weeks |
| Mon 21 – Tue 22 Dec 2026 | Normal sessions | Daily check of stops and journal |
| Thu 24 Dec 2026 | Early close at 1:00 p.m. ET ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)) | Check after the shortened session (Chapter 6) |
| Fri 25 Dec 2026 | Closed ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)) | Not a trading day; do not count it (Chapter 6) |
| Fri 08 Jan 2027 | Normal session | Next S1 rebalance signal; orders for Mon 11 Jan |

## Lesson 29 — Data, adjustments and free-source limits
**Objective:** Explain how adjusted prices are built, what they are good for, and what free data sources allow and leave out.

**Learning outcomes:** LO5, LO2

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 31 min):** [TL-02](../04_resources_catalog.md#tl-02) *Price adjustment*, yfinance project docs — whole page (≈ 3 min) — https://ranaroussi.github.io/yfinance/advanced/price_adjustment.html — free; [TL-05](../04_resources_catalog.md#tl-05) *What is the adjusted close? (SLN28256)*, Yahoo Help — "Multipliers" and "Sample calculation" (≈ 8 min) — https://help.yahoo.com/kb/SLN28256.html — free; [TL-01](../04_resources_catalog.md#tl-01) *yfinance README*, Ran Aroussi — "IMPORTANT" disclaimer box and "Legal Stuff", together with [TL-03](../04_resources_catalog.md#tl-03) *Yahoo Terms of Service*, Yahoo — §2.4 items 9–10, §2.5, §2.8 (≈ 15 min together) — https://github.com/ranaroussi/yfinance and https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html — free; [TL-08](../04_resources_catalog.md#tl-08) *Tiingo plans and limits*, Tiingo — plan-types and limits tables (≈ 5 min) — https://www.tiingo.com/llms-full.txt — free

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex06`](../exercises/ex06_backtest_v1.py) Part A — Load data. From `trading-plan/exercises`, run `uv run python ex06_backtest_v1.py --synthetic`, then run it again without `--synthetic`. Then open the file in VS Code, run Part A as a cell, and print `prices["AAPL"].head()` and `prices["AAPL"].tail()`. Check that there is no "Adj Close" column. Next, work out by hand the dividend multiplier for Yahoo's example ($0.08 dividend, $24.96 previous close). Expected output: the line `<N> stocks, <first date> → <last date>`, plus the files `output/ex06_metrics.json`, `ex06_trades.csv` and `ex06_equity.png` from the full run. Self-check: your multiplier is 0.9968, and the script ends with `SELF-CHECK PASSED: ex06`.

**Trading practice (≈ 15 min):** Do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md) after the US close. For each open S1 position, compare the close with the initial stop, confirm the GTC stop order is still active, and log any fill in the journal. Update paper equity and its running peak. The kill-switch blocks new entries once equity is 10 % below the peak. If you hold no positions, log "no open positions" and still update equity. No rebalance happens before the signal on Fri 08 Jan 2027.

**Journal prompt (≈ 5 min):** Which numbers in my backtest come from prices that never actually traded? Which S1 rule would behave differently on raw prices?

**Total time:** 86 min   **Sources verified on:** 2026-11-18

**Suggested date:** Wed 16 Dec 2026

### Notes
Every backtest in this course runs on free daily data from Yahoo Finance, loaded with yfinance. [`finlearn/data.py`](../exercises/finlearn/data.py) calls `download(auto_adjust=True)`. With that setting, Open, High, Low and Close are all adjusted for splits and dividends, and there is no separate "Adj Close" column ([TL-02](../04_resources_catalog.md#tl-02), [TL-01](../04_resources_catalog.md#tl-01)).

**How the adjustment works.** Yahoo multiplies older prices by factors and says it follows CRSP standards ([TL-05](../04_resources_catalog.md#tl-05)). A 2-for-1 split multiplies every earlier price by 0.5. A dividend multiplies every earlier price by 1 − dividend / previous close. Yahoo's own example, a $0.08 dividend against a $24.96 close, gives 0.9968. Alpha Vantage adjusts the same way and also offers raw data ([TL-10](../04_resources_catalog.md#tl-10)).

**What this means for you.**
- Adjusted returns include dividends. That is what you want for return maths.
- An adjusted price from 2005 is not a price anyone paid. A rule based on price levels, such as "only stocks under $20", would use a number nobody knew at the time. QuantConnect cites a study in which a low-price portfolio looked far better ranked on adjusted prices than on raw ones ([TL-21](../04_resources_catalog.md#tl-21), [TL-25](../04_resources_catalog.md#tl-25)).
- Rule of thumb: rank and filter on what was knowable then, and use adjusted series for return maths ([TL-21](../04_resources_catalog.md#tl-21)). S1 ranks on returns and sets stops with ATR in proportion to price, so it is less exposed. Even so, share counts and whole-share rounding in the early years differ from what you could really have bought. That last point comes from reading the code. It has not been measured.

**Terms of use.** yfinance is not affiliated with Yahoo and says the Yahoo API is meant for personal use ([TL-01](../04_resources_catalog.md#tl-01)). Yahoo's terms forbid automated collection without permission, building a substitute database, commercial use and redistribution ([TL-03](../04_resources_catalog.md#tl-03), §2.4 items 9–10, §2.5, §2.8). So use the data for study only, and never share or commit the cached CSVs in `exercises/data/cache/`.

**Other free sources have hard limits.** Tiingo's free Starter plan allows 500 unique symbols a month, 50 requests an hour and 1,000 a day, for internal or personal use ([TL-08](../04_resources_catalog.md#tl-08)). Alpha Vantage's free key allows 25 requests a day ([TL-10](../04_resources_catalog.md#tl-10)). Sources that failed verification in this run, including the Stooq CSV endpoint, are listed in [unverified_candidates.md](../unverified_candidates.md).

**What free data do not give you:** delisted companies, past index membership and earnings dates. Lesson 30 shows why the first two matter. The third is why the S1 backtest cannot simulate the earnings rule.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, *Quantitative Trading* (rev. 2nd ed.), Ch.3 "Finding and Using Historical Databases" (pp. 40–47). Paid; borrow it from a library.

## Lesson 30 — Look-ahead and survivorship bias
**Objective:** Recognise look-ahead and survivorship bias, test for the first, and state the second honestly for the S1 universe.

**Learning outcomes:** LO5, LO6

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 32 min):** [TL-21](../04_resources_catalog.md#tl-21) *Research Guide*, QuantConnect docs — "Look-ahead Bias" and "Survivorship Bias" (≈ 12 min) — https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/research-guide — free; [TL-30](../04_resources_catalog.md#tl-30) *Survivorship Bias in Performance Studies*, Brown, Goetzmann, Ibbotson & Ross (1992), *Review of Financial Studies* 5(4) — abstract and introduction, pp. 553–555 (≈ 20 min) — https://terpconnect.umd.edu/~wermers/ftpsite/FAME/Brown_Goetzmann_Ibbotson_Ross.pdf — free copy on a university faculty site

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex06`](../exercises/ex06_backtest_v1.py) Part F — Sanity tests every backtest should pass. Run the script and read test 1: it removes all data after a cut-off date, reruns S1, and compares the two equity curves before the cut. Then read the docstring at the top of [`finlearn/backtest.py`](../exercises/finlearn/backtest.py) and write down the line that guarantees no look-ahead. Last, open [`data/universe.csv`](../exercises/data/universe.csv) and write one sentence on how the 40 names were chosen. Expected output: `max equity difference before <date> with future removed: 0.0`. Self-check: the assertion `lookahead_gap == 0.0` passes, and the script prints `SELF-CHECK PASSED: ex06`.

**Trading practice (≈ 15 min):** Do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): check closes against stops, confirm the GTC stops, update equity and its peak. Also look up the next earnings date of each holding on the company's investor-relations page and record it in the journal, as the protocol describes. S1 exits before earnings unless the position is at least +1R.

**Journal prompt (≈ 5 min):** Name one way my S1 backtest could still be cheating even though the truncation test passes.

**Total time:** 87 min   **Sources verified on:** 2026-11-18

**Suggested date:** Thu 17 Dec 2026

### Notes
**Look-ahead bias** means a backtest uses information that was not available when the decision was made ([TL-21](../04_resources_catalog.md#tl-21)). Typical forms:
- computing a signal from the close of day t and filling at that same close;
- using a whole-sample statistic, such as a mean over all years, inside a rule;
- filtering on adjusted price levels (Lesson 29);
- choosing the universe with today's knowledge (survivorship, below).

The course engine `run_s1` decides at the close of day t and executes at the open of day t+1. Stops are checked on the close, and a triggered stop exits at the next open, gap included. `ex05` Part E and `ex06` Part F check this by cutting off the future and confirming that nothing before the cut changes. The test is useful but narrow. It catches code that reads future bars. It cannot catch a universe picked in 2026 or a rule chosen because you already knew how the 2010s went.

**Survivorship bias** means testing only on securities that survived to the end of the sample ([TL-21](../04_resources_catalog.md#tl-21)). QuantConnect warns that a backtest on today's index members will "most likely" beat the index, because past laggards were removed and winners added. In a study it cites, a low-volatility result even reversed sign between point-in-time and current S&P 500 members ([TL-21](../04_resources_catalog.md#tl-21)). Brown, Goetzmann, Ibbotson and Ross show that a sample cut down to survivors can create the appearance of predictable performance where none exists ([TL-30](../04_resources_catalog.md#tl-30)). Shumway finds that correct delisting returns are missing for most stocks delisted for negative reasons since 1962 in the main US research database, and that the missing returns are large ([TL-29](../04_resources_catalog.md#tl-29)).

**What this means for S1.** `universe.csv` lists 40 of today's large caps. In 2005 several of them were smaller, and companies that shrank, merged or failed since then are not in the list. A momentum rule that buys recent winners from a list of future winners has a head start that nobody had in real time. So every S1 backtest number in this course is probably too good, by an amount we cannot measure with free data. The proper fix is point-in-time membership lists that include delisted stocks. Those are paid data and outside this course. We accept the bias and state it every time a result appears.

### Optional deep dive
[TL-29](../04_resources_catalog.md#tl-29) Shumway (1997), "The Delisting Bias in CRSP Data", abstract (free via BYU ScholarsArchive). [BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.3 "Are the Data Survivorship-Bias Free?" (pp. 44–46) and "Look-Ahead Bias" (pp. 58–59); paid, library.

## Lesson 31 — Cost and slippage modelling
**Objective:** Model commissions and slippage explicitly, list what a simple cost model misses, and measure how much costs change the S1 result.

**Learning outcomes:** LO5, LO1

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 25 min):** [TL-22](../04_resources_catalog.md#tl-22) *Slippage — Key Concepts*, QuantConnect docs — "Introduction", "Factors Impacting Slippage", "Default Behavior" (≈ 12 min) — https://www.quantconnect.com/docs/v2/writing-algorithms/reality-modeling/slippage/key-concepts — free; [TL-24](../04_resources_catalog.md#tl-24) *Reconciliation*, QuantConnect docs — "Differences From Modeling" (≈ 13 min) — https://www.quantconnect.com/docs/v2/cloud-platform/live-trading/reconciliation — free

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex06`](../exercises/ex06_backtest_v1.py) Part B — Run S1 with costs, then Part F test 2 (costs ×2). Note the printed cost line and the two final-equity figures. In a new cell, work out the round-trip cost of a $1,000 position and of a $500 position under the course defaults in [`config.py`](../exercises/finlearn/config.py). Then divide `total_fees` in `output/ex06_metrics.json` by `n_trades`. Expected output: `Costs: $1.00 per order + 10 bps slippage per fill` and `final equity: costs ×1 …, costs ×2 …`. Self-check: the costs ×2 equity is lower (the script asserts this), your round trips come to $4.00 (0.40 %) and $3.00 (0.60 %), and fees per trade come to $2.00.

**Trading practice (≈ 15 min):** Do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Then, for each entry fill from Thu 10 Dec, compare `fill_price` with `planned_entry` and with the signal-day close. Write both differences in basis points in `notes`. These are your first real slippage data points.

**Journal prompt (≈ 5 min):** Is the $1 + 10 bps assumption pessimistic or optimistic for my paper fills so far? What evidence do I have, and how many fills is it based on?

**Total time:** 80 min   **Sources verified on:** 2026-11-18

**Suggested date:** Fri 18 Dec 2026

### Notes
A backtest without costs is a backtest of a different strategy. QuantConnect's default brokerage model uses a null slippage model, meaning zero slippage unless you add one ([TL-22](../04_resources_catalog.md#tl-22)). Most simple backtests make the same silent assumption.

**The course cost model** ([`config.py`](../exercises/finlearn/config.py), [`backtest.py`](../exercises/finlearn/backtest.py)):
- $1.00 commission per order, so $2.00 per round trip;
- 10 bps slippage on every fill: buys fill at the reference price × 1.001, sells at × 0.999;
- entries are DAY limit orders at signal close × 1.005. If the next open is at or below the limit, the fill is the open plus slippage, capped at the limit. If the price only touches the limit during the day, the fill is at the limit. Otherwise the order is skipped;
- stops are checked on the close and exit at the next open, so overnight gaps hit you in full.

**What it misses.** QuantConnect's reconciliation guide lists gaps between models and reality ([TL-24](../04_resources_catalog.md#tl-24)). Backtest orders fill instantly. Limit orders fill as soon as the price touches the limit, even though in reality you may be behind other orders in the queue. Market impact is not modelled. Small accounts trading whole shares cannot hit exact target weights. Our limit-fill rule has the "touch = fill" optimism. Our account is too small for market impact to matter much, but whole-share rounding matters a lot (Lesson 22: some top-5 names get 0 shares).

**Fixed costs hurt small accounts.** A $1,000 position costs $2 in commission plus about $2 in slippage per round trip, which is 0.40 %. A $500 position costs $3, which is 0.60 %. In the reference real-data run, S1 paid $1,248 in fees over 624 trades, exactly $2 per trade. The `fees` column holds commissions only, because slippage is already inside the fill prices. Costs used to be far higher: in 1990s US broker data, a round trip above $1,000 cost about 3 % in commission plus 1 % in bid-ask spread ([PA-01](../04_resources_catalog.md#pa-01)). Do not assume today's low fees apply to every broker. Lesson 67 compares German brokers.

**FX is ignored here on purpose.** The paper account is a $5,000 notional. A real account funded in euros pays a currency conversion on the way in and out (Lesson 3, Lesson 67).

**Test the sensitivity.** `ex06` Part F doubles both costs and checks that final equity falls. If a strategy's result flips sign when costs double, its edge is too thin to trust.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.3 "Transaction Costs" (pp. 72–77); paid, library.

## Lesson 32 — Vectorised vs event-driven backtests
**Objective:** Explain the two ways to code a backtest, when each fits, and use a second engine to check your own code.

**Learning outcomes:** LO5

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 30 min):** [TL-17](../04_resources_catalog.md#tl-17) *backtesting.py Quick Start User Guide*, Zach Lûster (kernc) — intro, "Data", "Strategy", "Backtesting" (≈ 25 min) — https://kernc.github.io/backtesting.py/doc/examples/Quick%20Start%20User%20Guide.html — free (AGPL-3.0); [TL-18](../04_resources_catalog.md#tl-18) *VectorBT vs PRO*, Oleg Polakow — comparison table (≈ 5 min) — https://vectorbt.dev/getting-started/upgrade/ — free page; PRO is paid and not needed

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex07`](../exercises/ex07_backtestingpy_compare.py) Part A — Load SPY; Part B — Vectorised version (whole columns at once); Part C — Event-driven version with backtesting.py (one bar at a time); Part D — Compare and save. Run `uv run python ex07_backtestingpy_compare.py --synthetic`, then in real mode. Answer the question in Part C in one sentence: which fill assumption matches S1? Expected output: `output/ex07_compare.json` and `output/ex07_compare.png`. Self-check: in synthetic mode the script asserts that the vectorised and fill-at-close results differ by less than 2 percentage points, and it prints `SELF-CHECK PASSED: ex07`.

**Trading practice (≈ 15 min):** The market is closed (Saturday). Do the weekly review in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). List the open positions with their current R, any stop fills, every rule question or breach, and paper equity against its peak. Put a date on the review.

**Journal prompt (≈ 5 min):** When would I trust a vectorised result, and when do I need an event-driven loop?

**Total time:** 85 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sat 19 Dec 2026

### Notes
**Vectorised.** You compute signals, positions and returns for whole columns at once with pandas or NumPy. It is fast and short. `vector_sma_trend` in [`backtest.py`](../exercises/finlearn/backtest.py) takes about ten lines. The signal is close > SMA(200). The position is that signal shifted by one day. The daily return is position × asset return − turnover × cost. The `shift(1)` is the whole defence against look-ahead. Drop it, and the rule uses today's close to earn today's return.

**Event-driven.** You loop bar by bar and keep state (cash, open positions, pending orders), using only what is known at each step. It is slower and longer, but it handles rules that depend on the path taken: stops, limit fills, a cash balance that may not go negative, a heat cap across positions. That is why `run_s1` is a daily loop.

**backtesting.py** is an event-driven library: your strategy's `next()` method runs once per bar. New orders fill at the next bar's open by default, or at the current bar's close with `trade_on_close=True` ([TL-17](../04_resources_catalog.md#tl-17)). It trades one asset at a time and "doesn't really support" stock picking or multi-asset rebalancing ([TL-17](../04_resources_catalog.md#tl-17)). So it suits the one-asset SMA200 check in `ex07`, but not S1. The version used here is 0.6.6 (22 Jul 2026), licensed AGPL-3.0 ([TL-17](../04_resources_catalog.md#tl-17)).

**Other tools, for awareness only.** The vectorbt community edition is vectorised and uses a "fair-code" licence (Apache 2.0 plus Commons Clause). Its paid PRO version adds features such as limit orders, leverage and cross-validation tools ([TL-18](../04_resources_catalog.md#tl-18)). backtrader has had no release or commit since 19 Apr 2023 ([TL-19](../04_resources_catalog.md#tl-19)). QuantConnect LEAN is a professional event-driven engine under Apache-2.0 ([TL-20](../04_resources_catalog.md#tl-20)). You need none of them for this course.

**What `ex07` teaches.** It runs the same rule with the same 10 bps cost twice. In the course's synthetic test run, the vectorised result and backtesting.py with fill-at-close differed by 0.03 percentage points. With fill at the next open, the difference was larger. Two lessons follow:
1. When two independent implementations of one rule agree, you can trust your code more. When they disagree, one has a bug or a hidden assumption.
2. Fill-at-close is optimistic: it trades at the very close that produced the signal. S1 sends its orders for the next open, like backtesting.py's default, and that costs a little.

Matching engines checks the code. It says nothing about whether the idea has an edge. Chapter 6 deals with that.

### Optional deep dive
[BK-12](../04_resources_catalog.md#bk-12) McKinney, *Python for Data Analysis* (3rd ed., free online), §4.4 "Array-Oriented Programming with Arrays", for why vectorised code is fast.

## Lesson 33 — Performance metrics
**Objective:** Compute and interpret the standard backtest metrics, and know what each one hides.

**Learning outcomes:** LO2, LO5

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 36 min):** [TL-26](../04_resources_catalog.md#tl-26) *Glossary*, QuantConnect docs — entries drawdown, expectancy, compounding annual return, Sharpe ratio, Sortino ratio, Probabilistic Sharpe ratio, win rate, loss rate, profit loss ratio (≈ 20 min) — https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/glossary — free; [CO-04](../04_resources_catalog.md#co-04) *ECON 252 Financial Markets (2011), Lecture 7*, Robert J. Shiller, Open Yale Courses — Ch1 "Manipulations of the Sharpe Ratio" [00:00:00–00:16:06] (≈ 16 min, video or transcript) — https://oyc.yale.edu/economics/econ-252-11/lecture-7 — free (CC BY-NC-SA 3.0)

**Watch / Listen (optional, ≈ 7 min):** [AV-03](../04_resources_catalog.md#av-03) *How to Use the Sharpe Ratio*, Marcos López de Prado — whole video, no timestamps ([YouTube](https://www.youtube.com/watch?v=unhTZMpOtqc), 6:47) — free. Tier 3; the author sells books.

**Exercise (≈ 20 min):** [`ex06`](../exercises/ex06_backtest_v1.py) Part C — Metrics. Open `output/ex06_metrics.json` from your real run. In a cell: (1) recompute Calmar as `cagr / abs(max_drawdown)`; (2) find the average loss in R implied by `win_rate`, `payoff_ratio` and `expectancy_r`; (3) note the `exit_reasons` counts. Expected output: none written; record your three results in your notes. Self-check: your Calmar matches the `calmar` value in the JSON to 3 decimals. With the reference numbers below you get Calmar ≈ 0.18 and an implied average loss ≈ 1.07R.

**Trading practice (≈ 15 min):** Get ready for the holiday weeks using [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Write the coming dates in your journal: Thu 24 Dec early close at 1:00 p.m. ET, Fri 25 Dec closed, Thu 31 Dec a normal session, Fri 01 Jan 2027 closed ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10), [OF-11](../04_resources_catalog.md#of-11)). Check in your paper platform that every stop is still a GTC order and will stay active over the holidays.

**Journal prompt (≈ 5 min):** Which single metric would I most want to show a friend, and what does it hide?

**Total time:** 86 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sun 20 Dec 2026

### Notes
These are the metrics computed in [`metrics.py`](../exercises/finlearn/metrics.py), with what each one hides:

- **Total return and CAGR.** CAGR = (end / start)^(1 / years) − 1. It hides the path: two curves with the same CAGR can have very different drawdowns.
- **Annualised volatility.** The daily standard deviation × √252.
- **Maximum drawdown.** The largest fall from a running peak ([TL-26](../04_resources_catalog.md#tl-26)). It is a single worst event, so it depends heavily on sample length and luck.
- **Sharpe ratio.** The mean daily return divided by its standard deviation, × √252, with a 0 % risk-free rate. That is also QuantConnect's default ([TL-26](../04_resources_catalog.md#tl-26)). Simple √-of-time annualising is a shortcut: Lo shows that a monthly Sharpe generally cannot just be multiplied by √12, and that serial correlation can overstate an annual Sharpe by as much as 65 % ([PA-19](../04_resources_catalog.md#pa-19); a single source, abstract only). Shiller discusses ways the Sharpe ratio can be manipulated ([CO-04](../04_resources_catalog.md#co-04), Lecture 7 Ch1).
- **Sortino ratio.** Like Sharpe, but it divides by downside deviation, so upside swings are not penalised ([TL-26](../04_resources_catalog.md#tl-26)).
- **Calmar ratio.** CAGR / |max drawdown|.
- **Win rate, payoff ratio, expectancy.** Payoff = average win / |average loss|. Expectancy is the average R per trade ([TL-26](../04_resources_catalog.md#tl-26)). In the engine, R includes fees, and losses are measured from the actual exit fill, so a gap through a stop gives a loss larger than 1R.
- **Probabilistic Sharpe ratio (PSR).** The probability that the true Sharpe exceeds a benchmark, given sample length, skewness and kurtosis ([TL-26](../04_resources_catalog.md#tl-26)). Lesson 39 builds on it.

**Reference real-data run** (course author, 2026-11-18, data 2005-01-03 → 2026-11-17, with costs). This illustrates what you may see. It is not a forecast, and the numbers change as the data change. Results: CAGR 3.1 %, annual volatility 8.5 %, Sharpe 0.40, max drawdown −17.0 %, 624 trades, win rate 49.5 %, payoff 1.36, expectancy +0.18R. Caveats: survivorship-biased universe, free adjusted data, no earnings rule simulated, stops checked on closes.

**Reading the numbers together:**
- Calmar = 3.1 / 17.0 ≈ 0.18.
- The implied average loss L solves 0.495 × 1.36L − 0.505L = 0.18, which gives L ≈ 1.07R (average win ≈ 1.46R). That L averages in small losses from time exits and rank exits, so some exits must have filled well beyond the stop, for example after overnight gaps. This is an inference from the numbers. Check it against your own `exit_reasons`.
- CAGR / volatility = 0.031 / 0.085 ≈ 0.36, a little below the Sharpe of 0.40. That is normal: Sharpe uses the arithmetic mean, while CAGR is a geometric mean.

No single metric is enough. Always report return, risk and the number of trades together.

### Optional deep dive
[PA-19](../04_resources_catalog.md#pa-19) Lo (2002), "The Statistics of Sharpe Ratios", abstract (full text paywalled; library). [BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.3 "Performance Measurement" (pp. 47–57); paid, library.

## Lesson 34 — Project 3: S1 backtest v1 and Quiz 5
**Objective:** Produce a complete, costed S1 backtest and a one-page report that states what it shows, what it cannot show, and how it compares with SPY.

**Learning outcomes:** LO5, LO2, LO6

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 0 min):** none required. Use your notes from Lessons 29–33.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 135 min):** Project 3, about 115 min, then Quiz 5, about 20 min. (1) Run [`ex06`](../exercises/ex06_backtest_v1.py) from top to bottom in synthetic mode, then real mode (Parts A–F). (2) Open `output/ex06_metrics.json`, `output/ex06_trades.csv` and `output/ex06_equity.png`. (3) Write "Backtest report v1" (one page) using the outline in the Notes. (4) Fill in the metrics table with your own numbers next to the reference run. (5) Take Quiz 5 in [`09_quizzes_and_answer_keys.md`](../09_quizzes_and_answer_keys.md#quiz-5-backtesting) without notes, then mark it. Expected output: the three `ex06` files and your report. Self-check: `SELF-CHECK PASSED: ex06` in both modes; the report contains all four standard caveats and the SPY comparison; quiz score recorded.

**Trading practice (≈ 10 min):** Do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): closes against stops, GTC stops active, fills logged, equity and peak updated.

**Journal prompt (≈ 10 min):** Write three sentences: what the S1 backtest shows, what it cannot show, and what I will do next.

**Total time:** 165 min   **Sources verified on:** 2026-11-18

**Suggested date:** Mon 21 Dec 2026

### Notes
**Report outline (one page).**
1. Rule: S1 as written in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md), with no changes.
2. Data and period: yfinance adjusted daily data and the first and last dates.
3. Costs: $1 per order + 10 bps per fill; result with costs ×2.
4. Metrics table (below), S1 next to SPY.
5. Exit reasons: counts of stop, rank and time exits.
6. Limitations: survivorship-biased universe (today's large caps), free adjusted data, no earnings rule simulated, stops checked on closes, no market impact, limit orders fill when touched.
7. What this does not show: whether S1 has an edge. That needs Chapter 6.

**Reference real-data run** (course author, 2026-11-18, data to 2026-11-17). It is an illustration, not a prediction. Your numbers will differ as the data update.

| Metric (2005-01-03 → 2026-11-17, with costs) | S1 | SPY buy-and-hold |
|---|---|---|
| Total return | +93.5 % | +804.5 % |
| CAGR | 3.1 % | ≈ 10.6 % (our calculation from the total return) |
| Annual volatility | 8.5 % | not computed in this run |
| Sharpe (rf = 0) | 0.40 | not computed in this run |
| Max drawdown | −17.0 % | −55.2 % |
| Trades / win rate / payoff | 624 / 49.5 % / 1.36 | — |
| Expectancy / average hold | +0.18R / 23 trading days | — |
| Fees | $1,248 | — |

**The honest comparison.** S1 made far less than simply holding SPY: its total gain was about one ninth of SPY's. It also had a much smaller worst fall, −17.0 % against −55.2 %. The two come together. With 0.75 % risk per trade, at most five positions, a 20 % cap per position and no new entries while SPY is below its 200-day average, S1 is often partly in cash. (This is a reading of the rules; `ex06` does not measure the average amount invested.) The smaller drawdown was paid for with most of the return. "Lower drawdown" is not the same as "better".

**Why even these modest S1 numbers are probably too good:**
- The universe is today's survivors (Lesson 30), and momentum on future winners has a built-in head start.
- The earnings exit is not simulated, because the free data have no earnings dates.
- Stops are checked once a day on closes.
- S1's design was not chosen blind. It follows published research (Chapter 4), and that is a hidden search (Lesson 38).

**What 624 trades do and do not buy.** They give a reasonably stable average R for this one history and universe. They say nothing about a different universe, a different decade or your own execution. Neither column of the table is a forecast. SPY appears here only as a benchmark and as the S1 regime filter. It is not a recommendation, and Lesson 65 covers whether EU retail investors can buy US-domiciled ETFs at all.

## Lesson 35 — Light review
**Objective:** Consolidate Chapter 5 by re-running the sanity tests and fixing the weakest part of your report.

**Learning outcomes:** LO5, LO6

**Difficulty:** Beginner

**Notes (≈ 5 min):** see below

**Read (≈ 0 min):** none

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 15 min):** [`ex06`](../exercises/ex06_backtest_v1.py) Part F — Sanity tests every backtest should pass. Re-run Part F only, as a cell. For each of the three tests, write one line saying what failure would mean. Then fix one weak spot in your Backtest report v1. Expected output: the printed look-ahead gap and the costs ×1 / ×2 equities. Self-check: all three assertions pass.

**Trading practice (≈ 5 min):** Quick check from [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): stops still active, equity and peak logged.

**Journal prompt (≈ 5 min):** What is the one thing from Chapter 5 that I still could not explain to someone else?

**Total time:** 30 min   **Sources verified on:** 2026-11-18

**Suggested date:** Tue 22 Dec 2026

### Notes
Five ideas carry Chapter 5. Check that you can explain each in two sentences.

1. **Adjusted data.** yfinance with `auto_adjust=True` returns prices adjusted for splits and dividends ([TL-02](../04_resources_catalog.md#tl-02)). Use them for return maths. Do not treat old adjusted prices as prices that really traded. Yahoo's terms allow personal study only, with no redistribution ([TL-03](../04_resources_catalog.md#tl-03)).
2. **Look-ahead.** Decide at the close of day t and act at the open of t+1. The truncation test in `ex06` Part F catches code that reads the future. It cannot catch a universe or a rule chosen with hindsight ([TL-21](../04_resources_catalog.md#tl-21)).
3. **Survivorship.** A universe of today's survivors flatters any backtest, and momentum most of all ([TL-21](../04_resources_catalog.md#tl-21), [TL-30](../04_resources_catalog.md#tl-30)). We cannot remove this bias with free data, so we state it every time.
4. **Costs.** Slippage is zero unless you model it ([TL-22](../04_resources_catalog.md#tl-22)). For a $5,000 account the fixed $1 commission is a large share of costs, and whole-share rounding constrains sizing ([TL-24](../04_resources_catalog.md#tl-24)).
5. **Metrics.** Report return, risk and trade count together. The reference S1 run (an illustration only) had a Sharpe of 0.40 and a max drawdown of −17.0 %, against SPY's +804.5 % total return with a −55.2 % drawdown. The trade-off between return and drawdown is the point.

Quick self-test. Without looking, write the S1 cost model: $1 per order, 10 bps per fill, limit at close × 1.005, stop checked on the close and exited at the next open. Then check it against [`config.py`](../exercises/finlearn/config.py).

Paper trading continues. On Thu 24 Dec the market closes early at 1:00 p.m. ET, and on Fri 25 Dec it is closed ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)). Chapter 6 picks up from there.

Chapter 6 asks the question this chapter could not answer: is the S1 backtest evidence of an edge, or noise? Keep your report. You will add a validation section to it in Lesson 41.
