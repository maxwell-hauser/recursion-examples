# Recursion Exercise 1

## Question

Consider the following recursive method:

```python
def foo1(n):
    if n > 0:
        print(n + 1, end=' ')
        foo1(n - 1)
```

What is the output of the call `foo1(4)`?

## Step-by-Step Solution

Trace for `foo1(4)`:

1. `foo1(4)` → prints 5, then calls `foo1(3)`
2. `foo1(3)` → prints 4, then calls `foo1(2)`
3. `foo1(2)` → prints 3, then calls `foo1(1)`
4. `foo1(1)` → prints 2, then calls `foo1(0)`
5. `foo1(0)` → base case, does nothing

## Output

```text
5 4 3 2
```

## General Pattern

For any positive integer n, the function prints the sequence:

```text
n+1, n, n-1, ..., 2
```

In other words, it starts at n+1 and counts down to 2. The number 1 is never printed because the recursion stops when n == 0.

## Answer

For `foo1(4)`, the output is:

```text
5 4 3 2
```

**General rule:** `foo1(n)` prints all integers from n+1 down to 2, separated by spaces.
