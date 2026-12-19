import sqlite3
import unittest
from pathlib import Path

from finance_ops_agent import reconcile, duplicate_payments, normalize_ref, rule_review

ROOT = Path(__file__).resolve().parent

class FinanceOpsTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize_ref(" ab-12 / xy "), "AB12XY")

    def test_exact_unique_match(self):
        m, e = reconcile([{"id":"b","reference":"ref-1","amount_inr":100}],
                         [{"id":"g","reference":"REF1","amount_inr":100}])
        self.assertEqual(len(m), 1)
        self.assertEqual(e, [])

    def test_variance_stays_open(self):
        m, e = reconcile([{"id":"b","reference":"ref-1","amount_inr":100}],
                         [{"id":"g","reference":"REF1","amount_inr":99}])
        self.assertEqual(m, [])
        self.assertEqual(len(e), 2)

    def test_duplicate_reference_stays_open(self):
        b = [{"id":"b1","reference":"r","amount_inr":10},
             {"id":"b2","reference":"r","amount_inr":10}]
        m, e = reconcile(b, [{"id":"g","reference":"r","amount_inr":10}])
        self.assertEqual(m, [])
        self.assertTrue(all(x["reason"]=="AMBIGUOUS_DUPLICATE" for x in e))

    def test_duplicate_ap(self):
        rows = [{"payment_id":"p1","vendor_id":"v","invoice_no":"i","amount_inr":100},
                {"payment_id":"p2","vendor_id":"v","invoice_no":"i","amount_inr":100}]
        self.assertEqual(duplicate_payments(rows)[0]["payment_count"], 2)

    def test_agent_never_clears(self):
        review = rule_review({"reason":"UNMATCHED_OR_AMOUNT_DIFFERENCE"})
        self.assertEqual(review["control_status"], "OPEN_FOR_HUMAN_REVIEW")
        self.assertIn("Do not clear", review["recommended_action"])

    def test_sql_reconciliation_checks_both_sides(self):
        conn = sqlite3.connect(":memory:")
        conn.executescript("""
            CREATE TABLE bank_statement (id TEXT, reference TEXT, amount_inr REAL);
            CREATE TABLE gl_ledger (id TEXT, reference TEXT, amount_inr REAL);
            INSERT INTO bank_statement VALUES
              ('b1','AB-1',100),('b2','DUP',20),('b3','dup',20),
              ('b4','BANKONLY',30),('b5','',8),('b6','AMT',50);
            INSERT INTO gl_ledger VALUES
              ('l1','ab/1',100),('l2','DUP',20),('l3','LEDGERONLY',77),('l4','AMT',49);
        """)
        query = (ROOT / "reconciliation_exceptions.sql").read_text(encoding="utf-8")
        rows = conn.execute(query).fetchall()
        exc = {(r[0], r[1]): r[4] for r in rows}
        self.assertNotIn(("BANK","b1"), exc)
        self.assertEqual(exc[("BANK","b2")], "AMBIGUOUS_DUPLICATE")
        self.assertEqual(exc[("BANK","b3")], "AMBIGUOUS_DUPLICATE")
        self.assertEqual(exc[("LEDGER","l2")], "AMBIGUOUS_DUPLICATE")
        self.assertEqual(exc[("BANK","b5")], "MISSING_REFERENCE")
        self.assertEqual(exc[("BANK","b4")], "UNMATCHED_OR_AMOUNT_DIFFERENCE")
        self.assertEqual(exc[("LEDGER","l3")], "UNMATCHED_OR_AMOUNT_DIFFERENCE")
        self.assertEqual(exc[("BANK","b6")], "UNMATCHED_OR_AMOUNT_DIFFERENCE")
        self.assertEqual(exc[("LEDGER","l4")], "UNMATCHED_OR_AMOUNT_DIFFERENCE")
        conn.close()

if __name__ == "__main__":
    unittest.main()
