# Chapter 4 — Strategy families for 4–6 weeks

## Overview
This chapter looks at four families of rules that fit a 4–6 week hold: time-series momentum (trend), cross-sectional momentum (relative strength), pullbacks and short-term reversal, and breakouts, with post-earnings drift as an awareness topic. For each family you read the academic evidence for it and against it, and you ask why an edge might exist and why it might fade. In parallel, paper trading starts: on the first day of the chapter you write down S1, a simple momentum strategy with a market-regime filter, and place its first paper orders. From Lesson 22 on, every lesson includes a short paper-trading task that follows [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Paper trading here is practice in process. It is not a test of whether S1 makes money, and nothing in this chapter is a recommendation to trade real money.

**Learning objectives:** LO4 — describe four strategy families that fit 4–6 week holds, their economic or behavioural rationale, and the academic evidence for and against them; LO7 — run S1 in a paper account with written rules, a pre-trade check and a journal; LO6 — explain why published edges weaken and why one backtest is not evidence; LO9 — state honestly how few trades this paper phase will produce.

**Milestone:** S1 rules written into your trading plan; first S1 paper orders placed and logged (suggested: signal Wed 09 Dec 2026, orders for Thu 10 Dec); a one-page spec for each of the four families; Quiz 4 done.

**Difficulty:** Intermediate.

**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L22 Time-series momentum, S1 rules, first paper trades | 90 | 0 |
| L23 Cross-sectional momentum and relative strength | 83 | 48 |
| L24 Pullback in an uptrend and short-term reversal | 73 | 0 |
| L25 Breakouts; post-earnings drift (awareness) | 75 | 0 |
| L26 Why edges exist and decay | 75 | 0 |
| L27 Project: one-page spec per family + Quiz 4 | 155 | 0 |
| L28 Light review + journal check | 25 | 0 |
| **Total** | **576** | **48** |

Core minutes add up every non-optional time label. Optional minutes count only the optional Watch / Listen item. Optional deep dives are extra and never counted.

## Lesson 22 — Time-series momentum, S1 rules, first paper trades

**Objective:** Summarise the evidence on time-series momentum, write S1's rules into your plan, and place S1's first paper orders.

**Learning outcomes:** LO4, LO7

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 30 min):** [PA-07](../04_resources_catalog.md#pa-07) *Time series momentum*, Tobias J. Moskowitz, Yao Hua Ooi & Lasse Heje Pedersen (Journal of Financial Economics, 2012) — Abstract and 1. Introduction (pp. 228–230, about 25 minutes) — <https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf> — free author PDF. Two authors work at AQR, which runs trend strategies. Also read [PF-01](../04_resources_catalog.md#pf-01) Alpaca *Paper Trading* documentation — section "Rules and Assumptions" (about 5 minutes) — <https://docs.alpaca.markets/us/docs/paper-trading> — free.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex05`](../exercises/ex05_strategy_signals.py) Part A — Load data, Part C — Today's S1 candidates with entry limit, ATR stop and size for $5,000, and Part D — Save. Run `uv run python ex05_strategy_signals.py` (real mode) after the US close on the signal day. Copy the S1 rules below into your trading plan. Expected file: `output/ex05_candidates.csv` with 5 rows (ticker, rank, close, `entry_limit`, `atr20`, `initial_stop_if_filled_at_limit`, `shares`, `risk_usd`, `regime_on`). Self-check: `SELF-CHECK PASSED: ex05`, and no row has `risk_usd` above $37.50. If the download fails, the script stops with `Download failed … rerun with --synthetic`. Synthetic data are fine for practice, but never place paper orders from synthetic candidates.

**Trading practice (≈ 20 min):** First S1 rebalance, following [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Check the regime (`regime_on`). For each of the 5 candidates, check the earnings date and confirm `shares` > 0. Then place DAY limit buy orders at `entry_limit`, before the next open (Thu 10 Dec 2026 on the suggested calendar). Open a journal row for each order in [`trade_journal_template.csv`](../sheets/trade_journal_template.csv) (columns explained in [`08_trade_journal_template.md`](../08_trade_journal_template.md)). The step-by-step list is below.

**Journal prompt (≈ 5 min):** How did it feel to place orders you did not choose yourself? Did you want to override the list? Note any name you were tempted to swap, and why.

**Total time:** 90 min   **Sources verified on:** 2026-11-18

**Suggested date:** Wed 09 Dec 2026

### Notes
Time-series momentum asks one question about each asset: has it gone up over the past months? If yes, hold it. If not, don't. Moskowitz, Ooi and Pedersen found this effect in all 58 liquid futures and forward contracts they studied: equity indexes, currencies, commodities and bonds. Returns persisted for 1 to 12 months and partly reversed over longer horizons. From January 1985 to December 2009, the 12-month strategy was positive for all 58 contracts, and statistically significant at the 5 % level for 52 of them ([PA-07](../04_resources_catalog.md#pa-07)). A later study by the same group simulated trend following on 67 markets back to 1880. It found positive average returns in every decade, gains in 8 of the 10 largest drawdowns of a 60/40 portfolio, an average Sharpe ratio of about 0.4 per market, and drawdowns of its own of up to 25 % ([PA-08](../04_resources_catalog.md#pa-08)).

Reasons for caution:
- the authors work at a firm that sells trend strategies ([PA-07](../04_resources_catalog.md#pa-07), [PA-08](../04_resources_catalog.md#pa-08));
- the evidence is on diversified futures, not 40 US stocks;
- long-run averages hide long, deep drawdowns;
- published effects tend to weaken (Lesson 26, [PA-20](../04_resources_catalog.md#pa-20)).

**S1 is a hybrid.** Its regime filter applies time-series momentum to the market as a whole: new entries happen only while SPY closes above its 200-day average. Its stock selection is cross-sectional momentum: it ranks 40 stocks against each other (Lesson 23). The 30-trading-day time exit keeps holds inside the 4–6 week window.

**What one backtest showed, and why that isn't proof.** The real-data `ex06` run of 2026-11-18 (data to 2026-11-17) gave S1 with costs:

| | S1 (with costs) | SPY buy-and-hold |
|---|---|---|
| Total return | +93.5 % (CAGR 3.1 %) | +804.5 % |
| Sharpe ratio | 0.40 | — |
| Maximum drawdown | −17.0 % | −55.2 % |
| Trades | 624 | — |

That test has known flaws:
- the universe is today's large caps (survivorship bias);
- the data are free adjusted prices;
- the earnings rule was not simulated;
- stops were checked on closes.

It describes one flawed test, not the future. Chapter 6 asks whether it is evidence at all.

**Evidence reality check.** With 4–6 week holds, this course's paper phase produces very few closed trades. Counting NYSE trading days, an entry filled on Thu 10 Dec 2026 reaches its 30-day time exit at the close of Tue 26 Jan 2027 and is sold at the open of Wed 27 Jan, one day after Lesson 70 ([OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11)). By Lesson 70, the only closed trades will be stop-outs and names that dropped out of the top 10 at the 08 Jan rebalance: roughly 0–6 trades. Adding up to 5 time exits on 27 Jan, you should expect about 3–10 closed trades by the end of January. That is far too few to prove or disprove anything (Lesson 12). The paper phase teaches process, execution and what it feels like to follow rules. It is not statistical proof. See [`11_base_rates_and_risks.md`](../11_base_rates_and_risks.md).

### S1 rules (fixed defaults — copy verbatim into your plan)
- **Strategy S1 (paper-traded from L22)**:
  - Universe: `data/universe.csv` (in this repo: [`exercises/data/universe.csv`](../exercises/data/universe.csv); today's large caps, so survivorship-biased).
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

**Paper rebalance dates on the suggested calendar** (20 NYSE trading days, with 25 Dec 2026 and 01 Jan 2027 closed: [OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10), [OF-11](../04_resources_catalog.md#of-11)):

| Rebalance | Signal (close of) | Orders for the open of |
|---|---|---|
| 1 | Wed 09 Dec 2026 | Thu 10 Dec 2026 |
| 2 | Fri 08 Jan 2027 | Mon 11 Jan 2027 |
| 3 | Mon 08 Feb 2027 | after Lesson 70 |

The schedule is self-paced. If your first paper trade falls on a different day, that day is rebalance 1. Count 20 trading days from it using the holiday table in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Note that 09 Dec 2026 is an FOMC meeting day ([OF-13](../04_resources_catalog.md#of-13)). S1 has no FOMC rule, so it trades as usual. Write down how that feels.

### First paper trades — step by step
1. **Account.** Use the Alpaca paper account from Lesson 6 (primary platform in [`05_platform_comparison.md`](../05_platform_comparison.md)). Size every trade off $5,000, whatever balance the account shows, and ignore margin buying power. Alpaca paper accounts have margin and short selling enabled ([PF-01](../04_resources_catalog.md#pf-01)). S1 uses neither.
2. **Signal.** After Wednesday's US close (the NYSE core session ends at 4:00 p.m. ET: [OF-09](../04_resources_catalog.md#of-09)), run `ex05` in real mode.
3. **Checks per candidate.**
   - `regime_on` must be true.
   - `shares` must be > 0. If it is 0, skip the name.
   - No earnings within 5 trading days. Look up the date on the company's investor-relations page. Lesson 45 builds the full event calendar.
   - Heat stays ≤ 4 %.
4. **Orders.** Place a DAY limit buy at `entry_limit` for `shares` before Thursday's 9:30 a.m. ET open. Alpaca supports DAY and GTC time-in-force, and an OTO order can attach one stop-loss to an entry ([PF-02](../04_resources_catalog.md#pf-02)). If you place the stop after the fill instead, set it at fill − 2.5 × ATR(20).
5. **Journal.** Fill in `trade_id`, `strategy` (S1), `ticker`, `setup`, `signal_date`, `planned_entry`, `shares`, `initial_stop`, `planned_risk` and `emotion_entry` now. The fill columns come in Lesson 23.

**Paper fills are kinder than real ones.** Alpaca fills paper orders against the quoted best prices. It ignores order size against the quoted size, market impact, latency slippage, fees and dividends, and fills part of an order at random about 10 % of the time ([PF-01](../04_resources_catalog.md#pf-01)). Paper accounts get IEX-only market data ([PF-01](../04_resources_catalog.md#pf-01), [PF-04](../04_resources_catalog.md#pf-04)).

### Optional deep dive
- [PA-08](../04_resources_catalog.md#pa-08) *A Century of Evidence on Trend-Following Investing* — sections "Data" through "Performance over a Century" (pp. 15–17; free AQR PDF).
- [BK-01](../04_resources_catalog.md#bk-01) *Systematic Trading* — Ch.2 "Systematic Trading Rules" (paid).

## Lesson 23 — Cross-sectional momentum and relative strength

**Objective:** Explain cross-sectional momentum, the evidence for it, and its crash risk, and relate both to S1's ranking and regime filter.

**Learning outcomes:** LO4

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 33 min):** [PA-14](../04_resources_catalog.md#pa-14) *Momentum crashes*, Kent Daniel & Tobias J. Moskowitz (Journal of Financial Economics, 2016) — Abstract and 1. Introduction (pp. 221–223, about 30 minutes) — <https://www.kentdaniel.net/papers/published/jfe_16.pdf> — free (CC BY); and [PA-06](../04_resources_catalog.md#pa-06) *Returns to Buying Winners and Selling Losers*, Narasimhan Jegadeesh & Sheridan Titman (Journal of Finance, 1993) — Abstract (about 3 minutes) — <https://econpapers.repec.org/article/blajfinan/v_3a48_3ay_3a1993_3ai_3a1_3ap_3a65-91.htm> — abstract free; full text paywalled (free legal route: library).

**Watch / Listen (optional, ≈ 48 min):** [AV-02](../04_resources_catalog.md#av-02) *Better System Trader 013: Trend Following in Stocks: Why It Doesn't Work (And What Does)*, host Andrew Swanscott, guest Andreas F. Clenow, 29 Jun 2015 — <https://bettersystemtrader.com/013-andreas-clenow/> — 48:16, no verified timestamps — free. It is a practitioner's view of stock momentum ranking, a market filter and risk-based sizing. The guest is an asset manager who sells books.

**Exercise (≈ 20 min):** [`ex05`](../exercises/ex05_strategy_signals.py) Part B — Signal definitions (all use data up to and including day t only). Run Parts A–B, then print the top 10 for the last date with `sig["momentum_rank"].iloc[-1].sort_values().head(10)`. Save the list in your notes: names that leave the top 10 at the next rebalance are exited. Self-check: ranks 1–5 match the tickers in `output/ex05_candidates.csv` from Lesson 22, as long as the data end on the same date.

**Trading practice (≈ 15 min):** Fill day ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)). After the open on Thu 10 Dec 2026, check which DAY limit orders filled. Unfilled orders expire and are skipped. For every fill, confirm that a GTC stop is active at fill − 2.5 × ATR(20). Record `entry_date`, `fill_price` and `initial_stop`, recompute heat, and note slippage (`fill_price` − `planned_entry`).

**Journal prompt (≈ 5 min):** If an order did not fill and the stock then rose, what did you feel? Write the rule that applies ("unfilled → skip") and whether you were tempted to chase.

**Total time:** 83 min   **Sources verified on:** 2026-11-18

**Suggested date:** Thu 10 Dec 2026

### Notes
Cross-sectional momentum compares stocks with each other rather than with their own past. Rank a universe by its return over the past months, buy the strongest and (in the academic version) sell the weakest. Jegadeesh and Titman found that buying past winners and selling past losers earned significant positive returns over 3- to 12-month holding periods in US stocks from 1965 to 1989. Part of the first-year abnormal return disappeared over the following two years ([PA-06](../04_resources_catalog.md#pa-06), [PA-14](../04_resources_catalog.md#pa-14)). S1 is a small long-only version of this idea: it ranks 40 large caps by their 126-day return, skipping the last 5 days, and holds the top 5.

**The evidence against: crashes.** Daniel and Moskowitz studied US momentum from 1927 to 2013. The two worst months for a long-winners, short-losers strategy were July and August 1932, when the past-loser decile rose 232 % and the past-winner decile only 32 %. From March to May 2009, losers rose 163 % and winners 8 %. Crashes happen in "panic" states: after market falls, while volatility is high, and as the market rebounds. A dynamic version that scaled exposure down in such states roughly doubled the static strategy's alpha and Sharpe ratio ([PA-14](../04_resources_catalog.md#pa-14)). The paper also reports that after large market declines, the loser decile's beta can exceed 3 and the winner decile's can fall below 0.5 ([PA-14](../04_resources_catalog.md#pa-14); single source). Moskowitz discloses a consulting relationship with AQR ([PA-14](../04_resources_catalog.md#pa-14)).

What this means for S1 (reasoning, not tested results):
- **Long-only.** S1 has no short leg, and in those episodes the short leg did most of the damage. A long-only winners portfolio would more likely have lagged a sharp rebound than crashed.
- **Low beta at the wrong moment.** After a market fall, the winners S1 holds may have low beta. They can sit still while beaten-down stocks surge.
- **Regime filter.** The SPY > SMA200 rule blocks new entries after big declines. That is loosely related to the paper's finding that panic states are dangerous, but S1's filter is a simple rule, not the paper's dynamic strategy, and Chapter 6 tests it (`ex08` Part G).

**Other cautions.** Momentum has been public since 1993. Lesson 26 shows that published effects weaken ([PA-20](../04_resources_catalog.md#pa-20)). Momentum also trades often, so costs matter (Lesson 31). And because S1's universe is today's large caps, a backtest over it partly picks stocks that we already know became winners.

Momentum is one of the most studied effects in finance. That makes it a reasonable first strategy to learn the process on. It does not make it a safe bet.

### Optional deep dive
- [PA-14](../04_resources_catalog.md#pa-14): continue past the introduction to the sections on market states, if you want the full argument.

## Lesson 24 — Pullback in an uptrend and short-term reversal

**Objective:** Describe the short-term reversal evidence, explain why a pullback rule combines reversal with trend, and judge its fit with a 4–6 week hold.

**Learning outcomes:** LO4, LO2

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 18 min):** [PA-09](../04_resources_catalog.md#pa-09) *Evidence of Predictable Behavior of Security Returns*, Narasimhan Jegadeesh (Journal of Finance, 1990) — abstract (about 4 minutes) — <https://econpapers.repec.org/article/blajfinan/v_3a45_3ay_3a1990_3ai_3a3_3ap_3a881-98.htm> — abstract free, paper paywalled (library); [PA-10](../04_resources_catalog.md#pa-10) *Fads, Martingales, and Market Efficiency*, Bruce N. Lehmann — NBER Working Paper 2533 abstract (about 4 minutes) — <https://www.nber.org/papers/w2533> — free; and [BK-05](../04_resources_catalog.md#bk-05) *Quantitative Trading* (Revised 2nd ed.), Ernest P. Chan — Ch.7 "Mean-Reverting versus Momentum Strategies" (pp. 134–137, about 10 minutes) — ISBN 9781394378043 — paid (paperback $28.00, e-book $17.00 at Wiley US); free legal route: library loan.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex05`](../exercises/ex05_strategy_signals.py) Part B — Signal definitions. Count how often the pullback signal (close above SMA200 and 2-day RSI below 10) fires per year: `sig["pullback"].sum().sum() / years`, with `years = len(spy) / 252`. Do the same for `sig["trend_filter"]`. Expected output: two numbers in your notes. Self-check: the pullback count is far smaller than the number of stock-days above SMA200, because the pullback is a subset of that condition.

**Trading practice (≈ 15 min):** Daily check ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)). Confirm that every open position still has its GTC stop. If a stop filled, complete the row: `exit_date`, `exit_price`, `exit_reason`, `fees`, `r_multiple`, `emotion_exit`. Check paper equity against the −10 % kill-switch. No new entries until the next rebalance.

**Journal prompt (≈ 5 min):** One of your positions may be down already. Did you feel the urge to "buy the dip"? Which S1 rule answers that urge?

**Total time:** 73 min   **Sources verified on:** 2026-11-18

**Suggested date:** Fri 11 Dec 2026

### Notes
Momentum says winners keep winning for months. Reversal says that over very short horizons, they partly give it back. Jegadeesh found highly significant negative first-order serial correlation in monthly individual stock returns, and positive correlation at longer lags, strongest at 12 months. From 1934 to 1987, portfolios built from the extreme forecast deciles differed in abnormal return by 2.49 % a month ([PA-09](../04_resources_catalog.md#pa-09), [PA-10](../04_resources_catalog.md#pa-10)). Lehmann found that one week's winners and losers tend to reverse sharply the following week, and that the apparent profits survived corrections for thin trading, bid-ask spreads and plausible transaction costs ([PA-10](../04_resources_catalog.md#pa-10), [PA-09](../04_resources_catalog.md#pa-09)). Chan contrasts mean-reverting and momentum strategies as two basic styles ([BK-05](../04_resources_catalog.md#bk-05)).

**Pullback in an uptrend** tries to combine both effects: buy short-term weakness in a stock that is strong over the long term. `ex05` defines it as close above the 200-day average and 2-day RSI below 10. The research for this plan found **no verified paper that tests this rule**. Its case rests on combining two separate findings, and that combination has not been shown to work. Treat it as an untested idea.

Evidence against, and fit problems:
- **Horizon mismatch.** The reversal evidence is about one week to one month. A 4–6 week hold uses up the reversal quickly and then relies on trend. This is reasoning from the papers' horizons, not a tested result.
- **Age and costs.** The cited samples end in the 1980s. Short-horizon rules trade often, and costs fall harder on small accounts (Lesson 31).
- **Signal frequency.** Your exercise count shows how rarely the pullback fires. Rare signals mean even fewer closed trades for evaluation.

**How S1 uses reversal.** S1 measures momentum over 126 days but skips the last 5. The reason is the weekly reversal effect ([PA-10](../04_resources_catalog.md#pa-10)): last week's jump is partly noise that tends to reverse. The academic convention skips a longer gap; S1's 5 days is a design choice, not a tested optimum. Lesson 37 shows how to test how sensitive results are to such choices.

**Behaviourally,** a pullback rule feels comfortable: buying something "on sale" is easier than buying something that has already gone up a lot. That feeling is not evidence. The journal prompt asks you to notice it.

### Optional deep dive
- [BK-08](../04_resources_catalog.md#bk-08) *Trading Systems and Methods*, Perry J. Kaufman — Ch.15 "Short-Term Patterns" (paid, reference work).

## Lesson 25 — Breakouts; post-earnings drift (awareness)

**Objective:** Define a breakout rule and explain how it relates to trend, and summarise what a review says about post-earnings drift and why S1 still avoids holding through earnings.

**Learning outcomes:** LO4

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 25 min):** [PA-13](../04_resources_catalog.md#pa-13) *A Review of the Post-Earnings-Announcement Drift*, Josef Fink (University of Graz working paper, 2020; Journal of Behavioral and Experimental Finance, 2021) — Abstract and §1.1–1.3 — <https://static.uni-graz.at/fileadmin/sowi/Working_Paper/2020-04_Fink.pdf> — free working paper.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex05`](../exercises/ex05_strategy_signals.py) Part B — Signal definitions. Count how often the 55-day breakout (close above the highest high of the previous 55 days) fires per year, as in Lesson 24. Then check how many of today's top-5 momentum names are also in breakout: `sig["breakout"].iloc[-1][top5]`. Expected output: a yearly count and a list of overlaps. Self-check: the breakout column is 1 only on days when the close beats the prior 55-day high. Spot-check one date by hand.

**Trading practice (≈ 10 min):** Earnings check ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)). For each open position, look up the next earnings date on the company's investor-relations page and write it in the journal (`earnings_in_hold`, `notes`). Mark any position that would report before its 30-day exit, and the rule that will apply: exit before earnings unless the position is ≥ +1R. Markets are closed today (Saturday).

**Journal prompt (≈ 5 min):** If a stock you hold reports while it is up only +0.5R, the rule says sell. How would you feel if it then jumped? Write down why you will follow the rule anyway, or what evidence would make you change it.

**Total time:** 75 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sat 12 Dec 2026

### Notes
**Breakouts.** A breakout rule buys when the price closes above its highest high of the last N days. `ex05` uses N = 55. It is a close cousin of trend following: a stock at a multi-month high has, by definition, gone up recently. The research for this plan found **no verified academic paper that tests stock breakout rules on their own**. Carver's *Leveraged Trading* includes a breakout rule ([BK-02](../04_resources_catalog.md#bk-02)), but in the context of leveraged futures and CFDs, which this plan does not use. So the evidence for breakouts in this course is indirect: it borrows from the time-series momentum papers (Lesson 22), and that is a weaker basis. Your overlap check in the exercise shows how often breakouts and S1's momentum picks are the same stocks. Heavy overlap means a breakout rule would add little that S1 lacks.

**Post-earnings-announcement drift (PEAD).** After a company reports earnings that differ a lot from expectations, its price tends to keep moving in the direction of the surprise for weeks. According to Fink's review, Bernard and Thomas (1989) found that stocks in the highest and lowest earnings-surprise deciles drifted about 2 % over 60 trading days in the direction of the surprise. A long-short portfolio therefore earned about 4 % per quarter, roughly 18 % annualised. The review also reports that later studies find the drift getting smaller ([PA-13](../04_resources_catalog.md#pa-13)). Treat these numbers with care: they come from one secondary source, because the original papers were not readable in this research run.

**Why S1 still exits before earnings.** S1's rule (exit before earnings unless ≥ +1R, no entry within 5 trading days) deliberately avoids holding through the announcement gap. PEAD suggests a cost of doing so: some of the move happens after the report, and S1 is often out by then. This is a trade-off you cannot resolve with the evidence here:
- *for the rule:* the announcement gap can produce losses well beyond −1R (Lesson 15), and a $5,000 account cannot diversify that away;
- *against the rule:* it may give up drift and adds extra exits and costs.

A PEAD strategy would also need reliable earnings-surprise data, which the free data in this course do not provide. That is why PEAD stays an awareness topic.

Trading practice today is the practical side of the same rule. Missing an earnings date is one of the easiest ways to break S1 without noticing.

### Optional deep dive
- [BK-02](../04_resources_catalog.md#bk-02) *Leveraged Trading*, Robert Carver — Ch.8 "Adding new trading rules" (the breakout rule; paid; leveraged-products context, awareness only).

## Lesson 26 — Why edges exist and decay

**Objective:** Name the main reasons a trading edge can exist, quantify how much published edges have weakened, and write down what that implies for S1.

**Learning outcomes:** LO4, LO6, LO9

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [PA-20](../04_resources_catalog.md#pa-20) *Does Academic Research Destroy Stock Return Predictability?*, R. David McLean & Jeffrey Pontiff (Journal of Finance, 2016) — Abstract and Introduction (manuscript pp. 1–5, about 25 minutes) — <https://tevgeniou.github.io/EquityRiskFactors/bibliography/AcademicReviewFactor.pdf> — free author manuscript; and [CO-02](../04_resources_catalog.md#co-02) MIT 15.401 *Finance Theory I* (Fall 2008), Andrew W. Lo — Lecture 21 "Efficient Markets" slides 20–26 (about 10 minutes) — <https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/pages/video-lectures-and-slides/efficient-markets/> — free (OCW).

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 15 min):** [`ex05`](../exercises/ex05_strategy_signals.py) Part E — Look-ahead test: cutting off the future must not change the past. Run the cell and read how it works: it recomputes every signal on data cut off half-way and checks that nothing before the cut changes. Then write two sentences on why a backtest that "sees the future" would show an edge that cannot exist in live trading. Expected output: `Signals before <date> are identical with and without later data: no look-ahead.` Self-check: the script finishes with `SELF-CHECK PASSED: ex05`.

**Trading practice (≈ 10 min):** Weekly review ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md), weekly review template). Record rule adherence (orders placed as specified?), any closed R, slippage on fills, current heat and distance to the kill-switch. Markets are closed today (Sunday).

**Journal prompt (≈ 5 min):** Suppose S1's edge has already halved since momentum was published. Would you still paper-trade it? What are you actually trying to learn from this paper phase?

**Total time:** 75 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sun 13 Dec 2026

### Notes
Before trusting any rule, ask who is on the other side and why they keep losing. Three broad answers come up in this course:
- **Risk.** The return is payment for bearing a risk others avoid. Momentum's crash risk (Lesson 23, [PA-14](../04_resources_catalog.md#pa-14)) is one candidate.
- **Behaviour.** Investors react slowly or too strongly to news. Post-earnings drift (Lesson 25, [PA-13](../04_resources_catalog.md#pa-13)) is often read this way.
- **Limits to arbitrage.** Costs, capital and career risk stop professionals from trading the effect away.

Lo's Adaptive Markets slides put it plainly: the risk/reward relation is not stable, risk premia vary over time, limited arbitrage opportunities appear from time to time, and strategies "wax and wane". Shiller calls the efficient-markets hypothesis a "half-truth" ([CO-02](../04_resources_catalog.md#co-02), [CO-04](../04_resources_catalog.md#co-04)).

**Edges decay.** McLean and Pontiff studied 97 published return predictors. Long-short returns were 26 % lower out of sample, before publication, and 58 % lower after publication. They attribute the extra 32 percentage points to investors trading on the published results. Predictors with higher in-sample returns decayed more ([PA-20](../04_resources_catalog.md#pa-20), [PA-15](../04_resources_catalog.md#pa-15)). The "out-of-sample but before publication" drop matters too. Part of a published result was never real: it was the luck of the sample that was chosen.

**Many results are false to begin with.** Harvey, Liu and Zhu reviewed 313 papers on cross-sectional return patterns. They argue that a new factor needs a t-statistic above 3.0, not the usual 2.0, and that most claimed findings in financial economics are likely false ([PA-15](../04_resources_catalog.md#pa-15)). Chapter 6 applies the same logic to your own backtests.

What this implies for S1 (reasoning, not tested results):
1. Momentum is among the most published effects since 1993 ([PA-06](../04_resources_catalog.md#pa-06)). Assume any remaining edge is smaller than the historical studies show.
2. S1's own backtest is weaker still as evidence. It is one specification on a survivorship-biased universe, before any correction for the variants you will try.
3. Costs come straight off a shrinking edge, and a small account pays proportionally more per trade (Lesson 31).
4. The honest default is that S1 may have no edge at all after costs. The paper phase tests your process, not S1's profitability.

The exercise links to this: a backtest with look-ahead bias creates an edge that never existed. Decay is about real edges fading. Look-ahead is about fake ones. Both make history look better than the future will be.

### Optional deep dive
- [PA-15](../04_resources_catalog.md#pa-15) *… and the Cross-Section of Expected Returns* — Abstract and Introduction (pp. 5–7; free author PDF).

## Lesson 27 — Project: one-page spec per strategy family + Quiz 4

**Objective:** Write a one-page specification for each of the four families, using `ex05`, with the evidence for and against each, and take Quiz 4.

**Learning outcomes:** LO4, LO5, LO7

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 0 min):** none required. Re-use the Lesson 22–26 readings.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 120 min):** Run [`ex05`](../exercises/ex05_strategy_signals.py) from top to bottom (Parts A–E). Use its signal definitions and counts to write four one-page specs (about 25 minutes each) with the template below: (1) time-series trend filter, (2) cross-sectional momentum rank (= S1), (3) pullback in an uptrend, (4) 55-day breakout. Save them as one Markdown file in your notes. Then take Quiz 4 in [`09_quizzes_and_answer_keys.md`](../09_quizzes_and_answer_keys.md) (about 20 minutes) without looking at the answers. Expected files: `output/ex05_signal_counts.csv`, `output/ex05_candidates.csv` and your spec file. Self-check: `SELF-CHECK PASSED: ex05`. Each spec has every heading filled and at least one citation in both "Evidence for" and "Evidence against" (or the words "no verified source").

**Trading practice (≈ 15 min):** Daily check ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)). Confirm the stops, update the journal for any exits, check heat and the kill-switch, and make sure every journal row for the 10 Dec orders is complete.

**Journal prompt (≈ 10 min):** Which family do you find most convincing, and is that because of the evidence or because of how it feels to trade? Which spec has the weakest "Evidence for" section?

**Total time:** 155 min   **Sources verified on:** 2026-11-18

**Suggested date:** Mon 14 Dec 2026

### Notes
A one-page spec forces a strategy idea into a form that can be tested and followed. If something cannot be written as a rule, it cannot be backtested (Chapter 5) or traded consistently. Write the spec before you look at any backtest numbers. Otherwise the spec tends to be shaped to fit the results, which is the overfitting problem of Chapter 6.

Use the evidence from this chapter honestly:
- **Time-series trend.** Strong evidence in diversified futures over long periods, with deep drawdowns, from authors at a firm that runs such strategies ([PA-07](../04_resources_catalog.md#pa-07), [PA-08](../04_resources_catalog.md#pa-08)).
- **Cross-sectional momentum.** Founding evidence over 3–12 months ([PA-06](../04_resources_catalog.md#pa-06)). Severe crashes in panic rebounds ([PA-14](../04_resources_catalog.md#pa-14)). Likely weakened by publication ([PA-20](../04_resources_catalog.md#pa-20)).
- **Pullback in an uptrend.** Short-term reversal evidence only ([PA-09](../04_resources_catalog.md#pa-09), [PA-10](../04_resources_catalog.md#pa-10)). No verified test of the combined rule.
- **Breakout.** No verified academic test for stocks. Indirect support from trend evidence only.

Use `ex05`'s counts in the "Signal frequency" line. A family that fires a few times a year across 40 stocks produces even fewer closed trades than S1, so judging it takes even longer.

The "Fit with a 4–6 week hold" line matters. Reversal effects live at one week to one month ([PA-10](../04_resources_catalog.md#pa-10)), while momentum effects run for months ([PA-06](../04_resources_catalog.md#pa-06), [PA-07](../04_resources_catalog.md#pa-07)). A spec whose rationale expires in a week does not suit this course's holding period, however good the idea.

The "What would make me stop" line connects to Lesson 26. Write a concrete condition, such as a drawdown level or an adherence failure, not "if it stops working".

Paper trading continues alongside the project. Only S1 is traded. The other three specs are for understanding and for possible later testing. Adding them to the paper account now would mix rules and make the journal useless for evaluating any one of them.

### One-page spec template
- **Name and family**
- **Rationale** (risk, behaviour or limits to arbitrage; one paragraph)
- **Evidence for** (catalog IDs)
- **Evidence against** (catalog IDs, or "no verified source")
- **Universe**
- **Signal** (exact rule, from `ex05` Part B)
- **Entry** (order type, time-in-force)
- **Initial stop and size** (from your Lesson 20 risk rules)
- **Exits**
- **Signal frequency** (from your `ex05` counts)
- **Fit with a 4–6 week hold**
- **Costs and practical issues** (whole shares, earnings, data)
- **What would make me stop**

### Optional deep dive
- [BK-06](../04_resources_catalog.md#bk-06) *Evidence-Based Technical Analysis*, David Aronson — Ch.7 "Theories of Nonrandom Price Motion" (paid; length not verified).

## Lesson 28 — Light review + journal check

**Objective:** Check that every journal row for the first S1 orders is complete and consistent, and fix any gaps.

**Learning outcomes:** LO7, LO8

**Difficulty:** Beginner

**Notes (≈ 5 min):** see below

**Read (≈ 0 min):** none

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 10 min):** Journal audit. Open your journal (same columns as [`trade_journal_template.csv`](../sheets/trade_journal_template.csv)). For each S1 order since Lesson 22, check the list in the Notes. Compare your layout with the fictional [`sample_trade_journal.csv`](../sheets/sample_trade_journal.csv). Self-check: every row has `trade_id`, `signal_date`, `planned_entry`, `shares`, `initial_stop`, `planned_risk` and `rule_followed` filled, and `planned_risk` ≤ $37.50.

**Trading practice (≈ 5 min):** Daily check ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)). Stops active, exits logged, heat and kill-switch checked.

**Journal prompt (≈ 5 min):** Add the Quiz 4 questions you missed to your "What I still don't understand" list. Was there any moment this week when you wanted to break an S1 rule? Write it down even if you didn't.

**Total time:** 25 min   **Sources verified on:** 2026-11-18

**Suggested date:** Tue 15 Dec 2026

### Notes
The journal is the only data your paper phase produces, and with so few trades every row counts (Lesson 22). A missing field now becomes a guess later, and guesses drift toward what you would like to believe. The journal columns are fixed so that `ex09` and `ex10` can read them in Chapters 7 and 8:

`trade_id,strategy,ticker,setup,signal_date,entry_date,planned_entry,fill_price,shares,initial_stop,planned_risk,exit_rule,exit_date,exit_price,exit_reason,fees,r_multiple,rule_followed,rule_breach_note,emotion_entry,emotion_exit,earnings_in_hold,notes,data_note`

Check each row for:
- **Unfilled orders.** Keep the row with an empty `fill_price` and the note "unfilled → skip". Skipped trades are part of the record.
- **Slippage.** `fill_price` − `planned_entry` is your first measure of the gap between assumptions and reality. The backtest assumes 10 bps slippage plus $1 commission per order (`finlearn/config.py`). Paper fills ignore market impact, latency slippage and fees ([PF-01](../04_resources_catalog.md#pf-01)), so paper slippage is probably optimistic too.
- **Stop.** `initial_stop` should equal fill − 2.5 × ATR(20), and a GTC stop should exist at the broker. Record the stop you actually placed, even if it was wrong. Then fix the order and note the breach.
- **Rule adherence.** Mark `rule_followed` honestly. A breach recorded is useful data. A breach hidden makes the adherence figure, a go-live criterion (≥ 90 %), meaningless.
- **Emotion.** One or two words in `emotion_entry` are enough. Chapter 8 analyses these.
- **Earnings.** Fill in `earnings_in_hold` from Lesson 25.

The fictional sample journal shows what a "not yet" record looks like. Its 12 trades include two rule breaches: an ignored stop and an early profit-take. They put adherence at 10/12 = 83.3 %, below the 90 % threshold. Your journal will probably have fewer rows by now. That is expected.
