from consolemvc.models.sample import Sample, SampleRepository


def test_sample_to_dict_from_dict_roundtrip():
    sample = Sample(id="S001", name="Wafer-A", avg_production_time_min=30, yield_=95.5, stock=10)
    d = sample.to_dict()
    assert d == {
        "id": "S001",
        "name": "Wafer-A",
        "avg_production_time_min": 30,
        "yield": 95.5,
        "stock": 10,
    }
    restored = Sample.from_dict(d)
    assert restored == sample


def test_repository_add_and_list_persists_to_file(tmp_path):
    path = tmp_path / "samples.json"
    repo = SampleRepository(path)

    assert repo.list_all() == []

    s1 = Sample(id=repo.next_id(), name="Wafer-A", avg_production_time_min=30, yield_=95.5, stock=10)
    repo.add(s1)

    assert path.exists()

    # a fresh repository instance reading the same file sees the data
    repo2 = SampleRepository(path)
    all_samples = repo2.list_all()
    assert len(all_samples) == 1
    assert all_samples[0].id == "S001"
    assert all_samples[0].name == "Wafer-A"


def test_repository_next_id_increments(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    assert repo.next_id() == "S001"
    repo.add(Sample(id="S001", name="A", avg_production_time_min=1, yield_=1.0, stock=1))
    assert repo.next_id() == "S002"


def test_repository_find_by_id_and_search_by_name(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=1))
    repo.add(Sample(id="S002", name="Wafer-B", avg_production_time_min=1, yield_=1.0, stock=1))

    assert repo.find_by_id("S002").name == "Wafer-B"
    assert repo.find_by_id("S999") is None

    results = repo.search_by_name("wafer")
    assert len(results) == 2

    results_b = repo.search_by_name("B")
    assert len(results_b) == 1
    assert results_b[0].id == "S002"


def test_repository_update_stock(tmp_path):
    repo = SampleRepository(tmp_path / "samples.json")
    repo.add(Sample(id="S001", name="Wafer-A", avg_production_time_min=1, yield_=1.0, stock=10))

    repo.update_stock("S001", -3)

    assert repo.find_by_id("S001").stock == 7
