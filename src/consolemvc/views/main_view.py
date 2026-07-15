"""Console UI for the top-level main menu."""


class MainView:
    MENU_TEXT = """
==============================================
 S-Semi 반도체 시료 생산주문관리 시스템
==============================================
 [1] 시료 관리 (등록/목록/검색)
 [2] 시료 주문 (예약 접수)
 [3] 주문 승인/거절
 [4] 모니터링 (주문량/재고량 확인)
 [5] 생산라인 조회
 [6] 출고 처리
 [0] 종료
----------------------------------------------
"""

    def show_main_menu(self) -> str:
        print(self.MENU_TEXT)
        return input("메뉴를 선택하세요: ").strip()

    def show_message(self, msg: str) -> None:
        print(msg)

    def show_invalid(self) -> None:
        print(">> 잘못된 입력입니다. 다시 선택해주세요.")
