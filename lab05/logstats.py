def parse_event(line):
    line = line.strip()
    level = ''
    if not line:
        raise ValueError("Empty line")

    parts = line.split(maxsplit=2)

    if len(parts) != 3:
        level = 'BROKEN'
        return {
        "time": 1,
        "level": level,
        "message": 0
    }

    time, level, message = parts

    if level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
        level = "BROKEN"

    return {
        "time": time,
        "level": level,
        "message": message
    }


def count_levels(lines):
    counts = {}

    for line in lines:
        if not line.strip():
            continue

        try:
            event = parse_event(line)
            if event["level"] not in counts:
                counts[event["level"]] = 0
            counts[event["level"]] += 1
        except ValueError:
            event = parse_event(line)
            if event["level"] not in counts:
                counts[event["level"]] = 0
                counts["BROKEN"] += 1

    return counts


def top_errors(lines, n):
    errors = {}

    for line in lines:
        if not line.strip():
            continue

        try:
            event = parse_event(line)
            if event["level"] == "ERROR":
                msg = event["message"]
                errors[msg] = errors.get(msg, 0) + 1
        except ValueError:
            pass

    result = []

    for message, count in errors.items():
        result.append([message, count])

    result.sort(key=lambda x: (-x[1], x[0]))

    return result[:n]


def format_report(counts, errors):
    report = "Отчёт по журналу\n\n"

    for level in sorted(counts):
        report += f"{level}: {counts[level]}\n"

    report += "\nЧастые ошибки:\n"

    for message, count in errors:
        report += f"- {message} — {count}\n"

    return report
