import json


def read_file(filepath):
    with open(filepath, encoding="utf-8") as file:
        return json.load(file)


def format_value(value):
    if isinstance(value, bool):
        return str(value).lower()

    if value is None:
        return "null"

    return str(value)


def generate_diff(first_file, second_file):
    data1 = read_file(first_file)
    data2 = read_file(second_file)

    keys = sorted(set(data1) | set(data2))

    lines = ["{"]

    for key in keys:
        if key not in data2:
            lines.append(f"  - {key}: {format_value(data1[key])}")
        elif key not in data1:
            lines.append(f"  + {key}: {format_value(data2[key])}")
        elif data1[key] == data2[key]:
            lines.append(f"    {key}: {format_value(data1[key])}")
        else:
            lines.append(f"  - {key}: {format_value(data1[key])}")
            lines.append(f"  + {key}: {format_value(data2[key])}")

    lines.append("}")

    return "\n".join(lines)
