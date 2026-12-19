# 09 — Driver-Based FP&A Forecast

**Target roles:** FP&A Analyst, Financial Analyst, Business Finance Analyst, Revenue Analyst.

## Run from the repository root
```bash
python projects/09-driver-based-fpa-forecast/generate_demo_data.py
python projects/09-driver-based-fpa-forecast/fpa_model.py
```
The generator creates 24 monthly periods across three fictional regions under `data/fpa/`. The model writes monthly variance output, a sequential three-month driver forecast and a summary under `outputs/fpa/`.

Revenue = orders × average order value. Gross profit = revenue × gross margin. Contribution = gross profit − operating expenses. The illustrative forecast assumes orders +2.5% per month, AOV +1.0%, flat gross margin and opex +2.0%.

All inputs and outputs are synthetic; this is not an approved company plan.
