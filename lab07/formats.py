def csv_to_records(text):
    lines = text.strip().splitlines()

    if not lines:
        return []

    headers = lines[0].split(",")
    records = []

    for line in lines[1:]:
        values = line.split(",")
        record = {}

        for i in range(len(headers)):
            record[headers[i].strip()] = values[i].strip()

        records.append(record)

    return records


def convert_value(value):
    value = value.strip()

    if value.lower() in ("true", "yes"):
        return True

    if value.lower() in ("false", "no"):
        return False

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value)
    except ValueError:
        return value


def parse_settings(lines):
    result = {}
    current_list = None

    for line in lines:
        line = line.strip()

        # пропускаем пустые строки и комментарии
        if not line or line.startswith("#"):
            continue

        if line.startswith("- "):
            # добавить элемент в текущий список
            value = line[2:].strip()
            result[current_list].append(convert_value(value))
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if value == "":
            result[key] = []
            current_list = key
        else:
            result[key] = convert_value(value)
            current_list = None

    return result


def merge_by_key(rows, extra, key="id"):
    result = []

    for row in rows:
        new_row = {}

        if row.get(key) in extra:
            new_row.update(extra[row[key]])

        new_row.update(row)

        result.append(new_row)

    return result


import json


def records_to_json(records):
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
    )