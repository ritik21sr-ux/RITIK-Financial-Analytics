"""Generate 24 months x 3 regions of fictional FP&A inputs."""
import csv,random
from pathlib import Path
from datetime import date
def main():
 r=random.Random(20261220); regions={"North":(1200,820,.423,185000),"West":(1300,855,.432,203000),"South":(1400,890,.449,221000)}
 fields=["month","region","budget_orders","actual_orders","budget_aov_inr","actual_aov_inr","budget_gross_margin_pct","actual_gross_margin_pct","budget_payroll_inr","actual_payroll_inr","budget_marketing_inr","actual_marketing_inr","budget_rent_inr","actual_rent_inr","budget_other_opex_inr","actual_other_opex_inr"]
 rows=[]
 for m in range(24):
  dt=date(2025+m//12,m%12+1,1).isoformat()
  for region,(base,aov,gm,rent) in regions.items():
   bo=base+m*18;ao=round(bo*r.uniform(.92,1.09));ba=aov+m*1.2;aa=round(ba*r.uniform(.97,1.04),2)
   bg=round(gm*100+r.uniform(-.5,.5),2);ag=round(bg+r.uniform(-1.2,1.2),2)
   bp=round((370000 if region=="North" else 402000 if region=="West" else 436000)*.17)
   bm=round(bp*.5);br=rent;bx=round(bp*.65)
   rows.append({"month":dt,"region":region,"budget_orders":bo,"actual_orders":ao,"budget_aov_inr":ba,"actual_aov_inr":aa,
    "budget_gross_margin_pct":bg,"actual_gross_margin_pct":ag,"budget_payroll_inr":bp,"actual_payroll_inr":round(bp*r.uniform(.97,1.06)),
    "budget_marketing_inr":bm,"actual_marketing_inr":round(bm*r.uniform(.9,1.12)),"budget_rent_inr":br,"actual_rent_inr":br,
    "budget_other_opex_inr":bx,"actual_other_opex_inr":round(bx*r.uniform(.94,1.1))})
 p=Path("data/fpa/monthly_actual_budget.csv");p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("w",newline="",encoding="utf-8") as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
 print("Generated",len(rows),"synthetic FP&A rows at",p)
if __name__=="__main__":main()
