# === Stage 13: Топ записей ===
# Project: PlantNursery
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from functools import total_ordering


@total_ordering
@dataclass(frozen=True, order=True)
class Culture:
    name: str
    sowing_date: date

    def __post_init__(self) -> None:
        if self.sowing_date is None:
            raise ValueError("culture has no sowing date")


@dataclass(frozen=True)
class Batch:
    name: str
    culture: Culture
    quantity: int

    @property
    def sowing_date(self) -> date:
        return self.culture.sowing_date

    def __post_init__(self) -> None:
        if self.quantity < 0:
            raise ValueError("batch quantity must be non-negative")


def top_n(batches: list[Batch], key: str, n: int) -> list[Batch]:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return []
    return sorted(batches, key=lambda batch: getattr(batch, key), reverse=True)[:n]


if __name__ == "__main__":
    seed = date(2024, 3, 1)
    batches = [
        Batch("EarlyTomato", Culture("tomato", seed), quantity=120),
        Batch("LateTomato", Culture("tomato", seed + __import__("datetime").timedelta(days=10)), quantity=95),
        Batch("Pepper", Culture("pepper", seed), quantity=80),
        Batch("Cucumber", Culture("cucumber", seed), quantity=200),
    ]

    print("Top 3 by quantity:")
    for batch in top_n(batches, "quantity", 3):
        print(f"  {batch.name}: {batch.quantity}")

    print("Top 2 by sowing date (latest first):")
    for batch in top_n(batches, "sowing_date", 2):
        print(f"  {batch.name}: {batch.sowing_date}")
