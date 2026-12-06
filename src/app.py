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


if __name__ == "__main__":
    print(get_order("ORD-1001"))
