# RITIK Financial Analytics & FP&A Portfolio

Practical portfolio in FP&A, financial analysis, reporting, working capital, reconciliation controls and finance automation.

> All independent portfolio datasets and outputs are synthetic or public-data analyses, not client or employer deliverables. The Finance Operations Agent is an advisory prototype and does not post journals, approve or release payments, connect to banks or write back to an ERP.

## New portfolio: Finance Automation + Analytics

**[Open the three-project portfolio guide](FINANCE_AUTOMATION_PORTFOLIO.md)**

| Project | Business question | Tools | Code / guide |
|---|---|---|---|
| 08 — Finance Operations Automation Agent | Which bank/GL and AP exceptions need human review? | Python, SQL, optional LLM API, Excel, Power BI | [Project guide](projects/08-finance-ops-agent/README.md) · [Agent source](projects/08-finance-ops-agent/finance_ops_agent.py) · [SQL controls](projects/08-finance-ops-agent/finance_ops_controls.sql) |
| 09 — Driver-Based FP&A Forecast | What explains monthly actual-vs-budget performance and the next-quarter outlook? | Excel, SQL, Python, Power BI DAX | [Project guide](projects/09-driver-based-fpa-forecast/README.md) · [Python model](projects/09-driver-based-fpa-forecast/fpa_model.py) · [SQL](projects/09-driver-based-fpa-forecast/fpa_analysis.sql) |
| 10 — Working Capital Control Tower | Where is cash tied up in AR, AP and inventory? | Excel, SQL, Python, Power BI DAX | [Project guide](projects/10-working-capital-control-tower/README.md) · [Python model](projects/10-working-capital-control-tower/working_capital.py) · [SQL](projects/10-working-capital-control-tower/working_capital_analysis.sql) |

### Power BI
- [Model relationships, import steps and three report-page design](powerbi/README.md)
- [DAX measures](powerbi/measures.dax)

**Power BI delivery status:** CSV-ready outputs, DAX and model instructions are available in the local project bundle. A native `.pbix` has not been created or visually validated in Power BI Desktop.

## Existing finance projects

| Project | Core coverage |
|---|---|
| [India QSR Financial Benchmark](https://github.com/ritik21sr-ux/india-qsr-financial-benchmark) | Listed-company profitability, ratios, scenario model, Excel, SQL, Python, Power BI model guide |
| [Amazon Segment Profitability](https://github.com/ritik21sr-ux/amazon-segment-profitability) | Segment margins, capex, cash flow, forecast estimate |
| [Zomato vs Swiggy Unit Economics](https://github.com/ritik21sr-ux/food-delivery-unit-economics) | Unit economics, EBITDA, cash flow and break-even scenarios |
| [Month-End Close and GST Reconciliation](https://github.com/ritik21sr-ux/month-end-close-gst-recon) | Bank rec, GSTR-2B, AR/AP ageing, duplicate payment controls and QuickBooks journal import |
| [Retail Finance Analytics](https://github.com/ritik21sr-ux/retail-finance-analytics-portfolio) | Monthly P&L, channel profitability, cohorts and reporting model |

## How to run the new bundle

The complete project bundle includes synthetic input CSVs, Python source, SQL, DAX, tests, outputs and an Excel workbook. In the downloaded bundle:

```bash
python -m unittest discover -s tests -v
python run_all.py
```

The optional LLM reviewer requires a user-managed `OPENAI_API_KEY`; without it the deterministic rules run locally. Never commit API keys or real client data.

## About
**Ritik Srivastava** — MBA Finance | Financial Analyst | FP&A | Power BI | Excel Automation

[Portfolio website](https://ritik21sr-ux.github.io/) · [GitHub profile](https://github.com/ritik21sr-ux) · [LinkedIn](https://www.linkedin.com/in/ritik-srivastava-1b79903a4)
