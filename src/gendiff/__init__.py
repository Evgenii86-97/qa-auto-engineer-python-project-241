from pathlib import Path

from gendiff.differ import build_diff
from gendiff.formatters.json import format_diff as format_json
from gendiff.formatters.plain import format_diff as format_plain
from gendiff.formatters.stylish import format_diff as format_stylish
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

    formatters = {
        "stylish": format_stylish,
        "plain": format_plain,
	"json": format_json,
    }

    if format_name not in formatters:
        raise ValueError(f"Unsupported format: {format_name}")

    return formatters[format_name](diff)
