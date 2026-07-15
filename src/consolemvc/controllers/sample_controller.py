"""Controller for [1] 시료 관리 (register / list / search)."""

from consolemvc.models.sample import Sample, SampleRepository
from consolemvc.views.sample_view import SampleView


class SampleController:
    def __init__(self, sample_repo: SampleRepository, view: SampleView):
        self.sample_repo = sample_repo
        self.view = view

    def run_menu(self) -> None:
        while True:
            choice = self.view.show_menu()
            if choice == "1":
                self.register()
            elif choice == "2":
                self.list_samples()
            elif choice == "3":
                self.search()
            elif choice == "0":
                return
            else:
                self.view.show_invalid()

    def register(self) -> Sample:
        data = self.view.input_new_sample()
        new_id = self.sample_repo.next_id()
        sample = Sample(id=new_id, **data)
        self.sample_repo.add(sample)
        self.view.show_message(f">> 시료 등록 완료: {sample.id}")
        return sample

    def list_samples(self) -> None:
        samples = self.sample_repo.list_all()
        self.view.show_samples(samples)

    def search(self) -> None:
        keyword = self.view.input_search_keyword()
        results = self.sample_repo.search_by_name(keyword)
        self.view.show_samples(results)
