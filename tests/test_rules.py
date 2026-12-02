import unittest
from src.item import Item
from src.inventory import Inventory
from src.rules.threshold_rule import ThresholdRule
from src.rules.trend_rule import TrendRule

class TestRules(unittest.TestCase):
    def test_threshold_rule(self):
        inv = Inventory()
        it = Item('a','A', quantity=2, reorder_point=5, reorder_amount=10, lead_time=1, supplier_id='s')
        inv.items[it.item_id] = it
        r = ThresholdRule()
        should, qty, reason = r.evaluate(it, inv)
        self.assertTrue(should)
        self.assertGreater(qty, 0)

    def test_trend_rule_no_records(self):
        inv = Inventory()
        it = Item('b','B', quantity=100, reorder_point=5, reorder_amount=10, lead_time=1, supplier_id='s')
        inv.items[it.item_id] = it
        r = TrendRule(window_days=3, multiplier=2.0)
        should, qty, reason = r.evaluate(it, inv)
        self.assertFalse(should)

if __name__ == '__main__':
    unittest.main()
