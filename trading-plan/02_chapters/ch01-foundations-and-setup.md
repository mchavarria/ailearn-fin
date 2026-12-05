# Chapter 1 — Foundations & setup

## Overview
This chapter covers how markets work before any strategy work begins. You follow an order from your click to settlement. You learn which order types S1 uses and why, and what a trade really costs a German resident buying US stocks. You also learn why this course uses no margin or leverage, and what the research says about how retail traders actually do. The chapter ends with a working Python environment, an opened paper account (no trades yet), a first glossary and Quiz 1. No real money is involved at any point, and none is ever required.

**Learning objectives:** LO1 — explain how an order travels, the four core order types, time-in-force, spread, slippage, gaps and T+1 settlement; LO5 — set up the reproducible Python environment the backtests will use; LO7 — open the paper account that the paper-trading process will run on; LO9 — state the base rates for retail traders honestly and what they imply for you
**Milestone:** `ex01` prints `SELF-CHECK PASSED: ex01`; a paper account exists with $5,000 (or the $5,000 notional rule is written down); glossary v1 is written; Quiz 1 is done.
**Difficulty:** Beginner
**Time summary:**

| Lesson | Core min | Optional min |
|---|---|---|
| L1 How a trade travels | 60 | 30 |
| L2 Order types, time-in-force, gaps | 75 | 12 |
| L3 Costs | 65 | 25 |
| L4 Margin, leverage, short selling | 68 | 10 |
| L5 Base rates and styles | 75 | 18 |
| L6 Project + Quiz 1 | 153 | 20 |
| L7 Light review | 25 | 0 |
| **Total** | **521** | **115** |

### Honesty ground rules (apply to the whole course)
- **Base rates are poor.** Most retail active traders studied by researchers did worse than the market after costs, and very few showed lasting skill ([PA-01](../04_resources_catalog.md#pa-01), [PA-02](../04_resources_catalog.md#pa-02), [PA-03](../04_resources_catalog.md#pa-03), [OF-15](../04_resources_catalog.md#of-15)). Lesson 5 has the numbers.
- **Edges decay.** Published return predictors earned 58 % less after publication ([PA-20](../04_resources_catalog.md#pa-20)).
- **No leverage.** This plan uses cash only. On margin you can lose more than you deposit ([OF-03](../04_resources_catalog.md#of-03)). Using leverage would be your own explicit choice, outside this plan.
- **Paper trading flatters you.** Simulated fills ignore market impact and some costs ([PF-01](../04_resources_catalog.md#pf-01)), and paper losses do not hurt.
- **Not trading is a valid outcome.** You may finish this course and decide not to trade real money. That is a respected result.
- **Education, not advice.** Nothing here is financial, tax or legal advice. For your own situation, consider a licensed advisor and a German tax professional (Steuerberater).
- **No predictions.** Backtest and paper results describe the past under stated assumptions. They never predict the future.

The full discussion is in [11_base_rates_and_risks.md](../11_base_rates_and_risks.md).

## Lesson 1 — How a trade travels: exchanges, brokers, market makers, routing, T+1
**Objective:** Trace a stock order from your click to settlement, and name who does what at each step.
**Learning outcomes:** LO1
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 25 min):** [OF-08](../04_resources_catalog.md#of-08) *Understanding Settlement Cycles*, FINRA — "The T+1 Standard" (about 5 min) — <https://www.finra.org/investors/insights/understanding-settlement-cycles> — free; [OF-09](../04_resources_catalog.md#of-09) *Holidays & Trading Hours*, NYSE — "Trading Hours – NYSE" (about 5 min) — <https://www.nyse.com/markets/hours-calendars> — free; [BK-17](../04_resources_catalog.md#bk-17) *Principles of Finance*, Dahlquist & Knight (OpenStax) — §1.5 "Markets and Participants", pp. 21–23 (about 10 min) — <https://assets.openstax.org/oscms-prodcms/media/documents/principles-finance_-_WEB.pdf> — free (CC BY-NC-SA); [OF-07](../04_resources_catalog.md#of-07) *SEC Finalizes Rules to Reduce Risks in Clearance and Settlement*, SEC — whole press release (about 4 min) — <https://www.sec.gov/newsroom/press-releases/2023-29> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** Pen and paper, settlement-date drill. Assume that settlement days are the NYSE trading days, which is a simplification. Use the [OF-09](../04_resources_catalog.md#of-09) holiday table to write the settlement date for purchases made on Tue 24 Nov 2026, Wed 25 Nov 2026, Thu 24 Dec 2026 and Thu 31 Dec 2026. Then sketch the five hops of the figure below for one limit buy of 10 shares. Self-check: Wed 25 Nov, Fri 27 Nov, Mon 28 Dec 2026, Mon 04 Jan 2027.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** Which step of the order's path did you not know about before today? What could go wrong at that step for a small retail account?
**Total time:** 60 min   **Sources verified on:** 2026-11-18
**Suggested date:** Wed 18 Nov 2026

### Notes
An order passes through several hands before you own anything.

1. **You** choose the stock, quantity, order type, price and time-in-force (Lesson 2).
2. Your **broker** checks your cash and routes the order. A broker acts as your agent: it earns a commission and does not take the other side of the trade. A **dealer** or **market maker** trades as principal: it takes the other side and earns the bid-ask spread ([CO-04](../04_resources_catalog.md#co-04), [CO-01](../04_resources_catalog.md#co-01)).
3. The order is executed on an **exchange**, on another trading venue, or against a market maker. The broker decides where to send it. BK-17 §1.5 gives the vocabulary for these participants ([BK-17](../04_resources_catalog.md#bk-17)).
4. Within seconds you get a **fill report**: price, quantity and time.
5. The trade is **cleared and settled**, which means cash and shares actually change hands. Since 28 May 2024, the standard US cycle has been **T+1**: settlement happens one business day after the trade date. A stock sold on Tuesday settles on Wednesday ([OF-07](../04_resources_catalog.md#of-07), [OF-08](../04_resources_catalog.md#of-08)). The SEC shortened the cycle to reduce risk in clearance and settlement ([OF-07](../04_resources_catalog.md#of-07)). The EU moves to T+1 on 11 October 2027; until then, EU trades settle T+2 ([OF-22](../04_resources_catalog.md#of-22)).

![How a stock order travels: you, broker, execution venue, clearing, settlement at T+1](../images/order-lifecycle.svg)

*Schematic, hand-drawn SVG. It is not a description of any specific broker's routing.*

**Market hours.** The NYSE core session runs from 9:30 a.m. to 4:00 p.m. ET. Nasdaq also lists pre-market trading from 4:00 a.m. and after-hours trading until 8:00 p.m. ET ([OF-09](../04_resources_catalog.md#of-09), [OF-12](../04_resources_catalog.md#of-12)). German time is usually six hours ahead of ET; check the offset around clock changes. S1 places its orders before the open and lets them work during the regular session, so you never need to watch the market live.

**Holidays in the paper-trading window.** The NYSE is closed on Thu 26 Nov 2026, Fri 25 Dec 2026, Fri 01 Jan 2027, Mon 18 Jan 2027 and Mon 15 Feb 2027. It closes early, at 1:00 p.m. ET, on Fri 27 Nov and Thu 24 Dec 2026. There is no early close on 31 Dec 2026 ([OF-09](../04_resources_catalog.md#of-09), [OF-10](../04_resources_catalog.md#of-10), [OF-11](../04_resources_catalog.md#of-11)).

**Why this matters to you.**
- Each step can add cost: the spread, the commission, FX conversion, and slippage against the price you expected (Lesson 3).
- Settlement decides when the proceeds of a sale are really yours.
- A paper account only simulates steps 3–5. Lesson 5 explains what that simulation leaves out.

### Optional deep dive
[CO-04](../04_resources_catalog.md#co-04) Open Yale ECON 252 (Shiller), Lecture 21: Ch2 "Brokers vs. Dealers" [00:05:50–00:12:25] and Ch5–Ch6 on electronic trading, instabilities and payment for order flow [00:36:15–00:59:14] (about 30 min; free, with transcript). It was recorded in 2011, so it predates T+1.

## Lesson 2 — Order types, time-in-force and gaps
**Objective:** Choose between market, limit, stop and stop-limit orders, and predict what each one does when a price gaps.
**Learning outcomes:** LO1
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 35 min):** [OF-02](../04_resources_catalog.md#of-02) *Understanding Order Types – Investor Bulletin*, SEC Office of Investor Education — whole bulletin (about 15 min) — <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14> — free; [PF-02](../04_resources_catalog.md#pf-02) *Placing Orders*, Alpaca — "Order Types" and "Time in Force" (about 20 min) — <https://docs.alpaca.markets/us/docs/orders-at-alpaca> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 25 min):** Order-scenario worksheet on paper. S1 signal close $100.00. (a) What is the entry limit? (b) The next open is $100.20: does the order fill? (c) The stock instead opens at $101.10 and trades between $100.80 and $102 all day: does it fill? (d) You hold from $100.50 with a stop at $95.50, so 1R = $5.00 per share, and the stock gaps open at $90.00. Where does a stop fill, roughly, and what is the result in R? What does a stop-limit with a $94.50 limit do? Self-check: (a) $100.50; (b) fills at $100.50 or better; (c) no fill, the DAY order expires and the trade is skipped; (d) the stop fills near $90, about (90 − 100.50)/5 = −2.1R; the stop-limit does not fill and you still hold the stock.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** Would you rather miss a trade (unfilled limit) or overpay for it (market order)? Would you rather exit at a bad price (stop) or risk not exiting (stop-limit)? Why?
**Total time:** 75 min   **Sources verified on:** 2026-11-18
**Suggested date:** Thu 19 Nov 2026

### Notes
Four order types cover almost everything in this course ([OF-01](../04_resources_catalog.md#of-01), [OF-02](../04_resources_catalog.md#of-02)):

| Order | What it promises | What it does not promise |
|---|---|---|
| Market | Prompt execution | The price |
| Limit | The price: buy at the limit or lower, sell at the limit or higher | That it fills at all |
| Stop (stop-loss) | Becomes a market order once the stop price is reached | The exit price; the fill can differ a lot from the stop |
| Stop-limit | Becomes a limit order once the stop price is reached | Execution; if the price moves past the limit, it may never fill |

**Time-in-force** sets how long an order stays live. Unless you choose otherwise, an order is a Day order and generally cancels at the end of regular trading hours. A good-til-cancelled (GTC) order lasts until it fills or you cancel it, up to the broker's own time limit ([OF-02](../04_resources_catalog.md#of-02)). Alpaca offers `day`, `gtc`, `opg`, `cls`, `ioc` and `fok`, and cancels GTC orders automatically 90 days after they are created ([PF-02](../04_resources_catalog.md#pf-02)). S1 holds a position for at most 30 trading days, so the 90-day limit never matters.

**Gaps.** A gap is an open far from the previous close, usually caused by news outside trading hours, such as an earnings report. No trades happen at the prices in between, so no order can fill there.

![A gap through a stop: the stop order fills near $90, the stop-limit order with a $94 limit stays unfilled](../images/stop-vs-stop-limit-gap.svg)

*Illustrative numbers in a hand-drawn SVG. Not market data.*

The figure shows the trade-off. A stop gets you out, but at a worse price than planned, so the loss is bigger than 1R. A stop-limit protects the price but can leave you holding a falling stock. When exiting, getting out matters more than the exact price, so S1 uses plain stop orders. A stop is a trigger, not a guaranteed exit price ([OF-02](../04_resources_catalog.md#of-02)).

**How S1 uses these orders** (full rules in [07_paper_trading_protocol.md](../07_paper_trading_protocol.md)):
- "Entry: a limit order at signal close × 1.005, DAY time-in-force, placed before the next open; unfilled → skip."
- "Initial stop: entry − 2.5 × ATR(20), as a GTC stop order."

The entry limit caps the price you pay at 0.5 % above the signal close. The cost is that a stock gapping up by more than that is missed. S1 accepts this on purpose rather than chasing the price. Because the stop is GTC, you do not have to re-enter it every day. Alpaca's broker documentation shows both order types in the same API you will use from Lesson 22 ([PF-02](../04_resources_catalog.md#pf-02)).

### Optional deep dive
[CO-04](../04_resources_catalog.md#co-04) Open Yale ECON 252, Lecture 21, Ch4 "Market Orders, Limit Orders, and Stop Orders" [00:24:28–00:36:15] (about 12 min; free). It covers the limit-order book but not stop-limit orders or time-in-force.

## Lesson 3 — Costs: spread, commission, FX, slippage, liquidity
**Objective:** Estimate the full round-trip cost of a $1,000 US stock trade and express it as a fraction of 1R.
**Learning outcomes:** LO1
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 20 min):** [OF-02](../04_resources_catalog.md#of-02) *Understanding Order Types – Investor Bulletin*, SEC — "Market Order" examples (about 5 min) — <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14> — free; [PF-15](../04_resources_catalog.md#pf-15) *Commissions Stocks*, Interactive Brokers Ireland — "UNITED STATES" table, third-party fees and Fixed examples (about 10 min) — <https://www.interactivebrokers.ie/en/pricing/commissions-stocks.php> — free; [PF-43](../04_resources_catalog.md#pf-43) *Gebühren*, Scalable Capital — order-fee rows (about 5 min, German) — <https://de.scalable.capital/trading-gebuehren> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 30 min):** Cost drill for a $1,000 position (20 shares at $50). (a) IBKR Fixed commission per order and per round trip; (b) slippage at 10 bps per fill, as assumed in [`config.py`](../exercises/finlearn/config.py); (c) the round trip at Scalable FREE on EIX, in €; (d) (a) + (b) as a percentage of the position and in R, with 1R = $37.50 (0.75 % of $5,000). Self-check: (a) $0.10 at the per-share rate, so the $1.00 minimum applies, $2.00 round trip; (b) $1.00 per fill, $2.00 round trip; (c) €1.98; (d) $4.00 = 0.40 % ≈ 0.11R.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** If your round-trip costs are about 0.11R per trade, how much edge per trade does S1 need before it is worth doing at all?
**Total time:** 65 min   **Sources verified on:** 2026-11-18
**Suggested date:** Fri 20 Nov 2026

### Notes
A trade costs more than the commission on your statement. There are five parts.

1. **Commission.** IBKR Ireland's Fixed plan charges USD 0.005 per share per order, with a minimum of USD 1.00 and a maximum of 1 % of trade value. Its Tiered plan charges USD 0.0035 per share (minimum USD 0.35) plus exchange, clearing and regulatory fees ([PF-15](../04_resources_catalog.md#pf-15)). Scalable Capital FREE charges €0.99 per trade on the European Investor Exchange and €1.99 on gettex or Xetra. PRIME+ costs €4.99 a month and charges €0 on EIX for orders of €250 or more ([PF-43](../04_resources_catalog.md#pf-43), [PF-44](../04_resources_catalog.md#pf-44)). For small orders the minimum fee dominates.
2. **Spread.** You buy at the ask and sell at the bid, so a round trip costs about one spread.
3. **Slippage** is the gap between the price you expected and your actual fill. A market order can execute well away from the last price you saw ([OF-02](../04_resources_catalog.md#of-02)). The exercises assume 10 bps per fill plus $1 per order ([`config.py`](../exercises/finlearn/config.py)). These are assumptions. Lesson 47 tests them against your paper fills.
4. **Liquidity.** Thinly traded stocks have wider spreads and more slippage. That is one reason S1 trades only 40 large US companies.
5. **FX.** Your money is in euros, and US stocks trade in dollars.

**FX in practice.**
- *Conversion cost.* Buying on a US exchange means converting EUR to USD. IBKR's overview lists spot-FX commissions of 0.08–0.20 bps of trade value ([PF-15](../04_resources_catalog.md#pf-15)); check at signup whether a minimum charge applies. Converting back after a sale costs again.
- *Currency risk.* If the dollar falls 5 % against the euro, a US stock that is flat in dollars has lost 5 % in euros.
- *Tax.* German tax measures gains in euros. The purchase is converted at the purchase-date rate and the sale at the sale-date rate, so currency moves change your taxable gain ([OF-23](../04_resources_catalog.md#of-23)). Lesson 66 covers tax and Lesson 67 compares brokers.

**Why the paper account is $5,000 USD.** Your realistic capital is €5,000. The exercises and the paper account use a **$5,000 USD notional** instead and ignore FX on purpose, to keep the arithmetic simple ([`config.py`](../exercises/finlearn/config.py)). As a result, paper results leave out conversion costs and currency swings. Remember this when you compare paper results with real money.

**Why costs matter.** In Barber and Odean's 1991–1996 data, a round trip above $1,000 cost about 3 % in commissions plus 1 % in spread. Before costs, frequent traders did about as well as infrequent ones. After costs, they earned 11.4 % a year against 18.5 % ([PA-01](../04_resources_catalog.md#pa-01)). Commissions are much lower today, but costs still grow with every trade you make.

### Optional deep dive
- [BK-05](../04_resources_catalog.md#bk-05) *Quantitative Trading*, Chan, rev. 2nd ed. — Ch.2 "How Will Transaction Costs Affect the Strategy?" (pp. 24–26) and Ch.5 "Minimizing Transaction Costs" (pp. 101–103) (about 15 min). ISBN 9781394378043; paperback $28.00 (Wiley); free route: a library.
- [CO-04](../04_resources_catalog.md#co-04) ECON 252, Lecture 21, Ch7 on the bid-ask spread [00:59:14–01:09:22] (about 10 min; free): why dealers need a spread.

## Lesson 4 — Margin, leverage and short selling (awareness only)
**Objective:** Explain how margin and short selling work, compute a margin call by hand, state the current PDT rule status, and say why this course uses no leverage.
**Learning outcomes:** LO1, LO9
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 33 min):** [OF-03](../04_resources_catalog.md#of-03) *Investor Bulletin: Understanding Margin Accounts*, SEC — whole bulletin (about 15 min) — <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-29> — free; [OF-04](../04_resources_catalog.md#of-04) *Margin Accounts*, FINRA — whole page (about 10 min) — <https://www.finra.org/investors/investing/investment-accounts/brokerage-accounts/margin-accounts> — free; [OF-06](../04_resources_catalog.md#of-06) *Understanding the New Intraday Margin Requirements*, FINRA — whole article (about 8 min) — <https://www.finra.org/investors/insights/intraday-margin-requirements> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** Margin worked example. You put in $5,000, borrow $5,000 and buy $10,000 of stock. For price falls of 20 %, 30 % and 40 %, compute the market value, your equity, the equity ratio (equity ÷ market value) and the loss as a percentage of your own money. Mark where the 25 % FINRA minimum and a 30 % house requirement are breached. Compare with a cash account. Self-check: −20 % → $8,000, $3,000, 37.5 %, −40 %; −30 % → $7,000, $2,000, 28.6 % (below 30 %, above 25 %), −60 %; −40 % → $6,000, $1,000, 16.7 % (below both), −80 %. The cash account loses 20 %, 30 % and 40 %.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** How would you feel getting a margin call during a 30 % fall? What would you be tempted to do?
**Total time:** 68 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sat 21 Nov 2026

### Notes
A **margin account** lets you borrow from your broker, using your securities as collateral. The main rules ([OF-03](../04_resources_catalog.md#of-03), [OF-04](../04_resources_catalog.md#of-04)):
- Regulation T lets you borrow up to 50 % of the purchase price.
- FINRA requires a deposit of at least $2,000 (or 100 % of the purchase price, if that is less) before you trade on margin.
- Your equity must stay at least 25 % of the market value (maintenance margin). Many firms require 30–40 %.

If your equity falls below the requirement, you get a **margin call**, and the firm can sell your securities without contacting you first ([OF-04](../04_resources_catalog.md#of-04)). On margin, you can lose more than 100 % of the money you put in ([OF-03](../04_resources_catalog.md#of-03)).

**Leverage multiplies every move.** Say you put in $5,000 and borrow $5,000. A 30 % fall in a $10,000 position leaves $7,000 of stock against a $5,000 loan. Your equity is $2,000: you have lost 60 % of your own money. Your equity ratio is 28.6 %, already below a 30 % house requirement. The exercise continues this example.

**Short selling** means borrowing shares, selling them, and hoping to buy them back cheaper later. It is done through a margin account ([OF-04](../04_resources_catalog.md#of-04)). A stock's price has no upper limit, so the loss on a short position has no upper limit either.

**The PDT rule has changed.** Under the old pattern-day-trader (PDT) rule, frequent day trading in a margin account required $25,000 of equity. FINRA has adopted new intraday margin standards that replace the day-trading margin rules completely, including the PDT designation and the $25,000 minimum. The new standards took effect on 4 June 2026, but firms may phase them in until 20 October 2027. Your broker may therefore still apply the old PDT rules during the transition ([OF-05](../04_resources_catalog.md#of-05), [OF-06](../04_resources_catalog.md#of-06)). Under the new rules, $2,000 of equity is still the minimum for margin trading, and the 25 % maintenance requirement applies throughout the trading day ([OF-06](../04_resources_catalog.md#of-06)). None of this affects S1: it holds positions for weeks, buys only, and uses no margin, so it never day trades.

**Why this course uses no leverage.**
- Losses grow with leverage, and margin calls force you to sell at the worst moment.
- Leveraged retail products have poor track records. ESMA's mandatory warning says that 74–89 % of retail CFD accounts lose money ([OF-15](../04_resources_catalog.md#of-15)).
- Your paper account will still show margin buying power, because Alpaca enables margin and short selling in paper accounts and does not simulate borrow fees ([PF-01](../04_resources_catalog.md#pf-01)). Ignore that buying power. Size every trade from $5,000 of cash, as [07_paper_trading_protocol.md](../07_paper_trading_protocol.md) requires.

This plan never recommends leverage. If you ever choose to use it, that is your own explicit decision outside this plan, and it needs separate research.

### Optional deep dive
[CO-04](../04_resources_catalog.md#co-04) ECON 252, Lecture 4, Ch5 "Leverage and the Trade-Off between Risk and Return" [00:29:41–00:39:55] (about 10 min; free).

## Lesson 5 — Base rates, trading styles, and education not advice
**Objective:** Summarise what research shows about retail trader outcomes and state honestly what it implies for your own odds.
**Learning outcomes:** LO9
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 40 min):** [PA-01](../04_resources_catalog.md#pa-01) *Trading Is Hazardous to Your Wealth*, Barber & Odean (J. Finance 2000) — Abstract and Introduction, pp. 773–775, incl. Fig. 1 (about 15 min) — <https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf> — free; [PA-02](../04_resources_catalog.md#pa-02) *The cross-section of speculator skill*, Barber, Lee, Liu & Odean (J. Financial Markets 2014) — Abstract and 1. Introduction, pp. 1–4 (about 20 min) — <https://faculty.haas.berkeley.edu/odean/papers/day%20traders/The%20Cross-Section%20of%20Speculator%20Skill.pdf> — free; [PA-03](../04_resources_catalog.md#pa-03) *Day trading for a living?*, Chague, De-Losso & Giovannetti — abstract (about 3 min) — <https://ideas.repec.org/p/fgv/eesptd/525.html> — free; [OF-15](../04_resources_catalog.md#of-15) ESMA CFD renewal notice — Annex Section E (about 2 min) — <https://www.esma.europa.eu/sites/default/files/library/esma35-43-1912_cfd_renewal_3_-_notice_en.pdf> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 20 min):** Write a half-page base-rate memo. Include (1) the three numbers you found most sobering, each with its catalog ID; (2) how S1 differs from the groups studied (holding period, leverage, trading frequency); (3) the evidence you would want before risking real money. Keep it, because you will reread it in Lesson 68. Self-check: every number matches its source, and the memo names at least one way the studies may not apply to you and one way they still do.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** What result at the end of this course would make you decide *not* to trade real money? Write it down now, before you have any results.
**Total time:** 75 min   **Sources verified on:** 2026-11-18
**Suggested date:** Sun 22 Nov 2026

### Notes
**Trading styles.** Day traders close every position before the market closes. Swing traders hold for days to weeks. Investors hold for years. S1 sits in between: it holds each position for at most 30 trading days (about six weeks), trades a few times a month, and uses no leverage.

**What research says about retail traders.**
- *US households, 1991–1996.* Among 66,465 households at a large discount broker, the fifth that traded most earned 11.4 % a year, while the market earned 17.9 %. The average household turned over 75 % of its portfolio each year and earned 16.4 % after costs ([PA-01](../04_resources_catalog.md#pa-01)).
- *Taiwan day traders, 1992–2006.* About 450,000 people day-traded in an average year. Fewer than 1 %, about 4,000 a year, could predictably earn positive abnormal returns after fees ([PA-02](../04_resources_catalog.md#pa-02)).
- *Brazil.* Among people who day-traded equity futures for at least 300 days, 97 % lost money. Only 0.4 % earned more than a bank teller's wage of about US$54 a day ([PA-03](../04_resources_catalog.md#pa-03)).
- *EU leveraged products.* ESMA's mandatory warning says that 74–89 % of retail CFD accounts lose money. In Germany, BaFin also requires each provider to publish its own loss rate ([OF-15](../04_resources_catalog.md#of-15), [OF-17](../04_resources_catalog.md#of-17)).

**Why edges decay.** Across 97 published return predictors, returns were 26 % lower out of sample and 58 % lower after publication ([PA-20](../04_resources_catalog.md#pa-20)). Crowding, costs and changes in market conditions then wear down what is left. Chapter 4 returns to this.

**What this implies for you.** These studies cover day traders, frequent traders and CFD users. None of them tests a slow, long-only rule like S1, and that difference is real. But their common lessons still apply: costs and turnover eat returns, lasting skill is rare, and published edges shrink. A sensible starting assumption is that you have **no edge after costs** until evidence shows otherwise. This course will not produce that evidence. S1 will close only a handful of paper trades by Lesson 70, and Lesson 12 shows why that is far too few.

**Paper trading has limits.** Alpaca's paper fills ignore market impact, slippage from latency, queue position, regulatory fees and dividends ([PF-01](../04_resources_catalog.md#pf-01)). Losing paper money also does not feel like losing real money.

**Ground rules.**
- Deciding not to trade real money is a valid, respected result of this course.
- This is education, not financial, tax or legal advice. For your own situation, consider a licensed advisor and a German tax professional (Steuerberater).
- No backtest or paper result in this course is a prediction.

The full discussion, with more sources, is in [11_base_rates_and_risks.md](../11_base_rates_and_risks.md).

### Optional deep dive
[BK-05](../04_resources_catalog.md#bk-05) *Quantitative Trading*, Chan — Ch.2 "How to Identify a Strategy that Suits You" (pp. 14–20, about 18 min): matching a trading style to your working hours and capital. Paid ($28.00 paperback, Wiley); free route: a library.

## Lesson 6 — Project: environment, paper account, glossary v1, Quiz 1
**Objective:** Get a working Python environment that passes `ex01`, open the paper account, write glossary v1 and take Quiz 1.
**Learning outcomes:** LO5, LO7
**Difficulty:** Beginner
**Notes (≈ 10 min):** see below
**Read (≈ 38 min):** [TL-27](../04_resources_catalog.md#tl-27) uv docs, Astral — "Installing uv" (Standalone installer, Homebrew) and "Working on projects" (Project structure, Managing dependencies, Running commands) (about 20 min) — <https://docs.astral.sh/uv/getting-started/installation/> and <https://docs.astral.sh/uv/guides/projects/> — free; [TL-28](../04_resources_catalog.md#tl-28) *Python Interactive window*, VS Code docs — "Jupyter code cells" and "Using the Python Interactive window" (about 10 min) — <https://code.visualstudio.com/docs/python/jupyter-support-py> — free; [PF-01](../04_resources_catalog.md#pf-01) *Paper Trading*, Alpaca — whole page (about 8 min) — <https://docs.alpaca.markets/us/docs/paper-trading> — free
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 95 min):** (1) Install uv and run [`ex01_setup_check.py`](../exercises/ex01_setup_check.py) Part A — Versions, Part B — Load SPY and Part C — Plot, first with `--synthetic` and then on real data (about 30 min). Expected output: `output/ex01_spy.png` and the line `SELF-CHECK PASSED: ex01`. (2) Open the paper account as described in [05_platform_comparison.md](../05_platform_comparison.md) (about 25 min). (3) Write glossary v1 (about 20 min). (4) Take Quiz 1 in [09_quizzes_and_answer_keys.md](../09_quizzes_and_answer_keys.md), closed book, and mark it with the answer key (about 20 min).
**Trading practice (≈ 0 min):** none. Open the account only; the first paper trades come in Lesson 22 under [07_paper_trading_protocol.md](../07_paper_trading_protocol.md).
**Journal prompt (≈ 10 min):** Which setup step took longest, and why? Which Quiz 1 answers did you get wrong, and which lesson do they point back to?
**Total time:** 153 min   **Sources verified on:** 2026-11-18
**Suggested date:** Mon 23 Nov 2026

### Notes
#### Step 1 — Python environment
Install uv with Homebrew (`brew install uv`) or with the standalone installer on the uv page ([TL-27](../04_resources_catalog.md#tl-27)). Then, from the repository root:

```sh
cd trading-plan/exercises
uv sync
uv run python ex01_setup_check.py --synthetic
uv run python ex01_setup_check.py
```

`uv sync` builds `.venv` from `uv.lock`, which pins exact package versions and belongs in version control. `.python-version` selects Python 3.12. Before every `uv run`, uv checks that the environment still matches the lockfile ([TL-27](../04_resources_catalog.md#tl-27)).

What to expect:
- Part A prints the library versions.
- Part B prints the last rows of SPY and the number of bars.
- Part C saves `output/ex01_spy.png` on a log scale.
- The last line reads `SELF-CHECK PASSED: ex01`.

Real mode downloads Yahoo data through yfinance. That data is for personal use only, so never share the cached files ([TL-01](../04_resources_catalog.md#tl-01), [TL-03](../04_resources_catalog.md#tl-03)). If the download fails, the script stops with an error rather than switching to fake data, and you can rerun it with `--synthetic` ([exercises README](../exercises/README.md)).

For cell mode, open the `exercises` folder in VS Code, select the `.venv` interpreter, and click **Run Cell** above any `# %%` line ([TL-28](../04_resources_catalog.md#tl-28)). `ipykernel`, which cell mode needs, is already a project dependency.

#### Step 2 — Paper account
Follow [05_platform_comparison.md](../05_platform_comparison.md). The primary choice is an Alpaca **Paper Only Account**. Alpaca says anyone, anywhere, can open one with just an email address, with no live account ([PF-01](../04_resources_catalog.md#pf-01)).
- A new paper account starts at $100k by default, and its balance cannot be changed after creation. Instead, you create a new paper account ([PF-01](../04_resources_catalog.md#pf-01)). Create one with $5,000 if the dialog offers that option, and confirm the amount at signup.
- If you cannot set $5,000, apply the platform rule: "If virtual capital cannot be set to $5,000, size every trade off a $5,000 notional tracked in the journal and ignore the excess buying power."
- Paper-only accounts get IEX market data only ([PF-01](../04_resources_catalog.md#pf-01), [PF-04](../04_resources_catalog.md#pf-04)).
- The backup and the spreadsheet fallback ([`paper_trading_fallback.xlsx`](../sheets/paper_trading_fallback.xlsx)) are described in 05.

#### Step 3 — Glossary v1
Write about 20 terms from Lessons 1–5 in your own words: bid, ask, spread, market order, limit order, stop order, stop-limit order, DAY, GTC, gap, slippage, commission, liquidity, settlement, T+1, margin, maintenance margin, margin call, short sale, leverage, base rate, paper trading. Then compare your definitions with [12_glossary.md](../12_glossary.md) and fix any that differ.

#### Step 4 — Quiz 1
Take [Quiz 1](../09_quizzes_and_answer_keys.md) closed book in 20 minutes. If you score 8/10 or more, move on. Otherwise, reread the lessons behind the questions you missed.

### Optional deep dive
[BK-12](../04_resources_catalog.md#bk-12) *Python for Data Analysis*, 3rd ed., McKinney — Ch.1 §1.3 "Essential Python Libraries" and §1.6 "Navigating This Book" (about 20 min; free online at <https://wesmckinney.com/book/>). Skip §1.4, because this course uses uv instead of Miniconda.

## Lesson 7 — Light review
**Objective:** Close the gaps from Quiz 1 and confirm that your setup still works.
**Learning outcomes:** LO1, LO9
**Difficulty:** Beginner
**Notes (≈ 5 min):** see below
**Read (≈ 0 min):** none
**Watch / Listen (optional, ≈ 0 min):** none
**Exercise (≈ 15 min):** Rerun `uv run python ex01_setup_check.py --synthetic`; it should still pass. Redo the Quiz 1 questions you missed without the answer key, then check them. Add any missing terms to your glossary.
**Trading practice (≈ 0 min):** none. Paper trading starts in Lesson 22 ([07_paper_trading_protocol.md](../07_paper_trading_protocol.md)).
**Journal prompt (≈ 5 min):** What I still don't understand from Chapter 1. List each item and the lesson you will reread for it.
**Total time:** 25 min   **Sources verified on:** 2026-11-18
**Suggested date:** Tue 24 Nov 2026

### Notes
Use this checklist. If you cannot answer an item in a sentence or two, reread the lesson in brackets.

- **Order path (L1).** You → broker → venue or market maker → clearing → settlement. A broker acts as your agent; a dealer trades as principal and earns the spread ([CO-04](../04_resources_catalog.md#co-04)). US trades settle T+1, so a Tuesday sale settles on Wednesday ([OF-08](../04_resources_catalog.md#of-08)).
- **Calendar (L1).** The NYSE is closed on Thu 26 Nov 2026 and closes early at 1:00 p.m. ET on Fri 27 Nov ([OF-09](../04_resources_catalog.md#of-09)). Check that both dates are in your own calendar.
- **Orders (L2).** A market order promises execution but not the price. A limit order promises the price but not execution. A stop becomes a market order and can fill well below its trigger in a gap. A stop-limit may not fill at all ([OF-02](../04_resources_catalog.md#of-02)). S1 enters with a DAY limit at signal close × 1.005 and protects the position with a GTC stop.
- **Costs (L3).** Commission, spread, slippage, liquidity and FX. With IBKR Fixed pricing, small orders pay the USD 1.00 minimum ([PF-15](../04_resources_catalog.md#pf-15)). A $4 round trip is about 0.11R for a $37.50 risk.
- **FX (L3).** The paper account is a $5,000 USD notional standing in for €5,000. FX is ignored in paper but not in real life, including for tax ([OF-23](../04_resources_catalog.md#of-23)).
- **Margin (L4).** Losses can exceed your deposit ([OF-03](../04_resources_catalog.md#of-03)). FINRA's new intraday margin standards replace the PDT rule from 4 June 2026, with phase-in until 20 Oct 2027 ([OF-05](../04_resources_catalog.md#of-05)). S1 uses no margin and never day trades.
- **Base rates (L5).** The most active fifth of US households earned 11.4 % a year against 17.9 % for the market ([PA-01](../04_resources_catalog.md#pa-01)). Fewer than 1 % of Taiwan day traders predictably beat costs ([PA-02](../04_resources_catalog.md#pa-02)). 74–89 % of retail CFD accounts lose money ([OF-15](../04_resources_catalog.md#of-15)).
- **Setup (L6).** `ex01` passes, and the paper account exists at $5,000 or you have written down the $5,000 notional rule.

If you feel tempted to start trading now, reread Lesson 5. Chapters 2–3 come first because without statistics and position sizing, any trade is a guess. Remember: not trading real money is a valid outcome, and this course is education, not advice ([11_base_rates_and_risks.md](../11_base_rates_and_risks.md)).
