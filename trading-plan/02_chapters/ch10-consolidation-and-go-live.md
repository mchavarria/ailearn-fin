# Chapter 10 — Consolidation & go-live

## Overview
This chapter turns ten weeks of work into a decision. First you write an honest performance report that puts the backtest, the validation results and your paper trades side by side, with their limitations (`ex09`, `ex12`). Then you look at the rules, taxes and brokers that would apply if you ever traded real money from Germany. You also revisit the base rates on retail traders. With all of that in front of you, you complete the go-live checklist and take the final exam. The chapter ends with a one-page decision memo. The expected outcome is **not yet — continue paper trading S1 until 20 closed trades**, because a 4–6-week holding period produces only about 3–10 closed trades by the end of January. Calendar facts for the week: Tue 26 Jan 2027 is the first day of the FOMC meeting (26–27 Jan; [OF-13](../04_resources_catalog.md#of-13)), and it is also the day of the first forced time-exit signals for December entries.

**Learning objectives:** LO1 — explain settlement cycles and the current US day-trading rule status; LO2 — interpret backtest and paper statistics with their sampling error; LO6 — state in writing whether a result is evidence or noise; LO7 — measure the gap between paper and backtest results; LO9 — state the base rates honestly and what they imply for you; LO10 — complete the go-live checklist and decide go (micro-size) / not yet / no.
**Milestone:** Final report (`ex12`), completed [go-live checklist](../10_go_live_checklist.md), final exam (pass mark 24/30), decision memo.
**Difficulty:** Intermediate
**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L64 — Honest performance report | 80 | 10 |
| L65 — Regulation awareness | 85 | 0 |
| L66 — German tax awareness (module) | 85 | 0 |
| L67 — Broker selection for Germany | 87 | 8 |
| L68 — Base rates revisited; micro-live or "not yet" plan | 85 | 25 |
| L69 — Project 5: final report, go-live checklist, final exam | 170 | 0 |
| L70 — Decision memo and next steps | 30 | 12 |
| **Total** | **622** | **55** |

### Read this first: honesty notes
These points repeat Chapter 1 on purpose. The full version, with sources, is in [11_base_rates_and_risks.md](../11_base_rates_and_risks.md).
- **Base rates.** In large studies, most active retail traders did worse than the market or lost money. The fifth of 66,465 US households that traded most earned 11.4 % a year, while the market earned 17.9 % ([PA-01](../04_resources_catalog.md#pa-01)). Of the Brazilian futures day traders who kept going for 300 days or more, 97 % lost money ([PA-03](../04_resources_catalog.md#pa-03)).
- **Edges decay.** Published stock-return predictors earned 58 % less after publication ([PA-20](../04_resources_catalog.md#pa-20)).
- **No leverage.** On margin you can lose more than 100 % of your own money, and the broker can sell your securities without contacting you ([OF-03](../04_resources_catalog.md#of-03); [OF-04](../04_resources_catalog.md#of-04)). This plan uses no leverage, in paper or live. Paper accounts can have margin switched on ([PF-01](../04_resources_catalog.md#pf-01)), so ignore any buying power above your $5,000 notional.
- **Paper trading flatters you.** Simulated fills ignore market impact, slippage from latency, regulatory fees and dividends ([PF-01](../04_resources_catalog.md#pf-01)). Paper losses also carry no real emotional cost.
- **Too few trades.** About 3–10 closed trades by the end of January is far too few to prove anything.
- **Not trading is a valid outcome.** You may conclude that you should not trade real money. That result is respected.
- **No predictions.** Every backtest and paper number in this chapter describes the past under stated assumptions.
- **Education, not advice.** This is not financial, tax or legal advice. For your situation, consider a licensed adviser and a German tax professional (Steuerberater).

The decision criteria are in [10_go_live_checklist.md](../10_go_live_checklist.md).

## Lesson 64 — Honest performance report
**Objective:** Write a performance report that sets backtest, validation and paper results side by side, states how much could be luck, and lists what the numbers leave out.
**Learning outcomes:** LO2, LO6, LO7
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 25 min):** [PA-16](../04_resources_catalog.md#pa-16) "The Deflated Sharpe Ratio", David H. Bailey & Marcos López de Prado, *Journal of Portfolio Management* 40(5), 2014 — section "A Numerical Example", about 10 min — http://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf — free; plus [PF-01](../04_resources_catalog.md#pf-01) Alpaca "Paper Trading" — section "Paper vs Live", about 5 min — https://docs.alpaca.markets/us/docs/paper-trading — free; plus [BK-09](../04_resources_catalog.md#bk-09) *Advances in Financial Machine Learning*, López de Prado — Ch. 14 §§14.1–14.4 (pp. 195–198), about 10 min — ISBN 9781119482086 — paid ($54.99 hardcover); free legal route: library
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** [`ex09_paper_vs_backtest.py`](../exercises/ex09_paper_vs_backtest.py) Parts A–D with `--journal <your CSV>`. It writes `output/ex09_paper_stats.json`, including the 90 % bootstrap range for your number of trades. Then run [`ex12_final_report.py`](../exercises/ex12_final_report.py) Part A — Load earlier results; Part B — Automatic go-live items; Part C — Write the report, which writes `output/final_report.md`. `ex12` needs `ex06`, `ex08` and `ex09` outputs, so run those first. Self-check: `SELF-CHECK PASSED: ex12`. With the sample journal the outcome must read "not yet".
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): stops vs closes, equity and peak, earnings dates. Make sure every closed trade has `fill_price`, `exit_price`, `fees` and `rule_followed` filled in before you run `ex09`.
**Journal prompt (≈ 5 min):** Which sentence in your report would you most like to be true, and does the evidence actually support it?
**Total time:** 80 min   **Sources verified on:** 2026-11-18
**Suggested date:** Wed 20 Jan 2027

### Notes
An honest report says four things: what was tested, what happened, how much of it could be luck, and what was left out. `ex12` assembles one from your `ex06`, `ex08` and `ex09` outputs. Wherever it cannot judge, it writes `LEARNER TO COMPLETE`.

**1. Backtest next to its benchmark.** In the real-data run on 2026-11-18, S1 with costs returned +93.5 % from 2005 to 2026-11-17: CAGR 3.1 %, Sharpe 0.40, maximum drawdown −17.0 %, 624 trades. SPY buy-and-hold returned +804.5 % over the same period, with a −55.2 % drawdown. Your numbers will change as the data change. Report both columns. S1's worst drawdown was far smaller, and its total return was far lower.

**2. How convincing is it?** The deflated Sharpe ratio corrects for the number of variants tried and for non-normal returns ([PA-16](../04_resources_catalog.md#pa-16)). In the paper's worked example, a Sharpe ratio of 2.5 from five years of daily data, found after many trials, deflates to only a 90 % probability that the true Sharpe is above zero, so it fails a 95 % test. S1's DSR in the same run was 0.87 after 12 trials. That is below 0.95, so the result is not convincing. Write that sentence in the report.

**3. Paper vs backtest.** Expect three kinds of gap:
- **Fills.** Alpaca's simulator ignores market impact, slippage from latency, queue position, regulatory fees and dividends, and it fills orders partially at random 10 % of the time ([PF-01](../04_resources_catalog.md#pf-01)).
- **Income.** The backtest uses prices adjusted for splits and dividends ([TL-02](../04_resources_catalog.md#tl-02)), but the paper account pays no dividends ([PF-01](../04_resources_catalog.md#pf-01)). Paper results therefore miss income that the backtest counts.
- **Sample size.** `ex09` Part C places your paper mean R inside the bootstrap distribution of backtest trades. With 3–10 closed trades the 90 % range is wide, so "consistent with the backtest" is the most you can say. That is not evidence of an edge.

**4. Process.** Report adherence %, the average fill vs the planned entry, and the realised drawdown. On the fictional sample journal, 9 closed trades and 83.3 % adherence give "not yet", and `ex12` asserts exactly that.

Wording rules:
- Use the past tense for every result. No "will".
- Put the limitations next to the numbers: a survivorship-biased universe ([TL-21](../04_resources_catalog.md#tl-21)), free adjusted data, no simulated earnings rule, stops checked on closes.
- Never present a backtest or paper number as a forecast.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, *Quantitative Trading* — Ch. 5 "Why Does Actual Performance Diverge from Expectations?" (pp. 104–107), about 10 min — paid; free legal route: library.

## Lesson 65 — Regulation awareness
**Objective:** State which US and EU rules affect this plan, which do not, and which change on known dates in 2027.
**Learning outcomes:** LO1, LO10
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [OF-05](../04_resources_catalog.md#of-05) FINRA Regulatory Notice 26-10 — title, summary and effective dates, about 2 min — https://www.finra.org/rules-guidance/notices/26-10 — free; [OF-06](../04_resources_catalog.md#of-06) FINRA "Understanding the New Intraday Margin Requirements" — whole article, about 8 min — https://www.finra.org/investors/insights/intraday-margin-requirements — free; [OF-19](../04_resources_catalog.md#of-19) Regulation (EU) No 1286/2014 (PRIIPs) — Recital 7, Art. 5(1), Art. 13(1), about 10 min — https://eur-lex.europa.eu/eli/reg/2014/1286/oj/eng — free; [OF-20](../04_resources_catalog.md#of-20) Interactive Brokers FAQ on EEA retail access to US ETFs, about 3 min — https://www.interactivebrokers.com/support/faq/content/options-eea-uk-retail-clients-691845113 — free (broker source); [OF-22](../04_resources_catalog.md#of-22) ESMA "One year to go for T+1 settlement" — first two paragraphs, about 4 min — https://www.esma.europa.eu/press-news/esma-news/one-year-go-t1-settlement-regulatory-framework-complete-now-lets-make-it — free; [OF-17](../04_resources_catalog.md#of-17) BaFin CFD guidelines (German) — introductory list of conditions, about 8 min — https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Auslegungsentscheidung/WA/ae_200901_Leitlinien_CFD_Allgeminvfg.html — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** Written task, no script: add a table "Rules that apply to me" to your trading plan (Lesson 43). Columns: rule, source ID, does it affect S1 paper?, would it affect micro-live?, date to recheck. Rows: FINRA intraday margin (PDT replacement), PRIIPs and US ETFs, US T+1, EU T+1, BaFin CFD restrictions, broker licence check. Self-check: every row has a source ID, and both 2027 dates are present (11 Oct 2027 for EU T+1, 20 Oct 2027 for the end of the FINRA phase-in).
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). For each position filled on Thu 10 Dec 2026, check whether its next earnings date falls before Tue 26 Jan 2027. If it does, the earnings rule applies first: exit before earnings unless the position is ≥ +1R.
**Journal prompt (≈ 5 min):** Which of these rules would most likely have caught you out if you had opened a live account without reading them?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Thu 21 Jan 2027

### Notes
This lesson builds awareness. It is not legal advice. Four sets of rules touch your plan.

**1. US day-trading rules (PDT).**
- **What changed.** FINRA adopted new intraday margin standards that replace the day-trading margin rules in full, including the "pattern day trader" label and the $25,000 minimum equity ([OF-05](../04_resources_catalog.md#of-05); [OF-06](../04_resources_catalog.md#of-06)).
- **Phase-in.** The new rules took effect on 4 June 2026, but firms may phase them in until 20 October 2027. During the transition a given broker may still apply the old PDT rules ([OF-05](../04_resources_catalog.md#of-05)).
- **Margin minimums.** Under the new standards, $2,000 equity is still the minimum for margin trading, and 25 % maintenance margin applies throughout the trading day ([OF-06](../04_resources_catalog.md#of-06)).
- **What it means for S1.** Very little: you hold for weeks, trade in cash, and use no margin.
- **Why margin stays off.** Margin can lose you more than you put in ([OF-03](../04_resources_catalog.md#of-03)).
- **Recheck.** Check your broker's status before October 2027.

**2. PRIIPs and US ETFs.**
- **The rule.** Under the EU PRIIPs Regulation, a key information document (KID) must be drawn up before a packaged product is made available. It must be given to a retail investor in good time before they are bound ([OF-19](../04_resources_catalog.md#of-19) Art. 5(1), Art. 13(1)).
- **Shares are exempt.** Shares held directly are not PRIIPs ([OF-19](../04_resources_catalog.md#of-19) Recital 7), so US stocks are unaffected.
- **US ETFs are blocked.** US ETF issuers typically publish no KID. Brokers therefore block EEA retail clients from buying US-domiciled ETFs such as SPY; the usual alternatives are EU-domiciled UCITS ETFs ([OF-20](../04_resources_catalog.md#of-20); [OF-21](../04_resources_catalog.md#of-21)).
- **SPY in this plan.** SPY is only a data series for the regime filter. You never buy it.

**3. Settlement.**
- **US.** US trades have settled T+1 since 28 May 2024: sell on Tuesday, settled on Wednesday ([OF-07](../04_resources_catalog.md#of-07); [OF-08](../04_resources_catalog.md#of-08)).
- **EU.** The EU moves to T+1 on 11 October 2027. Until then EU trades settle T+2, so a German account trading on a German venue runs on a different cycle from US trades ([OF-22](../04_resources_catalog.md#of-22)).

**4. BaFin.**
- **CFD conditions.** In Germany, CFDs may be sold to retail clients only if five conditions are met: a leverage limit, margin close-out protection, negative-balance protection, no bonuses, and a risk warning that states the provider's own loss rate ([OF-17](../04_resources_catalog.md#of-17)).
- **ESMA's warning.** ESMA's standard warning said that between 74 % and 89 % of retail CFD accounts lose money ([OF-15](../04_resources_catalog.md#of-15)).
- **This plan.** It uses no CFDs or other leveraged products.
- **Check the firm.** Before you open any account, look the firm up in BaFin's company database and check for a complete imprint ([OF-18](../04_resources_catalog.md#of-18)).

Keep a dated list of these rules. Two of them change on known dates in 2027.

## Lesson 66 — German tax awareness (module)
**Objective:** Explain how German flat-rate tax treats share gains and losses, including the FX effect, at an awareness level.
**Learning outcomes:** LO10
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 30 min):** [OF-30](../04_resources_catalog.md#of-30) Finanzverwaltung NRW — both pages: "Sparer-Pauschbetrag, Freistellungsauftrag…" and "Verluste aus Kapitalvermögen" (German), about 8 min — https://www.finanzamt.nrw.de/steuerinfos/privatpersonen/einkuenfte-aus-kapitalvermoegen/sparerpauschbetrag-freistellungsauftrag — free; [OF-23](../04_resources_catalog.md#of-23) EStG § 20 — Abs. 2 Satz 1 Nr. 1, Abs. 4, Abs. 6, Abs. 9 (German), about 15 min — https://www.gesetze-im-internet.de/estg/__20.html — free; [OF-24](../04_resources_catalog.md#of-24) EStG § 32d — Abs. 1, about 5 min — https://www.gesetze-im-internet.de/estg/__32d.html — free; [OF-27](../04_resources_catalog.md#of-27) Bayerisches Landesamt für Steuern — note on the repealed loss-offset limit, first section, about 2 min — https://www.finanzamt.bayern.de/Informationen/Aktuelles/Gesetzliche_Aenderungen/default.php?f=LfSt — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** Hand calculation, on paper or in a Python cell. The exchange rates are hypothetical, not forecasts. Fees are ignored, and no church tax is assumed.
- (a) Buy 10 shares at $100 when €1 = $1.10. Sell them at $100 when €1 = $1.00. What is the taxable gain in euros?
- (b) In one year: share gains €1,800, share losses €400, interest €50, full €1,000 allowance unused. What tax is due at 25 % plus 5.5 % Solidaritätszuschlag?
- (c) In one year: share losses €600, no share gains, interest €200. What tax is due, and what happens to the loss?

Self-check: (a) €90.91 gain on a zero dollar gain. (b) €450 taxable, €118.69 tax. (c) €0 tax; the €600 share loss is carried forward and can only offset future share gains.
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): stops vs closes, equity and peak, earnings dates. Add a note to each closed trade's journal row: the exit date is the date that would matter for a tax-year cut-off.
**Journal prompt (≈ 5 min):** In example (a), a sale with no dollar gain still produced a taxable euro gain. How would you explain that to a friend in two sentences?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Fri 22 Jan 2027

### Notes
**Module notice.** This lesson is a module to replace if your tax residency changes. It covers a private investor who is tax-resident in Germany and holds shares as private assets. If you move abroad, replace this lesson with Tier 1 sources for your new country. This is awareness only, not tax advice. For your own case, ask a Steuerberater or a Lohnsteuerhilfeverein.

**What is taxed.**
- **Share gains are capital income.** Gains from selling shares count as capital income ([OF-23](../04_resources_catalog.md#of-23) § 20 Abs. 2 Satz 1 Nr. 1).
- **How the gain is computed.** Gain = sale proceeds − costs directly tied to the sale − acquisition cost (§ 20 Abs. 4 Satz 1).
- **FIFO.** For shares in collective custody, the first shares bought count as the first sold (Satz 7).
- **Holding period.** Nothing in the rules summarised here depends on how long you held the shares.

**The FX effect.** For trades not in euros, the proceeds are converted at the sale date and the cost at the purchase date (§ 20 Abs. 4 Satz 1; [OF-23](../04_resources_catalog.md#of-23)). So USD/EUR moves change your taxable gain even when the dollar price has not moved. In exercise (a), the cost is $1,000 / 1.10 = €909.09 and the proceeds are $1,000 / 1.00 = €1,000, a €90.91 gain. If the euro had risen to $1.25 instead, the proceeds would be €800, a €109.09 share loss.

**Rate.**
- **Flat rate.** Capital income is taxed at a flat 25 % ([OF-24](../04_resources_catalog.md#of-24) § 32d Abs. 1). German banks withhold it as Kapitalertragsteuer ([OF-25](../04_resources_catalog.md#of-25) § 43a Abs. 1).
- **Solidaritätszuschlag.** It adds 5.5 % of that tax ([OF-26](../04_resources_catalog.md#of-26)), giving 26.375 % before church tax.
- **Church tax.** It applies only to members of a tax-collecting religious community. It is withheld automatically with the flat tax ([OF-28](../04_resources_catalog.md#of-28)), and the 25 % is reduced by 25 % of the church tax due ([OF-24](../04_resources_catalog.md#of-24)).
- **Günstigerprüfung.** If your personal income-tax rate is lower than 25 %, you can request a Günstigerprüfung in your tax return (§ 32d Abs. 6; [OF-24](../04_resources_catalog.md#of-24)).

**Allowance.**
- **Amount.** The Sparer-Pauschbetrag is €1,000 per person per year, or €2,000 for spouses assessed jointly.
- **No actual expenses.** You cannot deduct actual expenses instead.
- **At source.** A Freistellungsauftrag at your bank applies the allowance before tax is withheld ([OF-23](../04_resources_catalog.md#of-23) § 20 Abs. 9; [OF-30](../04_resources_catalog.md#of-30)).

**Losses.**
- **Share-loss ring-fence.** Losses from selling shares can only offset gains from selling shares (§ 20 Abs. 6 Satz 4), so banks keep a separate share-loss pot.
- **No offset against salary.** Capital losses cannot offset salary, and unused losses carry forward ([OF-23](../04_resources_catalog.md#of-23); [OF-30](../04_resources_catalog.md#of-30)).
- **What the bank does.** Your bank offsets losses within the year and carries the rest forward. On request it issues a loss certificate, which you need to offset losses across banks. The request is irrevocable and must reach the bank by 15 December ([OF-25](../04_resources_catalog.md#of-25)).
- **Derivatives.** The old €20,000 limit on derivative losses was repealed ([OF-27](../04_resources_catalog.md#of-27)). It does not matter here, because this plan uses no derivatives.

**Gaps in this plan's research.**
- **Wash sales.** This plan found no verified source on any German equivalent of the US wash-sale rule. Do not assume either way.
- **Foreign brokers.** German paying agents withhold the tax for you ([OF-25](../04_resources_catalog.md#of-25)). How to declare income from a broker that does not withhold is covered in Lesson 67 only as far as the verified sources go.

## Lesson 67 — Broker selection for Germany
**Objective:** Compare German-resident broker options on licence, protection, fees, FX, tax handling and S1 order types, using only sourced facts.
**Learning outcomes:** LO1, LO10
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 32 min):** [PF-15](../04_resources_catalog.md#pf-15) Interactive Brokers Ireland "Commissions Stocks" — "UNITED STATES" table and the Fixed examples, about 8 min — https://www.interactivebrokers.ie/en/pricing/commissions-stocks.php — free; [PF-43](../04_resources_catalog.md#pf-43) Scalable Capital "Gebühren" (German) — order-fee rows, plus [PF-44](../04_resources_catalog.md#pf-44) Scalable factsheet pp. 1–2, about 10 min — https://de.scalable.capital/trading-gebuehren ; https://media.scalable.capital/documents/sc-factsheet-de.pdf — free; [PF-36](../04_resources_catalog.md#pf-36) Trade Republic press release, 2 Jul 2026 (German), about 5 min — https://assets.traderepublic.com/assets/files/PressRelease_Webtrading_DE_DE.pdf — free; [PF-41](../04_resources_catalog.md#pf-41) Trade Republic "Informationsbogen für den Einleger", about 3 min — https://assets.traderepublic.com/assets/files/TradeRepublic_InformationsbogenfuerdenEinleger.pdf — free; [OF-18](../04_resources_catalog.md#of-18) BaFin "Vorsicht vor betrügerischen Handelsplattformen" (German) — the checklist, about 6 min — https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/finanzbetrug-erkennen/anlagebetrug/betruegerische-handelsplattformen/betruegerische-handelsplattformen.html — free. Brokers' own pages carry a conflict of interest.
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** Build a fee table for one micro-live round trip on a €250 position (the 20 % cap on €1,250), using the verified fees in the Notes. Express fees in R, where 1 R = 0.5 % × €1,250 = €6.25. Use a hypothetical €1 = $1.10 for IBKR. Leave FX and spread as "not verified" where they were not verified. Self-check: Trade Republic Bestpreis €2 → 0.32 R; Direktpreis €4 → 0.64 R; Scalable FREE on EIX €1.98 → 0.32 R; Scalable on Xetra €3.98 → 0.64 R; IBKR Fixed USD 2 ≈ €1.82 → 0.29 R.
**Trading practice (≈ 15 min):** Weekend (markets closed). Do the weekly review per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). List the positions whose 30-trading-day limit ends at the close of Tue 26 Jan 2027.
**Journal prompt (≈ 5 min):** Which unverified item (FX cost, order types, tax handling) would you have to clear up with a broker before you could even consider a live account?
**Total time:** 87 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sat 23 Jan 2027

### Notes
This is an awareness lesson. You are not opening a live account in this chapter. Compare brokers on six criteria, and use only facts you can source. Fees and conditions change, so recheck them on the day you decide.

**1. Licence and protection.**
- **Check the licence.** Look any firm up in BaFin's company database and check for a complete imprint ([OF-18](../04_resources_catalog.md#of-18)).
- **Trade Republic.** Its statutory deposit sheet says cash deposits are protected by the Entschädigungseinrichtung deutscher Banken up to €100,000 per depositor ([PF-41](../04_resources_catalog.md#pf-41)).
- **Scalable Capital.** Scalable Capital Bank GmbH is a credit institution supervised by BaFin, with deposit protection listed at €100,000 on the FREE plan ([PF-44](../04_resources_catalog.md#pf-44)).
- **What it covers.** Deposit protection covers cash, not falling share prices.

**2. Order fees and venues.**

| Broker | Verified fee per order | Venues |
|---|---|---|
| Trade Republic | Bestpreis €1 (default; executed against Trade Republic, plus third-party costs and spreads); Direktpreis €2 | Direktpreis: a choice of 30 exchanges, including Xetra, NYSE and Nasdaq ([PF-36](../04_resources_catalog.md#pf-36)) |
| Scalable Capital | €0.99 on EIX (FREE); €0 on EIX from €250 with PRIME+ (€4.99 a month); €1.99 on gettex and Xetra | German venues only ([PF-43](../04_resources_catalog.md#pf-43); [PF-44](../04_resources_catalog.md#pf-44)) |
| Interactive Brokers Ireland | Fixed: USD 0.005 per share, min USD 1, max 1 % of trade value | US exchanges ([PF-15](../04_resources_catalog.md#pf-15)) |

**3. FX.**
- **Why it matters.** You hold euros, and US stocks are priced in dollars.
- **What was verified.** IBKR lists spot-currency conversion at 0.08–0.20 bps of trade value; its minimum charge was not checked ([PF-15](../04_resources_catalog.md#pf-15)).
- **What was not verified.** The FX cost of Trade Republic's Direktpreis on US venues, and how Scalable prices US stocks in euros.
- **Tax link.** FX also moves your taxable gain (Lesson 66).

**4. Tax handling.**
- **"Steuereinfach" brokers.** Trade Republic and Scalable both state that they withhold German flat-rate tax and accept a Freistellungsauftrag ([PF-39](../04_resources_catalog.md#pf-39); [PF-46](../04_resources_catalog.md#pf-46)).
- **Foreign brokers.** A foreign broker that is not a German paying agent may withhold nothing, which leaves the declaration to you. This plan's sources on how that works for specific foreign brokers are only Partially verified ([05_platform_comparison.md](../05_platform_comparison.md)). Ask the broker and a tax adviser.

**5. S1 order types.** S1 needs a DAY limit entry and a GTC stop. This plan verified both only for the Alpaca paper account ([PF-02](../04_resources_catalog.md#pf-02)). Confirm them for US stocks at any live broker.

**6. US ETFs.** EEA retail clients cannot buy US-domiciled ETFs directly (Lesson 65; [OF-20](../04_resources_catalog.md#of-20)).

**Fees at micro size.** The backtest assumed $1 per order plus 10 bps slippage per fill. On a $1,000 position that is about $4 per round trip, or about 0.11 R at $37.50 risk. At micro-live size, 1 R is only €6.25, so fixed fees alone cost 0.29–0.64 R per round trip before spread and FX (see the exercise). The real-data backtest's expectancy was +0.18 R after costs, which implies roughly 0.29 R before costs. That is arithmetic on a past illustration, not a forecast. Even so, the message is plain: at micro size, fees can more than cancel the historical edge. A micro-live account is an experiment in execution and emotions, not a test of profitability.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, *Quantitative Trading* — Ch. 4 "Choosing a Brokerage or Proprietary Trading Firm" (pp. 85–87), about 8 min. US-centric, so read it for the criteria, not the names. Paid; free legal route: library.

## Lesson 68 — Base rates revisited; micro-live or "not yet" plan
**Objective:** Restate the base rates in your own words, apply the go-live defaults, and write either a micro-live plan or a concrete "not yet" plan.
**Learning outcomes:** LO9, LO10
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 30 min):** [PA-03](../04_resources_catalog.md#pa-03) "Day trading for a living?", Chague, De-Losso & Giovannetti — abstract, plus [PA-04](../04_resources_catalog.md#pa-04) "Day-trading stocks for a living?", Chague & Giovannetti — abstract, about 5 min together — https://ideas.repec.org/p/fgv/eesptd/525.html ; https://periodicos.fgv.br/rbfin/article/view/81949 — free; [PA-02](../04_resources_catalog.md#pa-02) "The cross-section of speculator skill", Barber, Lee, Liu & Odean — 1. Introduction (re-read), about 15 min — https://faculty.haas.berkeley.edu/odean/papers/day%20traders/The%20Cross-Section%20of%20Speculator%20Skill.pdf — free; [OF-16](../04_resources_catalog.md#of-16) ESMA "Product Intervention Analysis: measures on CFDs" — §2.2, about 10 min — https://www.esma.europa.eu/sites/default/files/library/esma50-162-215_product_intervention_analysis_cfds.pdf — free (2018; historical evidence)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** Draft the outcome section of [10_go_live_checklist.md](../10_go_live_checklist.md) for yourself. (1) Tick or leave open each go-live default, with a number next to each one. (2) Write the "not yet" plan with dates. (3) Write the micro-live plan as a conditional: €1,250, 0.5 % risk = €6.25 per trade, max 3 positions, and the scale, pause and stop rules. Then add the fee check from Lesson 67. Self-check: if closed paper trades < 20, your outcome reads "not yet".
**Trading practice (≈ 15 min):** Weekend (markets closed). Per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): prepare the forced time exits. For each position filled on Thu 10 Dec 2026 that is still open, write the planned exit (signal at the close of Tue 26 Jan 2027, fill at the open of Wed 27 Jan 2027).
**Journal prompt (≈ 5 min):** If a friend showed you your own evidence, about 3–10 paper trades and a backtest DSR below 0.95, what would you advise them?
**Total time:** 85 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sun 24 Jan 2027

### Notes
Lesson 5 showed the base rates before you had any data of your own. Look at them again now that you have a backtest, a validation report and a handful of paper trades.

What the studies found:
- **US households.** Among 66,465 US discount-broker households (1991–1996), the fifth that traded most earned 11.4 % a year, while the market earned 17.9 % ([PA-01](../04_resources_catalog.md#pa-01)).
- **Taiwan.** In Taiwan (1992–2006), fewer than 1 % of day traders could predictably earn positive abnormal returns after fees ([PA-02](../04_resources_catalog.md#pa-02)).
- **Brazil, futures.** In Brazil, 97 % of those who day-traded equity futures for at least 300 days lost money, and only 0.4 % earned more than a bank teller ([PA-03](../04_resources_catalog.md#pa-03)).
- **Brazil, stocks.** Of 98,378 people who started day-trading stocks in 2013–2016, 127 averaged more than R$100 a day in gross profit over more than 300 days ([PA-04](../04_resources_catalog.md#pa-04)).
- **CFDs.** ESMA found that a clear majority of retail CFD investors lose money ([OF-16](../04_resources_catalog.md#of-16)).
- **Edge decay.** Published predictors earned 26 % less out-of-sample and 58 % less after publication ([PA-20](../04_resources_catalog.md#pa-20)).

**What this implies for you.** Most traders in these studies traded very actively or used leverage, while S1 trades a few times a month, long-only, with no leverage. That difference is not evidence that your odds are better. It means the direct evidence about traders like you is thin, and your own evidence is thinner still. The honest working assumption is that your edge after costs is near zero until a much longer record says otherwise.

**The decision rule** (defaults from [10_go_live_checklist.md](../10_go_live_checklist.md)):
- ≥ 90% of exercises done; final exam ≥ 24/30.
- Per-trade risk ≤ 0.75%; heat ≤ 4%; kill-switch −10%.
- ≥ 20 closed paper trades with rule adherence ≥ 90%. This is expected to *not* be met by L70, so the default outcome is "not yet — continue paper trading S1 until 20 closed trades".
- Micro-live plan: 25% of intended capital (€1,250), risk 0.5% per trade, max 3 positions. Scale to 50% only after 20 live trades with adherence ≥ 90% and drawdown < 10%. Pause at −10% from peak; stop and do a full review at −20%.
- Outcomes: `go (micro-size)` / `not yet` / `no`.

**The "not yet" plan.** The backtest averaged about 28 trades a year (624 in about 22 years). At that pace, 20 closed trades would take about eight to nine months. Treat that only as a rough guide.
1. Keep paper trading S1 unchanged. The next rebalance signal is Mon 08 Feb 2027.
2. Do the weekly review, and rerun `ex09` and `ex10` with your journal every 5 closed trades.
3. At 20 closed trades, rerun `ex12` and the checklist.
4. Before any live step, recheck fees, the FINRA phase-in (which ends 20 Oct 2027; [OF-05](../04_resources_catalog.md#of-05)) and the tax module.

`no` is also a respected outcome. Deciding not to trade real money after this work is a result, not a failure.

### Optional deep dive
[BK-11](../04_resources_catalog.md#bk-11) Kahneman, *Thinking, Fast and Slow* — Ch. 23 "The Outside View" (pp. 281–291), about 25 min. It explains base-rate thinking for exactly this kind of decision. Paid (£16.99 paperback, Penguin UK); free legal route: library.

## Lesson 69 — Project 5: final report, go-live checklist, final exam
**Objective:** Produce the final report, complete the go-live checklist honestly, and pass the final exam.
**Learning outcomes:** LO6, LO7, LO10
**Difficulty:** Intermediate
**Notes (≈ 10 min):** see below
**Read (≈ 0 min):** none required (project day)
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 135 min):** About 20 min: in `trading-plan/exercises`, run [`ex06_backtest_v1.py`](../exercises/ex06_backtest_v1.py), [`ex08_validation.py`](../exercises/ex08_validation.py), [`ex09_paper_vs_backtest.py`](../exercises/ex09_paper_vs_backtest.py) `--journal <your CSV>` and [`ex12_final_report.py`](../exercises/ex12_final_report.py), in real mode. About 35 min: replace every `LEARNER TO COMPLETE` in `output/final_report.md`. About 35 min: complete [10_go_live_checklist.md](../10_go_live_checklist.md) item by item, with evidence. About 45 min: the [final exam](../09_quizzes_and_answer_keys.md#final-exam), closed-book, 30 questions. Self-check: `SELF-CHECK PASSED: ex12`; the report contains no "will" about results; you scored ≥ 24/30, or you noted the LOs to revisit.
**Trading practice (≈ 15 min):** Daily monitoring per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md). Confirm the list of positions that reach their 30-trading-day limit at tomorrow's close, and check that none of them has earnings before then.
**Journal prompt (≈ 10 min):** Which checklist item did you most want to tick but could not? What exactly would it take to tick it honestly?
**Total time:** 170 min   **Sources verified on:** 2026-11-18
**Suggested date:** Mon 25 Jan 2027

### Notes
Project 5 has three parts. Do them in this order, so that the exam does not colour how you judge the evidence.

**1. Final report.** `ex12` Part A loads `ex06_metrics.json`, `ex08_validation.json` and `ex09_paper_stats.json`. If any is missing it stops and names it. Part B scores the three items it can compute, using the defaults from the checklist: at least 20 closed paper trades, rule adherence of at least 90 %, and the kill-switch not hit. Part C writes `output/final_report.md`. If any computed item fails, the outcome line reads "not yet". Complete the manual items and section 5 ("What I learned and what I will do next") using the wording rules from Lesson 64: past tense, limitations next to every number, no forecasts. Remember that `ex09`'s kill-switch flag uses realised equity only. Check your full daily equity record from Lesson 60 as well.

**2. Go-live checklist.** Open [10_go_live_checklist.md](../10_go_live_checklist.md) and work through every item with a number or a document next to it:
- exercises done (%) and the exam score;
- your written plan (Lesson 43) and risk rules v2 (Lesson 62);
- per-trade risk, heat and kill-switch values;
- backtest with costs, out-of-sample data and walk-forward, with limitations stated;
- closed paper trades and adherence;
- paper vs backtest (`ex09` percentile and range);
- your worst-case drawdown, stated in euros, in money you could afford to lose entirely;
- broker, fees, regulation and tax researched (Lessons 65–67);
- a micro-live plan written as a conditional.

If any item fails, the outcome is "not yet", with the next steps from Lesson 68. With about 3–10 closed trades, the 20-trade item fails for almost everyone. That is the expected result, not a personal shortfall. Choose "no" if the work convinced you that trading real money is not for you. Base rates and the cost arithmetic from Lesson 67 are good reasons ([11_base_rates_and_risks.md](../11_base_rates_and_risks.md)).

**3. Final exam.** 30 questions across LO1–LO10, three per outcome. The pass mark is 24/30, the go-live default. Take it closed-book in about 45 minutes, then mark it with the answer key. For every question you missed, write the LO and the lesson to revisit. A score below 24 does not end the course. It adds study items to your "not yet" plan.

This is education, not advice. Nothing in the report or the checklist tells you to trade real money.

## Lesson 70 — Decision memo and next steps
**Objective:** Record your decision, its evidence and its review date in a one-page memo, and process the first forced time exits.
**Learning outcomes:** LO9, LO10
**Difficulty:** Beginner
**Notes (≈ 5 min):** see below
**Read (≈ 0 min):** none
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 10 min):** Write the one-page decision memo using the template in the Notes, and save it next to `output/final_report.md`. Self-check: the memo names exactly one outcome (`go (micro-size)` / `not yet` / `no`), cites at least three numbers from your report, and gives a dated next review.
**Trading practice (≈ 10 min):** Per [07_paper_trading_protocol.md](../07_paper_trading_protocol.md): after today's close, the 30-trading-day limit ends for every position filled on Thu 10 Dec 2026 (counting with 25 Dec, 01 Jan and 18 Jan closed; [OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)). Place the exit orders for the open of Wed 27 Jan 2027 and log them. Note in the journal that 26–27 Jan is an FOMC meeting ([OF-13](../04_resources_catalog.md#of-13)).
**Journal prompt (≈ 5 min):** What would have to be true in six months for you to change your decision?
**Total time:** 30 min   **Sources verified on:** 2026-11-18
**Suggested date:** Tue 26 Jan 2027

### Notes
The course ends with a written decision, not a feeling. Keep the memo to one page.

#### Decision memo — template
1. **Decision:** `go (micro-size)` / `not yet` / `no`, with the date.
2. **Evidence:** the checklist results with numbers: closed paper trades, adherence %, exam score, backtest DSR, and paper mean R with its bootstrap range.
3. **What the evidence cannot tell me:** for example, "with N closed trades I cannot tell skill from luck", or "the backtest universe is survivorship-biased".
4. **What would change my mind:** for example, 20 closed paper trades with adherence ≥ 90 % and results inside the backtest's range.
5. **Risk if I ever go live:** the micro-live limits (€1,250, 0.5 % risk, max 3 positions; pause at −10 %, stop and fully review at −20 %), and the worst case in euros that I accept losing entirely.
6. **Next review date**, and my signature.

#### Next steps on the paper calendar
- **Wed 27 Jan 2027:** time exits fill at the open. This is also the second day of the FOMC meeting ([OF-13](../04_resources_catalog.md#of-13)). Record the actual fills and R, then update `ex09`.
- **Mon 08 Feb 2027:** next S1 rebalance signal. A name that left on a time exit may re-enter if it is still in the top 5.
- **Mon 15 Feb 2027:** NYSE closed (Washington's Birthday; [OF-09](../04_resources_catalog.md#of-09); [OF-11](../04_resources_catalog.md#of-11)).
- **16–17 Mar 2027:** next FOMC meeting ([OF-13](../04_resources_catalog.md#of-13)).
- **Every 5 closed trades:** rerun `ex09` and `ex10`. At 20, rerun `ex12` and the checklist.
- **Before Oct 2027:** recheck the FINRA phase-in (ends 20 Oct 2027; [OF-05](../04_resources_catalog.md#of-05)) and EU T+1 (11 Oct 2027; [OF-22](../04_resources_catalog.md#of-22)).
- **If you move abroad:** replace the tax module (Lesson 66).

Whatever you chose, you now have something most of the traders in the base-rate studies lacked: a written process, a journal, and a habit of checking evidence before trusting it ([11_base_rates_and_risks.md](../11_base_rates_and_risks.md)). None of that is a guarantee of anything, and it is not advice. Deciding not to trade real money remains a valid result.

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) Chan, *Quantitative Trading* — Ch. 8 "Conclusion", including "Next Steps" (pp. 193–198), about 12 min. Paid; free legal route: library.
