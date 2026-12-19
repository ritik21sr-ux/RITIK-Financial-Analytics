"""Month-end close agent.

Two modes, same tools, same outputs:
  offline  deterministic plan with explicit decision rules (default, no API key).
  llm      the model chooses tool calls (Anthropic tool use). Experimental: the loop is
           unit-tested with a fake client, but it has not been run against the live API
           in this repository.

The agent never writes numbers itself. Tools compute; the report only quotes tool results.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field

from . import tools

TOOL_SPECS = [
    {"name": "bank_reconciliation", "description": "Match cash book to bank statement and classify every exception.",
     "input_schema": {"type": "object", "properties": {"date_window_days": {"type": "integer"}}}},
    {"name": "duplicate_payments", "description": "Find vendor payments with the same vendor, invoice and amount.",
     "input_schema": {"type": "object", "properties": {}}},
    {"name": "variance_analysis", "description": "Budget vs actual for the latest month with materiality flags.",
     "input_schema": {"type": "object", "properties": {"min_pct": {"type": "number"}, "min_abs": {"type": "number"}}}},
    {"name": "line_trend", "description": "Three-month trend for one budget line.",
     "input_schema": {"type": "object", "properties": {"line": {"type": "string"}}, "required": ["line"]}},
]
TOOL_FUNCS = {
    "bank_reconciliation": tools.bank_reconciliation,
    "duplicate_payments": tools.duplicate_payments,
    "variance_analysis": tools.variance_analysis,
    "line_trend": tools.line_trend,
}


@dataclass
class Run:
    results: dict = field(default_factory=dict)
    trace: list = field(default_factory=list)

    def call(self, name: str, args: dict | None = None, why: str = ""):
        args = args or {}
        out = TOOL_FUNCS[name](**args)
        key = name if name != "line_trend" else f"line_trend:{args['line']}"
        self.results[key] = out
        self.trace.append({"step": len(self.trace) + 1, "tool": name, "args": args, "why": why,
                           "observation": summarise(name, out)})
        return out


def summarise(name: str, out: dict) -> str:
    if name == "bank_reconciliation":
        ex = out["exceptions"]
        return f"{out['matched_pairs']} matched, {len(ex)} exceptions: {ex.category.value_counts().to_dict()}"
    if name == "duplicate_payments":
        return f"{out['count']} duplicate payments, recoverable {out['recoverable_amount']:,.2f}"
    if name == "variance_analysis":
        return f"{out['month']}: {len(out['material'])} material lines: {list(out['material'].line)}"
    if name == "line_trend":
        return f"{out['line']}: variance % by month {out['trend'].variance_pct.tolist()}"
    return ""


def run_offline() -> Run:
    run = Run()
    rec = run.call("bank_reconciliation", why="Cash must reconcile before any other close step.")
    run.call("duplicate_payments", why="Duplicate vendor payments are cash leakage and are checked every close.")
    var = run.call("variance_analysis", why="Management needs the budget vs actual view for the month.")
    # decision rule: any material line gets a trend drill-down to separate one-offs from drift
    for line in var["material"].line:
        run.call("line_trend", {"line": line}, why=f"'{line}' is material this month; check whether it is a one-off or a trend.")
    # decision rule: unidentified bank items need escalation, not just a note
    if (rec["exceptions"].category.str.startswith("unidentified")).any():
        run.trace.append({"step": len(run.trace) + 1, "tool": "(decision)", "args": {},
                          "why": "Unidentified bank items found.", "observation": "Flag for owner follow-up in the report."})
    return run


def run_llm(client=None, model: str = "claude-sonnet-5-5", max_turns: int = 10) -> Run:
    """Let the model pick tool calls. `client` is injectable so the loop can be tested offline."""
    if client is None:
        import anthropic  # pip install anthropic
        client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    run = Run()
    messages = [{"role": "user", "content": "Run the month-end close checks: bank reconciliation, duplicate "
                 "payments, and budget vs actual. Drill into any material variance. Then stop."}]
    for _ in range(max_turns):
        resp = client.messages.create(model=model, max_tokens=1024, tools=TOOL_SPECS, messages=messages)
        messages.append({"role": "assistant", "content": resp.content})
        calls = [b for b in resp.content if getattr(b, "type", "") == "tool_use"]
        if not calls:
            break
        results = []
        for c in calls:
            if c.name not in TOOL_FUNCS:
                results.append({"type": "tool_result", "tool_use_id": c.id, "content": "unknown tool", "is_error": True})
                continue
            out = run.call(c.name, dict(c.input), why="chosen by model")
            results.append({"type": "tool_result", "tool_use_id": c.id, "content": run.trace[-1]["observation"]})
        messages.append({"role": "user", "content": results})
    return run


def dump_trace(run: Run, path) -> None:
    with open(path, "w") as f:
        json.dump(run.trace, f, indent=2, default=str)
