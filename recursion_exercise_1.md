# Recursion Exercise 1## Question

Consider the following recursive method:

## Question

```python

Consider the following recursive method:def foo1(n):

    if n > 0:

```python        print(n + 1, end=' ')

def foo1(n):        foo1(n - 1)

    if n > 0:```

        print(n + 1, end=' ')What is the output of the call foo1(4)?

        foo1(n - 1)

```## Step‑by‑Step Solution

Trace for foo1(4):

What is the output of the call `foo1(4)`?

foo1(4) → prints 5, then calls foo1(3)

## Step-by-Step Solution

foo1(3) → prints 4, then calls foo1(2)

Trace for `foo1(4)`:

foo1(2) → prints 3, then calls foo1(1)

1. `foo1(4)` → prints 5, then calls `foo1(3)`

2. `foo1(3)` → prints 4, then calls `foo1(2)`foo1(1) → prints 2, then calls foo1(0)

3. `foo1(2)` → prints 3, then calls `foo1(1)`

4. `foo1(1)` → prints 2, then calls `foo1(0)`foo1(0) → base case, does nothing

5. `foo1(0)` → base case, does nothing

## Collected output:

## Collected Output```

5 4 3 2

```text```

5 4 3 2

```## General Pattern

For any positive integer n:

## General Pattern

The function prints the sequence:

For any positive integer n:```

n+1, n, n-1, …, 2

The function prints the sequence:```



```textIn other words, it starts at n+1 and counts down to 2.

n+1, n, n-1, …, 2

```The number 1 is never printed, because the recursion stops when n == 0.



In other words, it starts at n+1 and counts down to 2.## Answer

For foo1(4), the output is:

The number 1 is never printed, because the recursion stops when n == 0.```

5 4 3 2

## Answer```



For `foo1(4)`, the output is:General rule: foo1(n) prints all integers from n+1 down to 2, separated by spaces.


```text
5 4 3 2
```

**General rule:** `foo1(n)` prints all integers from n+1 down to 2, separated by spaces.
