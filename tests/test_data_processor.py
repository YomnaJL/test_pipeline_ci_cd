"""
tests/test_data_processor.py - Tests unitaires pour data_processor.py
"""
import pytest
from data_processor import (
    filter_by_key,
    group_by,
    compute_stats,
    remove_duplicates,
    normalize,
)

SAMPLE_DATA = [
    {"name": "Alice", "role": "admin", "age": 30},
    {"name": "Bob", "role": "user", "age": 25},
    {"name": "Charlie", "role": "user", "age": 35},
    {"name": "Diana", "role": "admin", "age": 28},
]


class TestFilterByKey:
    def test_filter_admins(self):
        result = filter_by_key(SAMPLE_DATA, "role", "admin")
        assert len(result) == 2
        assert all(r["role"] == "admin" for r in result)

    def test_filter_no_match(self):
        result = filter_by_key(SAMPLE_DATA, "role", "superuser")
        assert result == []

    def test_filter_empty_list(self):
        assert filter_by_key([], "role", "admin") == []


class TestGroupBy:
    def test_group_by_role(self):
        result = group_by(SAMPLE_DATA, "role")
        assert set(result.keys()) == {"admin", "user"}
        assert len(result["admin"]) == 2
        assert len(result["user"]) == 2

    def test_group_by_missing_key(self):
        result = group_by(SAMPLE_DATA, "nonexistent")
        assert None in result
        assert len(result[None]) == len(SAMPLE_DATA)


class TestComputeStats:
    def test_basic_stats(self):
        stats = compute_stats([1, 2, 3, 4, 5])
        assert stats["min"] == 1
        assert stats["max"] == 5
        assert stats["mean"] == 3.0
        assert stats["sum"] == 15

    def test_single_element(self):
        stats = compute_stats([42])
        assert stats["min"] == stats["max"] == stats["mean"] == 42

    def test_empty_list_raises(self):
        with pytest.raises(ValueError):
            compute_stats([])

    def test_negative_numbers(self):
        stats = compute_stats([-5, -1, -3])
        assert stats["min"] == -5
        assert stats["max"] == -1


class TestRemoveDuplicates:
    def test_removes_dupes(self):
        assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_preserves_order(self):
        assert remove_duplicates([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_no_dupes(self):
        assert remove_duplicates([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert remove_duplicates([]) == []


class TestNormalize:
    def test_basic_normalization(self):
        result = normalize([0, 5, 10])
        assert result == pytest.approx([0.0, 0.5, 1.0])

    def test_all_same_values(self):
        result = normalize([7, 7, 7])
        assert result == [0.0, 0.0, 0.0]

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            normalize([])
