import unittest
from src.item import Item
from src.inventory import Inventory
from src.reorder_engine import ReorderEngine, Recommendation
from src.rules.threshold_rule import ThresholdRule

class TestEngine(unittest.TestCase):
    def test_engine_generates_recommendation(self):
        inv = Inventory()
        it = Item('x','X', quantity=1, reorder_point=5, reorder_amount=10, lead_time=1, supplier_id='s')
        inv.items[it.item_id] = it
        engine = ReorderEngine(rules=[ThresholdRule()])
        recs = engine.evaluate_inventory(inv)
        self.assertTrue(len(recs) >= 1)
        self.assertIsInstance(recs[0], Recommendation)

if __name__ == '__main__':
    unittest.main()
