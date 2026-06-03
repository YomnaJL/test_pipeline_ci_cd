"""
tests/test_utils.py - Tests unitaires pour utils.py
"""
import pytest
from utils import add, subtract, multiply, divide, is_palindrome, flatten


class TestArithmetic:
    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -4) == -5

    def test_add_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_subtract(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_result(self):
        assert subtract(3, 7) == -4

    def test_multiply(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(99, 0) == 0

    def test_divide_normal(self):
        assert divide(10, 2) == 5.0

    def test_divide_float_result(self):
        assert divide(7, 2) == pytest.approx(3.5)

    def test_divide_by_zero_raises(self):
        with pytest.raises(ValueError, match="Division par zéro impossible"):
            divide(5, 0)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("radar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_palindrome_with_spaces(self):
        assert is_palindrome("never odd or even") is True

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_single_char(self):
        assert is_palindrome("a") is True

    def test_empty_string(self):
        assert is_palindrome("") is True


class TestFlatten:
    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_one_level_nested(self):
        assert flatten([1, [2, 3], 4]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", "b"], [True]]) == [1, "a", "b", True]
