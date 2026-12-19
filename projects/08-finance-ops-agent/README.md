# 08 — Finance Operations Automation Agent

**Target roles:** Financial Analyst, FP&A Analyst, R2R Analyst, Finance Operations Analyst, Finance Automation Analyst.

**Business question:** Which bank-to-ledger and accounts-payable exceptions need attention, and what evidence should a finance reviewer inspect?

## Workflow

1. Load bank statement, general ledger and supplier payment records.
2. Normalize references and use conservative one-to-one matching only when reference and signed amount are unique on both sides.
3. Route missing references, ambiguous duplicates and amount variances into an exception queue.
4. Detect potential duplicate AP payments from vendor + invoice + amount.
5. Apply deterministic rules to classify risk and suggest next steps.
6. Optionally ask an OpenAI-compatible LLM for a second-opinion narrative. The model cannot clear, approve, post or pay anything.

## Controls

- No fuzzy auto-clear.
- No journal posting, payment release, bank/ERP integration or tax filing.
- AI text is not evidence; human reviewers must inspect source documents.
- All data in this project is synthetic and the sample company is fictional.

See the root [Finance Analytics & Automation Portfolio](../../FINANCE_AUTOMATION_PORTFOLIO.md) for the full project bundle and other case studies.
