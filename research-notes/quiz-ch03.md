## Quiz 3 — Risk & position sizing

Ten questions on Lessons 15–20. Use a calculator, but not the spreadsheet. Account equity is $5,000 and risk per trade is 0.75 % ($37.50) unless a question says otherwise.

### Q1
You buy at $80 with an initial stop at $76 and later sell at $86. What is the trade's R-multiple?

- A. +6R
- B. +1.5R
- C. +0.75R
- D. +7.5R

<details><summary>Answer</summary>

**B.** 1R = 80 − 76 = $4 per share. R-multiple = (86 − 80) ÷ 4 = +1.5R. If the stock had instead gapped down and you were filled at $74, the result would be (74 − 80) ÷ 4 = −1.5R (Lesson 15).

</details>

### Q2
Entry $64, stop $59. Using fixed-fractional sizing with a 20 % position cap, how many shares does S1 buy, and how much is at risk?

<details><summary>Answer</summary>

Stop distance = $5. Shares by risk = floor(37.50 ÷ 5) = floor(7.5) = 7. Shares by the 20 % cap = floor(1,000 ÷ 64) = floor(15.6) = 15. Buy the smaller number: **7 shares**, a $448 position with **$35 at risk** (Lesson 16).

</details>

### Q3
A stock closes at $120 with ATR(20) = $3.20. S1 places the stop 2.5 × ATR below entry. Assuming a fill at $120, give the stop price, the share count and the dollar risk.

<details><summary>Answer</summary>

Stop distance = 2.5 × 3.20 = $8.00, so the stop is **$112.00**. Shares by risk = floor(37.50 ÷ 8) = 4. Shares by the cap = floor(1,000 ÷ 120) = 8. Buy **4 shares**, a $480 position with **$32 at risk** (Lesson 16).

</details>

### Q4
You hold a stock bought at $50 with a sell stop at $47.50. It closes at $50 and opens the next day at $45 after bad news. What happens with (i) a stop order at $47.50, and (ii) a stop-limit order with stop $47.50 and limit $47.00?

- A. Both sell at $47.50.
- B. (i) becomes a market order and sells near $45, about −2R; (ii) does not fill and you still hold the stock.
- C. (i) does not fill; (ii) sells at $47.00.
- D. Both do not fill until the price returns to $47.50.

<details><summary>Answer</summary>

**B.** A stop order becomes a market order once the stop price is reached, and the fill can be far from the stop price. A stop-limit becomes a limit order and may not execute if the price moves past the limit ([OF-02](04_resources_catalog.md#of-02)). With 1R = $2.50, a fill at $45 is (45 − 50) ÷ 2.5 = −2R (Lesson 15).

</details>

### Q5
Compute the Kelly fraction f* = p − (1 − p) ÷ b for (i) p = 0.40, b = 2 and (ii) p = 0.45, b = 1. What does each result tell you?

<details><summary>Answer</summary>

(i) f* = 0.40 − 0.60 ÷ 2 = **0.10**, so half Kelly = 0.05. A low win rate can still have an edge if winners are large enough.
(ii) f* = 0.45 − 0.55 ÷ 1 = **−0.10**. A negative value means there is no edge: Kelly says do not bet at all (Lesson 17).

</details>

### Q6
Why do practitioners bet a fraction of Kelly, or less?

- A. Because full Kelly gives the lowest long-run growth.
- B. Because p and b are estimated from small, noisy samples; overestimating them leads to overbetting, and growth falls to about zero at twice Kelly and turns negative beyond it.
- C. Because Kelly only applies to short selling.
- D. Because brokers do not allow more than 1 % risk per trade.

<details><summary>Answer</summary>

**B.** The growth curve is flat near its peak (half Kelly keeps about 75 % of the maximum growth for p = 0.55, b = 1) and drops steeply to the right. Overbetting is punished far more than underbetting, and real estimates of p and b are uncertain. Correlated positions and gaps beyond −1R make matters worse (Lesson 17; [BK-05](04_resources_catalog.md#bk-05)).

</details>

### Q7
Your open book holds: A — 10 shares, entry $90, stop $86; B — 12 shares, entry $40, stop $37; C — 5 shares, entry $150, stop $143. What is the portfolio heat? Can you add a fourth and a fifth position at 0.75 % each without breaking the 4 % heat cap?

<details><summary>Answer</summary>

Risk: A = 10 × 4 = $40; B = 12 × 3 = $36; C = 5 × 7 = $35. Total = $111, so heat = 111 ÷ 5,000 = **2.22 %**. Adding a fourth position at $37.50 gives $148.50 = 2.97 %, and a fifth gives $186 = 3.72 %. **Both fit** under 4 %. A sixth position is not allowed anyway, because S1 allows at most 5 positions (Lesson 18).

</details>

### Q8
All five of your S1 positions are semiconductor stocks, each risking 0.75 %, so heat is 3.75 % and within the cap. What is the main problem?

- A. None: heat is under 4 %, so risk is fully controlled.
- B. The positions are likely to be highly correlated, so their stops tend to be hit together. The book behaves more like one large position, and a gap could make the loss larger than 3.75 %.
- C. Heat should be computed with closing prices, not stops.
- D. Correlation only matters for short positions.

<details><summary>Answer</summary>

**B.** Heat adds up planned losses but says nothing about whether they happen together. Correlated positions can all hit their stops on the same bad day, and gaps can push fills below the stops ([BK-15](04_resources_catalog.md#bk-15), [OF-02](04_resources_catalog.md#of-02)). The MIT notes warn that correlations can swing under stress ([CO-01](04_resources_catalog.md#co-01)). You will test this with `ex11` in Chapter 9 (Lesson 18).

</details>

### Q9
(i) What gain is needed to recover from drawdowns of −25 % and −40 %? (ii) With fixed-fractional sizing, what drawdown do 8 losses in a row cause at 0.75 % risk per trade, and at 2 %?

<details><summary>Answer</summary>

(i) The gain needed is x ÷ (1 − x): 0.25 ÷ 0.75 = **+33.3 %**; 0.40 ÷ 0.60 = **+66.7 %**.
(ii) 0.9925⁸ ≈ 0.9416, a drawdown of about **−5.8 %**. 0.98⁸ ≈ 0.8508, a drawdown of about **−14.9 %** (Lesson 19).

</details>

### Q10
Fixed one-unit bets with win probability p. You start with k units and stop at 0 (ruin) or at N units (target). (i) For a fair coin (p = 0.5), k = 5 and N = 20, what is the probability of ruin? (ii) `ex04` Part D gives about 0.23 for p = 0.53, k = 10, N = 20. What does this say about risking 3 % of starting capital per trade?

<details><summary>Answer</summary>

(i) For p = 0.5, P(ruin) = 1 − k ÷ N = 1 − 5 ÷ 20 = **0.75**.
(ii) Even with a 53 % win rate on ±1 bets, betting a fixed 3 % of starting capital gives about a 23 % chance (formula 0.2312, simulation 0.2298) of losing 30 % before gaining 30 %. A small edge does not protect a large bet ([BK-18](04_resources_catalog.md#bk-18); Lesson 19).

</details>
