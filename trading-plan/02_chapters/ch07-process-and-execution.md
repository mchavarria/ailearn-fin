# Chapter 7 — Process and execution

## Overview
S1 has been paper-traded since the first orders for Thu 10 Dec 2026. You now have a backtest (`ex06`) and a validation report (`ex08`). This chapter turns those pieces into a routine you can repeat. It covers a written trading plan, a pre-trade checklist with a screening run, an event calendar, a journal with a weekly review, and a first honest comparison of paper fills with backtest assumptions. None of this adds an edge. The aim is narrower: every action on the paper account should follow a rule written down before the market opens, so that later you can tell rule-following apart from luck. The next S1 rebalance is Fri 08 Jan 2027 (Lesson 52), and this chapter prepares you for it.

**Learning objectives:** LO7 — run a paper-trading process with a written plan, a pre-trade checklist, a journal and a weekly review, and measure the gap between paper and backtest results; LO1 — apply order types, time-in-force, gaps and market hours to real orders; LO3 — apply S1's sizing and heat limits to real candidates, including cases where the rules give 0 shares; LO5 — explain which backtest assumptions paper trading tests and which it does not; LO8 — record emotions next to rule breaches in the journal.
**Milestone:** Written trading plan v1. Journal reviewed with `ex09`. Quiz 7.
**Difficulty:** Intermediate
**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L43 Trading plan v1 | 85 | 0 |
| L44 Pre-trade checklist and screening | 70 | 0 |
| L45 Event calendar | 62 | 0 |
| L46 Journaling and weekly review | 55 | 0 |
| L47 Paper fills vs. backtest | 85 | 48 |
| L48 Project: plan v1 + journal review, Quiz 7 | 165 | 0 |
| L49 Light review | 25 | 0 |
| **Total** | **547** | **48** |

Optional minutes count only the Watch / Listen items. Optional deep dives are never counted.

## Lesson 43 — Trading plan v1
**Objective:** Write down every S1 rule, limit and routine in one document that tells you what to do next without needing judgement.
**Learning outcomes:** LO7, LO3
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [BK-07](../04_resources_catalog.md#bk-07) *Trade Your Way to Financial Freedom*, 2nd ed., Van K. Tharp — Ch.4 "Steps to Developing a System" — ISBN 9780071478717 — paid (print $42.00, eBook $37.80 at McGraw-Hill); free legal route: public library. Conflict of interest: the author's institute sells courses, so take the method and leave the marketing claims. Free companion: [07_paper_trading_protocol.md](../07_paper_trading_protocol.md).
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** Draft `trading_plan_v1.md` in your own notes folder, outside `trading-plan/`, using the seven sections in the Notes. Open [`config.py`](../exercises/finlearn/config.py) and check that each number in your draft matches it: `RISK_PER_TRADE = 0.0075`, `MAX_POSITIONS = 5`, `MAX_POSITION_PCT = 0.20`, `MAX_HEAT = 0.04`, `KILL_SWITCH_DD = 0.10`, `COMMISSION_PER_ORDER = 1.0`, `SLIPPAGE_BPS = 10`. Self-check: you can answer every rule with yes/no or a number, using only data available at the signal close.
**Trading practice (≈ 15 min):** Wed 30 Dec is a normal session. Run the daily routine in [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). After the close, write down each position's close and compare it with the stop. Confirm that every GTC stop is still open at the broker. Log anything unusual in `notes`.
**Journal prompt (≈ 5 min):** Which S1 rule have you been tempted to bend since 10 Dec? Put it on the plan's "open questions" list instead of acting on it.
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Wed 30 Dec 2026

### Notes
A trading plan is the document you consult instead of your mood. Tharp's chapter goes through the steps of building a system ([BK-07](../04_resources_catalog.md#bk-07)). Most of those steps are already done here: S1 was fixed in Lesson 22 and tested in Chapters 5–6. Plan v1 puts them in one place. It also adds what a backtest never needs: routines, records, and what to do when something unexpected happens.

#### The seven sections of plan v1
1. **Purpose and status.** Paper test of S1 on a $5,000 USD notional standing in for €5,000. Education only, not a forecast.
2. **Strategy rules.** S1, copied exactly (below).
3. **Account rules.** Use the Alpaca paper account, or the backup in [05_platform_comparison.md](../05_platform_comparison.md). Ignore the margin buying power: paper accounts come with margin and short selling switched on ([PF-01](../04_resources_catalog.md#pf-01); [PF-03](../04_resources_catalog.md#pf-03)). Backtest costs are $1 per order plus 10 bps slippage per fill.
4. **Routines.** A daily check after the close, rebalance days, and a weekly review (Lesson 46).
5. **Records.** One journal row per trade (Lesson 46).
6. **Change control.** No rule changes during the test. Ideas go on a dated list and get backtested before they are used.
7. **Expectations.** See below.

#### S1 (verbatim from the plan's fixed rules)
- Universe: `data/universe.csv` (inside `trading-plan/exercises/`).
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

#### Expectations, stated honestly
The real-data `ex06` run on 2026-11-18 covered 2005-01-03 → 2026-11-17 with costs. S1 showed a CAGR of 3.1 %, a maximum drawdown of −17.0 %, 624 trades, a 49.5 % win rate and an expectancy of +0.18 R. Over the same period SPY buy-and-hold returned +804.5 % with a −55.2 % drawdown. The `ex08` deflated Sharpe ratio was 0.87, below the 0.95 bar, so this is not convincing evidence of an edge. The run also has known flaws: the universe is survivorship-biased, the earnings rule was not simulated, and stops were checked only on closes. On the paper account, expect roughly 0–6 closed trades by Lesson 70 and about 3–10 by the end of January. That is far too few to prove anything.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, *Quantitative Trading*, Ch.2 pp. 14–20 "How to Identify a Strategy that Suits You" (paid; library). Read it for questions about whether a strategy fits your time and capital.

## Lesson 44 — Pre-trade checklist and screening
**Objective:** Turn S1 into a checklist you complete before every order, and rehearse it on a real-data `ex05` screen.
**Learning outcomes:** LO7, LO1, LO3
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 15 min):** [PF-02](../04_resources_catalog.md#pf-02) "Placing Orders", Alpaca — sections "Bracket Orders", "OTO Orders" and "Threshold on stop price of stop-loss orders" — <https://docs.alpaca.markets/us/docs/orders-at-alpaca> — free.
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** In `trading-plan/exercises`, run [`ex05`](../exercises/ex05_strategy_signals.py) in real mode: `uv run python ex05_strategy_signals.py`. Use Part C — Today's S1 candidates with entry limit, ATR stop and size for $5,000 and Part D — Save. Expected output: `output/ex05_candidates.csv`. Self-check: the script prints `SELF-CHECK PASSED: ex05`, every row has `risk_usd` ≤ 37.50, and Part E — Look-ahead test passes. Then run the checklist below on each candidate. This is a rehearsal: 31 Dec is not a rebalance day.
**Trading practice (≈ 15 min):** Thu 31 Dec is a full session. Do the daily after-close check from [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). Remember that the market is closed tomorrow (Lesson 45), so any stop triggered on a close today is handled at the open on Mon 04 Jan.
**Journal prompt (≈ 5 min):** Did any checklist item feel like a formality you would skip on a busy day? Write down why it exists.
**Total time:** 70 min   **Sources verified on:** 2026-11-18
**Suggested date:** Thu 31 Dec 2026

### Notes
A checklist turns a written plan into actions. Work through it in order and stop at the first "no".

#### S1 pre-trade checklist
1. Is today a scheduled rebalance day? The next one is Fri 08 Jan 2027.
2. Are the data fresh? The last date in `ex05` must be today's close.
3. Regime: is the SPY close above its SMA200? If not, no new entries.
4. Kill-switch: is paper equity at least 90 % of its peak?
5. Rank: is the name in the top 5 and not already held? Held names still in the top 10 stay.
6. Earnings: no report within the next 5 trading days (Lesson 45).
7. Size: are the shares from min(risk rule, 20 % cap) at least 1? Is `risk_usd` at most $37.50?
8. Portfolio: after this trade, are there at most 5 positions and is heat at most 4 % ($200)?
9. Order: a BUY limit at close × 1.005 with DAY time-in-force, then a GTC stop at fill − 2.5 × ATR(20).
10. Journal: write the row (planned entry, planned stop, planned risk) before you send the order.
11. Buying power: ignore any margin buying power.

#### How the orders behave
A DAY order is cancelled at the end of regular trading hours if it has not filled ([OF-02](../04_resources_catalog.md#of-02)). That matches S1's "unfilled → skip". A stop order becomes a market order once triggered. The stop price only triggers the order; the fill can be well below it after a gap ([OF-02](../04_resources_catalog.md#of-02); [OF-01](../04_resources_catalog.md#of-01)). Alpaca supports OTO orders, which attach one stop-loss to an entry. It also cancels GTC orders automatically 90 days after creation ([PF-02](../04_resources_catalog.md#pf-02)). S1 holds for at most 30 trading days, so the 90-day limit never binds.

An OTO stop has to be priced before the fill. `ex05` prints `initial_stop_if_filled_at_limit` for this purpose. If you use OTO, move the stop to fill − 2.5 × ATR(20) after the fill. Otherwise, place the GTC stop right after the fill. Write down which method you use.

#### The 0-share case
With $5,000 and 0.75 % risk, each trade may lose at most $37.50. In the real `ex05` run on data to 2026-11-17, LLY closed at $1,415.55 with an ATR(20) of $46.92. The stop distance is 2.5 × 46.92 = $117.30 per share, more than three times the budget. One share also costs more than the 20 % cap of $1,000, so the result is 0 shares. ABBV, by contrast, sized at 2 shares. S1 skips names that size to 0. Do not replace one with the sixth-ranked name: that would be a new rule, not S1. This limit comes from the small account, and it is one reason paper results will differ from the backtest.

### Optional deep dive
[BK-07](../04_resources_catalog.md#bk-07) Tharp, Ch.8 "Using Setups to Jumpstart Your System" (paid; library).

## Lesson 45 — Event calendar: earnings, FOMC, holidays and early closes
**Objective:** Build a dated event table for the S1 holding window and know what each event means for your orders.
**Learning outcomes:** LO7, LO1
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 12 min):** [OF-09](../04_resources_catalog.md#of-09) "Holidays & Trading Hours", NYSE — holiday table and its early-close footnotes — <https://www.nyse.com/markets/hours-calendars> — free; [OF-10](../04_resources_catalog.md#of-10) Nasdaq Trader 2026 holiday schedule — <https://www.nasdaqtrader.com/trader.aspx?id=calendar> — free; [OF-11](../04_resources_catalog.md#of-11) ICE press release on the 2026–2028 calendar, 2027 column — free; [OF-13](../04_resources_catalog.md#of-13) Federal Reserve FOMC calendar, 2026 and 2027 sections — <https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm> — free.
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** Make an event table for 04 Jan → 08 Feb 2027 that covers your open positions and the names on your latest `output/ex05_candidates.csv`. Columns: date, event, source link, S1 action. Use the Python snippet in the Notes to count trading days. Self-check: the table shows the 18 Jan closure, the 26–27 Jan FOMC meeting, the 26 Jan time-exit signal for 10 Dec entries, and an investor-relations link for every earnings date.
**Trading practice (≈ 10 min):** The NYSE is closed today, Fri 01 Jan 2027 ([OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)). There are no orders and no fills. Review only: compare the positions and open GTC stops at the broker with your journal, following [07_paper_trading_protocol.md](../07_paper_trading_protocol.md).
**Journal prompt (≈ 5 min):** Which event in your table makes you most nervous? Does S1 have a rule for it? If not, write the worry down and do not invent a rule today.
**Total time:** 62 min   **Sources verified on:** 2026-11-18
**Suggested date:** Fri 01 Jan 2027

### Notes
S1 counts in trading days, so a holiday moves every later date. The NYSE core session runs 9:30 a.m.–4:00 p.m. ET ([OF-09](../04_resources_catalog.md#of-09); [OF-12](../04_resources_catalog.md#of-12)). In January that is 15:30–22:00 German time (a 6-hour difference in winter).

| Date | Event | S1 consequence | Sources |
|---|---|---|---|
| Thu 31 Dec 2026 | Normal session; no early close | Normal daily check | [OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10) |
| Fri 01 Jan 2027 | NYSE closed (New Year's Day) | No session; next open is Mon 04 Jan | [OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11) |
| Fri 08 Jan 2027 | S1 rebalance (20th trading day after 09 Dec) | Rank, exits, orders for Mon 11 Jan | count below |
| Mon 18 Jan 2027 | NYSE closed (Martin Luther King, Jr. Day) | Not counted as a trading day | [OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11) |
| Tue 26 Jan 2027 | 30th trading day after 10 Dec entries | Time-exit signal at the close; exit at the Wed 27 Jan open | count below |
| 26–27 Jan 2027 | FOMC meeting | S1 has no FOMC rule; just log it | [OF-13](../04_resources_catalog.md#of-13) |
| Mon 08 Feb 2027 | Next S1 rebalance | After Lesson 70 | count |
| Mon 15 Feb 2027 | NYSE closed (Washington's Birthday) | Not counted as a trading day | [OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11) |

The 2027 dates come from NYSE and its parent company only, so check the Nasdaq calendar again in December ([OF-11](../04_resources_catalog.md#of-11)). The Fed calls each meeting date tentative until it is confirmed at the meeting before ([OF-13](../04_resources_catalog.md#of-13)). The first S1 rebalance on 09 Dec fell on an FOMC meeting day ([OF-13](../04_resources_catalog.md#of-13)). Do not add an FOMC rule now. Untested rules added mid-test turn the paper run into a different strategy.

#### Counting trading days
`np.busday_count(start, end, holidays=[...])` counts weekdays from `start` up to the day before `end`, skipping the listed holidays.
- `np.busday_count("2026-12-10", "2027-01-09", holidays=["2026-12-25", "2027-01-01"])` → 20, so 08 Jan is the rebalance day.
- `np.busday_count("2026-12-11", "2027-01-27", holidays=["2026-12-25", "2027-01-01", "2027-01-18"])` → 30, so 26 Jan is the time-exit day.

#### Earnings
No earnings-calendar source passed full verification in this run. The catalog's Nasdaq calendar entry is only partially verified because its table did not load for the research tool, so this chapter does not rely on it. Confirm every report date on the company's own investor-relations page and record that link. The rules: no new entry if a report falls within the 5 trading days after the signal (11–15 Jan for the 08 Jan signal), and exit before a report unless the position is at +1R or better.

#### Gaps over closed days
A stop cannot trigger while the market is closed. News from a long weekend appears as a gap at the next open, and the triggered stop then fills as a market order, possibly well below the stop price ([OF-02](../04_resources_catalog.md#of-02)). See [stop-vs-stop-limit-gap.svg](../images/stop-vs-stop-limit-gap.svg) from Lesson 2.

## Lesson 46 — Journaling and weekly review
**Objective:** Keep a complete journal row for every trade and run a weekly review that measures process, not profit.
**Learning outcomes:** LO7, LO8
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 0 min):** none — no verified resource (see [unverified_candidates.md](../unverified_candidates.md))
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** Open [`trade_journal_template.csv`](../sheets/trade_journal_template.csv) (or the "Weekly review" sheet in [`paper_trading_fallback.xlsx`](../sheets/paper_trading_fallback.xlsx)) and the definitions in [08_trade_journal_template.md](../08_trade_journal_template.md). Fill in every applicable column for each trade so far, then write the review for 28–31 Dec using the template in the Notes. Self-check: every closed trade has `exit_reason`, `r_multiple` and `rule_followed`, and your hand-calculated adherence % will match `ex09` Part B tomorrow.
**Trading practice (≈ 15 min):** Saturday, market closed. The weekly review is today's trading task. Reconcile broker positions with the journal (shares, fill prices, open GTC stops), recompute heat from Thursday's closes, and record the result as described in [07_paper_trading_protocol.md](../07_paper_trading_protocol.md).
**Journal prompt (≈ 5 min):** Which column did you find hardest to fill honestly, and why?
**Total time:** 55 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sat 02 Jan 2027

### Notes
No catalogued resource on trade journaling or weekly reviews passed verification in this run. This lesson therefore has no external reading and relies on the plan's own material: [08_trade_journal_template.md](../08_trade_journal_template.md), the weekly review in [07_paper_trading_protocol.md](../07_paper_trading_protocol.md), and the sheets. Treat what follows as the plan's working method, not as research findings.

#### Why a journal
Because S1 is mechanical, the journal cannot tell you whether S1 has an edge. That needs hundreds of trades (Chapter 6). It can tell you whether you ran S1, where your fills differed from the plan, and how you felt when you broke a rule. Those are the inputs for `ex09` (Lesson 47) and `ex10` (Lesson 55).

#### The columns (must match the CSV exactly)
`trade_id,strategy,ticker,setup,signal_date,entry_date,planned_entry,fill_price,shares,initial_stop,planned_risk,exit_rule,exit_date,exit_price,exit_reason,fees,r_multiple,rule_followed,rule_breach_note,emotion_entry,emotion_exit,earnings_in_hold,notes,data_note`

Two of them are formulas, used by the exercise code:
- `planned_risk` = shares × (fill_price − initial_stop), in USD.
- `r_multiple` = (shares × (exit_price − fill_price) − fees) / planned_risk.

`rule_followed` is yes or no for the whole trade: entry, sizing and exit. Write `rule_breach_note` the same day, before you know how the trade ends. Use one word for each emotion and reuse the same set, so `ex10` can count them. The fictional sample uses calm, anxious, excited, confident, hopeful, fearful, frustrated and satisfied.

#### Weekly review template (about 15 minutes)
1. **Period** and trading days (this week: 28, 29, 30, 31 Dec).
2. **Activity:** trades opened, trades closed, and orders not filled.
3. **Adherence:** rule-following trades ÷ all logged trades, as a %. The go-live default needs at least 90 %.
4. **Realised R:** sum and mean of closed trades. Say how many trades this covers.
5. **Risk:** open heat in % (limit 4 %) and distance from the equity peak (kill-switch at −10 %).
6. **Execution:** the gap between each fill and its `planned_entry`, compared with the 10 bps the backtest assumes.
7. **Next week:** rebalance dates, closures and earnings dates from Lesson 45.
8. **One lesson** learned, and **one question** for the change-control list. No rule changes.

Write the review before you look at total P&L. A bad week in money terms can still be a good week in process terms.

## Lesson 47 — Paper fills vs. backtest
**Objective:** List why paper results differ from the backtest, and use `ex09` to place your paper results inside the backtest's range.
**Learning outcomes:** LO7, LO5, LO6
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 30 min):** [TL-24](../04_resources_catalog.md#tl-24) QuantConnect docs, "Reconciliation" — sections "Differences From Data", "Differences From Modeling", "Differences From Brokerage" — <https://www.quantconnect.com/docs/v2/cloud-platform/live-trading/reconciliation> — free; [PF-01](../04_resources_catalog.md#pf-01) Alpaca "Paper Trading" — "Paper vs Live" and "Rules and Assumptions" — <https://docs.alpaca.markets/us/docs/paper-trading> — free.
**Watch / Listen (optional, ≈ 48 min):** [AV-05](../04_resources_catalog.md#av-05) *Flirting with Models S2E11: Corey Hoffstein – Rebalance Timing Luck*, Corey Hoffstein interviewed by Nathan Faber, 2019-12-09 — <https://podcasts.apple.com/gh/podcast/corey-hoffstein-rebalance-timing-luck-s2e11/id1402620531?i=1000459055876> — 48 min, free, no verified timestamps. Conflict of interest: the host runs Newfound Research and co-founded Return Stacked ETFs, so he sells funds. Perspective only.
**Exercise (≈ 25 min):** In `trading-plan/exercises`, run [`ex09`](../exercises/ex09_paper_vs_backtest.py) once on the fictional sample (`uv run python ex09_paper_vs_backtest.py`). Then run it on your own CSV (`--journal PATH`). Study Part B — Process statistics and Part C — Where does the paper mean R sit in the backtest's distribution?. Run `ex08` first so that Part C uses the backtest trades. Expected output: `output/ex09_paper_stats.json`. Self-check: the sample run prints `SELF-CHECK PASSED: ex09` (asserting adherence 10/12 and 9 closed trades).
**Trading practice (≈ 15 min):** Sunday, market closed. Reconcile your fills as described in [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). For each entry, record the signal close, the limit, the actual fill, and the price the backtest would have used (next open × 1.001).
**Journal prompt (≈ 5 min):** Which difference between paper and backtest can you control yourself, and which can you only measure?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sun 03 Jan 2027

### Notes
Paper and backtest results will differ. The aim is to know why, and to separate execution problems from luck.

#### Where the gap comes from
- **Data.** Alpaca paper-only accounts get IEX-only market data ([PF-01](../04_resources_catalog.md#pf-01); [PF-04](../04_resources_catalog.md#pf-04)). Your signals come from free, adjusted daily data downloaded by `ex05`. The two can disagree slightly about a close.
- **Fill model.** The S1 backtest fills at the next open plus 10 bps, with $1 per order. Alpaca paper fills an order only once it is marketable against the NBBO. It does not check order size against quoted size, and it fills partially at random about 10 % of the time. It does not model market impact, latency slippage, queue position, price improvement, regulatory fees or dividends ([PF-01](../04_resources_catalog.md#pf-01)). QuantConnect's docs list similar gaps for backtests: orders fill at once, limit orders fill as soon as the price is touched, there is no market impact, and small accounts trading whole shares cannot hit exact target weights ([TL-24](../04_resources_catalog.md#tl-24); [TL-22](../04_resources_catalog.md#tl-22)).
- **Stops.** The backtest checks stops on the close and exits at the next open. Your GTC stop at the broker can trigger during the day. The two exits can differ in either direction.
- **You.** Missed orders, a late stop, an early exit. These show up as `rule_followed = no`.
- **Timing.** A fixed schedule anchored on 09 Dec is one of many possible schedules. The optional episode is about this "timing luck" (Tier 3, perspective only).

#### Measure slippage fairly
For a buy limit order, the fill can never be above the limit. If `planned_entry` holds the limit price, slippage measured against it can only be zero or "better than planned". In the fictional sample, every fill is at or below `planned_entry`. For a fairer view, also compare each fill with the signal close and with the next open.

#### Reading `ex09`
Part C takes the backtest trade R values from `ex08` and builds a bootstrap distribution of the mean R for your number of closed trades. It then reports your paper percentile within it. Roughly between the 5th and 95th percentile means "consistent with the backtest", not "proven". With a handful of trades the range is very wide. A percentile outside it is a prompt to look at fills, breaches or a changed market. It does not prove that S1 has failed.

The fictional sample gives 12 trades, 9 closed, adherence 83.3 %, mean R −0.20, total R −1.82 and a realised drawdown of −3.66 %. These numbers are invented to test the code. They show nothing about S1.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.5 pp. 103–107 "Testing Your System by Paper Trading" and "Why Does Actual Performance Diverge from Expectations?" (paid; library). Also [PF-08](../04_resources_catalog.md#pf-08), IBKR "About Paper Trading Accounts", section "Limitations", for how a second platform simulates fills.

## Lesson 48 — Project: trading plan v1 and journal review, Quiz 7
**Objective:** Finish and date trading plan v1, review the journal with `ex09`, and take Quiz 7.
**Learning outcomes:** LO7, LO3, LO8
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 0 min):** none required (project day; use this chapter's readings)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 130 min):** (1) Finish `trading_plan_v1.md`: the seven sections from Lesson 43, the checklist from Lesson 44, the event table from Lesson 45 and the review template from Lesson 46 (about 70 min). (2) Run [`ex09`](../exercises/ex09_paper_vs_backtest.py) with `--journal` on your own journal. Write half a page on adherence, realised R, slippage and the Part C percentile, including the number of trades behind each figure (about 40 min). Expected output: `output/ex09_paper_stats.json`. (3) Quiz 7 in [09_quizzes_and_answer_keys.md](../09_quizzes_and_answer_keys.md) (20 min). Self-check: someone else could run S1 from your plan alone, and your quiz score is at least 8/10.
**Trading practice (≈ 15 min):** Mon 04 Jan is the first session after the New Year closure. Before 15:30 German time, check whether Thursday's close put any position below its stop; if so, it exits at today's open per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). After the close, run the daily check and look for gaps against open GTC stops.
**Journal prompt (≈ 10 min):** Read plan v1 as a sceptic. Which sentence would you most like to reinterpret on a bad day? Rewrite it so it cannot be reinterpreted.
**Total time:** 165 min   **Sources verified on:** 2026-11-18
**Suggested date:** Mon 04 Jan 2027

### Notes
Today's output is a dated, versioned document. Label it "v1 — 04 Jan 2027". If a later version changes a rule, it gets a new number and a reason, and the change applies only to trades opened after that date.

#### What plan v1 must contain
- **Rules:** S1 exactly as in Lesson 43. Add one line saying names that size to 0 shares are skipped and not replaced (Lesson 44).
- **Account:** $5,000 USD notional; margin buying power ignored ([PF-01](../04_resources_catalog.md#pf-01)); platform and backup as in [05_platform_comparison.md](../05_platform_comparison.md).
- **Orders:** BUY limit with DAY time-in-force; GTC stop placed after the fill, or attached by OTO and then adjusted ([PF-02](../04_resources_catalog.md#pf-02)). Remember that a stop becomes a market order and can fill below its price after a gap ([OF-02](../04_resources_catalog.md#of-02)).
- **Calendar:** the event table with sources ([OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11); [OF-13](../04_resources_catalog.md#of-13)), and earnings dates from investor-relations pages.
- **Routines:** daily, rebalance day, weekly.
- **Records:** the journal columns and the weekly review.
- **Limits and stops:** 5 positions, 4 % heat, −10 % kill-switch, and exactly what "review" means after the kill-switch fires (for example: no new entries until a written review is finished).
- **Expectations:** the backtest figures with their caveats, and the expected trade count (Lesson 43).

#### How plan v1 links to the go-live checklist
A written plan is one item in [10_go_live_checklist.md](../10_go_live_checklist.md). Another default there is "≥ 20 closed paper trades with rule adherence ≥ 90%". That is not expected to be met by Lesson 70, so the default outcome is "not yet — continue paper trading S1 until 20 closed trades". Plan v1 should say so, so that the end of the course does not feel like a deadline to go live.

#### Journal review
Use `ex09` as a process audit. Has every trade been logged? Does adherence match your own count? Is each breach explained in `rule_breach_note`? Is slippage measured fairly (Lesson 47)? Write each figure together with its sample size, for example "mean R −0.4 over 3 closed trades". Then add the honest reading: three trades cannot separate skill from luck.

#### Quiz 7
Ten questions on Lessons 43–47, with answers hidden in [09_quizzes_and_answer_keys.md](../09_quizzes_and_answer_keys.md). Add the questions you got wrong to the "what I still don't understand" list.

## Lesson 49 — Light review
**Objective:** Consolidate Chapter 7 and make sure the rebalance on Fri 08 Jan can run from the written plan.
**Learning outcomes:** LO7
**Difficulty:** Beginner
**Notes (≈ 5 min):** see below
**Read (≈ 0 min):** none
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 10 min):** Re-read plan v1 against the pre-trade checklist. Mark each checklist item with the plan section that answers it. Self-check: no item is left without a section.
**Trading practice (≈ 5 min):** Tue 05 Jan: after the close, do the short daily check from [07_paper_trading_protocol.md](../07_paper_trading_protocol.md) (closes vs stops, GTC stops still open).
**Journal prompt (≈ 5 min):** Which Quiz 7 answer surprised you, and what will you do differently on Friday because of it?
**Total time:** 25 min   **Sources verified on:** 2026-11-18
**Suggested date:** Tue 05 Jan 2027

### Notes
Chapter 7 in five sentences:
1. A trading plan is a decision table. If a situation needs judgement, the plan is missing a row.
2. The pre-trade checklist runs in a fixed order and stops at the first "no". Names that size to 0 shares are skipped, not replaced.
3. Every date in S1 counts NYSE trading days. Closures move rebalance and exit dates. The 2027 closures come from NYSE and ICE ([OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)), and FOMC dates are tentative until confirmed ([OF-13](../04_resources_catalog.md#of-13)).
4. The journal measures how well you followed the process, not whether S1 has an edge. Write `rule_breach_note` the same day.
5. Paper fills differ from backtest fills for known reasons: data, fill model, stop handling, your behaviour and schedule timing ([PF-01](../04_resources_catalog.md#pf-01); [TL-24](../04_resources_catalog.md#tl-24)). `ex09` places your paper mean R inside the backtest's range, and with few trades that range is wide.

#### Rehearsal for Friday
Picture Friday's routine using only plan v1:
- after the close, run `ex05` with fresh data;
- check the regime and the kill-switch;
- mark held names that dropped out of the top 10 for exit at Monday's open;
- for free slots, run the checklist on top-5 names you do not hold;
- check earnings for 11–15 Jan;
- size, check heat, write the journal rows, and queue the DAY limit orders for Mon 11 Jan.

If any step needs a decision the plan does not cover, add it to the plan now, as v1.1 with a reason, before Friday. Do not improvise on the day. Lesson 52 gives the full step list.

What this chapter does not show: whether S1 works. The backtest evidence was weak (deflated Sharpe 0.87 in `ex08`), and the paper sample is tiny. Process quality is the only thing you can judge so far.
