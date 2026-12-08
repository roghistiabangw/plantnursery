# === Stage 14: Текстовая гистограмма ===
# Project: PlantNursery
from collections import Counter


def build_histogram(rows):
    counts = Counter(row.get("количество", 0))
    max_count = max(counts.values(), default=0)
    if max_count == 0:
        return "Нет данных для построения гистограммы."
    width = 40
    lines = []
    for value in sorted(counts):
        bar_len = int(width * counts[value] / max_count)
        label = f"количество={value:>5}"
        lines.append(f"{label} | {'#' * bar_len}")
    return "\n".join(lines)


def print_histogram(rows):
    print(build_histogram(rows))


if __name__ == "__main__":
    data = [
        {"название": "Партия 1", "культура": "томат", "количество": 5},
        {"название": "Партия 2", "культура": "перец", "количество": 3},
        {"название": "Партия 3", "культура": "огурец", "количество": 3},
        {"название": "Партия 4", "культура": "баклажан", "количество": 5},
        {"название": "Партия 5", "культура": "фасоль", "количество": 2},
    ]
    print_histogram(data)
