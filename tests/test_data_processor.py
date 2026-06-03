import pytest
from data_processor import filter_by_key, group_by, compute_stats, remove_duplicates, normalize

def test_normalize_empty():
    with pytest.raises(ValueError):
        normalize([])

def test_normalize_all_equal():
    numbers = [5.0, 5.0, 5.0, 5.0]
    result = normalize(numbers)
    assert result == [0.0, 0.0, 0.0, 0.0]

def test_normalize_happy_path():
    numbers = [10.0, 20.0, 30.0, 40.0]
    result = normalize(numbers)
    min_val = min(numbers)
    max_val = max(numbers)
    expected = [(x - min_val) / (max_val - min_val) for x in numbers]
    assert result == expected

def test_normalize_negative_and_positive():
    numbers = [-5.0, 0.0, 5.0]
    result = normalize(numbers)
    min_val = min(numbers)
    max_val = max(numbers)
    expected = [(x - min_val) / (max_val - min_val) for x in numbers]
    assert result == expected
