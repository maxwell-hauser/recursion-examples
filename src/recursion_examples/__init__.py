"""Recursion Examples - Educational recursion implementations and demonstrations.

This package provides comprehensive recursion examples with detailed documentation
for learning recursive programming techniques.
"""

from recursion_examples.basic import (
    factorial,
    fibonacci,
    power,
    sum_digits,
    count_down,
)
from recursion_examples.string_operations import (
    reverse_string,
    is_palindrome,
    print_suffixes,
    count_chars,
)
from recursion_examples.mathematical import (
    gcd,
    sum_range,
    product_range,
    exponential_growth,
)
from recursion_examples.list_operations import (
    sum_list,
    find_max,
    count_occurrences,
    flatten_list,
)
from recursion_examples.advanced import (
    tower_of_hanoi,
    generate_subsets,
    permutations,
    binary_search_recursive,
)

__version__ = "0.1.0"
__all__ = [
    # Basic
    "factorial",
    "fibonacci",
    "power",
    "sum_digits",
    "count_down",
    # String operations
    "reverse_string",
    "is_palindrome",
    "print_suffixes",
    "count_chars",
    # Mathematical
    "gcd",
    "sum_range",
    "product_range",
    "exponential_growth",
    # List operations
    "sum_list",
    "find_max",
    "count_occurrences",
    "flatten_list",
    # Advanced
    "tower_of_hanoi",
    "generate_subsets",
    "permutations",
    "binary_search_recursive",
]
