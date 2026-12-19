-- Synthetic finance operations controls. Tables: bank_statement, gl_ledger, ap_payments.
-- Exact, unique reference + signed amount only; ambiguity remains open.
SELECT UPPER(TRIM(vendor_id)) vendor_id, UPPER(TRIM(invoice_no)) invoice_no,
       ROUND(amount_inr,0) amount_inr, COUNT(*) payment_count
FROM ap_payments GROUP BY 1,2,3 HAVING COUNT(*)>1;

SELECT UPPER(REPLACE(REPLACE(TRIM(reference),'-',''),' ','')) ref_key,
       ROUND(amount_inr,0) amount_inr, COUNT(*) row_count
FROM bank_statement GROUP BY 1,2 HAVING COUNT(*)>1;

WITH b AS (
 SELECT id, UPPER(REPLACE(REPLACE(TRIM(reference),'-',''),' ','')) ref_key, ROUND(amount_inr,0) amount_inr FROM bank_statement
), l AS (
 SELECT id, UPPER(REPLACE(REPLACE(TRIM(reference),'-',''),' ','')) ref_key, ROUND(amount_inr,0) amount_inr FROM gl_ledger
), bc AS (SELECT ref_key,amount_inr,COUNT(*) n FROM b GROUP BY 1,2),
lc AS (SELECT ref_key,amount_inr,COUNT(*) n FROM l GROUP BY 1,2)
SELECT b.*, CASE WHEN b.ref_key='' THEN 'MISSING_REFERENCE'
 WHEN COALESCE(bc.n,0)>1 OR COALESCE(lc.n,0)>1 THEN 'AMBIGUOUS_DUPLICATE'
 ELSE 'UNMATCHED_OR_AMOUNT_DIFFERENCE' END reason
FROM b LEFT JOIN bc USING(ref_key,amount_inr) LEFT JOIN lc USING(ref_key,amount_inr)
WHERE b.ref_key='' OR bc.n<>1 OR lc.n<>1;
