"""Mathematical recursion examples.

This module provides recursive implementations of mathematical operations
and algorithms.
"""


def gcd(a: int, b: int) -> int:
    """Calculate greatest common divisor using Euclidean algorithm (recursive).

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        GCD of a and b.

    Time Complexity:
        O(log(min(a, b)))

    Space Complexity:
        O(log(min(a, b))) - Call stack depth.

    Examples:
        >>> gcd(0, 5)
        5
        >>> gcd(45, 15)
        15
        >>> gcd(100, 10)
        10
        >>> gcd(55, 20)
        5
        >>> gcd(48, 18)
        6
    """
    a, b = abs(a), abs(b)  # Handle negative numbers
    if a == 0:
        return b
    if b == 0:
        return a
    return gcd(b % a, a)


def sum_range(start: int, end: int) -> int:
    """Calculate sum of integers from start to end (inclusive) using recursion.

    Args:
        start: Starting integer.
        end: Ending integer.

    Returns:
        Sum of all integers from start to end.

    Time Complexity:
        O(n) where n = end - start + 1.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> sum_range(1, 1)
        1
        >>> sum_range(1, 5)
        15
        >>> sum_range(5, 10)
        45
        >>> sum_range(0, 0)
        0
    """
    if start > end:
        return 0
    if start == end:
        return start
    return start + sum_range(start + 1, end)


def product_range(start: int, end: int) -> int:
    """Calculate product of integers from start to end using recursion.

    Args:
        start: Starting integer (must be positive).
        end: Ending integer.

    Returns:
        Product of all integers from start to end.

    Time Complexity:
        O(n) where n = end - start + 1.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> product_range(1, 1)
        1
        >>> product_range(1, 5)
        120
        >>> product_range(3, 5)
        60
    """
    if start > end:
        return 1
    if start == end:
        return start
    return start * product_range(start + 1, end)


def exponential_growth(n: int) -> int:
    """Calculate exponential growth pattern: 2^(k+1) where k is recursion depth.

    This implements the pattern from recursion_exercise_2.md where the function
    doubles until reaching a threshold.

    Args:
        n: Starting value.

    Returns:
        Result after recursive doubling until n > 5.

    Time Complexity:
        O(log n) - Logarithmic due to increment by 2.

    Space Complexity:
        O(log n) - Call stack depth.

    Examples:
        >>> exponential_growth(7)
        2
        >>> exponential_growth(5)
        4
        >>> exponential_growth(3)
        8
        >>> exponential_growth(1)
        16
    """
    if n > 5:
        return 2
    return 2 * exponential_growth(n + 2)


def sum_series(n: int) -> int:
    """Calculate sum of series: 1 + 2 + 3 + ... + n.

    Args:
        n: Positive integer.

    Returns:
        Sum of integers from 1 to n.

    Time Complexity:
        O(n)

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> sum_series(1)
        1
        >>> sum_series(5)
        15
        >>> sum_series(10)
        55
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return n + sum_series(n - 1)


def multiply(a: int, b: int) -> int:
    """Multiply two numbers using recursion (addition-based).

    Args:
        a: First integer.
        b: Second integer (positive).

    Returns:
        Product of a and b.

    Time Complexity:
        O(b)

    Space Complexity:
        O(b) - Call stack depth.

    Examples:
        >>> multiply(5, 0)
        0
        >>> multiply(5, 3)
        15
        >>> multiply(7, 4)
        28
    """
    if b == 0:
        return 0
    if b == 1:
        return a
    return a + multiply(a, b - 1)


def lcm(a: int, b: int) -> int:
    """Calculate least common multiple using GCD.

    Args:
        a: First positive integer.
        b: Second positive integer.

    Returns:
        LCM of a and b.

    Time Complexity:
        O(log(min(a, b))) - Dominated by GCD calculation.

    Space Complexity:
        O(log(min(a, b)))

    Examples:
        >>> lcm(4, 6)
        12
        >>> lcm(15, 20)
        60
        >>> lcm(7, 5)
        35
    """
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)
