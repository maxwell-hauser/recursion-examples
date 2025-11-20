# Recursion Exercise 2

## Question

Consider the following recursive method:

```python
def foo2(n):
    if n > 5:
        return 2
    else:
        return 2 * foo2(n + 2)
```

What value is returned as a result of the call `foo2(1)`? Show the recursive calls generated.

## Step-by-Step Solution

### Trace the Recursive Calls

1. `foo2(1)` → since 1 ≤ 5, returns `2 * foo2(3)`
2. `foo2(3)` → since 3 ≤ 5, returns `2 * foo2(5)`
3. `foo2(5)` → since 5 ≤ 5, returns `2 * foo2(7)`
4. `foo2(7)` → since 7 > 5, returns `2` (base case)

### Now Evaluate Backwards (Unwinding Recursion)

1. `foo2(7) = 2`
2. `foo2(5) = 2 * 2 = 4`
3. `foo2(3) = 2 * 4 = 8`
4. `foo2(1) = 2 * 8 = 16`

## Final Answer

The call `foo2(1)` returns:

```text
16
```

## General Pattern

For any input n ≤ 5:

- The function keeps multiplying by 2 until n exceeds 5
- Each recursive step increases n by 2
- Once n > 5, the recursion stops and returns 2

**Number of multiplications:**

Starting from n, the recursion increments by 2 each time until it passes 5. So the number of recursive multiplications is:

**k = ⌈(6 - n) / 2⌉** (rounded up to the nearest integer)

## General Formula

**foo2(n) = 2^(k + 1)** where k is the number of recursive steps before exceeding 5.

## Example Checks

- `foo2(5)` → `2 * foo2(7)` = `2 * 2` = `4`
- `foo2(3)` → `2 * foo2(5)` = `2 * 4` = `8`
- `foo2(1)` → `2 * foo2(3)` = `2 * 8` = `16`
