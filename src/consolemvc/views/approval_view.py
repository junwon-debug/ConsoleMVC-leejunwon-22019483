"""Console UI for order approval / rejection."""

from typing import List

from consolemvc.models.order import Order


class ApprovalView:
    SUBMENU_TEXT = """
--- [3] 주문 승인/거절 ---
 [1] 대기중(RESERVED) 주문 목록
 [2] 주문 승인
 [3] 주문 거절
 [0] 이전 메뉴로
"""

    def show_menu(self) -> str:
        print(self.SUBMENU_TEXT)
        return input("선택: ").strip()

    def show_pending_orders(self, orders: List[Order]) -> None:
        if not orders:
            print(">> 대기중인 주문이 없습니다.")
            return
        for o in orders:
            print(f" - {o.order_id} | 시료:{o.sample_id} | 고객:{o.customer_name} | 수량:{o.quantity}")

    def input_order_id(self) -> str:
        return input("대상 주문 ID: ").strip()

    def show_message(self, msg: str) -> None:
        print(msg)

    def show_invalid(self) -> None:
        print(">> 잘못된 입력입니다.")
