def inventory_overview(inventory):
    rows = []
    for it in inventory.items.values():
        low = it.quantity < it.reorder_point
        rows.append({
            "item_id": it.item_id,
            "name": it.name,
            "quantity": it.quantity,
            "low": low
        })
    return rows
