"""Application entry point.

Wires together Model (repositories) / View (console UI) / Controller
objects and starts the main menu loop. All persistence goes to JSON files
under ./data so the schema is shared across POC teams.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from consolemvc.controllers.approval_controller import ApprovalController
from consolemvc.controllers.main_controller import MainController
from consolemvc.controllers.monitoring_controller import MonitoringController
from consolemvc.controllers.order_controller import OrderController
from consolemvc.controllers.production_controller import ProductionController
from consolemvc.controllers.release_controller import ReleaseController
from consolemvc.controllers.sample_controller import SampleController
from consolemvc.models.order import OrderRepository
from consolemvc.models.sample import SampleRepository
from consolemvc.views.approval_view import ApprovalView
from consolemvc.views.main_view import MainView
from consolemvc.views.monitoring_view import MonitoringView
from consolemvc.views.order_view import OrderView
from consolemvc.views.production_view import ProductionView
from consolemvc.views.release_view import ReleaseView
from consolemvc.views.sample_view import SampleView

DATA_DIR = Path(__file__).parent / "data"


def build_main_controller() -> MainController:
    sample_repo = SampleRepository(DATA_DIR / "samples.json")
    order_repo = OrderRepository(DATA_DIR / "orders.json")

    sample_controller = SampleController(sample_repo, SampleView())
    order_controller = OrderController(order_repo, OrderView())
    approval_controller = ApprovalController(order_repo, ApprovalView())
    monitoring_controller = MonitoringController(sample_repo, order_repo, MonitoringView())
    production_controller = ProductionController(order_repo, ProductionView())
    release_controller = ReleaseController(order_repo, sample_repo, ReleaseView())

    return MainController(
        sample_controller=sample_controller,
        order_controller=order_controller,
        approval_controller=approval_controller,
        monitoring_controller=monitoring_controller,
        production_controller=production_controller,
        release_controller=release_controller,
        view=MainView(),
    )


def main() -> None:
    build_main_controller().run()


if __name__ == "__main__":
    main()
