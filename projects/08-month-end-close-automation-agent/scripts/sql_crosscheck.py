"""Independent check: recompute the key results in SQL and compare with the agent's tool output.
Run:  python scripts/sql_crosscheck.py   (exits non-zero on any difference)"""
import re
import sqlite3
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from agent import tools  # noqa: E402


def sql_results() -> dict:
    con = sqlite3.connect(":memory:")
    for t in ("cash_book", "bank_statement", "vendor_payments", "budget_vs_actual"):
        pd.read_csv(ROOT / "data" / f"{t}.csv").to_sql(t, con, index=False)
    text = (ROOT / "sql" / "controls.sql").read_text()
    out = {}
    for name, body in re.findall(r"-- name: (\w+)\n(.*?);", text, flags=re.S):
        out[name] = pd.read_sql(body, con)
    return out


def main() -> int:
    q = sql_results()
    rec, dup, var = tools.bank_reconciliation(), tools.duplicate_payments(), tools.variance_analysis()
    ex = rec["exceptions"]
    checks = [
        ("duplicate excess paid", round(q["duplicate_payments"].excess_paid.sum(), 2), dup["recoverable_amount"]),
        ("amount mismatches", len(q["amount_mismatch"]), int((ex.category == "amount_mismatch").sum())),
        ("book-only items", len(q["book_not_in_bank"]), int((ex.side == "book_only").sum())),
        ("bank-only items", len(q["bank_not_in_book"]), int((ex.side == "bank_only").sum())),
        ("material variance lines", len(q["material_variances"]), len(var["material"])),
    ]
    bad = 0
    for label, sql_v, py_v in checks:
        ok = sql_v == py_v
        bad += not ok
        print(f"{'OK ' if ok else 'DIFF'} {label}: sql={sql_v} agent={py_v}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
