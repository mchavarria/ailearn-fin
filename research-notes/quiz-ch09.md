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
