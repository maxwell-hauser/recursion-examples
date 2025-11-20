"""String operation recursion examples.

This module demonstrates recursive approaches to string manipulation and analysis.
"""


def reverse_string(s: str) -> str:
    """Reverse a string using recursion.

    Args:
        s: String to reverse.

    Returns:
        Reversed string.

    Time Complexity:
        O(n) where n is string length.

    Space Complexity:
        O(n) - Call stack and string concatenation.

    Examples:
        >>> reverse_string("")
        ''
        >>> reverse_string("a")
        'a'
        >>> reverse_string("hello")
        'olleh'
        >>> reverse_string("Python")
        'nohtyP'
    """
    if len(s) == 0:
        return ""
    return s[-1] + reverse_string(s[:-1])


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome using recursion.

    Args:
        s: String to check (case-insensitive, ignores spaces).

    Returns:
        True if s is a palindrome, False otherwise.

    Time Complexity:
        O(n) where n is string length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> is_palindrome("")
        True
        >>> is_palindrome("a")
        True
        >>> is_palindrome("racecar")
        True
        >>> is_palindrome("hello")
        False
        >>> is_palindrome("A man a plan a canal Panama")
        True
    """
    # Clean string: lowercase, remove non-alphanumeric
    clean = ''.join(c.lower() for c in s if c.isalnum())
    
    # Base cases
    if len(clean) <= 1:
        return True
    
    # Check first and last characters
    if clean[0] != clean[-1]:
        return False
    
    # Recursively check middle
    return is_palindrome(clean[1:-1])


def print_suffixes(s: str, output: list = None) -> list:
    """Generate all suffixes of a string recursively.

    Args:
        s: String to process.
        output: Accumulator list (internal use).

    Returns:
        List of all suffixes from shortest to longest.

    Time Complexity:
        O(n^2) - n recursive calls, each creating a substring.

    Space Complexity:
        O(n^2) - Storing all suffixes.

    Examples:
        >>> print_suffixes("")
        ['']
        >>> print_suffixes("abc")
        ['', 'c', 'bc', 'abc']
        >>> print_suffixes("hi")
        ['', 'i', 'hi']
    """
    if output is None:
        output = []
    
    if len(s) == 0:
        output.append("")
        return output
    
    # Recurse on substring
    print_suffixes(s[1:], output)
    output.append(s)
    return output


def count_chars(s: str, char: str) -> int:
    """Count occurrences of a character in a string recursively.

    Args:
        s: String to search.
        char: Character to count (single character).

    Returns:
        Number of times char appears in s.

    Raises:
        ValueError: If char is not a single character.

    Time Complexity:
        O(n) where n is string length.

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> count_chars("", 'a')
        0
        >>> count_chars("hello", 'l')
        2
        >>> count_chars("Mississippi", 's')
        4
        >>> count_chars("aaa", 'a')
        3
    """
    if len(char) != 1:
        raise ValueError("char must be a single character")
    
    if len(s) == 0:
        return 0
    
    count = 1 if s[0] == char else 0
    return count + count_chars(s[1:], char)


def string_length(s: str) -> int:
    """Calculate string length using recursion.

    Args:
        s: String to measure.

    Returns:
        Length of the string.

    Time Complexity:
        O(n)

    Space Complexity:
        O(n) - Call stack depth.

    Examples:
        >>> string_length("")
        0
        >>> string_length("hi")
        2
        >>> string_length("hello world")
        11
    """
    if s == "":
        return 0
    return 1 + string_length(s[1:])


def remove_char(s: str, char: str) -> str:
    """Remove all occurrences of a character from a string recursively.

    Args:
        s: String to process.
        char: Character to remove.

    Returns:
        String with all occurrences of char removed.

    Time Complexity:
        O(n) where n is string length.

    Space Complexity:
        O(n) - Call stack and new strings.

    Examples:
        >>> remove_char("", 'a')
        ''
        >>> remove_char("hello", 'l')
        'heo'
        >>> remove_char("aaa", 'a')
        ''
        >>> remove_char("python", 'z')
        'python'
    """
    if len(s) == 0:
        return ""
    
    if s[0] == char:
        return remove_char(s[1:], char)
    else:
        return s[0] + remove_char(s[1:], char)
