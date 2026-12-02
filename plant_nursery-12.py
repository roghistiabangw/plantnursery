# === Stage 12: Аномальные значения ===
# Project: PlantNursery
from statistics import mean, stdev


def detect_anomalies(values, threshold_multiplier=2.0):
    """Выявляет аномальные значения числового поля партии простым
    статистическим методом: отклонение больше порога, кратного
    среднеквадратичному отклонению от среднего значения."""
    if values is None or len(values) < 2:
        return []

    average = mean(values)
    spread = stdev(values)

    if spread == 0:
        return []

    lower_bound = average - threshold_multiplier * spread
    upper_bound = average + threshold_multiplier * spread

    anomalies = [
        value
        for value in values
        if value < lower_bound or value > upper_bound
    ]

    return sorted(anomalies)


def find_anomalous_batches(parties, field, threshold_multiplier=2.0):
    """Применяет метод обнаружения аномалий к числовому полю партии
    и возвращает список партий с аномальным значением."""
    field_values = [party.get(field) for party in parties]
    field_values = [value for value in field_values if value is not None]

    if len(field_values) < 2:
        return []

    anomalies = detect_anomalies(field_values, threshold_multiplier)

    return [party for party in parties if party.get(field) in anomalies]


def mark_anomalous_batches(parties, field, threshold_multiplier=2.0):
    """Проставляет у партий с аномальным значением числового поля
    специальное значение, помечающее партию как подозрительную."""
    field_values = [party.get(field) for party in parties]
    field_values = [value for value in field_values if value is not None]

    if len(field_values) < 2:
        return parties

    anomalies = detect_anomalies(field_values, threshold_multiplier)
    anomaly_set = set(anomalies)

    for party in parties:
        value = party.get(field)
        if value is not None and value in anomaly_set:
            party["аномалия"] = True

    return parties
