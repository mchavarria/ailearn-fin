# Paper-trading platform comparison

This page compares paper-trading platforms for a learner who lives in Germany and pays tax there. It recommends one primary platform, one backup and a spreadsheet fallback, and it explains how to set each one up for strategy S1 with a $5,000 notional account. All facts were checked on 2026-11-18. Platforms change their terms often, so check them again at signup.

Education only. This is not financial advice, and it is not a recommendation to open a live brokerage account. Paper trading teaches process. It does not show that a strategy makes money (see [11_base_rates_and_risks.md](11_base_rates_and_risks.md)).

**Labels.** Every ID links to [04_resources_catalog.md](04_resources_catalog.md). IDs marked **†** are *Partially verified*. These are mostly single unofficial sources, such as blogs, forum threads or reviews, or pages whose content could not be fully seen. Treat them as indications and confirm them yourself. `[INFERENCE]` marks my own reasoning from verified facts.

## What S1 needs from a platform

S1 is defined in [07_paper_trading_protocol.md](07_paper_trading_protocol.md). It needs:

- US large-cap stocks, long only. No shorting, no margin, no options.
- A **DAY limit** buy order placed before the next open.
- A **GTC stop** sell order that stays live for up to 30 trading days (the maximum hold).
- A virtual balance of **$5,000**, or a way to ignore a larger balance.
- An API is useful but not required. Every order can be placed by hand.

## Recommendation

| Role | Platform | Why (evidence) |
|---|---|---|
| **Primary** | **Alpaca paper (Paper Only Account)** | Alpaca's docs say anyone in the world can open a Paper Only Account with just an email address, with no deposit and no live account ([PF-01](04_resources_catalog.md#pf-01)). An independent reviewer working on European time opened and used one on 2026-10-21 without funding ([PF-05](04_resources_catalog.md#pf-05)†). It supports DAY limit and GTC stop orders ([PF-02](04_resources_catalog.md#pf-02)) and has the same API as live ([PF-01](04_resources_catalog.md#pf-01)). The starting balance can be set when you create the account ([PF-06](04_resources_catalog.md#pf-06)†, [PF-07](04_resources_catalog.md#pf-07)†). |
| **Backup** | **IBKR paper account** | This is the next verified platform with US stocks and an API. Its order types fit S1 ([PF-08](04_resources_catalog.md#pf-08)) and it connects to the TWS API ([PF-12](04_resources_catalog.md#pf-12)†). **Blocker:** IBKR's official guides offer a paper account only to clients whose live account is funded ([PF-08](04_resources_catalog.md#pf-08), [PF-09](04_resources_catalog.md#pf-09)). |
| **Fallback** | [`sheets/paper_trading_fallback.xlsx`](sheets/paper_trading_fallback.xlsx) with end-of-day prices | Needs no account, no KYC and no money. It uses the same fill conventions as the backtest in [`exercises/finlearn/backtest.py`](exercises/finlearn/backtest.py). |

The rule behind this choice is fixed in the plan:

- Primary = Alpaca paper if a paper-only signup from Germany is verified; else IBKR paper.
- Backup = the next verified platform with US stocks plus an API.
- Fallback = `sheets/paper_trading_fallback.xlsx` with EOD prices.
- If virtual capital cannot be set to $5,000, size every trade off a $5,000 notional tracked in the journal and ignore the excess buying power.

**Caveat on the primary choice.** Alpaca says "globally" but does not name Germany ([PF-01](04_resources_catalog.md#pf-01)). Confirm during signup that a German address is accepted for the Paper Only Account. If it is not, switch to the backup or the fallback. Nothing else in the course changes.

## Comparison table

Brief §9 fields, as they apply to a German resident. "Not documented" means the pages read did not say. No platform's uptime or reliability was measured.

### Table A — Alpaca, IBKR, LYNX, TradingView

| Field | Alpaca paper | IBKR paper | IBKR Free Trial | LYNX demo | TradingView Paper Trading |
|---|---|---|---|---|---|
| Free? | Yes ([PF-01](04_resources_catalog.md#pf-01)) | Yes, but only for clients with a funded live account ([PF-08](04_resources_catalog.md#pf-08), [PF-09](04_resources_catalog.md#pf-09)) | Yes, no commitment ([PF-10](04_resources_catalog.md#pf-10)) | Yes, including for non-customers ([PF-19](04_resources_catalog.md#pf-19)†) | Yes, no deposit ([PF-20](04_resources_catalog.md#pf-20)) |
| KYC / deposit / live account | Email only. No deposit. Live trading needs separate onboarding with Alpaca Securities LLC ([PF-01](04_resources_catalog.md#pf-01), [PF-03](04_resources_catalog.md#pf-03)) | Official guides: existing **funded** client. Conflict: a review site and an undated IBKR staff reply suggest an unfunded account may work ([PF-14](04_resources_catalog.md#pf-14)†, [PF-11](04_resources_catalog.md#pf-11)†). The official rule is used here | Name, email, username and password. No funding ([PF-14](04_resources_catalog.md#pf-14)†) | Contact form for non-customers. LYNX customers create the demo in account management ([PF-19](04_resources_catalog.md#pf-19)†) | Free TradingView account ([PF-20](04_resources_catalog.md#pf-20)) |
| Markets / instruments | US stocks and ETFs, crypto. Options are also documented ([PF-03](04_resources_catalog.md#pf-03)) | Same trading permissions as the live account ([PF-08](04_resources_catalog.md#pf-08)) | As IBKR (not detailed) | Stocks, ETFs, options, futures and more, per the marketing list ([PF-19](04_resources_catalog.md#pf-19)†) | Many asset classes ([PF-20](04_resources_catalog.md#pf-20)) |
| Order types | Market, limit, stop, stop-limit, bracket, OCO, OTO, trailing stop. TIF: `day`, `gtc`, `opg`, `cls`, `ioc`, `fok`. GTC orders are cancelled after 90 days ([PF-02](04_resources_catalog.md#pf-02)) | Most TWS types. Not supported: VWAP, Auction, RFQ, Pegged-to-Market ([PF-08](04_resources_catalog.md#pf-08)) | TWS types (not detailed) | Not documented | Market, limit, stop, stop-loss/take-profit. **No GTC** in paper ([PF-23](04_resources_catalog.md#pf-23)) |
| Short selling (not used by S1) | Enabled in paper. Borrow fees not simulated ([PF-01](04_resources_catalog.md#pf-01)) | Margin is simulated. Shorting not stated ([PF-08](04_resources_catalog.md#pf-08)) | Not checked | Not checked | Short P&L formula documented ([PF-22](04_resources_catalog.md#pf-22)) |
| API | Full Trading API, same as live ([PF-01](04_resources_catalog.md#pf-01)) | TWS API / IB Gateway. Paper socket ports 7497 / 4002 ([PF-12](04_resources_catalog.md#pf-12)†, page ≈ 2020) | **No**, per an IBKR staff reply ([PF-11](04_resources_catalog.md#pf-11)†) | Not documented | None found in the paper-trading help pages |
| Data | Real-time, **IEX only** ([PF-01](04_resources_catalog.md#pf-01), [PF-04](04_resources_catalog.md#pf-04)) | Inherits the live account's subscriptions ([PF-08](04_resources_catalog.md#pf-08)). Free real-time Cboe One + IEX, which is non-consolidated (no NBBO) ([PF-13](04_resources_catalog.md#pf-13)†) | Delayed 10–15 min ([PF-10](04_resources_catalog.md#pf-10)) | Delayed 10–15 min ([PF-19](04_resources_catalog.md#pf-19)†) | Real-time Cboe by default. Primary-exchange data is paid ([PF-24](04_resources_catalog.md#pf-24)) |
| Reset rules | The balance cannot be reset. Create and delete paper accounts instead ([PF-01](04_resources_catalog.md#pf-01)). Up to three at once ([PF-06](04_resources_catalog.md#pf-06)†) | Reset at any time, up to 5× the live account's value. Requests before 4 pm ET take effect the next business day. Inactive accounts may be closed ([PF-08](04_resources_catalog.md#pf-08)) | Accounts unused for a long time are closed ([PF-11](04_resources_catalog.md#pf-11)†) | Non-customers cannot save their activity ([PF-19](04_resources_catalog.md#pf-19)†) | A reset deletes history, orders and positions ([PF-21](04_resources_catalog.md#pf-21)) |
| Virtual capital = $5,000? | **Yes**, set at creation (default $100k) ([PF-01](04_resources_catalog.md#pf-01); [PF-06](04_resources_catalog.md#pf-06)†, [PF-07](04_resources_catalog.md#pf-07)†). Confirm in the dialog | Starts at USD 1,000,000 ([PF-08](04_resources_catalog.md#pf-08)). $5,000 is possible only if 5× the live value ≥ $5,000 `[INFERENCE]` | Not documented | Up to US$1 million. The setting is not documented ([PF-19](04_resources_catalog.md#pf-19)†) | A Balance field on create/reset ([PF-25](04_resources_catalog.md#pf-25)†) |
| Fill realism | Fills only when marketable against the NBBO. Size is not checked against quoted size. Random partial fills 10% of the time. No market impact, latency slippage, queue position, price improvement, regulatory fees or dividends ([PF-01](04_resources_catalog.md#pf-01)) | Fills at the top of the book. Stops are always simulated. The unfilled rest of a partially filled exchange-directed market order is rejected ([PF-08](04_resources_catalog.md#pf-08)) | "Actual market conditions" (marketing) ([PF-10](04_resources_catalog.md#pf-10)) | Not documented | Buys at the ask, sells at the bid ([PF-22](04_resources_catalog.md#pf-22)). Commission optional. No slippage setting found ([PF-25](04_resources_catalog.md#pf-25)†) |
| Docs / community | Extensive docs ([PF-01](04_resources_catalog.md#pf-01), [PF-02](04_resources_catalog.md#pf-02)). Community forum ([PF-07](04_resources_catalog.md#pf-07)†) | IBKR Guides and IBKR Campus ([PF-08](04_resources_catalog.md#pf-08), [PF-11](04_resources_catalog.md#pf-11)†) | Same as IBKR | German-language site ([PF-19](04_resources_catalog.md#pf-19)†) | Help Center ([PF-20](04_resources_catalog.md#pf-20)) |
| Restrictions for a German resident | None found for paper ("anyone globally"). Germany is not named, so confirm at signup | Requires a live account first. EU client accounts are usually held by IBKR Ireland ([PF-17](04_resources_catalog.md#pf-17)†) | None found | A German broker on the IBKR platform ([PF-19](04_resources_catalog.md#pf-19)†, [PF-17](04_resources_catalog.md#pf-17)†) | None ("available globally") ([PF-20](04_resources_catalog.md#pf-20)) |
| S1 fit | **Good**: DAY limit + GTC stop, and the 90-day auto-cancel is longer than the 30-trading-day maximum hold. API available | Good once funded | Manual only. Delayed data. No API | Manual only. Delayed data | **Poor**: no GTC, so the stop would have to be re-entered every session `[INFERENCE]`. No API |
| Catalog status | Verified (core docs) | Verified (funding conflict noted) | Verified ([PF-10](04_resources_catalog.md#pf-10)) + † | Partially verified | Verified (help pages) |

### Table B — QuantConnect, Webull EU, Saxo, Schwab

| Field | QuantConnect paper | Webull EU PaperTrade | Saxo demo / OpenAPI SIM | Schwab thinkorswim paperMoney |
|---|---|---|---|---|
| Free? | Docs are free. A paper deployment needs a **paid live node**, and the Free tier has 0 nodes ([PF-26](04_resources_catalog.md#pf-26), [PF-27](04_resources_catalog.md#pf-27)). An independent reading of the price page: USD 24 per node plus a USD 10 seat ([PF-28](04_resources_catalog.md#pf-28)†) | Yes ([PF-29](04_resources_catalog.md#pf-29)†) | The demo is free for 20 days ([PF-33](04_resources_catalog.md#pf-33)†). The SIM developer token is free ([PF-32](04_resources_catalog.md#pf-32)) | Unverified |
| KYC / deposit / live account | QuantConnect account only. No brokerage account ([PF-26](04_resources_catalog.md#pf-26)) | Webull EU account. Germany is eligible ([PF-30](04_resources_catalog.md#pf-30)). KYC for paper not documented | Demo signup. Germany is listed for *existing* clients, and new-client onboarding may differ ([PF-34](04_resources_catalog.md#pf-34)) | Unverified |
| Markets / instruments | US equities, options, futures, crypto, forex, CFDs ([PF-26](04_resources_catalog.md#pf-26)) | Stocks, ETFs, options ([PF-29](04_resources_catalog.md#pf-29)†) | Multi-asset | Unverified |
| Order types | Market, limit, limit-if-touched, stop market, stop limit, MOO, MOC. TIF: DAY, GTC, GTD ([PF-26](04_resources_catalog.md#pf-26)) | Not documented | Not checked | Unverified |
| API | Yes: the LEAN algorithm itself ([PF-26](04_resources_catalog.md#pf-26), [TL-20](04_resources_catalog.md#tl-20)) | OpenAPI needs an application and approval. The only other route is shared public test accounts ([PF-31](04_resources_catalog.md#pf-31)†) | OpenAPI SIM with one-day developer tokens ([PF-32](04_resources_catalog.md#pf-32)) | Unverified |
| Data | QuantConnect's live feed ([PF-26](04_resources_catalog.md#pf-26)) | "Real-time" (marketing) ([PF-29](04_resources_catalog.md#pf-29)†) | SIM has **no** market data or reporting ([PF-32](04_resources_catalog.md#pf-32)) | Unverified |
| Reset / capital | Starting cash is set in the algorithm or its cash state ([PF-26](04_resources_catalog.md#pf-26)) | "As much simulated buying power as you need". The exact setting is not documented ([PF-29](04_resources_catalog.md#pf-29)†) | SIM is fixed at USD 100,000 ([PF-32](04_resources_catalog.md#pf-32)). The demo expires after 20 days ([PF-33](04_resources_catalog.md#pf-33)†) | Unverified |
| Fill realism | No slippage in paper. Market orders fill at once and in full. Fees USD 0.005/share, min USD 1, max 1% ([PF-26](04_resources_catalog.md#pf-26)) | Not documented | Not documented | Unverified |
| Restrictions for a German resident | None found | NL, DE, ES and IT residents only ([PF-30](04_resources_catalog.md#pf-30)) | See KYC row | Unverified |
| S1 fit | Technically good, but costs money and needs C#/Python coding in LEAN | Manual only (no personal API paper account) | Unsuitable: the demo is too short and SIM has no data | Not assessed. See [unverified_candidates.md](unverified_candidates.md) |
| Catalog status | Verified (+ † for the price) | Partially verified | Mixed | Not in catalog (unverified) |

## Set up Alpaca paper (primary)

Plan about 30 minutes for this. You do it in Lesson 6 ([Chapter 1](02_chapters/ch01-foundations-and-setup.md)) and place the first S1 orders in Lesson 22 ([Chapter 4](02_chapters/ch04-strategy-families.md)).

1. **Read the rules first.** Read [PF-01](04_resources_catalog.md#pf-01) (https://docs.alpaca.markets/us/docs/paper-trading), sections "Getting Started with Paper Trading", "Paper vs Live", "Reset Your Paper Trading Account" and "Rules and Assumptions" (≈ 8 min).
2. **Sign up for a Paper Only Account** with your email address, starting from the PF-01 page. Choose paper only. Do **not** start live onboarding and do **not** deposit money. Live trading is a separate process with Alpaca Securities LLC ([PF-01](04_resources_catalog.md#pf-01), [PF-03](04_resources_catalog.md#pf-03)). If the form refuses a German address, stop and use the IBKR route or the fallback below.
3. **Create a $5,000 paper account.** A new paper account starts at $100k by default. You cannot change its balance later ([PF-01](04_resources_catalog.md#pf-01)). The "New Paper Account" dialog asks for a name and an initial capital ([PF-06](04_resources_catalog.md#pf-06)†). Alpaca staff say you should open a new account with the equity you want ([PF-07](04_resources_catalog.md#pf-07)†). Name it, for example, `S1-5k`, and enter **5000**. If the dialog has no capital field, keep the account and apply the rule in [If virtual capital cannot be set to $5,000](#if-virtual-capital-cannot-be-set-to-5000).
4. **Delete or ignore the default $100k account.** You can hold up to three paper accounts ([PF-06](04_resources_catalog.md#pf-06)†). Always check which account is selected before you place an order.
5. **Ignore buying power.** Margin is enabled in paper ([PF-01](04_resources_catalog.md#pf-01)). A reviewer's new account came with 4× margin ([PF-05](04_resources_catalog.md#pf-05)†), and a blog's account showed $10,000 cash and $40,000 buying power ([PF-06](04_resources_catalog.md#pf-06)†). Buying power is borrowed money, and S1 never uses it. S1 sizes from **equity**, and 5 positions × 20% cap = at most 100% of equity invested, so a cash-only account always has enough money `[INFERENCE]`.
6. **Learn the order ticket before 09 Dec 2026.** S1 uses:
   - a **limit** buy with TIF `day` for entries;
   - a **stop** sell with TIF `gtc` for the initial stop. GTC orders auto-cancel after 90 days, which is longer than S1's 30-trading-day maximum hold ([PF-02](04_resources_catalog.md#pf-02));
   - optionally an **OTO** order, which attaches one stop-loss to the entry order ([PF-02](04_resources_catalog.md#pf-02), https://docs.alpaca.markets/us/docs/orders-at-alpaca).

   Practise once with a buy limit far below the current price, then cancel it. If you use the API instead of the dashboard, PF-02 documents the order fields. The paper account has its own API endpoint (`paper-api.alpaca.markets`, per [PF-01](04_resources_catalog.md#pf-01)). Never commit API keys to git.
7. **Record fees yourself.** Alpaca paper charges no regulatory fees ([PF-01](04_resources_catalog.md#pf-01)). The course assumes **$1 per order** (`COMMISSION_PER_ORDER` in [`exercises/finlearn/config.py`](exercises/finlearn/config.py)). That matches the USD 1.00 minimum per order at IBKR Ireland's Fixed pricing ([PF-15](04_resources_catalog.md#pf-15)). Enter it in the journal's `fees` column.
8. **Label your journal rows.** Put the platform in `data_note`, e.g. `paper Alpaca (IEX data)`. See [08_trade_journal_template.md](08_trade_journal_template.md).

### Data-feed caveats (IEX)

- A Paper Only Account may use **IEX market data only**. The free Basic plan gives real-time data from the IEX exchange alone, with historical data since 2016 ([PF-01](04_resources_catalog.md#pf-01), [PF-04](04_resources_catalog.md#pf-04)). A reviewer reports that paper-only accounts get IEX data even if you pay ([PF-05](04_resources_catalog.md#pf-05)†).
- IEX is a single exchange. Its last price and daily bars can differ from the consolidated prices that Yahoo reports and that the exercises use for signals ([TL-01](04_resources_catalog.md#tl-01)) `[INFERENCE]`. **Compute S1 signals from the daily data in `ex05`, not from the IEX chart.**
- Paper orders are matched against the NBBO, not the IEX quote alone ([PF-01](04_resources_catalog.md#pf-01)). In one test, a market order filled at $769.94 at 9:32 ET rather than at the first IEX print of $771.20 ([PF-05](04_resources_catalog.md#pf-05)†). Always log the **actual** fill price.
- About 10% of paper fills are partial, of random size ([PF-01](04_resources_catalog.md#pf-01)). Log the shares that actually filled, and size the stop to those shares.
- Paper accounts receive no dividends ([PF-01](04_resources_catalog.md#pf-01)). The backtest uses dividend-adjusted prices ([TL-02](04_resources_catalog.md#tl-02)), so paper returns will lag the backtest a little for dividend payers `[INFERENCE]`.

## Backup: IBKR paper

Use this route only if Alpaca is not available to you **and** you already have, or choose to open and fund, an IBKR or LYNX live account. Funding a live account is a real-money decision. This course does not ask you to make it.

1. **Check the requirement.** IBKR offers paper accounts only to existing clients whose live account is funded ([PF-08](04_resources_catalog.md#pf-08), [PF-09](04_resources_catalog.md#pf-09)). EU clients are usually served by Interactive Brokers Ireland ([PF-17](04_resources_catalog.md#pf-17)†).
2. **Request the paper account** in Client Portal by following IBKR's first-time steps in "Request Paper Trading" ([PF-09](04_resources_catalog.md#pf-09), https://www.ibkrguides.com/clientportal/request-paper-trading.htm).
3. **Set the capital.** Paper accounts start with USD 1,000,000. You can reset paper cash equity up to 5× the live account's value. A request made before 4 pm ET takes effect the next business day ([PF-08](04_resources_catalog.md#pf-08), https://www.ibkrguides.com/clientportal/aboutpapertradingaccounts.htm). Resetting to $5,000 should work if your live account holds at least $1,000 `[INFERENCE]`. If it does not work, apply the $5,000-notional rule below.
4. **Orders.** Use a limit DAY buy and a GTC stop sell, as on Alpaca. Stops are always simulated in IBKR paper ([PF-08](04_resources_catalog.md#pf-08)).
5. **API (optional).** The TWS API can connect to the paper account. The default paper port is 7497 for TWS and 4002 for IB Gateway ([PF-12](04_resources_catalog.md#pf-12)†, an older page).
6. **Data.** The paper account mirrors the live account's market-data subscriptions ([PF-08](04_resources_catalog.md#pf-08)). The free US data comes from Cboe One and IEX and is non-consolidated ([PF-13](04_resources_catalog.md#pf-13)†).
7. **Tax side effect of a live account.** IBKR and LYNX are not *steuereinfach* for German residents. They withhold no German flat-rate tax and issue no German tax certificate, so you declare income yourself in Anlage KAP ([PF-17](04_resources_catalog.md#pf-17)†, [PF-18](04_resources_catalog.md#pf-18)†). This matters only for the funded live account, not for paper trades. See Lesson 66 in [Chapter 10](02_chapters/ch10-consolidation-and-go-live.md).

**Without funding.** The IBKR Free Trial needs no money. It gives TWS, IBKR Desktop and IBKR Mobile with data delayed 10–15 minutes ([PF-10](04_resources_catalog.md#pf-10)), but it has no API support ([PF-11](04_resources_catalog.md#pf-11)†). The LYNX demo is similar: Trader Workstation with delayed data. Non-customers cannot save their activity ([PF-19](04_resources_catalog.md#pf-19)†). Both work for manual practice. With delayed data, your logged fill prices are less reliable than the end-of-day fallback below `[INFERENCE]`.

## Fallback: spreadsheet with end-of-day prices

Use [`sheets/paper_trading_fallback.xlsx`](sheets/paper_trading_fallback.xlsx) if no platform works for you, or alongside a platform as a cross-check. It needs only daily open, high, low and close prices. The exercises fetch these through yfinance, for personal use only ([TL-01](04_resources_catalog.md#tl-01), [TL-03](04_resources_catalog.md#tl-03)). Yellow cells are inputs.

| Sheet | What you do there |
|---|---|
| `Rules` | A summary of S1 and the end-of-day fill conventions (below). |
| `Positions` | One row per open position: ticker, entry date, fill, shares, initial stop and the last close. Formulas give planned risk, unrealised P&L, unrealised R and an "EXIT next open" flag when the close is at or below the stop. Cells L1:M3 show open heat against the 4% cap. |
| `Closed trades` | The exact journal columns ([08_trade_journal_template.md](08_trade_journal_template.md)). Column Q computes `r_multiple`; column R offers yes/no for `rule_followed`. Save as CSV to run `ex09` and `ex10`. |
| `Weekly review` | One row per week: trades logged, closed, rules followed, adherence %, sum of R, equity, peak, drawdown %, average slippage and lessons. |

End-of-day fill conventions (the same as `run_s1` in [`exercises/finlearn/backtest.py`](exercises/finlearn/backtest.py), except that you record no 10 bps slippage):

- **Entry.** If the next day's open is at or below your limit, record the open. If only the day's low reached the limit, record the limit. Otherwise the order did not fill: skip the trade.
- **Stop.** A close at or below the stop triggers the exit. Record the **next day's open** as the exit price, even if it gaps lower.
- **Rank, time and earnings exits.** Record the next open after the signal close.

This convention ignores intraday stop fills. It matches the backtest, not a real GTC stop order. The difference is explained in [07_paper_trading_protocol.md](07_paper_trading_protocol.md#order-mechanics).

## If virtual capital cannot be set to $5,000

The rule: **if virtual capital cannot be set to $5,000, size every trade off a $5,000 notional tracked in the journal and ignore the excess buying power.**

In practice:

1. Keep a running **notional equity** in the journal: $5,000 + the sum of closed-trade P&L + open P&L at the last close. Use this number for every sizing, heat and kill-switch calculation.
2. Size each trade with the S1 formula on the notional, not on the platform balance. `ex05` already does this for $5,000 (`ACCOUNT_EQUITY` in [`exercises/finlearn/config.py`](exercises/finlearn/config.py)). If your notional drifts, update that value.
3. Never hold more than 5 S1 positions, or more than 20% of notional in one name, whatever the platform allows.
4. Ignore the platform's own percentage returns, buying power and margin figures. On a $100k account, S1 positions are tiny, so its percentages mean nothing for you.
5. Add the course's $1 per order to `fees` yourself.

## Live brokers are a separate question

A paper platform is not a recommendation of a live broker. If you ever consider live trading, Lesson 67 in [Chapter 10](02_chapters/ch10-consolidation-and-go-live.md) compares German brokers on fees, FX, access to US stocks, tax handling and deposit protection. The go-live conditions are in [10_go_live_checklist.md](10_go_live_checklist.md). The default outcome after 70 lessons is "not yet".
