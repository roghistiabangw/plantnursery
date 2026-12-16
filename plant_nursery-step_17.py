# === Stage 17: Взвешенный рейтинг ===
# Project: PlantNursery
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class PartyMetrics:
    name: str
    culture: str
    planted_count: int
    sowing_date: str
    germination_rate: float = 0.0
    survival_rate: float = 0.0
    uniformity: float = 0.0
    health_score: float = 0.0

    def __post_init__(self):
        if self.planted_count > 0:
            self.germination_rate = self.germination_rate / 100.0
            self.survival_rate = self.survival_rate / 100.0
            self.uniformity = self.uniformity / 100.0
            self.health_score = self.health_score / 100.0

    def weighted_score(self, weights: Dict[str, float]) -> float:
        total = 0.0
        weight_sum = 0.0
        for key, weight in weights.items():
            if key == "planted_count":
                value = self.planted_count
            elif key == "germination_rate":
                value = self.germination_rate
            elif key == "survival_rate":
                value = self.survival_rate
            elif key == "uniformity":
                value = self.uniformity
            elif key == "health_score":
                value = self.health_score
            else:
                continue
            weight_sum += weight
            total += value * weight
        if weight_sum == 0:
            return 0.0
        return total / weight_sum


@dataclass
class PartyRanking:
    metrics: List[PartyMetrics] = field(default_factory=list)
    weights: Dict[str, float] = field(default_factory=dict)

    def add_party(self, party: PartyMetrics) -> None:
        self.metrics.append(party)

    def set_weights(self, weights: Dict[str, float]) -> None:
        self.weights = weights

    def rank(self) -> List[PartyMetrics]:
        self.set_weights(self.weights)
        scored = []
        for party in self.metrics:
            score = party.weighted_score(self.weights)
            scored.append((party, score))
        scored.sort(key=lambda item: item[1], reverse=True)
        return [party for party, _ in scored]

    def summary(self) -> Dict[str, object]:
        ranked = self.rank()
        result = {
            "weights": dict(self.weights),
            "ranked": [
                {
                    "name": party.name,
                    "culture": party.culture,
                    "score": round(party.weighted_score(self.weights), 2),
                }
                for party in ranked
            ],
        }
        return result


def demo() -> None:
    metrics = [
        PartyMetrics("Партия А", "томат", 500, "2024-03-01", 90.0, 95.0, 88.0, 92.0),
        PartyMetrics("Партия Б", "перец", 300, "2024-03-05", 75.0, 80.0, 70.0, 85.0),
        PartyMetrics("Партия В", "огурец", 400, "2024-03-03", 98.0, 90.0, 95.0, 96.0),
    ]
    ranking = PartyRanking()
    for party in metrics:
        ranking.add_party(party)
    ranking.set_weights({
        "germination_rate": 0.25,
        "survival_rate": 0.30,
        "uniformity": 0.20,
        "health_score": 0.25,
    })
    print(ranking.summary())


if __name__ == "__main__":
    demo()
