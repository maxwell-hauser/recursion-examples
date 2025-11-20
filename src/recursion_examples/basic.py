"""Basic recursion examples - fundamental recursive patterns.

This module provides core recursive functions demonstrating base cases,
recursive calls, and accumulation patterns.
"""

from typing import Union


def factorial(n: int) -> int:
    """Calculate factorial of n using recursion.

    Args:
        n: Non-negative integer.

    Returns:
        n! (factorial of n).

    Raises:
        ValueError: If n is negative.

    Time Complexity:
        O(n) - Makes n recursive calls.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> factorial(0)
        1
        >>> factorial(5)
        120
        >>> factorial(10)
        3628800
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Calculate nth Fibonacci number using recursion.

    Args:
        n: Position in Fibonacci sequence (0-indexed).

    Returns:
        The nth Fibonacci number.

    Raises:
        ValueError: If n is negative.

    Time Complexity:
        O(2^n) - Exponential due to duplicate calculations.

    Space Complexity:
        O(n) - Maximum call stack depth.

    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(5)
        5
        >>> fibonacci(10)
        55

    Note:
        This naive implementation is inefficient for large n.
        Use memoization or iteration for better performance.
    """
    if n < 0:
        raise ValueError("Fibonacci not defined for negative indices")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_memo(n: int, memo: dict = None) -> int:
    """Calculate nth Fibonacci number with memoization.

    Args:
        n: Position in Fibonacci sequence (0-indexed).
        memo: Dictionary for caching results (internal use).

    Returns:
        The nth Fibonacci number.

    Time Complexity:
        O(n) - Each value calculated once.

    Space Complexity:
        O(n) - Memo dictionary and call stack.

    Examples:
        >>> fibonacci_memo(0)
        0
        >>> fibonacci_memo(10)
        55
        >>> fibonacci_memo(20)
        6765
    """
    if memo is None:
        memo = {}
    
    if n < 0:
        raise ValueError("Fibonacci not defined for negative indices")
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


def power(base: Union[int, float], exponent: int) -> Union[int, float]:
    """Calculate base raised to exponent using recursion.

    Args:
        base: The base number.
        exponent: Non-negative integer exponent.

    Returns:
        base^exponent.

    Raises:
        ValueError: If exponent is negative.

    Time Complexity:
        O(n) where n is the exponent.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> power(2, 0)
        1
        >>> power(2, 3)
        8
        >>> power(5, 2)
        25
        >>> power(2.5, 3)
        15.625
    """
    if exponent < 0:
        raise ValueError("Exponent must be non-negative")
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


def sum_digits(n: int) -> int:
    """Calculate sum of digits in a number using recursion.

    Args:
        n: Non-negative integer.

    Returns:
        Sum of all digits in n.

    Time Complexity:
        O(log n) - Number of digits in n.

    Space Complexity:
        O(log n) - Call stack depth.

    Examples:
        >>> sum_digits(0)
        0
        >>> sum_digits(123)
        6
        >>> sum_digits(9876)
        30
    """
    n = abs(n)  # Handle negative numbers
    if n < 10:
        return n
    return (n % 10) + sum_digits(n // 10)


def count_down(n: int) -> list:
    """Generate countdown from n to 1 using recursion.

    Args:
        n: Starting number (positive integer).

    Returns:
        List of numbers from n down to 1.

    Time Complexity:
        O(n)

    Space Complexity:
        O(n) - Call stack and result list.

    Examples:
        >>> count_down(1)
        [1]
        >>> count_down(5)
        [5, 4, 3, 2, 1]
    """
    if n <= 0:
        return []
    if n == 1:
        return [1]
    return [n] + count_down(n - 1)


def count_up(n: int) -> list:
    """Generate count up from 1 to n using recursion.

    Args:
        n: Ending number (positive integer).

    Returns:
        List of numbers from 1 up to n.

    Time Complexity:
        O(n)

    Space Complexity:
        O(n) - Call stack and result list.

    Examples:
        >>> count_up(1)
        [1]
        >>> count_up(5)
        [1, 2, 3, 4, 5]
    """
    if n <= 0:
        return []
    if n == 1:
        return [1]
    return count_up(n - 1) + [n]
