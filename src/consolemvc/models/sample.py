"""Sample model: data structure + repository (persistence + basic queries).

Schema (agreed across POC teams):
    {id, name, avg_production_time_min, yield, stock}
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

from consolemvc.storage.json_store import load_json, save_json


@dataclass
class Sample:
    id: str
    name: str
    avg_production_time_min: int
    yield_: float
    stock: int

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "avg_production_time_min": self.avg_production_time_min,
            "yield": self.yield_,
            "stock": self.stock,
        }

    @staticmethod
    def from_dict(d: dict) -> "Sample":
        return Sample(
            id=d["id"],
            name=d["name"],
            avg_production_time_min=d["avg_production_time_min"],
            yield_=d["yield"],
            stock=d["stock"],
        )


class SampleRepository:
    """Handles persistence of samples to a JSON file."""

    def __init__(self, path: Path):
        self.path = Path(path)

    def list_all(self) -> List[Sample]:
        raw = load_json(self.path, default=[])
        return [Sample.from_dict(d) for d in raw]

    def save_all(self, samples: List[Sample]) -> None:
        save_json(self.path, [s.to_dict() for s in samples])

    def add(self, sample: Sample) -> Sample:
        samples = self.list_all()
        samples.append(sample)
        self.save_all(samples)
        return sample

    def find_by_id(self, sample_id: str) -> Optional[Sample]:
        for s in self.list_all():
            if s.id == sample_id:
                return s
        return None

    def search_by_name(self, keyword: str) -> List[Sample]:
        keyword = (keyword or "").lower()
        return [s for s in self.list_all() if keyword in s.name.lower()]

    def update_stock(self, sample_id: str, delta: int) -> Optional[Sample]:
        samples = self.list_all()
        updated = None
        for s in samples:
            if s.id == sample_id:
                s.stock += delta
                updated = s
        self.save_all(samples)
        return updated

    def next_id(self) -> str:
        samples = self.list_all()
        return f"S{len(samples) + 1:03d}"
