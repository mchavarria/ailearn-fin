# Base rates and risks

Read this file at [L5](02_chapters/ch01-foundations-and-setup.md) and again at [L68](02_chapters/ch10-consolidation-and-go-live.md). It summarises what credible research says about how retail traders actually do, why trading edges fade, what leverage does, and what paper trading cannot show you. Every number comes from a source in the [catalog](04_resources_catalog.md), and each empirical claim is backed by two sources where possible (sources accessed 2026-11-18). Nothing here is a prediction about your results.

## Retail trader outcomes

| Study | Who and when | Key numbers | Sources |
|---|---|---|---|
| Barber & Odean (2000) | 66,465 households at a large US discount broker, 1991–1996 | The fifth of households that traded most earned 11.4 % a year; the market earned 17.9 %. The average household earned 16.4 % a year after costs and turned over 75 % of its portfolio each year. | [PA-01](04_resources_catalog.md#pa-01); restated in [PA-02](04_resources_catalog.md#pa-02) |
| Same data: frequent vs rare traders | Households with monthly turnover above 8.8 % compared with those that traded rarely | Before costs both groups did about equally well. After costs, frequent traders earned 11.4 % a year and rare traders 18.5 %. A round trip above $1,000 cost about 3 % in commission plus 1 % in spread. | [PA-01](04_resources_catalog.md#pa-01), [PA-05](04_resources_catalog.md#pa-05) |
| Barber & Odean (2001) | More than 35,000 households, Feb 1991 – Jan 1997 | Men traded 45 % more than women. Trading cut men's net returns by 2.65 percentage points a year and women's by 1.72. | [PA-05](04_resources_catalog.md#pa-05), [PA-01](04_resources_catalog.md#pa-01) |
| Barber, Lee, Liu & Odean (2014) | Taiwan, 1992–2006, about 450,000 day traders in an average year | Fewer than 1 % (about 4,000 a year) could predictably earn positive abnormal returns after fees. The previous year's top 500 then earned 37.9 bps a day after fees; the bottom group earned −28.9 bps a day. | [PA-02](04_resources_catalog.md#pa-02). [PA-03](04_resources_catalog.md#pa-03) cites the study, but the numbers come from PA-02 alone |
| Chague, De-Losso & Giovannetti (2020) | Everyone who started day trading Brazilian equity futures in 2013–2015 and kept going for at least 300 days | 97 % lost money. Only 0.4 % earned more than a bank teller (US$54 a day). The best trader earned US$310 a day, with a standard deviation of US$2,560. No evidence that traders learned by trading. | [PA-03](04_resources_catalog.md#pa-03), [PA-25](04_resources_catalog.md#pa-25) |
| Chague & Giovannetti (2020) | 98,378 people who started day trading Brazilian stocks in 2013–2016, followed to 2018 | Only 127 had an average daily gross profit above R$100 for more than 300 days. | [PA-04](04_resources_catalog.md#pa-04), [PA-03](04_resources_catalog.md#pa-03) |
| ESMA / BaFin CFD rules | Retail CFD accounts in the EU | The mandatory warning says that between 74 % and 89 % of retail accounts lose money on CFDs. In Germany each provider must also publish its own loss rate. ESMA's analysis found that "a clear majority" lose money. | [OF-15](04_resources_catalog.md#of-15), [OF-17](04_resources_catalog.md#of-17), [OF-16](04_resources_catalog.md#of-16) |

**What these studies do and do not say.**
- Most of them cover day trading, high turnover or leveraged products. This course does something different: rules-based, long-only stock swings held for 4–6 weeks. This research run found **no study of retail traders using exactly this style**. So these numbers are a reference class, not a precise forecast for you.
- The same mechanisms show up again and again, and they apply to any active trader:
  - costs turn break-even trading into losses ([PA-01](04_resources_catalog.md#pa-01));
  - overconfidence drives over-trading ([PA-05](04_resources_catalog.md#pa-05));
  - lasting skill is rare ([PA-02](04_resources_catalog.md#pa-02), [PA-03](04_resources_catalog.md#pa-03)).
- Kahneman calls judging a plan by the record of similar cases the "outside view" ([BK-11](04_resources_catalog.md#bk-11), Ch.23). This file is your outside view.

## Why edges decay

- **Publication.** McLean & Pontiff studied 97 published return predictors ([PA-20](04_resources_catalog.md#pa-20)):
  - Long-short returns were 26 % lower out of sample and 58 % lower after publication.
  - The authors attribute about 32 percentage points of the decline to trading by investors who learned from the papers.
  - Predictors with higher in-sample returns decayed more.
  - Harvey, Liu & Zhu also note that anomalies become less anomalous after publication ([PA-15](04_resources_catalog.md#pa-15)).
- **False discoveries.** Harvey, Liu & Zhu started from 313 papers ([PA-15](04_resources_catalog.md#pa-15)):
  - They argue that a new factor should need a t-statistic above 3.0, not 2.0, and that most claimed findings in financial economics are likely false.
  - The deflated Sharpe ratio paper treats their threshold as complementary to its own correction ([PA-16](04_resources_catalog.md#pa-16)).
  - Sullivan, Timmermann & White tested 7,846 technical rules ([PA-18](04_resources_catalog.md#pa-18)). Out of sample (1987–1996) the evidence for the best rule weakened: the authors put the probability that it did not beat the benchmark at "nearly 12 percent". One rule's p-value of 0.04 rose to 0.90 after the data-snooping adjustment.
- **Regime change and crashes.** Momentum can reverse violently ([PA-14](04_resources_catalog.md#pa-14), paper and NBER abstract):
  - In July–August 1932 the past-loser decile rose 232 % and the past-winner decile only 32 %.
  - From March to May 2009, losers rose 163 % and winners 8 %.
  - Crashes cluster after market falls, when volatility is high, as the market rebounds.
  - Part of the first-year momentum return in Jegadeesh & Titman's sample faded over the next two years ([PA-06](04_resources_catalog.md#pa-06), [PA-14](04_resources_catalog.md#pa-14)).
- **Markets adapt.** Two university lecturers both describe market efficiency as only partly true. Lo's Adaptive Markets slides say that strategies "wax and wane" and that risk premia change over time ([CO-02](04_resources_catalog.md#co-02)). Shiller calls the Efficient Markets Hypothesis "a half-truth" ([CO-04](04_resources_catalog.md#co-04)).
- **Costs.** Costs can wipe out a gross edge, as the Barber & Odean results show ([PA-01](04_resources_catalog.md#pa-01)). Backtests assume zero slippage unless you model it ([TL-22](04_resources_catalog.md#tl-22), [TL-24](04_resources_catalog.md#tl-24)).
- **Crowding.** This run found no separate verified measurement of crowding. The closest evidence is McLean & Pontiff's finding that publication-informed trading reduces returns ([PA-20](04_resources_catalog.md#pa-20)).
- **Post-earnings drift.** A review reports that the drift is getting smaller. This rests on a single secondary source ([PA-13](04_resources_catalog.md#pa-13)).

## Leverage and margin

- **How margin works.** Regulation T lets you borrow up to 50 % of the purchase price. FINRA requires a $2,000 minimum and maintenance equity of at least 25 %, and many firms require 30–40 % ([OF-03](04_resources_catalog.md#of-03), [OF-04](04_resources_catalog.md#of-04)).
- **What can go wrong.** On margin you can lose **more than 100 %** of your own money, and the broker can sell your securities without contacting you first ([OF-03](04_resources_catalog.md#of-03), [OF-04](04_resources_catalog.md#of-04)).
- **Short selling** is done through a margin account ([OF-04](04_resources_catalog.md#of-04), [PF-03](04_resources_catalog.md#pf-03)).
- **PDT status.** FINRA replaced the pattern-day-trader rules and their $25,000 minimum with intraday margin standards, effective 4 Jun 2026. Brokers may phase them in until 20 Oct 2027 ([OF-05](04_resources_catalog.md#of-05), [OF-06](04_resources_catalog.md#of-06)). The $2,000 minimum for margin trading remains ([OF-06](04_resources_catalog.md#of-06), [OF-04](04_resources_catalog.md#of-04)).
- **CFDs in Germany.** BaFin restricts CFD sales to retail clients with five conditions: a leverage limit, margin close-out, negative-balance protection, a ban on bonuses, and a risk warning with the provider's loss rate ([OF-17](04_resources_catalog.md#of-17), [OF-15](04_resources_catalog.md#of-15)).
- **Paper accounts come with margin.** Alpaca enables margin and short selling in paper ([PF-01](04_resources_catalog.md#pf-01)). A reviewer's new paper account showed 4× margin ([PF-05](04_resources_catalog.md#pf-05), Partially verified).
- **This plan uses no leverage.** S1 is cash-only and long-only: no margin, no shorting, no CFDs, options or futures. Five positions capped at 20 % each can never exceed 100 % invested. In paper, ignore the extra buying power and size every trade from the $5,000 notional.

## Paper-trading limits

- **Optimistic fills.**
  - Alpaca's paper engine fills orders once they are marketable against the NBBO. It does not check order size against quoted size, and it makes random partial fills 10 % of the time.
  - It ignores market impact, information leakage, latency slippage, queue position, price improvement, regulatory fees and dividends ([PF-01](04_resources_catalog.md#pf-01); cross-checked by [PF-05](04_resources_catalog.md#pf-05), Partially verified).
  - IBKR paper fills come from the top of the book, and stops are always simulated ([PF-08](04_resources_catalog.md#pf-08)).
  - TradingView paper fills buys at the ask and sells at the bid, and it offers no GTC orders ([PF-22](04_resources_catalog.md#pf-22), [PF-23](04_resources_catalog.md#pf-23)).
- **Inflated capital by default.** IBKR paper accounts start with USD 1,000,000 ([PF-08](04_resources_catalog.md#pf-08)), and Alpaca's default is $100k ([PF-01](04_resources_catalog.md#pf-01)). A setting for a $5,000 start is reported only by Partially verified sources ([PF-06](04_resources_catalog.md#pf-06), [PF-07](04_resources_catalog.md#pf-07)). Whatever the platform shows, track the $5,000 notional in your journal.
- **Backtest, paper and live diverge for known reasons.** The causes fall into three groups: data, modelling and broker. Examples: backtest orders fill at once, limit orders fill as soon as they are touched, and small accounts trading whole shares cannot hit their target weights ([TL-24](04_resources_catalog.md#tl-24), [TL-22](04_resources_catalog.md#tl-22)).
- **No real loss, no real emotion.** Loss aversion is about real losses relative to a reference point ([PA-21](04_resources_catalog.md#pa-21), [BK-11](04_resources_catalog.md#bk-11)). Nothing is at stake in paper trading. No study in this catalog measures how much paper behaviour differs from real-money behaviour, so treat your paper discipline as an upper bound.
- **Too few trades.**
  - Paper trading starts on Wed 09 Dec 2026, with rebalances on 09 Dec 2026, 08 Jan 2027 and 08 Feb 2027.
  - Expect about **3–10 closed trades by the end of January 2027**.
  - The standard error of a mean shrinks only with √n ([BK-14](04_resources_catalog.md#bk-14)), so a sample this small cannot separate skill from luck. See [the small-sample figure](images/small-sample-expectancy.png) (synthetic data, seed 42).

## You may conclude not to trade real money

Deciding not to trade real money is a valid, respected result of this course, not a failure. You will still have learned how markets, costs, risk and validation work, and that knowledge protects you from expensive mistakes. The [go-live checklist](10_go_live_checklist.md) has a `no` outcome for this reason. Its default answer at Lesson 70 is `not yet`.

## Education, not advice

This course is education only. It is not financial, tax or legal advice, and it does not recommend any trade, product, broker or strategy for you. Backtest and paper results describe the past under stated assumptions. They are **not predictions**. Before risking money, consider a licensed financial adviser and a Steuerberater (tax adviser) who know your situation. Get fresh advice if you move abroad, because the tax and regulation sections assume German residency.

## What this means for you

- **Start from the base rates.** Among active retail traders, losses are common and lasting skill is rare ([PA-01](04_resources_catalog.md#pa-01), [PA-02](04_resources_catalog.md#pa-02), [PA-03](04_resources_catalog.md#pa-03)). Assume you are average until a long, honest record shows otherwise.
- **You will have few trades.** Each S1 trade lasts up to 30 trading days, so you get about 3–10 closed trades by the end of January. That is far too few to prove anything. The paper phase teaches process, execution and emotional reality. It is not statistical evidence.
- **Your backtest is biased upwards.**
  - The 40-stock universe is today's large caps, so the test is survivorship-biased ([TL-21](04_resources_catalog.md#tl-21), [TL-30](04_resources_catalog.md#tl-30), [TL-29](04_resources_catalog.md#tl-29)).
  - It also uses free adjusted data ([TL-02](04_resources_catalog.md#tl-02), [TL-03](04_resources_catalog.md#tl-03)), simulates no earnings rule, and checks stops on closes only.
- **What the real-data run showed.** This is an illustration from 2026-11-18, using data to 2026-11-17, not a forecast.

  | | S1 (2005-01-03 → 2026-11-17) | SPY buy and hold |
  |---|---|---|
  | Total return | +93.5 % | +804.5 % |
  | CAGR | 3.1 % | — |
  | Max drawdown | −17.0 % | −55.2 % |
  | Sharpe ratio | 0.40 | — |
  | Trades | 624 | — |
  | Win rate | 49.5 % | — |
  | Payoff ratio | 1.36 | — |
  | Expectancy | +0.18 R | — |
  | Fees | $1,248 | — |

  - Validation: walk-forward Sharpe 0.50. Bootstrapped 95th-percentile drawdown over 100 trades: −15.1 %.
  - **Deflated Sharpe ratio: 0.87** after correcting for the 12 parameter combinations tried. That is below the 0.95 bar ([PA-16](04_resources_catalog.md#pa-16)). In the paper's own worked example, a strategy with a DSR of 0.90 was rejected at 95 % confidence.
  - So S1 is a vehicle for learning the process. It is not a proven edge, and it lagged buy-and-hold by a wide margin over this period.
- **Your small account limits you.**
  - At 0.75 % of $5,000 you risk $37.50 per trade. One share of an expensive, volatile stock can exceed that or the 20 % cap. In the 2026-11-17 `ex05` run, LLY sized to 0 shares, so some top-5 names will be skipped.
  - At a micro-live size of €1,250 with 0.5 % risk, you risk €6.25 per trade. A €1 fee per order is then about 0.32 R per round trip ([PF-36](04_resources_catalog.md#pf-36), [PF-43](04_resources_catalog.md#pf-43); arithmetic). That is more than the backtest's whole average expectancy of +0.18 R.
- **Tax and currency matter.** For US-dollar trades, German tax converts each leg at its own date, so currency moves change your taxable gain ([OF-23](04_resources_catalog.md#of-23)). Share losses offset only share gains ([OF-23](04_resources_catalog.md#of-23), [OF-30](04_resources_catalog.md#of-30)).
- **Decide with the checklist, not with hope.** If every item passes, a micro-size experiment is something you may *consider*. If not, the honest answers are `not yet` or `no`.
