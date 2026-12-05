# Lesson map — chosen Read and optional Watch/Listen per lesson

Source of truth for chapter writers. IDs refer to `trading-plan/04_resources_catalog.md`. Minutes are reading estimates taken from the research notes.

Rules:
- Lessons in positions 1–5 cite at least one `Verified` Tier 1 or Tier 2 item, with free items first.
- Paid books are named together with their legal free route (library, publisher preview).
- Watch/Listen is optional, not counted in the time budget, and uses at most one AV item per chapter.
- `Optional deep dive` items are never counted.

Time budget used by all writers (core minutes, matching the chapter template):

| Position | Notes | Read | Exercise | Trading practice | Journal | Total |
|---|---|---|---|---|---|---|
| 1–5 (L1–L21) | 10 | ≤ 40 | ≤ 35 | 0 | 5 | ≤ 90 |
| 1–5 (L22–L70) | 10 | ≤ 35 | ≤ 25 | 15 | 5 | ≤ 90 |
| 6 (project + quiz) | 10 | ≤ 20 | ≤ 135 (project + 20-min quiz) | 0–15 | 5–10 | ≤ 180 |
| 7 (light review) | 5 | 0 | 10–15 | 0–5 | 5 | ≤ 30 |

Chapter core total must be ≤ 660 (for example 5 × 85 + 180 + 30 = 635).

## Chapter 1 — Foundations & setup
- **L1** How a trade travels.
  - Read: OF-08 "The T+1 Standard" (≈ 5 min) + OF-09 "Trading Hours – NYSE" (≈ 5 min) + BK-17 §1.5 "Markets and Participants" (pp. 21–23, ≈ 10 min) + OF-07 press release (≈ 4 min). Total ≈ 25 min, all free.
  - Watch: none.
  - Optional deep dive: CO-04 ECON 252 Lecture 21, Ch2 [00:05:50–00:12:25] + Ch5–Ch6 [00:36:15–00:59:14].
- **L2** Order types, time-in-force, gaps.
  - Read: OF-02 whole bulletin (≈ 15 min) + PF-02 "Order Types" and "Time in Force" (≈ 20 min). Total ≈ 35 min, free.
  - Watch: none.
  - Optional: CO-04 L21 Ch4 [00:24:28–00:36:15].
- **L3** Costs: spread, commission, FX, slippage, liquidity.
  - Read: OF-02 "Market Order" examples (≈ 5 min) + PF-15 IBKR "Commissions Stocks – United States" table and examples (≈ 10 min) + PF-43 Scalable "Gebühren" order-fee rows (≈ 5 min). Total ≈ 20 min, free.
  - Optional (paid, library): BK-05 Ch.2 "How Will Transaction Costs Affect the Strategy?" (pp. 24–26) + Ch.5 "Minimizing Transaction Costs" (pp. 101–103). Optional: CO-04 L21 Ch7 [00:59:14–01:09:22] on the bid-ask spread.
- **L4** Margin, leverage, short selling (awareness).
  - Read: OF-03 whole bulletin (≈ 15 min) + OF-04 (≈ 10 min) + OF-06 (≈ 8 min). Total ≈ 33 min, free.
  - Optional: CO-04 L4 Ch5 [00:29:41–00:39:55].
- **L5** Base rates; swing vs. other styles; education not advice.
  - Read: PA-01 Abstract + Introduction pp. 773–775 incl. Fig. 1 (≈ 15 min) + PA-02 Abstract + 1. Introduction pp. 1–4 (≈ 20 min) + PA-03 abstract (≈ 3 min) + OF-15 Annex Section E (≈ 2 min). Total ≈ 40 min, free.
  - Optional (paid): BK-05 Ch.2 "How to Identify a Strategy that Suits You" (pp. 14–20).
- **L6** Project: environment, paper account, glossary v1, Quiz 1.
  - Read: TL-27 "Installing uv" + "Working on projects" (≈ 20 min) + TL-28 "Jupyter code cells" / "Python Interactive window" (≈ 10 min) + PF-01 Alpaca "Paper Trading" (≈ 8 min).
- **L7** Light review. Read: none.

## Chapter 2 — Returns, statistics & volatility
- **L8** Simple vs. log returns.
  - Read: BK-15 Ch.1 §1.2 "Asset Return Calculations" (1.2.1–1.2.3) (≈ 30 min, free) + TL-12 `Series.pct_change` (≈ 5 min).
  - Optional: CO-01 Lec 9 notes slide 5.
- **L9** Distributions and fat tails.
  - Read: BK-16 Lecture 11 §11.1–11.2 (≈ 35 min, free, Python + yfinance) + TL-14 `scipy.stats.jarque_bera` reference (≈ 5 min).
  - Optional: CO-01 Lec 3 notes pp. 1–6; Lec 9 notes slide 28.
- **L10** Volatility estimation and clustering.
  - Read: BK-15 §5.2.2 "Time dependence in volatility" + §5.4 "Rolling descriptive statistics" (≈ 30 min) + TL-12 "Windowing operations" → "Rolling window", "Exponentially weighted window" (≈ 10 min). Free.
  - Optional: CO-01 Lec 9 notes slides 3–7 and 21–29.
- **L11** Autocorrelation and random-walk tests.
  - Read: BK-15 §5.2.1 "Sample Autocovariances and Autocorrelations" + §5.5 "Stylized facts…" (≈ 30 min) + TL-15 `acf` and `acorr_ljungbox` (≈ 10 min). Free.
  - Optional: CO-04 L7 Ch5 [00:47:04–01:07:44]; PA-24 NBER abstract.
- **L12** Expectancy, win rate vs. payoff, small samples.
  - Read: BK-14 Ch.8 §8.4 "Sampling Distributions", §8.5 "Standard Error", §8.6 "Confidence Intervals" (≈ 35 min, free).
  - Optional: CO-01 Lec 3 notes pp. 4–5 (casino example); BK-11 Ch.10 "The Law of Small Numbers" (paid).
- **L13** Project 1 (ex02) + drawdown, Quiz 2.
  - Read: BK-12 §5.3 "Summarizing and Computing Descriptive Statistics" (≈ 20 min, free).
- **L14** Light review. Read: none.

## Chapter 3 — Risk & position sizing
- **L15** R-multiples and stop-loss types.
  - Read: OF-02 "Stop Order" and "Stop-Limit Order" sections, re-read (≈ 10 min, free) + BK-05 Ch.7 "What Is Your Exit Strategy?" (pp. 169–174, ≈ 15 min; paid, library).
  - Optional: BK-07 Ch.10 "Know When to Fold 'Em". Note BK-02's opposing view on stops.
- **L16** Fixed-fractional and ATR sizing.
  - Read: BK-07 Ch.14 "Model 3: The Percent Risk Model" + "Model 4: The Percent Volatility Model" (≈ 30 min est.; paid, library).
  - Watch (optional): AV-01 (full episode 1:03:30; no verified timestamps).
  - Optional: BK-01 Ch.9 "Volatility targeting", Ch.10 "Position sizing".
- **L17** Kelly and fractional Kelly.
  - Read: BK-05 Ch.6 "Optimal Capital Allocation and Leverage" (pp. 109–120) + Appendix "A Simple Derivation of the Kelly Formula…" (pp. 131–132) (≈ 35 min; paid, library).
  - Free supplement: the Kelly figure and the `ex03` Part C code.
- **L18** Portfolio heat, correlation, gap/earnings risk.
  - Read: BK-15 §2.2.4 "Covariance and correlation" (≈ 20 min, free) + CO-01 Lec 7 notes slides 29–37 (≈ 15 min, free).
  - Optional: BK-05 Ch.6 "Risk Management" (pp. 120–124).
- **L19** Risk of ruin and drawdown math.
  - Read: BK-18 §12.2 "Gambler's Ruin" (pp. 486–492, ≈ 40 min, free).
  - Optional: CO-04 L21 Ch7 [00:59:14–01:09:22]; BK-05 Ch.2 "How Deep and Long Is the Drawdown?" (pp. 23–24).
- **L20** Project 2 (ex03, ex04, xlsx), risk rules, Quiz 3. Read: none required.
- **L21** Light review. Read: none.

## Chapter 4 — Strategy families for 4–6 weeks
- **L22** Time-series momentum / trend; write S1; first paper trades.
  - Read: PA-07 Abstract + 1. Introduction pp. 228–230 (≈ 25 min, free; AQR COI) + PF-01 "Rules and Assumptions" (≈ 5 min).
  - Optional: PA-08 "Data" through "Performance over a Century" (pp. 15–17); BK-01 Ch.2.
- **L23** Cross-sectional momentum / relative strength.
  - Read: PA-14 Abstract + 1. Introduction pp. 221–223 (≈ 30 min, free CC BY) + PA-06 Abstract (≈ 3 min).
  - Watch (optional): AV-02 (48:16).
- **L24** Pullback-in-uptrend and short-term reversal.
  - Read: PA-09 abstract + PA-10 NBER abstract (≈ 8 min) + BK-05 Ch.7 "Mean-Reverting versus Momentum Strategies" (pp. 134–137, ≈ 10 min; paid, library).
  - The research found no verified full-text paper on pullback-in-uptrend. Say so.
- **L25** Breakouts; post-earnings drift (awareness).
  - Read: PA-13 Abstract + §1.1–1.3 (≈ 25 min, free).
  - Breakouts: no verified paper. Optional (paid): BK-02 Ch.8 "Adding new trading rules".
- **L26** Why edges exist and decay.
  - Read: PA-20 Abstract + Introduction (manuscript pp. 1–5, ≈ 25 min, free) + CO-02 15.401 Lecture 21 slides 20–26 (≈ 10 min, free).
  - Optional: PA-15 Abstract.
- **L27** Project: one-page specs (ex05), trades logged, Quiz 4. Read: none required.
- **L28** Light review + journal check. Read: none.

## Chapter 5 — Backtesting
- **L29** Data, adjustments, free-source limits.
  - Read: TL-02 (≈ 3 min) + TL-05 (≈ 8 min) + TL-01 README disclaimer + TL-03 §2.4–2.8 (≈ 15 min) + TL-08 limits table (≈ 5 min). Total ≈ 31 min, free.
  - Optional (paid): BK-05 Ch.3 "Finding and Using Historical Databases" (pp. 40–47).
- **L30** Look-ahead and survivorship bias.
  - Read: TL-21 "Look-ahead Bias" + "Survivorship Bias" (≈ 12 min) + TL-30 abstract + intro pp. 553–555 (≈ 20 min). Free.
  - Optional: TL-29 abstract; BK-05 Ch.3 pp. 44–46, 58–59.
- **L31** Cost and slippage modelling.
  - Read: TL-22 "Introduction", "Factors Impacting Slippage", "Default Behavior" (≈ 12 min) + TL-24 "Differences From Modeling" (≈ 13 min). Free.
  - Optional: BK-05 Ch.3 "Transaction Costs" (pp. 72–77).
- **L32** Vectorised vs. event-driven.
  - Read: TL-17 Quick Start → intro, "Data", "Strategy", "Backtesting" (≈ 25 min) + TL-18 "VectorBT vs PRO" table (≈ 5 min). Free.
  - Optional: BK-12 §4.4.
- **L33** Metrics.
  - Read: TL-26 Glossary entries (drawdown, expectancy, CAGR, Sharpe, Sortino, PSR, win rate, profit-loss ratio) (≈ 20 min) + CO-04 L7 Ch1 "Manipulations of the Sharpe Ratio" [00:00:00–00:16:06] (≈ 16 min). Free.
  - Watch (optional): AV-03 (6:47).
  - Optional: PA-19 abstract.
- **L34** Project 3 (ex06), Quiz 5. Read: none required.
- **L35** Light review. Read: none.

## Chapter 6 — Validation & overfitting
- **L36** IS/OOS and walk-forward.
  - Read: TL-23 "Introduction", "Benefits", "Optimization Frequency" (≈ 15 min) + TL-21 "Overfitting" (≈ 10 min). Free.
  - Optional: PA-18 §V–VI; BK-09 Ch.12 §12.1–12.3.
- **L37** Parameter sensitivity.
  - Read: PA-17 §6 "A practical application" (≈ 20 min, free) + PA-17 §1 Introduction (≈ 15 min).
  - Optional (paid): BK-05 Ch.3 "Data-Snooping Bias" (pp. 59–72).
- **L38** Multiple testing and data snooping.
  - Read: PA-15 Abstract + Introduction + §1 "The Search Process" (≈ 35 min, free).
  - Watch (optional): AV-04 (52:42).
  - Optional: CO-03 HT slides 1–17; PA-18 Abstract + Intro.
- **L39** Backtest overfitting, PBO, deflated Sharpe.
  - Read: PA-16 Abstract, "Multiple Testing", "Expected Sharpe Ratios under Multiple Trials", "A Numerical Example", conclusion (≈ 35 min, free).
  - Optional (advanced, paid): BK-09 Ch.11 §11.6; Ch.14 §14.7.1–14.7.3.
- **L40** Monte Carlo on trades; regimes.
  - Read: BK-15 Ch.6 §6.2 "Monte Carlo Simulation of the GWN Model" (≈ 25 min, free) + PA-08 "Performance during Crisis Periods" (≈ 10 min, free).
  - Optional: BK-05 Ch.7 "Regime Change…" (pp. 137–147).
- **L41** Project 4 (ex08), Quiz 6. Read: none required.
- **L42** Light review. Read: none.

## Chapter 7 — Process & execution
- **L43** Trading plan v1.
  - Read: BK-07 Ch.4 "Steps to Developing a System" (≈ 35 min est.; paid, library).
  - Free companion: `07_paper_trading_protocol.md` (internal).
- **L44** Pre-trade checklist and screening.
  - Read: PF-02 "Bracket Orders", "OTO Orders", "Threshold on stop price of stop-loss orders" (≈ 15 min, free).
  - Optional (paid): BK-07 Ch.8 "Using Setups to Jumpstart Your System".
- **L45** Event calendar.
  - Read: OF-09 holiday table + footnotes (≈ 5 min) + OF-11 (≈ 2 min) + OF-13 2026/2027 sections (≈ 3 min) + OF-14 (≈ 5 min). Total ≈ 15 min, free.
- **L46** Journaling and weekly review.
  - Read: none — no verified resource (see unverified_candidates.md). The lesson relies on internal material (`08_trade_journal_template.md`, `07_…` weekly review).
- **L47** Paper fills vs. backtest.
  - Read: TL-24 "Reconciliation" (≈ 25 min) + PF-01 "Paper vs Live" (≈ 5 min). Free.
  - Watch (optional): AV-05 (48 min).
  - Optional (paid): BK-05 Ch.5 pp. 103–107.
- **L48** Project: plan v1 + journal review, Quiz 7. Read: none required.
- **L49** Light review. Read: none.

## Chapter 8 — Psychology & discipline
- **L50** Prospect theory, loss aversion.
  - Read: PA-21 Abstract (≈ 5 min) + PA-22 §I.A "Prospect Theory" pp. 1776–1777 (≈ 10 min) + CO-04 L11 Ch3 "Prospect Theory and Its Implications" [00:20:14–00:35:53] (≈ 16 min). Free.
  - Optional (paid): BK-11 Ch.26 "Prospect Theory".
- **L51** Disposition effect.
  - Read: PA-22 Abstract, Introduction, §I, §III.B Results incl. Table I (≈ 35 min, free).
  - Optional: CO-04 L11 Ch4 [00:35:53–00:40:40]; BK-11 Ch.32.
- **L52** Overconfidence and over-trading.
  - Read: PA-01 Introduction pp. 773–775 (≈ 15 min) + PA-05 Abstract + pp. 261–262 (≈ 10 min). Free.
  - Optional: CO-04 L11 Ch5 [00:40:40–00:57:16]; BK-11 Ch.20.
- **L53** Recency, FOMO, attention.
  - Read: PA-23 Abstract + Introduction pp. 785–787 (≈ 20 min) + CO-04 L11 Ch6 [00:57:16–01:12:38] (≈ 15 min). Free.
  - Optional: BK-11 Ch.12–13.
- **L54** Rule adherence, process vs. outcome, losing streaks.
  - Read: CO-02 15.401 Lecture 21 slides 14–19 (≈ 10 min, free) + BK-11 Ch.31 "Risk Policies" (pp. 381–389, ≈ 20 min; paid, library).
  - Watch (optional): AV-06 (59:21).
- **L55** Project: bias self-audit (ex10), Quiz 8. Read: none required.
- **L56** Light review. Read: none.

## Chapter 9 — Portfolio-level thinking
- **L57** Diversification and correlation in practice.
  - Read: BK-17 §14.1 "Correlation Analysis" (pp. 410–416) + §15.2 "Risk and Return to Multiple Assets" (pp. 450–453) (≈ 25 min) + CO-01 Lec 7 notes slides 36–37 (≈ 5 min). Free.
- **L58** Exposure limits and concentration.
  - Read: CO-01 Lec 14 notes slides 22–25 (≈ 10 min, free) + BK-05 Ch.6 "Risk Management" (pp. 120–124, ≈ 10 min; paid, library).
- **L59** Market-regime filters.
  - Read: PA-14 1. Introduction pp. 221–223, re-read focusing on crashes after market declines (≈ 25 min, free).
  - Optional (paid): BK-05 Ch.7 "Regime Change and Conditional Parameter Optimization".
- **L60** Drawdown management and kill-switch.
  - Read: PA-08 drawdown discussion (Exhibit 8 text) (≈ 10 min, free) + BK-09 Ch.14 §14.5.2 "Drawdown and Time under Water" (p. 201, ≈ 5 min; paid, library).
  - Watch (optional): AV-07 (1:18:15).
- **L61** Attribution and stress tests.
  - Read: CO-01 Lec 7 notes slides 63–66 (≈ 8 min) + PA-08 "Performance during Crisis Periods" (≈ 10 min) + BK-17 §12.4 "Historical Picture of Returns to Stocks" (pp. 363–368, ≈ 15 min). Free.
- **L62** Project: portfolio risk report (ex11), Quiz 9. Read: none required.
- **L63** Light review. Read: none.

## Chapter 10 — Consolidation & go-live
- **L64** Honest performance report.
  - Read: PA-16 "A Numerical Example" (≈ 10 min, free) + PF-01 "Paper vs Live" (≈ 5 min) + BK-09 Ch.14 §14.1–14.4 (pp. 195–198, ≈ 10 min; paid).
- **L65** Regulation awareness.
  - Read: OF-06 (≈ 8 min) + OF-19 Recital 7, Art. 5(1), Art. 13(1) (≈ 10 min) + OF-20 (≈ 3 min) + OF-22 (≈ 4 min) + OF-17 (≈ 8 min). Total ≈ 33 min, free.
- **L66** German tax awareness.
  - Read: OF-30 both pages (≈ 8 min) + OF-23 Abs. 2 Nr. 1, Abs. 4, 6, 9 (≈ 15 min) + OF-24 Abs. 1 (≈ 5 min) + OF-27 (≈ 2 min). Total ≈ 30 min, free.
- **L67** Broker selection for Germany.
  - Read: PF-15 (≈ 8 min) + PF-43 + PF-44 (≈ 10 min) + PF-36 (≈ 5 min) + PF-41 (≈ 3 min) + OF-18 (≈ 6 min). Total ≈ 32 min, free.
  - Optional: BK-05 Ch.4 "Choosing a Brokerage…" (pp. 85–87).
- **L68** Base rates revisited; micro-live or "not yet" plan.
  - Read: PA-03 + PA-04 abstracts (≈ 5 min) + PA-02 1. Introduction, re-read (≈ 15 min) + OF-16 §2.2 (≈ 10 min). Free.
  - Optional (paid): BK-11 Ch.23 "The Outside View".
- **L69** Project 5 + final exam. Read: none required.
- **L70** Decision memo and next steps.
  - Read: none. Optional (paid): BK-05 Ch.8 "Conclusion" incl. "Next Steps".

## Lessons without a verified resource (for 00_README)
- L46 Journaling and weekly review: `none — no verified resource`.
