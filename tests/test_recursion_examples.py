"""Comprehensive test suite for recursion implementations."""

import pytest
from recursion_examples import (
    # Basic
    factorial, fibonacci, power, sum_digits, count_down,
    # String operations
    reverse_string, is_palindrome, print_suffixes, count_chars,
    # Mathematical
    gcd, sum_range, product_range, exponential_growth,
    # List operations
    sum_list, find_max, count_occurrences, flatten_list,
    # Advanced
    tower_of_hanoi, generate_subsets, permutations, binary_search_recursive,
)
from recursion_examples.basic import fibonacci_memo, count_up
from recursion_examples.string_operations import string_length, remove_char
from recursion_examples.mathematical import sum_series, multiply, lcm
from recursion_examples.list_operations import (
    find_min, reverse_list, is_sorted, list_contains
)
from recursion_examples.advanced import merge_sort, quick_sort, combinations


# ============================================================================
# Basic Recursion Tests
# ============================================================================

class TestFactorial:
    """Test factorial function."""

    def test_base_cases(self):
        assert factorial(0) == 1
        assert factorial(1) == 1

    def test_small_values(self):
        assert factorial(5) == 120
        assert factorial(10) == 3628800

    def test_negative_raises_error(self):
        with pytest.raises(ValueError):
            factorial(-1)


class TestFibonacci:
    """Test fibonacci function."""

    def test_base_cases(self):
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1

    def test_sequence(self):
        assert fibonacci(2) == 1
        assert fibonacci(5) == 5
        assert fibonacci(10) == 55

    def test_negative_raises_error(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_fibonacci_memo(self):
        assert fibonacci_memo(10) == 55
        assert fibonacci_memo(20) == 6765


class TestPower:
    """Test power function."""

    def test_zero_exponent(self):
        assert power(5, 0) == 1
        assert power(100, 0) == 1

    def test_positive_exponent(self):
        assert power(2, 3) == 8
        assert power(5, 2) == 25

    def test_float_base(self):
        assert power(2.5, 3) == 15.625

    def test_negative_exponent_raises_error(self):
        with pytest.raises(ValueError):
            power(2, -1)


class TestSumDigits:
    """Test sum_digits function."""

    def test_single_digit(self):
        assert sum_digits(0) == 0
        assert sum_digits(5) == 5

    def test_multiple_digits(self):
        assert sum_digits(123) == 6
        assert sum_digits(9876) == 30

    def test_negative_number(self):
        assert sum_digits(-123) == 6


class TestCountDown:
    """Test count_down function."""

    def test_base_case(self):
        assert count_down(1) == [1]

    def test_countdown_sequence(self):
        assert count_down(5) == [5, 4, 3, 2, 1]

    def test_zero_or_negative(self):
        assert count_down(0) == []
        assert count_down(-5) == []

    def test_count_up(self):
        assert count_up(5) == [1, 2, 3, 4, 5]


# ============================================================================
# String Operations Tests
# ============================================================================

class TestReverseString:
    """Test reverse_string function."""

    def test_empty_string(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_multiple_chars(self):
        assert reverse_string("hello") == "olleh"
        assert reverse_string("Python") == "nohtyP"


class TestIsPalindrome:
    """Test is_palindrome function."""

    def test_empty_and_single(self):
        assert is_palindrome("") is True
        assert is_palindrome("a") is True

    def test_palindromes(self):
        assert is_palindrome("racecar") is True
        assert is_palindrome("level") is True

    def test_non_palindromes(self):
        assert is_palindrome("hello") is False
        assert is_palindrome("python") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True
        assert is_palindrome("A man a plan a canal Panama") is True


class TestPrintSuffixes:
    """Test print_suffixes function."""

    def test_empty_string(self):
        assert print_suffixes("") == [""]

    def test_short_string(self):
        result = print_suffixes("abc")
        assert result == ["", "c", "bc", "abc"]


class TestCountChars:
    """Test count_chars function."""

    def test_empty_string(self):
        assert count_chars("", 'a') == 0

    def test_occurrences(self):
        assert count_chars("hello", 'l') == 2
        assert count_chars("Mississippi", 's') == 4

    def test_not_found(self):
        assert count_chars("hello", 'z') == 0

    def test_invalid_char(self):
        with pytest.raises(ValueError):
            count_chars("hello", "ll")


# ============================================================================
# Mathematical Tests
# ============================================================================

class TestGCD:
    """Test gcd function."""

    def test_one_zero(self):
        assert gcd(0, 5) == 5
        assert gcd(5, 0) == 5

    def test_common_divisors(self):
        assert gcd(45, 15) == 15
        assert gcd(100, 10) == 10
        assert gcd(55, 20) == 5

    def test_coprime(self):
        assert gcd(17, 19) == 1


class TestSumRange:
    """Test sum_range function."""

    def test_single_value(self):
        assert sum_range(5, 5) == 5

    def test_range(self):
        assert sum_range(1, 5) == 15
        assert sum_range(5, 10) == 45

    def test_invalid_range(self):
        assert sum_range(10, 5) == 0


class TestProductRange:
    """Test product_range function."""

    def test_single_value(self):
        assert product_range(5, 5) == 5

    def test_range(self):
        assert product_range(1, 5) == 120
        assert product_range(3, 5) == 60


class TestExponentialGrowth:
    """Test exponential_growth function."""

    def test_threshold_exceeded(self):
        assert exponential_growth(7) == 2

    def test_doubling_pattern(self):
        assert exponential_growth(5) == 4
        assert exponential_growth(3) == 8
        assert exponential_growth(1) == 16


# ============================================================================
# List Operations Tests
# ============================================================================

class TestSumList:
    """Test sum_list function."""

    def test_empty_list(self):
        assert sum_list([]) == 0

    def test_single_element(self):
        assert sum_list([5]) == 5

    def test_multiple_elements(self):
        assert sum_list([1, 2, 3, 4, 5]) == 15

    def test_float_elements(self):
        assert sum_list([1.5, 2.5, 3.0]) == 7.0


class TestFindMax:
    """Test find_max function."""

    def test_empty_list_raises_error(self):
        with pytest.raises(ValueError):
            find_max([])

    def test_single_element(self):
        assert find_max([5]) == 5

    def test_multiple_elements(self):
        assert find_max([3, 7, 2, 9, 1]) == 9

    def test_find_min(self):
        assert find_min([3, 7, 2, 9, 1]) == 1


class TestCountOccurrences:
    """Test count_occurrences function."""

    def test_empty_list(self):
        assert count_occurrences([], 5) == 0

    def test_not_found(self):
        assert count_occurrences([1, 2, 3], 5) == 0

    def test_multiple_occurrences(self):
        assert count_occurrences([1, 2, 3, 2, 4, 2], 2) == 3


class TestFlattenList:
    """Test flatten_list function."""

    def test_empty_list(self):
        assert flatten_list([]) == []

    def test_flat_list(self):
        assert flatten_list([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten_list([1, [2, 3], 4]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten_list([[1, 2], [3, [4, 5]], 6]) == [1, 2, 3, 4, 5, 6]


# ============================================================================
# Advanced Recursion Tests
# ============================================================================

class TestTowerOfHanoi:
    """Test tower_of_hanoi function."""

    def test_zero_disks(self):
        assert tower_of_hanoi(0) == []

    def test_one_disk(self):
        assert tower_of_hanoi(1) == [('A', 'C')]

    def test_two_disks(self):
        moves = tower_of_hanoi(2)
        assert len(moves) == 3
        assert moves == [('A', 'B'), ('A', 'C'), ('B', 'C')]

    def test_three_disks(self):
        moves = tower_of_hanoi(3)
        assert len(moves) == 7


class TestGenerateSubsets:
    """Test generate_subsets function."""

    def test_empty_list(self):
        assert generate_subsets([]) == [[]]

    def test_single_element(self):
        result = generate_subsets([1])
        assert len(result) == 2
        assert [] in result and [1] in result

    def test_multiple_elements(self):
        result = generate_subsets([1, 2, 3])
        assert len(result) == 8


class TestPermutations:
    """Test permutations function."""

    def test_empty_list(self):
        assert permutations([]) == [[]]

    def test_single_element(self):
        assert permutations([1]) == [[1]]

    def test_two_elements(self):
        result = permutations([1, 2])
        assert len(result) == 2
        assert [1, 2] in result and [2, 1] in result

    def test_three_elements(self):
        result = permutations([1, 2, 3])
        assert len(result) == 6


class TestBinarySearchRecursive:
    """Test binary_search_recursive function."""

    def test_empty_list(self):
        assert binary_search_recursive([], 5) == -1

    def test_found(self):
        assert binary_search_recursive([1, 2, 3, 4, 5], 3) == 2
        assert binary_search_recursive([1, 2, 3, 4, 5], 1) == 0
        assert binary_search_recursive([1, 2, 3, 4, 5], 5) == 4

    def test_not_found(self):
        assert binary_search_recursive([1, 2, 3, 4, 5], 6) == -1
        assert binary_search_recursive([1, 2, 3, 4, 5], 0) == -1


class TestSortingAlgorithms:
    """Test merge_sort and quick_sort functions."""

    def test_merge_sort_empty(self):
        assert merge_sort([]) == []

    def test_merge_sort(self):
        assert merge_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]

    def test_quick_sort_empty(self):
        assert quick_sort([]) == []

    def test_quick_sort(self):
        assert quick_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]


class TestCombinations:
    """Test combinations function."""

    def test_zero_elements(self):
        assert combinations([1, 2, 3], 0) == [[]]

    def test_single_element(self):
        result = combinations([1, 2, 3], 1)
        assert len(result) == 3

    def test_two_elements(self):
        result = combinations([1, 2, 3], 2)
        assert len(result) == 3
        assert sorted(result) == [[1, 2], [1, 3], [2, 3]]


# ============================================================================
# Additional Helper Tests
# ============================================================================

class TestAdditionalHelpers:
    """Test additional helper functions."""

    def test_string_length(self):
        assert string_length("") == 0
        assert string_length("hello") == 5

    def test_remove_char(self):
        assert remove_char("hello", 'l') == "heo"
        assert remove_char("aaa", 'a') == ""

    def test_sum_series(self):
        assert sum_series(5) == 15
        assert sum_series(10) == 55

    def test_multiply(self):
        assert multiply(5, 3) == 15
        assert multiply(7, 4) == 28

    def test_lcm(self):
        assert lcm(4, 6) == 12
        assert lcm(15, 20) == 60

    def test_reverse_list(self):
        assert reverse_list([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]

    def test_is_sorted(self):
        assert is_sorted([1, 2, 3, 4, 5]) is True
        assert is_sorted([1, 3, 2, 4]) is False

    def test_list_contains(self):
        assert list_contains([1, 2, 3], 2) is True
        assert list_contains([1, 2, 3], 5) is False
