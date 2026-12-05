"""Shared, learner-editable defaults for every exercise.

The paper account is a $5,000 USD *notional* standing in for the learner's
€5,000 of realistic capital. FX conversion is ignored on purpose to keep the
arithmetic simple (see Lessons 3 and 67 for why FX matters in real life).
"""

from pathlib import Path

# --- Account -------------------------------------------------------------
ACCOUNT_EQUITY = 5000.0
ACCOUNT_CCY = "USD"

# --- Risk limits (copied from 07_paper_trading_protocol.md) ---------------
RISK_PER_TRADE = 0.0075  # 0.75 % of equity lost if the initial stop is hit
MAX_POSITIONS = 5
MAX_POSITION_PCT = 0.20  # no single position larger than 20 % of equity
MAX_HEAT = 0.04  # sum of open initial risk across positions ≤ 4 % of equity
KILL_SWITCH_DD = 0.10  # equity 10 % below its peak → no new entries, review

# --- Cost assumptions ----------------------------------------------------
COMMISSION_PER_ORDER = 1.0  # USD per order (buy or sell)
SLIPPAGE_BPS = 10  # 0.10 % worse than the reference price on every fill

# --- Backtest periods ----------------------------------------------------
START = "2005-01-01"
IS_END = "2016-12-31"  # in-sample ends here; out-of-sample runs 2017 → latest

# --- Paths ---------------------------------------------------------------
EXERCISES_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = EXERCISES_DIR / "data"
CACHE_DIR = DATA_DIR / "cache"
OUTPUT_DIR = EXERCISES_DIR / "output"
SHEETS_DIR = EXERCISES_DIR.parent / "sheets"
