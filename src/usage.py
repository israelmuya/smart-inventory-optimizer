from dataclasses import dataclass
from datetime import datetime

@dataclass
class UsageRecord:
    item_id: str
    date: str  # ISO date
    amount: int

    @staticmethod
    def from_row(row):
        return UsageRecord(item_id=row[0], date=row[1], amount=int(row[2]))
