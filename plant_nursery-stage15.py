# === Stage 15: Календарная сетка ===
# Project: PlantNursery
def render_pick_calendar(picking, year, month):
    from calendar import monthrange

    day_names = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    first_weekday = monthrange(year, month)[0]
    total_days = monthrange(year, month)[1]

    header = "Пикировка за {}-й {} {}".format(month, year, day_names[0])
    lines = [header, "-" * len(header)]
    lines.append("  " + " ".join(day_names))

    current_day = first_weekday - 1
    for week in range(1, 6):
        cells = []
        for offset in range(7):
            day = current_day + offset
            if day < 1 or day > total_days:
                cells.append("   ")
            else:
                date = "{}-{:02d}-{:02d}".format(year, month, day)
                note = ""
                for pick in picking:
                    if pick["date"] == date:
                        note = pick["note"]
                cells.append("{:2d}{}".format(day, note))
        lines.append("  " + " ".join(cells))
        current_day += 7

    return "\n".join(lines)


def pick_calendar_from_data(picking, year, month):
    return render_pick_calendar(picking, year, month)
