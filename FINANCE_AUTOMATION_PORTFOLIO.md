# Finance Analytics & Automation Portfolio — Ritik Srivastava

Three new independent case studies for FP&A, Financial Analyst, Business Finance and Finance Automation roles.

> Northstar Retail Pvt Ltd is fictional. All records, amounts, budgets, invoices and results are synthetic portfolio data. These are independent demonstrations, not client/employer work or production deployments.

| Project | Business question | Tools |
|---|---|---|
| [08 — Finance Operations Automation Agent](projects/08-finance-ops-agent/README.md) | Which bank/GL and AP exceptions need human review? | Python, SQL, optional LLM API, Excel, Power BI |
| [09 — Driver-Based FP&A Forecast](projects/09-driver-based-fpa-forecast/README.md) | How do orders, average order value, margin and operating costs explain performance vs budget? | Python, SQL, Excel, Power BI DAX |
| [10 — Working Capital Control Tower](projects/10-working-capital-control-tower/README.md) | How much cash is tied up in AR, AP and inventory, and does the 13-week plan stay above the cash floor? | Python, SQL, Excel, Power BI DAX |

## Local project bundle

The complete runnable source/data/test bundle and the Excel model are shared with the candidate as downloadable artifacts in the related ChatGPT conversation. The repository pages document the method and limitations.

## Finance Operations Agent controls

- Matches only unique normalized reference + exact signed amount pairs.
- Ambiguous duplicates, missing references and amount differences remain open.
- Flags possible duplicate AP payments using vendor + invoice + amount.
- Deterministic rules remain the control baseline.
- Optional LLM output is advisory only; no payments, journal posting, approvals, email sending, bank connections or ERP write-back.

## Reproducibility

Run the local project bundle with Python 3.10+:
```bash
python -m unittest discover -s tests -v
python run_all.py
```

The full local bundle contains synthetic CSV inputs, Python source, SQL, DAX, Power BI model instructions, tests, an Excel control workbook and sample output reports. A native Power BI `.pbix` is not included; it must be built and visually validated in Power BI Desktop.
