# Chapter 8 — Psychology and discipline

## Overview
You have now held paper positions through wins, losses and a holiday gap. This chapter names the biases that research has measured in large samples of individual investors: loss aversion and reference points, the disposition effect, overconfidence and over-trading, and attention-driven buying. You then check your own journal for the same patterns. The second S1 rebalance (Fri 08 Jan 2027, Lesson 52) and Monday's fills (Lesson 55) fall inside this chapter, so you can watch your own behaviour on a real decision day. The research uses thousands of accounts. Your journal has a handful of trades, so the self-audit produces questions, not diagnoses.

**Learning objectives:** LO8 — identify your own behavioural biases and the S1 rules and checklist items that counter them; LO9 — state what research shows about over-trading and individual-investor returns; LO7 — run the rebalance and log it, emotions included, in the journal.
**Milestone:** Bias self-audit from your own journal (`ex10`). Quiz 8.
**Difficulty:** Beginner to Intermediate
**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L50 Prospect theory and loss aversion | 81 | 0 |
| L51 Disposition effect | 85 | 0 |
| L52 Overconfidence and over-trading (rebalance day) | 85 | 0 |
| L53 Recency, FOMO and attention | 80 | 0 |
| L54 Rule adherence, process vs. outcome, losing streaks | 80 | 59 |
| L55 Project: bias self-audit, Quiz 8 | 160 | 0 |
| L56 Light review | 25 | 0 |
| **Total** | **596** | **59** |

Optional minutes count only the Watch / Listen items. Optional deep dives are never counted.

## Lesson 50 — Prospect theory and loss aversion
**Objective:** Explain reference points and loss aversion, and spot where your entry price acts as a reference point.
**Learning outcomes:** LO8
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 31 min):** [PA-21](../04_resources_catalog.md#pa-21) Kahneman & Tversky, "Prospect Theory: An Analysis of Decision under Risk", *Econometrica* 47(2), 1979 — Abstract — <https://www.econometricsociety.org/publications/econometrica/browse/1979/03/01/prospect-theory-analysis-decision-under-risk> — abstract free; full text paywalled (library) (≈ 5 min); [PA-22](../04_resources_catalog.md#pa-22) Odean, "Are Investors Reluctant to Realize Their Losses?", *J. Finance* 53(5), 1998 — §I.A "Prospect Theory", pp. 1776–1777 — <https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/AreInvestorsReluctant.pdf> — free author PDF (≈ 10 min); [CO-04](../04_resources_catalog.md#co-04) Shiller, Open Yale ECON 252 (2011), Lecture 11, Chapter 3 "Prospect Theory and Its Implications" [00:20:14–00:35:53] — <https://oyc.yale.edu/economics/econ-252-11/lecture-11> — free video or transcript, CC BY-NC-SA 3.0 (≈ 16 min).
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** Make a reference-point table for every open position with these columns: ticker, fill price, last close, unrealised R = (close − fill) / (fill − initial_stop), what your gut wants to do, and what S1 says. Expected output: the table in your journal `notes` or notes folder. Self-check: each row where gut and rule disagree is marked, and none of those gut actions is carried out.
**Trading practice (≈ 15 min):** Wed 06 Jan: after the close, do the daily check from [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). Then confirm with the Lesson 45 count that Fri 08 Jan is the 20th trading day after 09 Dec.
**Journal prompt (≈ 5 min):** For your worst open position, do you think of it in dollars or in R? Does the answer change how you feel about it?
**Total time:** 81 min   **Sources verified on:** 2026-11-18
**Suggested date:** Wed 06 Jan 2027

### Notes
Prospect theory describes how people actually choose under risk, as opposed to how textbook rational agents would. It has three features that matter for trading ([PA-21](../04_resources_catalog.md#pa-21); [PA-22](../04_resources_catalog.md#pa-22)):

1. **Reference points.** People value gains and losses relative to a reference point, not by their final wealth. For a trader, that point is usually the entry price.
2. **Shape.** The value function is concave for gains and convex for losses. Above the reference point people tend to be risk-averse (take the sure gain). Below it they tend to seek risk (gamble to get back to even).
3. **Loss aversion.** The curve is steeper for losses than for gains, so a loss hurts more than a gain of the same size pleases.

Odean's §I.A uses this model to predict that investors will hold losers and sell winners ([PA-22](../04_resources_catalog.md#pa-22)). That is the next lesson. Shiller's lecture covers the same theory in plain language ([CO-04](../04_resources_catalog.md#co-04)).

#### Where it shows up in S1
- A position below entry "feels" like it needs to get back to even. The market does not know your entry price. S1's stop is set from ATR at entry and does not move, and no rule looks at your break-even.
- A position above entry tempts you to "lock it in". S1 has no profit target. A winner leaves only through the stop, the rank rule, the 30-day exit or the earnings rule.
- Measuring in R instead of dollars helps. A −1R loss is the planned cost of a trade, the same size every time (0.75 % of equity), not a personal defeat.

#### What the rules can and cannot do
S1 makes the decision ahead of time, so the bias has less room to act. It does not remove the feeling. The journal fields `emotion_entry` and `emotion_exit` are there so that, in Lesson 55, you can check whether particular feelings came before rule breaches. Fill them in honestly, including "anxious" and "hopeful". The research describes average behaviour across many people. It does not say that you will show any one bias, which is why you check your own records.

### Optional deep dive
[BK-11](../04_resources_catalog.md#bk-11) Kahneman, *Thinking, Fast and Slow*, Ch.26 "Prospect Theory", pp. 317–329 (Penguin, ISBN 9780141033570; £16.99; free legal route: library; the free publisher sample contains only the contents and introduction). [CO-02](../04_resources_catalog.md#co-02) MIT 15.401 Lecture 21, slide 10 (a list of behavioural biases).

## Lesson 51 — Disposition effect
**Objective:** Describe the disposition effect with Odean's PGR/PLR measure and check your journal for it.
**Learning outcomes:** LO8
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [PA-22](../04_resources_catalog.md#pa-22) Odean, "Are Investors Reluctant to Realize Their Losses?", *J. Finance* 53(5), 1998, pp. 1775–1798 — Abstract, Introduction, §I, §III.B Results incl. Table I — DOI 10.1111/0022-1082.00072 — <https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/AreInvestorsReluctant.pdf> — free author PDF.
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** In `trading-plan/exercises`, run [`ex10`](../exercises/ex10_bias_audit.py) on the fictional sample, then on your own journal with `--journal PATH`. Read Part A — Load the journal and Part B — Disposition effect: do you hold losers longer than winners?. Expected output: `output/ex10_bias_audit.json`. Self-check: the sample run prints a median hold of 30.5 days for winners (n=4) and 7 days for losers (n=5), then `SELF-CHECK PASSED: ex10`.
**Trading practice (≈ 15 min):** Thu 07 Jan: do the daily check from [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). Then do a dry run of `ex05` to confirm the data download works before tomorrow's rebalance. Do not act on today's ranking.
**Journal prompt (≈ 5 min):** Have you ever wanted to sell a winner "before it gives the gain back"? What did S1 say at that moment?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Thu 07 Jan 2027

### Notes
The disposition effect is the habit of selling winners too early and holding losers too long. Odean measured it in 10,000 discount-broker accounts from 1987 to 1993 ([PA-22](../04_resources_catalog.md#pa-22)).

#### The measure
On each day an investor sells something, look at every stock in the account. A sold stock above its purchase price is a realised gain. One kept above its purchase price is a paper gain. Losses work the same way. Then:
- PGR = realised gains ÷ (realised gains + paper gains)
- PLR = realised losses ÷ (realised losses + paper losses)

If PGR is larger than PLR, investors realise gains more readily than losses. Odean found a PGR of 0.148 and a PLR of 0.098 over the whole year ([PA-22](../04_resources_catalog.md#pa-22)). The behaviour also cost money: the winners investors sold went on to beat the losers they kept by 3.4 % over the next year ([PA-22](../04_resources_catalog.md#pa-22)). Barber and Odean cite the same tendency in their later work ([PA-01](../04_resources_catalog.md#pa-01)). Tax-loss selling was most visible in December ([PA-22](../04_resources_catalog.md#pa-22)), when the tax reason to realise losses outweighed the psychological reason to hold them.

#### How S1 deals with each half
- **Holding losers:** the initial stop sits at the broker as a GTC order. No decision is needed when a position falls, and that is the point.
- **Selling winners early:** S1 has no profit target. A winner stays until a written exit rule fires.

#### What `ex10` measures
With a few trades, PGR/PLR is not useful, so `ex10` uses a simpler measure: median calendar days held for winners compared with losers. For a trader following S1, losers should be *shorter*, because stops cut them early. A long-held loser usually means a stop was ignored. The fictional sample shows this: winners 30.5 days, losers 7 days. The longest loser, T05 (32 days, −1.85R), is the trade where the stop was ignored "hoping for a rebound". The sample also contains the opposite mistake: T08 was sold early to lock in a gain. Both are invented to test the code. Do not read them as evidence.

Short losers are what S1 produces by design. They say nothing about skill. What matters in your own audit is the exceptions.

### Optional deep dive
[CO-04](../04_resources_catalog.md#co-04) Shiller, ECON 252 Lecture 11, Chapter 4 "Regret Theory and Gambling Behavior" [00:35:53–00:40:40] (free). [BK-11](../04_resources_catalog.md#bk-11) Kahneman, Ch.32 "Keeping Score", pp. 390–402 (paid; library).

## Lesson 52 — Overconfidence and over-trading (S1 rebalance day)
**Objective:** State the evidence that frequent trading lowers individual returns, and run the second S1 rebalance without adding unplanned trades.
**Learning outcomes:** LO8, LO9, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 20 min):** [PA-01](../04_resources_catalog.md#pa-01) Barber & Odean, "Trading Is Hazardous to Your Wealth", *J. Finance* 55(2), 2000 — Introduction pp. 773–775 incl. Fig. 1 — <https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf> — free author PDF (≈ 15 min); [PA-05](../04_resources_catalog.md#pa-05) Barber & Odean, "Boys Will Be Boys: Gender, Overconfidence, and Common Stock Investment", *QJE* 116(1), 2001 — Abstract — <http://faculty.haas.berkeley.edu/odean/papers%20current%20versions/BoysWillBeBoys.pdf> — free author PDF (≈ 5 min).
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 10 min):** Over-trading audit. From your journal, count (a) trades opened on days that were not rebalance days, and (b) exits not triggered by a written rule. Then total `fees` as a % of $5,000. Expected output: three numbers in your weekly review. Self-check: under S1, (a) and (b) should be 0. Any other number is a rule breach and must also appear in `rule_followed`.
**Trading practice (≈ 40 min):** Fri 08 Jan 2027 is the second S1 rebalance. Follow the step list in the Notes and [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): rank, exits for names out of the top 10, and new DAY limit orders for Mon 11 Jan.
**Journal prompt (≈ 5 min):** During today's rebalance, did you want to trade anything S1 did not ask for? Name it and the reason.
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Fri 08 Jan 2027

### Notes
#### The evidence
Barber and Odean studied 66,465 households at a large US discount broker from 1991 to 1996. The fifth of households that traded most earned 11.4 % a year, against 17.9 % for the market. The average household earned 16.4 % after costs and turned over 75 % of its portfolio a year ([PA-01](../04_resources_catalog.md#pa-01)). Before costs, frequent and infrequent traders did about equally well. After costs, the frequent traders earned 11.4 % and the infrequent ones 18.5 % ([PA-01](../04_resources_catalog.md#pa-01); [PA-05](../04_resources_catalog.md#pa-05)). In the follow-up study, men traded 45 % more than women, and trading cut net returns by 2.65 percentage points a year for men and 1.72 for women ([PA-05](../04_resources_catalog.md#pa-05); [PA-01](../04_resources_catalog.md#pa-01)). The authors explain this as overconfidence: people trade more because they overrate their information. Costs in the 1990s were much higher than today, but the mechanism still holds: every trade has to earn back its costs. See [11_base_rates_and_risks.md](../11_base_rates_and_risks.md).

#### Costs at S1's scale
The `ex06` backtest charged $1,248 in commissions over 624 trades. For a $1,000 position, $2 of commission plus 10 bps slippage on each side costs about 0.4 % per round trip. For a $300 position, the commission alone is about 0.67 %. S1 trades only on rebalance days, about 12–13 times a year, and that is its main protection against over-trading.

#### Rebalance step list (Fri 08 Jan)
1. After the close, run `ex05` in real mode. Check that the last date is 08 Jan.
2. Regime: if the SPY close is not above its SMA200, there are no new entries. Exits still apply.
3. Kill-switch: if equity is 10 % or more below its peak, there are no new entries.
4. Exits: any holding now outside the top 10 exits at the open on Mon 11 Jan. Holdings still in the top 10 stay, with their 30-day exit (26 Jan close for 10 Dec entries).
5. Earnings: for each remaining holding, check the next report date. If it falls before the planned exit and the position is below +1R, plan to exit before it.
6. New entries: fill free slots (at most 5 positions) with top-5 names you do not hold. Skip any with a report in 11–15 Jan and any that size to 0 shares.
7. Size each one: limit = close × 1.005; shares = min(risk rule, 20 % cap). Check that heat stays at or below 4 %.
8. Write the journal rows. Then queue the DAY limit orders for Monday's open (15:30 German time). If the platform does not accept orders over the weekend, place them on Monday before the open.

### Optional deep dive
[PA-05](../04_resources_catalog.md#pa-05) Introduction pp. 261–262. [CO-04](../04_resources_catalog.md#co-04) ECON 252 Lecture 11, Chapter 5 "Overconfidence, and Related Anomalies" [00:40:40–00:57:16] (free). [BK-11](../04_resources_catalog.md#bk-11) Kahneman, Ch.20 "The Illusion of Validity", pp. 240–254 (paid; library).

## Lesson 53 — Recency, FOMO and attention
**Objective:** Recognise attention-driven buying and recency in your own impulses, and keep the S1 order list independent of headlines.
**Learning outcomes:** LO8
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [PA-23](../04_resources_catalog.md#pa-23) Barber & Odean, "All That Glitters: The Effect of Attention and News on the Buying Behavior of Individual and Institutional Investors", *RFS* 21(2), 2008 — Abstract + Introduction pp. 785–787 — <https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/AllThatGlitters_RFS_2008.pdf> — free author PDF (≈ 20 min); [CO-04](../04_resources_catalog.md#co-04) Shiller, ECON 252 Lecture 11, Chapter 6 "Cognitive Dissonance, Anchoring, Representativeness Heuristic, and Social Contagion" [00:57:16–01:12:38] — <https://oyc.yale.edu/economics/econ-252-11/lecture-11> — free (≈ 15 min).
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 15 min):** Attention log. List every stock you felt like trading this week outside S1. For each, note what drew your attention: news, unusually high volume, a big one-day move, or social media or friends. Then check whether it is in `data/universe.csv` and where it ranks in Friday's `output/ex05_candidates.csv`. Self-check: each impulse has a trigger written next to it, and no trade was placed because of it.
**Trading practice (≈ 15 min):** Saturday, market closed. Review Monday's order list against Friday's journal rows, following [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). If weekend headlines make you want to cancel or add an order, write the urge down. Acting on it is a rule breach (`rule_followed = no`).
**Journal prompt (≈ 5 min):** Which of your recent trades are you judging S1 by? How many trades is that, and what did Lesson 12 say about samples that small?
**Total time:** 80 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sat 09 Jan 2027

### Notes
#### Attention
Investors can only buy stocks they notice. Barber and Odean find that individual investors are net buyers of attention-grabbing stocks: stocks in the news, stocks with unusually high trading volume, and stocks with extreme one-day returns ([PA-23](../04_resources_catalog.md#pa-23)). This is one study, so treat it as a strong documented pattern rather than a universal law. FOMO ("fear of missing out") is the everyday name for the feeling behind it. Shiller's lecture adds two related ideas: representativeness (judging by how much something resembles a pattern) and social contagion (ideas and moods spreading between people) ([CO-04](../04_resources_catalog.md#co-04)).

#### Recency
Recency is giving the latest outcomes too much weight. For a swing trader it usually appears in one of two ways:
- "S1 has lost three times in a row; it's broken."
- "S1 just had two big winners; I should risk more."

Both draw a conclusion from a tiny sample. The backtest win rate was 49.5 % over 624 trades (`ex06` real run). Over a few trades, almost any sequence of wins and losses can happen (Lesson 12 in [Chapter 2](ch02-returns-statistics-volatility.md); Lesson 54 below).

#### How S1 limits attention and recency
- **Fixed universe.** Only the 40 names in `data/universe.csv`. A stock that is in the news but outside the list does not exist for S1.
- **Mechanical ranking.** The 126-day return, skipping the last 5 days, decides the order. Your opinion of the headline does not.
- **Fixed schedule.** Trades happen on rebalance days only, so a spike on a Tuesday cannot pull you in.
- **Fixed risk.** 0.75 % per trade whatever the last trades did.

Attention can still get in through the back door, as "I'll skip this one, I read bad news" or "I'll cancel Monday's order, the market looks scary". Each is a discretionary override, and each counts as a breach in the journal. Over a weekend with orders queued, these urges are common. Writing them down without acting on them gives `ex10` something to measure in Lesson 55.

The `skip 5 days` part of the ranking also means S1 ignores the most recent week of returns.

### Optional deep dive
[BK-11](../04_resources_catalog.md#bk-11) Kahneman, Ch.12 "The Science of Availability" and Ch.13 "Availability, Emotion, and Risk", pp. 149–167 (paid; library).

## Lesson 54 — Rule adherence, process vs. outcome, losing streaks
**Objective:** Grade trades on process rather than outcome, and estimate how long losing streaks can be under S1's numbers.
**Learning outcomes:** LO8, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 30 min):** [CO-02](../04_resources_catalog.md#co-02) MIT 15.401 Finance Theory I (Fall 2008), Andrew W. Lo, Lecture 21 "Efficient Markets" — slides 14–19 (emotion and decision-making) — <https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/ce45c66100cf852cb9ac8ce41f931341_MIT15_401F08_lec21.pdf> — free (≈ 10 min); [BK-11](../04_resources_catalog.md#bk-11) Kahneman, *Thinking, Fast and Slow* — Ch.31 "Risk Policies", pp. 381–389 — ISBN 9780141033570 — paid (£16.99 Penguin UK); free legal route: library (≈ 20 min).
**Watch / Listen (optional, ≈ 59 min):** [AV-06](../04_resources_catalog.md#av-06) *Chat With Traders EP 065: How to master trading psychology, and introduce new best practises w/ Brett Steenbarger*, host Aaron Fifield, 2016-06-14 — <https://chatwithtraders.com/video/how-to-master-trading-psychology-brett-steenbarger> — 59:21, free, no verified timestamps. Conflict of interest: the guest is a paid performance coach and author, and the show is commercial. Perspective only.
**Exercise (≈ 20 min):** Losing streaks. In [`ex04`](../exercises/ex04_risk_of_ruin.py), after Part A — A trade-outcome model in R, add the snippet from the Notes and run it. Before running, write down your guess for the share of 100-trade paths with 5 or more losses in a row. Expected output: two printed numbers. Self-check: the script still prints `SELF-CHECK PASSED: ex04`, and you have written down guess vs. result.
**Trading practice (≈ 15 min):** Sunday, market closed. Final pre-open check for Monday, following [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): the order list matches Friday's journal rows, the exits for Monday's open are listed, and there is an alarm before 15:30 German time.
**Journal prompt (≈ 5 min):** Grade your last three trades in the 2×2 grid from the Notes. Which square do you remember most vividly, and why?
**Total time:** 80 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sun 10 Jan 2027

### Notes
#### Process vs. outcome
Lo's slides show emotion overriding reasoning in decisions under stress ([CO-02](../04_resources_catalog.md#co-02)). Kahneman's chapter, as its title says, is about deciding by standing policy rather than case by case ([BK-11](../04_resources_catalog.md#bk-11)). S1 is such a policy. So grade each trade on two axes:

| | Good outcome | Bad outcome |
|---|---|---|
| **Rules followed** | Fine. Don't celebrate. | Fine. This is the planned cost. |
| **Rule broken** | Dangerous: it teaches you that breaking rules pays. | Expensive lesson. |

In the fictional sample, T08 broke a rule and made +0.70R (sold early). T07 followed its stop and lost −1.12R. T07 is the better trade.

#### Streaks are normal
In `ex04`'s model (45 % winners), the chance that the next five trades all lose is 0.55^5 ≈ 5.0 %. At S1's backtest win rate of 49.5 % it is 0.505^5 ≈ 3.3 %. Over many trades, such a run somewhere along the way is much more likely than for one particular set of five. The snippet estimates how likely:

```python
# paste after Part A of ex04 (uses the `outcomes` array)
losses = outcomes < 0
run = np.zeros(len(losses), dtype=int)
longest = np.zeros(len(losses), dtype=int)
for j in range(losses.shape[1]):
    run = np.where(losses[:, j], run + 1, 0)
    longest = np.maximum(longest, run)
print("paths with ≥ 5 losses in a row:", (longest >= 5).mean())
print("median longest losing streak:", np.median(longest))
```

#### Streaks and the kill-switch
Each full loss at 0.75 % of current equity leaves 0.9925 of it. About 14 losses in a row (0.9925^14 ≈ 0.90) reach the −10 % kill-switch. Gaps through stops make some losses bigger than 1R and shorten that count. The kill-switch exists because a few trades cannot tell you whether a streak is noise or a real change. Lo describes strategies as ones that "wax and wane" as markets adapt ([CO-02](../04_resources_catalog.md#co-02)), and Shiller also treats market efficiency as only partly true ([CO-04](../04_resources_catalog.md#co-04)). Decide now, while calm, what you will do at −10 %, and write it in plan v1.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, Ch.6 "Psychological Preparedness", pp. 125–130 (paid; library).

## Lesson 55 — Project: bias self-audit, Quiz 8
**Objective:** Run `ex10` on your own journal, write a one-page bias self-audit with a countermeasure for each finding, and take Quiz 8.
**Learning outcomes:** LO8, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 0 min):** none required (project day; use this chapter's readings)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 120 min):** (1) Run [`ex10`](../exercises/ex10_bias_audit.py) on the fictional sample and compare its output with the worked example in the Notes (15 min). (2) Run it on your own journal with `--journal PATH`, covering Part B — Disposition effect: do you hold losers longer than winners?, Part C — Which emotions come with rule breaches?, Part D — Behaviour after wins vs after losses and Part E — Save (15 min). (3) Write `bias_audit_v1.md`: one paragraph per lesson in this chapter, each ending with a countermeasure that maps to a plan or checklist line (70 min). (4) Quiz 8 in [09_quizzes_and_answer_keys.md](../09_quizzes_and_answer_keys.md) (20 min). Expected output: `output/ex10_bias_audit.json` and the audit file. Self-check: `SELF-CHECK PASSED: ex10`, every finding states its sample size, and your quiz score is at least 8/10.
**Trading practice (≈ 20 min):** Mon 11 Jan: Friday's DAY limit orders fill or expire at today's session, and exits for names out of the top 10 happen at the open. Following [07_paper_trading_protocol.md](../07_paper_trading_protocol.md), record each fill, place the GTC stop at fill − 2.5 × ATR(20) (or adjust the OTO stop), compute `planned_risk`, check that heat is at most 4 %, and mark unfilled orders as skipped.
**Journal prompt (≈ 10 min):** Which result in your own audit would you rather not have seen? What is the smallest rule or checklist change that would have prevented it?
**Total time:** 160 min   **Sources verified on:** 2026-11-18
**Suggested date:** Mon 11 Jan 2027

### Notes
#### Worked example: the FICTIONAL sample journal
The file [`sample_trade_journal.csv`](../sheets/sample_trade_journal.csv) is invented. Every row says `FICTIONAL SAMPLE`. It exists to test the code and to show what an audit looks like. Its numbers say nothing about S1.

| Check (`ex10` part) | Sample result | Reading |
|---|---|---|
| Disposition (B) | Winners held 30.5 days (n=4), losers 7 days (n=5) | Losers are shorter, as S1 intends. The exception is T05, held 32 days at −1.85R after the stop was ignored |
| Breaches by entry emotion (C) | calm 1, excited 1 | Too few to link a feeling to breaches |
| Breaches by exit emotion (C) | hopeful 1 (T05), fearful 1 (T08) | Hope kept a loser; fear cut a winner. These are the two halves of the disposition effect ([PA-22](../04_resources_catalog.md#pa-22)) |
| After previous result (D) | none: 5 trades, 1 breach; after a win: 4 trades, 1 breach; after a loss: 3 trades, 0 breaches | No visible pattern at this sample size |

The sample's adherence is 10/12 = 83.3 %, below the 90 % go-live default, so the sample alone already gives "not yet".

#### Writing your own audit
Use one paragraph for each bias, in this order:
- loss aversion and reference points (Lesson 50);
- disposition (Lesson 51);
- overconfidence and over-trading (Lesson 52, including your over-trading counts);
- attention and recency (Lesson 53, from your attention log);
- adherence and streaks (Lesson 54).

Each paragraph needs three parts:
1. **Evidence:** a number or a quote from your journal, with n.
2. **Research link:** one sentence citing the study.
3. **Countermeasure:** a concrete line in plan v1 or the checklist. Examples: "stop is always a GTC order at the broker"; "no order changes between Friday's journal rows and Monday's open"; "weekly review written before looking at P&L".

#### Keep it honest
By today your own journal probably has 5–10 trades and only a few closed ones. `ex10` says it plainly: the numbers are prompts, not verdicts. "No pattern visible yet" is a valid finding. Do not invent a weakness to have something to fix, and do not count the absence of evidence as proof that you have no biases. Rerun the audit when you reach 20 closed trades.

#### Quiz 8
Ten questions on Lessons 50–54. Answers are hidden in [09_quizzes_and_answer_keys.md](../09_quizzes_and_answer_keys.md).

### Optional deep dive
[BK-07](../04_resources_catalog.md#bk-07) Tharp, Ch.2 "Judgmental Biases…" (paid; library). It is a practitioner's list of biases. Check it against the peer-reviewed studies above.

## Lesson 56 — Light review
**Objective:** Consolidate Chapter 8 and check that Monday's new positions are fully logged.
**Learning outcomes:** LO8
**Difficulty:** Beginner
**Notes (≈ 5 min):** see below
**Read (≈ 0 min):** none
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 10 min):** Re-read `bias_audit_v1.md`. Check that each countermeasure appears in plan v1 or the checklist; if one does not, add it as a dated v1.x change with a reason. Self-check: every countermeasure points to a specific line.
**Trading practice (≈ 5 min):** Tue 12 Jan: after the close, do the short daily check from [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). Make sure Monday's journal rows are complete (fills, stops, planned risk, emotions).
**Journal prompt (≈ 5 min):** Which bias from this chapter do you expect to matter most when real money is involved, and what in your plan addresses it?
**Total time:** 25 min   **Sources verified on:** 2026-11-18
**Suggested date:** Tue 12 Jan 2027

### Notes
Chapter 8 in six points:
1. **Reference points.** People judge outcomes against a reference point, usually the entry price, and losses weigh more than equal gains ([PA-21](../04_resources_catalog.md#pa-21); [PA-22](../04_resources_catalog.md#pa-22)). Thinking in R instead of dollars weakens this.
2. **Disposition effect.** In Odean's data, investors realised gains more readily than losses (PGR 0.148 vs. PLR 0.098), and the winners they sold beat the losers they kept by 3.4 % over the next year ([PA-22](../04_resources_catalog.md#pa-22)). S1's GTC stop and its lack of a profit target are the countermeasures.
3. **Over-trading.** Among US discount-broker households, the most active fifth earned 11.4 % a year against the market's 17.9 % ([PA-01](../04_resources_catalog.md#pa-01)), and trading cut net returns more for the group that traded more ([PA-05](../04_resources_catalog.md#pa-05)). S1 trades only on rebalance days.
4. **Attention.** Individual investors are net buyers of attention-grabbing stocks ([PA-23](../04_resources_catalog.md#pa-23)). S1's fixed universe and mechanical rank keep headlines out of the order list.
5. **Process vs. outcome.** A rule-following loss is a planned cost. A rule-breaking win is the most dangerous trade, because it teaches the wrong lesson ([BK-11](../04_resources_catalog.md#bk-11); [CO-02](../04_resources_catalog.md#co-02)).
6. **Streaks.** At a 45–50 % win rate, runs of five or more losses are normal over a long series. The kill-switch is a pre-committed answer to "is this noise or a real change?", a question a few trades cannot settle.

#### Looking ahead
Chapter 9 moves from single trades to the whole portfolio: correlation between your positions, exposure limits, regime filters and stress tests. The biases do not go away there. A portfolio of correlated momentum names can feel diversified and still fall together.

All the evidence in this chapter comes from large groups of investors. It describes tendencies, not your personal fate, and it makes no prediction about S1's results. The only evidence about you is your own journal, and it is still small.
