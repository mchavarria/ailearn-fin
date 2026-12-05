# Chapter 2 — Returns, statistics & volatility

## Overview
Every later chapter measures something: a return, a volatility, a drawdown, an expectancy. This chapter builds those measurements and shows how far you can trust them. You compute simple and log returns, measure volatility and see that it clusters, find that real returns have fat tails, and test whether yesterday's return says anything about today's. Most importantly, you learn why a few trades prove almost nothing. Each lesson runs one part of `ex02` (Project 1) on 10 large US stocks. Synthetic mode checks the code; real mode shows history, not a forecast.

**Learning objectives:** LO2 — compute and interpret simple and log returns, annualised volatility, distribution shape, autocorrelation, drawdown and expectancy, and explain why sample size matters; LO6 — tell a statistically detectable pattern from noise and from an effect that is too small to trade
**Milestone:** Project 1 done: `ex02` passes in synthetic and real mode, and a one-page summary of the statistics for 10 stocks is written; Quiz 2 is done.
**Difficulty:** Beginner to Intermediate
**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L8 Simple vs log returns | 80 | 15 |
| L9 Distributions and fat tails | 85 | 35 |
| L10 Volatility and clustering | 85 | 35 |
| L11 Autocorrelation | 85 | 26 |
| L12 Expectancy and small samples | 80 | 40 |
| L13 Project 1 + Quiz 2 | 160 | 0 |
| L14 Light review | 25 | 0 |
| **Total** | **600** | **151** |

## Lesson 8 — Simple vs log returns, compounding
**Objective:** Compute simple and log returns in pandas, chain them over time correctly, and know when to use each.
**Learning outcomes:** LO2
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [BK-15](../04_resources_catalog.md#bk-15) *Introduction to Computational Finance and Financial Econometrics with R*, Zivot — Ch.1 §1.2 "Asset Return Calculations" (1.2.1–1.2.3) (about 30 min) — <https://bookdown.org/compfinezbook/introFinRbook/> — free (R code; the ideas carry over to Python); [TL-12](../04_resources_catalog.md#tl-12) pandas 3.1.1 docs — `Series.pct_change` reference (about 5 min) — <https://pandas.pydata.org/docs/reference/api/pandas.Series.pct_change.html> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 30 min):** [`ex02_returns_volatility.py`](../exercises/ex02_returns_volatility.py) Part A — Load prices and Part B — Simple vs log returns. First run `uv run python ex02_returns_volatility.py --synthetic` in the terminal. Then run the two cells in VS Code, which uses real data. Answer the Part B question in the comment. Self-check: the two printed growth numbers, the product of (1 + r) and exp(sum of log r), agree to 6 decimals. The synthetic run ends with `SELF-CHECK PASSED: ex02`, which also asserts that log returns add up to the total log return within 1e-9.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** A stock rises 50 % and then falls 50 %. Before calculating, what did you expect the result to be? What does the gap between your guess and the answer tell you about intuition and compounding?
**Total time:** 80 min   **Sources verified on:** 2026-11-18
**Suggested date:** Wed 25 Nov 2026

### Notes
A **simple return** over one period is R = P₁/P₀ − 1. A **log return** (continuously compounded) is r = ln(P₁/P₀) = ln(1 + R) ([BK-15](../04_resources_catalog.md#bk-15)). For small moves the two are almost equal: a +1 % simple return is a +0.995 % log return. They differ in how they combine.

**Over time.** Simple returns compound by multiplying: total growth = (1 + R₁)(1 + R₂)…. Log returns simply add: total log return = r₁ + r₂ + … ([BK-15](../04_resources_catalog.md#bk-15)).

Example: +10 % followed by −10 %.
- Simple: 1.10 × 0.90 = 0.99, a −1 % result, not zero.
- Log: 0.0953 + (−0.1054) = −0.0101, and e^−0.0101 = 0.99. Same answer, easier arithmetic.

Big swings hurt compounding: +50 % and then −50 % leaves 1.5 × 0.5 = 0.75 of your starting value.

**Across positions.** A portfolio's one-period simple return is the value-weighted average of its holdings' simple returns. Log returns do not average this way. Rule of thumb: use simple returns when you combine positions, and log returns when you chain periods or estimate volatility (Lesson 10).

**Average log < average simple.** For the same data, the mean log return is always a little below the mean simple return, because ln(1 + R) bends downwards. The more volatile the series, the bigger the gap. This answers the question in ex02 Part B.

**In pandas** ([TL-12](../04_resources_catalog.md#tl-12), [TL-13](../04_resources_catalog.md#tl-13)):
- `close.pct_change()` returns a fraction (0.01 means 1 %), not a percentage. In pandas 3.x, the `fill_method` argument must be `None`.
- `np.log(close).diff()` gives log returns.
- The first row is always NaN. Drop it with `.dropna()`.

**Use adjusted prices.** With its default `auto_adjust=True`, yfinance returns open, high, low and close prices adjusted for splits and dividends ([TL-02](../04_resources_catalog.md#tl-02)). Returns computed from them therefore include dividends. On raw prices, a 2-for-1 split would look like a −50 % day.

**Link to S1.** S1 ranks stocks by their 126-day return. The logarithm is an increasing function, so ranking by simple or by log return gives the same order. The choice matters for arithmetic, not for the ranking.

### Optional deep dive
[CO-01](../04_resources_catalog.md#co-01) MIT 18.S096 — Lecture 9 notes "Volatility Modeling", slide 5 (log returns and √252 annualisation), and Lecture 3 notes "Probability Theory", pp. 2–3 (log-normal prices) (about 15 min; free, OCW).

## Lesson 9 — Distributions and fat tails
**Objective:** Measure skewness and excess kurtosis, run a Jarque-Bera test, and explain why fat tails matter for stops and risk estimates.
**Learning outcomes:** LO2
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 40 min):** [BK-16](../04_resources_catalog.md#bk-16) *A First Course in Quantitative Economics with Python*, Sargent & Stachurski — Lecture 11 "Heavy-Tailed Distributions", §11.1–11.2 (about 35 min) — <https://intro.quantecon.org/heavy_tails.html> — free, Python with yfinance; [TL-14](../04_resources_catalog.md#tl-14) SciPy 1.18 manual — `scipy.stats.jarque_bera` reference: description and Notes (about 5 min) — <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.jarque_bera.html> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 30 min):** [`ex02_returns_volatility.py`](../exercises/ex02_returns_volatility.py) Part D — Distribution shape and fat tails. In the synthetic run, compare `excess_kurtosis` and `jarque_bera_p` for the normal stocks (`SYN01`–`SYN05`) with the Student-t stocks (`FAT01`–`FAT05`). In the real run, note `worst_day_in_sd` for each stock. Self-check: the SYN stocks show excess kurtosis near 0 and Jarque-Bera p-values that are usually above 0.05. The FAT stocks show clearly positive excess kurtosis and tiny p-values. Real stocks should look like the FAT group.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** Your worst real stock day was how many standard deviations? If you had sized a position assuming normal returns, how surprised would you have been?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Thu 26 Nov 2026

### Notes
A **distribution** describes how often returns of each size occur. Many simple models assume normal daily returns: symmetric, with extreme days very rare. Under a normal curve, a daily fall of 5 standard deviations or more has a probability of roughly 3 in 10 million. Real stocks have such days far more often.

Two numbers describe the shape:
- **Skewness** measures asymmetry.
- **Excess kurtosis** measures how heavy the tails are compared with a normal distribution, which scores 0.

In Zivot's sample, Microsoft's daily returns had excess kurtosis of 7.39 and the S&P 500's 7.00. For monthly returns, the values fell to 1.91 and 0.65 ([BK-15](../04_resources_catalog.md#bk-15)). The QuantEcon lecture shows the same thing in Python: daily Amazon returns from 2015 to mid-2022 contain far more extreme values than normal draws ([BK-16](../04_resources_catalog.md#bk-16)). Tails are fattest at the short horizons a trader lives through day by day.

![Fat-tailed returns compared with a normal distribution of the same variance, log scale](../images/fat-tails-vs-normal.png)

*Synthetic data (seed 42, from `tools/make_figures.py`): 200,000 draws from a Student-t distribution with 3 degrees of freedom, scaled to unit variance, plotted against a normal curve with the same variance. The vertical axis is logarithmic so that the tails are visible. This is not market data.*

The **Jarque-Bera test** combines sample skewness and kurtosis into one statistic. A tiny p-value means "this does not look normal". The test relies on a large-sample approximation, and SciPy recommends it only for more than about 2,000 observations. For small samples, SciPy's tutorial shows a Monte Carlo alternative ([TL-14](../04_resources_catalog.md#tl-14)). Eight years of daily data is about 2,000 bars, so ex02's real sample, which starts in 2010, is large enough. A record of 30 trades is not.

**Why this matters to you.**
- *Stops gap.* Fat tails often show up as overnight jumps. Lesson 2 showed that a stop can then fill far below its trigger.
- *Normal-based risk numbers are too calm.* A sizing or drawdown estimate that assumes normal returns understates extreme outcomes. Chapter 3 simulates trade outcomes partly for this reason.
- *The same volatility can hide different tails.* Two stocks with equal volatility can have very different worst days. That is why ex02 Part D reports the worst day in standard-deviation units.

**Synthetic mode** generates five stocks with normal shocks (`SYN01`–`SYN05`) and five with Student-t(4) shocks (`FAT01`–`FAT05`), all with 30 % volatility. Because you know the true answer, you can see what each statistic reports when it is right. Then run real mode and compare.

### Optional deep dive
[CO-01](../04_resources_catalog.md#co-01) MIT 18.S096 — Lecture 3 notes "Probability Theory", pp. 1–6 (normal and log-normal distributions, the law of large numbers, the central limit theorem), and Lecture 9 notes, slide 28 (heavy tails) (about 35 min; free).

## Lesson 10 — Volatility estimation and clustering
**Objective:** Estimate annualised volatility, compute rolling and exponentially weighted volatility, and explain volatility clustering.
**Learning outcomes:** LO2
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 40 min):** [BK-15](../04_resources_catalog.md#bk-15) Zivot — §5.2.2 "Time dependence in volatility" and §5.4 "Rolling descriptive statistics" (about 30 min) — <https://bookdown.org/compfinezbook/introFinRbook/Descriptive-Statistics-for-Financial-Data.html> — free; [TL-12](../04_resources_catalog.md#tl-12) pandas 3.1.1 docs — "Windowing operations": "Rolling window" and "Exponentially weighted window" (about 10 min) — <https://pandas.pydata.org/docs/user_guide/window.html> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 30 min):** [`ex02_returns_volatility.py`](../exercises/ex02_returns_volatility.py) Part C — Annualised volatility. Record the full-sample volatility and the minimum and maximum of the 63-day rolling volatility for each stock. Then add one line that computes an exponentially weighted volatility (for example `logr.ewm(span=63).std() * np.sqrt(252)`) and compare its maximum with the rolling one. Self-check: in synthetic mode, every estimated volatility is within 10 % of the true 0.30 (the script asserts this). In real mode, the rolling maximum is well above the rolling minimum for every stock.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** If volatility can double within weeks, what does that mean for a stop distance you set today and for the number of shares you buy?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Fri 27 Nov 2026

### Notes
**Volatility** is the standard deviation of returns: how much they typically swing. The convention is to take daily log returns, compute their sample standard deviation and multiply by √252, because a year has about 252 trading days. Weekly data use √52 and monthly data √12 ([CO-01](../04_resources_catalog.md#co-01)). A stock with a daily standard deviation of 1.5 % has an annualised volatility of about 1.5 % × 15.87 ≈ 23.8 %. The √252 rule assumes that returns are roughly independent from day to day; Lesson 11 checks how true that is.

**Volatility changes over time.** A single number for the whole history hides this. Daily returns are not independent: absolute and squared returns are positively autocorrelated, and the effect fades only slowly ([BK-15](../04_resources_catalog.md#bk-15)). Calm periods tend to follow calm periods, and turbulent periods follow turbulent ones. This is **volatility clustering**. The MIT volatility-modelling notes use it to motivate ARCH and GARCH models ([CO-01](../04_resources_catalog.md#co-01)).

**Two practical estimators in pandas** ([TL-12](../04_resources_catalog.md#tl-12)):
- *Rolling window.* `rolling(63).std()` uses the last 63 days with equal weights. Rolling windows look back from the current row. For fixed windows, `min_periods` defaults to the window length, so early rows stay empty instead of using future data.
- *Exponentially weighted window.* `ewm(...)` gives recent days more weight. It reacts faster when conditions change, but it is noisier.

The trade-off appears throughout this course: short windows adapt quickly but are noisy; long windows are stable but slow.

**How volatility enters your rules.**
- S1 sets its initial stop at entry − 2.5 × ATR(20). ATR (average true range) is a volatility measure in price units; Lesson 16 covers it. A more volatile stock gets a wider stop.
- S1 risks a fixed 0.75 % of equity per trade, so a wider stop means fewer shares. Volatility therefore drives position size directly.
- Because volatility clusters, the size you compute today reflects recent conditions, not a permanent property of the stock.

**In the exercise**, ex02 Part C prints the full-sample volatility and the range of 63-day rolling volatility. The script's comment suggests comparing 2020 with 2017 in real data. In synthetic mode, the generator uses a constant 30 % volatility, so the estimate must land within 10 % of 0.30. That is the script's self-check, and it shows the estimator works when the truth is known.

### Optional deep dive
[CO-01](../04_resources_catalog.md#co-01) MIT 18.S096 — Lecture 9 notes "Volatility Modeling", slides 3–7 (definitions, historical volatility, EWMA) and slides 21–29 (ARCH/GARCH, volatility clustering) (about 35 min; free).

## Lesson 11 — Autocorrelation and random-walk tests
**Objective:** Compute autocorrelations and a Ljung-Box test, and judge whether a detected pattern is real, large enough to trade, or noise.
**Learning outcomes:** LO2, LO6
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 40 min):** [BK-15](../04_resources_catalog.md#bk-15) Zivot — §5.2.1 "Sample Autocovariances and Autocorrelations" and §5.5 "Stylized facts" (about 30 min) — <https://bookdown.org/compfinezbook/introFinRbook/Descriptive-Statistics-for-Financial-Data.html> — free; [TL-15](../04_resources_catalog.md#tl-15) statsmodels 0.15.0 docs — `tsa.stattools.acf` and `stats.diagnostic.acorr_ljungbox`: Parameters, Returns, Notes (about 10 min) — <https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.acf.html> and <https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_ljungbox.html> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 30 min):** [`ex02_returns_volatility.py`](../exercises/ex02_returns_volatility.py) Part E — Autocorrelation (is yesterday informative about today?). For each stock, write down the lag-1 autocorrelation and the Ljung-Box p-value. Then, as the cell comment suggests, repeat with squared returns (`acf(logr[c]**2, nlags=5, fft=True)`). Self-check: return autocorrelations are close to zero. Squared-return autocorrelations are usually clearly positive in real data, and close to zero in synthetic data, which has constant volatility.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** Did any stock show a "significant" result? Before you believe it, how many tests did you run, and what would trading it cost?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sat 28 Nov 2026

### Notes
If prices follow a **random walk**, today's return tells you nothing about tomorrow's. The **autocorrelation** at lag k is the correlation between a return series and the same series shifted by k periods. Under a random walk, every lag is close to zero.

**What the evidence says** depends on the horizon and the asset:
- Zivot's stylized facts: monthly returns are roughly uncorrelated over time, but absolute and squared daily returns are not. That is volatility clustering again ([BK-15](../04_resources_catalog.md#bk-15)).
- Lo and MacKinlay used variance ratios and strongly rejected the random walk for weekly US index returns over 1962–1985, mainly because of small stocks ([PA-24](../04_resources_catalog.md#pa-24)).
- Jegadeesh found highly significant *negative* first-order serial correlation in monthly returns of individual stocks, and *positive* correlation at longer lags, strongest at 12 months. From 1934 to 1987, the extreme forecast portfolios differed by 2.49 % a month in abnormal return ([PA-09](../04_resources_catalog.md#pa-09)).
- Lehmann found that one week's winners and losers tend to reverse sharply the following week ([PA-10](../04_resources_catalog.md#pa-10)).

These findings are the roots of two strategy families in Chapter 4: short-term reversal and momentum.

**Tools in statsmodels** ([TL-15](../04_resources_catalog.md#tl-15)):
- `acf(x, nlags=5)` returns autocorrelations starting at lag 0, which is always 1. Pass `alpha` to get Bartlett confidence intervals.
- `acorr_ljungbox(x, lags=[5])` tests whether lags 1–5 are jointly zero. It returns a DataFrame with `lb_stat` and `lb_pvalue`. A small p-value means some autocorrelation is present. The docs note that Ljung-Box behaves better than Box-Pierce in finite samples.

**Three cautions before you get excited.**
1. *Statistically significant is not the same as profitable.* With about 4,000 daily observations, a tiny autocorrelation can pass a significance test and still be worth less than the 10 bps per fill plus $1 per order assumed in this course (Lesson 3).
2. *Many tests produce some false alarms.* ex02 tests 10 stocks at 5 lags, which is 50 autocorrelations. At a 5 % level, about 2–3 would look significant by chance even if nothing were there. Chapter 6 deals with this properly.
3. *Squared returns tell a different story.* Volatility is predictable even when direction is not. This is useful for sizing (Chapter 3), not for picking direction.

### Optional deep dive
- [CO-04](../04_resources_catalog.md#co-04) Open Yale ECON 252, Lecture 7, Ch5 "Random Walk vs. First-Order Autoregressive Process" [00:47:04–01:07:44] (about 21 min; free, with transcript).
- [PA-24](../04_resources_catalog.md#pa-24) Lo & MacKinlay, NBER WP 2168, abstract (about 5 min): <https://www.nber.org/papers/w2168>.

## Lesson 12 — Expectancy, win rate vs payoff, small samples
**Objective:** Compute expectancy in R, show why win rate alone misleads, and quantify how little a small number of trades can tell you.
**Learning outcomes:** LO2, LO6
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [BK-14](../04_resources_catalog.md#bk-14) *Think Stats*, 3rd ed., Downey — Ch.8 §8.4 "Sampling Distributions", §8.5 "Standard Error", §8.6 "Confidence Intervals" — <https://allendowney.github.io/ThinkStats/chap08.html> — free (text CC BY-NC-SA 4.0; runnable notebooks)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 30 min):** [`ex02_returns_volatility.py`](../exercises/ex02_returns_volatility.py) Part G — Expectancy and small samples. Run the cell, then change `p_win, avg_win, avg_loss` to `0.60, 0.5, 1.0` and run it again. Self-check: the first setting prints +0.20 R per trade and the second −0.10 R. In both, the printed 90 % range after 10 trades includes values of the wrong sign, and the range after 100 trades is about a third as wide as after 10, because √10 ≈ 3.2.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** How many trades would you need before you trusted a result? Is that number realistic for a strategy that trades a few times a month?
**Total time:** 80 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sun 29 Nov 2026

### Notes
**Expectancy** is the average result per trade, measured in R. 1R is the amount you planned to risk on the trade: entry minus stop, times the number of shares. Lesson 15 covers R in detail.

E = p × W − (1 − p) × L

Here p is the win rate, W the average win in R and L the average loss in R. Win rate alone says little:
- 40 % winners at +2R and losers at −1R: E = 0.4 × 2 − 0.6 × 1 = +0.20R. This is the ex02 Part G example.
- 60 % winners at +0.5R and losers at −1R: E = 0.3 − 0.4 = −0.10R.

A high win rate can hide a losing system, and a low win rate can hide a winning one. The ratio W/L is the **payoff ratio**.

**How well can a few trades measure this?** Think Stats builds the answer from sampling distributions. Imagine repeating your experiment many times. The spread of your estimates across those repetitions is the **standard error**, and a confidence interval is built from it ([BK-14](../04_resources_catalog.md#bk-14)). For a win rate, the standard error is √(p(1 − p)/n). With a true win rate of 50 %:
- n = 10: 0.158, so about ±26 percentage points covers 90 % of outcomes;
- n = 30: 0.091 (about ±15 points);
- n = 100: 0.050 (about ±8 points).

![Observed win rates after 10, 30 and 100 trades when the true win rate is 50 %](../images/small-sample-expectancy.png)

*Synthetic simulation (seed 42, from `tools/make_figures.py`): 20,000 repetitions of 10, 30 and 100 coin-flip trades with a true win rate of 50 %. The bars show the 5th to 95th percentile of the observed win rates.*

**For expectancy it is worse.** In the +0.20R example, a single trade's result has a standard deviation of about 1.47R. After 10 trades, the standard error of the average is 1.47/√10 ≈ 0.46R. After 100 trades it is about 0.15R. So even 100 trades barely separate +0.20R from zero. ex02 Part G simulates exactly this.

**What this means for your paper trading.** By Lesson 70, S1 is expected to have closed only a handful of paper trades: roughly 0–6 by Lesson 70, and about 3–10 by the end of January 2027 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)). That is far too few to show whether S1 has an edge. What those trades *can* show is whether you follow your rules, and that is what the go-live checklist measures. A short winning streak is not proof of skill. A short losing streak is not proof of failure.

### Optional deep dive
- [CO-01](../04_resources_catalog.md#co-01) MIT 18.S096 — Lecture 3 notes, pp. 4–5: the law of large numbers and a casino example of a small edge with large variance (about 10 min; free).
- [BK-11](../04_resources_catalog.md#bk-11) *Thinking, Fast and Slow*, Kahneman — Ch.10 "The Law of Small Numbers" (pp. 125–136, about 30 min). Paid (£16.99 Penguin paperback); free route: a library.

## Lesson 13 — Project 1: return and volatility study (ex02), drawdowns, Quiz 2
**Objective:** Run the whole of Project 1 on real data, add drawdown analysis, and write an honest one-page summary of what the statistics do and do not show.
**Learning outcomes:** LO2, LO6
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 20 min):** [BK-12](../04_resources_catalog.md#bk-12) *Python for Data Analysis*, 3rd ed., McKinney — §5.3 "Summarizing and Computing Descriptive Statistics" — <https://wesmckinney.com/book/> — free online (written for pandas 2.0; expect small API differences)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 120 min):** Run [`ex02_returns_volatility.py`](../exercises/ex02_returns_volatility.py) from start to finish in real mode (`uv run python ex02_returns_volatility.py`), then the synthetic self-check. Work through Part F — Drawdowns and Part H — Save results. Expected output: `output/ex02_stats.csv` and `output/ex02_returns_hist.png`. Self-check: `SELF-CHECK PASSED: ex02` in both modes, and the csv has 10 rows with no blanks. Then write the one-page Project 1 summary using the template in the Notes (about 100 min including the run). Finally, take Quiz 2 in [09_quizzes_and_answer_keys.md](../09_quizzes_and_answer_keys.md), closed book, and mark it with the key (about 20 min).
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 10 min):** Which number in your summary surprised you most? Which conclusion would you be least willing to bet money on, and why?
**Total time:** 160 min   **Sources verified on:** 2026-11-18
**Suggested date:** Mon 30 Nov 2026

### Notes
#### Drawdown
The **drawdown** at time t is P_t divided by the highest price so far, minus 1. It is always zero or negative. The **maximum drawdown** is its most negative value; ex02 Part F reports it as a negative fraction. Losses and the gains needed to recover from them are not symmetric. Recovering from a drawdown D needs a gain of 1/(1 + D) − 1:
- −10 % needs +11.1 %;
- −20 % needs +25 %;
- −50 % needs +100 %.

Lesson 19 applies the same arithmetic to a trading account.

#### Project 1 summary (one page)
1. **Table.** For each ticker: `ann_vol`, `max_drawdown`, `excess_kurtosis`, `jarque_bera_p`, `lag1` and `ljung_box_p`, from `output/ex02_stats.csv`. `df.describe()` gives the cross-sectional summary ([BK-12](../04_resources_catalog.md#bk-12)).
2. **Volatility.** Which stock is most volatile and which least? Did deeper drawdowns go with higher volatility?
3. **Tails.** How many stocks reject normality? What was the worst day in standard deviations? (Lesson 9)
4. **Clustering.** Compare return and squared-return autocorrelations. (Lessons 10–11)
5. **Evidence or noise?** Is any lag-1 autocorrelation large enough to matter after 10 bps per fill and $1 per order? How many of the 50 tests would chance alone flag? (Lesson 11)
6. **Limitations.** State them plainly (below).

#### Limitations to state in your summary
- **Survivorship bias.** The 10 tickers are among today's large US companies. Choosing them with hindsight leaves out firms that shrank or disappeared. Survivor-only samples can create the appearance of patterns that were not there ([TL-21](../04_resources_catalog.md#tl-21), [TL-30](../04_resources_catalog.md#tl-30)).
- **Short history.** The real data start in 2010, so the sample includes no 2008-style crash.
- **Adjusted data.** Prices are adjusted for splits and dividends ([TL-02](../04_resources_catalog.md#tl-02)). That is right for returns, but the numbers will not match historical quotes.
- **Data terms.** Yahoo data are for personal use only ([TL-03](../04_resources_catalog.md#tl-03)).
- **Not a forecast.** These statistics describe one past period. The numbers change as new data arrive.

#### Quiz 2
Take [Quiz 2](../09_quizzes_and_answer_keys.md) after the summary. If you score 8/10 or more, move on to Chapter 3; otherwise, reread the lessons behind the questions you missed.

### Optional deep dive
None for this lesson. If you have time left, run ex02 with your own choice of 10 tickers from `data/universe.csv` and see which conclusions survive.

## Lesson 14 — Light review
**Objective:** Close the gaps from Quiz 2 and make sure you can explain every column in `ex02_stats.csv`.
**Learning outcomes:** LO2, LO6
**Difficulty:** Beginner
**Notes (≈ 5 min):** see below
**Read (≈ 0 min):** none
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 15 min):** Redo the Quiz 2 questions you missed without the key, then check them. Open `output/ex02_stats.csv` and explain each column to yourself in one sentence. Add the new Chapter 2 terms to your glossary and compare them with [12_glossary.md](../12_glossary.md).
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** What I still don't understand from Chapter 2. List each item and the lesson you will reread for it.
**Total time:** 25 min   **Sources verified on:** 2026-11-18
**Suggested date:** Tue 01 Dec 2026

### Notes
Use this checklist. If you cannot answer an item in a sentence or two, reread the lesson in brackets.

- **Returns (L8).** Simple returns multiply over time; log returns add ([BK-15](../04_resources_catalog.md#bk-15)). The mean log return is below the mean simple return. Use adjusted prices so that splits do not show up as crashes ([TL-02](../04_resources_catalog.md#tl-02)).
- **Fat tails (L9).** Daily stock returns have excess kurtosis far above the normal's 0; Zivot reports 7.39 for MSFT daily ([BK-15](../04_resources_catalog.md#bk-15)). Jarque-Bera needs large samples, roughly more than 2,000 ([TL-14](../04_resources_catalog.md#tl-14)). Fat tails mean stops can gap and normal-based risk numbers are too calm.
- **Volatility (L10).** Annualised volatility = daily standard deviation × √252 ([CO-01](../04_resources_catalog.md#co-01)). Volatility clusters, so recent volatility is a better guide to the near future than the full-sample number ([BK-15](../04_resources_catalog.md#bk-15)). In S1, volatility sets the stop distance and therefore the share count.
- **Autocorrelation (L11).** Daily return autocorrelations are near zero, while squared returns are positively autocorrelated. Monthly individual-stock returns show reversal at lag 1 and continuation at longer lags ([PA-09](../04_resources_catalog.md#pa-09)). "Significant" is not the same as tradable, and 50 tests produce false alarms.
- **Expectancy (L12).** E = p × W − (1 − p) × L in R. The standard error of a win rate is √(p(1 − p)/n), so 10 trades tell you almost nothing ([BK-14](../04_resources_catalog.md#bk-14)).
- **Drawdown (L13).** A −50 % drawdown needs +100 % to recover.

**Looking ahead.** Chapter 3 turns these measurements into rules: how much to risk per trade, how to size positions from volatility, and how likely a given risk level is to produce a painful drawdown. The small-sample lesson stays with you for the rest of the course. Your paper results will be too few to prove an edge, so judge yourself on how well you follow your process, not on early profits or losses. None of this course's numbers is a prediction ([11_base_rates_and_risks.md](../11_base_rates_and_risks.md)).
