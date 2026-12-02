from .base_rule import ReorderRule

class ThresholdRule(ReorderRule):
    def evaluate(self, item, inventory):
        if item.quantity < item.reorder_point:
            # suggest either reorder_amount or enough to reach reorder_point + reorder_amount
            suggested = max(item.reorder_amount, item.reorder_point + item.reorder_amount - item.quantity)
            reason = f"Below threshold ({item.reorder_point})"
            return True, suggested, reason
        return False, 0, ""
