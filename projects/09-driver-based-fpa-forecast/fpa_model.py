"""Driver-based FP&A variance and sequential three-month outlook; standard library only."""
import argparse,csv,json
from pathlib import Path
def read_csv(path):
    with Path(path).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
def write_csv(path,rows):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def build(input_csv="data/fpa/monthly_actual_budget.csv",output_dir="outputs/fpa"):
    source=read_csv(input_csv);rows=[]
    for r in source:
        br=int(r["budget_orders"])*float(r["budget_aov_inr"]);ar=int(r["actual_orders"])*float(r["actual_aov_inr"])
        bgp=br*float(r["budget_gross_margin_pct"])/100;agp=ar*float(r["actual_gross_margin_pct"])/100
        bo=sum(float(r[k]) for k in ["budget_payroll_inr","budget_marketing_inr","budget_rent_inr","budget_other_opex_inr"])
        ao=sum(float(r[k]) for k in ["actual_payroll_inr","actual_marketing_inr","actual_rent_inr","actual_other_opex_inr"])
        rows.append({"month":r["month"],"region":r["region"],"actual_revenue_inr":round(ar,2),"budget_revenue_inr":round(br,2),
          "revenue_variance_inr":round(ar-br,2),"actual_gross_profit_inr":round(agp,2),"budget_gross_profit_inr":round(bgp,2),
          "actual_opex_inr":round(ao,2),"budget_opex_inr":round(bo,2),"actual_contribution_inr":round(agp-ao,2),
          "budget_contribution_inr":round(bgp-bo,2),"contribution_variance_inr":round((agp-ao)-(bgp-bo),2)})
    out=Path(output_dir);write_csv(out/"fpa_monthly_variance.csv",rows)
    latest={r["region"]:r for r in source[-3:]};forecast=[]
    for month in ["2027-01-01","2027-02-01","2027-03-01"]:
        for region in ["North","West","South"]:
            prev=latest[region];orders=float(prev["actual_orders"]);aov=float(prev["actual_aov_inr"])
            gm=float(prev["actual_gross_margin_pct"])
            opex=sum(float(prev[k]) for k in ["actual_payroll_inr","actual_marketing_inr","actual_rent_inr","actual_other_opex_inr"])
            prior=[x for x in forecast if x["region"]==region]
            if prior:
                orders=prior[-1]["forecast_orders"];aov=prior[-1]["forecast_aov_inr"];gm=prior[-1]["forecast_gross_margin_pct"];opex=prior[-1]["forecast_opex_inr"]
            fo=orders*1.025;fa=aov*1.01;fgm=gm;fopex=opex*1.02;revenue=fo*fa
            forecast.append({"month":month,"region":region,"forecast_orders":round(fo,2),"forecast_aov_inr":round(fa,2),
              "forecast_gross_margin_pct":round(fgm,2),"forecast_opex_inr":round(fopex,2),
              "forecast_revenue_inr":round(revenue,2),"forecast_contribution_inr":round(revenue*fgm/100-fopex,2)})
    write_csv(out/"fpa_three_month_forecast.csv",forecast)
    summary={"months":len({r["month"] for r in rows}),"rows":len(rows),"regions":len({r["region"] for r in rows}),
      "actual_revenue_inr":round(sum(r["actual_revenue_inr"] for r in rows),2),
      "budget_revenue_inr":round(sum(r["budget_revenue_inr"] for r in rows),2),
      "revenue_variance_inr":round(sum(r["revenue_variance_inr"] for r in rows),2),
      "contribution_variance_inr":round(sum(r["contribution_variance_inr"] for r in rows),2),"data":"synthetic"}
    (out/"fpa_summary.json").write_text(json.dumps(summary,indent=2))
    return summary
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--input",default="data/fpa/monthly_actual_budget.csv");p.add_argument("--output",default="outputs/fpa")
    a=p.parse_args();print(json.dumps(build(a.input,a.output),indent=2))
