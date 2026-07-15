"""Verifies the main menu dispatches to the correct sub-controller for each
choice — this is the core "structure/flow" contract of the whole POC."""

from consolemvc.controllers.main_controller import MainController


class FakeMainView:
    def __init__(self, choices):
        self._choices = list(choices)
        self.messages = []
        self.invalid_count = 0

    def show_main_menu(self):
        return self._choices.pop(0)

    def show_message(self, msg):
        self.messages.append(msg)

    def show_invalid(self):
        self.invalid_count += 1


class RecordingSubController:
    """Generic stub that records whichever entry method was called."""

    def __init__(self):
        self.calls = 0

    def run_menu(self):
        self.calls += 1

    def show(self):
        self.calls += 1


def _build_controller(main_choices):
    sample_c = RecordingSubController()
    order_c = RecordingSubController()
    approval_c = RecordingSubController()
    monitoring_c = RecordingSubController()
    production_c = RecordingSubController()
    release_c = RecordingSubController()
    view = FakeMainView(main_choices)

    controller = MainController(
        sample_controller=sample_c,
        order_controller=order_c,
        approval_controller=approval_c,
        monitoring_controller=monitoring_c,
        production_controller=production_c,
        release_controller=release_c,
        view=view,
    )
    return controller, {
        "sample": sample_c,
        "order": order_c,
        "approval": approval_c,
        "monitoring": monitoring_c,
        "production": production_c,
        "release": release_c,
        "view": view,
    }


def test_each_menu_choice_dispatches_to_its_controller():
    controller, parts = _build_controller(["1", "2", "3", "4", "5", "6", "0"])

    controller.run()

    assert parts["sample"].calls == 1
    assert parts["order"].calls == 1
    assert parts["approval"].calls == 1
    assert parts["monitoring"].calls == 1
    assert parts["production"].calls == 1
    assert parts["release"].calls == 1


def test_zero_exits_loop_immediately():
    controller, parts = _build_controller(["0"])

    controller.run()

    assert parts["sample"].calls == 0
    assert any("종료" in m for m in parts["view"].messages)


def test_invalid_choice_shows_invalid_and_continues():
    controller, parts = _build_controller(["9", "1", "0"])

    controller.run()

    assert parts["view"].invalid_count == 1
    assert parts["sample"].calls == 1
