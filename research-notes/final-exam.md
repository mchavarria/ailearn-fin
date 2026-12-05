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
