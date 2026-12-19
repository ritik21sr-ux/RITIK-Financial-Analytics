-- Working-capital snapshot using synthetic AR, AP and inventory tables.
WITH ar AS (SELECT SUM(outstanding_inr) open_ar_inr FROM ar_open_invoices),
ap AS (SELECT SUM(outstanding_inr) open_ap_inr FROM ap_open_bills),
inv AS (
 SELECT SUM(quantity*CASE WHEN unit_cost_inr<unit_nrv_inr THEN unit_cost_inr ELSE unit_nrv_inr END) inventory_carrying_value_inr
 FROM inventory
)
SELECT ar.open_ar_inr,ap.open_ap_inr,inv.inventory_carrying_value_inr,
 ar.open_ar_inr/52000000.0*365 dso_days,
 ap.open_ap_inr/31800000.0*365 dpo_days,
 inv.inventory_carrying_value_inr/31800000.0*365 dio_days,
 ar.open_ar_inr/52000000.0*365 + inv.inventory_carrying_value_inr/31800000.0*365 - ap.open_ap_inr/31800000.0*365 cash_conversion_cycle_days
FROM ar CROSS JOIN ap CROSS JOIN inv;
