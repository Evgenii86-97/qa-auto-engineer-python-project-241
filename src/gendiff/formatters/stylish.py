def format_value(value):
    if isinstance(value, bool):
        return str(value).lower()

    if value is None:
        return "null"

    return str(value)

def format_diff(diff):
    lines = ["{"]

    for item in diff:
        key = item["key"]
        status = item["status"]

        if status == "removed":
            lines.append(f"  - {key}: {format_value(item['value'])}")
        elif status == "added":
            lines.append(f"  + {key}: {format_value(item['value'])}")
        elif status == "unchanged":
            lines.append(f"    {key}: {format_value(item['value'])}")
        elif status == "changed":
            lines.append(
                f"  - {key}: {format_value(item['old_value'])}"
            )
            lines.append(
                f"  + {key}: {format_value(item['new_value'])}"
            )

    lines.append("}")

    return "\n".join(lines)
