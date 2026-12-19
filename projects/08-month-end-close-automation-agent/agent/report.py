"""Turn tool results into: exceptions CSV, Excel workbook, Power BI CSVs, markdown summary."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "outputs"


def inr(x: float) -> str:
    return f"Rs {x:,.0f}"


def commentary(results: dict) -> str:
    """Template commentary. Every figure is read from tool output."""
    lines = []
    rec = results["bank_reconciliation"]
    ex = rec["exceptions"]
    cats = ex.category.value_counts().to_dict()
    lines.append(f"**Bank reconciliation:** {rec['matched_pairs']} of {rec['book_lines']} book lines matched automatically; "
                 f"{len(ex)} items need attention ({', '.join(f'{v} {k.replace('_', ' ')}' for k, v in cats.items())}).")
    unid = ex[ex.category.str.startswith("unidentified")]
    if len(unid):
        lines.append(f"- Unidentified bank items worth {inr(unid.amount.abs().sum())} need an owner before close.")
    mm = ex[ex.category == "amount_mismatch"]
    if len(mm):
        lines.append(f"- {len(mm)} cash book entries differ from the bank by {inr(mm.amount.abs().sum())} in total; correct the book.")
    dup = results["duplicate_payments"]
    lines.append(f"**Duplicate payments:** {dup['count']} found, {inr(dup['recoverable_amount'])} to recover from vendors.")
    var = results["variance_analysis"]
    mat = var["material"]
    lines.append(f"**Budget vs actual ({var['month']}):** {len(mat)} material line{'' if len(mat) == 1 else 's'} (threshold: 10% and Rs 50,000).")
    for _, r in mat.iterrows():
        tr = results.get(f"line_trend:{r.line}")
        trend = ""
        if tr is not None:
            pct = tr["trend"].variance_pct.tolist()
            kind = "a one-off this month" if len(pct) > 1 and abs(pct[-1]) > 2 * max(abs(p) for p in pct[:-1] + [0.5]) else "part of a trend"
            trend = f" Earlier months: {pct[:-1]}%, so it looks like {kind}."
        lines.append(f"- {r.line}: {r.variance_pct:+.1f}% vs budget ({inr(r.variance)}), "
                     f"{'favourable' if r.favourable else 'unfavourable'}.{trend}")
    return "\n".join(lines)


def write_all(run) -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / "powerbi").mkdir(exist_ok=True)
    res = run.results
    ex = res["bank_reconciliation"]["exceptions"]
    dup = res["duplicate_payments"]["duplicate_rows"]
    var_all = res["variance_analysis"]["all_months"]
    cur = res["variance_analysis"]["table"]
    ex.to_csv(OUT / "bank_exceptions.csv", index=False)
    dup.to_csv(OUT / "duplicate_payments.csv", index=False)
    cur.to_csv(OUT / "variance_latest_month.csv", index=False)
    var_all.to_csv(OUT / "powerbi" / "fact_budget_actual.csv", index=False)
    ex.to_csv(OUT / "powerbi" / "fact_bank_exceptions.csv", index=False)
    pd.DataFrame(run.trace).to_csv(OUT / "powerbi" / "agent_trace.csv", index=False)

    text = commentary(res)
    (OUT / "close_summary.md").write_text("# Month-end close summary (synthetic data)\n\n" + text + "\n")

    with pd.ExcelWriter(OUT / "close_pack.xlsx", engine="openpyxl") as xw:
        pd.DataFrame({"Check": ["Matched pairs", "Bank exceptions", "Duplicate payments", "Material variances"],
                      "Result": [res["bank_reconciliation"]["matched_pairs"], len(ex),
                                 res["duplicate_payments"]["count"], len(res["variance_analysis"]["material"])]}
                     ).to_excel(xw, "Summary", index=False)
        ex.to_excel(xw, "Bank exceptions", index=False)
        dup.to_excel(xw, "Duplicate payments", index=False)
        cur.to_excel(xw, "Variance", index=False)
        pd.DataFrame(run.trace).to_excel(xw, "Agent trace", index=False)
        for ws in xw.book.worksheets:
            for col in ws.columns:
                ws.column_dimensions[col[0].column_letter].width = min(40, max(len(str(c.value or "")) for c in col) + 2)
            ws.freeze_panes = "A2"
