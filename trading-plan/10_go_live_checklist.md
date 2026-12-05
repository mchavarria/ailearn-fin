# Go-live readiness checklist

This checklist helps you decide whether you are **ready to consider** trading small real money with strategy S1. It does not tell you to trade. It gives you criteria, and you make the decision. Three outcomes are possible: `go (micro-size)`, `not yet` and `no`. All three are respected results of this course. Choosing not to trade real money is a valid result too ([11_base_rates_and_risks.md](11_base_rates_and_risks.md)).

Every number below is a default that you can change. If you change one, write the change and your reason into your trading plan **before** you fill in the checklist, not afterwards. Sources were verified on 2026-11-18. This is education only, not financial, tax or legal advice.

**Default outcome when you reach Lesson 70: `not yet` — continue paper trading S1 until 20 closed trades.** S1 holds positions for up to 30 trading days and rebalances every 20 trading days. Paper trading starts on Wed 09 Dec 2026 ([L22](02_chapters/ch04-strategy-families.md)), so you should expect only about 3–10 closed trades by the end of January 2027. That is below the 20-trade threshold, so the outcome is "not yet". The checklist is designed to give this answer. It does not mean you failed.

## How to use this checklist

- Fill it in during Project 5 ([L69](02_chapters/ch10-consolidation-and-go-live.md)). Fill it in again after each S1 rebalance until every item is settled.
- Tick an item only if you can show the evidence named under it.
- [`exercises/ex12_final_report.py`](exercises/ex12_final_report.py) **checks 3 items automatically** from your journal: ≥ 20 closed paper trades, rule adherence ≥ 90 %, and the −10 % kill-switch not hit. All other items appear as `LEARNER TO COMPLETE`. If any of the 3 automatic items fails, the script reports **`not yet`**.
- Run order (from `trading-plan/exercises`): `uv run python ex06_backtest_v1.py`, `uv run python ex08_validation.py`, `uv run python ex09_paper_vs_backtest.py --journal <your journal.csv>`, then `uv run python ex12_final_report.py`. The report is written to `output/final_report.md`.
- Without `--journal`, `ex09` reads the **fictional** [sample journal](sheets/sample_trade_journal.csv): 9 closed trades and 83.3 % adherence. That sample correctly produces `not yet`. Use your own journal for the real decision.

## The checklist

- [ ] **1. Study complete.** You have done at least 90 % of the exercises and scored at least 24/30 in the final exam ([09_quizzes_and_answer_keys.md](09_quizzes_and_answer_keys.md)).
  - *Why:* 24/30 is the 80 % pass mark the brief sets. Below that, gaps in risk or validation knowledge are likely.
  - *Evidence:* exercise outputs in `exercises/output/`, and your exam score.

- [ ] **2. Written trading plan.** Your plan states the universe, entries, exits, sizing, risk limits and review cadence. Start from S1 in [07_paper_trading_protocol.md](07_paper_trading_protocol.md) and plan v1 from [L43](02_chapters/ch07-process-and-execution.md).
  - *Why:* you can only measure rule adherence against rules that were written down first. Tharp's system-building steps begin with exactly this ([BK-07](04_resources_catalog.md#bk-07)).
  - *Evidence:* the dated plan file.

- [ ] **3. Risk caps written into the plan.**
  - Per-trade risk **≤ 0.75 %** of equity.
    - *Why:* this sits inside the brief's 0.5–1 % range ($37.50 on $5,000). `ex04` shows that the chance of a deep drawdown rises with risk per trade ([image](images/risk-of-ruin-vs-risk-per-trade.png), synthetic data). The gambler's-ruin result behind that simulation is in [BK-18](04_resources_catalog.md#bk-18).
  - Portfolio heat **≤ 4 %**.
    - *Why:* 5 positions × 0.75 % = 3.75 % fits under the cap. A stop is only a trigger and can fill well below its price after a gap, so the heat figure is the planned loss, not the worst possible loss ([OF-02](04_resources_catalog.md#of-02), [OF-01](04_resources_catalog.md#of-01)).
  - Kill-switch at **−10 %** from peak equity: no new entries, then a review.
    - *Why:* a −10 % loss needs +11.1 % to recover (arithmetic). The real-data S1 backtest had a −17.0 % maximum drawdown, and its bootstrapped 95th-percentile drawdown over 100 trades was −15.1 %. So −10 % can happen even when nothing is broken. That is why it triggers a review and does not, on its own, end the strategy.
  - *Evidence:* the limits section of your plan, and `ex03` Part D (heat table).

- [ ] **4. Honest backtest.** The backtest includes costs. It uses out-of-sample and walk-forward tests. It shows no look-ahead bias, and survivorship bias has been reduced *as far as the data allow*. Its limitations are written down.
  - *Why:* cost-free, in-sample-only and survivor-only tests overstate results ([TL-22](04_resources_catalog.md#tl-22), [TL-21](04_resources_catalog.md#tl-21), [TL-30](04_resources_catalog.md#tl-30), [PA-18](04_resources_catalog.md#pa-18)).
  - *Note:* ticking this item means the validation was done and reported honestly. It does not mean the backtest proved an edge. In the real-data run, the deflated Sharpe ratio of S1 was 0.87, below the 0.95 bar ([PA-16](04_resources_catalog.md#pa-16)). So the evidence for an edge is not convincing.
  - *Evidence:* `output/ex06_metrics.json`, `output/ex08_validation.json`, and the limitations paragraph of your final report.

- [ ] **5. Paper-trading record.** You have **≥ 20 closed paper trades**, a complete journal entry for each one, and **rule adherence ≥ 90 %**. (Checked automatically by `ex12`.)
  - *Why 20:* this is the minimum needed to see the process work across several rebalances. Statistically it is still weak, because the standard error of the mean R falls only with √n ([BK-14](04_resources_catalog.md#bk-14)).
  - *Why 90 %:* this allows at most 2 rule breaches in 20 trades. A strategy you do not follow cannot be judged.
  - *Evidence:* your journal (columns in [08_trade_journal_template.md](08_trade_journal_template.md)) and `output/ex09_paper_stats.json`.

- [ ] **6. Paper results match the backtest, or the differences are understood.** The default test: your paper mean R lies between the 5th and 95th percentile of the backtest bootstrap (`ex09` Part C), **and** every large difference is explained in writing.
  - *Why:* paper, backtest and live results differ for known reasons (data, modelling, broker), so each gap should be traced to one of them ([TL-24](04_resources_catalog.md#tl-24)). With fewer than 20 trades, a band test proves little, so the written explanation matters more.
  - *Evidence:* the reconciliation notes in your weekly reviews ([L47](02_chapters/ch07-process-and-execution.md)).

- [ ] **7. Worst case accepted.** You can state your expected worst-case drawdown in euros. You are comfortable with it, and the stake is money you could lose entirely without harm to your life.
  - *Why:* history is not a limit. Momentum strategies have crashed far beyond their usual ranges ([PA-14](04_resources_catalog.md#pa-14)), and stops can gap ([OF-02](04_resources_catalog.md#of-02)).
  - *Evidence:* one written sentence, for example: "Backtest max drawdown −17.0 %, bootstrap 95th percentile −15.1 %; I plan for at least −20 % and can afford to lose all €1,250." Replace these numbers with your own run.

- [ ] **8. Broker, fees, regulation and tax researched with Tier 1 sources** ([L65](02_chapters/ch10-consolidation-and-go-live.md)–[L67](02_chapters/ch10-consolidation-and-go-live.md)).
  - **PDT rule:** FINRA has replaced the pattern-day-trader rules with intraday margin standards. They took effect on 4 Jun 2026, and brokers may phase them in until 20 Oct 2027 ([OF-05](04_resources_catalog.md#of-05), [OF-06](04_resources_catalog.md#of-06)). Holds of several weeks are not day trades, but check what your broker applies.
  - **PRIIPs:** EU retail clients usually cannot buy US-domiciled ETFs such as SPY, because the issuers provide no KID ([OF-19](04_resources_catalog.md#of-19), [OF-20](04_resources_catalog.md#of-20), [OF-21](04_resources_catalog.md#of-21)). S1 uses SPY only as a signal, and shares you hold directly are not PRIIPs.
  - **Settlement:** US trades settle T+1 ([OF-07](04_resources_catalog.md#of-07), [OF-08](04_resources_catalog.md#of-08)). The EU moves to T+1 on 11 Oct 2027 ([OF-22](04_resources_catalog.md#of-22)).
  - **Licence:** check your broker in BaFin's company database before opening an account ([OF-18](04_resources_catalog.md#of-18)).
  - **German tax:**
    - Share gains are capital income, taxed at a flat 25 % plus 5.5 % Solidaritätszuschlag, plus church tax if you are a member ([OF-23](04_resources_catalog.md#of-23), [OF-24](04_resources_catalog.md#of-24), [OF-26](04_resources_catalog.md#of-26), [OF-28](04_resources_catalog.md#of-28)).
    - The Sparer-Pauschbetrag is €1,000 a year ([OF-23](04_resources_catalog.md#of-23), [OF-30](04_resources_catalog.md#of-30)).
    - Losses on shares offset only gains on shares ([OF-23](04_resources_catalog.md#of-23), [OF-30](04_resources_catalog.md#of-30)).
    - USD/EUR moves change your taxable gain ([OF-23](04_resources_catalog.md#of-23)).
    - The sources used here describe one flat rate for capital income. They make no short-term vs long-term distinction for share gains.
    - This research run found **no verified source** on whether a wash-sale-type rule applies in Germany. Treat it as an open question for a Steuerberater.
  - **Steuereinfach:** Trade Republic and Scalable withhold tax for you ([PF-39](04_resources_catalog.md#pf-39), [PF-46](04_resources_catalog.md#pf-46)). IBKR-platform brokers are reported not to ([PF-17](04_resources_catalog.md#pf-17), [PF-18](04_resources_catalog.md#pf-18); both Partially verified).
  - *Why:* fees, tax and access rules change your net result and your workload. They also depend on your country: if you move abroad, redo this item.
  - *Evidence:* a one-page broker and tax note with access dates.

- [ ] **9. Micro-live plan written** (see the next section), including the cost check.
  - *Why:* a first live phase is an experiment in execution and emotions, so its size, scaling rule and stop rules must be fixed before it starts.
  - *Evidence:* the signed and dated micro-live plan.

## Outcomes and decision rules

| Outcome | Default rule |
|---|---|
| `go (micro-size)` | All 9 items are ticked honestly with evidence, **and** the micro-live plan below is written, including the cost check. This means you are *ready to consider* a small experiment. It is not a recommendation to trade. |
| `not yet` | One or more items are unticked, and more time, practice or research can fix them. **This is the expected outcome at L69–L70**, because item 5 needs ≥ 20 closed trades. |
| `no` | Any of these applies: (a) you could not afford to lose the whole stake, or you may need the money soon (item 7 cannot be met); (b) after ≥ 20 closed paper trades, adherence stays below 90 % in two consecutive monthly reviews; (c) the cost check shows that fees would consume the edge the backtest assumes, and you choose not to accept that; (d) you decide that you do not want to trade. Reason (d) needs no further justification. |

A `no` is not permanent. Revisit it only if your situation changes, for example your savings, your time, your country or a new strategy. In that case start again from paper trading.

## Default path: `not yet` — continue paper trading S1 until 20 closed trades

Concrete next steps:

1. Keep paper trading S1 **exactly** as written in [07_paper_trading_protocol.md](07_paper_trading_protocol.md). If you change the rules during the sample, the sample is reset.
2. Calendar:
   - The S1 positions entered on Thu 10 Dec 2026 reach their 30-day forced exit at the close of Tue 26 Jan 2027 and fill at the open of Wed 27 Jan 2027.
   - The next rebalance signal is on **Mon 08 Feb 2027**. After that, a rebalance comes every 20 NYSE trading days.
   - Recount each date against the NYSE calendar ([OF-09](04_resources_catalog.md#of-09)). Recheck Nasdaq's 2027 calendar in December 2026 ([OF-11](04_resources_catalog.md#of-11)).
3. Do the weekly review every week (template in [07_paper_trading_protocol.md](07_paper_trading_protocol.md)): adherence %, realised R, drawdown, and slippage against plan.
4. After every closed trade, run `ex09` with `--journal` pointing at your journal. After every rebalance, run `ex12` and keep each report.
5. Track the closed-trade count against the target of 20. Expect it to take months. At the backtest's historical pace (624 trades in about 22 years, roughly 28 a year), 20 closed trades take roughly 8–9 months. This is arithmetic on past data, not a forecast. The regime filter can stop new entries for long periods.
6. If the paper kill-switch fires (−10 % from peak), open no new entries. Write a review, decide whether you broke a rule or whether this is normal variance, and record the decision.
7. Close the other open items: finish any missing exercises, retake the final exam if you scored below 24/30, and write the broker and tax note (item 8). Ask a Steuerberater about anything left open.
8. Do an interim review (process only) at 10 closed trades. Do the full checklist again at 20 closed trades.
9. Do not raise risk per trade or add leverage to "speed things up". More risk does not give you more information.

## Micro-live plan (only if every item is ticked)

| Rule | Default | One-line justification |
|---|---|---|
| Capital | **€1,250 = 25 %** of the €5,000 you intend to trade | Limits the money at risk while you learn real fees, FX, tax and emotions. |
| Risk per trade | **0.5 %** of live equity (€6.25 at the start) | Lower than paper's 0.75 %, because live fills and real emotions add errors that paper trading hides ([PF-01](04_resources_catalog.md#pf-01), [TL-24](04_resources_catalog.md#tl-24)). |
| Max positions | **3** (maximum heat 1.5 %) | Fewer orders to manage while you learn. |
| Other S1 rules | Unchanged unless you change them in writing first | Keeps the live results comparable with your paper results and the backtest. |
| Scaling | Move to **50 %** (€2,500) **only after 20 live trades** with adherence ≥ 90 % **and** drawdown < 10 % | Size grows only after the process has worked live. |
| Pause | Live equity **−10 %** from peak → no new entries, review, journal. Go back to paper trading if a rule was broken | Same logic as the paper kill-switch. |
| Stop | Live equity **−20 %** from peak → stop trading and do a full review. Start again only via this checklist, from paper | Recovering from −20 % needs +25 % (arithmetic). Repeated losses at this size point to a problem with the process or the edge. |

**Cost check (mandatory before `go`).** This is arithmetic, not a forecast.

- At micro size, fixed fees weigh much more in R terms:
  - **Micro-live:** with €6.25 risk per trade, a €1 fee per order (Trade Republic Bestpreis [PF-36](04_resources_catalog.md#pf-36), or €0.99 on EIX at Scalable FREE [PF-43](04_resources_catalog.md#pf-43)) costs about €2 per round trip. That is about **0.32 R**.
  - **Paper and backtest:** they assumed $1 per order on $37.50 of risk, about 0.05 R per round trip.
  - **Expectancy:** the real-data backtest's expectancy, already after its own costs, was +0.18 R. At micro size the extra fee burden alone could turn that into a negative number, before spreads and FX.
- The 20 % position cap means at most €250 per position at the start. Many large-cap shares cost more than that, so they size to 0 shares.
- Check both effects with [`sheets/position_sizing_calculator.xlsx`](sheets/position_sizing_calculator.xlsx). Set equity to 1,250 and risk to 0.5 %, then record your broker's real fees.
- If most signals size to 0, or if costs eat the edge, write that down. Then choose `not yet` or `no`, or write a revised plan and run this checklist again. Do not raise risk per trade to make the numbers work.

Broker choice for Germany is covered in [L67](02_chapters/ch10-consolidation-and-go-live.md) and [05_platform_comparison.md](05_platform_comparison.md). Check that your broker supports a DAY limit entry and a standing stop order, because S1 uses both.

*This checklist is education, not financial, tax or legal advice. Backtest and paper results describe the past under stated assumptions and are not predictions. Consider a licensed financial adviser and a Steuerberater for your own situation.*
