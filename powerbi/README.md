# Power BI model guide — Finance Analytics & Automation portfolio

## Import generated CSVs
- `outputs/fpa/fpa_monthly_variance.csv` → `FactFPAMonthly`
- `outputs/finance_ops/agent_review.csv` → `FactExceptionReview`
- `outputs/finance_ops/reconciliation_summary.csv` → `FactReconciliationSummary`
- `outputs/working_capital/weekly_cash_forecast.csv` → `FactWeeklyCash`
- `outputs/working_capital/working_capital_summary.csv` → `FactWorkingCapitalSummary`

## Recommended model
Create a Date dimension. Relate Date[Date] one-to-many to FP&A month and cash week start. Keep single-direction filters from dimensions to facts. Use a small priority dimension for exception filtering.

## Report pages
1. Executive Overview — actual/budget revenue, variance, contribution, DSO/DPO/DIO/CCC, cash and open exceptions.
2. Finance Operations — matches, exceptions by source/reason/priority and possible AP duplicates.
3. FP&A & Liquidity — regional/monthly variance, three-month driver forecast and weekly cash runway.

Use the DAX measures in `measures.dax`. Label all visuals “Synthetic demonstration data”.

**Delivery status:** CSVs, DAX and model guide are included; a native PBIX was not generated or visually validated in Power BI Desktop.
