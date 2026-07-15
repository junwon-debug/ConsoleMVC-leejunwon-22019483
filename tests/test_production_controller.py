from consolemvc.controllers.production_controller import ProductionController
from consolemvc.models.order import Order, OrderRepository, OrderStatus


class FakeProductionView:
    def __init__(self):
        self.lines = None

    def show_lines(self, lines):
        self.lines = lines


def test_show_lists_only_producing_orders(tmp_path):
    repo = OrderRepository(tmp_path / "orders.json")
    repo.add(Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=2))
    repo.add(Order.new(order_id="O002", sample_id="S002", customer_name="Beta", quantity=1))
    repo.update_status("O001", OrderStatus.PRODUCING)

    view = FakeProductionView()
    controller = ProductionController(repo, view)

    controller.show()

    assert view.lines == [{"order_id": "O001", "sample_id": "S001", "status": "PRODUCING"}]
