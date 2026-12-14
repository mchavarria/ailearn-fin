# Chapter 6 — Validation & overfitting

## Overview
A backtest can look good by luck, especially once you have tried several variants and kept the best. This chapter gives you the standard tools for telling evidence from noise: an in-sample/out-of-sample split, walk-forward testing, parameter sensitivity, corrections for multiple testing (the deflated Sharpe ratio and the probability of backtest overfitting), Monte Carlo resampling of trades, and splitting results by market regime. All of them run in [`ex08`](../exercises/ex08_validation.py). The chapter ends with a one-page verdict on S1: evidence, weak evidence or noise. Paper trading of S1 continues over the Christmas week. The market closes early on Thu 24 Dec and is closed on Fri 25 Dec. The next rebalance signal is on Fri 08 Jan 2027 ([`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md)).

**Learning objectives:** LO6 — recognise overfitting and data snooping, and say clearly whether a result is evidence or noise; LO5 — stress-test a backtest with out-of-sample, walk-forward, sensitivity and Monte Carlo methods; LO2 — explain why sample size and the number of trials change how far a Sharpe ratio can be trusted; LO7 — keep the paper-trading routine through holiday sessions.

**Milestone:** `ex08` passes its self-check in synthetic and real mode. You have written a one-page "Evidence or noise?" verdict on S1 with an honest count of trials. Quiz 6 is done.

**Difficulty:** Intermediate to Advanced

**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L36 In-sample / out-of-sample and walk-forward | 80 | 0 |
| L37 Parameter sensitivity | 90 | 0 |
| L38 Multiple testing and data snooping | 90 | 53 |
| L39 Backtest overfitting, PBO and the deflated Sharpe ratio | 90 | 0 |
| L40 Monte Carlo on trades; regimes | 90 | 0 |
| L41 Project 4: evidence or noise? + Quiz 6 | 165 | 0 |
| L42 Light review | 30 | 0 |
| **Total** | **635** | **53** |

### Paper-trading calendar for this chapter
| Date | Market (NYSE) | S1 task |
|---|---|---|
| Wed 23 Dec 2026 | Normal session | Daily check |
| Thu 24 Dec 2026 | Early close at 1:00 p.m. ET ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)) | Daily check after the early close |
| Fri 25 Dec 2026 | Closed ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)) | Not a trading day; update day counters |
| Sat 26 – Sun 27 Dec 2026 | Closed (weekend) | Weekly review; plan the 08 Jan rebalance |
| Mon 28 – Tue 29 Dec 2026 | Normal sessions | Daily check |
| Thu 31 Dec 2026 | Normal session; no early close ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)) | Daily check |
| Fri 01 Jan 2027 | Closed ([OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11)) | Not a trading day |

## Lesson 36 — In-sample / out-of-sample and walk-forward
**Objective:** Split data so that the rule is chosen on one part and judged on another, and run a walk-forward test of S1's parameter choice.

**Learning outcomes:** LO5, LO6

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 25 min):** [TL-23](../04_resources_catalog.md#tl-23) *Walk Forward Optimization*, QuantConnect docs — "Introduction", "Benefits", "Optimization Frequency" (≈ 15 min) — https://www.quantconnect.com/docs/v2/writing-algorithms/optimization/walk-forward-optimization — free; [TL-21](../04_resources_catalog.md#tl-21) *Research Guide*, QuantConnect docs — "Overfitting" (≈ 10 min) — https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/research-guide — free

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex08`](../exercises/ex08_validation.py) Part A — Load data and define the parameter grid; Part B — In-sample / out-of-sample split; Part D — Walk-forward: pick on 3 years, trade the next year, roll forward. Run `uv run python ex08_validation.py --synthetic`, then in real mode. Write down the best in-sample set, its in-sample and out-of-sample Sharpe, the same two numbers for the default (126, 5), and the walk-forward Sharpe. Then answer the question in Part B. Expected output: `output/ex08_validation.json` and the printed walk-forward table. Self-check: the script prints `SELF-CHECK PASSED: ex08`.

**Trading practice (≈ 15 min):** Do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): closes against stops, GTC stops active, fills logged, equity and peak updated (kill-switch at −10 %). Reminder: tomorrow, Thu 24 Dec, the market closes early at 1:00 p.m. ET, which is 19:00 in Germany ([OF-09](../04_resources_catalog.md#of-09)).

**Journal prompt (≈ 5 min):** If S1's out-of-sample result had been bad, what would I have been tempted to do, and why would that be a mistake?

**Total time:** 80 min   **Sources verified on:** 2026-11-18

**Suggested date:** Wed 23 Dec 2026

### Notes
**Why split the data.** If you tune a rule and judge it on the same data, it will always look better than it is. The fix is to hold data back. [`config.py`](../exercises/finlearn/config.py) ends the in-sample period on 31 Dec 2016 (`IS_END`). Everything from 2017 to the latest data is out-of-sample. The discipline is simple. Choose using in-sample data only, then look at the out-of-sample result once. If you change the rule because of what you saw, the out-of-sample period has become in-sample, and only new data can test the rule again. For you, that new data is the paper-trading period.

QuantConnect's research guide warns that factors chosen as "best" in-sample "almost always" do worse out of sample. Its suggested defences are walk-forward optimisation, live paper trading and tests on other markets ([TL-21](../04_resources_catalog.md#tl-21)). Sullivan, Timmermann and White give a historical case. The best of 7,846 technical rules still beat its benchmark in the 1897–1986 sample after correcting for the search. In 1987–1996, though, the probability that it did not beat the benchmark rose to "nearly 12 percent", above the usual 5 % cut-off ([PA-18](../04_resources_catalog.md#pa-18)).

**Walk-forward.** One split uses the data once. Walk-forward repeats the idea: re-fit the parameters on a trailing window, trade them over the next stretch, then roll forward ([TL-23](../04_resources_catalog.md#tl-23)). How often you re-fit is a trade-off. Re-fitting more often tracks recent conditions better; re-fitting less often lowers the risk of fitting noise ([TL-23](../04_resources_catalog.md#tl-23)). The stitched result is an out-of-sample record of the whole procedure (pick, then trade), not of one parameter set.

**What `ex08` does.** Part A defines 12 S1 variants: lookback {63, 126, 189, 252} days × top_n {3, 5, 8}. Part B picks the variant with the best in-sample Sharpe and shows its out-of-sample Sharpe next to the default (126, 5). Part D trains on three calendar years, picks the best of the 12, trades it the following year, and rolls forward. With data from 2005, the first test year is 2009.

**Reference real-data run** (course author, 2026-11-18, data to 2026-11-17; an illustration, not a forecast). The best in-sample set was lookback 189 / top_n 5, and the walk-forward Sharpe was 0.50. The Chapter 5 caveats still apply: survivorship-biased universe, free adjusted data, no earnings rule, stops checked on closes. A walk-forward result that holds up is a mild good sign, not proof. All 12 variants share the same biased universe and the same idea.

Your paper S1 rules stay exactly as written. Validation is for judging evidence, not for re-tuning a strategy halfway through its paper test.

### Optional deep dive
[PA-18](../04_resources_catalog.md#pa-18) Sullivan, Timmermann & White, working paper §V "Out-of-Sample Results" and §VI "Conclusion" (free LSE PDF). [BK-09](../04_resources_catalog.md#bk-09) López de Prado, *Advances in Financial Machine Learning*, Ch.12 §12.1–12.3, including "Pitfalls of the Walk-Forward Method" (pp. 161–163); paid, library.

## Lesson 37 — Parameter sensitivity
**Objective:** Judge whether a result depends on one lucky parameter value, and explain what the probability of backtest overfitting measures.

**Learning outcomes:** LO6, LO5

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [PA-17](../04_resources_catalog.md#pa-17) *The Probability of Backtest Overfitting*, Bailey, Borwein, López de Prado & Zhu, *Journal of Computational Finance* 20(4), 2017 — §1 Introduction (≈ 15 min) and §6 "A practical application" (≈ 20 min) — https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf (also https://escholarship.org/uc/item/4w1110bb) — free

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex08`](../exercises/ex08_validation.py) Part C — Parameter sensitivity heatmap (in-sample Sharpe). Open `output/ex08_sensitivity.png` and the printed table. Count how many of the 12 cells come within 0.1 of the best Sharpe. Compare the top_n = 5 and top_n = 8 columns and explain any similarity, using the comment in Part A. Expected output: `output/ex08_sensitivity.png`. Self-check: you can name the best cell and its four neighbours, and you can explain why top_n = 8 can hold at most 5 positions (4 % heat ÷ 0.75 % risk = 5.33).

**Trading practice (≈ 15 min):** The market closes early today at 1:00 p.m. ET ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)). After that close, do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Stops can still trigger in a short session, so check closes against stops, log fills, and update equity and its peak.

**Journal prompt (≈ 5 min):** Did the heatmap show a plateau or a spike? What would I conclude in each case?

**Total time:** 90 min   **Sources verified on:** 2026-11-18

**Suggested date:** Thu 24 Dec 2026

### Notes
A rule whose result depends on one exact parameter value is fragile. Suppose a 126-day lookback works but 110 and 140 do not. Then the "edge" is probably noise that happened to line up with 126. Sensitivity analysis asks how the results change when you move each parameter a little.

**Reading the heatmap.** `ex08` Part C draws the in-sample Sharpe for all 12 cells (lookback × top_n). Read it like a contour map. A broad plateau of similar values is reassuring. One bright cell surrounded by poor ones is a warning. Two points come straight from the script:
- top_n = 8 behaves almost like top_n = 5. With 0.75 % risk per trade, the 4 % heat cap allows at most five positions. Spotting interactions like this is part of validation.
- In the reference real run, the best cell (189 / 5) sits next to the default (126 / 5). Do not switch S1 to 189. Picking the winner of a grid is exactly the selection that Lessons 38 and 39 correct for.

**What the PBO paper shows.** Bailey, Borwein, López de Prado and Zhu tried 8,800 parameter combinations on 1,000 daily prices from a random walk, data that contain no edge at all. The best combination showed an in-sample Sharpe of 1.27. Yet about 53 % of the out-of-sample Sharpe ratios were negative, and the estimated probability of backtest overfitting (PBO) was about 55 % ([PA-17](../04_resources_catalog.md#pa-17)). PBO measures how often the strategy that is best in-sample ends up below the median out of sample ([PA-16](../04_resources_catalog.md#pa-16)). The authors estimate it by splitting the history into many in-sample/out-of-sample combinations, and they suggest rejecting a model when PBO is above 0.05 ([PA-17](../04_resources_catalog.md#pa-17)). `ex08` does not compute PBO. It uses the deflated Sharpe ratio (Lesson 39) for the same purpose.

**How to read sensitivity honestly:**
1. Look at the whole grid before you look at the best cell.
2. Ask whether the neighbours of your chosen value give similar results.
3. Count the cells. Every cell is a trial, and Lesson 38 shows why the count matters.
4. Remember that the grid varies only two parameters. The ATR multiple (2.5), the rebalance spacing (20 days), the skip (5 days) and the exit rank (top 10) were all fixed by the course. The real space of choices was much larger than 12.

A smooth plateau does not prove an edge. It only removes one reason for doubt. A spike, though, is a strong reason to distrust the best number.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.3 "Data-Snooping Bias" (pp. 59–72); paid, library.

## Lesson 38 — Multiple testing and data snooping
**Objective:** Explain why searching through many variants produces false discoveries, and make an honest count of the trials behind S1.

**Learning outcomes:** LO6, LO2

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [PA-15](../04_resources_catalog.md#pa-15) *… and the Cross-Section of Expected Returns*, Harvey, Liu & Zhu, *Review of Financial Studies* 29(1), 2016 — Abstract, Introduction (pp. 5–7) and §1 "The Search Process" (≈ 35 min) — https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.pdf — free (author site)

**Watch / Listen (optional, ≈ 53 min):** [AV-04](../04_resources_catalog.md#av-04) *2017 AFA Presidential Address: The Scientific Outlook in Financial Economics*, Campbell R. Harvey — whole talk, including an introduction, no timestamps ([YouTube](https://www.youtube.com/watch?v=_KXyr4l6AG4), 52:42) — free

**Exercise (≈ 25 min):** [`ex08`](../exercises/ex08_validation.py) Part H — Control experiment: searching through pure noise. Read the printed best in-sample Sharpe of 100 zero-edge rules, that rule's out-of-sample Sharpe, and the mean out-of-sample Sharpe of all 100. In a new cell, compute 1 − 0.95**N for N = 12, 35 and 100. Expected output: the `noise:` line in the console. Self-check: in synthetic mode the script asserts that the best in-sample Sharpe exceeds the mean out-of-sample Sharpe. Your three probabilities come to about 0.46, 0.83 and 0.99.

**Trading practice (≈ 15 min):** The market is closed today, Fri 25 Dec ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10)). Following [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md), confirm that nothing filled and update the day counters in your journal. Today does not count as a trading day. After the close of Thu 24 Dec, the rebalance counter stands at 11 of 20 trading days since Wed 09 Dec. The time-exit counter for entries made on Thu 10 Dec stands at 10 of 30.

**Journal prompt (≈ 5 min):** How many S1 variants have I, and the course, really tried? Write an honest number and how I got it.

**Total time:** 90 min   **Sources verified on:** 2026-11-18

**Suggested date:** Fri 25 Dec 2026

### Notes
**The arithmetic of searching.** A test at the 5 % level gives a false positive 5 % of the time when there is nothing to find. Run many tests and false positives become likely. If the tests were independent, the chance of at least one false positive among N tests would be 1 − 0.95^N: about 0.46 for N = 12 (our grid) and about 0.99 for N = 100. Variants of a trading rule are correlated, so this is only a rough guide, but the direction is right: the harder you search, the more you will "find".

**Evidence from research.**
- Harvey, Liu and Zhu start from 313 papers on cross-sectional return patterns. They argue that a new factor should clear a t-statistic above 3.0 rather than the usual 2.0, and that most claimed research findings in financial economics are likely false ([PA-15](../04_resources_catalog.md#pa-15)). For scale, the classic Fama–MacBeth (1973) test of market beta reported t = 2.57 ([PA-15](../04_resources_catalog.md#pa-15)).
- Sullivan, Timmermann and White tested 7,846 technical rules on Dow Jones data from 1897 to 1996. In one case a rule had a p-value of 0.04 on its own and 0.90 once the search over all rules was taken into account ([PA-18](../04_resources_catalog.md#pa-18)).
- Across 97 published return predictors, returns were 26 % lower out of sample and 58 % lower after publication ([PA-20](../04_resources_catalog.md#pa-20)). Part of the out-of-sample drop is what you would expect if some in-sample results were luck.

**Count your own trials.** What matters is every variant anyone tried before the rule was fixed, not only the cells in your final grid. For S1 that includes:
- the 12 cells in `ex08`;
- anything you tried in `ex05` or by hand;
- the choices the course author made when designing S1 after reading the published momentum research (Chapter 4).

You cannot count the last group exactly. That is the point: a hidden search makes any single backtest look stronger than it is.

**The control experiment.** `ex08` Part H builds 100 random-walk price series with zero drift and runs the same 200-day trend rule on each. By construction, none has an edge. The best in-sample Sharpe of the 100 still looks respectable, while out of sample the rules average out to roughly nothing. Seeing this once on data you know is pure noise is the best protection against believing the next good-looking backtest.

**Optional talk.** In [AV-04](../04_resources_catalog.md#av-04), Harvey argues that unreported tests, missing multiple-testing adjustments and p-hacking mean many published results will not hold up. It is a Tier 3 recording. The paper above is the primary source.

### Optional deep dive
[CO-03](../04_resources_catalog.md#co-03) MIT 18.650 *Statistics for Applications*, hypothesis-testing slides 1–17 (free, OCW), as background on p-values and test level. [PA-18](../04_resources_catalog.md#pa-18) Abstract and Introduction (free LSE working paper).

## Lesson 39 — Backtest overfitting, PBO and the deflated Sharpe ratio
**Objective:** Compute and interpret the deflated Sharpe ratio, and explain why S1's value of 0.87 is not convincing.

**Learning outcomes:** LO6, LO2

**Difficulty:** Advanced

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [PA-16](../04_resources_catalog.md#pa-16) *The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality*, Bailey & López de Prado, *Journal of Portfolio Management* 40(5), 2014 — Abstract, "Multiple Testing", "Expected Sharpe Ratios under Multiple Trials", "A Numerical Example", concluding section (≈ 35 min) — http://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf — free (author site)

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex08`](../exercises/ex08_validation.py) Part E — Deflated Sharpe ratio: correcting for the number of trials. Record the DSR of the best in-sample set and the DSR values for 2, 5, 12, 50 and 200 trials. Then read `deflated_sharpe_ratio` and `expected_max_sharpe` in [`metrics.py`](../exercises/finlearn/metrics.py) and list their inputs. Expected output: the printed DSR line and dictionary; `deflated_sharpe` in `output/ex08_validation.json`. Self-check: the script asserts that DSR falls as the number of trials rises, and it prints `SELF-CHECK PASSED: ex08`.

**Trading practice (≈ 15 min):** The market is closed (Saturday). Do the weekly review in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): open positions with their current R, any stop fills, rule questions or breaches, and paper equity against its peak.

**Journal prompt (≈ 5 min):** What DSR would I need to see before calling a backtest evidence? Why is 0.95 a sensible bar?

**Total time:** 90 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sat 26 Dec 2026

### Notes
![Scatter of in-sample against out-of-sample Sharpe ratios for 200 strategies with no edge; the best in-sample strategy is highlighted](../images/overfitting-is-vs-oos.png)

*Figure: 200 strategies with zero true edge, each with 5 years in-sample and the next 3 years out-of-sample. Generated from synthetic data (seed 42) by [`tools/make_figures.py`](../exercises/tools/make_figures.py). No real prices are used.*

The figure shows the problem. Pick the best of many backtests and it looks skilful in-sample. Out of sample, its Sharpe is just another draw from the same cloud around zero.

**The deflated Sharpe ratio (DSR)** of Bailey and López de Prado asks a sharper question than "is the Sharpe positive?". It asks whether the Sharpe is higher than the best Sharpe you would expect from N strategies with no skill at all ([PA-16](../04_resources_catalog.md#pa-16)). It combines:
- the observed per-period Sharpe and the number of observations;
- the skewness and kurtosis of returns, because fat tails make a Sharpe less reliable;
- the number of trials N and the variance of the Sharpe ratios across them. These give SR0, the expected maximum Sharpe of N skill-less trials.

The DSR is the probability that the true Sharpe exceeds SR0. [`metrics.py`](../exercises/finlearn/metrics.py) computes it as the probabilistic Sharpe ratio measured against SR0. The usual bar is 0.95.

**The paper's worked example.** A strategist reports an annualised Sharpe of 2.5 from five years of daily data (T = 1,250) after many trials. After deflation, the probability that the true Sharpe is above zero is only about 90 %, so the strategy is rejected at 95 % confidence. With only 46 independent trials, the DSR would have been 0.9505, just over the bar ([PA-16](../04_resources_catalog.md#pa-16)). A Sharpe of 2.5 can fail. S1's in-sample Sharpe is far lower.

**S1's DSR.** In the reference real run (course author, 2026-11-18; an illustration, not a forecast), the DSR of the best in-sample set (189 / 5) after 12 trials was **0.87**. That is below 0.95, so the backtest is **not convincing** evidence of skill at the usual standard. Three things weaken it further:
1. 12 trials is an undercount (Lesson 38). More trials raise SR0 and lower the DSR, as Part E shows.
2. Survivorship bias inflates the Sharpe before any deflation is applied (Lesson 30).
3. The in-sample period is a single 12-year history.

A DSR of 0.87 also does **not** prove that S1 has no edge. It means this data cannot tell an edge apart from luck. Both statements belong in your verdict.

**PBO and DSR work together.** PBO (Lesson 37) asks how often the in-sample winner falls below the median out of sample. The DSR asks whether the winner's Sharpe beats what luck alone would produce after N tries ([PA-16](../04_resources_catalog.md#pa-16), [PA-17](../04_resources_catalog.md#pa-17)).

### Optional deep dive
[BK-09](../04_resources_catalog.md#bk-09) López de Prado, Ch.11 §11.6 "Strategy Selection" (pp. 155–158) and Ch.14 §14.7.1–14.7.3 on Sharpe, PSR and DSR (pp. 203–205). Advanced; paid, library.

## Lesson 40 — Monte Carlo on trades; regimes
**Objective:** Use resampling to see the range of drawdowns the same trades could have produced, and check how S1 depends on the market regime.

**Learning outcomes:** LO5, LO6, LO3

**Difficulty:** Intermediate

**Notes (≈ 10 min):** see below

**Read (≈ 35 min):** [BK-15](../04_resources_catalog.md#bk-15) *Introduction to Computational Finance and Financial Econometrics with R*, Eric Zivot — Ch.6 §6.2 "Monte Carlo Simulation of the GWN Model" (≈ 25 min) — https://bookdown.org/compfinezbook/introFinRbook/ — free; [PA-08](../04_resources_catalog.md#pa-08) *A Century of Evidence on Trend-Following Investing*, Hurst, Ooi & Pedersen, *Journal of Portfolio Management* 44(1), 2017 — "Performance during Crisis Periods" (≈ 10 min) — https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf — free (AQR PDF; the authors work at AQR)

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 25 min):** [`ex08`](../exercises/ex08_validation.py) Part F — Monte Carlo on trades: what drawdowns could the same trades produce?; Part G — Regimes: how does S1 do when SPY is above vs below its 200-day average? Record the 50th, 90th, 95th and 99th percentile drawdowns, then the days, annual return and Sharpe in each regime. In a cell, compute the drawdown after 8 and after 20 straight −1R losses at 0.75 % risk per trade. Expected output: `output/ex08_bootstrap_dd.png` and the printed regime dictionary. Self-check: your loss streaks come to about −5.8 % and −14.0 %, and the script prints `SELF-CHECK PASSED: ex08`.

**Trading practice (≈ 15 min):** Plan the Fri 08 Jan 2027 rebalance using [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md). Write the steps in your journal: after the close on 08 Jan, check the regime, rank the universe, mark exits for names outside the top 10, size new entries, then place DAY limit orders and GTC stops for the open on Mon 11 Jan. Note also that the market is closed on Fri 01 Jan 2027 ([OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11)).

**Journal prompt (≈ 5 min):** Which past regime would hurt S1 most? Would my kill-switch have stopped new entries in time?

**Total time:** 90 min   **Sources verified on:** 2026-11-18

**Suggested date:** Sun 27 Dec 2026

### Notes
A backtest gives you one path through history. Monte Carlo methods ask what else could have happened. Zivot shows the standard approach: assume a model for returns, simulate many samples from it, and study the spread of outcomes ([BK-15](../04_resources_catalog.md#bk-15), §6.2).

**The bootstrap in `ex08` Part F** needs no return model. It draws 100 trades at random, with replacement, from S1's backtest R-multiples. It compounds them at 0.75 % risk per trade, records the maximum drawdown, and repeats this 10,000 times. The result is a distribution: "with these trades in a different order, how deep could the fall have been?"

**Reference real-data run** (course author, 2026-11-18; an illustration, not a forecast): the 95th-percentile maximum drawdown over 100 trades was −15.1 %. Know the limits before you lean on that number:
- **Independence.** Resampling breaks up streaks. In a sell-off, several S1 positions can stop out in the same week.
- **One trade at a time.** The bootstrap compounds trades in sequence, but S1 can hold five at once, so losses that happen together add up faster. This is an inference from how the code works.
- **Same source.** The trades come from the same survivorship-biased backtest.
- **Horizon.** 100 trades is a short window. The full backtest's max drawdown of −17.0 % came over 624 trades.

So treat the bootstrap as a floor, not a ceiling. For scale, 20 straight −1R losses at 0.75 % risk take equity down about 14 %.

**Regimes.** `ex08` Part G splits S1's daily returns into days when SPY closes above its 200-day average and days when it closes below. S1 opens new positions only in the "above" regime, so "below" days mostly hold positions on their way out, and cash.

What research says about regimes:
- Momentum crashes cluster in "panic" states: after market falls, while volatility is high, and as the market rebounds. In July–August 1932, past losers rose 232 % and past winners only 32 %. In March–May 2009, losers rose 163 % and winners 8 % ([PA-14](../04_resources_catalog.md#pa-14)). Those figures are for long-short decile portfolios, not long-only S1, but they show when ranking on past returns fails hardest.
- Trend following across 67 futures markets from 1880 to 2016 had positive average returns in every decade. It made money in 8 of the 10 largest drawdowns of a 60/40 portfolio, but its own drawdowns reached 25 % ([PA-08](../04_resources_catalog.md#pa-08)). The authors work for a firm that runs trend strategies, and the markets are futures, not single stocks.

The takeaway: results depend on the regime, and a 20-year backtest contains only a handful of regime changes. The effective sample is much smaller than 624 trades suggests.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.7 "Regime Change and Conditional Parameter Optimization" (pp. 137–147); paid, library.

## Lesson 41 — Project 4: evidence or noise? + Quiz 6
**Objective:** Run the full validation of S1 and write a one-page verdict that a sceptical reader would accept.

**Learning outcomes:** LO6, LO5, LO2

**Difficulty:** Advanced

**Notes (≈ 10 min):** see below

**Read (≈ 0 min):** none required. Use your notes from Lessons 36–40.

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 135 min):** Project 4, about 115 min, then Quiz 6, about 20 min. (1) Run [`ex08`](../exercises/ex08_validation.py) from top to bottom in synthetic mode, then real mode (Parts A–I). (2) Collect the numbers from `output/ex08_validation.json`, `ex08_sensitivity.png` and `ex08_bootstrap_dd.png`. (3) Write the one-page "Evidence or noise?" verdict using the outline in the Notes, and add it to your Backtest report v1 from Lesson 34. (4) Take Quiz 6 in [`09_quizzes_and_answer_keys.md`](../09_quizzes_and_answer_keys.md#quiz-6-validation-overfitting) without notes, then mark it. Expected output: the three `ex08` files and your verdict. Self-check: `SELF-CHECK PASSED: ex08` in both modes; the verdict states a trial count, the DSR against 0.95, and a "what would change my mind" line; quiz score recorded.

**Trading practice (≈ 10 min):** Do the daily routine in [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): closes against stops, GTC stops active, fills logged, equity and peak updated.

**Journal prompt (≈ 10 min):** My verdict in one line: evidence, weak evidence or noise. What would change my mind?

**Total time:** 165 min   **Sources verified on:** 2026-11-18

**Suggested date:** Mon 28 Dec 2026

### Notes
**Verdict outline (one page):**
1. **Question.** Does S1 show evidence of an edge beyond luck in this data?
2. **Trials.** The grid size (12), plus an honest estimate of the hidden trials (Lesson 38).
3. **In-sample vs out-of-sample.** The best set and the default, each with both Sharpe ratios.
4. **Sensitivity.** Plateau or spike? Which cells are close to the best?
5. **Walk-forward.** The stitched Sharpe and how often the chosen parameters changed.
6. **DSR.** The value, and whether it clears 0.95. Include the DSR at 50 trials.
7. **Bootstrap drawdowns.** The 95th percentile over 100 trades, with the independence caveat.
8. **Regimes.** Results with SPY above vs below its 200-day average.
9. **Noise control.** The best in-sample Sharpe on noise next to your S1 in-sample Sharpe.
10. **Verdict.** Evidence, weak evidence, or noise, in one sentence.
11. **What would change my mind.** For example: a DSR above 0.95 with an honest trial count, or a point-in-time universe that gives similar results.

**Reference verdict** (course author's real-data run, 2026-11-18, data to 2026-11-17). It is an illustration of how to reason. It is not a prediction and not your answer. The numbers were: best in-sample parameters 189 / 5, walk-forward Sharpe 0.50, DSR 0.87, bootstrapped 95th-percentile max drawdown over 100 trades −15.1 %. Reading them in order:
- The DSR of 0.87 is below 0.95. At the standard set by [PA-16](../04_resources_catalog.md#pa-16), the result is **not convincing**.
- The true number of trials is larger than 12, which would lower the DSR further.
- The universe is survivorship-biased, which raises every Sharpe in the study.
- The walk-forward and out-of-sample results did not collapse. That is a mild good sign, but it is not proof.

The honest one-line verdict is "**weak evidence at best; cannot be told apart from luck with this data.**" That is not the same as "S1 has no edge". It means the backtest cannot settle the question.

**What follows for you:**
- Keep paper trading S1 exactly as written. Its purpose now is to practise the process (rules, journal, adherence), not to collect proof of profits. A handful of paper trades by late January cannot test an edge either.
- The go-live decision in [`10_go_live_checklist.md`](../10_go_live_checklist.md) depends on process evidence (at least 20 closed paper trades with at least 90 % adherence) and on your risk limits. A backtest alone can never satisfy it.
- Deciding not to trade real money is a valid outcome ([`11_base_rates_and_risks.md`](../11_base_rates_and_risks.md)).

Write the verdict before you look at anyone else's. If yours differs from the reference, explain why with numbers.

## Lesson 42 — Light review
**Objective:** Consolidate Chapter 6 by recomputing the DSR with your own trial count and tightening your verdict.

**Learning outcomes:** LO6

**Difficulty:** Intermediate

**Notes (≈ 5 min):** see below

**Read (≈ 0 min):** none

**Watch / Listen (optional, ≈ 0 min):** none

**Exercise (≈ 15 min):** [`ex08`](../exercises/ex08_validation.py) Part E — Deflated Sharpe ratio: correcting for the number of trials. After running Parts A–E, add a cell that calls `metrics.deflated_sharpe_ratio(sr_daily[best], len(best_is), skew, kurt, N, var_sr)` with your honest trial count N from Lesson 38. Expected output: one DSR value. Self-check: if your N is above 12, your DSR is at or below the 12-trial value printed by Part E.

**Trading practice (≈ 5 min):** Quick check from [`07_paper_trading_protocol.md`](../07_paper_trading_protocol.md): stops still active, equity and peak logged. After today's close, positions entered on Thu 10 Dec have used 12 of their 30 trading days. Thu 31 Dec is a normal session, and Fri 01 Jan 2027 is closed ([OF-09](../04_resources_catalog.md#of-09), [OF-11](../04_resources_catalog.md#of-11)).

**Journal prompt (≈ 5 min):** How do I feel about paper trading a rule whose backtest is "not convincing"? Write it down without judging it.

**Total time:** 30 min   **Sources verified on:** 2026-11-18

**Suggested date:** Tue 29 Dec 2026

### Notes
Six ideas carry Chapter 6. Check that you can explain each in two sentences.

1. **Out-of-sample means untouched.** Choose on in-sample data, then look once. If you peek and adjust, you need new data, and for you that is paper trading ([TL-21](../04_resources_catalog.md#tl-21)).
2. **Walk-forward tests a procedure.** It re-fits on a trailing window and trades the next stretch. The re-fit frequency trades recency against the risk of fitting noise ([TL-23](../04_resources_catalog.md#tl-23)).
3. **Plateaus, not spikes.** A good result that depends on one exact parameter value is fragile. On pure random-walk data, the best of 8,800 combinations still showed an in-sample Sharpe of 1.27 ([PA-17](../04_resources_catalog.md#pa-17)).
4. **Searching creates discoveries.** With 12 independent tests at the 5 % level, the chance of at least one false positive is about 46 %. Researchers argue for a t-statistic hurdle above 3.0 ([PA-15](../04_resources_catalog.md#pa-15)).
5. **Deflate for trials.** The DSR is the probability that the true Sharpe beats the best you would expect from N skill-less tries. It falls as N rises, and the usual bar is 0.95 ([PA-16](../04_resources_catalog.md#pa-16)). S1's reference value of 0.87 does not clear it, and a more honest N lowers it further.
6. **Resampling and regimes.** A trade bootstrap shows a range of drawdowns, but it understates clustered losses. Momentum fails hardest in panic rebounds ([PA-14](../04_resources_catalog.md#pa-14)).

Quick self-test. Explain the difference between "not convincing" and "no edge" to an imaginary friend who wants a yes or no answer. If you cannot do it in three sentences, re-read Lesson 39.

Look back at your Lesson 34 report and the Lesson 41 verdict side by side. The backtest describes the past under stated assumptions. Validation says how much that description is worth. Neither says what S1 will do next.

Chapter 7 turns from research to process: a written trading plan, a pre-trade checklist, the event calendar and the first comparison of paper fills with the backtest. The next S1 rebalance signal is on Fri 08 Jan 2027, with orders for Mon 11 Jan. Your Lesson 40 plan covers it.
