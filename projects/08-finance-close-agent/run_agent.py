"""python run_agent.py            -> offline deterministic agent
   python run_agent.py --mode llm -> model-driven tool use (needs ANTHROPIC_API_KEY, experimental)"""
import argparse
from agent import agent, report

p = argparse.ArgumentParser()
p.add_argument("--mode", choices=["offline", "llm"], default="offline")
a = p.parse_args()
run = agent.run_offline() if a.mode == "offline" else agent.run_llm()
report.write_all(run)
agent.dump_trace(run, report.OUT / "agent_trace.json")
for t in run.trace:
    print(f"{t['step']:>2}. {t['tool']:<20} {t['observation']}")
print("\nOutputs written to outputs/")
