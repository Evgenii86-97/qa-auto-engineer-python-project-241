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

def test_generate_diff_plain_json():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.json"
    file2 = test_data / "file2.json"

    expected = """Property 'follow' was removed
Property 'proxy' was removed
Property 'timeout' was updated. From 50 to 20
Property 'verbose' was added with value: true"""

    result = generate_diff(file1, file2, "plain")

    assert result == expected

def test_generate_diff_plain_yaml():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.yml"
    file2 = test_data / "file2.yml"

    expected = """Property 'follow' was removed
Property 'proxy' was removed
Property 'timeout' was updated. From 50 to 20
Property 'verbose' was added with value: true"""

    result = generate_diff(file1, file2, "plain")

    assert result == expected

def test_generate_diff_plain_value_formats(tmp_path):
    file1 = tmp_path / "before.json"
    file2 = tmp_path / "after.json"

    file1.write_text(
        '{"name": "old", "active": false}',
        encoding="utf-8",
    )
    file2.write_text(
        '{"name": "new", "enabled": true, "empty": null}',
        encoding="utf-8",
    )

    expected = """Property 'active' was removed
Property 'empty' was added with value: null
Property 'enabled' was added with value: true
Property 'name' was updated. From 'old' to 'new'"""

    result = generate_diff(file1, file2, "plain")

    assert result == expected

def test_generate_diff_json_json():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.json"
    file2 = test_data / "file2.json"

    expected = """[
    {
        "key": "description",
        "status": "unchanged",
        "value": null
    },
    {
        "key": "follow",
        "status": "removed",
        "value": false
    },
    {
        "key": "host",
        "status": "unchanged",
        "value": "hexlet.io"
    },
    {
        "key": "proxy",
        "status": "removed",
        "value": "123.234.53.22"
    },
    {
        "key": "timeout",
        "status": "changed",
        "old_value": 50,
        "new_value": 20
    },
    {
        "key": "verbose",
        "status": "added",
        "value": true
    }
]"""

    result = generate_diff(file1, file2, "json")

    assert result == expected

def test_generate_diff_json_yaml():
    test_data = Path(__file__).parent / "test_data"

    file1 = test_data / "file1.yml"
    file2 = test_data / "file2.yml"

    expected = """[
    {
        "key": "follow",
        "status": "removed",
        "value": false
    },
    {
        "key": "host",
        "status": "unchanged",
        "value": "hexlet.io"
    },
    {
        "key": "proxy",
        "status": "removed",
        "value": "123.234.53.22"
    },
    {
        "key": "timeout",
        "status": "changed",
        "old_value": 50,
        "new_value": 20
    },
    {
        "key": "verbose",
        "status": "added",
        "value": true
    }
]"""

    result = generate_diff(file1, file2, "json")

    assert result == expected
