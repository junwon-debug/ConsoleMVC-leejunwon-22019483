"""Order model: data structure + repository (persistence + basic queries).

Schema (agreed across POC teams):
    {order_id, sample_id, customer_name, quantity, status, created_at}

Status values: RESERVED / REJECTED / PRODUCING / CONFIRMED / RELEASE
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional

from consolemvc.storage.json_store import load_json, save_json


class OrderStatus:
    RESERVED = "RESERVED"
    REJECTED = "REJECTED"
    PRODUCING = "PRODUCING"
    CONFIRMED = "CONFIRMED"
    RELEASE = "RELEASE"

    ALL = (RESERVED, REJECTED, PRODUCING, CONFIRMED, RELEASE)


@dataclass
class Order:
    order_id: str
    sample_id: str
    customer_name: str
    quantity: int
    status: str
    created_at: str

    def to_dict(self) -> dict:
        return {
            "order_id": self.order_id,
            "sample_id": self.sample_id,
            "customer_name": self.customer_name,
            "quantity": self.quantity,
            "status": self.status,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(d: dict) -> "Order":
        return Order(
            order_id=d["order_id"],
            sample_id=d["sample_id"],
            customer_name=d["customer_name"],
            quantity=d["quantity"],
            status=d["status"],
            created_at=d["created_at"],
        )

    @staticmethod
    def new(order_id: str, sample_id: str, customer_name: str, quantity: int) -> "Order":
        return Order(
            order_id=order_id,
            sample_id=sample_id,
            customer_name=customer_name,
            quantity=quantity,
            status=OrderStatus.RESERVED,
            created_at=datetime.now().isoformat(timespec="seconds"),
        )


class OrderRepository:
    """Handles persistence of orders to a JSON file."""

    def __init__(self, path: Path):
        self.path = Path(path)

    def list_all(self) -> List[Order]:
        raw = load_json(self.path, default=[])
        return [Order.from_dict(d) for d in raw]

    def save_all(self, orders: List[Order]) -> None:
        save_json(self.path, [o.to_dict() for o in orders])

    def add(self, order: Order) -> Order:
        orders = self.list_all()
        orders.append(order)
        self.save_all(orders)
        return order

    def find_by_id(self, order_id: str) -> Optional[Order]:
        for o in self.list_all():
            if o.order_id == order_id:
                return o
        return None

    def list_by_status(self, status: str) -> List[Order]:
        return [o for o in self.list_all() if o.status == status]

    def update_status(self, order_id: str, status: str) -> Optional[Order]:
        if status not in OrderStatus.ALL:
            raise ValueError(f"Unknown status: {status}")
        orders = self.list_all()
        updated = None
        for o in orders:
            if o.order_id == order_id:
                o.status = status
                updated = o
        self.save_all(orders)
        return updated

    def next_id(self) -> str:
        orders = self.list_all()
        return f"O{len(orders) + 1:03d}"
