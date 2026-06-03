"""
tests/test_file_handler.py - Tests unitaires pour file_handler.py
"""
import json
import pytest
from pathlib import Path
from file_handler import read_json, write_json, read_csv, write_csv


@pytest.fixture
def tmp_dir(tmp_path):
    """Fournit un répertoire temporaire pour les tests."""
    return tmp_path


class TestJSON:
    def test_write_and_read_json(self, tmp_dir):
        filepath = str(tmp_dir / "data.json")
        data = {"name": "Alice", "age": 30, "tags": ["python", "dev"]}
        write_json(data, filepath)
        result = read_json(filepath)
        assert result == data

    def test_read_json_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_json(str(tmp_dir / "missing.json"))

    def test_write_json_creates_dirs(self, tmp_dir):
        filepath = str(tmp_dir / "nested" / "deep" / "data.json")
        write_json({"key": "value"}, filepath)
        assert Path(filepath).exists()

    def test_read_json_list(self, tmp_dir):
        filepath = str(tmp_dir / "list.json")
        data = [1, 2, 3]
        write_json(data, filepath)
        assert read_json(filepath) == [1, 2, 3]


class TestCSV:
    SAMPLE = [
        {"name": "Alice", "age": "30", "city": "Paris"},
        {"name": "Bob", "age": "25", "city": "Lyon"},
    ]

    def test_write_and_read_csv(self, tmp_dir):
        filepath = str(tmp_dir / "data.csv")
        write_csv(self.SAMPLE, filepath)
        result = read_csv(filepath)
        assert result == self.SAMPLE

    def test_read_csv_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_csv(str(tmp_dir / "missing.csv"))

    def test_write_csv_empty_raises(self, tmp_dir):
        with pytest.raises(ValueError):
            write_csv([], str(tmp_dir / "empty.csv"))

    def test_csv_preserves_columns(self, tmp_dir):
        filepath = str(tmp_dir / "cols.csv")
        write_csv(self.SAMPLE, filepath)
        result = read_csv(filepath)
        assert list(result[0].keys()) == ["name", "age", "city"]
