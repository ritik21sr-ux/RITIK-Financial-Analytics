-- Complete two-sided bank-to-GL reconciliation exception queue.
-- A match is valid only when normalized reference + signed rounded amount
-- occurs exactly once on BOTH sides. SQLite / DuckDB compatible.
WITH bank_norm AS (
 SELECT id,
        UPPER(REPLACE(REPLACE(REPLACE(TRIM(COALESCE(reference,'')),'-',''),' ',''),'/', '')) AS ref_key,
        CAST(ROUND(amount_inr,0) AS INTEGER) AS amount_inr
 FROM bank_statement
),
ledger_norm AS (
 SELECT id,
        UPPER(REPLACE(REPLACE(REPLACE(TRIM(COALESCE(reference,'')),'-',''),' ',''),'/', '')) AS ref_key,
        CAST(ROUND(amount_inr,0) AS INTEGER) AS amount_inr
 FROM gl_ledger
),
bank_counts AS (
 SELECT ref_key, amount_inr, COUNT(*) AS row_count FROM bank_norm GROUP BY 1,2
),
ledger_counts AS (
 SELECT ref_key, amount_inr, COUNT(*) AS row_count FROM ledger_norm GROUP BY 1,2
),
bank_exceptions AS (
 SELECT 'BANK' AS source, b.id AS source_id, b.ref_key, b.amount_inr,
        CASE WHEN b.ref_key='' THEN 'MISSING_REFERENCE'
             WHEN COALESCE(bc.row_count,0)>1 OR COALESCE(lc.row_count,0)>1 THEN 'AMBIGUOUS_DUPLICATE'
             ELSE 'UNMATCHED_OR_AMOUNT_DIFFERENCE' END AS reason
 FROM bank_norm b
 LEFT JOIN bank_counts bc USING(ref_key,amount_inr)
 LEFT JOIN ledger_counts lc USING(ref_key,amount_inr)
 WHERE b.ref_key=''
    OR COALESCE(bc.row_count,0)<>1
    OR COALESCE(lc.row_count,0)<>1
),
ledger_exceptions AS (
 SELECT 'LEDGER' AS source, l.id AS source_id, l.ref_key, l.amount_inr,
        CASE WHEN l.ref_key='' THEN 'MISSING_REFERENCE'
             WHEN COALESCE(lc.row_count,0)>1 OR COALESCE(bc.row_count,0)>1 THEN 'AMBIGUOUS_DUPLICATE'
             ELSE 'UNMATCHED_OR_AMOUNT_DIFFERENCE' END AS reason
 FROM ledger_norm l
 LEFT JOIN ledger_counts lc USING(ref_key,amount_inr)
 LEFT JOIN bank_counts bc USING(ref_key,amount_inr)
 WHERE l.ref_key=''
    OR COALESCE(lc.row_count,0)<>1
    OR COALESCE(bc.row_count,0)<>1
)
SELECT source,source_id,ref_key,amount_inr,reason FROM bank_exceptions
UNION ALL
SELECT source,source_id,ref_key,amount_inr,reason FROM ledger_exceptions
ORDER BY source,source_id;
