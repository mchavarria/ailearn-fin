"""Run every exercise and both tools, then record the results in TEST_LOG.md.

Usage (from trading-plan/exercises):
    uv run python run_all.py --synthetic   # offline, deterministic
    uv run python run_all.py --real        # downloads free daily data
Exit code 1 if anything fails.
"""

from __future__ import annotations

import argparse
import importlib.metadata as md
import os
import platform
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "TEST_LOG.md"
TOOLS = ["tools/build_sheets.py", "tools/make_figures.py"]
PACKAGES = ["numpy", "pandas", "matplotlib", "scipy", "statsmodels", "yfinance", "openpyxl", "backtesting"]
TIMEOUT = 600


def run(script: str, extra: list[str]) -> tuple[bool, float, str]:
    env = {**os.environ, "MPLBACKEND": "Agg"}
    start = time.time()
    try:
        proc = subprocess.run(
            [sys.executable, script, *extra], cwd=HERE, env=env, capture_output=True, text=True, timeout=TIMEOUT
        )
    except subprocess.TimeoutExpired:
        return False, time.time() - start, f"timeout after {TIMEOUT} s"
    ok = proc.returncode == 0
    if ok and script.startswith("ex"):
        ok = f"SELF-CHECK PASSED: {script[:4]}" in proc.stdout
    tail = "\n".join((proc.stderr or proc.stdout).strip().splitlines()[-8:])
    return ok, time.time() - start, "" if ok else tail


def upsert(mode: str, section: str) -> None:
    header = "# Exercise test log\n\nWritten by `run_all.py`. One section per mode; rerunning replaces that section.\n"
    text = LOG.read_text(encoding="utf-8") if LOG.exists() else header
    pattern = re.compile(rf"^## Mode: {mode}\n.*?(?=^## Mode: |\Z)", re.S | re.M)
    if pattern.search(text):
        text = pattern.sub(lambda _: section, text)
    else:
        text = text.rstrip("\n") + "\n\n" + section
    LOG.write_text(text.rstrip("\n") + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--synthetic", action="store_true")
    group.add_argument("--real", action="store_true")
    args = parser.parse_args()
    mode = "real" if args.real else "synthetic"
    extra = [] if args.real else ["--synthetic"]

    scripts = sorted(p.name for p in HERE.glob("ex[0-9][0-9]_*.py"))
    # Tools first: ex09/ex10/ex11 read the sample journal that build_sheets.py writes.
    results = []
    for script in TOOLS + scripts:
        ok, secs, err = run(script, [] if script in TOOLS else extra)
        print(f"{'PASS' if ok else 'FAIL'}  {script}  ({secs:.1f} s)")
        if err:
            print("      " + err.replace("\n", "\n      "))
        results.append((script, ok, secs, err))

    lines = [
        f"## Mode: {mode}",
        "",
        f"- Run at: {datetime.now().strftime('%Y-%m-%d %H:%M')} (local time)",
        f"- Python: {platform.python_version()} ({platform.system()} {platform.machine()})",
        "- Packages: " + ", ".join(f"{p} {md.version(p)}" for p in PACKAGES),
        "",
        "| Script | Result | Seconds |",
        "|---|---|---|",
        *[f"| `{s}` | {'PASS' if ok else 'FAIL'} | {secs:.1f} |" for s, ok, secs, _ in results],
        "",
    ]
    for s, ok, _, err in results:
        if not ok:
            lines += [f"Failure tail for `{s}`:", "", "```", err, "```", ""]
    upsert(mode, "\n".join(lines))
    failed = [s for s, ok, _, _ in results if not ok]
    print(f"\n{len(results) - len(failed)}/{len(results)} passed; log: {LOG.name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
