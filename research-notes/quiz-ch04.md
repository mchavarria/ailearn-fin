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
