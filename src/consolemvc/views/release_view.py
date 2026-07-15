"""Console UI for release (shipment) processing."""

from typing import List

from consolemvc.models.order import Order


class ReleaseView:
    SUBMENU_TEXT = """
--- [6] 출고 처리 ---
 [1] 출고 대상(CONFIRMED) 주문 목록
 [2] 출고 처리
 [0] 이전 메뉴로
"""

    def show_menu(self) -> str:
        print(self.SUBMENU_TEXT)
        return input("선택: ").strip()

    def show_releasable_orders(self, orders: List[Order]) -> None:
        if not orders:
            print(">> 출고 가능한 주문이 없습니다.")
            return
        for o in orders:
            print(f" - {o.order_id} | 시료:{o.sample_id} | 고객:{o.customer_name} | 수량:{o.quantity}")

    def input_order_id(self) -> str:
        return input("출고할 주문 ID: ").strip()

    def show_message(self, msg: str) -> None:
        print(msg)

    def show_invalid(self) -> None:
        print(">> 잘못된 입력입니다.")
