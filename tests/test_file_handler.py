import pytest
from pathlib import Path
from file_handler import read_json, write_json, read_csv, write_csv

def test_write_csv_happy_path(tmp_path):
    data = [
        {"name": "Alice", "age": "30"},
        {"name": "Bob", "age": "25"},
    ]
    csv_file = tmp_path / "people.csv"
    write_csv(data, str(csv_file))

    # Verify file exists
    assert csv_file.is_file()

    # Verify content (CSV uses CRLF line endings by default)
    lines = csv_file.read_text(encoding="utf-8").splitlines()
    assert lines == ["name,age", "Alice,30", "Bob,25"]

def test_write_csv_empty_data_raises(tmp_path):
    csv_file = tmp_path / "empty.csv"
    try:
        with pytest.raises(ValueError) as exc_info:
            write_csv([], str(csv_file))
    finally:
        # Ensure file was not created
        assert not csv_file.exists()
    assert "Aucune donnée à écrire." in str(exc_info.value)

def test_write_csv_creates_parent_directories(tmp_path):
    nested_dir = tmp_path / "level1" / "level2"
    csv_file = nested_dir / "output.csv"
    data = [{"col": "value"}]

    write_csv(data, str(csv_file))

    # Parent directories should have been created
    assert nested_dir.is_dir()
    # CSV file should exist with correct header and row
    expected_lines = ["col", "value"]
    actual_lines = csv_file.read_text(encoding="utf-8").splitlines()
    assert actual_lines == expected_lines
