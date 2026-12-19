# 10 — Working Capital Control Tower

**Target roles:** FP&A Analyst, Treasury Analyst, Financial Analyst, Working Capital Analyst.

## Run from the repository root
```bash
python projects/10-working-capital-control-tower/generate_demo_data.py
python projects/10-working-capital-control-tower/working_capital.py
```
The generator creates synthetic AR invoices, AP bills, inventory records and a 13-week cash plan under `data/working_capital/`. The model writes DSO/DPO/DIO/CCC, a weekly cash forecast and minimum-cash alerts under `outputs/working_capital/`.

DSO = open AR / annual credit sales × 365. DPO = open AP / annual COGS × 365. DIO = inventory carrying value (lower of cost and NRV) / annual COGS × 365. Cash conversion cycle = DSO + DIO − DPO.

Company, records and assumptions are synthetic; not a live treasury forecast.
