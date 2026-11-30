# === Stage 11: Недельный отчёт ===
# Project: PlantNursery
from datetime import datetime, timedelta


def _parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def _format_date(value):
    return value.strftime("%Y-%m-%d") if isinstance(value, datetime) else value


def _stage_days(sowing_date, today):
    if not sowing_date:
        return "-"
    return max(0, (today - _parse_date(sowing_date)).days)


def _growth_status(sowing_date, today):
    if not sowing_date:
        return "-"
    days = (today - _parse_date(sowing_date)).days
    if days < 0:
        return "не посеяна"
    if days <= 7:
        return "посев"
    if days <= 14:
        return "пикировка"
    if days <= 28:
        return "закалка"
    return "высадка"


def _format_batch(batch, today):
    label = batch.get("название", "-")
    culture = batch.get("культура", "-")
    quantity = batch.get("количество", 0)
    sowing = _format_date(batch.get("дата посева"))
    stages = _stage_days(sowing, today)
    status = _growth_status(sowing, today)
    return f"{label}\t{culture}\t{quantity}\t{sowing}\t{stages} дн.\t{status}"


def _format_picking(picking, today):
    label = picking.get("название", "-")
    batch = picking.get("партия", "-")
    count = picking.get("количество", 0)
    date = _format_date(picking.get("дата"))
    return f"{label}\t{batch}\t{count}\t{date}"


def weekly_report(batches, pickings, today=None):
    if today is None:
        today = datetime.now().date()
    headers = ("Партии", "Пикировки")
    batch_rows = [_format_batch(b, today) for b in batches]
    picking_rows = [_format_picking(p, today) for p in pickings]

    report = ["Недельный отчёт по партам и пикировкам", f"на {today}"]
    report.append("\t".join(headers))
    report.append("\t".join(["-" * len(h) for h in headers]))

    for row in batch_rows:
        report.append("\t".join(["-" * 60 for _ in range(len(headers))]))
        report.append(row)

    for row in picking_rows:
        report.append("\t".join(["-" * 60 for _ in range(len(headers))]))
        report.append(row)

    total_batches = len(batch_rows)
    total_picking = len(picking_rows)
    report.append("")
    report.append(f"Всего партий: {total_batches}")
    report.append(f"Всего пикировок: {total_picking}")
    return "\n".join(report)


def save_report(report, filename="weekly_report.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)
