import unittest
import copy
from decimal import Decimal
from fee_drag import analyze

class TestAudit(unittest.TestCase):
    def test_no_fees(self):
        a=analyze({"initial_value":100,"periods":[{"gross_return":".1"}]})
        self.assertEqual(a["final_net"],110);self.assertEqual(a["wealth_gap"],0)
    def test_percentage_fixed(self):
        a=analyze({"initial_value":100,"periods":[{"gross_return":".1","fee_rate":".1","fixed_fee":2}]})
        self.assertEqual(a["fees_paid"],13);self.assertEqual(a["final_net"],97)
    def test_compounding(self):
        a=analyze({"initial_value":100,"periods":[{"gross_return":".1","fee_rate":".1"},{"gross_return":".1"}]})
        self.assertEqual(a["wealth_gap"],Decimal("12.1"));self.assertEqual(a["foregone_growth_difference"],Decimal("1.1"))
    def test_loss(self):
        a=analyze({"initial_value":100,"periods":[{"gross_return":"-.2","fee_rate":".1"}]})
        self.assertEqual(a["final_net"],72)
    def test_fixed_exhaustion(self):
        with self.assertRaises(ValueError):analyze({"initial_value":100,"periods":[{"gross_return":-1,"fixed_fee":1}]})
    def test_bad_rate(self):
        with self.assertRaises(ValueError):analyze({"initial_value":100,"periods":[{"gross_return":".1","fee_rate":".-1"}]})
    def test_no_periods(self):
        with self.assertRaises(ValueError):analyze({"initial_value":100,"periods":[]})

if __name__ == "__main__":
    unittest.main()
