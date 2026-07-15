"""Console UI for sample ordering (reservation intake)."""

from typing import List

from consolemvc.models.order import Order


class OrderView:
    SUBMENU_TEXT = """
--- [2] 시료 주문 ---
 [1] 주문 예약 접수
 [2] 주문 목록 조회
 [0] 이전 메뉴로
"""

    def show_menu(self) -> str:
        print(self.SUBMENU_TEXT)
        return input("선택: ").strip()

    def input_new_order(self) -> dict:
        sample_id = input("시료 ID: ").strip()
        customer_name = input("고객명: ").strip()
        quantity = int(input("주문 수량: ").strip() or "0")
        return {
            "sample_id": sample_id,
            "customer_name": customer_name,
            "quantity": quantity,
        }

    def show_orders(self, orders: List[Order]) -> None:
        if not orders:
            print(">> 조회된 주문이 없습니다.")
            return
        print(f"{'주문ID':<8}{'시료ID':<8}{'고객명':<12}{'수량':<6}{'상태':<12}{'생성일시':<20}")
        for o in orders:
            print(
                f"{o.order_id:<8}{o.sample_id:<8}{o.customer_name:<12}"
                f"{o.quantity:<6}{o.status:<12}{o.created_at:<20}"
            )

    def show_message(self, msg: str) -> None:
        print(msg)

    def show_invalid(self) -> None:
        print(">> 잘못된 입력입니다.")
