class Recommendation:
    def __init__(self, item_id, suggested_qty, reason):
        self.item_id = item_id
        self.suggested_qty = suggested_qty
        self.reason = reason

    def to_dict(self):
        return {"item_id": self.item_id, "suggested_qty": self.suggested_qty, "reason": self.reason}

class ReorderEngine:
    def __init__(self, rules=None):
        self.rules = rules or []

    def evaluate_item(self, item, inventory):
        for rule in self.rules:
            should, qty, reason = rule.evaluate(item, inventory)
            if should:
                return Recommendation(item.item_id, qty, reason)
        return None

    def evaluate_inventory(self, inventory):
        recs = []
        for item in inventory.items.values():
            rec = self.evaluate_item(item, inventory)
            if rec:
                recs.append(rec)
        return recs
