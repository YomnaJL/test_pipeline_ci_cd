import pytest
import json
from pathlib import Path
from file_handler import read_json, write_json, read_csv, write_csv

def test_read_json_happy_path(tmp_path):
    data = {"key": "value", "list": [1, 2, 3]}
    file_path = tmp_path / "sample.json"
    file_path.write_text(json.dumps(data), encoding="utf-8")
    result = read_json(str(file_path))
    assert result == data

def test_read_json_file_not_found(tmp_path):
    missing_path = tmp_path / "does_not_exist.json"
    with pytest.raises(FileNotFoundError) as exc_info:
        read_json(str(missing_path))
    assert str(missing_path) in str(exc_info.value)

def test_write_json_happy_path_default_indent(tmp_path):
    """Write a dict containing non‑ASCII characters with default indent and verify content."""
    data = {"café": "éclair", "numbers": [1, 2, 3]}
    file_path = tmp_path / "nested" / "sample.json"
    write_json(data, str(file_path))
    assert file_path.is_file(), "JSON file should be created"
    # Load back the JSON using the stdlib json module without an explicit import
    json_mod = __import__("json")
    with open(file_path, "r", encoding="utf-8") as f:
        loaded = json_mod.load(f)
    assert loaded == data, "Loaded JSON should match the original data"
    # Ensure the non‑ASCII characters are written exactly (ensure_ascii=False)
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    assert "éclair" in text, "Non‑ASCII characters must be preserved in the file"

def test_write_json_custom_indent(tmp_path):
    """Write a simple dict with a custom indent and verify the formatting."""
    data = {"key": "value"}
    file_path = tmp_path / "custom_indent.json"
    write_json(data, str(file_path), indent=4)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    # The formatted JSON should use 4 spaces for indentation
    lines = [ln.rstrip() for ln in content.splitlines() if ln.strip()]
    assert lines[0] == "{"
    assert lines[1].startswith(" " * 4 + '"key"'), "Second line should be indented with 4 spaces"
    assert lines[-1] == "}", "Last line should close the JSON object"

def test_write_json_creates_parent_directories(tmp_path):
    """Ensure that missing parent directories are created automatically."""
    data = [10, 20, 30]
    deep_path = tmp_path / "lvl1" / "lvl2" / "lvl3" / "output.json"
    write_json(data, str(deep_path))
    # The directory hierarchy must exist
    assert deep_path.parent.is_dir(), "Parent directories should be created"
    # Verify file content
    json_mod = __import__("json")
    with open(deep_path, "r", encoding="utf-8") as f:
        loaded = json_mod.load(f)
    assert loaded == data, "File should contain the JSON representation of the data"

def test_read_csv_happy_path(tmp_path):
    # Create a temporary CSV file with a header and two rows
    csv_file = tmp_path / "data.csv"
    csv_content = "name,age,city\nAlice,30,Paris\nBob,25,London\n"
    csv_file.write_text(csv_content, encoding="utf-8")

    # Call the function under test
    result = read_csv(str(csv_file))

    # Expected list of dictionaries (all values are strings)
    expected = [
        {"name": "Alice", "age": "30", "city": "Paris"},
        {"name": "Bob", "age": "25", "city": "London"},
    ]

    assert result == expected

def test_read_csv_file_not_found(tmp_path):
    # Define a path that does not exist
    missing_file = tmp_path / "does_not_exist.csv"

    # Ensure the file truly does not exist
    assert not missing_file.exists()

    # Expect FileNotFoundError with the correct message
    with pytest.raises(FileNotFoundError) as exc_info:
        read_csv(str(missing_file))

    assert str(exc_info.value) == f"Fichier introuvable : {missing_file}"

def test_read_csv_empty_file(tmp_path):
    # Create an empty CSV file (no header)
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("", encoding="utf-8")

    # An empty CSV should result in an empty list (DictReader yields no rows)
    result = read_csv(str(empty_file))
    assert result == []
