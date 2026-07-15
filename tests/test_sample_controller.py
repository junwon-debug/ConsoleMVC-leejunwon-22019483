"""Verifies that SampleController drives Model + View correctly, without
touching any real console input/output (View is stubbed)."""

from consolemvc.controllers.sample_controller import SampleController
from consolemvc.models.sample import Sample, SampleRepository


class FakeSampleView:
    """Records what was shown, and feeds scripted input back to the
    controller — this stands in for the real console SampleView."""

    def __init__(self, menu_choices, new_sample_data=None, search_keyword=None):
        self._menu_choices = list(menu_choices)
        self._new_sample_data = new_sample_data
        self._search_keyword = search_keyword
        self.messages = []
        self.shown_samples = None

    def show_menu(self):
        return self._menu_choices.pop(0)

    def input_new_sample(self):
        return self._new_sample_data

    def input_search_keyword(self):
        return self._search_keyword

    def show_samples(self, samples):
        self.shown_samples = samples

    def show_message(self, msg):
        self.messages.append(msg)

    def show_invalid(self):
        self.messages.append("INVALID")


def test_register_flow_adds_sample_and_reports_success(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    view = FakeSampleView(
        menu_choices=["1", "0"],
        new_sample_data={
            "name": "Wafer-A",
            "avg_production_time_min": 30,
            "yield_": 95.0,
            "stock": 5,
        },
    )
    controller = SampleController(repo, view)

    controller.run_menu()

    samples = repo.list_all()
    assert len(samples) == 1
    assert samples[0].id == "S001"
    assert any("등록 완료" in m for m in view.messages)


def test_list_flow_shows_all_samples(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=1))
    view = FakeSampleView(menu_choices=["2", "0"])
    controller = SampleController(repo, view)

    controller.run_menu()

    assert view.shown_samples is not None
    assert len(view.shown_samples) == 1


def test_search_flow_filters_by_keyword(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=1))
    repo.add(Sample(id="S002", name="Chip-B", avg_production_time_min=1, yield_=1.0, stock=1))
    view = FakeSampleView(menu_choices=["3", "0"], search_keyword="wafer")
    controller = SampleController(repo, view)

    controller.run_menu()

    assert len(view.shown_samples) == 1
    assert view.shown_samples[0].id == "S001"


def test_invalid_choice_reports_invalid_then_exits(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    view = FakeSampleView(menu_choices=["9", "0"])
    controller = SampleController(repo, view)

    controller.run_menu()

    assert "INVALID" in view.messages
