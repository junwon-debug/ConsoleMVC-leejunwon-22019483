"""Controller for [3] 주문 승인/거절.

Approving a RESERVED order moves it to PRODUCING (production line picks it
up next). Rejecting moves it to REJECTED.
"""

from consolemvc.models.order import OrderRepository, OrderStatus
from consolemvc.views.approval_view import ApprovalView


class ApprovalController:
    def __init__(self, order_repo: OrderRepository, view: ApprovalView):
        self.order_repo = order_repo
        self.view = view

    def run_menu(self) -> None:
        while True:
            choice = self.view.show_menu()
            if choice == "1":
                self.list_pending()
            elif choice == "2":
                self.approve()
            elif choice == "3":
                self.reject()
            elif choice == "0":
                return
            else:
                self.view.show_invalid()

    def list_pending(self) -> None:
        orders = self.order_repo.list_by_status(OrderStatus.RESERVED)
        self.view.show_pending_orders(orders)

    def approve(self) -> None:
        order_id = self.view.input_order_id()
        order = self.order_repo.find_by_id(order_id)
        if order is None or order.status != OrderStatus.RESERVED:
            self.view.show_message(">> 승인 가능한(RESERVED) 주문이 아닙니다.")
            return
        self.order_repo.update_status(order_id, OrderStatus.PRODUCING)
        self.view.show_message(f">> 주문 {order_id} 승인 완료 (상태: PRODUCING)")

    def reject(self) -> None:
        order_id = self.view.input_order_id()
        order = self.order_repo.find_by_id(order_id)
        if order is None or order.status != OrderStatus.RESERVED:
            self.view.show_message(">> 거절 가능한(RESERVED) 주문이 아닙니다.")
            return
        self.order_repo.update_status(order_id, OrderStatus.REJECTED)
        self.view.show_message(f">> 주문 {order_id} 거절 완료 (상태: REJECTED)")
