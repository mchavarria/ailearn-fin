# Chapter 3 — Risk & position sizing

## Overview
Chapter 2 measured how much prices move. This chapter decides how much of that movement you let into your account. You will express every trade in R, the money you plan to lose if the initial stop is hit. You will size positions so that each one risks the same small fraction of equity. You will see why the Kelly formula is a ceiling and not a target, add up the risk of several open positions (portfolio heat), and simulate how bet size drives drawdowns. The chapter ends with a draft set of risk rules that S1 uses from Lesson 22. Every number here is a learner-editable default for a $5,000 paper notional. None of it is a recommendation to risk real money.

**Learning objectives:** LO3 — size positions with fixed-fractional (R-based) and ATR-based methods, explain Kelly and why fractional Kelly is used, compute portfolio heat and a simple risk of ruin; LO2 — compute drawdowns, the gain needed to recover from them, and the effect of losing streaks; LO1 — explain how stop and stop-limit orders behave when a price gaps through the stop.

**Milestone:** `ex03` and `ex04` print `SELF-CHECK PASSED`, the position-sizing calculator is filled in with your own examples, draft risk rules are written, and Quiz 3 is done.

**Difficulty:** Beginner to Intermediate.

**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L15 R-multiples and stop-loss types | 70 | 0 |
| L16 Fixed-fractional and ATR sizing | 75 | 64 |
| L17 Kelly and fractional Kelly | 75 | 0 |
| L18 Portfolio heat, correlation, gap and earnings risk | 75 | 0 |
| L19 Risk of ruin and drawdown math | 85 | 0 |
| L20 Project 2 + draft risk rules + Quiz 3 | 155 | 0 |
| L21 Light review | 25 | 0 |
| **Total** | **560** | **64** |

Core minutes add up every non-optional time label. Optional minutes count only the optional Watch / Listen item. Optional deep dives are extra and never counted.

## Lesson 15 — R-multiples and stop-loss types

**Objective:** Express any trade result as an R-multiple, and choose between a stop and a stop-limit order knowing how each behaves in a gap.

**Learning outcomes:** LO1, LO3

**Difficulty:** Beginner

**Notes (≈ 10 min):** see below

**Read (≈ 25 min):** [OF-02](../04_resources_catalog.md#of-02) *Understanding Order Types – Investor Bulletin*, SEC Office of Investor Education and Assistance — section "Stop, Stop-Limit, and Trailing Stop Orders" (re-read from Lesson 2, about 10 minutes) — <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14> — free; and [BK-05](../04_resources_catalog.md#bk-05) *Quantitative Trading* (Revised 2nd ed.), Ernest P. Chan — Ch.7 "What Is Your Exit Strategy?" (pp. 169–174, about 15 minutes) — ISBN 9781394378043 — paid (paperback $28.00, e-book $17.00 at Wiley US); free legal route: library loan (the publisher's free sample contains only the front matter and contents).

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 30 min):** [`ex03`](../exercises/ex03_position_sizing.py) Part A — Fixed-fractional sizing by hand. From `trading-plan/exercises`, run `uv run python ex03_position_sizing.py --synthetic` (or open it in VS Code and run the Part A cell). Then work out three R-multiples by hand: entry $50, stop $47.50, exits at $55, $47.50 and $45. Enter the same entry and stop in the "Calculator" sheet of [`position_sizing_calculator.xlsx`](../sheets/position_sizing_calculator.xlsx) (Method 1). Expected output: the console line `Example: 5000 × 1 % / (50 − 47.5) = 20 shares`. Self-check: 20 shares, and your R-multiples are +2R, −1R and −2R.

**Trading practice (≈ 0 min):** none (paper trading starts in Lesson 22)

**Journal prompt (≈ 5 min):** Think of a past purchase you held while it kept falling. What would a stop decided in advance have changed? Would you have kept to it?

**Total time:** 70 min   **Sources verified on:** 2026-11-18

**Suggested date:** Wed 02 Dec 2026

### Notes
A stop-loss turns an open-ended risk into a planned one. From now on, every trade is measured in **R**: the loss per share if the initial stop is hit. If you buy at $50 with a stop at $47.50, 1R is $2.50 per share. The result of a trade is its R-multiple: (exit − entry) ÷ (entry − initial stop). Selling at $55 is +2R. Being stopped out at $47.50 is −1R. Tharp made this bookkeeping popular because it puts trades of different sizes and prices on one scale ([BK-07](../04_resources_catalog.md#bk-07)). The journal column `r_multiple` that you fill in from Lesson 22 uses exactly this definition.

The stop price is a trigger. It does not promise that price. A stop order becomes a market order once the stop price is reached, and the SEC warns that the fill can differ a lot from the stop price. A stop-limit order becomes a limit order at the trigger, and it may never fill if the price moves past the limit ([OF-02](../04_resources_catalog.md#of-02), [OF-01](../04_resources_catalog.md#of-01)). Say a stock closes at $50 and opens at $45 after bad news. A stop at $47.50 sells near $45, which is about −2R, not −1R. A stop-limit at $47.50 with a $47.00 limit does not fill, and you still hold a stock that is falling. The [gap diagram from Lesson 2](../images/stop-vs-stop-limit-gap.svg) shows both cases. Neither order is "safe". The stop guarantees that you get out, not the price you get. The stop-limit protects the price, not the exit. S1 uses a plain stop because for a small account, getting out matters more than the exact price.

The stop is only one exit. Read Chan's short section on exit strategy ([BK-05](../04_resources_catalog.md#bk-05)) with S1 in mind. S1 has four exits: the stop, a rank drop at a rebalance, a time limit, and an earnings rule (Lesson 22).

The case against stops: Robert Carver argues that a well-designed system does not need stop-losses ([BK-02](../04_resources_catalog.md#bk-02)). This plan keeps them because a stop fixes the size of a loss in advance, and that is what makes the sizing in Lesson 16 possible. This is a design choice, not a proven advantage.

Two practical details:
- **Time-in-force.** S1's stop is good-till-cancelled (GTC). A GTC order lasts until it is filled or cancelled, subject to the broker's own time limit ([OF-02](../04_resources_catalog.md#of-02)). Alpaca cancels GTC orders automatically 90 days after creation ([PF-02](../04_resources_catalog.md#pf-02)). S1's 30-trading-day exit comes first.
- **Backtest vs paper.** The backtest in `ex06` checks stops on the daily close and exits at the next open. Your paper account holds a live stop that can trigger during the day. Results will differ, and Lesson 47 measures the gap.

### Optional deep dive
- [BK-07](../04_resources_catalog.md#bk-07) Ch.10 "Know When to Fold 'Em…" (paid, library): Tharp's longer treatment of stops and R.
- [BK-02](../04_resources_catalog.md#bk-02) (paid): Carver's opposing view on stop-losses. Note that the book teaches leveraged products, which this plan does not use.

## Lesson 16 — Fixed-fractional and ATR sizing

**Objective:** Compute a position size that risks a fixed fraction of equity, with the stop placed at a multiple of ATR, and spot when the 20 % position cap binds instead.

**Learning outcomes:** LO3

**Difficulty:** Beginner

**Notes (≈ 10 min):** see below

**Read (≈ 30 min):** [BK-07](../04_resources_catalog.md#bk-07) *Trade Your Way to Financial Freedom* (2nd ed.), Van K. Tharp — Ch.14, "Model 3: The Percent Risk Model" and "Model 4: The Percent Volatility Model" (about 30 minutes; an estimate, because page numbers were not verified) — ISBN 9780071478717 — paid (print $42.00, e-book $37.80 at McGraw-Hill); free legal route: library loan. The author's institute sells courses and uses "financial freedom" marketing. Use the method and ignore the claims.

**Watch / Listen (optional, ≈ 64 min):** [AV-01](../04_resources_catalog.md#av-01) *Better System Trader 070: Risk Management for Systematic Traders with Robert Carver*, host Andrew Swanscott, 22 Jan 2017 — <https://bettersystemtrader.com/070-risk-management-robert-carver/> — 1:03:30, no verified timestamps — free. Tier 3 practitioner view on volatility-based sizing. The guest sells books.

**Exercise (≈ 30 min):** [`ex03`](../exercises/ex03_position_sizing.py) Part B — ATR-based stops and sizes for real (or synthetic) stocks. Run the Part B cell for AAPL, JPM, XOM, PG and CAT. For each one, note whether `shares_by_risk` or `shares_by_20pct_cap` is smaller, and answer the question in the cell. Re-do one row by hand in the calculator sheet (Method 2, ATR stop). Expected output: a five-row table printed to the console (saved in Part E). Self-check: no row has `risk_usd` above $37.50. The script asserts this.

**Trading practice (≈ 0 min):** none

**Journal prompt (≈ 5 min):** A one-share position in a $1,400 stock can break your risk rule. How do you feel about skipping a "great" stock for that reason? Write down what you will do when it happens.

**Total time:** 75 min   **Sources verified on:** 2026-11-18

**Suggested date:** Thu 03 Dec 2026

### Notes
Position sizing answers one question: how many shares can I buy so that hitting my stop costs a fixed, small fraction of equity? The answer is

shares = floor(equity × risk % ÷ (entry − stop)).

Tharp calls this the percent risk model. His percent volatility model sizes from a measure of how much the price moves instead ([BK-07](../04_resources_catalog.md#bk-07)). S1 combines the two. It places the stop 2.5 × ATR(20) below entry and sizes from a fixed 0.75 % risk, then applies a second limit: no position may be larger than 20 % of equity.

**ATR.** The Average True Range uses the true range of each day: the largest of high − low, |high − previous close| and |low − previous close|. Overnight gaps therefore count as range. ATR(20) in this course is the simple 20-day average of the true range. This is defined in [`finlearn/sizing.py`](../exercises/finlearn/sizing.py), and Wilder's original version smooths it slightly differently. A volatile stock gets a wider stop and fewer shares. A calm stock gets a tighter stop and more shares. So each position risks roughly the same number of dollars.

Two worked examples with $5,000 and 0.75 % risk ($37.50):
- **Risk budget binds.** Stock at $100, ATR $2. The stop distance is 2.5 × 2 = $5, so 37.50 ÷ 5 = 7.5, which rounds down to 7 shares: a $700 position with $35 at risk. The 20 % cap would allow 10 shares, so the answer is 7.
- **Cap binds.** Stock at $40, ATR $0.50. The stop distance is $1.25, so the risk budget allows 30 shares ($1,200). The 20 % cap of $1,000 allows only 25 shares, so you buy 25, with $31.25 at risk.

**Whole shares hurt small accounts.** In the real-data `ex05` run of 2026-11-18 (data to 2026-11-17), LLY closed at $1,415.55 with ATR(20) $46.92. One share would have risked 2.5 × 46.92 = $117.30, more than three times the budget, so the size was 0 shares. ABBV came out at 2 shares. Some top-ranked names will be skipped for this reason. That is a real cost of trading $5,000. The alternative, buying one share anyway, breaks the rule that keeps losses small.

**Why not equal dollars per stock?** Putting $1,000 into every stock gives the volatile ones far more risk than the calm ones. Volatility-based sizing evens this out. Carver applies the same idea to a whole portfolio under the name "volatility targeting" (optional deep dive below).

### Optional deep dive
- [BK-01](../04_resources_catalog.md#bk-01) *Systematic Trading*, Robert Carver — Ch.9 "Volatility targeting" and Ch.10 "Position sizing" (paid; legal free route: Google Books preview linked from the author's site).

## Lesson 17 — Kelly and fractional Kelly

**Objective:** Compute the Kelly fraction for a simple bet, read the Kelly growth curve, and explain why practitioners bet only a fraction of it.

**Learning outcomes:** LO3, LO2

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [BK-05](../04_resources_catalog.md#bk-05) *Quantitative Trading* (Revised 2nd ed.), Ernest P. Chan — Ch.6 "Optimal Capital Allocation and Leverage" (pp. 109–120) and Appendix "A Simple Derivation of the Kelly Formula…" (pp. 131–132) — ISBN 9781394378043 — paid (paperback $28.00, e-book $17.00 at Wiley US); free legal route: library loan. If you cannot get the book this week, the Notes, the figure and `ex03` Part C cover the core idea.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex03`](../exercises/ex03_position_sizing.py) Part C — Kelly and fractional Kelly. Run the cell, then change `p` and `b` to three values of your own (for example p = 0.50 with b = 1.36, and p = 0.45 with b = 1). In [`position_sizing_calculator.xlsx`](../sheets/position_sizing_calculator.xlsx), repeat the same values in the Kelly block (cells E18:F23). Expected output: `Kelly for p = 0.55, b = 1: 0.10 of capital per bet; half Kelly = 0.05`. Self-check: Kelly(0.55, 1) = 0.10 (asserted by the script), and the sheet matches the script.

**Trading practice (≈ 0 min):** none

**Journal prompt (≈ 5 min):** If a 30-trade sample "showed" a 60 % win rate, how sure would you be? What size would you bet, and why?

**Total time:** 75 min   **Sources verified on:** 2026-11-18

**Suggested date:** Fri 04 Dec 2026

### Notes
The Kelly criterion asks what fixed fraction of capital to risk on each bet to maximise long-run growth. Take a bet that wins b times the stake with probability p and loses the stake otherwise. The Kelly fraction is

f* = p − (1 − p) ÷ b.

With p = 0.55 and b = 1, f* = 0.55 − 0.45 = 0.10: risk 10 % of capital per bet. Chan derives the formula and applies the same idea to whole strategies and leverage ([BK-05](../04_resources_catalog.md#bk-05)). In this simple model, f is the fraction you lose on a losing bet, so it plays the same role as "risk per trade".

![Kelly growth curve for p = 0.55 and b = 1, marking full Kelly at 10 % and half Kelly at 5 %](../images/kelly-growth-curve.png)

*Figure: drawn from the formula by `tools/make_figures.py`; no market data.*

Read the curve from left to right:
- Growth per bet peaks at full Kelly, about +0.50 % of log growth per bet.
- Half Kelly earns about +0.38 %, roughly 75 % of the maximum growth, with half the risk per bet.
- At twice Kelly (20 %), growth falls to about zero. Beyond that it turns negative: you would lose money over time even though every bet has a positive edge.

The curve is flat near the top and drops steeply to the right. Betting too little costs little. Betting too much is punished hard.

**Why fractional Kelly?** The formula assumes you know p and b exactly. You don't. Lesson 12 showed how widely an observed win rate scatters after 30 trades. Suppose the true edge is p = 0.50 with b = 1. Then f* = 0 and there is nothing to bet on. A lucky short sample showing p = 0.55 would lead you to risk 10 % per trade on zero edge. On top of that, Kelly assumes independent bets with fixed payoffs. Real stock positions overlap and are correlated (Lesson 18), and gaps produce losses bigger than −1R (Lesson 15).

**S1 and Kelly.** The real-data `ex06` run of 2026-11-18 reported a win rate of 49.5 % and a payoff ratio of 1.36 for S1. Plugging those in gives f* = 0.495 − 0.505 ÷ 1.36 ≈ 0.12: about 12 % risk per trade. S1 risks 0.75 %, about one-sixteenth of that. The backtest is optimistic: it uses a universe of today's large caps (survivorship bias), free adjusted data, no earnings rule and stops checked on closes. Kelly is also blind to the fact that most people stop trading after a deep drawdown. Use Kelly as an upper bound for intuition and never as a target. The spreadsheet says the same: never bet full Kelly.

### Optional deep dive
- Change `p` in `kelly_fraction` to 0.52, 0.50 and 0.48 and watch f* shrink to zero and below. Then compare with the small-sample spread in Lesson 12's figure.

## Lesson 18 — Portfolio heat, correlation, gap and earnings risk

**Objective:** Add up the open risk across positions, explain why correlated positions behave like one bigger position, and state S1's earnings rule and why it exists.

**Learning outcomes:** LO3, LO1

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [BK-15](../04_resources_catalog.md#bk-15) *Introduction to Computational Finance and Financial Econometrics with R*, Eric Zivot — §2.2.4 "Covariance and correlation" (about 20 minutes) — <https://bookdown.org/compfinezbook/introFinRbook/> — free (the code is R; the ideas transfer to Python); and [CO-01](../04_resources_catalog.md#co-01) MIT 18.S096 *Topics in Mathematics with Applications in Finance* (Fall 2013) — Lecture 7 notes "Value At Risk (VAR) Models", slides 29–37 (about 15 minutes) — <https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/> — free (OCW, CC BY-NC-SA).

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex03`](../exercises/ex03_position_sizing.py) Part D — Portfolio heat. Run the cell (five positions of 15 shares, entry $52.50, stop $50.00). Then enter your own three-position book in the heat table of [`position_sizing_calculator.xlsx`](../sheets/position_sizing_calculator.xlsx) (cells E3:I15) and check the "Within cap?" cell. Expected output: `Total heat 3.75% (cap 4%)`. Self-check: heat = 0.0375 (asserted by the script), and a sixth 0.75 % position would make it 4.5 %, above the cap.

**Trading practice (≈ 0 min):** none

**Journal prompt (≈ 5 min):** If your top five stocks all came from one sector, would that feel like five bets or one? Write down what would make you uncomfortable.

**Total time:** 75 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sat 05 Dec 2026

### Notes
**Portfolio heat** is the total open initial risk: for each position, shares × (entry − stop), added up and divided by equity. It is what you would lose if every stop were hit at its stop price at the same time. S1 allows at most 5 positions at 0.75 % each, so a full book carries 3.75 % heat. That is under the 4 % cap (`ex03` Part D). Heat is a planning number, not a worst case. A gap through a stop fills below the stop price ([OF-02](../04_resources_catalog.md#of-02)), so the actual loss can be larger than the heat.

**Correlation** decides whether those five risks are separate. Covariance measures how two returns move together. Correlation rescales it to a number between −1 and +1, so pairs of assets can be compared ([BK-15](../04_resources_catalog.md#bk-15)). If two positions are perfectly correlated, they behave like one position of double size: both stops tend to go together. If they are uncorrelated, a bad day for one often comes with an ordinary day for the other. The MIT notes go further: correlations are not stable and can swing sharply during market stress ([CO-01](../04_resources_catalog.md#co-01)). That is a single source here, so treat it as a hypothesis. In Lesson 58 you test it yourself with `ex11` (60-day vs 1-year correlations). Momentum rankings can easily put several stocks from one sector into the top 5. S1 has no sector limit yet. Chapter 9 looks at exposure limits.

**Gap and earnings risk.** Company earnings reports are scheduled events, and prices can jump on them. The research for this plan did not verify a source that measures the typical size of earnings-day gaps, so S1's earnings rule is a precaution, not a tested optimum:
- exit before earnings unless the position is ≥ +1R;
- no new entry if earnings fall within 5 trading days.

The logic is that a position already up 1R or more has a cushion against a gap, and a new position does not. There is a trade-off. Lesson 25 shows evidence that prices tend to keep drifting after earnings surprises ([PA-13](../04_resources_catalog.md#pa-13)), so the rule may also give up some return. You record whether a trade was held through earnings in the journal column `earnings_in_hold`.

Putting it together, S1's risk is limited in three layers:
1. per trade: 0.75 % of equity and at most 20 % of equity per position;
2. per book: at most 5 positions and heat ≤ 4 %;
3. per account: the kill-switch (Lesson 20).

None of these layers removes gap or correlation risk. They only bound the planned part.

### Optional deep dive
- [BK-05](../04_resources_catalog.md#bk-05) Ch.6 "Risk Management" (pp. 120–124; paid, library).

## Lesson 19 — Risk of ruin and drawdown math

**Objective:** Compute the gain needed to recover from a drawdown and the cost of a losing streak, and use the gambler's-ruin formula and a simulation to show how bet size drives the chance of a deep drawdown.

**Learning outcomes:** LO3, LO2

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 40 min):** [BK-18](../04_resources_catalog.md#bk-18) *Introduction to Probability* (2nd ed.), Charles M. Grinstead & J. Laurie Snell — §12.2 "Gambler's Ruin" (pp. 486–492) — <https://chance.dartmouth.edu/teaching_aids/books_articles/probability_book/book.pdf> — free (GNU FDL). Skim the proofs. Focus on the ruin formula and the worked examples.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 30 min):** [`ex04`](../exercises/ex04_risk_of_ruin.py) Part A — A trade-outcome model in R, and Part B — Fixed-fractional equity paths and their drawdowns. Run `uv run python ex04_risk_of_ruin.py` (the script uses simulated outcomes only). Read the printed table from top to bottom and answer the question in Part B: what does the table say about 3 % or 5 % risk per trade compared with S1's 0.75 %? Expected output: `Expectancy: +0.26 R per trade` and a table of `p_dd_ge_30pct` by risk level. Self-check: the probability of a ≥ 30 % drawdown rises with risk per trade. The full self-check runs in Lesson 20.

**Trading practice (≈ 0 min):** none

**Journal prompt (≈ 5 min):** What drawdown, in euros, would make you stop following a system? Write the number down. You will compare it with the kill-switch in Lesson 20.

**Total time:** 85 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sun 06 Dec 2026

### Notes
**Losses and recoveries are not symmetric.** After a loss of x, you need a gain of x ÷ (1 − x) to get back to the peak:

| Drawdown | Gain needed to recover |
|---|---|
| −10 % | +11.1 % |
| −20 % | +25 % |
| −30 % | +42.9 % |
| −50 % | +100 % |

![Gain needed to recover from a drawdown, rising steeply beyond 30 %](../images/drawdown-recovery.png)

*Figure: pure arithmetic, drawn by `tools/make_figures.py`.*

**Losing streaks compound.** With fixed-fractional sizing, ten losses in a row at 0.75 % each leave 0.9925¹⁰ ≈ 0.927 of equity, a 7.3 % drawdown. At 3 % per trade, the same streak leaves 0.97¹⁰ ≈ 0.737, a 26.3 % drawdown. The streak and the system are identical. Only the bet size differs.

**Gambler's ruin** is the classic model. Bet one fixed unit at a time, winning with probability p. You start with k units and stop at 0 (ruin) or at N units (target). With q = 1 − p, the probability of ruin is ((q/p)ᵏ − (q/p)ᴺ) ÷ (1 − (q/p)ᴺ) ([BK-18](../04_resources_catalog.md#bk-18)). Against an opponent with unlimited money, a player whose p is 1/2 or less is eventually ruined with certainty ([BK-18](../04_resources_catalog.md#bk-18), [CO-04](../04_resources_catalog.md#co-04)). `ex04` Part D checks the formula against a simulation. Take p = 0.53, risk a fixed 3 % of the starting $5,000 per trade ($150), call losing 30 % "ruin" (k = 10 bets) and gaining 30 % the target (N = 20). The formula gives 0.2312 and the simulation 0.2298. So even with a 53 % win rate, there is about a 23 % chance of losing 30 % before gaining 30 %.

**Fixed-fractional sizing** never reaches exactly zero, because each bet shrinks with equity. So define ruin in practical terms: a drawdown deep enough that you would abandon the plan. `ex04` uses 30 %. Its model system has a positive edge: 45 % winners at +1.8R and losers at −1R give an expectancy of +0.26R per trade. Yet the chance of a ≥ 30 % drawdown within 100 trades still climbs as risk per trade rises.

![Chance of a 30 % drawdown within 100 trades rising with risk per trade, with S1's 0.75 % marked](../images/risk-of-ruin-vs-risk-per-trade.png)

*Figure: 20,000 simulated trade sequences (seed 42) drawn by `tools/make_figures.py`. This illustrates a made-up system. It is not a forecast for S1.*

The lesson for a beginner: before you have any reliable estimate of your edge, bet size is the one thing you control. A small edge with a large bet can still end in a drawdown you won't sit through.

### Optional deep dive
- [CO-04](../04_resources_catalog.md#co-04) Open Yale ECON 252, Lecture 21, chapter 7 "Gambler's Ruin" [00:59:14–01:09:22] (free; Robert Shiller).
- [BK-05](../04_resources_catalog.md#bk-05) Ch.2 "How Deep and Long Is the Drawdown?" (pp. 23–24; paid, library).

## Lesson 20 — Project 2: sizing calculator, risk-of-ruin simulator, draft risk rules, Quiz 3

**Objective:** Finish and check `ex03` and `ex04`, use the spreadsheet calculator for your own examples, write the draft risk rules that S1 will use, and take Quiz 3.

**Learning outcomes:** LO3, LO2, LO7

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 0 min):** none required. Re-use the Lesson 15–19 readings if needed.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 135 min):** Project 2, in five steps (about 115 minutes), then Quiz 3 (about 20 minutes):
1. Run [`ex03`](../exercises/ex03_position_sizing.py) to the end, including Part E — Save. Expected files: `output/ex03_sizing.csv` and `output/ex03_heat.csv`. Self-check: `SELF-CHECK PASSED: ex03`.
2. Run [`ex04`](../exercises/ex04_risk_of_ruin.py) Part C — Plot and Part D — Check against the gambler's-ruin formula. Expected files: `output/ex04_risk_of_ruin.csv` and `output/ex04_risk_of_ruin.png`, plus the line `formula 0.2312, simulation 0.2298`. Self-check: `SELF-CHECK PASSED: ex04`.
3. In [`position_sizing_calculator.xlsx`](../sheets/position_sizing_calculator.xlsx), size three positions from the `ex03` Part B table with both methods. Enter them in the heat table and confirm that the result matches `ex03`.
4. Change `RISK_PER_TRADE`-style assumptions in a copy of `ex04` (for example `P_WIN = 0.40`) and record how the table changes.
5. Write your draft risk rules using the template below, with one line of justification per rule.

Then answer Quiz 3 in [`09_quizzes_and_answer_keys.md`](../09_quizzes_and_answer_keys.md) without looking at the answers, and mark it.

**Trading practice (≈ 0 min):** none (the first paper trades are in Lesson 22)

**Journal prompt (≈ 10 min):** Which rule are you most likely to break, and in what situation? Write the "if … then …" sentence you will use to stop yourself.

**Total time:** 155 min   **Sources verified on:** 2026-11-18

**Suggested date:** Mon 07 Dec 2026

### Notes
This project turns the chapter into tools and rules you will actually use. The two scripts and the spreadsheet should agree with each other. If they don't, find out why before moving on. A sizing error in paper trading is cheap. The same error with real money is not.

How to read your results:
- **`ex03` sizing table.** For each stock, note which limit binds: the 0.75 % risk budget or the 20 % position cap. High-priced, volatile stocks may come out at 0 shares. That is the rule working as designed (Lesson 16).
- **`ex04` table and plot.** The probabilities describe a made-up system with +0.26R expectancy, not S1. The point is the shape: the same edge produces deeper and more frequent drawdowns as bet size rises (Lesson 19). The gambler's-ruin check (0.2312 vs 0.2298) shows that the simulation code matches the theory ([BK-18](../04_resources_catalog.md#bk-18)). That is why you can trust it for cases with no formula.
- **Kelly block.** With any plausible inputs, full Kelly is far above 0.75 %. Lesson 17 explained why that gap is deliberate.

**The draft risk rules** copy the plan's fixed S1 defaults, which you may edit later in writing, never mid-trade. The 0.75 % risk per trade sits well below the 3–5 % levels where `ex04` shows deep drawdowns becoming common. At 0.75 %, ten straight losses cost about 7 %. The 4 % heat cap allows five full positions with a small buffer. The −10 % kill-switch stops new entries before a drawdown needs much more than an 11 % gain to recover (Lesson 19). These justifications are reasoning from the exercises, not proof that the numbers are optimal.

Limitations to keep in mind: all of these calculations assume that losses stop at −1R. Gaps (Lesson 15) and correlated positions (Lesson 18) break that assumption. The simulations draw independent trades with a fixed win rate, while real results come in clusters.

Stricter defaults apply to any later micro-size live test: 0.5 % risk per trade and at most 3 positions (see [`10_go_live_checklist.md`](../10_go_live_checklist.md)). Deciding not to trade real money at all remains a valid outcome ([`11_base_rates_and_risks.md`](../11_base_rates_and_risks.md)).

### Draft risk rules (copy into your trading plan)

| Rule | Default (from the plan's S1 rules) | One-line justification (write your own) |
|---|---|---|
| Account | $5,000 USD paper notional; long-only US large caps; no margin, no leverage, no short selling; ignore any extra buying power the paper account shows | Matches the realistic €5,000 capital |
| Risk per trade | 0.75 % of equity ($37.50 at the start) | … |
| Initial stop | entry − 2.5 × ATR(20), as a GTC stop order | … |
| Size | min(0.75% equity / stop distance, 20% equity / price) whole shares; 0 shares → skip | … |
| Positions and heat | max 5 positions, heat ≤ 4% | … |
| Earnings | exit before earnings unless the position is ≥ +1R. No new entry if earnings fall within 5 trading days | … |
| Kill-switch | paper equity −10% from peak → no new entries, then review | … |

### Optional deep dive
- [BK-09](../04_resources_catalog.md#bk-09) *Advances in Financial Machine Learning*, Marcos López de Prado — Ch.15 §§15.2–15.4 (pp. 211–217; advanced; paid, library).

## Lesson 21 — Light review

**Objective:** Consolidate the chapter's five formulas and fix anything you got wrong in Quiz 3.

**Learning outcomes:** LO3

**Difficulty:** Beginner

**Notes (≈ 5 min):** see below

**Read (≈ 0 min):** none

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 15 min):** Without looking, size one new example in [`position_sizing_calculator.xlsx`](../sheets/position_sizing_calculator.xlsx): equity $5,000, risk 0.75 %, entry $72, ATR $1.80, ATR multiple 2.5, cap 20 %. Then check your hand result against the sheet. Self-check: stop distance $4.50, 8 shares by risk, 13 by the cap → 8 shares, $36 at risk.

**Trading practice (≈ 0 min):** none

**Journal prompt (≈ 5 min):** Add the Quiz 3 questions you missed to your "What I still don't understand" list. Which formula would you most likely get wrong under time pressure?

**Total time:** 25 min   **Sources verified on:** 2026-11-18

**Suggested date:** Tue 08 Dec 2026

### Notes
Tomorrow you place your first paper trades, so today is for making the arithmetic automatic. Five formulas carry the whole chapter.

1. **R and R-multiples.** 1R = entry − initial stop (per share). R-multiple = (exit − entry) ÷ 1R. Gaps can make a loss bigger than −1R, because a stop order becomes a market order once triggered ([OF-02](../04_resources_catalog.md#of-02)).
2. **Fixed-fractional size.** shares = floor(equity × risk % ÷ stop distance), then cap at floor(20 % × equity ÷ price). Take the smaller number. Zero means skip.
3. **ATR stop.** stop = entry − 2.5 × ATR(20). Volatile stocks get wider stops and fewer shares, so dollar risk stays roughly equal ([BK-07](../04_resources_catalog.md#bk-07)).
4. **Kelly.** f* = p − (1 − p) ÷ b. It is the ceiling for growth with perfectly known odds. Estimation error and correlated positions make fractions of it, or much less, the sensible choice ([BK-05](../04_resources_catalog.md#bk-05)).
5. **Heat and drawdowns.** heat = Σ shares × (entry − stop) ÷ equity, capped at 4 %. A drawdown of x needs a gain of x ÷ (1 − x) to recover. Ruin probability rises quickly with bet size ([BK-18](../04_resources_catalog.md#bk-18)).

Check the exercise answer by hand:
- 2.5 × $1.80 = $4.50 stop distance;
- $37.50 ÷ $4.50 = 8.33, which rounds down to 8 shares;
- the cap is $1,000 ÷ $72 = 13.9, which rounds down to 13 shares;
- so you buy 8 shares, a $576 position with $36 at risk.

If you got this right without the sheet, you are ready for Lesson 22. If not, redo Lesson 16's worked examples first. A sizing error on the first paper trade teaches the wrong lesson.

Before Lesson 22, open the paper account you set up in Lesson 6 and check two things. First, that you know where to enter a limit order and a GTC stop. Second, that you can see the starting balance. If the account shows more than $5,000 or extra margin buying power, you will ignore the excess and size from the $5,000 notional ([`05_platform_comparison.md`](../05_platform_comparison.md)).
