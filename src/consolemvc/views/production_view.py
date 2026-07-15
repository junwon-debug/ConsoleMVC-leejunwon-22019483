"""Console UI for production line lookup (dummy/minimal)."""

from typing import List


class ProductionView:
    def show_lines(self, lines: List[dict]) -> None:
        print("\n--- [5] 생산라인 조회 ---")
        if not lines:
            print(">> 생산중인 라인이 없습니다.")
            return
        print(f"{'주문ID':<8}{'시료ID':<8}{'상태':<12}")
        for line in lines:
            print(f"{line['order_id']:<8}{line['sample_id']:<8}{line['status']:<12}")
