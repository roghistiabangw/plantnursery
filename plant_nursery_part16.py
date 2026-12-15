# === Stage 16: Ключевые метрики ===
# Project: PlantNursery
from datetime import date


def _to_date(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value)
    raise ValueError("Дата должна быть строкой в формате YYYY-MM-DD или объектом date")


class BatchMetrics:
    def __init__(self, batches):
        self.batches = list(batches)

    def __iter__(self):
        return iter(self.batches)

    def add(self, batch):
        self.batches.append(batch)
        return self

    def total_seeds(self):
        return sum(b.quantity for b in self.batches)

    def total_batches(self):
        return len(self.batches)

    def average_quantity(self):
        count = self.total_batches()
        if count == 0:
            return 0
        return round(self.total_seeds() / count, 2)

    def max_quantity(self):
        return max((b.quantity for b in self.batches), default=0)

    def min_quantity(self):
        return min((b.quantity for b in self.batches), default=0)

    def total_planted(self):
        return sum(_to_date(b.sowing_date).toordinal() for b in self.batches)

    def average_planted(self):
        count = self.total_batches()
        if count == 0:
            return 0
        return round(self.total_planted() / count)

    def report(self):
        lines = []
        lines.append("Метрики партии")
        lines.append("-" * 40)
        lines.append(f"Партий: {self.total_batches()}")
        lines.append(f"Всего семян: {self.total_seeds()}")
        lines.append(f"Среднее на партию: {self.average_quantity()}")
        lines.append(f"Максимум: {self.max_quantity()}")
        lines.append(f"Минимум: {self.min_quantity()}")
        lines.append(f"Сумма дат посева: {self.total_planted()}")
        lines.append(f"Средняя дата посева: {self.average_planted()}")
        lines.append("-" * 40)
        return "\n".join(lines)


class PickingMetrics:
    def __init__(self, batches):
        self.batches = list(batches)

    def __iter__(self):
        return iter(self.batches)

    def add(self, batch):
        self.batches.append(batch)
        return self

    def total_seeds(self):
        return sum(b.quantity for b in self.batches)

    def total_batches(self):
        return len(self.batches)

    def average_quantity(self):
        count = self.total_batches()
        if count == 0:
            return 0
        return round(self.total_seeds() / count, 2)

    def max_quantity(self):
        return max((b.quantity for b in self.batches), default=0)

    def min_quantity(self):
        return min((b.quantity for b in self.batches), default=0)

    def report(self):
        lines = []
        lines.append("Метрики пикировки")
        lines.append("-" * 40)
        lines.append(f"Партий: {self.total_batches()}")
        lines.append(f"Всего семян: {self.total_seeds()}")
        lines.append(f"Среднее на партию: {self.average_quantity()}")
        lines.append(f"Максимум: {self.max_quantity()}")
        lines.append(f"Минимум: {self.min_quantity()}")
        lines.append("-" * 40)
        return "\n".join(lines)
