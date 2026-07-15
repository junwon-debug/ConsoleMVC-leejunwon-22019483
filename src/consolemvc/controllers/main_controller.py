"""Top-level controller: reads main menu choice and dispatches to the
appropriate sub-controller. This is the single place that wires the
overall application flow together.
"""

from consolemvc.controllers.approval_controller import ApprovalController
from consolemvc.controllers.monitoring_controller import MonitoringController
from consolemvc.controllers.order_controller import OrderController
from consolemvc.controllers.production_controller import ProductionController
from consolemvc.controllers.release_controller import ReleaseController
from consolemvc.controllers.sample_controller import SampleController
from consolemvc.views.main_view import MainView


class MainController:
    def __init__(
        self,
        sample_controller: SampleController,
        order_controller: OrderController,
        approval_controller: ApprovalController,
        monitoring_controller: MonitoringController,
        production_controller: ProductionController,
        release_controller: ReleaseController,
        view: MainView,
    ):
        self.sample_controller = sample_controller
        self.order_controller = order_controller
        self.approval_controller = approval_controller
        self.monitoring_controller = monitoring_controller
        self.production_controller = production_controller
        self.release_controller = release_controller
        self.view = view

    def run(self) -> None:
        while True:
            choice = self.view.show_main_menu()
            if choice == "1":
                self.sample_controller.run_menu()
            elif choice == "2":
                self.order_controller.run_menu()
            elif choice == "3":
                self.approval_controller.run_menu()
            elif choice == "4":
                self.monitoring_controller.show()
            elif choice == "5":
                self.production_controller.show()
            elif choice == "6":
                self.release_controller.run_menu()
            elif choice == "0":
                self.view.show_message(">> 시스템을 종료합니다.")
                return
            else:
                self.view.show_invalid()
