def recursion(n):

    if n < 0:

        return 2

    else:

        return 3 * recursion (n-2)

print(recursion(4))
