import json

import yaml


def parse(data, file_format):
    if file_format == "json":
        return json.loads(data)

    if file_format in ("yml", "yaml"):
        return yaml.safe_load(data)

    raise ValueError(f"Unsupported file format: {file_format}")
