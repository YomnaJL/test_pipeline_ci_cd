import pytest
from data_processor import filter_by_key, group_by, compute_stats, remove_duplicates, normalize

def test_group_by_happy_path():
    # Prepare a list of dictionaries with a common grouping key
    data = [
        {"id": 1, "type": "fruit", "name": "apple"},
        {"id": 2, "type": "vegetable", "name": "carrot"},
        {"id": 3, "type": "fruit", "name": "banana"},
        {"id": 4, "type": "vegetable", "name": "lettuce"},
        {"id": 5, "type": "grain", "name": "rice"},
    ]

    # Group by the 'type' key
    grouped = group_by(data, "type")

    # Expected structure: each key maps to a list of the original dicts preserving order
    assert set(grouped.keys()) == {"fruit", "vegetable", "grain"}
    assert grouped["fruit"] == [
        {"id": 1, "type": "fruit", "name": "apple"},
        {"id": 3, "type": "fruit", "name": "banana"},
    ]
    assert grouped["vegetable"] == [
        {"id": 2, "type": "vegetable", "name": "carrot"},
        {"id": 4, "type": "vegetable", "name": "lettuce"},
    ]
    assert grouped["grain"] == [
        {"id": 5, "type": "grain", "name": "rice"},
    ]

def test_group_by_missing_key_results_in_none_group():
    # Items where the grouping key is absent or set to None should be grouped under None
    data = [
        {"id": 1, "category": "A"},
        {"id": 2},                         # missing 'category'
        {"id": 3, "category": None},       # explicit None
        {"id": 4, "category": "B"},
        {"id": 5, "category": "A"},
    ]

    grouped = group_by(data, "category")

    # Verify that None key holds both items without a value
    assert None in grouped
    assert grouped[None] == [
        {"id": 2},
        {"id": 3, "category": None},
    ]

    # Verify other groups are correct
    assert grouped["A"] == [
        {"id": 1, "category": "A"},
        {"id": 5, "category": "A"},
    ]
    assert grouped["B"] == [
        {"id": 4, "category": "B"},
    ]

def test_compute_stats_happy_path():
    numbers = [1, 2, 3, 4, 5]
    result = compute_stats(numbers)
    assert result["min"] == 1
    assert result["max"] == 5
    assert result["sum"] == 15
    assert result["mean"] == 3.0

def test_compute_stats_single_element():
    numbers = [42.0]
    result = compute_stats(numbers)
    assert result["min"] == 42.0
    assert result["max"] == 42.0
    assert result["sum"] == 42.0
    assert result["mean"] == 42.0

def test_compute_stats_empty_raises():
    with pytest.raises(ValueError) as exc_info:
        compute_stats([])
    assert "ne peut pas être vide" in str(exc_info.value)
