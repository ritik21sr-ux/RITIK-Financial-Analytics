import unittest
from finance_ops_agent import reconcile,duplicate_payments,normalize_ref,rule_review

class FinanceOpsTests(unittest.TestCase):
    def test_normalize(self): self.assertEqual(normalize_ref(" ab-12 / xy "),"AB12XY")
    def test_exact_unique_match(self):
        m,e=reconcile([{"id":"b","reference":"ref-1","amount_inr":100}],[{"id":"g","reference":"REF1","amount_inr":100}])
        self.assertEqual(len(m),1);self.assertEqual(e,[])
    def test_variance_stays_open(self):
        m,e=reconcile([{"id":"b","reference":"ref-1","amount_inr":100}],[{"id":"g","reference":"REF1","amount_inr":99}])
        self.assertEqual(m,[]);self.assertEqual(len(e),2)
    def test_duplicate_reference_stays_open(self):
        b=[{"id":"b1","reference":"r","amount_inr":10},{"id":"b2","reference":"r","amount_inr":10}]
        m,e=reconcile(b,[{"id":"g","reference":"r","amount_inr":10}])
        self.assertEqual(m,[]);self.assertTrue(all(x["reason"]=="AMBIGUOUS_DUPLICATE" for x in e))
    def test_duplicate_ap(self):
        rows=[{"payment_id":"p1","vendor_id":"v","invoice_no":"i","amount_inr":100},{"payment_id":"p2","vendor_id":"v","invoice_no":"i","amount_inr":100}]
        self.assertEqual(duplicate_payments(rows)[0]["payment_count"],2)
    def test_agent_never_clears(self):
        r=rule_review({"reason":"UNMATCHED_OR_AMOUNT_DIFFERENCE"})
        self.assertEqual(r["control_status"],"OPEN_FOR_HUMAN_REVIEW")
        self.assertIn("Do not clear",r["recommended_action"])
if __name__=="__main__": unittest.main()
