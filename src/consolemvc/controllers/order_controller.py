"""Controller for [2] 시료 주문 (reservation intake)."""

from consolemvc.models.order import Order, OrderRepository
from consolemvc.views.order_view import OrderView


class OrderController:
    def __init__(self, order_repo: OrderRepository, view: OrderView):
        self.order_repo = order_repo
        self.view = view

    def run_menu(self) -> None:
        while True:
            choice = self.view.show_menu()
            if choice == "1":
                self.reserve()
            elif choice == "2":
                self.list_orders()
            elif choice == "0":
                return
            else:
                self.view.show_invalid()

    def reserve(self) -> Order:
        data = self.view.input_new_order()
        new_id = self.order_repo.next_id()
        order = Order.new(order_id=new_id, **data)
        self.order_repo.add(order)
        self.view.show_message(f">> 주문 예약 접수 완료: {order.order_id} (상태: {order.status})")
        return order

    def list_orders(self) -> None:
        orders = self.order_repo.list_all()
        self.view.show_orders(orders)
