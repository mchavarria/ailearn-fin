# Trade journal template

One row per trade, 24 columns, in a fixed order. The same columns appear in the CSV template, in the `Closed trades` sheet of the fallback workbook, and in [`exercises/finlearn/journal.py`](exercises/finlearn/journal.py), which `ex09`, `ex10` and `ex11` use to read your journal. Do not rename, reorder or drop any column, or the scripts will stop with "journal is missing columns".

Files:

- [`sheets/trade_journal_template.csv`](sheets/trade_journal_template.csv): the header only. Copy it to start your own journal.
- [`sheets/sample_trade_journal.csv`](sheets/sample_trade_journal.csv): 12 **FICTIONAL** trades used to test the scripts. It has 9 closed trades, adherence of 10/12 = 83.3%, and total R −1.82.
- [`sheets/paper_trading_fallback.xlsx`](sheets/paper_trading_fallback.xlsx): the `Closed trades` sheet has the same columns, a formula for `r_multiple` in column Q and a yes/no list for `rule_followed` in column R. Save it as CSV for the scripts.

How to use the journal is covered in [07_paper_trading_protocol.md](07_paper_trading_protocol.md#per-trade-journal-requirements). Education only; not advice.

## Column definitions

Format rules: dates as `YYYY-MM-DD`; prices in USD with a decimal point and no thousands separator; one row per trade; leave a cell empty if it does not apply yet. If you edit the CSV in Excel with German settings, check that it still uses commas between fields and points for decimals. Excel may switch to semicolons and decimal commas `[INFERENCE]`.

| # | Column | Format | Meaning and how to fill it |
|---|---|---|---|
| 1 | `trade_id` | text, unique | `T01`, `T02`, … in order of signal. |
| 2 | `strategy` | text | `S1` for this course. |
| 3 | `ticker` | text | The US symbol, e.g. `MSFT`. |
| 4 | `setup` | text | Why the trade qualifies, in one line, e.g. `momentum top-5 (126d skip 5), SPY > SMA200`. |
| 5 | `signal_date` | date | The close that produced the signal (the rebalance date). |
| 6 | `entry_date` | date | The session in which the entry filled. Empty if it did not fill. |
| 7 | `planned_entry` | number | The limit price = signal close × 1.005. |
| 8 | `fill_price` | number | The actual average fill price per share. |
| 9 | `shares` | integer | Whole shares actually filled (after any partial fill). |
| 10 | `initial_stop` | number | The stop price placed at entry: fill − 2.5 × ATR(20). Never change it after entry, even if you later move the live order. |
| 11 | `planned_risk` | number, USD | **shares × (fill_price − initial_stop)**: the loss if the initial stop fills exactly at its price. |
| 12 | `exit_rule` | text | The exit rules in force, e.g. `stop 2.5×ATR(20) \| out of top 10 at rebalance \| 30 trading days \| before earnings unless ≥ +1R`. |
| 13 | `exit_date` | date | The session in which the exit filled. Empty while the trade is open. A trade counts as **closed** once this is filled in. |
| 14 | `exit_price` | number | The actual average exit fill. |
| 15 | `exit_reason` | text | One of `stop`, `rank` (out of the top 10), `time` (30 sessions), `earnings`, or `manual` (no rule triggered, which means a breach). |
| 16 | `fees` | number, USD | All costs of the trade so far: real fees plus the course assumption of $1 per order. That is `1.0` while open and `2.0` after a normal round trip. |
| 17 | `r_multiple` | number | **(shares × (exit_price − fill_price) − fees) / planned_risk**. Empty while open. The scripts recompute R from the other columns, so a typing error here does not corrupt the statistics, but keep it correct for yourself. |
| 18 | `rule_followed` | `yes` / `no` | One verdict for the **whole** trade: entry, sizing, stop and exit. One breach anywhere means `no`. Adherence % = share of logged trades with `yes`. |
| 19 | `rule_breach_note` | text | If `no`: which rule, what you did instead and why, in plain words. Empty if `yes`. |
| 20 | `emotion_entry` | one word | How you felt when you placed the entry order. See the tips below. |
| 21 | `emotion_exit` | one word | How you felt when the exit happened. Empty while open. |
| 22 | `earnings_in_hold` | `yes` / `no` | Whether a scheduled earnings report fell between entry and exit (for an open trade: before its planned time exit). |
| 23 | `notes` | text | Anything else: gaps, partial fills, corrections, kill-switch events. |
| 24 | `data_note` | text | Where the prices came from, e.g. `paper Alpaca (IEX data)` or `EOD fallback, Yahoo daily`. The sample uses `FICTIONAL SAMPLE`. |

Derived numbers that the scripts compute from these columns:

- **Hold days** = calendar days from `entry_date` to `exit_date`. These feed the disposition metric in `ex10`: the median hold of winners versus losers.
- **Slippage (bps)** = (fill_price / planned_entry − 1) × 10,000. Negative means better than planned. A buy limit cannot fill above its limit ([OF-01](04_resources_catalog.md#of-01)), so for S1 entries this is zero or negative.
- **Realised equity path** = $5,000 + cumulative P&L of closed trades in exit-date order. It gives the realised drawdown in `ex09`.

## Worked example (FICTIONAL): T01 from the sample journal

The row as stored in [`sheets/sample_trade_journal.csv`](sheets/sample_trade_journal.csv):

| Column | Value |
|---|---|
| trade_id | T01 |
| strategy | S1 |
| ticker | MSFT |
| setup | momentum top-5 (126d skip 5), SPY > SMA200 |
| signal_date | 2026-12-09 |
| entry_date | 2026-12-10 |
| planned_entry | 482.40 |
| fill_price | 481.00 |
| shares | 2 |
| initial_stop | 452.00 |
| planned_risk | 58.00 |
| exit_rule | stop 2.5×ATR(20) \| out of top 10 at rebalance \| 30 trading days \| before earnings unless ≥ +1R |
| exit_date | 2027-01-11 |
| exit_price | 530.00 |
| exit_reason | time |
| fees | 2.00 |
| r_multiple | 1.655 |
| rule_followed | yes |
| rule_breach_note | (empty) |
| emotion_entry | calm |
| emotion_exit | satisfied |
| earnings_in_hold | no |
| notes | Filled below limit at the open. |
| data_note | FICTIONAL SAMPLE |

The computation, step by step:

1. **Planned risk** = shares × (fill − stop) = 2 × (481.00 − 452.00) = 2 × 29.00 = **$58.00**.
2. **P&L after fees** = shares × (exit − fill) − fees = 2 × (530.00 − 481.00) − 2.00 = 98.00 − 2.00 = **$96.00**.
3. **R-multiple** = 96.00 / 58.00 = **+1.655R**. The trade made about 1.66 times what it risked.
4. **Slippage** = (481.00 / 482.40 − 1) × 10,000 ≈ **−29 bps**, i.e. the fill was $1.40 better than the limit.
5. **Hold** = 10 Dec 2026 → 11 Jan 2027 = **32 calendar days**.

**Check the sample against S1, as you would check your own rows.** The sample was invented to test the analysis code, so it does not follow every S1 rule:

- **Sizing.** At $5,000, the S1 risk budget is 0.75% = $37.50. With a $29.00 stop distance, S1 buys floor(37.50 / 29.00) = **1 share**. The 20% cap would allow floor(1,000 / 482.40) = 2. The sample's 2 shares risk $58.00 = 1.16% of equity. All sample trades risk $40–60, above the budget. In your own journal, that is a sizing breach, so `rule_followed` = `no`.
- **Timing.** A time exit for an entry on 10 Dec 2026 comes at the open of **27 Jan 2027**, after 30 NYSE sessions, not on 11 Jan.
- **Fees.** With 1 share, the same $2 fee costs 2 / 29 ≈ 0.07R instead of 2 / 58 ≈ 0.03R. Fixed fees weigh more on small positions.

## Tips for emotion tags

- **Use a short fixed list, always spelled the same way.** `ex10` counts rule breaches per exact tag, so `Anxious`, `anxious ` and `nervous` become three different groups. A suggested list (the sample uses these): `calm`, `confident`, `excited`, `anxious`, `fearful`, `hopeful`, `frustrated`, `satisfied`. Add a word only if none fits, and keep it lowercase.
- **Tag at the moment, not afterwards.** Write `emotion_entry` when you submit the order, before you know the outcome. Write `emotion_exit` when you place the exit or see the stop fill. Tags written later get coloured by the result.
- **There are no bad tags.** The point is to find patterns. In the sample, the two breaches came with `hopeful` at exit (T05 ignored its stop) and `fearful` at exit (T08 took profit early).
- **Watch hold times.** Investors tend to sell winners more readily than losers. In Odean's data, the proportion of gains realised was 0.148 against 0.098 for losses ([PA-22](04_resources_catalog.md#pa-22)). With GTC stops, S1 losers should be short trades. If `ex10` shows your losers' median hold rising towards your winners', check your stops. In the sample, winners' median hold is 30.5 days and losers' is 7.
- **Write the breach note in plain words**, including the feeling: "Close below stop; did not sell; hoped for a rebound." Review these notes in the weekly review ([07_paper_trading_protocol.md](07_paper_trading_protocol.md#weekly-review-template)) and in Chapter 8 ([psychology and discipline](02_chapters/ch08-psychology-and-discipline.md)).
