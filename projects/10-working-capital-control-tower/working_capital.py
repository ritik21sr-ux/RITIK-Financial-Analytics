"""Working-capital metrics and 13-week direct cash forecast; standard library only."""
import argparse,csv,json
from pathlib import Path
def read(p):
    with Path(p).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
def write(p,rows):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def build(data_dir="data/working_capital",output_dir="outputs/working_capital"):
    d=Path(data_dir);o=Path(output_dir);o.mkdir(parents=True,exist_ok=True)
    ar=read(d/"ar_open_invoices.csv");ap=read(d/"ap_open_bills.csv");inv=read(d/"inventory.csv");cash=read(d/"weekly_cash_plan.csv")
    ass=json.loads((d/"assumptions.json").read_text())
    open_ar=sum(float(x["outstanding_inr"]) for x in ar);open_ap=sum(float(x["outstanding_inr"]) for x in ap)
    inventory=sum(float(x["quantity"])*min(float(x["unit_cost_inr"]),float(x["unit_nrv_inr"])) for x in inv)
    sales=float(ass["annual_credit_sales_inr"]);cogs=float(ass["annual_cogs_inr"])
    dso=open_ar/sales*365;dpo=open_ap/cogs*365;dio=inventory/cogs*365
    balance=float(ass["opening_cash_inr"]);floor=float(ass["minimum_cash_floor_inr"]);forecast=[]
    for x in cash:
        receipts=float(x["expected_receipts_inr"]);payments=sum(float(x[k]) for k in ["supplier_payments_inr","payroll_inr","overheads_inr","tax_and_other_inr"])
        closing=balance+receipts-payments
        forecast.append({"week":int(x["week"]),"week_start":x["week_start"],"opening_cash_inr":round(balance,2),
          "receipts_inr":round(receipts,2),"payments_inr":round(payments,2),"closing_cash_inr":round(closing,2),
          "cash_floor_inr":floor,"below_floor_flag":"YES" if closing<floor else "NO"})
        balance=closing
    write(o/"weekly_cash_forecast.csv",forecast)
    summary={"ar_open_invoices_inr":round(open_ar,2),"ap_open_bills_inr":round(open_ap,2),"inventory_value_inr":round(inventory,2),
      "dso_days":round(dso,1),"dpo_days":round(dpo,1),"dio_days":round(dio,1),"cash_conversion_cycle_days":round(dso+dio-dpo,1),
      "minimum_projected_cash_inr":round(min(x["closing_cash_inr"] for x in forecast),2),
      "weeks_below_cash_floor":sum(x["below_floor_flag"]=="YES" for x in forecast),"data":"synthetic"}
    (o/"working_capital_summary.json").write_text(json.dumps(summary,indent=2))
    write(o/"working_capital_summary.csv",[summary])
    return summary
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--data",default="data/working_capital");p.add_argument("--output",default="outputs/working_capital")
    a=p.parse_args();print(json.dumps(build(a.data,a.output),indent=2))
