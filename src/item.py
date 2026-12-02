from dataclasses import dataclass

@dataclass
class Item:
    item_id: str
    name: str
    quantity: int
    reorder_point: int
    reorder_amount: int
    lead_time: int
    supplier_id: str

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "name": self.name,
            "quantity": self.quantity,
            "reorder_point": self.reorder_point,
            "reorder_amount": self.reorder_amount,
            "lead_time": self.lead_time,
            "supplier_id": self.supplier_id
        }

    @staticmethod
    def from_dict(d):
        return Item(
            item_id=d["item_id"],
            name=d["name"],
            quantity=int(d.get("quantity",0)),
            reorder_point=int(d.get("reorder_point",0)),
            reorder_amount=int(d.get("reorder_amount",0)),
            lead_time=int(d.get("lead_time",0)),
            supplier_id=d.get("supplier_id","")
        )
