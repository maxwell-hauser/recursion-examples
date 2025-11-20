"""Advanced recursion examples.

This module provides more complex recursive algorithms including backtracking,
combinatorics, and divide-and-conquer patterns.
"""

from typing import List, Any, Tuple


def tower_of_hanoi(n: int, source: str = 'A', target: str = 'C', 
                   auxiliary: str = 'B') -> List[Tuple[str, str]]:
    """Solve Tower of Hanoi puzzle using recursion.

    Args:
        n: Number of disks.
        source: Name of source peg.
        target: Name of target peg.
        auxiliary: Name of auxiliary peg.

    Returns:
        List of moves (from_peg, to_peg).

    Time Complexity:
        O(2^n) - Exponential number of moves.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> tower_of_hanoi(1)
        [('A', 'C')]
        >>> tower_of_hanoi(2)
        [('A', 'B'), ('A', 'C'), ('B', 'C')]
        >>> len(tower_of_hanoi(3))
        7
    """
    if n <= 0:
        return []
    
    if n == 1:
        return [(source, target)]
    
    moves = []
    # Move n-1 disks from source to auxiliary using target
    moves.extend(tower_of_hanoi(n - 1, source, auxiliary, target))
    # Move largest disk from source to target
    moves.append((source, target))
    # Move n-1 disks from auxiliary to target using source
    moves.extend(tower_of_hanoi(n - 1, auxiliary, target, source))
    
    return moves


def generate_subsets(lst: List[Any]) -> List[List[Any]]:
    """Generate all subsets (power set) of a list using recursion.

    Args:
        lst: Input list.

    Returns:
        List of all possible subsets.

    Time Complexity:
        O(2^n) where n is list length.

    Space Complexity:
        O(2^n) - Storing all subsets.

    Examples:
        >>> generate_subsets([])
        [[]]
        >>> generate_subsets([1])
        [[], [1]]
        >>> sorted(generate_subsets([1, 2]))
        [[], [1], [1, 2], [2]]
        >>> len(generate_subsets([1, 2, 3]))
        8
    """
    if not lst:
        return [[]]
    
    # Get subsets of remaining elements
    subsets_without_first = generate_subsets(lst[1:])
    
    # Add first element to each subset
    subsets_with_first = [[lst[0]] + subset for subset in subsets_without_first]
    
    return subsets_without_first + subsets_with_first


def permutations(lst: List[Any]) -> List[List[Any]]:
    """Generate all permutations of a list using recursion.

    Args:
        lst: Input list.

    Returns:
        List of all possible permutations.

    Time Complexity:
        O(n!) - Factorial number of permutations.

    Space Complexity:
        O(n!) - Storing all permutations.

    Examples:
        >>> permutations([])
        [[]]
        >>> permutations([1])
        [[1]]
        >>> sorted(permutations([1, 2]))
        [[1, 2], [2, 1]]
        >>> len(permutations([1, 2, 3]))
        6
    """
    if len(lst) <= 1:
        return [lst]
    
    result = []
    for i in range(len(lst)):
        # Take current element
        current = lst[i]
        # Get remaining elements
        remaining = lst[:i] + lst[i+1:]
        # Generate permutations of remaining
        for perm in permutations(remaining):
            result.append([current] + perm)
    
    return result


def binary_search_recursive(lst: List[Any], target: Any, 
                           left: int = 0, right: int = None) -> int:
    """Search for target in sorted list using recursive binary search.

    Args:
        lst: Sorted list to search.
        target: Value to find.
        left: Left boundary index (internal).
        right: Right boundary index (internal).

    Returns:
        Index of target, or -1 if not found.

    Time Complexity:
        O(log n) where n is list length.

    Space Complexity:
        O(log n) - Call stack depth.

    Examples:
        >>> binary_search_recursive([1, 2, 3, 4, 5], 3)
        2
        >>> binary_search_recursive([1, 2, 3, 4, 5], 1)
        0
        >>> binary_search_recursive([1, 2, 3, 4, 5], 6)
        -1
        >>> binary_search_recursive([], 5)
        -1
    """
    if right is None:
        right = len(lst) - 1
    
    # Base case: not found
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if lst[mid] == target:
        return mid
    elif lst[mid] > target:
        return binary_search_recursive(lst, target, left, mid - 1)
    else:
        return binary_search_recursive(lst, target, mid + 1, right)


def merge_sort(lst: List[Any]) -> List[Any]:
    """Sort a list using merge sort (recursive divide-and-conquer).

    Args:
        lst: List to sort.

    Returns:
        Sorted list.

    Time Complexity:
        O(n log n)

    Space Complexity:
        O(n) - Auxiliary arrays.

    Examples:
        >>> merge_sort([])
        []
        >>> merge_sort([1])
        [1]
        >>> merge_sort([3, 1, 4, 1, 5, 9, 2, 6])
        [1, 1, 2, 3, 4, 5, 6, 9]
    """
    if len(lst) <= 1:
        return lst
    
    # Divide
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    
    # Conquer (merge)
    return _merge(left, right)


def _merge(left: List[Any], right: List[Any]) -> List[Any]:
    """Merge two sorted lists into one sorted list.

    Args:
        left: First sorted list.
        right: Second sorted list.

    Returns:
        Merged sorted list.
    """
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(lst: List[Any]) -> List[Any]:
    """Sort a list using quick sort (recursive).

    Args:
        lst: List to sort.

    Returns:
        Sorted list.

    Time Complexity:
        O(n log n) average, O(n^2) worst case.

    Space Complexity:
        O(log n) average call stack.

    Examples:
        >>> quick_sort([])
        []
        >>> quick_sort([1])
        [1]
        >>> quick_sort([3, 1, 4, 1, 5, 9, 2, 6])
        [1, 1, 2, 3, 4, 5, 6, 9]
    """
    if len(lst) <= 1:
        return lst
    
    pivot = lst[0]
    less = [x for x in lst[1:] if x <= pivot]
    greater = [x for x in lst[1:] if x > pivot]
    
    return quick_sort(less) + [pivot] + quick_sort(greater)


def combinations(lst: List[Any], k: int) -> List[List[Any]]:
    """Generate all combinations of k elements from list.

    Args:
        lst: Input list.
        k: Number of elements to choose.

    Returns:
        List of all k-combinations.

    Time Complexity:
        O(n choose k)

    Space Complexity:
        O(n choose k)

    Examples:
        >>> combinations([1, 2, 3], 0)
        [[]]
        >>> combinations([1, 2, 3], 1)
        [[1], [2], [3]]
        >>> sorted(combinations([1, 2, 3], 2))
        [[1, 2], [1, 3], [2, 3]]
    """
    if k == 0:
        return [[]]
    if not lst:
        return []
    
    # Include first element
    with_first = [[lst[0]] + combo for combo in combinations(lst[1:], k - 1)]
    # Exclude first element
    without_first = combinations(lst[1:], k)
    
    return with_first + without_first
