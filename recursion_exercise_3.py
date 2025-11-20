def reverse(string):
    """
    Recursively print a string in reverse order.

    Args:
        string (str): The string to reverse.

    Returns:
        None. Prints the reversed string directly.

    Example:
        >>> reverse("hello")
        olleh
    """
    if len(string) == 0:
        return
    temp = string[0]
    reverse(string[1:])
    print(temp, end='')


def rec_string(st):
    """
    Recursively print all suffixes of a string.

    Args:
        st (str): The string to process.

    Returns:
        None. Prints suffixes line by line.

    Example:
        >>> rec_string("abc")
        c
        bc
        abc
    """
    if len(st) == 0:
        print()
    else:
        rec_string(st[1:])
        print(st)


def gcd(p, q):
    """
    Compute the greatest common divisor (GCD) of two integers using recursion.

    Args:
        p (int): First integer.
        q (int): Second integer.

    Returns:
        int: The greatest common divisor of p and q.

    Example:
        >>> gcd(45, 15)
        15
        >>> gcd(100, 10)
        10
        >>> gcd(55, 20)
        5
    """
    if p == 0:
        return q
    return gcd(q % p, p)


def main():
    """
    Demonstration of gcd, rec_string, and reverse functions.
    """
    # GCD examples
    print(gcd(45, 15))
    print(gcd(100, 10))
    print(gcd(55, 20))

    # Recursive string suffix printing
    rec_string("abcde")
    rec_string("abc")

    print()

    # Reverse string printing
    reverse("blahblahblah")
    print()  # newline after reverse output


if __name__ == "__main__":
    main()
