-- AP duplicate-payment and duplicate-bank-key checks.
-- The full two-sided bank/GL exception queue is in reconciliation_exceptions.sql.
-- Tables: bank_statement, gl_ledger, ap_payments.
SELECT UPPER(TRIM(vendor_id)) AS vendor_id,
       UPPER(TRIM(invoice_no)) AS invoice_no,
       CAST(ROUND(amount_inr,0) AS INTEGER) AS amount_inr,
       COUNT(*) AS payment_count
FROM ap_payments
GROUP BY 1,2,3
HAVING COUNT(*) > 1;

SELECT UPPER(REPLACE(REPLACE(REPLACE(TRIM(COALESCE(reference,'')),'-',''),' ',''),'/', '')) AS ref_key,
       CAST(ROUND(amount_inr,0) AS INTEGER) AS amount_inr,
       COUNT(*) AS row_count
FROM bank_statement
GROUP BY 1,2
HAVING COUNT(*) > 1;
