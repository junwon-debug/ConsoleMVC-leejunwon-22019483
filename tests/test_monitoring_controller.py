from consolemvc.controllers.monitoring_controller import MonitoringController
from consolemvc.models.order import Order, OrderRepository, OrderStatus
from consolemvc.models.sample import Sample, SampleRepository


class FakeMonitoringView:
    def __init__(self):
        self.report = None

    def show_report(self, report):
        self.report = report


def test_show_aggregates_samples_and_orders(tmp_path):
    sample_repo = SampleRepository(tmp_path / "samples.json")
    sample_repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=10))
    sample_repo.add(Sample(id="S002", name="Wafer-B", avg_production_time_min=1, yield_=1.0, stock=5))

    order_repo = OrderRepository(tmp_path / "orders.json")
    order_repo.add(Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=2))
    order_repo.add(Order.new(order_id="O002", sample_id="S002", customer_name="Beta", quantity=1))
    order_repo.update_status("O002", OrderStatus.REJECTED)

    view = FakeMonitoringView()
    controller = MonitoringController(sample_repo, order_repo, view)

    controller.show()

    assert view.report["total_samples"] == 2
    assert view.report["total_stock"] == 15
    assert view.report["total_orders"] == 2
    assert view.report["by_status"][OrderStatus.RESERVED] == 1
    assert view.report["by_status"][OrderStatus.REJECTED] == 1
