# 08 — Finance Operations Automation Agent

**Target roles:** Financial Analyst, FP&A Analyst, R2R Analyst, Finance Operations Analyst, Finance Automation Analyst.

## Run from the repository root
```bash
python projects/08-finance-ops-agent/generate_demo_data.py
python projects/08-finance-ops-agent/finance_ops_agent.py
python -m unittest projects/08-finance-ops-agent/test_finance_ops_agent.py -v
```
The generator writes synthetic bank, GL and AP payment CSVs under `data/`. Results are written under `outputs/`.

## Workflow
1. Load synthetic bank statement, general ledger and supplier payment records.
2. Normalize references; match only unique one-to-one pairs with the exact signed amount.
3. Keep missing references, ambiguous duplicates and amount variances in an exception queue.
4. Detect possible duplicate supplier payments using vendor + invoice + amount.
5. Apply deterministic rules and optionally request a structured LLM second opinion.
6. Write match, exception, review and summary files plus an HTML review table.

## Safety boundary
- Human review is mandatory; ambiguous or unmatched transactions are never auto-cleared.
- No journal posting, payment release, bank connection, tax filing, email sending or ERP write-back.
- Optional LLM text is advisory and not evidence; deterministic rules remain the baseline.
- Never commit API keys or real client data.

**Data notice:** the company and all transaction records are fictional synthetic examples.
