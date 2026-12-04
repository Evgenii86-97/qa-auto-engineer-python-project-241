from pathlib import Path

from gendiff import generate_diff


def test_generate_diff():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.json"
    file2 = test_data / "file2.json"
    expected_file = test_data / "expected.txt"

    expected = expected_file.read_text(encoding="utf-8").strip()

    result = generate_diff(file1, file2)

    assert result == expected

def test_generate_diff_yaml():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.yml"
    file2 = test_data / "file2.yml"
    expected_file = test_data / "expected_yaml.txt"

    expected = expected_file.read_text(encoding="utf-8").strip()

    result = generate_diff(file1, file2)

    assert result == expected

def test_generate_diff_yaml_extension():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.yaml"
    file2 = test_data / "file2.yaml"
    expected_file = test_data / "expected_yaml.txt"

    expected = expected_file.read_text(encoding="utf-8").strip()

    result = generate_diff(file1, file2)

    assert result == expected
