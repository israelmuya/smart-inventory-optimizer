from .base_rule import ReorderRule
from collections import defaultdict
from statistics import mean

class TrendRule(ReorderRule):
    def __init__(self, window_days=7, multiplier=2.0):
        self.window_days = window_days
        self.multiplier = multiplier

    def evaluate(self, item, inventory):
        # naive trend: compute average daily usage over last N records for the item
        records = [r for r in inventory.usage if r.item_id == item.item_id]
        if not records:
            return False, 0, ""
        # sort by date string (ISO), take last window_days records
        records_sorted = sorted(records, key=lambda r: r.date)
        window = records_sorted[-self.window_days:]
        if len(window) < 2:
            return False, 0, ""
        daily_avg = mean([abs(r.amount) for r in window])
        # if current quantity is less than multiplier * daily_avg, recommend reorder
        if item.quantity < self.multiplier * daily_avg:
            suggested = max(item.reorder_amount, int(self.multiplier * daily_avg * 3))  # suggest 3x days buffer
            reason = f"Downward trend — avg daily {daily_avg:.1f}"
            return True, suggested, reason
        return False, 0, ""
