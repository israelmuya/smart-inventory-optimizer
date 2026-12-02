import json, csv, os
from .item import Item
from .supplier import Supplier
from .usage import UsageRecord

class Inventory:
    def __init__(self):
        self.items = {}  # item_id -> Item
        self.suppliers = {}  # supplier_id -> Supplier
        self.usage = []  # list of UsageRecord

    def load_items(self, path):
        if not os.path.exists(path):
            return
        with open(path, 'r') as f:
            data = json.load(f)
        for d in data:
            item = Item.from_dict(d)
            self.items[item.item_id] = item

    def save_items(self, path):
        with open(path, 'w') as f:
            json.dump([it.to_dict() for it in self.items.values()], f, indent=2)

    def load_suppliers(self, path):
        if not os.path.exists(path):
            return
        with open(path, 'r') as f:
            data = json.load(f)
        for d in data:
            s = Supplier.from_dict(d)
            self.suppliers[s.supplier_id] = s

    def save_suppliers(self, path):
        with open(path, 'w') as f:
            json.dump([s.to_dict() for s in self.suppliers.values()], f, indent=2)

    def load_usage_csv(self, path):
        if not os.path.exists(path):
            return
        with open(path, newline='') as f:
            reader = csv.reader(f)
            for row in reader:
                if not row or row[0].startswith('#'):
                    continue
                rec = UsageRecord.from_row(row)
                self.usage.append(rec)

    def record_usage(self, item_id, amount, date_str):
        rec = UsageRecord(item_id=item_id, date=date_str, amount=amount)
        self.usage.append(rec)
        if item_id in self.items:
            self.items[item_id].quantity -= amount

    def receive_shipment(self, item_id, amount):
        if item_id in self.items:
            self.items[item_id].quantity += amount

    def get_item(self, item_id):
        return self.items.get(item_id)

    def list_low_stock(self):
        return [it for it in self.items.values() if it.quantity < it.reorder_point]
