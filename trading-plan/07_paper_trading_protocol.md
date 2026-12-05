# Paper-trading protocol

This is how you paper-trade strategy S1 from Lesson 22 onward. It covers the written rules, risk limits, order mechanics, a pre-trade checklist, journal duties, a weekly review, the event calendar, the expected trade count, the kill-switch and the limits of paper trading. All facts were checked on 2026-11-18. IDs link to [04_resources_catalog.md](04_resources_catalog.md). IDs marked **†** are *Partially verified* and used only as indications. `[INFERENCE]` marks my own reasoning.

Education only, not financial advice. Paper results describe your process, not your future returns. Read [11_base_rates_and_risks.md](11_base_rates_and_risks.md) before you start.

## Capital

- **Notional account: $5,000 USD**, standing in for your realistic €5,000. FX conversion is ignored to keep the arithmetic simple. Lessons 3 and 67 explain why FX matters for real money ([Chapter 1](02_chapters/ch01-foundations-and-setup.md), [Chapter 10](02_chapters/ch10-consolidation-and-go-live.md)).
- **Notional equity** = $5,000 + realised P&L of closed trades + open P&L at the last close. Use it for sizing, heat and the kill-switch.
- If your platform balance is not $5,000, follow [05_platform_comparison.md](05_platform_comparison.md#if-virtual-capital-cannot-be-set-to-5000) and ignore the platform's buying power.

## Strategy S1 — written rules

These rules are learner-editable defaults, copied without change from the course plan. Change them only between test periods, never mid-trade, and write down why.

1. Universe: `data/universe.csv`.
2. Regime: new entries only if SPY close > SMA200.
3. Every 20 trading days, starting from the first paper trade: rank the universe by the 126-day return, skipping the last 5 days. Target the top 5.
4. Entry: a limit order at signal close × 1.005, DAY time-in-force, placed before the next open; unfilled → skip.
5. Initial stop: entry − 2.5 × ATR(20), as a GTC stop order.
6. Size: min(0.75% equity / stop distance, 20% equity / price) whole shares.
7. Exits:
   - stop hit;
   - at a rebalance, the name has dropped out of the top 10;
   - forced exit after 30 trading days (≈ 6 weeks; re-entry allowed at the next rebalance if the name is still top 5);
   - before earnings unless the position is ≥ +1R. No new entry if earnings fall within 5 trading days.
8. Limits: max 5 positions, heat ≤ 4%. Kill-switch: paper equity −10% from peak → no new entries, then review.

`data/universe.csv` is [`exercises/data/universe.csv`](exercises/data/universe.csv), 40 of today's large caps. It is survivorship-biased (see [06_data_and_tools.md](06_data_and_tools.md#survivorship-bias)).

### How the rules are applied

These clarifications match the exercise code. They do not change any rule.

- **Signal day.** A rebalance date is a *signal* day. Ranks, ATR(20), SPY's SMA200 and the limit price all use that day's close. Orders go in before the next session opens. `ex05` (Part C) computes `entry_limit`, `atr20`, `initial_stop_if_filled_at_limit`, `shares` and `regime_on` for the top 5.
- **Top 10 for the rank exit.** `ex05` saves only the top 5. In VS Code cell mode, look at `rank_today.head(10)` in Part C.
- **Stop after the fill.** "Entry" means your actual fill price, so initial stop = fill − 2.5 × ATR(20) of the signal day. A buy limit fills at the limit or lower ([OF-01](04_resources_catalog.md#of-01)). Keep the share count computed at the limit; your risk then stays at or below plan.
- **Counting trading days.** Count only NYSE sessions; closures are listed below. The 30-trading-day exit fires at the close of the 30th session after the entry day, and you sell at the next open. Example: entry Thu 10 Dec 2026 → exit signal at the close of Tue 26 Jan 2027 → sell at the open of Wed 27 Jan 2027.
- **Earnings.** At the signal close, skip any name with a scheduled report within the next 5 trading days. For an open position, decide at the close **two sessions before** the report date: if unrealised R = shares × (close − fill) / planned_risk is below +1, sell at the next open. That is still before the report, whether it comes before the open or after the close. This timing is a learner-editable course default.
- **Equity for sizing.** Use notional equity at the signal close. `ex05` uses `ACCOUNT_EQUITY = 5000`; update it in [`exercises/finlearn/config.py`](exercises/finlearn/config.py) if your notional has moved.
- **No new entries into an occupied slot.** At most 5 positions at any time. A held name that is still top 5 simply stays.

## Risk limits

| Limit | Value | At $5,000 | Note |
|---|---|---|---|
| Risk per trade | 0.75% of equity | $37.50 | The loss if the initial stop fills exactly at its price. Gaps can make the loss larger ([OF-02](04_resources_catalog.md#of-02)) |
| Max position size | 20% of equity | $1,000 | With 5 positions, at most 100% of equity is invested, so no margin is ever needed |
| Max positions | 5 | — | — |
| Portfolio heat | ≤ 4% of equity | $200 | Sum of open initial risk. 5 × 0.75% = 3.75%, so the cap guards against sizing mistakes |
| Kill-switch | −10% from the equity peak | $4,500 if the peak is $5,000 | See [Kill-switch procedure](#kill-switch-procedure) |
| Cost assumption | $1 per order; backtest slippage 10 bps | — | Log real fees plus the $1 assumption in `fees` |
| Leverage, shorting, options | none | — | Long-only, cash-only |

A small account makes some trades impossible. One share of a high-priced, volatile stock can exceed the $37.50 risk budget or the $1,000 cap. In the real-data `ex05` run on 2026-11-17 data, LLY (close $1,415.55, ATR(20) $46.92) came out at **0 shares**, and ABBV at 2 shares. S1 skips a name that sizes to 0 shares.

## Order mechanics

### Timing (German time)

NYSE's core session runs 9:30 a.m.–4:00 p.m. ET ([OF-09](04_resources_catalog.md#of-09), [OF-12](04_resources_catalog.md#of-12)). From 18 Nov 2026 to 28 Feb 2027, both the US and Germany are on standard time, so the gap is 6 hours `[INFERENCE]`.

| Step | ET | German time |
|---|---|---|
| Signal close | 4:00 p.m. (1:00 p.m. on early-close days) | 22:00 (19:00) |
| Run `ex05`, fill in the checklist, start the journal row | after the close or the next morning | evening or morning |
| Place entry, exit and earnings orders | before 9:30 a.m. | before 15:30 |
| Next open (fills) | 9:30 a.m. | 15:30 |
| Daily monitoring (fills, stops, partial fills) | after the close | after 22:00 or the next morning |

### Entries

- **Order:** a buy **limit** at signal close × 1.005, TIF **DAY**, submitted before the open ([PF-02](04_resources_catalog.md#pf-02)). Day orders generally cancel at the end of regular trading hours ([OF-02](04_resources_catalog.md#of-02)). Check that your platform queues the order for the next session. If it does not fill, it expires and you skip the trade.
- **Partial fills.** Alpaca paper fills about 10% of orders partially, at random sizes ([PF-01](04_resources_catalog.md#pf-01)). Keep the shares that filled and let the rest expire.

### Initial stop

- **Order:** a **stop** (stop-market) sell for the filled shares at fill − 2.5 × ATR(20), TIF **GTC**. Place it right after the fill, or attach it with an OTO order on Alpaca ([PF-02](04_resources_catalog.md#pf-02)). Alpaca cancels GTC orders after 90 days ([PF-02](04_resources_catalog.md#pf-02)), and S1 never holds that long.
- **Use a stop, not a stop-limit.** A stop becomes a market order when triggered, and its fill can be well below the stop price. A stop-limit may not fill at all if the price gaps past the limit ([OF-02](04_resources_catalog.md#of-02)). ![A gap through the stop: the stop fills lower, the stop-limit stays unfilled](images/stop-vs-stop-limit-gap.svg)
- **Never move a stop down.** Do not widen it, and do not average down.

### Rank, time and earnings exits

- Before the open, **cancel the GTC stop**, then sell all shares at the open. On Alpaca, use a market order with TIF `opg` (opening auction) or a market DAY order just after the open ([PF-02](04_resources_catalog.md#pf-02)).
- Log the actual exit price and the reason (`rank`, `time` or `earnings`).

### Paper versus backtest mechanics

| Item | Backtest (`run_s1`) | Platform paper (Alpaca/IBKR) | Spreadsheet fallback |
|---|---|---|---|
| Entry fill | Next open × (1 + 10 bps) if at or below the limit; the limit if only the low reached it; else unfilled | Real NBBO-based simulation ([PF-01](04_resources_catalog.md#pf-01)) | Next open if at or below the limit; the limit if only the low reached it |
| Stop | Close at or below the stop → next open | Intraday stop trigger. IBKR always simulates stops ([PF-08](04_resources_catalog.md#pf-08)) | Close at or below the stop → next open |
| Earnings rule | Not simulated | Applied by you | Applied by you |
| Dividends | In adjusted prices ([TL-02](04_resources_catalog.md#tl-02)) | Not paid on Alpaca paper ([PF-01](04_resources_catalog.md#pf-01)) | Not paid |
| Kill-switch | Pauses entries for 20 trading days, then resets the peak | Applied by you | Applied by you |

Expect some differences from these mechanics alone. They are not evidence for or against S1 `[INFERENCE]`.

## Pre-trade checklist

Copy this list into your notes for every entry. If any box stays unticked, do not place the order.

- [ ] Today is an S1 rebalance date (signal close), and I am working from the close data.
- [ ] SPY closed above its 200-day SMA today (`regime_on = True` in `ex05`).
- [ ] The name is in the top 5 by 126-day return skipping the last 5 days, and I do not already hold it.
- [ ] No earnings report is scheduled within the next 5 trading days. I checked a calendar such as Nasdaq's ([OF-14](04_resources_catalog.md#of-14)†) and confirmed the date on the company's investor-relations page.
- [ ] I noted whether a report falls inside the planned hold (`earnings_in_hold`) and when my earnings decision day would be.
- [ ] Limit price = signal close × 1.005; TIF = DAY.
- [ ] Shares = min(floor(0.75% × equity / (2.5 × ATR(20))), floor(20% × equity / limit)) ≥ 1. If the result is 0, skip.
- [ ] Planned stop = entry − 2.5 × ATR(20), to be placed as GTC right after the fill.
- [ ] After this trade: open positions ≤ 5 and heat ≤ 4% of notional equity.
- [ ] The kill-switch is not active: notional equity > 90% of its peak.
- [ ] The order session is not a market holiday. I know whether it is an early close (see the calendar below).
- [ ] The position value fits in my notional cash, and I am ignoring margin buying power.
- [ ] The journal row is started *before* I submit: `planned_entry`, `shares`, `initial_stop`, `planned_risk` and `emotion_entry`.
- [ ] The correct paper account is selected (for example `S1-5k`, not the $100k default).

## Per-trade journal requirements

Log every trade in the 24-column journal defined in [08_trade_journal_template.md](08_trade_journal_template.md). Start from [`sheets/trade_journal_template.csv`](sheets/trade_journal_template.csv), or use the `Closed trades` sheet of [`sheets/paper_trading_fallback.xlsx`](sheets/paper_trading_fallback.xlsx).

- **At entry:** `trade_id`, `strategy`, `ticker`, `setup` (your rationale in one line), `signal_date`, `planned_entry`, `shares`, `initial_stop`, `planned_risk`, `exit_rule`, `earnings_in_hold`, `emotion_entry`. After the fill, add `entry_date` and `fill_price`, and recompute the stop and planned risk.
- **At exit:** `exit_date`, `exit_price`, `exit_reason`, `fees`, `r_multiple`, `emotion_exit`.
- **Every trade:** `rule_followed` (yes/no for the whole trade) and, if no, a plain-words `rule_breach_note`.
- Log skipped trades (unfilled limit, 0 shares, earnings, regime off) in your weekly notes. They show how often S1's rules bind.
- Never edit a past row to make it look better. If you correct an error, say so in `notes`.

## Weekly review template

Do this once a week at a fixed time (for example Saturday morning). Plan about 30 minutes.

1. Update the journal and save it as CSV.
2. Run the comparison with the backtest (run `ex08` once first, so that its trade distribution exists):
   ```sh
   cd trading-plan/exercises
   uv run python ex08_validation.py
   uv run python ex09_paper_vs_backtest.py --journal path/to/my_journal.csv
   ```
   [`ex09`](exercises/ex09_paper_vs_backtest.py) prints adherence, closed-trade R statistics, average slippage against the planned entry, realised drawdown, and where your mean R sits in a bootstrap of backtest trades. It saves everything to `output/ex09_paper_stats.json`.
3. Fill in this template (in your notes or the `Weekly review` sheet):

```
Weekly review — week ending YYYY-MM-DD
- Trades logged: total __ / this week __      Closed: total __ / this week __
- Rule adherence: __ followed of __ logged = __ %   (go-live default: ≥ 90 %)
- Realised R: this week __ ; cumulative sum __ ; mean __
- Notional equity __ ; peak __ ; drawdown from peak __ %   (kill-switch at −10 %)
- Open heat: $__ = __ % of equity   (cap 4 %)
- Slippage: average fill vs planned entry __ bps; unfilled entries __
  (backtest assumes next open + 10 bps and $1 per order)
- Paper vs backtest (ex09): mean R at the __th percentile;
  90 % range for __ trades: [__ , __] R
- Rule breaches this week and their emotion tags:
- Platform or data issues (partial fills, IEX quotes, holidays):
- Next week: rebalance? earnings decision days? holidays or early closes? FOMC?
- One lesson; one process change (no rule changes mid-trade):
```

**How to read the comparison.** A buy limit cannot fill above its limit ([OF-01](04_resources_catalog.md#of-01)), so entry slippage against `planned_entry` is zero or negative. Compare it with the 0.5% buffer and count the unfilled orders. If your mean R sits roughly between the 5th and 95th percentile of the bootstrap, it is *consistent* with the backtest. That proves nothing: with a handful of trades, the range is very wide. A value outside it is a reason to check fills, rule breaches and data, not to change rules on the spot.

## Event calendar, 18 Nov 2026 – 28 Feb 2027

| Date | Event | Market effect | Sources |
|---|---|---|---|
| Thu 26 Nov 2026 | Thanksgiving Day | **Closed** | [OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10), [OF-12](04_resources_catalog.md#of-12) |
| Fri 27 Nov 2026 | Day after Thanksgiving | **Early close 1:00 p.m. ET** (19:00 German time) | [OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10), [OF-12](04_resources_catalog.md#of-12) |
| Tue 08 – Wed 09 Dec 2026 | FOMC meeting, with Summary of Economic Projections | Open | [OF-13](04_resources_catalog.md#of-13) |
| Wed 09 Dec 2026 | **S1 rebalance 1** (signal close; orders for Thu 10 Dec). Also the second FOMC day | Open | computed; [OF-13](04_resources_catalog.md#of-13) |
| Thu 24 Dec 2026 | Christmas Eve | **Early close 1:00 p.m. ET** | [OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10), [OF-12](04_resources_catalog.md#of-12) |
| Fri 25 Dec 2026 | Christmas Day | **Closed** | [OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10), [OF-12](04_resources_catalog.md#of-12) |
| Thu 31 Dec 2026 | New Year's Eve | Open, **no** early close | [OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10) |
| Fri 01 Jan 2027 | New Year's Day | **Closed** | [OF-09](04_resources_catalog.md#of-09), [OF-11](04_resources_catalog.md#of-11) |
| Fri 08 Jan 2027 | **S1 rebalance 2** (orders for Mon 11 Jan) | Open | computed |
| Mon 18 Jan 2027 | Martin Luther King, Jr. Day | **Closed** | [OF-09](04_resources_catalog.md#of-09), [OF-11](04_resources_catalog.md#of-11) |
| Tue 26 Jan 2027 | Lesson 70 on the suggested calendar. Time-exit signal for 10 Dec entries (sell at the open of Wed 27 Jan) | Open | computed |
| Tue 26 – Wed 27 Jan 2027 | FOMC meeting | Open | [OF-13](04_resources_catalog.md#of-13) |
| Mon 08 Feb 2027 | **S1 rebalance 3** (orders for Tue 09 Feb) | Open | computed |
| Mon 15 Feb 2027 | Washington's Birthday | **Closed** | [OF-09](04_resources_catalog.md#of-09), [OF-11](04_resources_catalog.md#of-11) |

Notes:

- The 2027 dates come from NYSE and its parent company only. Nasdaq's 2027 calendar was not published on the pages fetched, so recheck it in December 2026 ([OF-09](04_resources_catalog.md#of-09), [OF-11](04_resources_catalog.md#of-11)).
- FOMC dates are tentative until confirmed at the preceding meeting. The next meeting is 16–17 Mar 2027 ([OF-13](04_resources_catalog.md#of-13)). The announcement time was not verified, so none is given here. Rebalance 1 falls on an FOMC day; note it in the journal and follow the rules as written.
- Earnings dates are company-specific. Look them up each week ([OF-14](04_resources_catalog.md#of-14)†) and confirm on investor-relations pages.

## Expected rebalance dates and trade count

The rebalance dates count 20 NYSE sessions from the first paper trade on Wed 09 Dec 2026 (Lesson 22 on the suggested calendar). The count skips 25 Dec and 01 Jan.

| Rebalance | Signal close | Orders fill (open) |
|---|---|---|
| 1 | Wed 09 Dec 2026 | Thu 10 Dec 2026 |
| 2 | Fri 08 Jan 2027 | Mon 11 Jan 2027 |
| 3 | Mon 08 Feb 2027 (after Lesson 70) | Tue 09 Feb 2027 |

If you start on a different day, recount from your first paper trade with the closures above.

**How many trades to expect, honestly:**

- By Lesson 70 (Tue 26 Jan 2027), the only closed trades will be those stopped out and those that dropped out of the top 10 at the 08 Jan rebalance. Expect roughly **0–6 closed trades**.
- Up to 5 more 10-Dec entries reach their 30-day time exit at the open of Wed 27 Jan 2027. That makes about **3–10 closed trades** by the end of January.
- Fewer is possible: some top-5 names size to 0 shares, limits may not fill, and if SPY is below its SMA200 there are no new entries at all.
- This is **far too few to prove anything** about S1. The go-live default needs ≥ 20 closed paper trades with ≥ 90% adherence ([10_go_live_checklist.md](10_go_live_checklist.md)). So the expected outcome at Lesson 70 is **"not yet — continue paper trading S1 until 20 closed trades"**. Each rebalance adds at most 5 entries, so reaching 20 closed trades will probably take several more 20-session cycles, that is, months rather than weeks `[INFERENCE]`.

## Kill-switch procedure

1. **Measure.** Compute notional equity at least at every weekly review and before every entry. Track its running peak.
2. **Trigger.** If notional equity ≤ 90% of the peak, the kill-switch is **on**. Write the date and both numbers in the journal `notes`.
3. **Stop new risk.** Cancel all unfilled entry orders. Place no new entries, including at the next rebalance.
4. **Keep managing open positions** by the S1 exit rules and their existing GTC stops. Do not widen stops, add to losers or "win it back".
5. **Review in writing within a week:**
   - adherence %, and every breach with its emotion tag;
   - data, order or sizing errors;
   - whether the drawdown is within what `ex08` Part F's trade bootstrap produced. In the 2026-11-18 real-data run, the 95th-percentile maximum drawdown over 100 trades was −15.1%. That is an illustration from a survivorship-biased backtest, not a forecast;
   - the market regime (SPY versus its SMA200).
6. **Restart (learner-editable default).** Resume entries no earlier than the next rebalance, and only if the review found no unfixed process error. From that date, treat restart equity as the new peak. This matches the backtest, which pauses for 20 sessions and then resets the peak. Record the restart in `notes`.
7. **Record it for go-live.** A kill-switch event is part of your record. The go-live checklist treats "kill-switch hit" as a reason for "not yet" ([10_go_live_checklist.md](10_go_live_checklist.md)). `ex09` reports `kill_switch_hit` from **realised** P&L only, so check open P&L yourself.

## Limits of paper trading

- **Fills are simulated.** Alpaca's paper engine ignores market impact, information leakage, slippage due to latency, queue position, price improvement, regulatory fees and dividends. It does not check order size against quoted size, and it fills partially at random ([PF-01](04_resources_catalog.md#pf-01), "Paper vs Live" and "Rules and Assumptions"). IBKR fills at the top of the book ([PF-08](04_resources_catalog.md#pf-08)).
- **Backtest, paper and live differ for structural reasons:** data, modelling and brokerage ([TL-24](04_resources_catalog.md#tl-24)). Backtests usually assume zero slippage unless it is modelled ([TL-22](04_resources_catalog.md#tl-22)).
- **The data feed is partial.** Alpaca paper shows IEX-only data ([PF-04](04_resources_catalog.md#pf-04)). See [05_platform_comparison.md](05_platform_comparison.md#data-feed-caveats-iex).
- **No money is at stake.** Paper trading tests whether you follow rules when nothing real is lost. It cannot show how you will behave when real euros are at risk. Chapter 8 ([psychology and discipline](02_chapters/ch08-psychology-and-discipline.md)) and [11_base_rates_and_risks.md](11_base_rates_and_risks.md) discuss this.
- **The sample is tiny.** A few trades in two months say almost nothing about expectancy (Lesson 12, [Chapter 2](02_chapters/ch02-returns-statistics-volatility.md)).
- **Not trading real money is a valid outcome** of this course.
