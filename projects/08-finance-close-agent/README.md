# Month-end close automation agent

A small agent that runs the month-end checks a finance team repeats every close, shows which tool it called and why, and writes an Excel pack, Power BI-ready files and a short commentary.

**All data is synthetic** (seeded, fictional company, planted errors so the checks have something to find). It is a portfolio project, not employer or client work.

## What it does

| Step | Tool | What it finds |
| --- | --- | --- |
| 1 | `bank_reconciliation` | Matches cash book to bank statement (ref + amount, then amount + date window). Classifies the rest: cheques not presented, deposits in transit, amount mismatches, bank charges and interest, unidentified credits |
| 2 | `duplicate_payments` | Same vendor, invoice and amount paid twice |
| 3 | `variance_analysis` | Budget vs actual for the latest month. Material = 10% and Rs 50,000 or more. Revenue below budget and cost above budget are unfavourable |
| 4 | `line_trend` | Called for every material line: one-off or trend? |

The agent decides step 4 (and the escalation note for unidentified bank items) from the results of the earlier steps. See `outputs/agent_trace.json`.

## Result on the sample month (October 2026)

- 83 of 91 cash book lines matched automatically; 11 exceptions: 4 cheques not presented, 2 deposits in transit, 2 amount mismatches (Rs 1,800 in total), 2 bank charge/interest items, 1 unidentified UPI credit (Rs 23,600)
- 2 duplicate vendor payments, Rs 108,654 recoverable
- 2 material variances: Sales (12% below budget) and Marketing (27% over budget, a one-off against flat earlier months). Cloud and software is 18% over budget but only about Rs 40,000, so the Rs 50,000 floor correctly leaves it out

## Two modes

```bash
pip install pandas openpyxl
python run_agent.py                 # offline: fixed decision rules, no API key
pip install anthropic
export ANTHROPIC_API_KEY=...        # your own key
python run_agent.py --mode llm      # the model chooses the tool calls
```

**Limits, stated plainly:** the LLM mode is experimental. Its tool-calling loop is unit-tested with a fake client (including rejection of an unknown tool), but it has not been run against the live API in this repository. In both modes the numbers come only from the tools; the commentary is a template that quotes them. The agent only reads data and writes reports: it does not post journals or make payments.

## Verify

```bash
python scripts/generate_data.py        # rebuild the synthetic data
python run_agent.py
python scripts/sql_crosscheck.py       # recomputes the key results in SQL and compares
python -m unittest discover -s tests -v   # 7 tests
```

## Folders

| Path | Contents |
| --- | --- |
| `agent/` | tools, agent loop (offline and LLM), report writer |
| `sql/controls.sql` | five control queries (SQLite-compatible) used for the independent cross-check |
| `powerbi/` | DAX measures and report build guide (the `.pbix` itself is not included) |
| `outputs/` | `close_pack.xlsx`, `close_summary.md`, exceptions CSVs, `agent_trace.json`, `powerbi/` CSVs |
| `data/` | generated inputs |
