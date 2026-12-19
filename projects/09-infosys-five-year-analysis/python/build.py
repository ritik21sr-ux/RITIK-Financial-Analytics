"""Rebuilds outputs, charts and the Excel model from data/raw. Run: python python/build.py"""
import math
import re
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "raw" / "infosys_five_year.csv")

# ---------- SQL ----------
con = sqlite3.connect(":memory:")
con.create_function("POWER", 2, lambda x, y: math.pow(x, y))
df.to_sql("fin", con, index=False)
sql_text = (ROOT / "sql" / "analysis.sql").read_text()
res = {}
for name, body in re.findall(r"-- name: (\w+)\n(.*?);", sql_text, flags=re.S):
    res[name] = pd.read_sql(body, con)
    res[name].to_csv(ROOT / "outputs" / "sql" / f"{name}.csv", index=False)

# ---------- pandas cross-check (independent of the SQL) ----------
df["rev_g_inr"] = df.revenue_inr_crore.pct_change() * 100
df["rev_g_usd"] = df.revenue_usd_million.pct_change() * 100
df["net_margin"] = df.net_profit_inr_crore / df.revenue_inr_crore * 100
df["fx"] = df.revenue_inr_crore * 10 / df.revenue_usd_million
df["mcap_to_profit"] = df.market_cap_inr_crore / df.net_profit_inr_crore
df.round(2).to_csv(ROOT / "outputs" / "metrics_by_year.csv", index=False)
q1 = res["q1_growth_and_margin"]
assert (q1.net_margin_pct.values == df.net_margin.round(1).values).all()
assert (res["q2_implied_exchange_rate"].implied_inr_per_usd.values == df.fx.round(2).values).all()
assert (res["q4_valuation_vs_earnings"].market_cap_to_profit.values == df.mcap_to_profit.round(1).values).all()

# ---------- Power BI-ready ----------
(ROOT / "powerbi").mkdir(exist_ok=True)
df.round(4).to_csv(ROOT / "powerbi" / "fact_financials.csv", index=False)

# ---------- charts ----------
yrs = df.fiscal_year
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.bar(yrs, df.revenue_inr_crore / 1000, color="#1F3A5F")
ax.set_ylabel("Revenue, Rs '000 crore")
ax.set_title("Infosys revenue, FY2022 to FY2026 (INR)")
for i, v in enumerate(df.revenue_inr_crore / 1000):
    ax.text(i, v + 2, f"{v:,.1f}", ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(ROOT / "charts" / "01_revenue.png", dpi=130); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(yrs[1:], df.rev_g_inr[1:], marker="o", label="Revenue growth, INR", color="#1F3A5F")
ax.plot(yrs[1:], df.rev_g_usd[1:], marker="o", label="Revenue growth, USD", color="#C0504D")
ax.set_ylabel("% year on year"); ax.legend(); ax.set_title("Rupee growth vs dollar growth")
fig.tight_layout(); fig.savefig(ROOT / "charts" / "02_growth_inr_vs_usd.png", dpi=130); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 3.6))
ax.bar(yrs, df.mcap_to_profit, color="#4F81BD")
ax.set_ylabel("Market cap / net profit (x)"); ax.set_title("Market value per rupee of profit, as printed in each annual report")
for i, v in enumerate(df.mcap_to_profit):
    ax.text(i, v + 0.5, f"{v:.1f}x", ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(ROOT / "charts" / "03_market_cap_to_profit.png", dpi=130); plt.close(fig)

# ---------- Excel model: inputs sheet, formulas sheet ----------
wb = Workbook()
inp = wb.active; inp.title = "Inputs"
hdr = ["Fiscal year", "Revenue (Rs crore)", "Net profit (Rs crore)", "Basic EPS (Rs)", "Market cap (Rs crore)",
       "Revenue (US$ m)", "Net profit (US$ m)", "Market cap (US$ m)"]
inp.append(hdr)
for r in df[["fiscal_year", "revenue_inr_crore", "net_profit_inr_crore", "basic_eps_inr", "market_cap_inr_crore",
             "revenue_usd_million", "net_profit_usd_million", "market_cap_usd_million"]].itertuples(index=False):
    inp.append(list(r))
inp["A8"] = "Source: Infosys Annual Report 2025-26, Business highlights (IFRS consolidated). See data/raw/SOURCES.md."
blue = Font(color="0000FF")
for row in inp.iter_rows(min_row=2, max_row=6, min_col=2, max_col=8):
    for c in row:
        c.font = blue
        c.number_format = "#,##0.00" if c.column == 4 else "#,##0"

an = wb.create_sheet("Analysis")
an.append(["Fiscal year", "Revenue growth INR %", "Revenue growth USD %", "Net margin %",
           "Implied Rs per US$", "Market cap / net profit (x)", "EPS growth %"])
for i in range(2, 7):
    row = [f"=Inputs!A{i}"]
    if i == 2:
        row += ["", "", f"=Inputs!C{i}/Inputs!B{i}*100", f"=Inputs!B{i}*10/Inputs!F{i}", f"=Inputs!E{i}/Inputs!C{i}", ""]
    else:
        row += [f"=(Inputs!B{i}/Inputs!B{i-1}-1)*100", f"=(Inputs!F{i}/Inputs!F{i-1}-1)*100",
                f"=Inputs!C{i}/Inputs!B{i}*100", f"=Inputs!B{i}*10/Inputs!F{i}", f"=Inputs!E{i}/Inputs!C{i}",
                f"=(Inputs!D{i}/Inputs!D{i-1}-1)*100"]
    an.append(row)
an["A8"] = "CAGR FY2022 to FY2026 (4 years)"; an["A8"].font = Font(bold=True)
an["A9"] = "Revenue, INR %";    an["B9"] = "=((Inputs!B6/Inputs!B2)^(1/4)-1)*100"
an["A10"] = "Revenue, USD %";   an["B10"] = "=((Inputs!F6/Inputs!F2)^(1/4)-1)*100"
an["A11"] = "Net profit, INR %"; an["B11"] = "=((Inputs!C6/Inputs!C2)^(1/4)-1)*100"
an["A12"] = "EPS %";            an["B12"] = "=((Inputs!D6/Inputs!D2)^(1/4)-1)*100"
an["A14"] = "Scenario: FY2027 revenue (INR crore)"; an["A14"].font = Font(bold=True)
an["A15"] = "Constant-currency growth guidance, low (%)"; an["B15"] = 1.5
an["A16"] = "Constant-currency growth guidance, high (%)"; an["B16"] = 3.5
an["A17"] = "Assumed rupee move vs FY2026 average (%, change to test)"; an["B17"] = 0
an["A18"] = "FY2027 revenue at low end (Rs crore)"; an["B18"] = "=Inputs!B6*(1+B15/100)*(1+B17/100)"
an["A19"] = "FY2027 revenue at high end (Rs crore)"; an["B19"] = "=Inputs!B6*(1+B16/100)*(1+B17/100)"
an["A20"] = "Note: guidance is in constant currency; B17 is my own assumption for the rupee, not company guidance."
for c in ("B15", "B16", "B17"):
    an[c].font = blue; an[c].fill = PatternFill("solid", fgColor="FFF2CC")
for row in an.iter_rows(min_row=2, max_row=19, min_col=2, max_col=7):
    for c in row:
        c.number_format = "#,##0.0" if c.row != 18 and c.row != 19 else "#,##0"
for ws in (inp, an):
    for i in range(1, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(i)].width = 26 if ws is an else 20
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3A5F")
        c.alignment = Alignment(wrap_text=True)
wb.save(ROOT / "excel" / "Infosys_Five_Year_Analysis.xlsx")
print("built")
