# Finance Operations Exception Reviewer

**Target roles:** Financial Analyst, FP&A Analyst, R2R Analyst, Finance Operations Analyst, Finance Automation Analyst.

This is a compact advisory prototype that demonstrates conservative bank-to-GL matching, duplicate-payment screening and human-review classification. It is a separate, smaller implementation from the Month-End Close Automation Agent.

## Run from the repository root

```bash
python projects/11-finance-ops-exception-reviewer/generate_demo_data.py
python projects/11-finance-ops-exception-reviewer/finance_ops_agent.py
python projects/11-finance-ops-exception-reviewer/test_finance_ops_agent.py
```

The generator creates synthetic bank, GL and AP payment files under `data/`; outputs are written under `outputs/`.

## Workflow

1. Normalize payment and ledger references.
2. Match only unique one-to-one reference + exact signed amount pairs.
3. Keep missing references, amount differences and ambiguous duplicates open.
4. Detect possible AP duplicates using vendor + invoice + amount.
5. Classify exceptions with deterministic rules; an optional LLM second opinion is advisory only.
6. Write exception, match, duplicate-payment and review outputs.

## SQL controls

- `finance_ops_controls.sql` contains AP duplicate and duplicate bank-key checks.
- `reconciliation_exceptions.sql` returns exceptions from **both** bank and ledger sides. It does not silently discard ledger-only records. The SQLite unit test covers a unique match, bank-only and ledger-only rows, duplicate keys, blank references and amount differences.

## Safety and data notice

All companies and transaction rows are synthetic. Ambiguous or unmatched items require human review. This code does not connect to a bank or ERP, approve payments, post journals, file taxes, send emails or write back to accounting systems. Optional LLM output is not evidence and cannot clear exceptions.
