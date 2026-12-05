# Glossary

Key terms used in the course, in plain English. Each entry links the lesson that first introduces the term. Lesson links open the chapter file, where you can find the lesson by its number. Factual statements cite the [resources catalog](04_resources_catalog.md). Items marked "Partially verified" are labelled. This is education, not financial, tax or legal advice.

## A

- **Abgeltungsteuer** — Germany's flat tax on capital income, including gains from selling shares: 25 % ([OF-24](04_resources_catalog.md#of-24)). Your bank withholds it as Kapitalertragsteuer ([OF-25](04_resources_catalog.md#of-25)). With the 5.5 % Solidaritätszuschlag the total is 26.375 % before church tax ([OF-26](04_resources_catalog.md#of-26)). [L66](02_chapters/ch10-consolidation-and-go-live.md)
- **Adjusted price** — A price series corrected for splits and dividends. With `auto_adjust=True`, yfinance returns adjusted open, high, low and close prices and no separate "Adj Close" column ([TL-02](04_resources_catalog.md#tl-02), [TL-05](04_resources_catalog.md#tl-05)). Adjusted prices suit return maths, but ranking or filtering on them can leak future information ([TL-21](04_resources_catalog.md#tl-21), [TL-25](04_resources_catalog.md#tl-25)). [L29](02_chapters/ch05-backtesting.md)
- **ATR (average true range)** — The average daily price range, including overnight gaps. S1 uses a 20-day ATR: the initial stop is entry − 2.5 × ATR(20), and position size follows from that stop distance. This is a form of Tharp's percent-volatility sizing ([BK-07](04_resources_catalog.md#bk-07)). [L16](02_chapters/ch03-risk-and-position-sizing.md)
- **Attention-driven buying (FOMO)** — Individual investors are net buyers of attention-grabbing stocks: stocks in the news, with unusually high volume, or with extreme one-day returns ([PA-23](04_resources_catalog.md#pa-23)). This is the "fear of missing out" that pulls you into trades outside your rules. [L53](02_chapters/ch08-psychology-and-discipline.md)
- **Autocorrelation** — The correlation of a return series with its own past values. statsmodels' `acf` estimates it, and `acorr_ljungbox` tests several lags at once ([TL-15](04_resources_catalog.md#tl-15)). Monthly stock returns show negative first-order autocorrelation ([PA-09](04_resources_catalog.md#pa-09)). [L11](02_chapters/ch02-returns-statistics-volatility.md)

## B

- **Backtest** — A simulation of a trading rule on past data. It shows what the rule would have done under stated assumptions. It is not a prediction, and biases can inflate it ([TL-21](04_resources_catalog.md#tl-21)). [L29](02_chapters/ch05-backtesting.md)
- **BaFin** — Germany's financial regulator. It advises checking in its company database that a provider is licensed before you invest ([OF-18](04_resources_catalog.md#of-18)), and it restricts CFD sales to retail clients ([OF-17](04_resources_catalog.md#of-17)). [L65](02_chapters/ch10-consolidation-and-go-live.md)
- **Base rate** — How often an outcome occurs in a reference group, before you look at your own case. Base rates for active retail traders are poor ([PA-01](04_resources_catalog.md#pa-01), [PA-02](04_resources_catalog.md#pa-02), [PA-03](04_resources_catalog.md#pa-03)); see [11_base_rates_and_risks.md](11_base_rates_and_risks.md). [L5](02_chapters/ch01-foundations-and-setup.md)
- **Bid-ask spread** — The gap between the best price buyers offer (bid) and the best price sellers ask (ask). A dealer earns it by taking the other side of your trade ([CO-04](04_resources_catalog.md#co-04)). A buy at market pays the ask and a sell receives the bid, as TradingView's paper engine also models ([PF-22](04_resources_catalog.md#pf-22)). [L3](02_chapters/ch01-foundations-and-setup.md)
- **Bootstrap** — Resampling observed results with replacement to see how much an outcome could vary. Sullivan, Timmermann & White used a bootstrap to correct for data snooping ([PA-18](04_resources_catalog.md#pa-18)). `ex08` Part F uses one to estimate the range of drawdowns your trades could produce. [L40](02_chapters/ch06-validation-and-overfitting.md)
- **Breakout** — Buying when the price rises above its recent range, for example a 55-day high in `ex05`. This research run found no verified paper on stock breakouts. Carver describes a breakout rule in *Leveraged Trading* Ch.8 ([BK-02](04_resources_catalog.md#bk-02)). [L25](02_chapters/ch04-strategy-families.md)
- **Broker vs dealer (market maker)** — A broker acts as your agent and earns a commission without taking principal risk. A dealer or market maker trades as principal, takes the other side, and earns the spread or a markup ([CO-04](04_resources_catalog.md#co-04), [CO-01](04_resources_catalog.md#co-01)). [L1](02_chapters/ch01-foundations-and-setup.md)

## C

- **CAGR (compound annual growth rate)** — The constant yearly return that would turn the starting value into the ending value ([TL-26](04_resources_catalog.md#tl-26)). [L33](02_chapters/ch05-backtesting.md)
- **Calmar ratio** — Annual return divided by maximum drawdown. backtesting.py includes it in its statistics output ([TL-17](04_resources_catalog.md#tl-17)). [L33](02_chapters/ch05-backtesting.md)
- **CFD (contract for difference)** — A leveraged derivative that pays the price change of an underlying asset. ESMA's mandatory warning says 74–89 % of retail CFD accounts lose money ([OF-15](04_resources_catalog.md#of-15), [OF-16](04_resources_catalog.md#of-16)). This course does not use CFDs. [L5](02_chapters/ch01-foundations-and-setup.md)
- **Commission** — The broker's fee per order. Example: IBKR Ireland's fixed plan charges USD 0.005 per US share, with a minimum of USD 1.00 and a maximum of 1 % of trade value ([PF-15](04_resources_catalog.md#pf-15)). The exercises assume $1 per order. [L3](02_chapters/ch01-foundations-and-setup.md)
- **Confidence interval and standard error** — The standard error measures how much a sample statistic, such as mean R, would vary from sample to sample. It shrinks with √n. A confidence interval is a range of plausible true values built from it ([BK-14](04_resources_catalog.md#bk-14), [BK-13](04_resources_catalog.md#bk-13)). [L12](02_chapters/ch02-returns-statistics-volatility.md)
- **Correlation** — A number from −1 to +1 that measures how closely two return series move together ([BK-15](04_resources_catalog.md#bk-15), [BK-17](04_resources_catalog.md#bk-17)). Positions that are highly correlated behave almost like one bigger position. [L18](02_chapters/ch03-risk-and-position-sizing.md)
- **Cross-sectional momentum (relative strength)** — Ranking stocks by their past return and buying the leaders. Jegadeesh & Titman found positive returns over 3- to 12-month holding periods ([PA-06](04_resources_catalog.md#pa-06), [PA-14](04_resources_catalog.md#pa-14)). S1 ranks stocks by their 126-day return. [L23](02_chapters/ch04-strategy-families.md)

## D

- **Data snooping** — Finding a rule that looks good only because many rules were tried on the same data. One rule's p-value of 0.04 became 0.90 after correcting for the 7,846 rules tested ([PA-18](04_resources_catalog.md#pa-18)). [L38](02_chapters/ch06-validation-and-overfitting.md)
- **Deflated Sharpe ratio (DSR)** — The probability that a strategy's true Sharpe ratio is above zero, after correcting for the number of trials and for non-normal returns ([PA-16](04_resources_catalog.md#pa-16)). `ex08` Part E computes it. The course treats values below 0.95 as not convincing. [L39](02_chapters/ch06-validation-and-overfitting.md)
- **Disposition effect** — Selling winners too soon and holding losers too long. Odean measured a proportion of gains realised of 0.148, against 0.098 for losses ([PA-22](04_resources_catalog.md#pa-22)). `ex10` Part B checks your journal for it. [L51](02_chapters/ch08-psychology-and-discipline.md)
- **Diversification** — Spreading risk across positions that are not perfectly correlated, so that a single loss matters less. How much it helps depends on the correlations ([BK-17](04_resources_catalog.md#bk-17), [BK-16](04_resources_catalog.md#bk-16)). [L57](02_chapters/ch09-portfolio-level-thinking.md)
- **Drawdown** — The fall from a running peak in equity to a later low. Maximum drawdown is the largest such fall ([TL-26](04_resources_catalog.md#tl-26)). Recovering from −20 % needs a gain of +25 % (arithmetic). [L13](02_chapters/ch02-returns-statistics-volatility.md)

## E

- **Earnings risk** — The risk that a stock gaps sharply on its earnings report, jumping past your stop ([OF-02](04_resources_catalog.md#of-02)). S1 opens no new entry within 5 trading days of earnings, and it exits before earnings unless the position is at ≥ +1R. Nasdaq's calendar is a starting point, but confirm each date on the company's investor-relations site ([OF-14](04_resources_catalog.md#of-14), Partially verified). [L18](02_chapters/ch03-risk-and-position-sizing.md)
- **Edge decay** — The shrinking of a strategy's returns over time. Across 97 published predictors, returns were 26 % lower out of sample and 58 % lower after publication ([PA-20](04_resources_catalog.md#pa-20), [PA-15](04_resources_catalog.md#pa-15)). [L26](02_chapters/ch04-strategy-families.md)
- **Efficient Markets Hypothesis (EMH)** — The idea that prices already reflect the information available. Shiller calls it "a half-truth" ([CO-04](04_resources_catalog.md#co-04)). Lo's Adaptive Markets view says that strategies "wax and wane" ([CO-02](04_resources_catalog.md#co-02)). [L26](02_chapters/ch04-strategy-families.md)
- **ESMA** — The EU's securities markets regulator. It set the CFD loss warning ([OF-15](04_resources_catalog.md#of-15)) and announced that the EU moves to T+1 settlement on 11 Oct 2027 ([OF-22](04_resources_catalog.md#of-22)). [L65](02_chapters/ch10-consolidation-and-go-live.md)
- **Expectancy** — The average result per trade, here measured in R: win rate × average win − loss rate × average loss ([TL-26](04_resources_catalog.md#tl-26), [BK-07](04_resources_catalog.md#bk-07)). The real-data S1 backtest showed +0.18 R. That describes the past, not the future. [L12](02_chapters/ch02-returns-statistics-volatility.md)
- **Exposure limit** — A cap on how much of the account can sit in one name, one sector or the market as a whole. S1 limits each position to 20 % of equity and holds at most 5 positions. [L58](02_chapters/ch09-portfolio-level-thinking.md)

## F

- **Fat tails (excess kurtosis)** — More extreme returns than a normal distribution would predict. Daily stock returns have much fatter tails than monthly returns ([BK-15](04_resources_catalog.md#bk-15), [BK-16](04_resources_catalog.md#bk-16)). [L9](02_chapters/ch02-returns-statistics-volatility.md)
- **Fixed-fractional sizing** — Risking the same fraction of equity on every trade: shares = equity × risk % ÷ (entry − stop) ([BK-07](04_resources_catalog.md#bk-07)). Example: $5,000 equity, 1 % risk, entry 50, stop 47.50 → 20 shares (`ex03` Part A). [L16](02_chapters/ch03-risk-and-position-sizing.md)
- **FOMC** — The Federal Reserve committee that sets US interest-rate policy. Its meetings in the course window are 8–9 Dec 2026 and 26–27 Jan 2027 ([OF-13](04_resources_catalog.md#of-13); the Fed is the only official source for its own dates). [L45](02_chapters/ch07-process-and-execution.md)
- **Freistellungsauftrag** — An exemption order you give your German bank, so that capital income up to the Sparer-Pauschbetrag is not taxed at source ([OF-30](04_resources_catalog.md#of-30), [PF-46](04_resources_catalog.md#pf-46)). [L66](02_chapters/ch10-consolidation-and-go-live.md)
- **FX conversion** — Changing euros into dollars costs money: brokers charge a currency commission ([PF-15](04_resources_catalog.md#pf-15)). It also affects tax. For trades not in euros, German tax converts the sale proceeds at the sale date and the cost at the purchase date, so USD/EUR moves change your taxable gain ([OF-23](04_resources_catalog.md#of-23)). [L3](02_chapters/ch01-foundations-and-setup.md)

## G

- **Gap** — A jump in price between one close and the next open. A stop order becomes a market order once triggered, so after a gap it can fill well below the stop price ([OF-02](04_resources_catalog.md#of-02), [OF-01](04_resources_catalog.md#of-01)). [L2](02_chapters/ch01-foundations-and-setup.md)
- **GTC (good-til-cancelled)** — A time-in-force that keeps an order open until it fills or you cancel it, subject to the broker's limits ([OF-02](04_resources_catalog.md#of-02)). Alpaca cancels GTC orders 90 days after creation ([PF-02](04_resources_catalog.md#pf-02)). S1's stops are GTC orders. [L2](02_chapters/ch01-foundations-and-setup.md)
- **Günstigerprüfung** — If you request it in your tax return, your capital income is taxed at your personal income-tax rate when that rate is lower than 25 % ([OF-24](04_resources_catalog.md#of-24); single source, awareness only). [L66](02_chapters/ch10-consolidation-and-go-live.md)

## H

- **Heat (portfolio heat)** — The total you would lose if every open position hit its initial stop, as a percentage of equity. S1 caps heat at 4 %; five positions at 0.75 % each make 3.75 % (`ex03` Part D). Gaps can make the real loss larger than the heat figure ([OF-02](04_resources_catalog.md#of-02)). [L18](02_chapters/ch03-risk-and-position-sizing.md)

## I

- **In-sample / out-of-sample (IS/OOS)** — Data used to design or tune a rule (in-sample) versus data held back to test it (out-of-sample). Factors that look best in sample "almost always" do worse out of sample ([TL-21](04_resources_catalog.md#tl-21), [TL-23](04_resources_catalog.md#tl-23)). The exercises use 2005–2016 as in-sample and 2017 onwards as out-of-sample. [L36](02_chapters/ch06-validation-and-overfitting.md)

## J

- **Jarque-Bera test** — A test of whether returns are normally distributed, based on skewness and kurtosis. SciPy notes that it needs a large sample (more than 2,000 observations) ([TL-14](04_resources_catalog.md#tl-14)). [L9](02_chapters/ch02-returns-statistics-volatility.md)

## K

- **Kelly criterion (and fractional Kelly)** — The bet size that maximises long-run growth when the win probability p and the payoff b are known: f = p − (1 − p)/b ([BK-05](04_resources_catalog.md#bk-05), Ch.6). With p = 0.55 and b = 1, f = 0.10 (`ex03` Part C). Traders bet only a fraction of it, such as half Kelly, because p and b are estimates, and betting too much hurts growth. [L17](02_chapters/ch03-risk-and-position-sizing.md)
- **KID (key information document)** — The disclosure that a retail investor must receive before buying a packaged product such as an ETF, under PRIIPs ([OF-19](04_resources_catalog.md#of-19)). US ETF issuers usually provide none, so EU brokers block retail clients from buying US-domiciled ETFs. The usual alternatives are EU-domiciled (UCITS) funds ([OF-20](04_resources_catalog.md#of-20), [OF-21](04_resources_catalog.md#of-21)). [L65](02_chapters/ch10-consolidation-and-go-live.md)
- **Kill-switch** — A drawdown level, set in advance, at which you stop opening trades and review. S1's rule: when paper equity falls 10 % from its peak, make no new entries, then review. [L60](02_chapters/ch09-portfolio-level-thinking.md)
- **Kirchensteuer** — Church tax. It is due only if you belong to a religious community that collects it. It is withheld automatically with the flat tax, and the 25 % rate is reduced to allow for it ([OF-28](04_resources_catalog.md#of-28), [OF-24](04_resources_catalog.md#of-24)). The rate is 8 % in Bavaria and Baden-Württemberg and 9 % elsewhere ([OF-29](04_resources_catalog.md#of-29), Partially verified). [L66](02_chapters/ch10-consolidation-and-go-live.md)

## L

- **Leverage** — Holding more market exposure than your own money covers, for example by borrowing on margin. On margin you can lose more than 100 % of your own money ([OF-03](04_resources_catalog.md#of-03), [OF-04](04_resources_catalog.md#of-04)). This plan uses no leverage. [L4](02_chapters/ch01-foundations-and-setup.md)
- **Limit order** — An order that buys only at the limit price or lower, or sells only at the limit price or higher. It may never fill ([OF-01](04_resources_catalog.md#of-01), [OF-02](04_resources_catalog.md#of-02)). S1 enters with a DAY limit order at the signal close × 1.005. [L2](02_chapters/ch01-foundations-and-setup.md)
- **Log return** — ln(P_t / P_{t−1}). Log returns add up over time, while simple returns compound ([BK-15](04_resources_catalog.md#bk-15), [TL-13](04_resources_catalog.md#tl-13)). [L8](02_chapters/ch02-returns-statistics-volatility.md)
- **Look-ahead bias** — Using information in a backtest that was not available at the moment of the decision ([TL-21](04_resources_catalog.md#tl-21), [TL-23](04_resources_catalog.md#tl-23)). S1 avoids it by generating signals on day t's close and filling at day t+1's open. `ex05` Part E tests this. [L30](02_chapters/ch05-backtesting.md)
- **Loss aversion** — Losses weigh more heavily than gains of the same size. In prospect theory, the value function is steeper for losses than for gains ([PA-21](04_resources_catalog.md#pa-21), [BK-11](04_resources_catalog.md#bk-11)). [L50](02_chapters/ch08-psychology-and-discipline.md)

## M

- **Margin account** — A brokerage account that lends you money against your securities. Regulation T allows borrowing of up to 50 % of the purchase price. FINRA requires a $2,000 minimum and at least 25 % maintenance equity. If your equity falls too far, a margin call or a forced sale without notice can follow ([OF-03](04_resources_catalog.md#of-03), [OF-04](04_resources_catalog.md#of-04)). [L4](02_chapters/ch01-foundations-and-setup.md)
- **Market order** — An order that executes promptly at the best available price, but its price is not guaranteed ([OF-01](04_resources_catalog.md#of-01), [OF-02](04_resources_catalog.md#of-02)). [L2](02_chapters/ch01-foundations-and-setup.md)
- **Momentum crash** — A sudden reversal in which past losers soar and past winners lag, usually after market falls while volatility is high. In July–August 1932 the loser decile rose 232 % and the winner decile only 32 % ([PA-14](04_resources_catalog.md#pa-14)). [L23](02_chapters/ch04-strategy-families.md)
- **Monte Carlo simulation** — Generating many random paths from a model to see the spread of possible outcomes ([BK-15](04_resources_catalog.md#bk-15)). `ex04` simulates sequences of R-multiples to estimate how likely deep drawdowns are. [L19](02_chapters/ch03-risk-and-position-sizing.md)
- **Multiple testing** — The more hypotheses you test, the more false positives you will find. Harvey, Liu & Zhu argue that a new factor should need t > 3.0 rather than 2.0 ([PA-15](04_resources_catalog.md#pa-15), [PA-16](04_resources_catalog.md#pa-16)). [L38](02_chapters/ch06-validation-and-overfitting.md)

## O

- **Outside view** — Judging a plan by the record of similar cases rather than by its own details ([BK-11](04_resources_catalog.md#bk-11), Ch.23). The base rates in [11_base_rates_and_risks.md](11_base_rates_and_risks.md) are your outside view. [L68](02_chapters/ch10-consolidation-and-go-live.md)
- **Overconfidence** — Rating your own skill or information too highly. In one study, men traded 45 % more than women, and trading cut their net returns by 2.65 percentage points a year, against 1.72 for women ([PA-05](04_resources_catalog.md#pa-05), [PA-01](04_resources_catalog.md#pa-01)). [L52](02_chapters/ch08-psychology-and-discipline.md)
- **Overfitting** — Tuning a rule so closely to past noise that it fails on new data ([TL-21](04_resources_catalog.md#tl-21), [PA-17](04_resources_catalog.md#pa-17)). [L36](02_chapters/ch06-validation-and-overfitting.md)

## P

- **p-value** — The probability of seeing a result at least as extreme as yours if there were no real effect ([CO-03](04_resources_catalog.md#co-03)). After many tests, a single small p-value means little ([PA-18](04_resources_catalog.md#pa-18)). [L38](02_chapters/ch06-validation-and-overfitting.md)
- **Paper trading** — Simulated trading with virtual money on live prices. Its fills are optimistic: Alpaca's paper engine ignores market impact, latency slippage, queue position and dividends ([PF-01](04_resources_catalog.md#pf-01)), and IBKR fills from the top of the book ([PF-08](04_resources_catalog.md#pf-08)). [L6](02_chapters/ch01-foundations-and-setup.md)
- **Parameter sensitivity** — How much the results change when a parameter moves a little. A result that works at only one setting is a warning sign of overfitting ([PA-17](04_resources_catalog.md#pa-17)). `ex08` Part C maps it as a heatmap. [L37](02_chapters/ch06-validation-and-overfitting.md)
- **Pattern day trader (PDT) rule** — FINRA's former day-trading margin rule, which required $25,000 in equity. It was replaced by intraday margin standards effective 4 Jun 2026, and brokers may phase them in until 20 Oct 2027 ([OF-05](04_resources_catalog.md#of-05), [OF-06](04_resources_catalog.md#of-06)). Holds of several weeks are not day trades. [L4](02_chapters/ch01-foundations-and-setup.md)
- **Payoff ratio** — Average win divided by average loss ([TL-26](04_resources_catalog.md#tl-26)). A strategy with a low win rate can still have positive expectancy if its payoff ratio is high enough. [L12](02_chapters/ch02-returns-statistics-volatility.md)
- **PBO (probability of backtest overfitting)** — The probability that the setting that looks best in sample does worse than the median setting out of sample. In the authors' random-walk example it was about 55 % ([PA-17](04_resources_catalog.md#pa-17), [PA-16](04_resources_catalog.md#pa-16)). [L39](02_chapters/ch06-validation-and-overfitting.md)
- **PEAD (post-earnings-announcement drift)** — The tendency of prices to keep drifting in the direction of an earnings surprise. A review reports that the effect is getting smaller ([PA-13](04_resources_catalog.md#pa-13); single secondary source). [L25](02_chapters/ch04-strategy-families.md)
- **PRIIPs Regulation** — EU Regulation 1286/2014, which requires a KID for packaged retail investment products. Shares you hold directly are not PRIIPs ([OF-19](04_resources_catalog.md#of-19), [OF-20](04_resources_catalog.md#of-20)). [L65](02_chapters/ch10-consolidation-and-go-live.md)
- **Probabilistic Sharpe ratio (PSR)** — The probability that a strategy's true Sharpe ratio is above a benchmark, given the length of the sample and its skewness and kurtosis ([TL-26](04_resources_catalog.md#tl-26)). [L33](02_chapters/ch05-backtesting.md)
- **Process vs outcome** — Judging a trade by whether you followed your rules, not by whether it made money. A well-executed trade can lose, and a rule breach can win. [L54](02_chapters/ch08-psychology-and-discipline.md)
- **Prospect theory** — Kahneman & Tversky's model of decisions under risk. People value gains and losses relative to a reference point, and the value curve is concave for gains, convex for losses and steeper for losses ([PA-21](04_resources_catalog.md#pa-21), [PA-22](04_resources_catalog.md#pa-22)). [L50](02_chapters/ch08-psychology-and-discipline.md)
- **Pullback in an uptrend** — Buying a short dip in a stock that is trading above its long-term average. In `ex05` the rule is RSI(2) below 10 while the price is above its 200-day average. No verified full-text paper on this rule was found. The related evidence is on short-term reversal ([PA-09](04_resources_catalog.md#pa-09), [PA-10](04_resources_catalog.md#pa-10)). [L24](02_chapters/ch04-strategy-families.md)

## R

- **R-multiple** — A trade's profit or loss divided by the risk planned at entry, which is (entry − stop) × shares ([BK-07](04_resources_catalog.md#bk-07)). A loss of exactly the planned amount is −1R. [L15](02_chapters/ch03-risk-and-position-sizing.md)
- **Random walk** — A price path whose changes cannot be predicted from past changes. Using a variance-ratio test, Lo & MacKinlay rejected the random walk for weekly US index returns from 1962 to 1985 ([PA-24](04_resources_catalog.md#pa-24), [PA-09](04_resources_catalog.md#pa-09)). [L11](02_chapters/ch02-returns-statistics-volatility.md)
- **Recency and availability bias** — Judging how likely something is by how easily recent or vivid examples come to mind ([BK-11](04_resources_catalog.md#bk-11), Ch.12–13). [L53](02_chapters/ch08-psychology-and-discipline.md)
- **Reconciliation** — Comparing backtest, paper and live results and explaining each gap by its cause: data, modelling or broker ([TL-24](04_resources_catalog.md#tl-24)). `ex09` does a simple version. [L47](02_chapters/ch07-process-and-execution.md)
- **Regime filter** — A rule that changes what a strategy does depending on the state of the market. S1 opens new trades only while SPY closes above its 200-day simple moving average. Momentum crashes tend to come after market falls ([PA-14](04_resources_catalog.md#pa-14)). [L59](02_chapters/ch09-portfolio-level-thinking.md)
- **Risk of ruin** — The probability of losing a set share of the account before reaching a goal. Gambler's-ruin maths gives exact answers for simple bets ([BK-18](04_resources_catalog.md#bk-18), [CO-04](04_resources_catalog.md#co-04)). `ex04` checks its simulation against that formula. [L19](02_chapters/ch03-risk-and-position-sizing.md)

## S

- **S1** — The strategy you paper-trade in this course:
  - Rank the 40-stock universe by 126-day return, skipping the last 5 days.
  - Open new trades only while SPY is above its 200-day average.
  - Set the initial stop at 2.5 × ATR(20) below entry and risk 0.75 % per trade.
  - Hold at most 5 positions, with heat ≤ 4 %.

  The full rules are in [07_paper_trading_protocol.md](07_paper_trading_protocol.md). [L22](02_chapters/ch04-strategy-families.md)
- **Sharpe ratio** — Average excess return divided by its standard deviation, usually annualised. QuantConnect uses a 0 % risk-free rate by default ([TL-26](04_resources_catalog.md#tl-26)). Estimates are noisy. Annualising a monthly Sharpe ratio by √12 can overstate it by as much as 65 % when returns are serially correlated ([PA-19](04_resources_catalog.md#pa-19)). [L33](02_chapters/ch05-backtesting.md)
- **Short selling** — Selling borrowed shares in the hope of buying them back cheaper. It is done through a margin account ([OF-04](04_resources_catalog.md#of-04), [PF-03](04_resources_catalog.md#pf-03)). This course is long-only. [L4](02_chapters/ch01-foundations-and-setup.md)
- **Short-term reversal** — The tendency of last week's or last month's winners to do worse in the next period, and of losers to do better ([PA-09](04_resources_catalog.md#pa-09), [PA-10](04_resources_catalog.md#pa-10)). [L24](02_chapters/ch04-strategy-families.md)
- **Simple return** — (P_t − P_{t−1}) / P_{t−1}. pandas' `pct_change` returns it as a fraction, not a percentage ([BK-15](04_resources_catalog.md#bk-15), [TL-12](04_resources_catalog.md#tl-12)). [L8](02_chapters/ch02-returns-statistics-volatility.md)
- **Slippage** — The difference between the price you expected and the price you got. It is larger when liquidity is thin. Backtests assume zero slippage unless you model it ([TL-22](04_resources_catalog.md#tl-22), [TL-24](04_resources_catalog.md#tl-24)). The exercises assume 10 bps on every fill. [L3](02_chapters/ch01-foundations-and-setup.md)
- **Solidaritätszuschlag** — A 5.5 % surcharge on the German capital-income tax ([OF-26](04_resources_catalog.md#of-26), [PF-46](04_resources_catalog.md#pf-46)). [L66](02_chapters/ch10-consolidation-and-go-live.md)
- **Sortino ratio** — Like the Sharpe ratio, but it divides by downside deviation only, so upside volatility does not count against the strategy ([TL-26](04_resources_catalog.md#tl-26)). [L33](02_chapters/ch05-backtesting.md)
- **Sparer-Pauschbetrag** — Germany's annual saver's allowance: €1,000 of capital income per person (€2,000 for jointly assessed spouses) is tax-free. You cannot deduct actual expenses instead ([OF-23](04_resources_catalog.md#of-23), [OF-30](04_resources_catalog.md#of-30)). [L66](02_chapters/ch10-consolidation-and-go-live.md)
- **Steuereinfach** — A German term for a broker that withholds German flat-rate tax for you. Trade Republic and Scalable are examples ([PF-39](04_resources_catalog.md#pf-39), [PF-46](04_resources_catalog.md#pf-46)). Brokers on the IBKR platform are reported not to be, so you declare the income yourself in Anlage KAP ([PF-17](04_resources_catalog.md#pf-17), [PF-18](04_resources_catalog.md#pf-18); both Partially verified). [L67](02_chapters/ch10-consolidation-and-go-live.md)
- **Stop order** — An order that becomes a market order once the stop price is reached. The stop price is a trigger, not a guaranteed exit price. A trailing stop moves its trigger as the price moves ([OF-02](04_resources_catalog.md#of-02), [OF-01](04_resources_catalog.md#of-01)). [L2](02_chapters/ch01-foundations-and-setup.md)
- **Stop-limit order** — An order that becomes a limit order once the trigger is reached. In a fast fall it may not fill at all ([OF-02](04_resources_catalog.md#of-02), [OF-01](04_resources_catalog.md#of-01)). See [the gap diagram](images/stop-vs-stop-limit-gap.svg). [L2](02_chapters/ch01-foundations-and-setup.md)
- **Stress test** — Replaying historical crises to see how a portfolio would have behaved. `ex11` Part D uses windows in 2008, 2020 and 2022. Hurst, Ooi & Pedersen study how trend following did in crisis periods ([PA-08](04_resources_catalog.md#pa-08)). [L61](02_chapters/ch09-portfolio-level-thinking.md)
- **Survivorship bias** — Testing only on assets that survived to the end of the sample. Survivor-only samples can create apparent predictability ([TL-30](04_resources_catalog.md#tl-30), [TL-21](04_resources_catalog.md#tl-21)), and missing returns for delisted stocks bias databases ([TL-29](04_resources_catalog.md#tl-29)). The course universe is today's large caps, so it has this bias. [L30](02_chapters/ch05-backtesting.md)

## T

- **T+1 settlement** — Since 28 May 2024, US trades settle one business day after the trade date ([OF-07](04_resources_catalog.md#of-07), [OF-08](04_resources_catalog.md#of-08)). The EU moves to T+1 on 11 Oct 2027 ([OF-22](04_resources_catalog.md#of-22)). [L1](02_chapters/ch01-foundations-and-setup.md)
- **Time-in-force** — How long an order stays active. Day is the default and generally cancels at the end of regular trading. Other options include GTC, IOC and FOK ([OF-02](04_resources_catalog.md#of-02), [PF-02](04_resources_catalog.md#pf-02)). [L2](02_chapters/ch01-foundations-and-setup.md)
- **Time-series momentum (trend)** — Going long an asset whose own past return is positive. Moskowitz, Ooi & Pedersen found it in all 58 futures and forwards they studied, 1985–2009 ([PA-07](04_resources_catalog.md#pa-07), [PA-08](04_resources_catalog.md#pa-08)). [L22](02_chapters/ch04-strategy-families.md)

## V

- **Vectorised vs event-driven backtest** — A vectorised backtest computes signals and returns on whole data columns at once. An event-driven backtest steps through the data one bar at a time, like a live system. backtesting.py is event-driven and fills new orders at the next bar's open by default ([TL-17](04_resources_catalog.md#tl-17)). vectorbt is a vectorised library ([TL-18](04_resources_catalog.md#tl-18)). [L32](02_chapters/ch05-backtesting.md)
- **Verlustverrechnungstopf** — The loss pot your German bank keeps for you. Losses from selling shares go into a separate "Aktientopf" and can offset only gains from selling shares. Unused losses carry forward to later years. To offset losses across banks in your tax return, request a loss certificate (Verlustbescheinigung) by 15 December ([OF-23](04_resources_catalog.md#of-23), [OF-30](04_resources_catalog.md#of-30), [OF-25](04_resources_catalog.md#of-25)). [L66](02_chapters/ch10-consolidation-and-go-live.md)
- **Volatility (annualised)** — The standard deviation of returns scaled to one year; for daily data, multiply by √252 ([CO-01](04_resources_catalog.md#co-01)). Volatility clusters: calm periods and turbulent periods each tend to persist ([BK-15](04_resources_catalog.md#bk-15); single source). [L10](02_chapters/ch02-returns-statistics-volatility.md)

## W

- **Walk-forward analysis** — Fitting a rule on a trailing window, trading it over the next period, then rolling forward and repeating ([TL-23](04_resources_catalog.md#tl-23)). `ex08` Part D fits on 3 years and trades the following year. [L36](02_chapters/ch06-validation-and-overfitting.md)
- **Win rate** — The share of trades that make money ([TL-26](04_resources_catalog.md#tl-26)). On its own it tells you nothing about expectancy; you also need the payoff ratio. [L12](02_chapters/ch02-returns-statistics-volatility.md)
