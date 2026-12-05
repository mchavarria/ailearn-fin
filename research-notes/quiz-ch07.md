## Quiz 7 — Process and execution

### Q1
S1 sizing (calculation). Equity is $5,000. A top-5 name has a signal close of $200.00 and an ATR(20) of $6.00. Work out: (a) the entry limit price, (b) the initial stop if the order fills at the limit, (c) the number of shares, and (d) the planned risk in dollars.

<details><summary>Answer</summary>

(a) Limit = 200.00 × 1.005 = **$201.00**.
(b) Stop distance = 2.5 × 6.00 = $15.00, so stop = 201.00 − 15.00 = **$186.00**.
(c) Risk rule: 0.75 % × 5,000 = $37.50 ÷ 15.00 = 2.5 → 2 shares. 20 % cap: 1,000 ÷ 201 = 4.97 → 4 shares. The smaller one wins: **2 shares**.
(d) Planned risk = 2 × 15.00 = **$30.00** (0.6 % of equity).

</details>

### Q2
In the real `ex05` run on data to 2026-11-17, LLY closed at $1,415.55 with an ATR(20) of $46.92. Why did S1 size it at 0 shares, and what does S1 tell you to do?

- A) Buy 1 share anyway, because it is in the top 5
- B) Skip it; one share breaks both the risk budget and the 20 % cap
- C) Replace it with the sixth-ranked name
- D) Widen the stop to 1 × ATR so that one share fits

<details><summary>Answer</summary>

**B.** The stop distance is 2.5 × 46.92 = $117.30 per share, more than the $37.50 risk budget, and one share at the limit (about $1,422.63) is more than the 20 % cap of $1,000. S1 skips the name. C and D would change the strategy without a test.

</details>

### Q3
The first S1 signal was Wed 09 Dec 2026. Which day is the second rebalance, and why?

- A) Wed 06 Jan 2027
- B) Thu 07 Jan 2027
- C) Fri 08 Jan 2027
- D) Mon 11 Jan 2027

<details><summary>Answer</summary>

**C.** Counting 20 NYSE trading days after 09 Dec gives Fri 08 Jan, because the NYSE is closed on Fri 25 Dec 2026 and Fri 01 Jan 2027 ([OF-09](04_resources_catalog.md#of-09); [OF-10](04_resources_catalog.md#of-10); [OF-11](04_resources_catalog.md#of-11)). Without those closures it would be Wed 06 Jan. Orders from the 08 Jan signal fill at the open on Mon 11 Jan, which is why D is wrong.

</details>

### Q4
Which statement about the NYSE on Thu 31 Dec 2026 is correct?

- A) Early close at 1:00 p.m. ET
- B) Closed all day
- C) Normal full session
- D) Only pre-market trading

<details><summary>Answer</summary>

**C.** The NYSE footnotes list only Fri 27 Nov 2026 and Thu 24 Dec 2026 as 2026 early closes, and 31 Dec is a normal session ([OF-09](04_resources_catalog.md#of-09); [OF-10](04_resources_catalog.md#of-10)). The market is closed the next day, 01 Jan 2027.

</details>

### Q5
Portfolio heat (calculation). Equity is $5,000. You hold four positions with initial risks of $30.00, $36.00, $37.50 and $25.00. (a) What is the current heat in %? (b) Can you add a fifth position with $37.50 of risk under S1's limits?

<details><summary>Answer</summary>

(a) 30 + 36 + 37.50 + 25 = $128.50, and 128.50 ÷ 5,000 = **2.57 %**.
(b) After adding it: $166.00 = 3.32 % ≤ 4 %, and 5 positions ≤ 5. **Yes**, provided every other checklist item passes (rebalance day, regime, kill-switch, rank, earnings, size ≥ 1 share).

</details>

### Q6
A held position is at +0.6R. Its next earnings report is 3 trading days away, before any other S1 exit. A separate top-5 candidate reports in 4 trading days. What does S1 say?

- A) Hold the position; buy the candidate
- B) Exit the position before the report; do not buy the candidate
- C) Hold the position; do not buy the candidate
- D) Exit the position; buy the candidate

<details><summary>Answer</summary>

**B.** Exit before earnings unless the position is at +1R or better, and +0.6R is below that. There is also no new entry when earnings fall within 5 trading days. Confirm report dates on the company's investor-relations page. This plan has no fully verified earnings-calendar source.

</details>

### Q7
Slippage (calculation). Your `planned_entry` is the limit price, $100.00, and the order fills at $99.80. (a) What is the slippage in basis points against `planned_entry`? (b) Why does this flatter your execution?

<details><summary>Answer</summary>

(a) (99.80 ÷ 100.00 − 1) × 10,000 = **−20 bps** (better than planned).
(b) A buy limit can never fill above its limit, so slippage measured against the limit can only be zero or negative. Compare the fill with the signal close and with the next open too. The backtest assumes the next open plus 10 bps.

</details>

### Q8
Which of the following does Alpaca's paper simulation **not** account for, according to its documentation?

- A) Market impact
- B) Dividends
- C) Regulatory fees
- D) All of the above

<details><summary>Answer</summary>

**D.** Alpaca lists market impact, information leakage, latency slippage, queue position, price improvement, regulatory fees and dividends as things paper trading does not account for. Orders fill only once they are marketable against the NBBO, and about 10 % of fills are partial at random ([PF-01](04_resources_catalog.md#pf-01)).

</details>

### Q9
Rule adherence (calculation). Your journal has 12 trades, open and closed together, and 2 of them have `rule_followed = no`. (a) What is your adherence? (b) Does it meet the go-live default?

<details><summary>Answer</summary>

(a) 10 ÷ 12 = **83.3 %**.
(b) **No.** The default needs at least 90 %, alongside at least 20 closed paper trades. These are the numbers of the fictional sample journal, which therefore gives "not yet".

</details>

### Q10
After 4 closed paper trades, `ex09` Part C reports that your paper mean R sits at the 35th percentile of the bootstrapped backtest distribution. What is the right reading?

- A) S1's edge is confirmed
- B) The result is consistent with the backtest, but 4 trades are far too few to show an edge
- C) S1 is broken and should be dropped
- D) Raise the risk per trade to collect evidence faster

<details><summary>Answer</summary>

**B.** Roughly between the 5th and 95th percentile means "consistent with the backtest", and with 4 trades that range is very wide. It does not prove an edge. The backtest's own evidence was already weak (deflated Sharpe ratio 0.87 in `ex08`). D breaks the risk rules.

</details>
