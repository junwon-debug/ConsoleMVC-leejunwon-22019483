"""Console UI for sample management (register / list / search)."""

from typing import List

from consolemvc.models.sample import Sample


class SampleView:
    SUBMENU_TEXT = """
--- [1] 시료 관리 ---
 [1] 시료 등록
 [2] 시료 목록 조회
 [3] 시료 검색
 [0] 이전 메뉴로
"""

    def show_menu(self) -> str:
        print(self.SUBMENU_TEXT)
        return input("선택: ").strip()

    def input_new_sample(self) -> dict:
        name = input("시료명: ").strip()
        avg = int(input("평균 생산시간(분): ").strip() or "0")
        yield_ = float(input("수율(%): ").strip() or "0")
        stock = int(input("초기 재고 수량: ").strip() or "0")
        return {
            "name": name,
            "avg_production_time_min": avg,
            "yield_": yield_,
            "stock": stock,
        }

    def input_search_keyword(self) -> str:
        return input("검색할 시료명 키워드: ").strip()

    def show_samples(self, samples: List[Sample]) -> None:
        if not samples:
            print(">> 조회된 시료가 없습니다.")
            return
        print(f"{'ID':<6}{'이름':<16}{'평균생산(분)':<14}{'수율(%)':<10}{'재고':<6}")
        for s in samples:
            print(
                f"{s.id:<6}{s.name:<16}{s.avg_production_time_min:<14}"
                f"{s.yield_:<10}{s.stock:<6}"
            )

    def show_message(self, msg: str) -> None:
        print(msg)

    def show_invalid(self) -> None:
        print(">> 잘못된 입력입니다.")
