"""Interactive CLI demonstrating recursion examples and patterns.

This module provides comprehensive demonstrations of recursive programming
techniques with practical examples.
"""

import sys
from recursion_examples import *

# Handle UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def print_section(title: str) -> None:
    """Print a formatted section header."""
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print('=' * 70)


def demo_basic_recursion() -> None:
    """Demonstrate basic recursion patterns."""
    print_section("Basic Recursion Examples")
    
    print("\n1. Factorial")
    for n in [0, 5, 10]:
        result = factorial(n)
        print(f"   factorial({n}) = {result}")
    
    print("\n2. Fibonacci Sequence")
    print("   First 10 Fibonacci numbers:")
    fib_sequence = [fibonacci(i) for i in range(10)]
    print(f"   {fib_sequence}")
    
    print("\n3. Power Function")
    examples = [(2, 3), (5, 2), (3, 4)]
    for base, exp in examples:
        result = power(base, exp)
        print(f"   {base}^{exp} = {result}")
    
    print("\n4. Sum of Digits")
    numbers = [123, 9876, 555]
    for num in numbers:
        result = sum_digits(num)
        print(f"   sum_digits({num}) = {result}")


def demo_string_recursion() -> None:
    """Demonstrate string manipulation with recursion."""
    print_section("String Operations with Recursion")
    
    print("\n1. Reverse String")
    words = ["hello", "recursion", "Python"]
    for word in words:
        reversed_word = reverse_string(word)
        print(f"   '{word}' -> '{reversed_word}'")
    
    print("\n2. Palindrome Checker")
    test_words = ["racecar", "hello", "level", "python", "madam"]
    for word in test_words:
        is_pal = is_palindrome(word)
        status = "IS" if is_pal else "is NOT"
        print(f"   '{word}' {status} a palindrome")
    
    print("\n3. Character Count")
    text = "Mississippi"
    chars_to_count = ['s', 'i', 'p']
    print(f"   In '{text}':")
    for char in chars_to_count:
        count = count_chars(text, char)
        print(f"      '{char}' appears {count} times")
    
    print("\n4. String Suffixes")
    word = "code"
    suffixes = print_suffixes(word)
    print(f"   Suffixes of '{word}':")
    for suffix in suffixes:
        display = f"'{suffix}'" if suffix else "(empty)"
        print(f"      {display}")


def demo_mathematical_recursion() -> None:
    """Demonstrate mathematical recursion."""
    print_section("Mathematical Recursion")
    
    print("\n1. Greatest Common Divisor (GCD)")
    pairs = [(45, 15), (100, 10), (55, 20), (48, 18)]
    for a, b in pairs:
        result = gcd(a, b)
        print(f"   gcd({a}, {b}) = {result}")
    
    print("\n2. Sum of Range")
    ranges = [(1, 5), (5, 10), (1, 100)]
    for start, end in ranges:
        result = sum_range(start, end)
        print(f"   sum_range({start}, {end}) = {result}")
    
    print("\n3. Product of Range")
    ranges = [(1, 5), (3, 5), (1, 7)]
    for start, end in ranges:
        result = product_range(start, end)
        print(f"   product_range({start}, {end}) = {result}")
    
    print("\n4. Exponential Growth Pattern")
    values = [7, 5, 3, 1]
    print("   Pattern: Doubles until n > 5")
    for n in values:
        result = exponential_growth(n)
        print(f"   exponential_growth({n}) = {result}")


def demo_list_recursion() -> None:
    """Demonstrate list operations with recursion."""
    print_section("List Operations with Recursion")
    
    test_list = [3, 7, 2, 9, 1, 5]
    
    print(f"\n   Working with list: {test_list}")
    
    print("\n1. Sum of List")
    result = sum_list(test_list)
    print(f"   sum_list() = {result}")
    
    print("\n2. Find Maximum")
    result = find_max(test_list)
    print(f"   find_max() = {result}")
    
    print("\n3. Count Occurrences")
    count_list = [1, 2, 3, 2, 4, 2, 5]
    result = count_occurrences(count_list, 2)
    print(f"   In {count_list}, value 2 appears {result} times")
    
    print("\n4. Flatten Nested List")
    nested = [[1, 2], [3, [4, 5]], 6]
    result = flatten_list(nested)
    print(f"   {nested}")
    print(f"   flattened -> {result}")


def demo_tower_of_hanoi() -> None:
    """Demonstrate Tower of Hanoi puzzle."""
    print_section("Tower of Hanoi Puzzle")
    
    print("\n   Classic recursive problem!")
    print("   Move disks from peg A to peg C using peg B")
    print("   Rules: Only move one disk at a time")
    print("          Never place larger disk on smaller disk")
    
    for n in [1, 2, 3]:
        moves = tower_of_hanoi(n)
        print(f"\n   {n} disk(s) - {len(moves)} moves required:")
        for i, (from_peg, to_peg) in enumerate(moves, 1):
            print(f"      Move {i}: {from_peg} -> {to_peg}")


def demo_combinatorics() -> None:
    """Demonstrate combinatorial recursion."""
    print_section("Combinatorics and Backtracking")
    
    print("\n1. Generate All Subsets (Power Set)")
    lst = [1, 2, 3]
    subsets = generate_subsets(lst)
    print(f"   Subsets of {lst}:")
    for subset in sorted(subsets, key=lambda x: (len(x), x)):
        print(f"      {subset}")
    print(f"   Total: {len(subsets)} subsets (2^{len(lst)})")
    
    print("\n2. Generate All Permutations")
    lst = [1, 2, 3]
    perms = permutations(lst)
    print(f"   Permutations of {lst}:")
    for perm in perms:
        print(f"      {perm}")
    print(f"   Total: {len(perms)} permutations ({len(lst)}!)")
    
    print("\n3. Binary Search (Recursive)")
    sorted_list = [1, 3, 5, 7, 9, 11, 13, 15]
    targets = [7, 15, 1, 8]
    print(f"   Searching in: {sorted_list}")
    for target in targets:
        idx = binary_search_recursive(sorted_list, target)
        if idx != -1:
            print(f"      {target} found at index {idx}")
        else:
            print(f"      {target} not found")


def demo_practical_applications() -> None:
    """Demonstrate practical applications of recursion."""
    print_section("Practical Applications")
    
    print("\n1. File System Tree Traversal Simulation")
    print("   (Using nested list to represent directory structure)")
    file_tree = [
        "file1.txt",
        ["folder1", "file2.txt", "file3.txt"],
        ["folder2", ["subfolder", "file4.txt"], "file5.txt"]
    ]
    flattened = flatten_list(file_tree)
    print(f"   Files found: {flattened}")
    
    print("\n2. Calculate Fibonacci with Memoization")
    print("   (Efficient computation for large values)")
    from recursion_examples.basic import fibonacci_memo
    for n in [10, 20, 30]:
        result = fibonacci_memo(n)
        print(f"   fibonacci_memo({n}) = {result}")
    
    print("\n3. Recursive Sorting")
    unsorted = [64, 34, 25, 12, 22, 11, 90]
    sorted_list = merge_sort(unsorted.copy())
    print(f"   Original: {unsorted}")
    print(f"   Sorted:   {sorted_list}")
    
    print("\n4. Word Validation")
    words = ["level", "algorithm", "radar", "recursion"]
    print("   Checking for palindromes:")
    for word in words:
        is_pal = is_palindrome(word)
        status = "✓" if is_pal else "✗"
        print(f"      {status} {word}")


def demo_recursion_patterns() -> None:
    """Explain common recursion patterns."""
    print_section("Common Recursion Patterns")
    
    print("\n1. Linear Recursion (Single Recursive Call)")
    print("   Example: factorial(n) = n * factorial(n-1)")
    print("   Pattern: Base case + recursive call with reduced input")
    
    print("\n2. Binary Recursion (Two Recursive Calls)")
    print("   Example: fibonacci(n) = fibonacci(n-1) + fibonacci(n-2)")
    print("   Pattern: Divides problem into two subproblems")
    
    print("\n3. Tail Recursion (Last Operation is Recursive Call)")
    print("   Example: count_down with accumulator")
    print("   Pattern: Can be optimized by compiler to iteration")
    
    print("\n4. Divide and Conquer")
    print("   Example: merge_sort, binary_search")
    print("   Pattern: Split, solve subproblems, combine results")
    
    print("\n5. Backtracking")
    print("   Example: generate_subsets, permutations")
    print("   Pattern: Explore all possibilities, backtrack on failure")


def demo_complexity_analysis() -> None:
    """Show time and space complexity of recursive functions."""
    print_section("Complexity Analysis")
    
    print("\n   Function                 Time          Space")
    print("   " + "-" * 60)
    print("   factorial(n)             O(n)          O(n)")
    print("   fibonacci(n) [naive]     O(2^n)        O(n)")
    print("   fibonacci_memo(n)        O(n)          O(n)")
    print("   power(base, exp)         O(exp)        O(exp)")
    print("   gcd(a, b)                O(log min)    O(log min)")
    print("   tower_of_hanoi(n)        O(2^n)        O(n)")
    print("   merge_sort(n)            O(n log n)    O(n)")
    print("   binary_search(n)         O(log n)      O(log n)")
    print("   generate_subsets(n)      O(2^n)        O(2^n)")
    print("   permutations(n)          O(n!)         O(n!)")


def main() -> None:
    """Run all demonstrations."""
    print("\n" + "=" * 70)
    print("  RECURSION EXAMPLES - Interactive Demonstrations")
    print("=" * 70)
    print("\nThis CLI demonstrates recursive programming techniques:")
    print("  1. Basic recursion patterns")
    print("  2. String manipulation")
    print("  3. Mathematical operations")
    print("  4. List processing")
    print("  5. Advanced algorithms (Tower of Hanoi, backtracking)")
    print("  6. Practical applications")
    
    demo_basic_recursion()
    demo_string_recursion()
    demo_mathematical_recursion()
    demo_list_recursion()
    demo_tower_of_hanoi()
    demo_combinatorics()
    demo_practical_applications()
    demo_recursion_patterns()
    demo_complexity_analysis()
    
    print("\n" + "=" * 70)
    print("  Demonstrations Complete!")
    print("=" * 70)
    print("\nFor more information, see the README.md file.")
    print()


if __name__ == '__main__':
    main()
