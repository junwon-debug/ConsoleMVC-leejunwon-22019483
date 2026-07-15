"""Controller for [5] 생산라인 조회.

Minimal/dummy: shows orders currently in PRODUCING status as the
"production line" view.
"""

from consolemvc.models.order import OrderRepository, OrderStatus
from consolemvc.views.production_view import ProductionView


class ProductionController:
    def __init__(self, order_repo: OrderRepository, view: ProductionView):
        self.order_repo = order_repo
        self.view = view

    def show(self) -> None:
        orders = self.order_repo.list_by_status(OrderStatus.PRODUCING)
        lines = [
            {"order_id": o.order_id, "sample_id": o.sample_id, "status": o.status}
            for o in orders
        ]
        self.view.show_lines(lines)
