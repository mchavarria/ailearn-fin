# Chapter 9 — Portfolio-level thinking

## Overview
So far you have judged each S1 trade on its own. This chapter looks at the whole paper book. You will measure how correlated your positions are and how much of the account sits in one sector. You will see what the SPY regime filter does and does not do, how the −10 % kill-switch works, and how S1 and SPY behaved in three historical stress windows. The chapter ends with two outputs: a one-page portfolio risk report built with `ex11`, and a dated version 2 of your written risk rules. Any proposed rule change needs evidence before you adopt it. The paper calendar is quiet. The last S1 rebalance was Fri 08 Jan 2027 and the next is Mon 08 Feb 2027. Mon 18 Jan 2027 is an NYSE holiday ([OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)). The first forced time exits for December entries come at the close of Tue 26 Jan 2027 (Chapter 10). Daily work is monitoring: stops, equity, the running peak, and upcoming earnings dates.

**Learning objectives:** LO2 — compute drawdown and recovery maths for the whole account; LO3 — measure portfolio heat, concentration and correlation, not only per-trade risk; LO4 — explain why a market-regime filter suits a momentum strategy; LO5 — stress-test S1 on historical windows and state the limits of that test; LO7 — run daily monitoring and attribute paper results to their sources; LO8 — use a pre-committed kill-switch against panic and hope.
**Milestone:** Portfolio risk report (`ex11`) and written risk rules v2 (dated, with evidence for any change). Quiz 9.
**Difficulty:** Intermediate
**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L57 — Diversification and correlation in practice | 85 | 29 |
| L58 — Exposure limits and concentration | 75 | 0 |
| L59 — Market-regime filters | 80 | 25 |
| L60 — Drawdown management and kill-switch | 70 | 78 |
| L61 — Attribution and stress tests | 88 | 0 |
| L62 — Project: portfolio risk report + updated rules, Quiz 9 | 170 | 0 |
| L63 — Light review | 30 | 0 |
| **Total** | **598** | **132** |

## Lesson 57 — Diversification and correlation in practice
**Objective:** Measure how correlated your S1 holdings are, and work out how many independent bets you really hold.
**Learning outcomes:** LO2, LO3
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 30 min):** [BK-17](../04_resources_catalog.md#bk-17) *Principles of Finance*, Julie Dahlquist & Rainford Knight (OpenStax) — §14.1 "Correlation Analysis" (pp. 410–416) and §15.2 "Risk and Return to Multiple Assets" (pp. 450–453), about 25 min — https://openstax.org/details/books/principles-finance — free (CC BY-NC-SA 4.0); plus [CO-01](../04_resources_catalog.md#co-01) MIT 18.S096 *Topics in Mathematics with Applications in Finance* (Fall 2013), Lecture 7 notes "Value At Risk (VAR) Models", slides 36–37, about 5 min — https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ — free (OCW)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** [`ex11_portfolio_risk.py`](../exercises/ex11_portfolio_risk.py) Part A — Load data and current holdings; Part B — Correlation: recent (60 days) vs longer (1 year). In `trading-plan/exercises`, run `uv run python ex11_portfolio_risk.py --synthetic` first, then without the flag. If you have your own journal, add `--journal <path to your CSV>`. Output: `output/ex11_correlation.png` and the printed average pairwise correlations. Self-check: the script asserts that both matrices are symmetric with a unit diagonal and ends with `SELF-CHECK PASSED: ex11`.
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md):
- After the close, compare each open position with its stop.
- Confirm that the GTC stops are still live at the broker.
- Update equity on the $5,000 notional and record the running peak.
- Check each holding's next earnings date. The rule: exit before earnings unless the position is ≥ +1R.
- Write today's 60-day and 1-year average correlation into the journal.
**Journal prompt (≈ 5 min):** Which two of your holdings move most alike? If both hit their stops on the same day, what would the account lose in R and in dollars?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Wed 13 Jan 2027

### Notes
S1 can hold up to five stocks. Five positions feel like five bets, but they act as five *independent* bets only if their returns are unrelated. Correlation measures how closely two return series move together, on a scale from −1 to +1 ([BK-17](../04_resources_catalog.md#bk-17) §14.1). When you combine positions, portfolio risk depends on each weight, each volatility and every pairwise correlation ([BK-17](../04_resources_catalog.md#bk-17) §15.2).

That textbook formula gives a useful shortcut. Take N equal-weighted positions that share a volatility σ and an average pairwise correlation ρ. Portfolio variance is then σ² × (1/N + (1 − 1/N) × ρ). For five stocks at 30 % annual volatility:

| Average correlation ρ | Portfolio volatility (5 stocks) |
|---|---|
| 0.0 | ≈ 13.4 % |
| 0.2 | ≈ 18.0 % |
| 0.5 | ≈ 23.2 % |
| 0.9 | ≈ 28.8 % |

At ρ = 0.9, your five positions behave almost like one. Adding names also helps less than you might expect. At ρ = 0.5, even an unlimited number of such stocks cannot push volatility below σ × √ρ ≈ 21.2 %.

S1's design can push correlation up. It buys the five names with the strongest 126-day returns, and stocks that rose together often share a driver. The universe file `data/universe.csv` holds 9 Technology names out of 40, plus 2 in Communication Services. This is an observation about the design, not a measured fact about your future holdings.

Correlation estimates also move over time. The MIT lecture notes on value at risk warn that measured correlations are not stable and can shift in stressed markets ([CO-01](../04_resources_catalog.md#co-01) Lec 7, slides 36–37). That is a single source, so check it on your own data. `ex11` Part B prints the average pairwise correlation over the last 60 trading days and over the last year, and draws both matrices side by side.

How to read your numbers:
- If the 60-day average is well above the 1-year average, your recent diversification is weaker than the longer history suggests.
- 60 daily returns is a small sample. Treat differences of a few hundredths as noise.
- Daily correlation says nothing about a single overnight gap, which can hit one name alone (Lesson 58).
- The universe is today's large caps, so it is survivorship-biased ([TL-21](../04_resources_catalog.md#tl-21)).

Do not change any S1 rule today. Write the numbers in your journal. Lesson 62 is where you decide, with evidence, whether a rule should change.

### Optional deep dive
[CO-04](../04_resources_catalog.md#co-04) Open Yale ECON 252 (Shiller), Lecture 4: Ch 4 "Harry Markowitz and the Origins of Portfolio Analysis" [00:21:09–00:29:41] and Ch 6 "Efficient Portfolio Frontiers" [00:39:55–01:00:21], about 29 min, free with transcript — https://oyc.yale.edu/economics/econ-252

## Lesson 58 — Exposure limits and concentration
**Objective:** Explain what each S1 exposure limit protects against, and measure your sector concentration.
**Learning outcomes:** LO3, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 20 min):** [CO-01](../04_resources_catalog.md#co-01) MIT 18.S096, Lecture 14 notes "Portfolio Theory", slides 22–25 (long-only, holding bounds, turnover and minimum-size constraints), about 10 min — https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ — free (OCW); plus [BK-05](../04_resources_catalog.md#bk-05) *Quantitative Trading*, rev. 2nd ed., Ernest P. Chan — Ch. 6 "Risk Management" (pp. 120–124), about 10 min — ISBN 9781394378043 — paid ($28 paperback, Wiley US); free legal route: library
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** [`ex11_portfolio_risk.py`](../exercises/ex11_portfolio_risk.py) Part C — Sector exposure of open positions (valued at fill price). Run it on the sample journal, then on your own journal with `--journal <path>`. Then enter your open positions in the heat table of [`position_sizing_calculator.xlsx`](../sheets/position_sizing_calculator.xlsx) (sheet "Calculator", E3:I15). Self-check: on the sample journal, the script prints Consumer Discretionary 19.2 %, Financials 18.0 %, Communication Services 14.0 % and cash 48.8 %. Your heat should equal the sum of `planned_risk` for open trades divided by 5,000 (sample: $126 → 2.52 %).
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): stops vs closes, live GTC stops, equity and peak, and earnings dates. Then write today's heat and the largest sector weight in the journal.
**Journal prompt (≈ 5 min):** If you could add one exposure rule, which would it be? What evidence would you need before you adopted it?
**Total time:** 75 min   **Sources verified on:** 2026-11-18
**Suggested date:** Thu 14 Jan 2027

### Notes
S1 limits exposure in four ways. These are learner-editable defaults, copied from the protocol:

> Size: min(0.75% equity / stop distance, 20% equity / price) whole shares. … Limits: max 5 positions, heat ≤ 4%.

Each limit guards against a different failure:
- **0.75 % risk per trade** assumes the stop fills near its price. It may not. A stop becomes a market order once it is triggered, and the fill can differ a lot from the stop price, for example after an overnight gap ([OF-02](../04_resources_catalog.md#of-02)).
- **20 % per position** limits the damage when that happens. Example: you hold 20 shares bought at $50 ($1,000, the full 20 %), with a stop that risks $37.50. If bad news makes the stock open at $37.50, the loss is $250. That is 5 % of the account, or about 6.7 R.
- **The cap also stops oversized bets on calm stocks.** Take an entry at $50 with ATR(20) = $0.60. The stop is 2.5 × 0.60 = $1.50 away, so 0.75 % sizing asks for 25 shares ($1,250, 25 % of equity). The cap cuts it to 20 shares.
- **Max 5 positions and heat ≤ 4 %** limit how much open risk you carry at once.

Portfolio-construction courses write such limits as explicit constraints: long-only, upper bounds on holdings, limits on turnover, and minimum trade sizes ([CO-01](../04_resources_catalog.md#co-01) Lec 14, slides 22–25). Chan's short section on risk management is the practitioner's view of the same topic ([BK-05](../04_resources_catalog.md#bk-05) Ch. 6).

S1 does **not** limit sector concentration. Heat of 3.75 % could sit entirely in one sector. `ex11` Part C prints the sector weights of your open positions, valued at fill price as a share of the $5,000 notional. Prices are not marked to market there. On the fictional sample journal, the three open positions (AMZN, META, GS) give Consumer Discretionary 19.2 %, Financials 18.0 %, Communication Services 14.0 % and 48.8 % cash.

A small account changes your exposure too:
- **Whole shares miss target weights.** You trade whole shares, so actual weights miss their targets ([TL-24](../04_resources_catalog.md#tl-24)).
- **Some top-5 names cannot be bought.** In the real-data `ex05` run on 2026-11-17 data, one LLY share would have broken both the 0.75 % risk budget and the 20 % cap, so S1 sized it at 0 shares.

So the book you hold is not the same as the top-5 list.

A rule such as "at most 2 positions per sector" is reasonable to *consider*. Write it down as a hypothesis for Lesson 62. Do not adopt it in the middle of open trades. Do not adopt it without a backtest (`ex06`) and a validation run (`ex08`) either, because every rule you add is one more choice fitted to the past.

## Lesson 59 — Market-regime filters
**Objective:** Explain what S1's SPY > SMA200 filter is meant to do, what it cannot do, and how S1 behaved in each regime.
**Learning outcomes:** LO4, LO5
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 25 min):** [PA-14](../04_resources_catalog.md#pa-14) "Momentum crashes", Kent Daniel & Tobias J. Moskowitz, *Journal of Financial Economics* 122(2), 2016 — Abstract and 1. Introduction (pp. 221–223). This is a re-read focused on crashes after market declines — https://www.kentdaniel.net/papers/published/jfe_16.pdf — free (open access, CC BY)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** [`ex08_validation.py`](../exercises/ex08_validation.py) Part G — Regimes: how does S1 do when SPY is above vs below its 200-day average? Run `uv run python ex08_validation.py` (first with `--synthetic`). Read the printed regime statistics (days, annualised return and Sharpe per regime), which are also saved under `regimes` in `output/ex08_validation.json`. Then run [`ex05_strategy_signals.py`](../exercises/ex05_strategy_signals.py) and note the line "SPY regime on (1 = yes)". Self-check: `SELF-CHECK PASSED: ex08` and `SELF-CHECK PASSED: ex05`.
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). Also record today's regime status (SPY close vs its SMA200). This is the last session before a three-day weekend: Mon 18 Jan 2027 is an NYSE holiday ([OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)). Check that every stop is GTC and not DAY.
**Journal prompt (≈ 5 min):** If SPY closed below its SMA200 tomorrow, what would S1 do with your open positions, and what would you *want* to do? Where do the two differ?
**Total time:** 80 min   **Sources verified on:** 2026-11-18
**Suggested date:** Fri 15 Jan 2027

### Notes
S1's regime rule is one line:

> Regime: new entries only if SPY close > SMA200.

Why would a momentum strategy want a market filter? Daniel and Moskowitz studied momentum crashes in US stocks from 1927 to 2013 ([PA-14](../04_resources_catalog.md#pa-14)):
- **Worst months.** Their long-short momentum portfolio had its worst months in July and August 1932, when past losers rose 232 % and past winners only 32 %. From March to May 2009, losers rose 163 % and winners 8 %.
- **When crashes happen.** Crashes clustered in "panic" states: after the market had fallen, while volatility was high, and as the market rebounded.
- **Asymmetric beta.** In bear markets, the portfolio's beta when the market rose was more than double its beta when the market fell (−1.51 vs −0.70).
- **A dynamic version.** A dynamic version of the strategy approximately doubled the alpha and Sharpe ratio of the static one.

Two cautions before you transfer this to S1:
- **Their portfolio is long-short; S1 is long-only.** Their results are for a long-short decile portfolio. S1 holds five stocks and shorts nothing, so it does not take the specific damage from shorted losers that then soar. What carries over is timing: after a big fall, recent winners can lag sharply when the market turns.
- **A filter is also a parameter.** This plan set the 200-day length in advance and did not optimise it, but it is still one choice among many. Test any change for sensitivity, as in Chapter 6.

What S1's filter does:
- It blocks new entries once SPY has closed below its 200-day average.

What it does not do:
- It does not exit open positions. Stops, the top-10 rule, the 30-day limit and the earnings rule handle exits.
- It does not react to a crash that starts while SPY is still above its average. Until the stops and the filter catch up, you are fully exposed.
- It does not forecast anything. It is a rule for when to stay out.

`ex08` Part G splits S1's daily backtest returns by regime: days with SPY above its SMA200 and days below, with the annualised return and Sharpe ratio of each. Look at three things:
- how many days fall in each bucket;
- whether the below-average bucket is mostly cash;
- how the two Sharpe ratios compare.

There is only one history to test. A difference between buckets describes the past. It does not prove the filter will help next time, and the universe is still survivorship-biased ([TL-21](../04_resources_catalog.md#tl-21)).

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, *Quantitative Trading* — Ch. 7 "Regime Change and Conditional Parameter Optimization" (pp. 137–147), about 25 min — paid; free legal route: library.

## Lesson 60 — Drawdown management and kill-switch
**Objective:** Compute drawdowns and recovery gains, and run S1's −10 % kill-switch as a mechanical rule.
**Learning outcomes:** LO2, LO3, LO8
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 15 min):** [PA-08](../04_resources_catalog.md#pa-08) "A Century of Evidence on Trend-Following Investing", Brian Hurst, Yao Hua Ooi & Lasse Heje Pedersen, *Journal of Portfolio Management* 44(1), 2017 — the drawdown discussion around Exhibit 8, about 10 min — https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf — free (the authors work for AQR, a trend-following manager); plus [BK-09](../04_resources_catalog.md#bk-09) *Advances in Financial Machine Learning*, Marcos López de Prado — Ch. 14 §14.5.2 "Drawdown and Time under Water" (p. 201), about 5 min — ISBN 9781119482086 — paid ($54.99 hardcover, $33 e-book, Wiley); free legal route: library
**Watch / Listen (optional, ≈ 78 min):** [AV-07](../04_resources_catalog.md#av-07) *Top Traders Unplugged #117: Strategic Risk Management*, feat. Campbell Harvey & Rob Carver, 20 Dec 2021 ([YouTube](https://www.youtube.com/watch?v=q9L89j1VcQw), 1:18:15). No verified timestamps. Its topic list includes drawdowns as a metric and volatility targeting. Conflict of interest: the host heads DUNN Capital's European and Asian activities (a CTA), and the guests promote their books.
**Exercise (≈ 25 min):** [`ex08_validation.py`](../exercises/ex08_validation.py) Part F — Monte Carlo on trades: what drawdowns could the same trades produce? Note the p50/p90/p95/p99 values and open `output/ex08_bootstrap_dd.png`. Then run [`ex09_paper_vs_backtest.py`](../exercises/ex09_paper_vs_backtest.py) Part B — Process statistics with `--journal <your CSV>` and note the realised-equity max drawdown. Finally, compute your own kill-switch level by hand: peak equity × 0.90. Self-check: on the sample journal, `ex09` prints a realised max drawdown of −3.66 %.
**Trading practice (≈ 15 min):** Weekend (markets closed). Per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md):
- Using Friday's closes, recompute full paper equity: realised P&L plus open P&L on the $5,000 notional.
- Update the peak and write the kill-switch trigger level into the journal.
- List any holding that reports earnings before its planned exit.
**Journal prompt (≈ 5 min):** At what equity figure would you stop opening trades? Write the number. How do you expect to feel on that day, and what will you do instead of trading?
**Total time:** 70 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sat 16 Jan 2027

### Notes
A drawdown is the fall from the highest equity so far. Recovering takes a bigger gain than the fall: the gain needed is 1 / (1 − d) − 1.
- −10 % needs +11.1 %.
- −20 % needs +25 %.
- −50 % needs +100 %.

López de Prado lists drawdown and time under water among the standard statistics for judging a strategy ([BK-09](../04_resources_catalog.md#bk-09) §14.5.2): how deep it fell, and how long it took to reach a new high.

Diversified, long-tested strategies still have deep drawdowns. The century-long trend-following simulation spread risk over 67 markets and targeted 10 % annual volatility, yet its drawdowns still reached 25 % ([PA-08](../04_resources_catalog.md#pa-08)). In the real-data run on 2026-11-18, your S1 backtest had a maximum drawdown of −17.0 %. The `ex08` bootstrap put the 95th-percentile maximum drawdown over 100 trades at −15.1 %. These numbers illustrate the past on a survivorship-biased universe; they are not forecasts. Still, they mean the backtest's equity fell more than 10 % below its peak at least once, so the kill-switch would have fired. Expect it to fire some day. It is a review trigger, not an alarm for an impossible event.

The rule, from the protocol:

> Kill-switch: paper equity −10% from peak → no new entries, then review.

Make it mechanical:
1. Each trading day, compute equity on the $5,000 notional: starting capital + realised P&L + open P&L at the close. Ignore the platform's larger buying power.
2. Record the running peak. Trigger level = peak × 0.90.
3. When equity closes at or below the trigger, place no new entries. Open positions keep their stops and exit rules.
4. Write a review: rule breaches? Fills worse than planned? Market regime? Is the drawdown inside the bootstrap range from `ex08` Part F?
5. Resume only after the written review, and record the date.

One measurement trap: `ex09` builds equity from closed trades only, and its `kill_switch_hit` flag looks at that realised equity. Open positions can be deep in loss while realised equity looks fine. Use full daily equity for the rule itself.

Why fix the number in advance? Your judgment is weakest during a drawdown. Loss aversion makes you want to "wait for it to come back", the pattern you audited in Chapter 8. Choosing the trigger before the losses arrive removes that choice.

The micro-live plan in Chapter 10 applies the same logic one level up: pause at −10 % from peak; stop and do a full review at −20 %.

## Lesson 61 — Attribution and stress tests
**Objective:** Split paper results by their sources, and compare S1 with SPY in the 2008, 2020 and 2022 stress windows.
**Learning outcomes:** LO5, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 33 min):** [CO-01](../04_resources_catalog.md#co-01) MIT 18.S096, Lecture 7 notes "Value At Risk (VAR) Models", slides 63–66 (historical simulation), about 8 min — https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ — free; plus [PA-08](../04_resources_catalog.md#pa-08) Hurst, Ooi & Pedersen — section "Performance during Crisis Periods", about 10 min — https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf — free (AQR authors); plus [BK-17](../04_resources_catalog.md#bk-17) *Principles of Finance* — §12.4 "Historical Picture of Returns to Stocks" (pp. 363–368), about 15 min — https://openstax.org/details/books/principles-finance — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** [`ex11_portfolio_risk.py`](../exercises/ex11_portfolio_risk.py) Part D — Stress windows for SPY and the S1 backtest; Part E — Save. Run it in real mode (it needs the cached price data) and read the table of return and max drawdown per window. Output: `output/ex11_portfolio_risk.json`. Then run the attribution snippet in the Notes on your journal. Self-check: `SELF-CHECK PASSED: ex11`. On the sample journal, total R by exit reason must add up to −1.82 R.
**Trading practice (≈ 15 min):** Weekend (markets closed). Per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): fill in the `exit_reason`, `fees` and `r_multiple` columns for every closed trade. Check that any open position entered on Thu 10 Dec 2026 is marked for its forced time exit (signal at the close of Tue 26 Jan 2027).
**Journal prompt (≈ 5 min):** Pick one stress window. Write what S1 did, what SPY did, and how you think you would have felt holding each one.
**Total time:** 88 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sun 17 Jan 2027

### Notes
After any run of results, ask two questions. *Where did the P&L come from?* That is attribution. *What would a bad market have done?* That is a stress test.

**Attribution** splits the result by source. Your journal already holds the columns you need: `exit_reason`, `r_multiple`, `fees`, `ticker` (sector via `data/universe.csv`) and `rule_followed`. Here are the fictional sample journal's 9 closed trades by exit reason:

| Exit reason | Trades | Total R |
|---|---|---|
| stop | 4 | −4.47 |
| time | 2 | +2.66 |
| rank | 1 | +1.16 |
| manual | 2 | −1.15 |
| All | 9 | −1.82 |

Both manual exits were rule breaches. One (T05) ignored its stop and lost 1.85 R instead of about 1 R. Nine trades prove nothing about S1's edge, but they can show where your process costs money. A minimal snippet (not part of the tested scripts) to run in `trading-plan/exercises`:

```python
from finlearn import journal
book = journal.load_journal("../sheets/sample_trade_journal.csv")
closed = book[book["exit_date"].notna()]
print(closed.groupby("exit_reason")["r_multiple"].agg(["count", "sum"]))
```

**Stress tests** ask how a strategy behaved in known bad periods. The method here is historical simulation: replay past price changes and rank the outcomes. The MIT notes list its strengths and weaknesses ([CO-01](../04_resources_catalog.md#co-01) Lec 7, slides 63–66). The weakness that matters most for you is that it can only replay what already happened. `ex11` Part D runs S1 with costs and compares it with SPY in three windows:
- 2008 crisis: 2008-09-01 → 2008-11-30
- 2020 COVID crash: 2020-02-19 → 2020-03-23
- 2022 bear market: 2022-01-03 → 2022-10-12

For each window it reports the return and the maximum drawdown inside the window.

For longer context, the trend-following study reports positive returns in 8 of the 10 largest drawdowns of a 60/40 portfolio ([PA-08](../04_resources_catalog.md#pa-08)). The OpenStax chapter places such episodes in the long record of US stock returns ([BK-17](../04_resources_catalog.md#bk-17) §12.4). Neither source says S1 will behave the same way.

Limitations of your stress test:
- The universe is today's survivors. Companies that collapsed are missing ([TL-21](../04_resources_catalog.md#tl-21)).
- A stock needs 252 bars of history to be eligible, so the eligible set in 2008 was smaller.
- Stops are checked on closes, and the earnings rule is not simulated.
- In synthetic mode the window dates are only labels. That data contains no real crisis.

## Lesson 62 — Project: portfolio risk report + updated rules, Quiz 9
**Objective:** Write a one-page portfolio risk report from `ex11` and your journal, and publish dated risk rules v2.
**Learning outcomes:** LO3, LO5, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 0 min):** none required (project day)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 135 min):** about 15 min running [`ex11_portfolio_risk.py`](../exercises/ex11_portfolio_risk.py) (Parts A–E) with `--journal <your CSV>`, plus `ex08` and `ex09` if their outputs are stale. About 60 min writing the report (template in the Notes). About 40 min writing risk rules v2. About 20 min on [Quiz 9](../09_quizzes_and_answer_keys.md#quiz-9-portfolio-level-thinking). Outputs: `output/ex11_portfolio_risk.json`, `output/ex11_correlation.png`, your report, and your rules v2 file. Self-check: `SELF-CHECK PASSED: ex11`. Every number in the report traces to a script output or a journal row, and every rule change has a test result or the label "not adopted".
**Trading practice (≈ 15 min):** NYSE closed today (Martin Luther King, Jr. Day; [OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)). Place no orders. Do the weekly review from [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): rule adherence %, realised R, drawdown vs peak, fills vs planned entries, and lessons. Remember that 18 Jan does not count as a trading day for the 30-day time exit.
**Journal prompt (≈ 10 min):** Which part of the report surprised you? Which rule change did you reject, and why?
**Total time:** 170 min   **Sources verified on:** 2026-11-18
**Suggested date:** Mon 18 Jan 2027

### Notes
Today you turn the week's numbers into a document you could hand to a sceptical reader. Keep it to one page. Report the past tense only.

#### Portfolio risk report — template
1. **Snapshot.** The date and data mode (real or synthetic). For each open position: ticker, shares, fill price, stop, and planned risk in $ and in % of the $5,000 notional.
2. **Heat and limits.** Total heat vs the 4 % cap, number of positions vs 5, and the largest position vs the 20 % cap. Is any limit binding?
3. **Sector exposure** from `ex11` Part C, valued at fill price, plus the cash share.
4. **Correlation.** The 60-day vs 1-year average pairwise correlation (Part B) and your most correlated pair. One line: how many independent bets do you think you hold (Lesson 57)?
5. **Stress windows.** The Part D table for SPY and S1: return and max drawdown in 2008, 2020 and 2022. Add the limitations from Lesson 61 underneath.
6. **Drawdown and kill-switch.** Peak equity, current equity, distance to the trigger (peak × 0.90), and the `ex08` Part F bootstrap range for comparison.
7. **Attribution.** Closed trades by exit reason and by rule followed (Lesson 61). State the number of trades next to every average.
8. **Conclusion.** Two or three sentences. What does the evidence show, and what can it not show with this few trades?

#### Risk rules v2
Start from S1 exactly as written in [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). For each candidate change (for example, a sector cap):
- write the hypothesis and the problem it addresses;
- test it in `ex06`/`ex08` before you adopt it, and record the result, including the extra trial for the deflated Sharpe ratio;
- adopt it only from a stated future date, never for trades already open.

The default for the paper phase is **no change**. Changing rules mid-sample breaks the comparison with the backtest and adds one more fitted choice. "Considered, not adopted" is a legitimate entry.

#### Quiz 9
Do the quiz closed-book in about 20 minutes, then check the answers. Add every miss to your "what I still don't understand" list.

Today is a market holiday, so the weekly review uses Friday's closes. When you count the 30 trading days for the time exit, skip 18 Jan, just as you skipped 25 Dec and 01 Jan.

## Lesson 63 — Light review
**Objective:** Consolidate the chapter's numbers and check the paper book after the long weekend.
**Learning outcomes:** LO3, LO7
**Difficulty:** Beginner
**Notes (≈ 5 min):** see below
**Read (≈ 0 min):** none
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 15 min):** Redo the Quiz 9 questions you missed without looking at the answers. Re-read your report's conclusion and cut any sentence that predicts the future. Self-check: every number in the report has a source (a script output or a journal row).
**Trading practice (≈ 5 min):** First session after the holiday. Per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): confirm all stops are still live, check for gaps through any stop, and update equity and the peak.
**Journal prompt (≈ 5 min):** In one sentence each: what is my heat, my largest sector weight, and my distance to the kill-switch?
**Total time:** 30 min   **Sources verified on:** 2026-11-18
**Suggested date:** Tue 19 Jan 2027

### Notes
This chapter moved from "is this trade sized correctly?" to "is this *book* sized correctly?". Before Chapter 10, check that you can do each of these without notes.

- **Correlation.** Five equal-weighted stocks at 30 % volatility give about 13 % portfolio volatility if uncorrelated, but about 23 % at an average correlation of 0.5 and about 29 % at 0.9 (Lesson 57, using the formula from [BK-17](../04_resources_catalog.md#bk-17) §15.2). Your `ex11` Part B numbers tell you where you are now, on a small sample.
- **Limits.** 0.75 % risk per trade, 20 % per position, 5 positions, heat ≤ 4 %. The 20 % cap is what protects you when a gap makes a stop fill far below its price ([OF-02](../04_resources_catalog.md#of-02)). S1 has no sector cap, so check sector exposure yourself.
- **Regime filter.** SPY > SMA200 blocks new entries only. It does not sell, and it does not predict. Momentum's worst episodes came after market falls and during rebounds ([PA-14](../04_resources_catalog.md#pa-14)).
- **Kill-switch.** Peak × 0.90 on full daily equity, including open P&L. No new entries until a written review. The backtest's own drawdown went past −10 %, so expect the trigger to fire some day.
- **Attribution and stress tests.** Group closed trades by exit reason and rule adherence. Read the 2008, 2020 and 2022 windows as history on a survivorship-biased universe, not as a forecast.

If any item feels shaky, re-read that lesson's Notes rather than the whole chapter. Then write one line in your "what I still don't understand" list for each gap that remains.

One practical check for today: after a three-day weekend, prices can open far from Friday's close. If a stock gapped through its stop, record the actual fill and its R in the journal. Large differences between planned and actual R belong in next week's review.
