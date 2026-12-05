def build_diff(data1, data2):
    diff = []

    keys = sorted(set(data1) | set(data2))

    for key in keys:
        if key not in data2:
            diff.append({
                "key": key,
                "status": "removed",
                "value": data1[key],
            })
        elif key not in data1:
            diff.append({
                "key": key,
                "status": "added",
                "value": data2[key],
            })
        elif (
            isinstance(data1[key], bool) == isinstance(data2[key], bool)
            and data1[key] == data2[key]
        ):
            diff.append({
                "key": key,
                "status": "unchanged",
                "value": data1[key],
            })
        else:
            diff.append({
                "key": key,
                "status": "changed",
                "old_value": data1[key],
                "new_value": data2[key],
            })

    return diff
