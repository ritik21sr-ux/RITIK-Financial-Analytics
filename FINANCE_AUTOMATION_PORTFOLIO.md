# Finance Analytics & Automation Portfolio — Ritik Srivastava

A set of practical, independent case studies for Financial Analyst, FP&A, Business Finance and Finance Operations roles.

> Northstar Retail Pvt Ltd is fictional. All company records, transaction amounts, budgets, invoices and generated outputs are synthetic portfolio data. They are not client or employer work or production deployments. Public-company analyses are independently prepared from cited public information.

| Project | Business question | Tools |
|---|---|---|
| [Month-End Close Automation Agent](projects/08-month-end-close-automation-agent/README.md) | Can an agent run repeatable close checks, decide which variance needs a drill-down, and leave an auditable trace? | Python, pandas, Excel, SQL, Power BI-ready data, optional experimental Anthropic tool use |
| [Driver-Based FP&A Forecast](projects/09-driver-based-fpa-forecast/README.md) | How do orders, AOV, gross margin and opex explain actual-vs-budget and the next-quarter outlook? | Excel, SQL, Python, DAX |
| [Working Capital Control Tower](projects/10-working-capital-control-tower/README.md) | Where is cash tied up in AR/AP/inventory, and what does the 13-week cash view show? | Excel, SQL, Python, DAX |
| [Finance Operations Exception Reviewer](projects/11-finance-ops-exception-reviewer/README.md) | Which bank/GL exceptions and possible duplicate payments require human review? | Python, SQL, optional LLM API, Excel, Power BI |
| [Infosys FY2022–FY2026 Analysis](projects/12-infosys-five-year-analysis/README.md) | How do currency, growth, margins and valuation compare over five fiscal years? | Excel, SQL, Python, Power BI DAX |

## Control design

- The close agent matches bank and cash-book rows only under its documented reference/amount and date rules; it keeps unexplained items open.
- The Finance Operations Exception Reviewer uses unique normalized reference plus exact signed amount and sends ambiguity to human review.
- Duplicate supplier-payment patterns are indicators for investigation, not a final finding of fraud or a confirmed recovery.
- Forecast outputs depend on explicit assumptions and are not approved operating plans.
- Optional LLM summaries are advisory and do not make accounting decisions or perform postings/payments.

## Reproducibility and limitations

Project-specific commands and dependencies are in each project README. Synthetic data generators are included where applicable. The native Power BI `.pbix` files are not included; DAX, CSV exports and report-building guides are provided instead.

Use the portfolio interview order: **business question → data grain/source → control or calculation → result → decision implication → limitations**. Explicitly disclose synthetic data on every demonstration.
