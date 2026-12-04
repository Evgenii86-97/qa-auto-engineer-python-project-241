from pathlib import Path

from gendiff.differ import build_diff
from gendiff.formatters.stylish import format_diff
from gendiff.parser import parse


def generate_diff(first_file, second_file, format_name="stylish"):
    first_file = Path(first_file)
    second_file = Path(second_file)

    first_format = first_file.suffix.lstrip(".").lower()
    second_format = second_file.suffix.lstrip(".").lower()

    first_content = first_file.read_text(encoding="utf-8")
    second_content = second_file.read_text(encoding="utf-8")

    data1 = parse(first_content, first_format)
    data2 = parse(second_content, second_format)

    diff = build_diff(data1, data2)

    if format_name == "stylish":
        return format_diff(diff)

    raise ValueError(f"Unsupported format: {format_name}")
