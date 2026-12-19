# RITIK Financial Analytics & FP&A Portfolio

Practical case studies in FP&A, financial analysis, management reporting, month-end close, working capital and finance automation.

> **Data and integrity notice:** Independent portfolio work only. Company case studies use public information; fictional-company transaction records and management outputs use synthetic data. No sample output is a client or employer deliverable. Automation examples are advisory prototypes, not production finance systems.

## Featured finance and automation case studies

| Project | Business question | Tools | Project |
|---|---|---|---|
| Month-End Close Automation Agent | Can a repeatable close workflow reconcile bank activity, identify duplicate payments and explain material budget variances? | Python, pandas, Excel, SQL, Power BI-ready CSV/DAX, experimental LLM tool use | [Open project](projects/08-month-end-close-automation-agent/README.md) |
| Driver-Based FP&A Forecast | How do order volume, average order value, gross margin and operating costs explain performance and the next-quarter outlook? | Excel, SQL, Python, Power BI DAX | [Open project](projects/09-driver-based-fpa-forecast/README.md) |
| Working Capital Control Tower | How much cash is tied up in AR, AP and inventory, and does the 13-week cash plan stay above its floor? | Excel, SQL, Python, Power BI DAX | [Open project](projects/10-working-capital-control-tower/README.md) |
| Finance Operations Exception Reviewer | Which bank/GL records and supplier payments need human review? | Python, SQL, optional LLM API, Excel, Power BI | [Open project](projects/11-finance-ops-exception-reviewer/README.md) |
| Infosys Five-Year Analysis | How did rupee and dollar revenue growth, margins and valuation move across FY2022–FY2026? | Excel, SQL, Python, DAX | [Open project](projects/12-infosys-five-year-analysis/README.md) |

## Other finance case studies

- [India QSR Financial Benchmark](https://github.com/ritik21sr-ux/india-qsr-financial-benchmark) — public financial analysis of Indian listed QSR operators.
- [Amazon Segment Profitability](https://github.com/ritik21sr-ux/amazon-segment-profitability) — segment margins, capex intensity and cash flow.
- [Zomato vs Swiggy Unit Economics](https://github.com/ritik21sr-ux/food-delivery-unit-economics) — unit economics and scenario-based breakeven analysis.
- [Month-End Close and GST Reconciliation](https://github.com/ritik21sr-ux/month-end-close-gst-recon) — synthetic close, bank and GST reconciliations, ageing and QuickBooks journal-import layout.
- [Retail Finance Analytics](https://github.com/ritik21sr-ux/retail-finance-analytics-portfolio) — monthly P&L, channel profitability, cohorts and reporting model.

## Power BI delivery

- [Portfolio model guide](powerbi/README.md)
- [DAX measure library](powerbi/measures.dax)

CSV-ready outputs, DAX and model instructions are available. A native `.pbix` file has not been created or visually validated in Power BI Desktop, so these projects are described as Power BI-ready rather than completed PBIX dashboards.

## Run the featured projects

Each project has its own data generator and run instructions. Python-based close-agent tests:

```bash
python -m pip install pandas openpyxl
python projects/08-month-end-close-automation-agent/scripts/generate_data.py
python projects/08-month-end-close-automation-agent/run_agent.py
python -m unittest discover -s projects/08-month-end-close-automation-agent/tests -v
```

Finance Operations Exception Reviewer:

```bash
python projects/11-finance-ops-exception-reviewer/generate_demo_data.py
python projects/11-finance-ops-exception-reviewer/finance_ops_agent.py
python projects/11-finance-ops-exception-reviewer/test_finance_ops_agent.py
```

The optional LLM mode needs a key managed by the user. Never commit API keys or real client data. LLM output is advisory only and cannot approve, clear, post or release transactions.

## About

**Ritik Srivastava** — MBA Finance | Financial Analyst | FP&A | Power BI | Excel Automation

[Portfolio website](https://ritik21sr-ux.github.io/) · [GitHub profile](https://github.com/ritik21sr-ux) · [LinkedIn](https://www.linkedin.com/in/ritik-srivastava-1b79903a4)
