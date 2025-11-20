"""List operation recursion examples.

This module demonstrates recursive approaches to list processing and analysis.
"""

from typing import List, Any, Union


def sum_list(lst: List[Union[int, float]]) -> Union[int, float]:
    """Calculate sum of all elements in a list using recursion.

    Args:
        lst: List of numbers.

    Returns:
        Sum of all elements.

    Time Complexity:
        O(n) where n is list length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> sum_list([])
        0
        >>> sum_list([1, 2, 3, 4, 5])
        15
        >>> sum_list([10])
        10
        >>> sum_list([1.5, 2.5, 3.0])
        7.0
    """
    if not lst:
        return 0
    return lst[0] + sum_list(lst[1:])


def find_max(lst: List[Union[int, float]]) -> Union[int, float]:
    """Find maximum element in a list using recursion.

    Args:
        lst: Non-empty list of numbers.

    Returns:
        Maximum element in the list.

    Raises:
        ValueError: If list is empty.

    Time Complexity:
        O(n) where n is list length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> find_max([5])
        5
        >>> find_max([3, 7, 2, 9, 1])
        9
        >>> find_max([10, 5, 15, 3])
        15
    """
    if not lst:
        raise ValueError("Cannot find max of empty list")
    
    if len(lst) == 1:
        return lst[0]
    
    max_rest = find_max(lst[1:])
    return lst[0] if lst[0] > max_rest else max_rest


def find_min(lst: List[Union[int, float]]) -> Union[int, float]:
    """Find minimum element in a list using recursion.

    Args:
        lst: Non-empty list of numbers.

    Returns:
        Minimum element in the list.

    Raises:
        ValueError: If list is empty.

    Time Complexity:
        O(n)

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> find_min([5])
        5
        >>> find_min([3, 7, 2, 9, 1])
        1
        >>> find_min([10, 5, 15, 3])
        3
    """
    if not lst:
        raise ValueError("Cannot find min of empty list")
    
    if len(lst) == 1:
        return lst[0]
    
    min_rest = find_min(lst[1:])
    return lst[0] if lst[0] < min_rest else min_rest


def count_occurrences(lst: List[Any], value: Any) -> int:
    """Count occurrences of a value in a list using recursion.

    Args:
        lst: List to search.
        value: Value to count.

    Returns:
        Number of times value appears in lst.

    Time Complexity:
        O(n) where n is list length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> count_occurrences([], 5)
        0
        >>> count_occurrences([1, 2, 3, 2, 4, 2], 2)
        3
        >>> count_occurrences(['a', 'b', 'a', 'c'], 'a')
        2
    """
    if not lst:
        return 0
    
    count = 1 if lst[0] == value else 0
    return count + count_occurrences(lst[1:], value)


def flatten_list(lst: List[Any]) -> List[Any]:
    """Flatten a nested list structure using recursion.

    Args:
        lst: List that may contain nested lists.

    Returns:
        Flattened list with all elements at top level.

    Time Complexity:
        O(n) where n is total number of elements.

    Space Complexity:
        O(d) where d is maximum nesting depth.

    Examples:
        >>> flatten_list([])
        []
        >>> flatten_list([1, 2, 3])
        [1, 2, 3]
        >>> flatten_list([1, [2, 3], 4])
        [1, 2, 3, 4]
        >>> flatten_list([[1, 2], [3, [4, 5]], 6])
        [1, 2, 3, 4, 5, 6]
    """
    if not lst:
        return []
    
    if isinstance(lst[0], list):
        return flatten_list(lst[0]) + flatten_list(lst[1:])
    else:
        return [lst[0]] + flatten_list(lst[1:])


def reverse_list(lst: List[Any]) -> List[Any]:
    """Reverse a list using recursion.

    Args:
        lst: List to reverse.

    Returns:
        Reversed list.

    Time Complexity:
        O(n) where n is list length.

    Space Complexity:
        O(n) - Call stack and new lists.

    Examples:
        >>> reverse_list([])
        []
        >>> reverse_list([1])
        [1]
        >>> reverse_list([1, 2, 3, 4, 5])
        [5, 4, 3, 2, 1]
    """
    if not lst:
        return []
    return [lst[-1]] + reverse_list(lst[:-1])


def is_sorted(lst: List[Union[int, float]]) -> bool:
    """Check if a list is sorted in ascending order using recursion.

    Args:
        lst: List of numbers to check.

    Returns:
        True if list is sorted, False otherwise.

    Time Complexity:
        O(n) where n is list length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> is_sorted([])
        True
        >>> is_sorted([1])
        True
        >>> is_sorted([1, 2, 3, 4, 5])
        True
        >>> is_sorted([1, 3, 2, 4])
        False
    """
    if len(lst) <= 1:
        return True
    
    if lst[0] > lst[1]:
        return False
    
    return is_sorted(lst[1:])


def list_contains(lst: List[Any], value: Any) -> bool:
    """Check if a value exists in a list using recursion.

    Args:
        lst: List to search.
        value: Value to find.

    Returns:
        True if value is in lst, False otherwise.

    Time Complexity:
        O(n) where n is list length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> list_contains([], 5)
        False
        >>> list_contains([1, 2, 3], 2)
        True
        >>> list_contains([1, 2, 3], 5)
        False
    """
    if not lst:
        return False
    if lst[0] == value:
        return True
    return list_contains(lst[1:], value)
