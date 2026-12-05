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
