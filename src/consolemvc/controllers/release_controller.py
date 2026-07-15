"""Controller for [6] 출고 처리.

Releasing a CONFIRMED order moves it to RELEASE and deducts the shipped
quantity from the sample's stock.
"""

from consolemvc.models.order import OrderRepository, OrderStatus
from consolemvc.models.sample import SampleRepository
from consolemvc.views.release_view import ReleaseView


class ReleaseController:
    def __init__(
        self,
        order_repo: OrderRepository,
        sample_repo: SampleRepository,
        view: ReleaseView,
    ):
        self.order_repo = order_repo
        self.sample_repo = sample_repo
        self.view = view

    def run_menu(self) -> None:
        while True:
            choice = self.view.show_menu()
            if choice == "1":
                self.list_releasable()
            elif choice == "2":
                self.release()
            elif choice == "0":
                return
            else:
                self.view.show_invalid()

    def list_releasable(self) -> None:
        orders = self.order_repo.list_by_status(OrderStatus.CONFIRMED)
        self.view.show_releasable_orders(orders)

    def release(self) -> None:
        order_id = self.view.input_order_id()
        order = self.order_repo.find_by_id(order_id)
        if order is None or order.status != OrderStatus.CONFIRMED:
            self.view.show_message(">> 출고 가능한(CONFIRMED) 주문이 아닙니다.")
            return
        self.order_repo.update_status(order_id, OrderStatus.RELEASE)
        self.sample_repo.update_stock(order.sample_id, -order.quantity)
        self.view.show_message(f">> 주문 {order_id} 출고 완료 (상태: RELEASE)")
