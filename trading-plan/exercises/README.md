# Exercises

Runnable Python scripts for the 70-lesson plan. Each script is split into cells (`# %% Part A — …`) that you can run one at a time in VS Code, and ends with a self-check that prints `SELF-CHECK PASSED: exNN`.

Education only, not financial advice. Backtest and paper numbers describe the past under stated assumptions; they are not forecasts.

## Run

You need [uv](https://docs.astral.sh/uv/). It installs Python 3.12 for this folder if needed.

```sh
cd trading-plan/exercises
uv sync                                   # create .venv with the pinned packages (uv.lock)
uv run python run_all.py --synthetic      # every exercise on generated data: offline, deterministic
uv run python run_all.py --real           # the same exercises on free daily data (needs internet)
uv run python ex06_backtest_v1.py         # one exercise, real data
uv run python ex06_backtest_v1.py --synthetic
```

Cell mode in VS Code: open this folder, install the Python and Jupyter extensions, select the `.venv` interpreter, then click **Run Cell** above any `# %%` line. `ipykernel`, which cell mode needs, is already a project dependency.

- Outputs go to `output/` (not committed). Downloaded prices are cached per day in `data/cache/` (not committed).
- `run_all.py` runs `tools/build_sheets.py` and `tools/make_figures.py` first, then `ex01`…`ex12`, and writes [`TEST_LOG.md`](TEST_LOG.md).
- `ex09`, `ex10` and `ex11` read `../sheets/sample_trade_journal.csv` by default. That file is a FICTIONAL sample. Pass `--journal path/to/your.csv` to analyse your own journal.
- Shared settings (account size, risk limits, costs, periods) live in [`finlearn/config.py`](finlearn/config.py).

## Scripts and tested status

Status comes from [`TEST_LOG.md`](TEST_LOG.md) (run on 2026-11-18, Python 3.12.12, macOS arm64).

| Script | Lessons | What it does | Synthetic | Real data |
|---|---|---|---|---|
| `ex01_setup_check.py` | L6 | Library versions, load SPY, plot | PASS | PASS |
| `ex02_returns_volatility.py` | L8–L13 (Project 1) | Simple vs log returns, volatility, fat tails, autocorrelation, drawdown, small samples for 10 stocks | PASS | PASS |
| `ex03_position_sizing.py` | L15–L18, L20 | Fixed-fractional and ATR sizing, Kelly, portfolio heat | PASS | PASS |
| `ex04_risk_of_ruin.py` | L19–L20 (Project 2) | Monte Carlo drawdown risk vs risk per trade; gambler's-ruin check | PASS | PASS |
| `ex05_strategy_signals.py` | L22–L27, L44 | Momentum, trend, pullback and breakout signals; today's S1 candidates | PASS | PASS |
| `ex06_backtest_v1.py` | L29–L31, L33–L34 (Project 3) | S1 backtest with costs; look-ahead, cost and no-signal tests | PASS | PASS |
| `ex07_backtestingpy_compare.py` | L32 | Same SMA200 rule in vectorised pandas and in backtesting.py | PASS | PASS |
| `ex08_validation.py` | L36–L41 (Project 4) | IS/OOS, walk-forward, sensitivity, deflated Sharpe, trade bootstrap, regimes, noise control | PASS | PASS |
| `ex09_paper_vs_backtest.py` | L47–L48, L64 | Journal adherence, R, slippage; paper vs backtest distribution | PASS | PASS |
| `ex10_bias_audit.py` | L50–L55 | Disposition metric, breaches by emotion, behaviour after wins and losses | PASS | PASS |
| `ex11_portfolio_risk.py` | L57–L62 | Correlations (60-day vs 1-year), sector exposure, 2008/2020/2022 stress windows | PASS | PASS |
| `ex12_final_report.py` | L64, L69 | Builds `output/final_report.md` with computed go-live items | PASS | PASS |

"Real data: PASS" means the script ran end to end on the data available that day and its shape and no-NaN checks passed. The numbers themselves change as new data arrive.

## Data limitations (read before trusting any number)

- **Source and terms.** Real mode downloads daily prices from Yahoo Finance through the open-source `yfinance` library. Yahoo's terms allow personal, non-commercial use only. Do not redistribute the cached files. yfinance is not affiliated with Yahoo and can break when Yahoo changes its site. See [`06_data_and_tools.md`](../06_data_and_tools.md).
- **Adjusted prices.** Prices are adjusted for splits and dividends (`auto_adjust=True`). That is right for returns, but old prices will not match the quotes printed at the time.
- **Survivorship bias.** [`data/universe.csv`](data/universe.csv) lists 40 of *today's* large US companies. Testing on them in 2005 quietly assumes you knew which firms would survive and grow. This inflates backtest results (Lesson 30).
- **Missing rules.** The backtest has no earnings calendar, so S1's earnings rule is not simulated. Stops are checked on daily closes, and the market impact of orders is ignored.
- **Fallback source.** If Yahoo fails, `finlearn/data.py` tries Stooq's CSV endpoint. Research on 2026-11-18 indicates that Stooq now requires an API key (see `research-notes/tools.md`), so this fallback may fail too. In that case, use `--synthetic`. The scripts never switch to synthetic data silently.
- **Synthetic mode** uses random prices with known properties. It checks that the code is correct. It says nothing about markets.
