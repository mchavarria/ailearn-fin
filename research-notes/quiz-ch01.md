## Quiz 1 — Foundations & setup

Closed book, 20 minutes. Pass mark: 8/10. Lessons 1–6.

### Q1
(Lesson 2, multiple choice) You hold a stock bought at $60 with a sell **stop** order at $55. After bad news overnight, the stock opens at $50. What most likely happens?

a) The order fills at $55.
b) The order becomes a market order and fills near $50.
c) The order is cancelled because the price skipped $55.
d) The order stays open until the price returns to $55.

<details><summary>Answer</summary>

**b.** Once the stop price is reached, a stop order becomes a market order. The stop price is a trigger, not a guaranteed exit price, and the fill can differ a lot from it ([OF-02](04_resources_catalog.md#of-02)). In a gap, no trades happen between $55 and $50, so the fill comes near the open.

</details>

### Q2
(Lesson 2, multiple choice) Same situation, but you used a **stop-limit** order with a stop of $55 and a limit of $54. The stock opens at $50 and trades between $48 and $51 all day. What happens?

a) It fills at $54.
b) It fills near $50.
c) It is triggered, becomes a limit order to sell at $54 or better, and does not fill. You still hold the stock.
d) It is rejected at the open.

<details><summary>Answer</summary>

**c.** A stop-limit order becomes a limit order at the trigger. If the price moves past the limit, it may not execute at all ([OF-02](04_resources_catalog.md#of-02)). This is why S1 uses plain stop orders for exits: getting out matters more than the exact price.

</details>

### Q3
(Lesson 1, short calculation) You buy a US stock on Wed 25 Nov 2026. Under T+1, on what date does it settle? Assume settlement days are NYSE trading days.

<details><summary>Answer</summary>

**Fri 27 Nov 2026.** T+1 means one business day after the trade date ([OF-07](04_resources_catalog.md#of-07), [OF-08](04_resources_catalog.md#of-08)). Thu 26 Nov 2026 (Thanksgiving) is an NYSE holiday, so it is skipped ([OF-09](04_resources_catalog.md#of-09), [OF-10](04_resources_catalog.md#of-10)). Fri 27 Nov is an early-close day (1:00 p.m. ET), but it is still a trading day.

</details>

### Q4
(Lesson 2, short calculation) S1's entry rule is a "limit order at signal close × 1.005, DAY time-in-force, placed before the next open; unfilled → skip". The signal close is $80.00. (a) What is the limit price? (b) The stock opens at $81.00 and never trades at or below your limit. What happens to the order and to the trade?

<details><summary>Answer</summary>

(a) **$80.40** (80.00 × 1.005).
(b) The order does not fill. As a DAY order, it generally cancels at the end of regular trading hours ([OF-02](04_resources_catalog.md#of-02)). Under S1, an unfilled entry is simply skipped: you do not chase the price.

</details>

### Q5
(Lesson 3, short calculation) You buy 30 shares at $40 and later sell them at the same price. Use IBKR Ireland's Fixed plan (USD 0.005 per share, minimum USD 1.00, maximum 1 % of trade value per order) and assume slippage of 10 bps per fill. (a) What is the total round-trip cost in dollars? (b) What is it in R, if 1R = $37.50?

<details><summary>Answer</summary>

(a) Commission: 30 × 0.005 = $0.15, which is below the minimum, so you pay $1.00 per order, or $2.00 for the round trip ([PF-15](04_resources_catalog.md#pf-15)). Slippage: 10 bps of $1,200 = $1.20 per fill, or $2.40 for the round trip. **Total ≈ $4.40** (about 0.37 % of the position).
(b) 4.40 / 37.50 ≈ **0.12R**. Costs this size already eat a noticeable share of any edge.

</details>

### Q6
(Lesson 3, short answer) Name three ways the EUR/USD exchange rate affects a German resident who buys US stocks with euros.

<details><summary>Answer</summary>

1. **Conversion cost** each way. For example, IBKR lists spot-FX commissions of 0.08–0.20 bps of trade value ([PF-15](04_resources_catalog.md#pf-15)).
2. **Currency risk**: a stock that is flat in USD gains or loses value in EUR as the exchange rate moves.
3. **Tax**: German tax computes the gain in euros, converting the purchase at the purchase-date rate and the sale at the sale-date rate, so currency moves change the taxable gain ([OF-23](04_resources_catalog.md#of-23)).

The course's paper account uses a $5,000 USD notional and ignores FX for simplicity, so paper results leave out all three effects.

</details>

### Q7
(Lesson 4, short calculation) You deposit $4,000, borrow $4,000 on margin and buy $8,000 of stock. The price falls 25 %. (a) What is your equity? (b) What percentage of your own money have you lost? (c) Is your equity ratio above FINRA's 25 % maintenance minimum?

<details><summary>Answer</summary>

(a) The stock is worth $6,000 and the loan is $4,000, so equity is **$2,000**.
(b) You have lost $2,000 of $4,000: **−50 %**, twice the stock's fall.
(c) Equity ratio = 2,000 / 6,000 = **33.3 %**, above the 25 % FINRA minimum. Many firms require 30–40 %, so you are close to a margin call ([OF-03](04_resources_catalog.md#of-03), [OF-04](04_resources_catalog.md#of-04)).

</details>

### Q8
(Lesson 4, multiple choice) Which statement describes the US pattern-day-trader (PDT) rule as of November 2026?

a) Unchanged: $25,000 is still required for frequent day trading at every broker.
b) FINRA has adopted new intraday margin standards that replace the day-trading margin rules, including the PDT designation and the $25,000 minimum. They took effect on 4 June 2026, and firms may phase them in until 20 October 2027.
c) The PDT minimum was raised to $50,000.
d) Day trading is banned for retail accounts.

<details><summary>Answer</summary>

**b** ([OF-05](04_resources_catalog.md#of-05), [OF-06](04_resources_catalog.md#of-06)). During the phase-in, your broker may still apply the old rules. $2,000 of equity remains the minimum for margin trading ([OF-06](04_resources_catalog.md#of-06)). None of this affects S1: it holds positions for weeks, uses no margin and never day trades.

</details>

### Q9
(Lesson 5, multiple choice) Which statement matches the research cited in Lesson 5?

a) In Barber and Odean's US data, the most active fifth of households beat the market after costs.
b) In Taiwan, 1992–2006, fewer than 1 % of day traders could predictably earn positive abnormal returns after fees.
c) ESMA's warning says that 25–40 % of retail CFD accounts lose money.
d) Published return predictors became stronger after publication.

<details><summary>Answer</summary>

**b** ([PA-02](04_resources_catalog.md#pa-02)). The others are false:
- (a) The most active fifth earned 11.4 % a year against 17.9 % for the market ([PA-01](04_resources_catalog.md#pa-01)).
- (c) ESMA's warning says 74–89 % ([OF-15](04_resources_catalog.md#of-15)).
- (d) Predictor returns were 58 % lower after publication ([PA-20](04_resources_catalog.md#pa-20)).

</details>

### Q10
(Lessons 5–6, multiple choice, choose all that apply) According to Alpaca's documentation, which of these does Alpaca **paper** trading *not* account for?

a) Market impact of your orders
b) Dividends
c) Regulatory fees
d) Slippage due to latency
e) Matching marketable orders against the NBBO

Bonus: your new paper account shows $100,000 and margin buying power. What do you do?

<details><summary>Answer</summary>

**a, b, c and d** are not accounted for. **e** is how paper orders are filled: they fill once marketable, against the NBBO ([PF-01](04_resources_catalog.md#pf-01)). Paper results are therefore more optimistic than live results.

Bonus: an Alpaca paper balance cannot be changed after creation, so create a new paper account with $5,000 if the dialog allows it ([PF-01](04_resources_catalog.md#pf-01)). If it does not, follow the platform rule: size every trade off a $5,000 notional tracked in the journal and ignore the excess buying power. Never use the margin buying power.

</details>

### What I still don't understand
Write down every question you missed or guessed. For each, name the lesson you will reread and one sentence on what confused you.
