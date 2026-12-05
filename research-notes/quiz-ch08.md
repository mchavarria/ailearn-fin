## Quiz 8 — Psychology and discipline

### Q1
According to prospect theory, which description of the value function is correct?

- A) Linear in final wealth
- B) Concave for gains, convex for losses, and steeper for losses than for gains
- C) Convex for gains, concave for losses, and steeper for gains
- D) Defined over final wealth, with losses and gains weighted equally

<details><summary>Answer</summary>

**B.** Value is assigned to gains and losses relative to a reference point, not to final wealth. The curve is concave for gains, convex for losses and steeper for losses, and decision weights replace probabilities ([PA-21](04_resources_catalog.md#pa-21); [PA-22](04_resources_catalog.md#pa-22)).

</details>

### Q2
PGR and PLR (calculation). Across the days an investor sold something during a year, there were 30 realised gains, 170 paper gains, 10 realised losses and 90 paper losses. Compute PGR and PLR. Does the investor show the disposition effect?

<details><summary>Answer</summary>

PGR = 30 ÷ (30 + 170) = **0.15**. PLR = 10 ÷ (10 + 90) = **0.10**. PGR > PLR, so gains were realised more readily than losses: **yes**, the disposition pattern. For comparison, Odean's whole-year figures were PGR 0.148 and PLR 0.098 ([PA-22](04_resources_catalog.md#pa-22)).

</details>

### Q3
In Odean's 1998 study, how did the winners investors sold compare over the next year with the losers they kept?

- A) The losers kept beat the winners sold by 3.4 %
- B) There was no difference
- C) The winners sold beat the losers kept by 3.4 %
- D) The winners sold beat the losers kept by 34 %

<details><summary>Answer</summary>

**C.** The winners sold went on to beat the losers kept by 3.4 % over the following year, so the disposition effect cost money ([PA-22](04_resources_catalog.md#pa-22)).

</details>

### Q4
Over-trading base rate (calculation). In Barber and Odean's 1991–1996 sample, the most active fifth of households earned 11.4 % a year and the market 17.9 %. (a) What was the annual shortfall in percentage points? (b) Applied as simple arithmetic to €5,000 for one year, how large is it in euros?

<details><summary>Answer</summary>

(a) 17.9 − 11.4 = **6.5 percentage points** ([PA-01](04_resources_catalog.md#pa-01)).
(b) 6.5 % × €5,000 = **€325**. This is an illustration of the reported gap, not a forecast for you. Costs in the 1990s were much higher than today.

</details>

### Q5
Overconfidence (calculation). In "Boys Will Be Boys", trading reduced net returns by 2.65 percentage points a year for men and 1.72 for women, and men traded 45 % more. How much larger was the annual cost for men, in percentage points?

<details><summary>Answer</summary>

2.65 − 1.72 = **0.93 percentage points** a year ([PA-05](04_resources_catalog.md#pa-05)). The authors read the extra trading as overconfidence.

</details>

### Q6
Barber and Odean (2008) find that individual investors are net buyers of attention-grabbing stocks. Which of these is **not** one of the attention triggers they study?

- A) Being in the news
- B) Unusually high trading volume
- C) Extreme one-day returns
- D) A low price-to-earnings ratio

<details><summary>Answer</summary>

**D.** The study's attention triggers are news, unusually high volume and extreme one-day returns ([PA-23](04_resources_catalog.md#pa-23)). It is a single study, so treat it as a documented pattern.

</details>

### Q7
Losing streak (calculation). A system wins 45 % of its trades, and trades are independent. What is the probability that the next five trades are all losses? What is it at S1's backtest win rate of 49.5 %?

<details><summary>Answer</summary>

0.55^5 ≈ **0.050 (5.0 %)**. At a 49.5 % win rate: 0.505^5 ≈ **0.033 (3.3 %)**. Over a long series of trades, a run like this somewhere along the way is much more likely than for one particular set of five. The `ex04` snippet in Lesson 54 estimates how likely.

</details>

### Q8
Kill-switch (calculation). Each full loss costs 0.75 % of current equity. About how many full −1R losses in a row reach the −10 % kill-switch? Why might it take fewer in practice?

<details><summary>Answer</summary>

0.9925^n = 0.90 gives n = ln 0.90 ÷ ln 0.9925 ≈ **14** losses (0.9925^14 ≈ 0.900). It can take fewer because gaps through stops make some losses bigger than 1R, and fees and slippage add a little to each loss.

</details>

### Q9
From the FICTIONAL sample journal: T08 broke a rule (sold early) and made +0.70R. T07 followed its stop and lost −1.12R. Which trade is better on process?

- A) T08, because it made money
- B) T07, because it followed the plan; its loss is the planned cost
- C) Both are equal, because neither was large
- D) Neither can be judged without P&L in euros

<details><summary>Answer</summary>

**B.** Judge on process. A rule-breaking win is the most dangerous kind of trade, because it teaches you that breaking rules pays. Kahneman's "risk policies" idea and Lo's slides on emotion in decisions support deciding by a standing policy ([BK-11](04_resources_catalog.md#bk-11); [CO-02](04_resources_catalog.md#co-02)).

</details>

### Q10
`ex10` on the FICTIONAL sample reports a median hold of 30.5 days for winners (n=4) and 7 days for losers (n=5). The longest loser, T05, was held 32 days and closed at −1.85R. What is the right reading for an S1 trader?

- A) Short losers prove the trader has skill
- B) Short losers are what S1's stops produce by design; the exception (T05, an ignored stop) is the real finding, and n is too small for general conclusions
- C) The trader shows a strong disposition effect overall
- D) The stops are too tight and should be widened

<details><summary>Answer</summary>

**B.** S1's GTC stops are meant to cut losers early, so short losers say nothing about skill. T05 is the one loser held long, and its −1.85R against a planned −1R is the cost of ignoring the stop. This is the "holding losers" half of the disposition effect ([PA-22](04_resources_catalog.md#pa-22)). With 9 closed trades, treat the result as a prompt for a countermeasure, not a diagnosis. D would change the strategy without a test.

</details>
