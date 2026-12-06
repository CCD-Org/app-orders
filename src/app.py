"""Kod komponentu app-orders (symulacja) - zamowienia klientow."""
from pathlib import Path


def version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


ORDERS = {   # symulacja bazy zamowien
    "ORD-1001": {"customer": "C-1", "items": [{"sku": "SKU-1", "qty": 2, "price": 49.0}], "status": "delivered"},
    "ORD-1002": {"customer": "C-2", "items": [{"sku": "SKU-7", "qty": 1, "price": 120.0},
                                             {"sku": "SKU-9", "qty": 3, "price": 5.5}], "status": "delivered"},
}


def get_order(order_id: str) -> dict:
    """Operacja getOrder (api.json) - CCD2-6. Zamowienie z suma netto; nieznane -> KeyError."""
    order = ORDERS[order_id]
    total = round(sum(i["qty"] * i["price"] for i in order["items"]), 2)
    return {"id": order_id, **order, "total": total}


def reorder(order_id: str) -> dict:
    """Operacja reorder (api.json) - CCD2-7. Nowe zamowienie z pozycjami poprzedniego (status new)."""
    src = ORDERS[order_id]
    new_id = f"ORD-{max(int(k.split('-')[1]) for k in ORDERS) + 1}"
    ORDERS[new_id] = {"customer": src["customer"], "items": [dict(i) for i in src["items"]], "status": "new",
                      "reorderOf": order_id}
    return get_order(new_id)


def mark_invoiced(order_id: str, invoice_number: str) -> dict:
    """Operacja markInvoiced (api.json) - CCD2-8. Wolana przez app-billing po wyslaniu faktury."""
    ORDERS[order_id].update({"invoice": invoice_number, "status": "invoiced"})
    return get_order(order_id)


if __name__ == "__main__":
    print(get_order("ORD-1001"))
