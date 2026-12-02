"""Simple CLI for Smart Inventory Optimizer"""
import os
import json
from datetime import datetime
from .inventory import Inventory
from .reorder_engine import ReorderEngine
from .rules.threshold_rule import ThresholdRule
from .rules.trend_rule import TrendRule
from .reports import inventory_overview

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
DATA_DIR = os.path.abspath(DATA_DIR)
ITEMS_FILE = os.path.join(DATA_DIR, 'items.json')
SUPPLIERS_FILE = os.path.join(DATA_DIR, 'suppliers.json')
USAGE_FILE = os.path.join(DATA_DIR, 'usage_log.csv')

def pretty_print_recs(recs, inventory):
    if not recs:
        print("No recommendations at this time.")
        return
    print("\nReorder Recommendations:")
    print("Item | Current | Suggested | Reason")
    for r in recs:
        it = inventory.get_item(r.item_id)
        print(f"{it.name} | {it.quantity} | {r.suggested_qty} | {r.reason}")

def main():
    inv = Inventory()
    inv.load_items(ITEMS_FILE)
    inv.load_suppliers(SUPPLIERS_FILE)
    inv.load_usage_csv(USAGE_FILE)

    # Setup rule engine
    rules = [ThresholdRule(), TrendRule(window_days=5, multiplier=1.5)]
    engine = ReorderEngine(rules=rules)
    recs = engine.evaluate_inventory(inv)

    print("Inventory Overview:")
    rows = inventory_overview(inv)
    for r in rows:
        print(f"{r['name']} - Qty: {r['quantity']} - Low: {r['low']}")
    pretty_print_recs(recs, inv)

if __name__ == '__main__':
    main()
