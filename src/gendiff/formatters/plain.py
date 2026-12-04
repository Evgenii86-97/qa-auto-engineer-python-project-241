def format_value(value):
    if isinstance(value, str):
        return f"'{value}'"

    if isinstance(value, bool):
        return str(value).lower()

    if value is None:
        return "null"

    return str(value)

def format_diff(diff):
    lines = []

    for item in diff:
        key = item["key"]
        status = item["status"]

        if status == "removed":
            lines.append(f"Property '{key}' was removed")

        elif status == "added":
            value = format_value(item["value"])
            lines.append(
                f"Property '{key}' was added with value: {value}"
            )

        elif status == "changed":
            old_value = format_value(item["old_value"])
            new_value = format_value(item["new_value"])
            lines.append(
                f"Property '{key}' was updated. "
                f"From {old_value} to {new_value}"
            )

    return "\n".join(lines)
