import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from agent import agent, tools  # noqa: E402


class ToolTests(unittest.TestCase):
    def test_bank_rec_finds_planted_items(self):
        ex = tools.bank_reconciliation()["exceptions"]
        counts = ex.category.value_counts().to_dict()
        self.assertEqual(counts["cheque_not_presented"], 4)
        self.assertEqual(counts["deposit_in_transit"], 2)
        self.assertEqual(counts["amount_mismatch"], 2)
        self.assertEqual(counts["bank_charge_or_interest"], 2)
        self.assertEqual(counts["unidentified_bank_credit"], 1)

    def test_every_line_is_accounted_for(self):
        r = tools.bank_reconciliation()
        ex = r["exceptions"]
        book_side = r["matched_pairs"] + int((ex.side != "bank_only").sum())
        self.assertEqual(book_side, r["book_lines"])

    def test_duplicates(self):
        d = tools.duplicate_payments()
        self.assertEqual(d["count"], 2)
        self.assertGreater(d["recoverable_amount"], 0)

    def test_variance_direction(self):
        v = tools.variance_analysis()
        m = v["material"].set_index("line")
        self.assertFalse(m.loc["Marketing", "favourable"])   # cost over budget
        self.assertFalse(m.loc["Sales", "favourable"])       # revenue under budget
        self.assertNotIn("Cloud and software", m.index)       # 18% but below the Rs 50k floor


class AgentTests(unittest.TestCase):
    def test_offline_agent_drills_into_every_material_line(self):
        run = agent.run_offline()
        tools_called = [t["tool"] for t in run.trace]
        n_mat = len(run.results["variance_analysis"]["material"])
        self.assertEqual(tools_called.count("line_trend"), n_mat)

    def test_llm_loop_with_fake_client(self):
        calls = {"n": 0}

        class Fake:
            class messages:
                @staticmethod
                def create(**kw):
                    calls["n"] += 1
                    if calls["n"] == 1:
                        blk = SimpleNamespace(type="tool_use", id="t1", name="duplicate_payments", input={})
                        return SimpleNamespace(content=[blk])
                    return SimpleNamespace(content=[SimpleNamespace(type="text", text="done")])

        run = agent.run_llm(client=Fake())
        self.assertEqual([t["tool"] for t in run.trace], ["duplicate_payments"])

    def test_llm_loop_rejects_unknown_tool(self):
        class Fake:
            class messages:
                n = 0
                @classmethod
                def create(cls, **kw):
                    cls.n += 1
                    if cls.n == 1:
                        return SimpleNamespace(content=[SimpleNamespace(type="tool_use", id="x", name="delete_everything", input={})])
                    return SimpleNamespace(content=[SimpleNamespace(type="text", text="ok")])

        run = agent.run_llm(client=Fake())
        self.assertEqual(run.trace, [])


if __name__ == "__main__":
    unittest.main()
