"""Working-capital calculations for fictional Northstar Retail Pvt Ltd."""
import csv,json
from pathlib import Path

def read(p):
    with Path(p).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
def build(data_dir,output_json):
    d=Path(data_dir); ar=read(d/"ar_open_invoices.csv");ap=read(d/"ap_open_bills.csv");inv=read(d/"inventory.csv")
    open_ar=sum(float(x["outstanding_inr"]) for x in ar)
    open_ap=sum(float(x["outstanding_inr"]) for x in ap)
    carrying=sum(float(x["quantity"])*min(float(x["unit_cost_inr"]),float(x["unit_nrv_inr"])) for x in inv)
    annual_sales=52000000;annual_cogs=31800000
    dso=open_ar/annual_sales*365;dpo=open_ap/annual_cogs*365;dio=carrying/annual_cogs*365
    result={"open_ar_inr":round(open_ar,2),"open_ap_inr":round(open_ap,2),"inventory_carrying_value_inr":round(carrying,2),
            "dso_days":round(dso,1),"dpo_days":round(dpo,1),"dio_days":round(dio,1),"cash_conversion_cycle_days":round(dso+dio-dpo,1)}
    Path(output_json).parent.mkdir(parents=True,exist_ok=True);Path(output_json).write_text(json.dumps(result,indent=2))
    return result
if __name__=="__main__":print(json.dumps(build("data/working_capital","outputs/wc_summary.json"),indent=2))
