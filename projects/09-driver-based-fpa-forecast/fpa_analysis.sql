-- Driver-based FP&A variance by month and region.
-- Source: data/fpa/monthly_actual_budget.csv -> monthly_actual_budget.
SELECT month,region,
 budget_orders*budget_aov_inr AS budget_revenue_inr,
 actual_orders*actual_aov_inr AS actual_revenue_inr,
 actual_orders*actual_aov_inr-budget_orders*budget_aov_inr AS revenue_variance_inr,
 budget_orders*budget_aov_inr*budget_gross_margin_pct/100.0 AS budget_gross_profit_inr,
 actual_orders*actual_aov_inr*actual_gross_margin_pct/100.0 AS actual_gross_profit_inr,
 budget_payroll_inr+budget_marketing_inr+budget_rent_inr+budget_other_opex_inr AS budget_opex_inr,
 actual_payroll_inr+actual_marketing_inr+actual_rent_inr+actual_other_opex_inr AS actual_opex_inr
FROM monthly_actual_budget ORDER BY month,region;
