"""Deterministic finance tools. The agent (offline or LLM) only calls these;
every number in the final report comes from here, never from free text."""
from __future__ import annotations

from datetime import timedelta
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"


def load(name: str) -> pd.DataFrame:
    df = pd.read_csv(DATA / name)
    for col in ("date", "pay_date"):
        if col in df.columns:
            df[col] = pd.to_datetime(df[col])
    return df


def bank_reconciliation(date_window_days: int = 3) -> dict:
    """Match cash book to bank statement. Pass 1: same ref and amount.
    Pass 2: same amount, date within window (one-to-one). Rest is classified."""
    book, bank = load("cash_book.csv"), load("bank_statement.csv")
    book["matched"], bank["matched"] = False, False
    pairs = []

    for bi, b in book.iterrows():
        hit = bank[(~bank.matched) & (bank.ref == b.ref) & (bank.amount.round(2) == round(b.amount, 2))]
        if len(hit):
            bj = hit.index[0]
            book.at[bi, "matched"], bank.at[bj, "matched"] = True, True
            pairs.append((bi, bj, "ref+amount"))

    for bi, b in book[~book.matched].iterrows():
        lo, hi = b.date - timedelta(days=date_window_days), b.date + timedelta(days=date_window_days)
        hit = bank[(~bank.matched) & (bank.amount.round(2) == round(b.amount, 2)) & bank.date.between(lo, hi)]
        if len(hit):
            bj = hit.index[0]
            book.at[bi, "matched"], bank.at[bj, "matched"] = True, True
            pairs.append((bi, bj, "amount+date"))

    items = []
    # amount mismatch: same ref on both sides, different amount
    for bi, b in book[~book.matched].iterrows():
        same_ref = bank[(~bank.matched) & (bank.ref == b.ref)]
        if len(same_ref):
            bj = same_ref.index[0]
            diff = round(same_ref.at[bj, "amount"] - b.amount, 2)
            items.append(dict(side="both", ref=b.ref, description=b.description, amount=diff,
                              category="amount_mismatch", action="Correct the cash book entry"))
            book.at[bi, "matched"], bank.at[bj, "matched"] = True, True
    for _, r in book[~book.matched].iterrows():
        cat = "deposit_in_transit" if r.amount > 0 else "cheque_not_presented"
        items.append(dict(side="book_only", ref=r.ref, description=r.description, amount=r.amount,
                          category=cat, action="Timing item: carry forward, no journal"))
    for _, r in bank[~bank.matched].iterrows():
        if "charge" in r.description.lower() or "interest" in r.description.lower():
            cat, act = "bank_charge_or_interest", "Post journal in books"
        else:
            cat, act = "unidentified_bank_credit" if r.amount > 0 else "unidentified_bank_debit", "Investigate and allocate"
        items.append(dict(side="bank_only", ref=r.ref, description=r.description, amount=r.amount,
                          category=cat, action=act))
    items_df = pd.DataFrame(items)
    return {
        "matched_pairs": len(pairs),
        "book_lines": len(book),
        "bank_lines": len(bank),
        "exceptions": items_df,
        "book_balance": round(book.amount.sum(), 2),
        "bank_balance": round(bank.amount.sum(), 2),
    }


def duplicate_payments() -> dict:
    """Same vendor + invoice number + amount paid more than once."""
    p = load("vendor_payments.csv")
    key = ["vendor", "invoice_no", "amount"]
    dup = p[p.duplicated(key, keep=False)].sort_values(key + ["pay_date"])
    extra = p[p.duplicated(key, keep="first")]
    return {"duplicate_rows": dup, "recoverable_amount": round(extra.amount.sum(), 2), "count": len(extra)}


def variance_analysis(min_pct: float = 10.0, min_abs: float = 50_000.0) -> dict:
    """Budget vs actual for the latest month. Revenue above budget is favourable;
    cost above budget is unfavourable. Material = beyond both thresholds."""
    df = load("budget_vs_actual.csv")
    df["variance"] = df.actual - df.budget
    df["variance_pct"] = (df.variance / df.budget * 100).round(1)
    df["favourable"] = ((df.type == "Revenue") & (df.variance > 0)) | ((df.type != "Revenue") & (df.variance < 0))
    latest = df.month.max()
    cur = df[df.month == latest].copy()
    cur["material"] = (cur.variance_pct.abs() >= min_pct) & (cur.variance.abs() >= min_abs)
    return {"month": latest, "table": cur, "all_months": df,
            "material": cur[cur.material].sort_values("variance", key=lambda s: -s.abs())}


def line_trend(line: str) -> dict:
    """Drill-down used when a line is material: how did it behave over the months?"""
    df = variance_analysis()["all_months"]
    t = df[df.line == line][["month", "budget", "actual", "variance_pct"]]
    return {"line": line, "trend": t}
