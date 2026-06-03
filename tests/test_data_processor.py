import pytest
from data_processor import filter_by_key, group_by, compute_stats, remove_duplicates, normalize

def test_filter_by_key_happy_path():
    data = [
        {"id": 1, "category": "fruit"},
        {"id": 2, "category": "vegetable"},
        {"id": 3, "category": "fruit"},
        {"id": 4, "category": "meat"},
    ]
    result = filter_by_key(data, "category", "fruit")
    assert result == [
        {"id": 1, "category": "fruit"},
        {"id": 3, "category": "fruit"},
    ]

def test_filter_by_key_key_not_present():
    data = [
        {"id": 1, "type": "A"},
        {"id": 2, "type": "B"},
    ]
    result = filter_by_key(data, "missing_key", "any_value")
    assert result == []

def test_filter_by_key_empty_data():
    assert filter_by_key([], "any_key", "any_value") == []

def test_group_by_happy_path():
    data = [
        {"category": "fruit", "name": "apple"},
        {"category": "vegetable", "name": "carrot"},
        {"category": "fruit", "name": "banana"},
        {"category": "vegetable", "name": "lettuce"},
        {"category": "grain", "name": "rice"},
    ]
    result = group_by(data, "category")
    assert set(result.keys()) == {"fruit", "vegetable", "grain"}
    assert result["fruit"] == [
        {"category": "fruit", "name": "apple"},
        {"category": "fruit", "name": "banana"},
    ]
    assert result["vegetable"] == [
        {"category": "vegetable", "name": "carrot"},
        {"category": "vegetable", "name": "lettuce"},
    ]
    assert result["grain"] == [{"category": "grain", "name": "rice"}]

def test_group_by_preserves_order_within_groups():
    data = [
        {"type": 1, "value": "a"},
        {"type": 2, "value": "b"},
        {"type": 1, "value": "c"},
        {"type": 2, "value": "d"},
        {"type": 1, "value": "e"},
    ]
    result = group_by(data, "type")
    assert result[1][0]["value"] == "a"
    assert result[1][1]["value"] == "c"
    assert result[1][2]["value"] == "e"
    assert result[2][0]["value"] == "b"
    assert result[2][1]["value"] == "d"

def test_group_by_missing_key_groups_into_none():
    data = [
        {"id": 1},
        {"id": 2, "group": "A"},
        {"id": 3},
    ]
    result = group_by(data, "group")
    # Items without the key should be grouped under None
    assert None in result
    assert result[None] == [{"id": 1}, {"id": 3}]
    assert result["A"] == [{"id": 2, "group": "A"}]

def test_group_by_empty_input_returns_empty_dict():
    assert group_by([], "any_key") == {}

def test_compute_stats_happy_path():
    numbers = [1, 2, 3, 4, 5]
    result = compute_stats(numbers)
    assert result == {
        "min": 1,
        "max": 5,
        "mean": 3.0,
        "sum": 15,
    }

def test_compute_stats_negative_and_zero():
    numbers = [-10, 0, 10]
    result = compute_stats(numbers)
    assert result["min"] == -10
    assert result["max"] == 10
    assert result["sum"] == 0
    assert result["mean"] == 0.0

def test_compute_stats_raises_on_empty():
    with pytest.raises(ValueError) as exc_info:
        compute_stats([])
    assert "la liste ne peut pas être vide" in str(exc_info.value).lower()

def test_remove_duplicates_basic():
    items = [1, 2, 2, 3, 1, 4]
    result = remove_duplicates(items)
    assert result == [1, 2, 3, 4]

def test_remove_duplicates_all_unique():
    items = ["a", "b", "c"]
    result = remove_duplicates(items)
    assert result == items

def test_remove_duplicates_empty():
    assert remove_duplicates([]) == []

def test_remove_duplicates_unhashable():
    items = [{"key": 1}, {"key": 1}]
    try:
        remove_duplicates(items)
    except TypeError:
        # Expected: set cannot contain unhashable dict objects
        pass
    else:
        assert False, "TypeError was not raised for unhashable items"
