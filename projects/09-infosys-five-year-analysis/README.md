# Infosys FY2022 to FY2026: growth, margins, the rupee and the valuation

**Question:** Infosys reports revenue growth of 9.6% in rupees for FY2026 but 3.1% in constant currency. How much of its growth is real, how much is the rupee, and what has the market done with the profit?

**Answer in short:** the company grew about 5.4% a year in dollars over four years but 10.1% in rupees, because the rupee fell from about Rs 74.6 to Rs 88.6 per dollar (implied by its own two reporting currencies). Profit grew 33% from FY2022 to FY2026, yet the market capitalisation printed in the annual report fell 37%, so the market value per rupee of profit fell from 36.3x to 17.2x.

Built with **Excel (input sheet plus formula sheet and a guidance scenario), SQL (window functions), Python (pandas, matplotlib) and DAX measures** on Infosys's own published results. All figures are public; nothing here is employer or client work and it is not investment advice.

| FY | Revenue Rs cr | Net profit Rs cr | Growth INR | Growth USD | Net margin | Implied Rs/US$ | Mkt cap / profit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2022 | 1,21,641 | 22,110 | n/a | n/a | 18.2% | 74.58 | 36.3x |
| 2023 | 1,46,767 | 24,095 | 20.7% | 11.7% | 16.4% | 80.59 | 24.6x |
| 2024 | 1,53,670 | 26,233 | 4.7% | 1.9% | 17.1% | 82.79 | 23.7x |
| 2025 | 1,62,990 | 26,713 | 6.1% | 3.9% | 16.4% | 84.55 | 24.4x |
| 2026 | 1,78,650 | 29,440 | 9.6% | 4.6% | 16.5% | 88.62 | 17.2x |

## Findings

1. **Rupee growth overstates the business.** FY2022 to FY2026 CAGR: revenue 10.1% in rupees vs 5.4% in dollars. Infosys itself reports FY2026 constant-currency growth of 3.1%.
2. **Margins slipped a little and then held.** Net margin was 18.2% in FY2022 and 16.4-17.1% since. Reported IFRS operating margin was 21.1% in FY2025 and 20.3% in FY2026 (adjusted 21.0%).
3. **Profit grew slower than rupee revenue.** Net profit CAGR 7.4% vs revenue 10.1% in rupees; EPS CAGR 8.0%.
4. **The valuation re-rated down.** Market capitalisation per the annual report: Rs 8.02 lakh crore (FY2022) to Rs 5.07 lakh crore (FY2026), while profit rose. The page does not state the date of the market cap, so read this as "as printed", not as a precise year-end figure.
5. **FY2027 scenario.** Company guidance is 1.5-3.5% constant-currency growth. On FY2026 revenue and a flat rupee that gives Rs 1,81,330 to Rs 1,84,903 crore. The rupee-move cell in the Excel model (`Analysis!B17`) is my own assumption to test, not guidance.

FY2026 free cash flow was US$3,733 million (Infosys press release, 23 April 2026). Five-year operating profit, cash flow and balance sheet lines were not on the page I used, so they are not modelled.

![Revenue](charts/01_revenue.png)
![INR vs USD growth](charts/02_growth_inr_vs_usd.png)
![Market cap to profit](charts/03_market_cap_to_profit.png)

## Controls

- Excel, SQL and pandas give the same numbers (the build script asserts it). The Excel file was recalculated in LibreOffice with zero formula errors.
- Cross-check against the company: computed FY2026 rupee revenue growth 9.6% and EPS growth 11.0% match the press release.

## Reproduce

```bash
pip install pandas matplotlib openpyxl
python python/build.py
```

## Sources

See `data/raw/SOURCES.md`. Independent analysis of public data by Ritik Srivastava for learning and portfolio purposes; not affiliated with or endorsed by Infosys and not investment advice.
