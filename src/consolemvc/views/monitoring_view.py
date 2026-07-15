"""Console UI for monitoring (order volume / stock levels)."""


class MonitoringView:
    def show_report(self, report: dict) -> None:
        print("\n--- [4] 모니터링 ---")
        print(f" 총 시료 종류 수     : {report['total_samples']}")
        print(f" 총 재고 수량        : {report['total_stock']}")
        print(f" 총 주문 건수        : {report['total_orders']}")
        print(" 상태별 주문 건수    :")
        for status, count in report["by_status"].items():
            print(f"   - {status:<10}: {count}")
