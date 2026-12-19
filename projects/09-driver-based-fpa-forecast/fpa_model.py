"""Driver-based FP&A calculations for a fictional retailer; standard-library only."""
import csv,json
from pathlib import Path

def build(input_csv,output_csv):
    rows=[]
    with Path(input_csv).open(newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            br=int(r["budget_orders"])*float(r["budget_aov_inr"])
            ar=int(r["actual_orders"])*float(r["actual_aov_inr"])
            bgp=br*float(r["budget_gross_margin_pct"])/100
            agp=ar*float(r["actual_gross_margin_pct"])/100
            bo=sum(float(r[k]) for k in ["budget_payroll_inr","budget_marketing_inr","budget_rent_inr","budget_other_opex_inr"])
            ao=sum(float(r[k]) for k in ["actual_payroll_inr","actual_marketing_inr","actual_rent_inr","actual_other_opex_inr"])
            rows.append({"month":r["month"],"region":r["region"],"budget_revenue_inr":round(br,2),"actual_revenue_inr":round(ar,2),
                         "revenue_variance_inr":round(ar-br,2),"budget_contribution_inr":round(bgp-bo,2),
                         "actual_contribution_inr":round(agp-ao,2),"contribution_variance_inr":round((agp-ao)-(bgp-bo),2)})
    out=Path(output_csv);out.parent.mkdir(parents=True,exist_ok=True)
    with out.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    return {"rows":len(rows),"actual_revenue_inr":round(sum(x["actual_revenue_inr"] for x in rows),2),
            "budget_revenue_inr":round(sum(x["budget_revenue_inr"] for x in rows),2),
            "revenue_variance_inr":round(sum(x["revenue_variance_inr"] for x in rows),2)}

if __name__=="__main__":
    print(json.dumps(build("data/fpa/monthly_actual_budget.csv","outputs/fpa_variance.csv"),indent=2))
