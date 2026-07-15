from consolemvc.controllers.order_controller import OrderController
from consolemvc.models.order import OrderRepository, OrderStatus


class FakeOrderView:
    def __init__(self, menu_choices, new_order_data=None):
        self._menu_choices = list(menu_choices)
        self._new_order_data = new_order_data
        self.messages = []
        self.shown_orders = None

    def show_menu(self):
        return self._menu_choices.pop(0)

    def input_new_order(self):
        return self._new_order_data

    def show_orders(self, orders):
        self.shown_orders = orders

    def show_message(self, msg):
        self.messages.append(msg)

    def show_invalid(self):
        self.messages.append("INVALID")


def test_reserve_flow_creates_reserved_order(tmp_path):
    repo = OrderRepository(tmp_path / "orders.json")
    view = FakeOrderView(
        menu_choices=["1", "0"],
        new_order_data={"sample_id": "S001", "customer_name": "Acme", "quantity": 5},
    )
    controller = OrderController(repo, view)

    controller.run_menu()

    orders = repo.list_all()
    assert len(orders) == 1
    assert orders[0].order_id == "O001"
    assert orders[0].status == OrderStatus.RESERVED
    assert any("예약 접수 완료" in m for m in view.messages)


def test_list_flow_shows_orders(tmp_path):
    repo = OrderRepository(tmp_path / "orders.json")
    view = FakeOrderView(menu_choices=["2", "0"])
    controller = OrderController(repo, view)

    controller.run_menu()

    assert view.shown_orders == []
