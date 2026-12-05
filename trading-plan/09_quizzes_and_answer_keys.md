# Quizzes and answer keys

One quiz per chapter, ten questions each, taken in the project lesson (position 6) of every chapter. The final exam (30 questions, pass mark 24/30) comes in Lesson 69. Answers are hidden: try each question first, then open **Answer**.

After each quiz, write your open questions under "What I still don't understand". Bring them to the light-review lesson that follows (position 7).

## Quiz 1 — Foundations & setup

Closed book, 20 minutes. Pass mark: 8/10. Lessons 1–6.

### Q1
(Lesson 2, multiple choice) You hold a stock bought at $60 with a sell **stop** order at $55. After bad news overnight, the stock opens at $50. What most likely happens?

a) The order fills at $55.
b) The order becomes a market order and fills near $50.
c) The order is cancelled because the price skipped $55.
d) The order stays open until the price returns to $55.

<details><summary>Answer</summary>

**b.** Once the stop price is reached, a stop order becomes a market order. The stop price is a trigger, not a guaranteed exit price, and the fill can differ a lot from it ([OF-02](04_resources_catalog.md#of-02)). In a gap, no trades happen between $55 and $50, so the fill comes near the open.

</details>

### Q2
(Lesson 2, multiple choice) Same situation, but you used a **stop-limit** order with a stop of $55 and a limit of $54. The stock opens at $50 and trades between $48 and $51 all day. What happens?

a) It fills at $54.
b) It fills near $50.
c) It is triggered, becomes a limit order to sell at $54 or better, and does not fill. You still hold the stock.
d) It is rejected at the open.

<details><summary>Answer</summary>

**c.** A stop-limit order becomes a limit order at the trigger. If the price moves past the limit, it may not execute at all ([OF-02](04_resources_catalog.md#of-02)). This is why S1 uses plain stop orders for exits: getting out matters more than the exact price.

</details>

### Q3
(Lesson 1, short calculation) You buy a US stock on Wed 25 Nov 2026. Under T+1, on what date does it settle? Assume settlement days are NYSE trading days.

<details><summary>Answer</summary>

**Fri 27 Nov 2026.** T+1 means one business day after the trade date ([OF-07](04_resources_catalog.md#of-07), [OF-08](04_resources_catalog.md#of-08)). Thu 26 Nov 2026 (Thanksgiving) is an NYSE holiday, so it is skipped ([OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10)). Fri 27 Nov is an early-close day (1:00 p.m. ET), but it is still a trading day.

</details>

### Q4
(Lesson 2, short calculation) S1's entry rule is a "limit order at signal close × 1.005, DAY time-in-force, placed before the next open; unfilled → skip". The signal close is $80.00. (a) What is the limit price? (b) The stock opens at $81.00 and never trades at or below your limit. What happens to the order and to the trade?

<details><summary>Answer</summary>

(a) **$80.40** (80.00 × 1.005).
(b) The order does not fill. As a DAY order, it generally cancels at the end of regular trading hours ([OF-02](04_resources_catalog.md#of-02)). Under S1, an unfilled entry is simply skipped: you do not chase the price.

</details>

### Q5
(Lesson 3, short calculation) You buy 30 shares at $40 and later sell them at the same price. Use IBKR Ireland's Fixed plan (USD 0.005 per share, minimum USD 1.00, maximum 1 % of trade value per order) and assume slippage of 10 bps per fill. (a) What is the total round-trip cost in dollars? (b) What is it in R, if 1R = $37.50?

<details><summary>Answer</summary>

(a) Commission: 30 × 0.005 = $0.15, which is below the minimum, so you pay $1.00 per order, or $2.00 for the round trip ([PF-15](04_resources_catalog.md#pf-15)). Slippage: 10 bps of $1,200 = $1.20 per fill, or $2.40 for the round trip. **Total ≈ $4.40** (about 0.37 % of the position).
(b) 4.40 / 37.50 ≈ **0.12R**. Costs this size already eat a noticeable share of any edge.

</details>

### Q6
(Lesson 3, short answer) Name three ways the EUR/USD exchange rate affects a German resident who buys US stocks with euros.

<details><summary>Answer</summary>

1. **Conversion cost** each way. For example, IBKR lists spot-FX commissions of 0.08–0.20 bps of trade value ([PF-15](04_resources_catalog.md#pf-15)).
2. **Currency risk**: a stock that is flat in USD gains or loses value in EUR as the exchange rate moves.
3. **Tax**: German tax computes the gain in euros, converting the purchase at the purchase-date rate and the sale at the sale-date rate, so currency moves change the taxable gain ([OF-23](04_resources_catalog.md#of-23)).

The course's paper account uses a $5,000 USD notional and ignores FX for simplicity, so paper results leave out all three effects.

</details>

### Q7
(Lesson 4, short calculation) You deposit $4,000, borrow $4,000 on margin and buy $8,000 of stock. The price falls 25 %. (a) What is your equity? (b) What percentage of your own money have you lost? (c) Is your equity ratio above FINRA's 25 % maintenance minimum?

<details><summary>Answer</summary>

(a) The stock is worth $6,000 and the loan is $4,000, so equity is **$2,000**.
(b) You have lost $2,000 of $4,000: **−50 %**, twice the stock's fall.
(c) Equity ratio = 2,000 / 6,000 = **33.3 %**, above the 25 % FINRA minimum. Many firms require 30–40 %, so you are close to a margin call ([OF-03](04_resources_catalog.md#of-03), [OF-04](04_resources_catalog.md#of-04)).

</details>

### Q8
(Lesson 4, multiple choice) Which statement describes the US pattern-day-trader (PDT) rule as of November 2026?

a) Unchanged: $25,000 is still required for frequent day trading at every broker.
b) FINRA has adopted new intraday margin standards that replace the day-trading margin rules, including the PDT designation and the $25,000 minimum. They took effect on 4 June 2026, and firms may phase them in until 20 October 2027.
c) The PDT minimum was raised to $50,000.
d) Day trading is banned for retail accounts.

<details><summary>Answer</summary>

**b** ([OF-05](04_resources_catalog.md#of-05), [OF-06](04_resources_catalog.md#of-06)). During the phase-in, your broker may still apply the old rules. $2,000 of equity remains the minimum for margin trading ([OF-06](04_resources_catalog.md#of-06)). None of this affects S1: it holds positions for weeks, uses no margin and never day trades.

</details>

### Q9
(Lesson 5, multiple choice) Which statement matches the research cited in Lesson 5?

a) In Barber and Odean's US data, the most active fifth of households beat the market after costs.
b) In Taiwan, 1992–2006, fewer than 1 % of day traders could predictably earn positive abnormal returns after fees.
c) ESMA's warning says that 25–40 % of retail CFD accounts lose money.
d) Published return predictors became stronger after publication.

<details><summary>Answer</summary>

**b** ([PA-02](04_resources_catalog.md#pa-02)). The others are false:
- (a) The most active fifth earned 11.4 % a year against 17.9 % for the market ([PA-01](04_resources_catalog.md#pa-01)).
- (c) ESMA's warning says 74–89 % ([OF-15](04_resources_catalog.md#of-15)).
- (d) Predictor returns were 58 % lower after publication ([PA-20](04_resources_catalog.md#pa-20)).

</details>

### Q10
(Lessons 5–6, multiple choice, choose all that apply) According to Alpaca's documentation, which of these does Alpaca **paper** trading *not* account for?

a) Market impact of your orders
b) Dividends
c) Regulatory fees
d) Slippage due to latency
e) Matching marketable orders against the NBBO

Bonus: your new paper account shows $100,000 and margin buying power. What do you do?

<details><summary>Answer</summary>

**a, b, c and d** are not accounted for. **e** is how paper orders are filled: they fill once marketable, against the NBBO ([PF-01](04_resources_catalog.md#pf-01)). Paper results are therefore more optimistic than live results.

Bonus: an Alpaca paper balance cannot be changed after creation, so create a new paper account with $5,000 if the dialog allows it ([PF-01](04_resources_catalog.md#pf-01)). If it does not, follow the platform rule: size every trade off a $5,000 notional tracked in the journal and ignore the excess buying power. Never use the margin buying power.

</details>

### What I still don't understand
Write down every question you missed or guessed. For each, name the lesson you will reread and one sentence on what confused you.

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 2 — Returns, statistics & volatility

Closed book, 20 minutes; a calculator is allowed. Pass mark: 8/10. Lessons 8–13.

### Q1
(Lesson 8, short calculation) A stock goes from $50 to $55 and then to $49.50. (a) What are the two simple returns? (b) What is the total simple return? (c) What is the total log return, and how does it relate to the two daily log returns?

<details><summary>Answer</summary>

(a) +10 % (55/50 − 1) and −10 % (49.50/55 − 1).
(b) 1.10 × 0.90 − 1 = **−1 %**. Simple returns compound by multiplying, not adding.
(c) ln(49.50/50) ≈ **−0.01005**. This equals the sum of the daily log returns: ln(1.10) + ln(0.90) ≈ 0.09531 − 0.10536 ([BK-15](04_resources_catalog.md#bk-15)).

</details>

### Q2
(Lesson 8, multiple choice) Which statement is correct?

a) Log returns add over time, and a portfolio's simple return is the weighted average of its holdings' simple returns.
b) Simple returns add over time, and log returns average across holdings.
c) Both kinds of return add over time.
d) The mean log return is always above the mean simple return.

<details><summary>Answer</summary>

**a.** Log returns chain by addition ([BK-15](04_resources_catalog.md#bk-15)). Simple returns combine across positions by weighted average. (d) is backwards: the mean log return is always a little *below* the mean simple return.

</details>

### Q3
(Lesson 10, short calculation) A stock's daily log returns have a sample standard deviation of 1.2 %. What is its annualised volatility?

<details><summary>Answer</summary>

1.2 % × √252 ≈ 1.2 % × 15.87 ≈ **19.0 %** ([CO-01](04_resources_catalog.md#co-01)). The √252 scaling assumes returns are roughly independent from day to day.

</details>

### Q4
(Lesson 9, multiple choice) In Zivot's sample, MSFT's excess kurtosis is 7.39 for daily returns and 1.91 for monthly returns. What does this tell you?

a) Daily returns are close to normal.
b) Tails are much fatter at the daily horizon than at the monthly horizon, and both are fatter than a normal distribution (which scores 0).
c) Monthly returns have fatter tails than daily returns.
d) Kurtosis measures the average return.

<details><summary>Answer</summary>

**b** ([BK-15](04_resources_catalog.md#bk-15)). A normal distribution has excess kurtosis 0. Fat daily tails mean that extreme days and gaps through stops happen far more often than a normal model suggests.

</details>

### Q5
(Lesson 9, multiple choice) The Jarque-Bera test on 4,000 daily returns gives p = 1e-50. Your 25 paper trades give p = 0.30. Which reading is right?

a) Daily returns are clearly not normal. The 25-trade result says little, because the test needs a large sample (SciPy suggests more than about 2,000 observations).
b) Both samples are normal.
c) The paper trades are proven to be normally distributed.
d) A small p-value means the data are normal.

<details><summary>Answer</summary>

**a.** A tiny p-value rejects normality. The test relies on a large-sample approximation and SciPy recommends it only for more than about 2,000 observations; for small samples, use a Monte Carlo version ([TL-14](04_resources_catalog.md#tl-14)). A large p-value on 25 trades does not prove normality.

</details>

### Q6
(Lessons 10–11, multiple choice) The lag-1 autocorrelation of a stock's daily returns is 0.01, but the lag-1 autocorrelation of its *squared* daily returns is 0.20. What is the best interpretation?

a) Tomorrow's direction is highly predictable.
b) Direction is hardly predictable, but volatility clusters: big moves tend to follow big moves.
c) The data must be wrong.
d) The stock follows a perfect random walk in every respect.

<details><summary>Answer</summary>

**b.** Daily returns are not independent: absolute and squared returns are positively autocorrelated, which is volatility clustering, even when return autocorrelations are near zero ([BK-15](04_resources_catalog.md#bk-15)). This helps with sizing, not with picking direction.

</details>

### Q7
(Lesson 11, short calculation) You test 10 stocks at lags 1–5 (50 autocorrelations) at a 5 % significance level. If no stock has any true autocorrelation, about how many results would you expect to look "significant" anyway? Name one more reason a significant result might not be tradable.

<details><summary>Answer</summary>

50 × 0.05 = **about 2.5** false positives, from chance alone. Another reason: a statistically significant autocorrelation can be too small to beat trading costs (10 bps per fill plus $1 per order in this course). Statistically significant is not the same as profitable. Chapter 6 covers multiple testing properly.

</details>

### Q8
(Lesson 12, short calculation) A system wins 35 % of the time. Average win +2.5R, average loss −1R. (a) What is its expectancy? (b) What is its payoff ratio? (c) Is a 35 % win rate bad?

<details><summary>Answer</summary>

(a) E = 0.35 × 2.5 − 0.65 × 1 = 0.875 − 0.65 = **+0.225R** per trade.
(b) Payoff ratio = 2.5 / 1 = **2.5**.
(c) Not on its own. Win rate tells you little without the payoff. You also need a large sample before trusting either number (Lesson 12; [BK-14](04_resources_catalog.md#bk-14)).

</details>

### Q9
(Lesson 12, short calculation) After 8 paper trades, your average is +0.6R, and the standard deviation of single-trade results is about 1.5R. (a) What is the standard error of the average? (b) Give a rough 90 % range for the true expectancy, using ±1.645 standard errors. (c) What can you conclude?

<details><summary>Answer</summary>

(a) SE = 1.5 / √8 ≈ **0.53R** ([BK-14](04_resources_catalog.md#bk-14)).
(b) 0.6 ± 1.645 × 0.53 ≈ 0.6 ± 0.87, about **−0.27R to +1.47R**.
(c) The range includes zero and negative values, so 8 trades prove nothing about an edge. They can show whether you followed your rules. This is why the go-live checklist focuses on process, and why S1's few closed trades by Lesson 70 are not evidence of skill.

</details>

### Q10
(Lesson 13, short calculation) A stock peaks at $120 and later falls to $84. (a) What is the drawdown? (b) What percentage gain from $84 is needed to get back to the peak?

<details><summary>Answer</summary>

(a) 84 / 120 − 1 = **−30 %**.
(b) 120 / 84 − 1 ≈ **+42.9 %**. Recovering from a drawdown D needs 1/(1 + D) − 1, so losses and recoveries are not symmetric.

</details>

### What I still don't understand
Write down every question you missed or guessed. For each, name the lesson you will reread and one sentence on what confused you.

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 3 — Risk & position sizing

Ten questions on Lessons 15–20. Use a calculator, but not the spreadsheet. Account equity is $5,000 and risk per trade is 0.75 % ($37.50) unless a question says otherwise.

### Q1
You buy at $80 with an initial stop at $76 and later sell at $86. What is the trade's R-multiple?

- A. +6R
- B. +1.5R
- C. +0.75R
- D. +7.5R

<details><summary>Answer</summary>

**B.** 1R = 80 − 76 = $4 per share. R-multiple = (86 − 80) ÷ 4 = +1.5R. If the stock had instead gapped down and you were filled at $74, the result would be (74 − 80) ÷ 4 = −1.5R (Lesson 15).

</details>

### Q2
Entry $64, stop $59. Using fixed-fractional sizing with a 20 % position cap, how many shares does S1 buy, and how much is at risk?

<details><summary>Answer</summary>

Stop distance = $5. Shares by risk = floor(37.50 ÷ 5) = floor(7.5) = 7. Shares by the 20 % cap = floor(1,000 ÷ 64) = floor(15.6) = 15. Buy the smaller number: **7 shares**, a $448 position with **$35 at risk** (Lesson 16).

</details>

### Q3
A stock closes at $120 with ATR(20) = $3.20. S1 places the stop 2.5 × ATR below entry. Assuming a fill at $120, give the stop price, the share count and the dollar risk.

<details><summary>Answer</summary>

Stop distance = 2.5 × 3.20 = $8.00, so the stop is **$112.00**. Shares by risk = floor(37.50 ÷ 8) = 4. Shares by the cap = floor(1,000 ÷ 120) = 8. Buy **4 shares**, a $480 position with **$32 at risk** (Lesson 16).

</details>

### Q4
You hold a stock bought at $50 with a sell stop at $47.50. It closes at $50 and opens the next day at $45 after bad news. What happens with (i) a stop order at $47.50, and (ii) a stop-limit order with stop $47.50 and limit $47.00?

- A. Both sell at $47.50.
- B. (i) becomes a market order and sells near $45, about −2R; (ii) does not fill and you still hold the stock.
- C. (i) does not fill; (ii) sells at $47.00.
- D. Both do not fill until the price returns to $47.50.

<details><summary>Answer</summary>

**B.** A stop order becomes a market order once the stop price is reached, and the fill can be far from the stop price. A stop-limit becomes a limit order and may not execute if the price moves past the limit ([OF-02](04_resources_catalog.md#of-02)). With 1R = $2.50, a fill at $45 is (45 − 50) ÷ 2.5 = −2R (Lesson 15).

</details>

### Q5
Compute the Kelly fraction f* = p − (1 − p) ÷ b for (i) p = 0.40, b = 2 and (ii) p = 0.45, b = 1. What does each result tell you?

<details><summary>Answer</summary>

(i) f* = 0.40 − 0.60 ÷ 2 = **0.10**, so half Kelly = 0.05. A low win rate can still have an edge if winners are large enough.
(ii) f* = 0.45 − 0.55 ÷ 1 = **−0.10**. A negative value means there is no edge: Kelly says do not bet at all (Lesson 17).

</details>

### Q6
Why do practitioners bet a fraction of Kelly, or less?

- A. Because full Kelly gives the lowest long-run growth.
- B. Because p and b are estimated from small, noisy samples; overestimating them leads to overbetting, and growth falls to about zero at twice Kelly and turns negative beyond it.
- C. Because Kelly only applies to short selling.
- D. Because brokers do not allow more than 1 % risk per trade.

<details><summary>Answer</summary>

**B.** The growth curve is flat near its peak (half Kelly keeps about 75 % of the maximum growth for p = 0.55, b = 1) and drops steeply to the right. Overbetting is punished far more than underbetting, and real estimates of p and b are uncertain. Correlated positions and gaps beyond −1R make matters worse (Lesson 17; [BK-05](04_resources_catalog.md#bk-05)).

</details>

### Q7
Your open book holds: A — 10 shares, entry $90, stop $86; B — 12 shares, entry $40, stop $37; C — 5 shares, entry $150, stop $143. What is the portfolio heat? Can you add a fourth and a fifth position at 0.75 % each without breaking the 4 % heat cap?

<details><summary>Answer</summary>

Risk: A = 10 × 4 = $40; B = 12 × 3 = $36; C = 5 × 7 = $35. Total = $111, so heat = 111 ÷ 5,000 = **2.22 %**. Adding a fourth position at $37.50 gives $148.50 = 2.97 %, and a fifth gives $186 = 3.72 %. **Both fit** under 4 %. A sixth position is not allowed anyway, because S1 allows at most 5 positions (Lesson 18).

</details>

### Q8
All five of your S1 positions are semiconductor stocks, each risking 0.75 %, so heat is 3.75 % and within the cap. What is the main problem?

- A. None: heat is under 4 %, so risk is fully controlled.
- B. The positions are likely to be highly correlated, so their stops tend to be hit together. The book behaves more like one large position, and a gap could make the loss larger than 3.75 %.
- C. Heat should be computed with closing prices, not stops.
- D. Correlation only matters for short positions.

<details><summary>Answer</summary>

**B.** Heat adds up planned losses but says nothing about whether they happen together. Correlated positions can all hit their stops on the same bad day, and gaps can push fills below the stops ([BK-15](04_resources_catalog.md#bk-15), [OF-02](04_resources_catalog.md#of-02)). The MIT notes warn that correlations can swing under stress ([CO-01](04_resources_catalog.md#co-01)). You will test this with `ex11` in Chapter 9 (Lesson 18).

</details>

### Q9
(i) What gain is needed to recover from drawdowns of −25 % and −40 %? (ii) With fixed-fractional sizing, what drawdown do 8 losses in a row cause at 0.75 % risk per trade, and at 2 %?

<details><summary>Answer</summary>

(i) The gain needed is x ÷ (1 − x): 0.25 ÷ 0.75 = **+33.3 %**; 0.40 ÷ 0.60 = **+66.7 %**.
(ii) 0.9925⁸ ≈ 0.9416, a drawdown of about **−5.8 %**. 0.98⁸ ≈ 0.8508, a drawdown of about **−14.9 %** (Lesson 19).

</details>

### Q10
Fixed one-unit bets with win probability p. You start with k units and stop at 0 (ruin) or at N units (target). (i) For a fair coin (p = 0.5), k = 5 and N = 20, what is the probability of ruin? (ii) `ex04` Part D gives about 0.23 for p = 0.53, k = 10, N = 20. What does this say about risking 3 % of starting capital per trade?

<details><summary>Answer</summary>

(i) For p = 0.5, P(ruin) = 1 − k ÷ N = 1 − 5 ÷ 20 = **0.75**.
(ii) Even with a 53 % win rate on ±1 bets, betting a fixed 3 % of starting capital gives about a 23 % chance (formula 0.2312, simulation 0.2298) of losing 30 % before gaining 30 %. A small edge does not protect a large bet ([BK-18](04_resources_catalog.md#bk-18); Lesson 19).

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 4 — Strategy families for 4–6 weeks

Ten questions on Lessons 22–27. Account equity is $5,000 and risk per trade is 0.75 % ($37.50) unless a question says otherwise.

### Q1
What is the difference between time-series and cross-sectional momentum, and which does S1 use?

- A. They are the same thing; S1 uses it once.
- B. Time-series momentum compares an asset with its own past; cross-sectional momentum ranks assets against each other. S1 uses time-series momentum on the market (SPY above its 200-day average) as a regime filter and cross-sectional momentum to choose stocks (top 5 by 126-day return, skipping the last 5 days).
- C. Time-series momentum ranks stocks; cross-sectional momentum looks at one stock over time. S1 uses neither.
- D. Cross-sectional momentum only works on futures.

<details><summary>Answer</summary>

**B.** See Lessons 22 and 23 and the S1 rules in [`07_paper_trading_protocol.md`](07_paper_trading_protocol.md).

</details>

### Q2
Which statement matches the main finding of Moskowitz, Ooi and Pedersen (2012)?

- A. Time-series momentum appeared in only a handful of commodity futures.
- B. Time-series momentum appeared in all 58 liquid futures and forwards studied; returns persisted for 1–12 months and partly reversed over longer horizons.
- C. Past 12-month returns had no relation to future returns.
- D. The effect was strongest at a 1-day horizon.

<details><summary>Answer</summary>

**B.** From January 1985 to December 2009, the 12-month strategy was positive for all 58 contracts, and significant at 5 % for 52 of them. Remember the caution: the authors work at AQR, the evidence is on futures, not single stocks, and drawdowns are deep ([PA-07](04_resources_catalog.md#pa-07), [PA-08](04_resources_catalog.md#pa-08)).

</details>

### Q3
On a rebalance day a top-5 stock closes at $200.00 with ATR(20) = $5.00. Compute S1's entry limit, the shares to buy, and the initial stop if the order fills at the limit.

<details><summary>Answer</summary>

Limit = 200 × 1.005 = **$201.00**. Stop distance = 2.5 × 5 = $12.50. Shares by risk = floor(37.50 ÷ 12.50) = 3. Shares by the 20 % cap = floor(1,000 ÷ 201) = 4. Buy **3 shares** ($603 position, $37.50 at risk). Stop if filled at the limit = 201 − 12.50 = **$188.50** (Lesson 22).

</details>

### Q4
A top-5 stock closes at $1,415.55 with ATR(20) = $46.92. What does S1 do, and why not just buy one share?

<details><summary>Answer</summary>

One share would risk 2.5 × 46.92 = $117.30, more than three times the $37.50 budget. One share would also cost more than the 20 % cap ($1,000). So the size is **0 shares and S1 skips the name**. Buying one share anyway would break the risk rule that keeps losses small. Skipping names like this is a real constraint of a $5,000 account (Lesson 16, Lesson 22).

</details>

### Q5
According to Daniel and Moskowitz, when do momentum crashes tend to happen?

- A. In calm, steadily rising markets.
- B. In "panic" states: after market falls, while volatility is high, and as the market rebounds. In July–August 1932 the loser decile rose 232 % against 32 % for winners.
- C. Only around earnings announcements.
- D. Only in markets outside the US.

<details><summary>Answer</summary>

**B.** From March to May 2009, losers rose 163 % and winners 8 %. A dynamic strategy that cut exposure in such states roughly doubled the alpha and Sharpe ratio of the static one ([PA-14](04_resources_catalog.md#pa-14)). S1 is long-only, so it has no short-loser leg. It may still lag sharply in such rebounds (Lesson 23).

</details>

### Q6
Why does S1 measure momentum over 126 days but skip the last 5 days?

- A. Because the most recent week's data are often missing.
- B. Because of short-term reversal: one week's winners and losers tend to partly reverse the next week, so last week's move is treated as noise. The 5-day skip itself is a design choice, not a tested optimum.
- C. Because the SEC requires a 5-day delay.
- D. To increase the number of trades.

<details><summary>Answer</summary>

**B.** Lehmann found sharp weekly reversals, and Jegadeesh found negative first-order serial correlation in monthly returns ([PA-10](04_resources_catalog.md#pa-10), [PA-09](04_resources_catalog.md#pa-09)). Lesson 37 shows how to test sensitivity to such choices (Lesson 24).

</details>

### Q7
You hold a position filled at $100.00 with an initial stop at $92.00. The company reports earnings in 4 trading days. (i) The stock closes at $107. What does S1 do? (ii) What if it closes at $110? (iii) A new top-5 candidate reports in 3 trading days. Can S1 buy it?

<details><summary>Answer</summary>

1R = $8.00.
(i) (107 − 100) ÷ 8 = +0.875R, which is below +1R, so **exit before earnings**.
(ii) (110 − 100) ÷ 8 = +1.25R, which is at least +1R, so the position **may be held** through earnings.
(iii) **No.** There is no new entry if earnings fall within 5 trading days (Lessons 18 and 25).

</details>

### Q8
McLean and Pontiff found that long-short returns of 97 published predictors were 26 % lower out of sample and 58 % lower after publication. If a backtest shows 10 % a year, what returns do these average decays imply out of sample and after publication? What does this suggest for S1?

<details><summary>Answer</summary>

Out of sample: 10 % × (1 − 0.26) = **7.4 %**. After publication: 10 % × (1 − 0.58) = **4.2 %**, before costs. Momentum has been published since 1993, so assume any remaining S1 edge is smaller than the historical studies show, and that costs come straight off it. S1 may have no edge at all after costs ([PA-20](04_resources_catalog.md#pa-20), [PA-06](04_resources_catalog.md#pa-06); Lesson 26).

</details>

### Q9
On the rebalance of Fri 08 Jan 2027, SPY closes below its 200-day average. What does S1 do?

- A. Sells every position immediately.
- B. Opens no new positions. Existing positions keep running under their exit rules: stop, dropping out of the top 10 at the rebalance, the 30-day time exit and the earnings rule.
- C. Doubles the size of existing positions.
- D. Switches to short selling the weakest stocks.

<details><summary>Answer</summary>

**B.** The regime rule only gates new entries: "new entries only if SPY close > SMA200". S1 is long-only and never shorts (Lesson 22).

</details>

### Q10
By Lesson 70 you have 4 closed S1 paper trades, 3 of them winners. What is the honest conclusion?

- A. S1 has a 75 % win rate and is ready for real money.
- B. Nothing can be concluded about S1's edge from 4 trades. The paper phase so far has tested your process (rule adherence, journaling, execution), not profitability. The default go-live outcome is "not yet": continue paper trading until 20 closed trades.
- C. S1 has failed because it has too few trades.
- D. Increase position sizes to get more meaningful results.

<details><summary>Answer</summary>

**B.** With 4–6 week holds, only about 3–10 trades close by the end of January. Lesson 12 showed how widely an observed win rate scatters in small samples. See [`10_go_live_checklist.md`](10_go_live_checklist.md) and [`11_base_rates_and_risks.md`](11_base_rates_and_risks.md) (Lesson 22).

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 5 — Backtesting

Ten questions on Lessons 29–34. Work them without notes, then check the answers.

### Q1
yfinance `download(..., auto_adjust=True)` returns which of the following?

- A) Raw traded prices, plus a separate "Adj Close" column
- B) Open, High, Low and Close adjusted for splits and dividends, with no separate "Adj Close" column
- C) Prices adjusted for splits only
- D) Close prices only

<details><summary>Answer</summary>

**B.** With `auto_adjust=True`, all of Open, High, Low and Close are adjusted for splits and dividends, and there is no separate "Adj Close" column ([TL-02](04_resources_catalog.md#tl-02)). (Lesson 29)

</details>

### Q2
A stock pays a $0.50 dividend. The close on the day before the ex-date was $40.00. Using Yahoo's method, what multiplier is applied to earlier prices? What does an earlier close of $38.00 become?

<details><summary>Answer</summary>

Multiplier = 1 − 0.50 / 40.00 = **0.9875**. Adjusted price = 38.00 × 0.9875 = **$37.525** ([TL-05](04_resources_catalog.md#tl-05)). The adjusted $37.525 was never a traded price. (Lesson 29)

</details>

### Q3
Which of these backtest designs contains look-ahead bias?

- A) The signal is computed at the close of day t; the order fills at the open of day t+1
- B) The signal is computed at the close of day t; the order fills at that same close of day t
- C) The stop is checked at the close; a triggered stop exits at the next open
- D) ATR(20) is computed from the 20 bars up to and including day t, and used for an order on day t+1

<details><summary>Answer</summary>

**B.** It trades at the same closing price that produced the signal, before that price could have been known ([TL-21](04_resources_catalog.md#tl-21)). The S1 engine uses A and C. In vectorised code, forgetting `shift(1)` causes the same error. (Lessons 30, 32)

</details>

### Q4
Why is the S1 universe in `data/universe.csv` survivorship-biased?

- A) It contains too few sectors
- B) It is a list of today's large caps, so companies that shrank, merged or failed since 2005 are missing, and the backtest starts with future winners
- C) It contains SPY
- D) It uses adjusted prices

<details><summary>Answer</summary>

**B.** Backtesting today's survivors "most likely" beats the index, because laggards dropped out and winners were added ([TL-21](04_resources_catalog.md#tl-21)). A sample cut down to survivors can make performance look predictable when it is not ([TL-30](04_resources_catalog.md#tl-30)). Adjusted prices (D) are a separate issue. (Lesson 30)

</details>

### Q5
Using the course cost model ($1 commission per order, 10 bps slippage per fill), you buy 30 shares at a reference price of $100.00 and later sell at a reference price of $110.00. What are the fill prices, the net P&L, and the total cost compared with a cost-free trade?

<details><summary>Answer</summary>

- Buy fill = 100.00 × 1.001 = **$100.10**. Sell fill = 110.00 × 0.999 = **$109.89**.
- Gross P&L = 30 × (109.89 − 100.10) = 30 × 9.79 = $293.70. Net = 293.70 − 2 × $1 = **$291.70**.
- Cost-free P&L = 30 × 10 = $300. Total cost = **$8.30**, about 0.28 % of the $3,000 position.

(Lesson 31)

</details>

### Q6
A system wins 40 % of its trades with an average win of +2.0R and loses 60 % with an average loss of −1.0R. What is its expectancy per trade, and what is its payoff ratio?

<details><summary>Answer</summary>

Expectancy = 0.40 × 2.0 − 0.60 × 1.0 = **+0.20R** per trade. Payoff ratio = 2.0 / 1.0 = **2.0**. A win rate below 50 % can still give a positive expectancy when the payoff is large enough. In a small sample, the measured value can be far from the true one. (Lesson 33)

</details>

### Q7
In the reference run, S1 returned +93.5 % in total over about 21.9 years, with a maximum drawdown of −17.0 %. Estimate the CAGR and the Calmar ratio.

<details><summary>Answer</summary>

- CAGR = 1.935^(1/21.9) − 1. ln(1.935) ≈ 0.660, and 0.660 / 21.9 ≈ 0.0301, so e^0.0301 − 1 ≈ **3.1 % a year**.
- Calmar = 3.1 / 17.0 ≈ **0.18**.

These figures come from an illustrative backtest with a survivorship-biased universe. They are not a forecast. (Lessons 33, 34)

</details>

### Q8
A strategy's daily returns have a mean of 0.04 % and a standard deviation of 1.0 %. Using the course convention (rf = 0, 252 trading days), what is its annualised Sharpe ratio?

<details><summary>Answer</summary>

Sharpe = (0.0004 / 0.01) × √252 = 0.04 × 15.87 ≈ **0.63**. This matches `metrics.sharpe` and QuantConnect's 0 % risk-free default ([TL-26](04_resources_catalog.md#tl-26)). Simple √-of-time scaling is a shortcut: Lo shows it can mislead when returns are serially correlated ([PA-19](04_resources_catalog.md#pa-19)). (Lesson 33)

</details>

### Q9
Why does the course use its own event-driven loop (`run_s1`) for S1, and backtesting.py only for the one-asset check in `ex07`?

- A) backtesting.py cannot model commissions
- B) backtesting.py works on one asset at a time and does not really support stock picking or multi-asset rebalancing, which S1 needs
- C) backtesting.py always fills at the close
- D) Event-driven code is always more accurate than vectorised code

<details><summary>Answer</summary>

**B** ([TL-17](04_resources_catalog.md#tl-17)). backtesting.py does model commissions, and it fills at the next open by default, so A and C are wrong. D is wrong too: an event-driven loop with a bug is no better than vectorised code. Its advantage is handling stops, limit fills, cash and heat caps naturally. (Lesson 32)

</details>

### Q10
In the reference real-data run (2005-01-03 → 2026-11-17), S1 had a total return of +93.5 % and a max drawdown of −17.0 %. SPY buy-and-hold had +804.5 % and −55.2 %. Which statement is the honest reading? As a bonus, how large a gain does SPY need to recover from a −55.2 % drawdown?

- A) S1 is the better strategy because its drawdown was smaller
- B) S1 returned far less than SPY but fell much less. The lower drawdown came with lower exposure, the S1 numbers are probably flattered by survivorship bias, and neither result is a forecast
- C) S1 will beat SPY in the next bear market
- D) SPY will return +804.5 % over the next 22 years

<details><summary>Answer</summary>

**B.** Lower drawdown is not "better" by default. It was paid for with most of the return, and the comparison is not like-for-like in risk. C and D are predictions that no backtest supports.

Bonus: recovering from −55.2 % needs 1 / (1 − 0.552) − 1 = 1 / 0.448 − 1 ≈ **+123 %**. (Lesson 34)

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 6 — Validation & overfitting

Ten questions on Lessons 36–41. Work them without notes, then check the answers.

### Q1
You split 2005–2016 as in-sample and 2017 onward as out-of-sample. After seeing a weak out-of-sample result, you change the rule and test it again on 2017 onward. What is now true?

- A) The 2017+ period is still a clean out-of-sample test
- B) The 2017+ period has become in-sample, because the rule was shaped by it; only new, untouched data, such as paper trading, can test the revised rule
- C) You should shorten the in-sample period instead
- D) Nothing changes as long as you change only one parameter

<details><summary>Answer</summary>

**B.** Once you adjust a rule after looking at a period, that period becomes in-sample. QuantConnect recommends paper trading and other markets as further defences ([TL-21](04_resources_catalog.md#tl-21)). (Lesson 36)

</details>

### Q2
Which description matches the walk-forward test in `ex08` Part D?

- A) Optimise once on all the data, then report the full-period result
- B) Train on three calendar years, pick the best of the 12 grid variants, trade it the following year, then roll forward one year and repeat
- C) Randomly shuffle the daily returns and recompute the Sharpe
- D) Test the default parameters only

<details><summary>Answer</summary>

**B.** The stitched result tests the whole procedure (pick, then trade), not a single parameter set. Re-fitting more often tracks recent conditions; re-fitting less often lowers the risk of overfitting ([TL-23](04_resources_catalog.md#tl-23)). (Lesson 36)

</details>

### Q3
The `ex08` grid is lookback {63, 126, 189, 252} × top_n {3, 5, 8}. How many trials is that? If you also try lookbacks 42, 84 and 210 and top_n values 4 and 6, how many trials is it?

<details><summary>Answer</summary>

- Original grid: 4 × 3 = **12** trials.
- Extended grid: 7 lookbacks × 5 top_n values = **35** trials.

Every variant you tried counts, including ones you dropped and ones you tried by hand. (Lessons 37, 38)

</details>

### Q4
Assume each trial is an independent test at the 5 % level, and none of the variants has a real edge. What is the probability of at least one false positive with 12 trials? With 35?

<details><summary>Answer</summary>

- 12 trials: 1 − 0.95^12 ≈ 1 − 0.540 = **0.46**.
- 35 trials: 1 − 0.95^35 ≈ 1 − 0.166 = **0.83**.

Variants of one rule are correlated, so these numbers are only a rough guide, but the direction is right. (Lesson 38)

</details>

### Q5
After reviewing 313 papers, what t-statistic hurdle do Harvey, Liu and Zhu argue a new factor should clear?

- A) About 1.0
- B) About 2.0
- C) Above 3.0
- D) Above 10

<details><summary>Answer</summary>

**C.** They argue for a t-statistic above 3.0 rather than the usual 2.0, and they conclude that most claimed findings in financial economics are likely false ([PA-15](04_resources_catalog.md#pa-15)). (Lesson 38)

</details>

### Q6
Which in-sample sensitivity heatmap deserves more trust?

- A) One bright cell with a high Sharpe, surrounded by cells with poor Sharpe
- B) A broad plateau where neighbouring parameter values give similar Sharpe ratios
- C) The heatmap with the single highest number, wherever it sits
- D) Heatmaps cannot tell you anything

<details><summary>Answer</summary>

**B.** A spike suggests that noise happened to line up with one parameter value. A plateau removes one reason for doubt, but it does not prove an edge. Remember also that every cell is a trial. (Lesson 37)

</details>

### Q7
In the reference run, S1's deflated Sharpe ratio after 12 trials was 0.87. Which reading is correct?

- A) S1 is proven to have an edge, because 0.87 is high
- B) S1 is proven to have no edge
- C) The result is not convincing at the usual 0.95 bar. The data cannot tell an edge apart from luck, and a more honest trial count would lower the DSR further
- D) The DSR does not depend on the number of trials

<details><summary>Answer</summary>

**C.** The DSR is the probability that the true Sharpe exceeds the maximum you would expect from N skill-less trials ([PA-16](04_resources_catalog.md#pa-16)). 0.87 < 0.95 means "not convincing", which is not the same as "no edge". D is false: more trials lower the DSR, and `ex08` Part E asserts this. (Lessons 39, 41)

</details>

### Q8
In the DSR paper's worked example, a strategist reports an annualised Sharpe ratio of 2.5 from five years of daily data, after many trials. What happens after deflation?

- A) The strategy easily passes at 95 % confidence
- B) The deflated probability is only about 90 %, so the strategy is rejected at 95 % confidence; with only 46 independent trials it would have scored 0.9505
- C) The Sharpe ratio rises
- D) The paper does not give an example

<details><summary>Answer</summary>

**B** ([PA-16](04_resources_catalog.md#pa-16)). Even a Sharpe of 2.5 can fail once the search is accounted for. S1's in-sample Sharpe is far lower. (Lesson 39)

</details>

### Q9
S1 risks 0.75 % of equity per trade. Ignoring fees and assuming each loss is exactly −1R, how far does equity fall after 8 straight losses? After 20? How does this compare with the reference bootstrap's 95th-percentile max drawdown of −15.1 % over 100 trades?

<details><summary>Answer</summary>

- 8 losses: 0.9925^8 ≈ 0.942, a drawdown of about **−5.8 %**.
- 20 losses: 0.9925^20 ≈ 0.860, a drawdown of about **−14.0 %**.

Twenty straight losses come close to the bootstrap's 95th percentile. The bootstrap treats trades as independent and sequential, while S1 holds up to five positions at once and losses can cluster in a sell-off. So treat −15.1 % as a floor, not a worst case. (Lesson 40)

</details>

### Q10
In the PBO paper's example, the authors tried 8,800 parameter combinations on 1,000 daily random-walk prices. The best in-sample Sharpe was 1.27. What did they find, and what PBO level do they suggest for rejecting a model?

- A) The best combination stayed profitable out of sample; reject when PBO > 0.50
- B) About 53 % of out-of-sample Sharpe ratios were negative and the PBO was about 55 %; they suggest rejecting a model when PBO > 0.05
- C) PBO was 0 because random walks cannot be overfitted
- D) PBO measures the probability that the market falls

<details><summary>Answer</summary>

**B** ([PA-17](04_resources_catalog.md#pa-17)). PBO is how often the in-sample winner ends up below the median out of sample ([PA-16](04_resources_catalog.md#pa-16)). On data with no edge, the in-sample winner still looked good. (Lesson 37)

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 7 — Process and execution

### Q1
S1 sizing (calculation). Equity is $5,000. A top-5 name has a signal close of $200.00 and an ATR(20) of $6.00. Work out: (a) the entry limit price, (b) the initial stop if the order fills at the limit, (c) the number of shares, and (d) the planned risk in dollars.

<details><summary>Answer</summary>

(a) Limit = 200.00 × 1.005 = **$201.00**.
(b) Stop distance = 2.5 × 6.00 = $15.00, so stop = 201.00 − 15.00 = **$186.00**.
(c) Risk rule: 0.75 % × 5,000 = $37.50 ÷ 15.00 = 2.5 → 2 shares. 20 % cap: 1,000 ÷ 201 = 4.97 → 4 shares. The smaller one wins: **2 shares**.
(d) Planned risk = 2 × 15.00 = **$30.00** (0.6 % of equity).

</details>

### Q2
In the real `ex05` run on data to 2026-11-17, LLY closed at $1,415.55 with an ATR(20) of $46.92. Why did S1 size it at 0 shares, and what does S1 tell you to do?

- A) Buy 1 share anyway, because it is in the top 5
- B) Skip it; one share breaks both the risk budget and the 20 % cap
- C) Replace it with the sixth-ranked name
- D) Widen the stop to 1 × ATR so that one share fits

<details><summary>Answer</summary>

**B.** The stop distance is 2.5 × 46.92 = $117.30 per share, more than the $37.50 risk budget, and one share at the limit (about $1,422.63) is more than the 20 % cap of $1,000. S1 skips the name. C and D would change the strategy without a test.

</details>

### Q3
The first S1 signal was Wed 09 Dec 2026. Which day is the second rebalance, and why?

- A) Wed 06 Jan 2027
- B) Thu 07 Jan 2027
- C) Fri 08 Jan 2027
- D) Mon 11 Jan 2027

<details><summary>Answer</summary>

**C.** Counting 20 NYSE trading days after 09 Dec gives Fri 08 Jan, because the NYSE is closed on Fri 25 Dec 2026 and Fri 01 Jan 2027 ([OF-09](04_resources_catalog.md#of-09); [OF-10](04_resources_catalog.md#of-10); [OF-11](04_resources_catalog.md#of-11)). Without those closures it would be Wed 06 Jan. Orders from the 08 Jan signal fill at the open on Mon 11 Jan, which is why D is wrong.

</details>

### Q4
Which statement about the NYSE on Thu 31 Dec 2026 is correct?

- A) Early close at 1:00 p.m. ET
- B) Closed all day
- C) Normal full session
- D) Only pre-market trading

<details><summary>Answer</summary>

**C.** The NYSE footnotes list only Fri 27 Nov 2026 and Thu 24 Dec 2026 as 2026 early closes, and 31 Dec is a normal session ([OF-09](04_resources_catalog.md#of-09); [OF-10](04_resources_catalog.md#of-10)). The market is closed the next day, 01 Jan 2027.

</details>

### Q5
Portfolio heat (calculation). Equity is $5,000. You hold four positions with initial risks of $30.00, $36.00, $37.50 and $25.00. (a) What is the current heat in %? (b) Can you add a fifth position with $37.50 of risk under S1's limits?

<details><summary>Answer</summary>

(a) 30 + 36 + 37.50 + 25 = $128.50, and 128.50 ÷ 5,000 = **2.57 %**.
(b) After adding it: $166.00 = 3.32 % ≤ 4 %, and 5 positions ≤ 5. **Yes**, provided every other checklist item passes (rebalance day, regime, kill-switch, rank, earnings, size ≥ 1 share).

</details>

### Q6
A held position is at +0.6R. Its next earnings report is 3 trading days away, before any other S1 exit. A separate top-5 candidate reports in 4 trading days. What does S1 say?

- A) Hold the position; buy the candidate
- B) Exit the position before the report; do not buy the candidate
- C) Hold the position; do not buy the candidate
- D) Exit the position; buy the candidate

<details><summary>Answer</summary>

**B.** Exit before earnings unless the position is at +1R or better, and +0.6R is below that. There is also no new entry when earnings fall within 5 trading days. Confirm report dates on the company's investor-relations page. This plan has no fully verified earnings-calendar source.

</details>

### Q7
Slippage (calculation). Your `planned_entry` is the limit price, $100.00, and the order fills at $99.80. (a) What is the slippage in basis points against `planned_entry`? (b) Why does this flatter your execution?

<details><summary>Answer</summary>

(a) (99.80 ÷ 100.00 − 1) × 10,000 = **−20 bps** (better than planned).
(b) A buy limit can never fill above its limit, so slippage measured against the limit can only be zero or negative. Compare the fill with the signal close and with the next open too. The backtest assumes the next open plus 10 bps.

</details>

### Q8
Which of the following does Alpaca's paper simulation **not** account for, according to its documentation?

- A) Market impact
- B) Dividends
- C) Regulatory fees
- D) All of the above

<details><summary>Answer</summary>

**D.** Alpaca lists market impact, information leakage, latency slippage, queue position, price improvement, regulatory fees and dividends as things paper trading does not account for. Orders fill only once they are marketable against the NBBO, and about 10 % of fills are partial at random ([PF-01](04_resources_catalog.md#pf-01)).

</details>

### Q9
Rule adherence (calculation). Your journal has 12 trades, open and closed together, and 2 of them have `rule_followed = no`. (a) What is your adherence? (b) Does it meet the go-live default?

<details><summary>Answer</summary>

(a) 10 ÷ 12 = **83.3 %**.
(b) **No.** The default needs at least 90 %, alongside at least 20 closed paper trades. These are the numbers of the fictional sample journal, which therefore gives "not yet".

</details>

### Q10
After 4 closed paper trades, `ex09` Part C reports that your paper mean R sits at the 35th percentile of the bootstrapped backtest distribution. What is the right reading?

- A) S1's edge is confirmed
- B) The result is consistent with the backtest, but 4 trades are far too few to show an edge
- C) S1 is broken and should be dropped
- D) Raise the risk per trade to collect evidence faster

<details><summary>Answer</summary>

**B.** Roughly between the 5th and 95th percentile means "consistent with the backtest", and with 4 trades that range is very wide. It does not prove an edge. The backtest's own evidence was already weak (deflated Sharpe ratio 0.87 in `ex08`). D breaks the risk rules.

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 8 — Psychology and discipline

### Q1
According to prospect theory, which description of the value function is correct?

- A) Linear in final wealth
- B) Concave for gains, convex for losses, and steeper for losses than for gains
- C) Convex for gains, concave for losses, and steeper for gains
- D) Defined over final wealth, with losses and gains weighted equally

<details><summary>Answer</summary>

**B.** Value is assigned to gains and losses relative to a reference point, not to final wealth. The curve is concave for gains, convex for losses and steeper for losses, and decision weights replace probabilities ([PA-21](04_resources_catalog.md#pa-21); [PA-22](04_resources_catalog.md#pa-22)).

</details>

### Q2
PGR and PLR (calculation). Across the days an investor sold something during a year, there were 30 realised gains, 170 paper gains, 10 realised losses and 90 paper losses. Compute PGR and PLR. Does the investor show the disposition effect?

<details><summary>Answer</summary>

PGR = 30 ÷ (30 + 170) = **0.15**. PLR = 10 ÷ (10 + 90) = **0.10**. PGR > PLR, so gains were realised more readily than losses: **yes**, the disposition pattern. For comparison, Odean's whole-year figures were PGR 0.148 and PLR 0.098 ([PA-22](04_resources_catalog.md#pa-22)).

</details>

### Q3
In Odean's 1998 study, how did the winners investors sold compare over the next year with the losers they kept?

- A) The losers kept beat the winners sold by 3.4 %
- B) There was no difference
- C) The winners sold beat the losers kept by 3.4 %
- D) The winners sold beat the losers kept by 34 %

<details><summary>Answer</summary>

**C.** The winners sold went on to beat the losers kept by 3.4 % over the following year, so the disposition effect cost money ([PA-22](04_resources_catalog.md#pa-22)).

</details>

### Q4
Over-trading base rate (calculation). In Barber and Odean's 1991–1996 sample, the most active fifth of households earned 11.4 % a year and the market 17.9 %. (a) What was the annual shortfall in percentage points? (b) Applied as simple arithmetic to €5,000 for one year, how large is it in euros?

<details><summary>Answer</summary>

(a) 17.9 − 11.4 = **6.5 percentage points** ([PA-01](04_resources_catalog.md#pa-01)).
(b) 6.5 % × €5,000 = **€325**. This is an illustration of the reported gap, not a forecast for you. Costs in the 1990s were much higher than today.

</details>

### Q5
Overconfidence (calculation). In "Boys Will Be Boys", trading reduced net returns by 2.65 percentage points a year for men and 1.72 for women, and men traded 45 % more. How much larger was the annual cost for men, in percentage points?

<details><summary>Answer</summary>

2.65 − 1.72 = **0.93 percentage points** a year ([PA-05](04_resources_catalog.md#pa-05)). The authors read the extra trading as overconfidence.

</details>

### Q6
Barber and Odean (2008) find that individual investors are net buyers of attention-grabbing stocks. Which of these is **not** one of the attention triggers they study?

- A) Being in the news
- B) Unusually high trading volume
- C) Extreme one-day returns
- D) A low price-to-earnings ratio

<details><summary>Answer</summary>

**D.** The study's attention triggers are news, unusually high volume and extreme one-day returns ([PA-23](04_resources_catalog.md#pa-23)). It is a single study, so treat it as a documented pattern.

</details>

### Q7
Losing streak (calculation). A system wins 45 % of its trades, and trades are independent. What is the probability that the next five trades are all losses? What is it at S1's backtest win rate of 49.5 %?

<details><summary>Answer</summary>

0.55^5 ≈ **0.050 (5.0 %)**. At a 49.5 % win rate: 0.505^5 ≈ **0.033 (3.3 %)**. Over a long series of trades, a run like this somewhere along the way is much more likely than for one particular set of five. The `ex04` snippet in Lesson 54 estimates how likely.

</details>

### Q8
Kill-switch (calculation). Each full loss costs 0.75 % of current equity. About how many full −1R losses in a row reach the −10 % kill-switch? Why might it take fewer in practice?

<details><summary>Answer</summary>

0.9925^n = 0.90 gives n = ln 0.90 ÷ ln 0.9925 ≈ **14** losses (0.9925^14 ≈ 0.900). It can take fewer because gaps through stops make some losses bigger than 1R, and fees and slippage add a little to each loss.

</details>

### Q9
From the FICTIONAL sample journal: T08 broke a rule (sold early) and made +0.70R. T07 followed its stop and lost −1.12R. Which trade is better on process?

- A) T08, because it made money
- B) T07, because it followed the plan; its loss is the planned cost
- C) Both are equal, because neither was large
- D) Neither can be judged without P&L in euros

<details><summary>Answer</summary>

**B.** Judge on process. A rule-breaking win is the most dangerous kind of trade, because it teaches you that breaking rules pays. Kahneman's "risk policies" idea and Lo's slides on emotion in decisions support deciding by a standing policy ([BK-11](04_resources_catalog.md#bk-11); [CO-02](04_resources_catalog.md#co-02)).

</details>

### Q10
`ex10` on the FICTIONAL sample reports a median hold of 30.5 days for winners (n=4) and 7 days for losers (n=5). The longest loser, T05, was held 32 days and closed at −1.85R. What is the right reading for an S1 trader?

- A) Short losers prove the trader has skill
- B) Short losers are what S1's stops produce by design; the exception (T05, an ignored stop) is the real finding, and n is too small for general conclusions
- C) The trader shows a strong disposition effect overall
- D) The stops are too tight and should be widened

<details><summary>Answer</summary>

**B.** S1's GTC stops are meant to cut losers early, so short losers say nothing about skill. T05 is the one loser held long, and its −1.85R against a planned −1R is the cost of ignoring the stop. This is the "holding losers" half of the disposition effect ([PA-22](04_resources_catalog.md#pa-22)). With 9 closed trades, treat the result as a prompt for a countermeasure, not a diagnosis. D would change the strategy without a test.

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Quiz 9 — Portfolio-level thinking

Covers Lessons 57–62. About 20 minutes, closed-book. Calculators are allowed.

### Q1
Five equal-weighted S1 positions each have 30 % annual volatility. Their average pairwise correlation is 0.5. Roughly what is the portfolio's annual volatility?

a) 13.4 %  b) 18.0 %  c) 23.2 %  d) 30.0 %

<details><summary>Answer</summary>

**c) ≈ 23.2 %.** Variance = σ² × (1/N + (1 − 1/N) × ρ) = 0.09 × (0.2 + 0.8 × 0.5) = 0.054, and √0.054 ≈ 0.232. Answer a) is the uncorrelated case (ρ = 0), and d) is the perfectly correlated case. The formula follows from the portfolio-variance formula in [BK-17](04_resources_catalog.md#bk-17) §15.2 (Lesson 57).

</details>

### Q2
Suppose `ex11` Part B prints an average pairwise correlation of 0.62 over 60 days and 0.38 over 1 year. Which reading is best?

a) Your recent diversification is weaker than the longer history suggests.
b) The 1-year figure must be a bug.
c) Correlation will soon fall back to 0.38.
d) You now hold five independent bets.

<details><summary>Answer</summary>

**a).** Correlation estimates are not stable and can shift in stressed markets ([CO-01](04_resources_catalog.md#co-01) Lec 7, slides 36–37). Sixty daily returns is a small sample, and nothing here predicts where correlation will go next, so c) is wrong. Higher correlation means *fewer* independent bets, so d) is wrong (Lesson 57).

</details>

### Q3
The open positions in the sample journal have planned risks of $44, $40 and $42 on the $5,000 notional. (a) What is the portfolio heat? (b) Can you add two new S1 trades with exactly $37.50 planned risk each?

<details><summary>Answer</summary>

(a) $126 / $5,000 = **2.52 %**.
(b) **No, only one.** One more trade gives $163.50 = 3.27 %. Two more give $201 = 4.02 %, which is above the 4 % heat cap, even though five positions would still be within the 5-position limit (Lesson 58).

</details>

### Q4
You hold 20 shares bought at $50 ($1,000, the full 20 % cap), with a stop that risks $37.50. After bad news the stock opens at $37.50, far below the stop, and your stop fills there. How much do you lose, in dollars, in % of equity, and in R?

<details><summary>Answer</summary>

Loss = (50 − 37.50) × 20 = **$250**. That is **5 % of $5,000** and 250 / 37.50 ≈ **6.7 R**. A triggered stop becomes a market order, and its fill can differ a lot from the stop price ([OF-02](04_resources_catalog.md#of-02)). The 0.75 % rule assumes a normal fill. The 20 % cap is what limits the damage from a gap (Lesson 58).

</details>

### Q5
SPY closes below its 200-day average while you hold four S1 positions. What does S1 do?

a) It sells all four at the next open.
b) It makes no new entries. The open positions stay under their stops and the other exit rules.
c) It tightens every stop to 1 × ATR.
d) It switches to short selling.

<details><summary>Answer</summary>

**b).** The rule reads "Regime: new entries only if SPY close > SMA200." Exits come only from the stop, the top-10 rule at a rebalance, the 30-trading-day limit and the earnings rule. S1 is long-only, so d) is never an option (Lesson 59).

</details>

### Q6
According to Daniel and Moskowitz, when did momentum crashes tend to happen?

a) In calm, rising markets.
b) In "panic" states: after market declines, while volatility is high, and as the market rebounds.
c) Only during earnings season.
d) At random, with no pattern.

<details><summary>Answer</summary>

**b).** One example: from March to May 2009, past losers rose 163 % while past winners rose 8 % ([PA-14](04_resources_catalog.md#pa-14)). Their results are for a long-short decile portfolio. For long-only S1, the transferable lesson is timing risk after big falls (Lesson 59).

</details>

### Q7
Your peak paper equity is $5,400 and today's equity is $4,890. (a) What is the drawdown? (b) Has the kill-switch triggered? (c) At what equity would it trigger?

<details><summary>Answer</summary>

(a) 4,890 / 5,400 − 1 ≈ **−9.4 %**.
(b) **No.** The trigger is −10 % from peak.
(c) 5,400 × 0.90 = **$4,860**. At or below that close: no new entries, then a written review (Lesson 60).

</details>

### Q8
What percentage gain is needed to recover from (a) a −10 % drawdown and (b) a −20 % drawdown?

<details><summary>Answer</summary>

Gain needed = 1 / (1 − d) − 1.
(a) 1 / 0.9 − 1 ≈ **+11.1 %**.
(b) 1 / 0.8 − 1 = **+25 %**.
Recovery gets harder faster than the drawdown grows. This is one reason the micro-live plan pauses at −10 % and stops for a full review at −20 % (Lesson 60).

</details>

### Q9
What is the main limitation of the historical-simulation stress test in `ex11` Part D?

a) It can only replay stress that has already happened, on a universe of today's survivors.
b) It uses too much data.
c) It ignores SPY.
d) It predicts the next crisis too precisely.

<details><summary>Answer</summary>

**a).** Historical simulation replays past price changes ([CO-01](04_resources_catalog.md#co-01) Lec 7, slides 63–66). The 40-name universe is survivorship-biased ([TL-21](04_resources_catalog.md#tl-21)). Stocks without 252 bars of history were not eligible, stops are checked on closes, and the earnings rule is not simulated. It predicts nothing (Lesson 61).

</details>

### Q10
The sample journal's closed trades by exit reason are:
- stop: −1.108, −1.091, −1.115, −1.160
- time: +1.655, +1.000
- rank: +1.156
- manual: −1.850, +0.698

Compute the total R for each exit reason and overall. What stands out?

<details><summary>Answer</summary>

stop **−4.474 R**; time **+2.655 R**; rank **+1.156 R**; manual **−1.152 R**; total **−1.815 R ≈ −1.82 R** over 9 trades.

Both manual exits were rule breaches. T05 ignored its stop and lost 1.85 R instead of about 1 R, and T08 took profit early. Nine trades say nothing about S1's edge. They do show where the process cost money (Lesson 61).

</details>

### What I still don't understand

Write 1–3 points that are still unclear after this quiz. For each one, note the lesson to revisit and one source from its Read line. Check them again in the next light-review lesson.

## Final exam

**Pass mark: 24/30 (80 %).** This is the go-live default ("final exam ≥ 24/30"). There are 30 questions, three for each learning outcome LO1–LO10. Allow about 45 minutes, work closed-book, and use a calculator. Mark it with the answer key afterwards. For every question you miss, write down the LO and the lesson to revisit. A score below 24 adds study items to your "not yet" plan. It does not end the course.

### Q1 (LO1)
You hold a stock at $100. You have a sell stop at $95, and on another account a sell stop-limit with a $95 stop and a $94 limit. Overnight news makes the stock open at $88. What most likely happens to each order?

a) Both fill at $95.
b) The stop becomes a market order and fills near $88; the stop-limit becomes a limit order at $94 and stays unfilled.
c) Both stay unfilled.
d) The stop fills at $94; the stop-limit fills at $95.

<details><summary>Answer</summary>

**b).** A stop becomes a market order once the trigger is reached, and the fill can differ a lot from the stop price. A stop-limit becomes a limit order, which may never execute if the price moves past the limit ([OF-02](04_resources_catalog.md#of-02); [OF-01](04_resources_catalog.md#of-01)).

</details>

### Q2 (LO1)
(a) You sell a US stock on Tuesday. When does the trade settle? (b) When does the EU switch to T+1?

<details><summary>Answer</summary>

(a) **Wednesday.** US settlement has been T+1 since 28 May 2024 ([OF-07](04_resources_catalog.md#of-07); [OF-08](04_resources_catalog.md#of-08)).
(b) **11 October 2027.** Until then EU trades settle T+2 ([OF-22](04_resources_catalog.md#of-22)).

</details>

### Q3 (LO1)
A stock quotes bid $99.90 / ask $100.10. You buy 20 shares with a market order and immediately sell them with a market order. Commission is $1 per order, and both fills happen at the quoted prices. What is the total cost of the round trip, in dollars and in R at $37.50 risk?

<details><summary>Answer</summary>

Spread: 20 × $0.20 = $4. Commissions: $2. Total **$6.00 ≈ 0.16 R**. A market order executes promptly, but its price is not guaranteed, so real fills can be worse than this ([OF-01](04_resources_catalog.md#of-01); [OF-02](04_resources_catalog.md#of-02)).

</details>

### Q4 (LO2)
A price goes 100 → 110 → 99. Give the two simple returns, the total simple return, and the sum of the two log returns.

<details><summary>Answer</summary>

Simple returns: **+10 %** and **−10 %**. Total simple return: 99 / 100 − 1 = **−1 %**. Adding the simple returns (0 %) is wrong. Log returns: ln(1.1) + ln(0.9) ≈ 0.0953 − 0.1054 = **−0.0101**, which equals ln(0.99). Log returns add up over time; simple returns compound (Lesson 8).

</details>

### Q5 (LO2)
A rule wins 45 % of the time at +1.8 R and loses −1 R otherwise. (a) What is the expectancy? (b) The standard deviation per trade is about 1.39 R. What is the standard error of the average after 10 trades, and what does that imply?

<details><summary>Answer</summary>

(a) 0.45 × 1.8 − 0.55 × 1 = **+0.26 R** (the `ex04` model).
(b) 1.39 / √10 ≈ **0.44 R**. A 10-trade average could easily land anywhere from below zero to above +1 R. A small sample cannot tell you the true expectancy (Lesson 12).

</details>

### Q6 (LO2)
Equity goes 5,000 → 5,600 → 4,900 → 5,300. (a) What is the maximum drawdown? (b) What gain would the trough need to regain the peak?

<details><summary>Answer</summary>

(a) 4,900 / 5,600 − 1 = **−12.5 %**.
(b) 5,600 / 4,900 − 1 ≈ **+14.3 %** (Lessons 13, 60).

</details>

### Q7 (LO3)
Equity is $5,000, risk per trade 0.75 %, entry $80, stop $74. Using S1's sizing rule, min(0.75% equity / stop distance, 20% equity / price) in whole shares, how many shares do you buy, and what is the actual risk?

<details><summary>Answer</summary>

Risk budget $37.50 / $6 = 6.25 → 6 shares. The cap is $1,000 / $80 = 12.5 → 12 shares. The minimum is **6 shares**, and the actual risk is 6 × $6 = **$36** (Lesson 16).

</details>

### Q8 (LO3)
Entry $200, ATR(20) = $6. S1 puts the initial stop 2.5 × ATR below entry. With $5,000 equity and 0.75 % risk, what are the stop price and the share count?

<details><summary>Answer</summary>

The stop distance is 2.5 × 6 = $15, so the stop is **$185**. Risk sizing gives $37.50 / $15 = 2.5 → 2 shares; the cap gives $1,000 / $200 = 5 shares. Buy **2 shares**, which risk $30 (Lesson 16).

</details>

### Q9 (LO3)
For win probability p = 0.55 and payoff b = 1, what is the full Kelly fraction, what is half Kelly, and why do traders use a fraction of Kelly?

<details><summary>Answer</summary>

f* = p − (1 − p) / b = 0.55 − 0.45 = **0.10**, so half Kelly = **0.05** (`ex03` self-check). Fractional Kelly is used because p and b are only estimates. Over-betting beyond Kelly lowers growth, and full Kelly brings very deep drawdowns (Lesson 17; `kelly-growth-curve.png`).

</details>

### Q10 (LO4)
Which statement about S1 is correct?

a) S1 is pure time-series momentum on each stock.
b) S1 ranks stocks against each other on their 126-day return (cross-sectional momentum) and uses a time-series trend filter on the market (SPY > SMA200).
c) S1 is a short-term reversal strategy.
d) S1 is a post-earnings-drift strategy.

<details><summary>Answer</summary>

**b).** Both kinds of momentum are documented: cross-sectionally, past winners kept outperforming over 3- to 12-month horizons ([PA-06](04_resources_catalog.md#pa-06)); in time series, returns persisted for 1–12 months in all 58 futures and forwards studied ([PA-07](04_resources_catalog.md#pa-07)). Lessons 22–23.

</details>

### Q11 (LO4)
Short-horizon studies found that one week's winners and losers tend to reverse sharply the following week. What is one plausible reason S1's ranking skips the most recent 5 days?

<details><summary>Answer</summary>

So that the ranking is less driven by last week's move, which these studies found tends to reverse ([PA-10](04_resources_catalog.md#pa-10); [PA-09](04_resources_catalog.md#pa-09)). It is a design rationale, not a proven benefit for S1. Test it like any other parameter (Lesson 24).

</details>

### Q12 (LO4)
McLean and Pontiff studied 97 published return predictors. What happened to their returns?

a) They rose after publication.
b) They were about 26 % lower out-of-sample and about 58 % lower after publication.
c) They were unchanged.
d) They all turned negative.

<details><summary>Answer</summary>

**b)** ([PA-20](04_resources_catalog.md#pa-20)). Predictors with higher in-sample returns decayed more. Edges can shrink once they are known and traded (Lesson 26).

</details>

### Q13 (LO5)
In `backtest.py`, S1 computes signals on the close of day t and fills at the open of day t+1. What does this protect against, and how does `ex05` Part E test for it?

<details><summary>Answer</summary>

It protects against **look-ahead bias**: trading on a close price that you could not have acted on at that moment. `ex05` Part E cuts off all data after a date D and checks that the signals before D do not change. If the future changed the past, the signals would be using information from the future (Lessons 30, 44).

</details>

### Q14 (LO5)
`data/universe.csv` lists 40 of today's large caps. In which direction is a 2005–2026 backtest on it most likely biased?

a) Too pessimistic.
b) Too optimistic: past underperformers that dropped out are missing (survivorship bias).
c) Not biased, because the data are adjusted.
d) The bias cannot have a direction.

<details><summary>Answer</summary>

**b).** Backtesting today's constituents "most likely" beats the index, because the losers were removed and the winners added ([TL-21](04_resources_catalog.md#tl-21)). A survivor-only sample can even make performance look predictable ([TL-30](04_resources_catalog.md#tl-30)). Lesson 30.

</details>

### Q15 (LO5)
The backtest charges $1 per order and 10 bps slippage on every fill. You buy 10 shares when the next open is $100 and sell 10 shares when a later open is $110. Compute the cash paid, the cash received and the net P&L.

<details><summary>Answer</summary>

Buy fill: $100 × 1.001 = $100.10, so you pay $1,001 + $1 = **$1,002.00**.
Sell fill: $110 × 0.999 = $109.89, so you receive $1,098.90 − $1 = **$1,097.90**.
Net P&L: **$95.90**, compared with $100 without costs (Lesson 31).

</details>

### Q16 (LO6)
After 12 trials, `ex08` reports a deflated Sharpe ratio of 0.87 for S1. What is the correct conclusion?

a) The strategy is proven at 95 % confidence.
b) The result is not convincing at the 95 % level, and trying more variants would lower the DSR further.
c) The DSR does not matter if the Sharpe ratio is positive.
d) The DSR proves the strategy has no edge.

<details><summary>Answer</summary>

**b).** The DSR is a probability that corrects for selection across trials and for non-normal returns. Below about 0.95 the result is not convincing ([PA-16](04_resources_catalog.md#pa-16)). It does not prove zero edge either, so d) is wrong. `ex08` asserts that the DSR falls as the number of trials rises (Lesson 39).

</details>

### Q17 (LO6)
After reviewing hundreds of published factors, Harvey, Liu and Zhu argued that a new factor should clear which t-statistic hurdle, instead of the usual 2.0?

a) 1.0  b) 2.0  c) 3.0  d) 10.0

<details><summary>Answer</summary>

**c) 3.0** ([PA-15](04_resources_catalog.md#pa-15)). With many tests, a t of 2 is too easy to reach by luck (Lesson 38).

</details>

### Q18 (LO6)
In the PBO paper's random-walk example, 8,800 parameter combinations were optimised on pure noise. The best combination showed an in-sample Sharpe ratio of 1.27. What happened out of sample, and what is the lesson?

<details><summary>Answer</summary>

About **53 % of out-of-sample Sharpe ratios were negative**, and the probability of backtest overfitting was about **55 %** ([PA-17](04_resources_catalog.md#pa-17)). The lesson: searching many variants produces an impressive in-sample winner even when no edge exists. `ex08` Part H reproduces this with 100 noise series (Lesson 39).

</details>

### Q19 (LO7)
A journal has 12 trades, 10 of which followed the rules. (a) What is the adherence? (b) Does it meet the go-live default? (c) How many more trades in a row would you need to follow perfectly to reach 90 %?

<details><summary>Answer</summary>

(a) 10 / 12 = **83.3 %** (the sample journal's value).
(b) **No.** The default is ≥ 90 %.
(c) Solve (10 + x) / (12 + x) ≥ 0.9 → x ≥ 8, so **8 more trades** (18 / 20 = 90 %). Lessons 47–48.

</details>

### Q20 (LO7)
Name three reasons why Alpaca paper results can differ from both the backtest and live trading.

<details><summary>Answer</summary>

Any three of:
- paper fills ignore market impact, slippage from latency, queue position, regulatory fees and dividends;
- orders are partially filled at random 10 % of the time;
- order size is not checked against quoted size;
- paper-only accounts get IEX data only ([PF-01](04_resources_catalog.md#pf-01); [PF-04](04_resources_catalog.md#pf-04)).

Also: the backtest uses dividend-adjusted prices ([TL-02](04_resources_catalog.md#tl-02)), while the paper account pays no dividends (Lessons 47, 64).

</details>

### Q21 (LO7)
You count S1's 30-trading-day limit for a position filled on Thu 10 Dec 2026. Which NYSE closures must you skip?

a) 24 Dec 2026, 31 Dec 2026, 18 Jan 2027
b) 25 Dec 2026, 01 Jan 2027, 18 Jan 2027
c) 26 Nov 2026, 25 Dec 2026
d) None

<details><summary>Answer</summary>

**b).** Christmas Day, New Year's Day and Martin Luther King, Jr. Day are full closures ([OF-09](04_resources_catalog.md#of-09); [OF-10](04_resources_catalog.md#of-10); [OF-11](04_resources_catalog.md#of-11)). The early close on 24 Dec still counts as a trading day, and there is no early close on 31 Dec. The exit signal comes at the close of Tue 26 Jan 2027, with the fill at the open of Wed 27 Jan 2027 (Lessons 45, 70).

</details>

### Q22 (LO8)
Odean found investors realised gains more readily than losses (PGR 0.148 vs PLR 0.098). In the sample journal, winners' median hold is 30.5 days and losers' is 7 days. Does the sample show the disposition effect?

<details><summary>Answer</summary>

**No, it shows the opposite pattern.** The disposition effect means selling winners too soon and holding losers too long ([PA-22](04_resources_catalog.md#pa-22)). The sample holds winners longer and cuts losers quickly, which is what stops and time exits enforce. The one stop breach (T05) is the disposition pattern in a single trade (Lessons 51, 55).

</details>

### Q23 (LO8)
Barber and Odean found that men traded 45 % more than women, and that trading cut men's net returns by 2.65 percentage points a year (women's by 1.72). Which S1 feature most directly limits this kind of over-trading?

a) The fixed 20-trading-day rebalance schedule, with entries only from the ranked list.
b) The ATR stop.
c) The SPY data feed.
d) The journal's emotion columns.

<details><summary>Answer</summary>

**a).** The schedule fixes *when* you may trade ([PA-05](04_resources_catalog.md#pa-05)). The emotion columns (d) help you detect over-trading, but they do not prevent it (Lesson 52).

</details>

### Q24 (LO8)
Individual investors were found to be net buyers of attention-grabbing stocks: stocks in the news, with unusual volume, or with extreme one-day moves. Name one item on your pre-trade checklist that counters this.

<details><summary>Answer</summary>

For example: "Is this name on today's ranked top-5 list from `ex05`, and is today a rebalance day?" Any check that allows only rule-generated entries works ([PA-23](04_resources_catalog.md#pa-23)). Lessons 44, 53.

</details>

### Q25 (LO9)
In Barber and Odean's study of 66,465 US households (1991–1996), how did the most active fifth do?

a) 17.9 % a year, matching the market.
b) 11.4 % a year, against the market's 17.9 %.
c) 25 % a year.
d) A loss every year.

<details><summary>Answer</summary>

**b)** ([PA-01](04_resources_catalog.md#pa-01)). Before costs, frequent traders did about as well as infrequent ones. Costs made the difference (Lessons 5, 68).

</details>

### Q26 (LO9)
Among Brazilians who day-traded equity futures for at least 300 days, what share lost money, and what share earned more than a bank teller?

a) 50 % lost; 20 % beat a teller.
b) 97 % lost; 0.4 % beat a teller.
c) 75 % lost; 10 % beat a teller.
d) 10 % lost; 50 % beat a teller.

<details><summary>Answer</summary>

**b)** ([PA-03](04_resources_catalog.md#pa-03)). In stocks, 127 of 98,378 starters averaged more than R$100 a day for more than 300 days ([PA-04](04_resources_catalog.md#pa-04)). Lessons 5, 68.

</details>

### Q27 (LO9)
ESMA's standard CFD warning said 74–89 % of retail CFD accounts lose money. S1 uses no CFDs. What, honestly, does this evidence imply for you?

<details><summary>Answer</summary>

It shows that most retail traders using leveraged products lost money ([OF-15](04_resources_catalog.md#of-15); [OF-16](04_resources_catalog.md#of-16)). Trading differently (no leverage, multi-week holds) is **not** evidence that your odds are better. It only means the direct evidence about your style is thin. The honest working assumption is an edge near zero after costs until a long record shows otherwise, and not trading real money remains a valid choice ([11_base_rates_and_risks.md](11_base_rates_and_risks.md)). Lesson 68.

</details>

### Q28 (LO10)
Why can a German retail client usually not buy SPY directly, and what role does SPY play in this plan?

<details><summary>Answer</summary>

Under PRIIPs, a key information document must exist and be provided before the sale ([OF-19](04_resources_catalog.md#of-19) Art. 5(1), Art. 13(1)). US ETF issuers typically publish none, so brokers block EEA retail clients ([OF-20](04_resources_catalog.md#of-20); [OF-21](04_resources_catalog.md#of-21)). Directly held shares are not PRIIPs (Recital 7). In this plan, **SPY is only a data series for the regime filter**. You never buy it (Lesson 65).

</details>

### Q29 (LO10)
German tax module (awareness only). In one year you have share gains of €1,800, share losses of €400 and interest of €50. Your full €1,000 allowance is unused, and you pay no church tax. How much tax is due?

<details><summary>Answer</summary>

Share losses offset share gains: €1,800 − €400 = €1,400 ([OF-23](04_resources_catalog.md#of-23) § 20 Abs. 6). Add the interest: €1,450. Subtract the Sparer-Pauschbetrag: €450 taxable ([OF-30](04_resources_catalog.md#of-30)). Tax: 25 % = €112.50 ([OF-24](04_resources_catalog.md#of-24)), plus Solidaritätszuschlag at 5.5 % = €6.19 ([OF-26](04_resources_catalog.md#of-26)), for a total of **€118.69** (26.375 % × €450). This is not tax advice (Lesson 66).

</details>

### Q30 (LO10)
On Lesson 70 you have 6 closed paper trades, 100 % adherence and an exam score of 27/30. (a) What does the go-live checklist return, and why? (b) If you later reach `go (micro-size)`, state the micro-live parameters, including the risk per trade in euros.

<details><summary>Answer</summary>

(a) **"not yet — continue paper trading S1 until 20 closed trades"**, because the ≥ 20 closed-trade item fails. One failed item means "not yet" ([10_go_live_checklist.md](10_go_live_checklist.md)).
(b) 25 % of intended capital (**€1,250**), risk **0.5 % per trade = €6.25**, **max 3 positions**. Scale to 50 % only after 20 live trades with adherence ≥ 90 % and drawdown < 10 %. Pause at −10 % from peak; stop and do a full review at −20 %. At this size, fixed fees of about 0.3–0.6 R per round trip can exceed the historical edge (Lessons 67–68).

</details>

### What I still don't understand

Write 1–3 points that are still unclear after the final exam. For each one, note the lesson to revisit and one source from its Read line. Use them for the decision memo in Lesson 70.
