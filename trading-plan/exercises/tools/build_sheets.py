"""Write the journal CSVs and the two Excel workbooks into ../sheets/.

Run from trading-plan/exercises:  uv run python tools/build_sheets.py
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from finlearn import config  # noqa: E402
from finlearn.journal import COLUMNS  # noqa: E402

SHEETS = config.SHEETS_DIR
INPUT_FILL = PatternFill("solid", fgColor="FFF4CC")
BOLD = Font(bold=True)

# --- Fictional sample journal ------------------------------------------------
# 12 S1 trades, 9 closed and 3 still open. FICTIONAL: invented to exercise the
# analysis code, not real fills. Hand-computed values used by ex09 / ex10:
#   rule_followed: 10 × yes, 2 × no (T05 ignored its stop, T08 took profit early)
#       → adherence = 10 / 12 = 83.33 %
#   closed trades: T01–T09 → 9
#   pnl = shares × (exit − fill) − fees, R = pnl / planned_risk:
#     T01 2×(530−481)−2 = 96.0 / 58.0 = 1.655    T02 5×(168−180.9)−2 = −66.5 / 60.0 = −1.108
#     T03 3×(318−300)−2 = 52.0 / 45.0 = 1.156    T04 1×(1050−1004)−2 = 44.0 / 44.0 = 1.000
#     T05 8×(111−120)−2 = −74.0 / 40.0 = −1.850  T06 2×(337−360)−2 = −48.0 / 44.0 = −1.091
#     T07 3×(286−301.5)−2 = −48.5 / 43.5 = −1.115 T08 1×(1040−1008)−2 = 30.0 / 43.0 = 0.698
#     T09 9×(105−110)−2 = −47.0 / 40.5 = −1.160
#   winners T01 T03 T04 T08, hold 32, 29, 32, 15 days → median 30.5
#   losers  T02 T05 T06 T07 T09, hold 7, 32, 4, 16, 3 days → median 7
#   breaches by emotion_entry: calm 1 (T05), excited 1 (T08)
#   previous closed trade before entry: T01–T05 none (1 breach);
#     T06–T09 after T03's win on 2027-01-08 (1 breach); T10–T12 after T07's loss on 2027-01-27 (0 breaches)
#   realised equity path from 5,000 (by exit date): peak 5,125.50 → low 4,938.00 = −3.66 %
SAMPLE = [
    # id, ticker, signal, entry, planned, fill, shares, stop, exit_date, exit, reason, fees, followed, breach, emo_in, emo_out, notes
    ("T01", "MSFT", "2026-12-09", "2026-12-10", 482.40, 481.00, 2, 452.00, "2027-01-11", 530.00, "time", 2.0, "yes", "", "calm", "satisfied", "Filled below limit at the open."),
    ("T02", "NVDA", "2026-12-09", "2026-12-10", 180.90, 180.90, 5, 168.90, "2026-12-17", 168.00, "stop", 2.0, "yes", "", "anxious", "frustrated", "Gap down through the stop; filled below it."),
    ("T03", "JPM", "2026-12-09", "2026-12-10", 301.50, 300.00, 3, 285.00, "2027-01-08", 318.00, "rank", 2.0, "yes", "", "calm", "calm", "Dropped out of the top 10 at the rebalance."),
    ("T04", "LLY", "2026-12-09", "2026-12-10", 1005.00, 1004.00, 1, 960.00, "2027-01-11", 1050.00, "time", 2.0, "yes", "", "confident", "satisfied", "One share only: price is high relative to the 20% cap."),
    ("T05", "XOM", "2026-12-09", "2026-12-10", 120.60, 120.00, 8, 115.00, "2027-01-11", 111.00, "manual", 2.0, "no", "Close below stop on 2026-12-22 but did not exit; hoped for a rebound.", "calm", "hopeful", "Rule breach: ignored the stop."),
    ("T06", "AVGO", "2027-01-08", "2027-01-11", 361.80, 360.00, 2, 338.00, "2027-01-15", 337.00, "stop", 2.0, "yes", "", "excited", "frustrated", ""),
    ("T07", "GE", "2027-01-08", "2027-01-11", 301.50, 301.50, 3, 287.00, "2027-01-27", 286.00, "stop", 2.0, "yes", "", "calm", "calm", ""),
    ("T08", "COST", "2027-01-08", "2027-01-11", 1010.00, 1008.00, 1, 965.00, "2027-01-26", 1040.00, "manual", 2.0, "no", "Sold early to lock in a gain; no exit rule had triggered.", "excited", "fearful", "Rule breach: took profit early."),
    ("T09", "WMT", "2027-01-08", "2027-01-11", 110.55, 110.00, 9, 105.50, "2027-01-14", 105.00, "stop", 2.0, "yes", "", "anxious", "calm", ""),
    ("T10", "AMZN", "2027-02-08", "2027-02-09", 241.20, 240.00, 4, 229.00, "", "", "", 1.0, "yes", "", "calm", "", "Open position."),
    ("T11", "META", "2027-02-08", "2027-02-09", 703.50, 700.00, 1, 660.00, "", "", "", 1.0, "yes", "", "excited", "", "Open position."),
    ("T12", "GS", "2027-02-08", "2027-02-09", 904.50, 900.00, 1, 858.00, "", "", "", 1.0, "yes", "", "calm", "", "Open position."),
]
EXIT_RULE = "stop 2.5×ATR(20) | out of top 10 at rebalance | 30 trading days | before earnings unless ≥ +1R"


def sample_rows() -> list[dict[str, object]]:
    rows = []
    for (tid, tic, sig, ent, planned, fill, sh, stop, xd, xp, reason, fees, ok, breach, e_in, e_out, notes) in SAMPLE:
        risk = round(sh * (fill - stop), 2)
        r = round((sh * (xp - fill) - fees) / risk, 3) if xp != "" else ""
        rows.append(
            {
                "trade_id": tid,
                "strategy": "S1",
                "ticker": tic,
                "setup": "momentum top-5 (126d skip 5), SPY > SMA200",
                "signal_date": sig,
                "entry_date": ent,
                "planned_entry": planned,
                "fill_price": fill,
                "shares": sh,
                "initial_stop": stop,
                "planned_risk": risk,
                "exit_rule": EXIT_RULE,
                "exit_date": xd,
                "exit_price": xp,
                "exit_reason": reason,
                "fees": fees,
                "r_multiple": r,
                "rule_followed": ok,
                "rule_breach_note": breach,
                "emotion_entry": e_in,
                "emotion_exit": e_out,
                "earnings_in_hold": "no",
                "notes": notes,
                "data_note": "FICTIONAL SAMPLE",
            }
        )
    return rows


def write_csvs() -> None:
    with open(SHEETS / "trade_journal_template.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(COLUMNS)
    with open(SHEETS / "sample_trade_journal.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(sample_rows())


def label_inputs(ws, rows: list[tuple[str, object, str]], first_row: int) -> None:
    """Write (label, value, note) rows; values are yellow input cells."""
    for i, (label, value, note) in enumerate(rows, start=first_row):
        ws.cell(i, 1, label)
        cell = ws.cell(i, 2, value)
        cell.fill = INPUT_FILL
        ws.cell(i, 3, note)


def build_sizing_calculator() -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Calculator"
    ws["A1"] = "Position sizing calculator (education only, not advice). Yellow cells are inputs."
    ws["A1"].font = BOLD
    label_inputs(
        ws,
        [
            ("Account equity (USD)", config.ACCOUNT_EQUITY, "Paper notional"),
            ("Risk per trade", config.RISK_PER_TRADE, "0.0075 = 0.75 %"),
            ("Entry price", 50.0, ""),
            ("Stop price", 47.5, "Must be below entry (long only)"),
            ("ATR(20)", 1.2, "From ex03 or your charting tool"),
            ("ATR multiple", 2.5, "S1 uses 2.5"),
            ("Max position % of equity", config.MAX_POSITION_PCT, "0.20 = 20 %"),
        ],
        first_row=3,
    )
    out = [
        ("Method 1: fixed-fractional (price stop)", None),
        ("Risk budget (USD)", "=B3*B4"),
        ("Stop distance", "=B5-B6"),
        ("Shares by risk", "=IF(B13>0,ROUNDDOWN(B12/B13,0),\"stop must be below entry\")"),
        ("Shares by 20% cap", "=ROUNDDOWN(B3*B9/B5,0)"),
        ("Shares to buy", "=IF(ISNUMBER(B14),MIN(B14,B15),B14)"),
        ("Position value (USD)", "=IF(ISNUMBER(B16),B16*B5,\"\")"),
        ("Actual risk (USD)", "=IF(ISNUMBER(B16),B16*B13,\"\")"),
        ("Method 2: ATR stop", None),
        ("ATR stop price", "=B5-B8*B7"),
        ("Stop distance", "=B5-B20"),
        ("Shares by risk", "=ROUNDDOWN(B12/B21,0)"),
        ("Shares to buy", "=MIN(B22,B15)"),
        ("Actual risk (USD)", "=B23*B21"),
    ]
    for i, (label, formula) in enumerate(out, start=11):
        ws.cell(i, 1, label)
        if formula is None:
            ws.cell(i, 1).font = BOLD
        else:
            ws.cell(i, 2, formula)

    ws["E2"] = "Portfolio heat (open initial risk)"
    ws["E2"].font = BOLD
    for col, head in zip("EFGHI", ["Ticker", "Shares", "Entry", "Stop", "Risk (USD)"]):
        ws[f"{col}3"] = head
        ws[f"{col}3"].font = BOLD
    for r in range(4, 12):
        for col in "EFGH":
            ws[f"{col}{r}"].fill = INPUT_FILL
        ws[f"I{r}"] = f'=IF(F{r}="","",F{r}*MAX(G{r}-H{r},0))'
    ws["H12"] = "Total risk"
    ws["I12"] = "=SUM(I4:I11)"
    ws["H13"] = "Heat % of equity"
    ws["I13"] = "=I12/B3"
    ws["H14"] = "Heat cap"
    ws["I14"] = config.MAX_HEAT
    ws["H15"] = "Within cap?"
    ws["I15"] = '=IF(I13<=I14,"yes","NO - do not add risk")'

    ws["E18"] = "Kelly fraction (for intuition only, never bet full Kelly)"
    ws["E18"].font = BOLD
    ws["E19"], ws["F19"] = "Win probability p", 0.55
    ws["E20"], ws["F20"] = "Payoff ratio b (avg win / avg loss)", 1.0
    ws["F19"].fill = ws["F20"].fill = INPUT_FILL
    ws["E21"], ws["F21"] = "Full Kelly f* = p - (1-p)/b", "=F19-(1-F19)/F20"
    ws["E22"], ws["F22"] = "Half Kelly", "=F21/2"
    ws["E23"] = "Your p and b are estimates from small samples; errors make full Kelly dangerous."
    for col, width in {"A": 38, "B": 14, "C": 30, "E": 34, "F": 10, "G": 10, "H": 16, "I": 22}.items():
        ws.column_dimensions[col].width = width
    wb.save(SHEETS / "position_sizing_calculator.xlsx")


def build_fallback_workbook() -> None:
    wb = Workbook()
    rules = wb.active
    rules.title = "Rules"
    lines = [
        "Paper-trading fallback (end-of-day prices). Education only, not advice.",
        "Use this workbook only if no paper-trading platform works for you (05_platform_comparison.md).",
        "",
        "Strategy S1 (full text: 07_paper_trading_protocol.md)",
        "Regime: new entries only if SPY close > its 200-day simple moving average.",
        "Every 20 trading days: rank the universe by 126-day return skipping the last 5 days; target the top 5.",
        "Entry: limit = signal close × 1.005, valid for the next session only; unfilled → skip.",
        "Initial stop: entry − 2.5 × ATR(20).",
        "Size: min(0.75% of equity / stop distance, 20% of equity / price), whole shares.",
        "Exits: stop hit; out of top 10 at a rebalance; after 30 trading days; before earnings unless ≥ +1R.",
        "Limits: max 5 positions; portfolio heat ≤ 4%; equity −10% from peak → no new entries, review.",
        "",
        "Fill convention for EOD paper trading: if the next day's open ≤ limit, record the open; if only the low ≤ limit, record the limit.",
        "A stop is triggered by a close at or below it; record the next day's open as the exit.",
    ]
    for i, line in enumerate(lines, start=1):
        rules.cell(i, 1, line)
    rules["A1"].font = rules["A4"].font = BOLD
    rules.column_dimensions["A"].width = 120

    pos = wb.create_sheet("Positions")
    heads = ["Ticker", "Entry date", "Fill price", "Shares", "Initial stop", "Planned risk (USD)", "Last close (EOD)", "Unrealised P&L", "Unrealised R", "Stop hit?"]
    for c, h in enumerate(heads, start=1):
        pos.cell(1, c, h).font = BOLD
    for r in range(2, 12):
        for c in (1, 2, 3, 4, 5, 7):
            pos.cell(r, c).fill = INPUT_FILL
        pos.cell(r, 6, f'=IF(D{r}="","",D{r}*(C{r}-E{r}))')
        pos.cell(r, 8, f'=IF(OR(D{r}="",G{r}=""),"",D{r}*(G{r}-C{r}))')
        pos.cell(r, 9, f'=IF(OR(H{r}="",F{r}=""),"",H{r}/F{r})')
        pos.cell(r, 10, f'=IF(OR(G{r}="",E{r}=""),"",IF(G{r}<=E{r},"EXIT next open",""))')
    pos["L1"], pos["M1"] = "Account equity (USD)", config.ACCOUNT_EQUITY
    pos["L2"], pos["M2"] = "Open heat (USD)", "=SUM(F2:F11)"
    pos["L3"], pos["M3"] = "Heat % (cap 4%)", "=M2/M1"
    pos["M1"].fill = INPUT_FILL
    for col, width in zip("ABCDEFGHIJKLM", [10, 12, 11, 8, 11, 17, 15, 15, 13, 15, 2, 20, 12]):
        pos.column_dimensions[col].width = width

    closed = wb.create_sheet("Closed trades")
    for c, h in enumerate(COLUMNS, start=1):
        closed.cell(1, c, h).font = BOLD
    yes_no = DataValidation(type="list", formula1='"yes,no"', allow_blank=True)
    closed.add_data_validation(yes_no)
    yes_no.add("R2:R200")
    for r in range(2, 201):
        closed.cell(r, 17, f'=IF(OR(M{r}="",K{r}="",K{r}=0),"",(I{r}*(N{r}-H{r})-P{r})/K{r})')

    review = wb.create_sheet("Weekly review")
    heads = ["Week ending", "Trades logged", "Closed trades", "Rules followed", "Adherence %", "Sum of R (closed)", "Equity (EOD)", "Peak equity", "Drawdown %", "Avg slippage (bps)", "Lessons / changes"]
    for c, h in enumerate(heads, start=1):
        review.cell(1, c, h).font = BOLD
    for r in range(2, 30):
        for c in (1, 2, 3, 4, 6, 7, 10, 11):
            review.cell(r, c).fill = INPUT_FILL
        review.cell(r, 5, f'=IF(B{r}="","",IF(B{r}=0,"",D{r}/B{r}))')
        review.cell(r, 8, f'=IF(G{r}="","",MAX($G$2:G{r}))')
        review.cell(r, 9, f'=IF(G{r}="","",G{r}/H{r}-1)')
    review.column_dimensions["K"].width = 50
    wb.save(SHEETS / "paper_trading_fallback.xlsx")


def main() -> None:
    SHEETS.mkdir(parents=True, exist_ok=True)
    write_csvs()
    build_sizing_calculator()
    build_fallback_workbook()
    for name in ["trade_journal_template.csv", "sample_trade_journal.csv", "position_sizing_calculator.xlsx", "paper_trading_fallback.xlsx"]:
        print("wrote", SHEETS / name)


if __name__ == "__main__":
    main()
