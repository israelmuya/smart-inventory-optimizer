from dataclasses import dataclass

@dataclass
class Supplier:
    supplier_id: str
    name: str
    lead_time: int
    contact: str

    @staticmethod
    def from_dict(d):
        return Supplier(
            supplier_id=d["supplier_id"],
            name=d["name"],
            lead_time=int(d.get("lead_time",0)),
            contact=d.get("contact","")
        )

    def to_dict(self):
        return {
            "supplier_id": self.supplier_id,
            "name": self.name,
            "lead_time": self.lead_time,
            "contact": self.contact
        }
