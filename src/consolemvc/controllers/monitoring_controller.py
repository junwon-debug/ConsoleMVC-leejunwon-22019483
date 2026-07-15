"""Controller for [4] 모니터링 (order volume / stock levels)."""

from consolemvc.models.order import OrderRepository, OrderStatus
from consolemvc.models.sample import SampleRepository
from consolemvc.views.monitoring_view import MonitoringView


class MonitoringController:
    def __init__(
        self,
        sample_repo: SampleRepository,
        order_repo: OrderRepository,
        view: MonitoringView,
    ):
        self.sample_repo = sample_repo
        self.order_repo = order_repo
        self.view = view

    def show(self) -> None:
        samples = self.sample_repo.list_all()
        orders = self.order_repo.list_all()
        by_status = {status: 0 for status in OrderStatus.ALL}
        for o in orders:
            by_status[o.status] = by_status.get(o.status, 0) + 1
        report = {
            "total_samples": len(samples),
            "total_stock": sum(s.stock for s in samples),
            "total_orders": len(orders),
            "by_status": by_status,
        }
        self.view.show_report(report)
