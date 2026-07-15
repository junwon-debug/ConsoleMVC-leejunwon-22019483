from consolemvc.controllers.approval_controller import ApprovalController
from consolemvc.models.order import Order, OrderRepository, OrderStatus


class FakeApprovalView:
    def __init__(self, menu_choices, order_id=None):
        self._menu_choices = list(menu_choices)
        self._order_id = order_id
        self.messages = []
        self.shown_pending = None

    def show_menu(self):
        return self._menu_choices.pop(0)

    def show_pending_orders(self, orders):
        self.shown_pending = orders

    def input_order_id(self):
        return self._order_id

    def show_message(self, msg):
        self.messages.append(msg)

    def show_invalid(self):
        self.messages.append("INVALID")


def _make_repo_with_reserved_order(tmp_path):
    repo = OrderRepository(tmp_path / "orders.json")
    repo.add(Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=5))
    return repo


def test_approve_moves_order_to_producing(tmp_path):
    repo = _make_repo_with_reserved_order(tmp_path)
    view = FakeApprovalView(menu_choices=["2", "0"], order_id="O001")
    controller = ApprovalController(repo, view)

    controller.run_menu()

    assert repo.find_by_id("O001").status == OrderStatus.PRODUCING
    assert any("승인 완료" in m for m in view.messages)


def test_reject_moves_order_to_rejected(tmp_path):
    repo = _make_repo_with_reserved_order(tmp_path)
    view = FakeApprovalView(menu_choices=["3", "0"], order_id="O001")
    controller = ApprovalController(repo, view)

    controller.run_menu()

    assert repo.find_by_id("O001").status == OrderStatus.REJECTED
    assert any("거절 완료" in m for m in view.messages)


def test_list_pending_shows_only_reserved(tmp_path):
    repo = _make_repo_with_reserved_order(tmp_path)
    repo.add(Order.new(order_id="O002", sample_id="S002", customer_name="Beta", quantity=1))
    repo.update_status("O002", OrderStatus.PRODUCING)

    view = FakeApprovalView(menu_choices=["1", "0"])
    controller = ApprovalController(repo, view)

    controller.run_menu()

    assert len(view.shown_pending) == 1
    assert view.shown_pending[0].order_id == "O001"
