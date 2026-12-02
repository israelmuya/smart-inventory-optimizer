import unittest
import os, json
from src.inventory import Inventory
from src.item import Item

class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inv = Inventory()
        # create sample item
        it = Item(item_id='milk', name='Milk', quantity=3, reorder_point=5, reorder_amount=10, lead_time=2, supplier_id='s1')
        self.inv.items[it.item_id] = it

    def test_record_usage_updates_quantity(self):
        self.inv.record_usage('milk', 1, '2025-12-01')
        self.assertEqual(self.inv.items['milk'].quantity, 2)

    def test_receive_shipment(self):
        self.inv.receive_shipment('milk', 5)
        self.assertEqual(self.inv.items['milk'].quantity, 8)

if __name__ == '__main__':
    unittest.main()
