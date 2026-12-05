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
