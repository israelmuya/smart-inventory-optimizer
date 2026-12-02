from abc import ABC, abstractmethod

class ReorderRule(ABC):
    @abstractmethod
    def evaluate(self, item, inventory):
        """Return (should_reorder: bool, suggested_qty: int, reason: str)"""
        pass
