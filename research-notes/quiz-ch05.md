## Quiz 5 — Backtesting

Ten questions on Lessons 29–34. Work them without notes, then check the answers.

### Q1
yfinance `download(..., auto_adjust=True)` returns which of the following?

- A) Raw traded prices, plus a separate "Adj Close" column
- B) Open, High, Low and Close adjusted for splits and dividends, with no separate "Adj Close" column
- C) Prices adjusted for splits only
- D) Close prices only

<details><summary>Answer</summary>

**B.** With `auto_adjust=True`, all of Open, High, Low and Close are adjusted for splits and dividends, and there is no separate "Adj Close" column ([TL-02](04_resources_catalog.md#tl-02)). (Lesson 29)

</details>

### Q2
A stock pays a $0.50 dividend. The close on the day before the ex-date was $40.00. Using Yahoo's method, what multiplier is applied to earlier prices? What does an earlier close of $38.00 become?

<details><summary>Answer</summary>

Multiplier = 1 − 0.50 / 40.00 = **0.9875**. Adjusted price = 38.00 × 0.9875 = **$37.525** ([TL-05](04_resources_catalog.md#tl-05)). The adjusted $37.525 was never a traded price. (Lesson 29)

</details>

### Q3
Which of these backtest designs contains look-ahead bias?

- A) The signal is computed at the close of day t; the order fills at the open of day t+1
- B) The signal is computed at the close of day t; the order fills at that same close of day t
- C) The stop is checked at the close; a triggered stop exits at the next open
- D) ATR(20) is computed from the 20 bars up to and including day t, and used for an order on day t+1

<details><summary>Answer</summary>

**B.** It trades at the same closing price that produced the signal, before that price could have been known ([TL-21](04_resources_catalog.md#tl-21)). The S1 engine uses A and C. In vectorised code, forgetting `shift(1)` causes the same error. (Lessons 30, 32)

</details>

### Q4
Why is the S1 universe in `data/universe.csv` survivorship-biased?

- A) It contains too few sectors
- B) It is a list of today's large caps, so companies that shrank, merged or failed since 2005 are missing, and the backtest starts with future winners
- C) It contains SPY
- D) It uses adjusted prices

<details><summary>Answer</summary>

**B.** Backtesting today's survivors "most likely" beats the index, because laggards dropped out and winners were added ([TL-21](04_resources_catalog.md#tl-21)). A sample cut down to survivors can make performance look predictable when it is not ([TL-30](04_resources_catalog.md#tl-30)). Adjusted prices (D) are a separate issue. (Lesson 30)

</details>

### Q5
Using the course cost model ($1 commission per order, 10 bps slippage per fill), you buy 30 shares at a reference price of $100.00 and later sell at a reference price of $110.00. What are the fill prices, the net P&L, and the total cost compared with a cost-free trade?

<details><summary>Answer</summary>

- Buy fill = 100.00 × 1.001 = **$100.10**. Sell fill = 110.00 × 0.999 = **$109.89**.
- Gross P&L = 30 × (109.89 − 100.10) = 30 × 9.79 = $293.70. Net = 293.70 − 2 × $1 = **$291.70**.
- Cost-free P&L = 30 × 10 = $300. Total cost = **$8.30**, about 0.28 % of the $3,000 position.

(Lesson 31)

</details>

### Q6
A system wins 40 % of its trades with an average win of +2.0R and loses 60 % with an average loss of −1.0R. What is its expectancy per trade, and what is its payoff ratio?

<details><summary>Answer</summary>

Expectancy = 0.40 × 2.0 − 0.60 × 1.0 = **+0.20R** per trade. Payoff ratio = 2.0 / 1.0 = **2.0**. A win rate below 50 % can still give a positive expectancy when the payoff is large enough. In a small sample, the measured value can be far from the true one. (Lesson 33)

</details>

### Q7
In the reference run, S1 returned +93.5 % in total over about 21.9 years, with a maximum drawdown of −17.0 %. Estimate the CAGR and the Calmar ratio.

<details><summary>Answer</summary>

- CAGR = 1.935^(1/21.9) − 1. ln(1.935) ≈ 0.660, and 0.660 / 21.9 ≈ 0.0301, so e^0.0301 − 1 ≈ **3.1 % a year**.
- Calmar = 3.1 / 17.0 ≈ **0.18**.

These figures come from an illustrative backtest with a survivorship-biased universe. They are not a forecast. (Lessons 33, 34)

</details>

### Q8
A strategy's daily returns have a mean of 0.04 % and a standard deviation of 1.0 %. Using the course convention (rf = 0, 252 trading days), what is its annualised Sharpe ratio?

<details><summary>Answer</summary>

Sharpe = (0.0004 / 0.01) × √252 = 0.04 × 15.87 ≈ **0.63**. This matches `metrics.sharpe` and QuantConnect's 0 % risk-free default ([TL-26](04_resources_catalog.md#tl-26)). Simple √-of-time scaling is a shortcut: Lo shows it can mislead when returns are serially correlated ([PA-19](04_resources_catalog.md#pa-19)). (Lesson 33)

</details>

### Q9
Why does the course use its own event-driven loop (`run_s1`) for S1, and backtesting.py only for the one-asset check in `ex07`?

- A) backtesting.py cannot model commissions
- B) backtesting.py works on one asset at a time and does not really support stock picking or multi-asset rebalancing, which S1 needs
- C) backtesting.py always fills at the close
- D) Event-driven code is always more accurate than vectorised code

<details><summary>Answer</summary>

**B** ([TL-17](04_resources_catalog.md#tl-17)). backtesting.py does model commissions, and it fills at the next open by default, so A and C are wrong. D is wrong too: an event-driven loop with a bug is no better than vectorised code. Its advantage is handling stops, limit fills, cash and heat caps naturally. (Lesson 32)

</details>

### Q10
In the reference real-data run (2005-01-03 → 2026-11-17), S1 had a total return of +93.5 % and a max drawdown of −17.0 %. SPY buy-and-hold had +804.5 % and −55.2 %. Which statement is the honest reading? As a bonus, how large a gain does SPY need to recover from a −55.2 % drawdown?

- A) S1 is the better strategy because its drawdown was smaller
- B) S1 returned far less than SPY but fell much less. The lower drawdown came with lower exposure, the S1 numbers are probably flattered by survivorship bias, and neither result is a forecast
- C) S1 will beat SPY in the next bear market
- D) SPY will return +804.5 % over the next 22 years

<details><summary>Answer</summary>

**B.** Lower drawdown is not "better" by default. It was paid for with most of the return, and the comparison is not like-for-like in risk. C and D are predictions that no backtest supports.

Bonus: recovering from −55.2 % needs 1 / (1 − 0.552) − 1 = 1 / 0.448 − 1 ≈ **+123 %**. (Lesson 34)

</details>
