-- SQLite-compatible. Table: fin (one row per fiscal year, from data/raw/infosys_five_year.csv)

-- name: q1_growth_and_margin
SELECT fiscal_year, revenue_inr_crore, net_profit_inr_crore,
       ROUND(100.0 * (revenue_inr_crore - LAG(revenue_inr_crore) OVER (ORDER BY fiscal_year))
             / LAG(revenue_inr_crore) OVER (ORDER BY fiscal_year), 1) AS revenue_growth_inr_pct,
       ROUND(100.0 * (revenue_usd_million - LAG(revenue_usd_million) OVER (ORDER BY fiscal_year))
             / LAG(revenue_usd_million) OVER (ORDER BY fiscal_year), 1) AS revenue_growth_usd_pct,
       ROUND(100.0 * net_profit_inr_crore / revenue_inr_crore, 1) AS net_margin_pct
FROM fin ORDER BY fiscal_year;

-- name: q2_implied_exchange_rate
-- Rupees per dollar implied by reporting the same revenue in both currencies
SELECT fiscal_year,
       ROUND(revenue_inr_crore * 10.0 / revenue_usd_million, 2) AS implied_inr_per_usd
FROM fin ORDER BY fiscal_year;

-- name: q3_cagr_fy22_fy26
SELECT ROUND(100.0 * (POWER(1.0 * b.revenue_inr_crore / a.revenue_inr_crore, 0.25) - 1), 1) AS revenue_cagr_inr_pct,
       ROUND(100.0 * (POWER(1.0 * b.revenue_usd_million / a.revenue_usd_million, 0.25) - 1), 1) AS revenue_cagr_usd_pct,
       ROUND(100.0 * (POWER(1.0 * b.net_profit_inr_crore / a.net_profit_inr_crore, 0.25) - 1), 1) AS net_profit_cagr_inr_pct,
       ROUND(100.0 * (POWER(1.0 * b.basic_eps_inr / a.basic_eps_inr, 0.25) - 1), 1) AS eps_cagr_pct
FROM fin a, fin b WHERE a.fiscal_year = 'FY2022' AND b.fiscal_year = 'FY2026';

-- name: q4_valuation_vs_earnings
-- Market cap as printed in the annual report divided by that year's net profit
SELECT fiscal_year, market_cap_inr_crore, net_profit_inr_crore,
       ROUND(1.0 * market_cap_inr_crore / net_profit_inr_crore, 1) AS market_cap_to_profit
FROM fin ORDER BY fiscal_year;
