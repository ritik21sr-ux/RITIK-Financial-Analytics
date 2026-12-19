"""Generate fictional AR/AP/inventory and a 13-week direct cash plan."""
import csv,json,random
from pathlib import Path
from datetime import date,timedelta
def write(p,rows):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("w",newline="",encoding="utf-8") as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 r=random.Random(20261220);root=Path("data/working_capital");asof=date(2026,12,1)
 ar=[];ap=[];inv=[];cash=[]
 for i in range(25):
  amount=r.randint(25000,150000);paid=round(amount*r.uniform(.15,.8));d=asof-timedelta(days=30+i%20)
  ar.append({"invoice_id":f"AR-{i+1:04d}","customer_id":f"CUST-{i%9+1:03d}","invoice_date":d.isoformat(),"due_date":(d+timedelta(days=30)).isoformat(),"invoice_inr":amount,"paid_inr":paid,"outstanding_inr":amount-paid})
 for i in range(22):
  amount=r.randint(20000,120000);paid=round(amount*r.uniform(.1,.85));d=asof-timedelta(days=25+i%18)
  ap.append({"bill_id":f"AP-{i+1:04d}","vendor_id":f"VEN-{i%7+1:03d}","bill_date":d.isoformat(),"due_date":(d+timedelta(days=30)).isoformat(),"bill_inr":amount,"paid_inr":paid,"outstanding_inr":amount-paid})
 for i in range(15):
  cost=round(r.uniform(80,1200),2);nrv=round(cost*r.uniform(.85,1.08),2)
  inv.append({"sku":f"SKU-{i+1:03d}","category":f"CAT-{i%4+1}","quantity":r.randint(100,1200),"unit_cost_inr":cost,"unit_nrv_inr":nrv})
 for i in range(13):
  d=asof+timedelta(days=7*i)
  cash.append({"week":i+1,"week_start":d.isoformat(),"expected_receipts_inr":r.randint(500000,850000),"supplier_payments_inr":r.randint(250000,450000),"payroll_inr":r.randint(90000,150000),"overheads_inr":r.randint(60000,100000),"tax_and_other_inr":r.randint(15000,50000)})
 write(root/"ar_open_invoices.csv",ar);write(root/"ap_open_bills.csv",ap);write(root/"inventory.csv",inv);write(root/"weekly_cash_plan.csv",cash)
 (root/"assumptions.json").write_text(json.dumps({"annual_credit_sales_inr":52000000,"annual_cogs_inr":31800000,"opening_cash_inr":2800000,"minimum_cash_floor_inr":650000,"data":"synthetic"},indent=2))
 print("Generated synthetic AR, AP, inventory and 13-week cash-plan inputs at",root)
if __name__=="__main__":main()
