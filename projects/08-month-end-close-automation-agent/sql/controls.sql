-- SQLite-compatible control queries. scripts/sql_crosscheck.py loads the CSVs and runs these.

-- C1: payments paid more than once (same vendor, invoice, amount)
-- name: duplicate_payments
SELECT vendor, invoice_no, amount, COUNT(*) AS times_paid,
       amount * (COUNT(*) - 1) AS excess_paid
FROM vendor_payments
GROUP BY vendor, invoice_no, amount
HAVING COUNT(*) > 1;

-- C2: book items with no bank item of the same ref (timing items and mismatches)
-- name: book_not_in_bank
SELECT b.ref, b.description, b.amount
FROM cash_book b
LEFT JOIN bank_statement k ON k.ref = b.ref
WHERE k.ref IS NULL;

-- C3: bank items with no book item of the same ref
-- name: bank_not_in_book
SELECT k.ref, k.description, k.amount
FROM bank_statement k
LEFT JOIN cash_book b ON b.ref = k.ref
WHERE b.ref IS NULL;

-- C4: same ref on both sides but different amount
-- name: amount_mismatch
SELECT b.ref, b.amount AS book_amount, k.amount AS bank_amount,
       ROUND(k.amount - b.amount, 2) AS difference
FROM cash_book b
JOIN bank_statement k ON k.ref = b.ref
WHERE ROUND(k.amount, 2) <> ROUND(b.amount, 2);

-- C5: material variances in the latest month
-- name: material_variances
SELECT line, type, budget, actual, actual - budget AS variance,
       ROUND((actual - budget) * 100.0 / budget, 1) AS variance_pct
FROM budget_vs_actual
WHERE month = (SELECT MAX(month) FROM budget_vs_actual)
  AND ABS((actual - budget) * 100.0 / budget) >= 10
  AND ABS(actual - budget) >= 50000
ORDER BY ABS(actual - budget) DESC;
