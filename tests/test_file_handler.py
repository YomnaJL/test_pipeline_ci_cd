import pytest
from pathlib import Path
from file_handler import read_json, write_json, read_csv, write_csv

def test_read_json_happy_path(tmp_path):
    # Create a temporary JSON file with known content
    json_content = '{"key": "value", "numbers": [1, 2, 3]}'
    file_path = tmp_path / "data.json"
    file_path.write_text(json_content, encoding="utf-8")
    # Invoke the function
    result = read_json(str(file_path))
    # Verify that the parsed data matches the original structure
    assert result == {"key": "value", "numbers": [1, 2, 3]}

def test_read_json_file_not_found(tmp_path):
    # Point to a non‑existent file
    missing_path = tmp_path / "does_not_exist.json"
    # Expect a FileNotFoundError with the proper message
    with pytest.raises(FileNotFoundError) as exc_info:
        read_json(str(missing_path))
    assert "Fichier introuvable" in str(exc_info.value)
