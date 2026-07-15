from consolemvc.controllers.release_controller import ReleaseController
from consolemvc.models.order import Order, OrderRepository, OrderStatus
from consolemvc.models.sample import Sample, SampleRepository


class FakeReleaseView:
    def __init__(self, menu_choices, order_id=None):
        self._menu_choices = list(menu_choices)
        self._order_id = order_id
        self.messages = []
        self.shown_releasable = None

    def show_menu(self):
        return self._menu_choices.pop(0)

    def show_releasable_orders(self, orders):
        self.shown_releasable = orders

    def input_order_id(self):
        return self._order_id

    def show_message(self, msg):
        self.messages.append(msg)

    def show_invalid(self):
        self.messages.append("INVALID")


def test_release_moves_order_and_deducts_stock(tmp_path):
    sample_repo = SampleRepository(tmp_path / "samples.json")
    sample_repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=10))

    order_repo = OrderRepository(tmp_path / "orders.json")
    order_repo.add(Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=3))
    order_repo.update_status("O001", OrderStatus.CONFIRMED)

    view = FakeReleaseView(menu_choices=["2", "0"], order_id="O001")
    controller = ReleaseController(order_repo, sample_repo, view)

    controller.run_menu()

    assert order_repo.find_by_id("O001").status == OrderStatus.RELEASE
    assert sample_repo.find_by_id("S001").stock == 7
    assert any("출고 완료" in m for m in view.messages)


def test_release_rejects_non_confirmed_order(tmp_path):
    sample_repo = SampleRepository(tmp_path / "samples.json")
    sample_repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=10))

    order_repo = OrderRepository(tmp_path / "orders.json")
    order_repo.add(Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=3))
    # still RESERVED, not CONFIRMED

    view = FakeReleaseView(menu_choices=["2", "0"], order_id="O001")
    controller = ReleaseController(order_repo, sample_repo, view)

    controller.run_menu()

    assert order_repo.find_by_id("O001").status == OrderStatus.RESERVED
    assert sample_repo.find_by_id("S001").stock == 10
    assert any("가능한(CONFIRMED)" in m for m in view.messages)
