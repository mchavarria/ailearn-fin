"""Exercise 03 — position sizing and portfolio heat (Lessons 15–18, 20).

Run:  uv run python ex03_position_sizing.py [--synthetic]
Output: output/ex03_sizing.csv, output/ex03_heat.csv
Compare the numbers with sheets/position_sizing_calculator.xlsx.
"""

# %% Part A — Fixed-fractional sizing by hand
import argparse

import pandas as pd

from finlearn.config import ACCOUNT_EQUITY, MAX_HEAT, MAX_POSITION_PCT, OUTPUT_DIR, RISK_PER_TRADE
from finlearn.data import market_data
from finlearn.sizing import atr, atr_shares, fixed_fractional_shares, kelly_fraction, portfolio_heat

parser = argparse.ArgumentParser()
parser.add_argument("--synthetic", action="store_true")
args, _ = parser.parse_known_args()
OUTPUT_DIR.mkdir(exist_ok=True)

# Risk 1 % of $5,000 = $50. Entry 50, stop 47.50 → $2.50 risk per share → 20 shares.
shares_example = fixed_fractional_shares(5000, 0.01, 50.0, 47.5)
print("Example: 5000 × 1 % / (50 − 47.5) =", shares_example, "shares")

# %% Part B — ATR-based stops and sizes for real (or synthetic) stocks
TICKERS = ["AAPL", "JPM", "XOM", "PG", "CAT"]
prices, _ = market_data(args.synthetic, tickers=TICKERS)
rows = []
for ticker, df in list(prices.items())[:5]:
    entry = float(df["Close"].iloc[-1])
    a = float(atr(df, 20).iloc[-1])
    stop = entry - 2.5 * a
    by_risk = atr_shares(ACCOUNT_EQUITY, RISK_PER_TRADE, entry, a, 2.5)
    by_cap = int(ACCOUNT_EQUITY * MAX_POSITION_PCT // entry)
    shares = min(by_risk, by_cap)
    rows.append(
        {
            "ticker": ticker,
            "entry": round(entry, 2),
            "atr20": round(a, 2),
            "stop": round(stop, 2),
            "shares_by_risk": by_risk,
            "shares_by_20pct_cap": by_cap,
            "shares": shares,
            "position_value": round(shares * entry, 2),
            "risk_usd": round(shares * (entry - stop), 2),
        }
    )
sizing = pd.DataFrame(rows)
print(sizing.to_string(index=False))
# Question: for which stocks does the 20 % cap bind instead of the risk budget? Why?

# %% Part C — Kelly and fractional Kelly
f_full = kelly_fraction(0.55, 1.0)
print(f"Kelly for p = 0.55, b = 1: {f_full:.2f} of capital per bet; half Kelly = {f_full / 2:.2f}")
# Your real p and b are uncertain estimates. Overestimating them makes full Kelly ruinous.

# %% Part D — Portfolio heat
book = [{"ticker": f"P{i}", "shares": 15, "entry": 52.5, "stop": 50.0} for i in range(5)]  # $37.50 risk each
heat = portfolio_heat(book, ACCOUNT_EQUITY)
heat_table = pd.DataFrame(book).assign(risk_usd=lambda d: d.shares * (d.entry - d.stop))
heat_table["risk_pct"] = heat_table["risk_usd"] / ACCOUNT_EQUITY
print(heat_table.to_string(index=False))
print(f"Total heat {heat:.2%} (cap {MAX_HEAT:.0%}) — a 6th position at 0.75 % would breach the cap.")

# %% Part E — Save
sizing.to_csv(OUTPUT_DIR / "ex03_sizing.csv", index=False)
heat_table.to_csv(OUTPUT_DIR / "ex03_heat.csv", index=False)
print("saved output/ex03_sizing.csv and output/ex03_heat.csv")

# %% Self-check
assert shares_example == 20
assert abs(kelly_fraction(0.55, 1.0) - 0.10) < 1e-12
assert abs(heat - 0.0375) < 1e-12
assert len(sizing) == 5 and not sizing.isna().any().any()
assert (sizing["risk_usd"] <= ACCOUNT_EQUITY * RISK_PER_TRADE + 1e-9).all(), "no position may risk more than 0.75 %"
print("SELF-CHECK PASSED: ex03")
