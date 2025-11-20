# Recursion Exercise 2# Question

Consider the following recursive method:

## Question

```python

Consider the following recursive method:def foo2(n):

    if n > 5:

```python        return 2

def foo2(n):    else:

    if n > 5:        return 2 * foo2(n + 2)

        return 2```

    else:What value is returned as a result of the call foo2(1)? Show the recursive calls generated.

        return 2 * foo2(n + 2)

```## Step‑by‑Step Solution

### Trace the recursive calls:

What value is returned as a result of the call `foo2(1)`? Show the recursive calls generated.1. foo2(1) → since 1 ≤ 5, returns 2 * foo2(3)



## Step-by-Step Solution2. foo2(3) → since 3 ≤ 5, returns 2 * foo2(5)



### Trace the Recursive Calls3. foo2(5) → since 5 ≤ 5, returns 2 * foo2(7)



1. `foo2(1)` → since 1 ≤ 5, returns `2 * foo2(3)`4. foo2(7) → since 7 > 5, returns 2 (base case)

2. `foo2(3)` → since 3 ≤ 5, returns `2 * foo2(5)`

3. `foo2(5)` → since 5 ≤ 5, returns `2 * foo2(7)`### Now evaluate backwards (unwinding recursion):

4. `foo2(7)` → since 7 > 5, returns `2` (base case)1. foo2(7) = 2



### Now Evaluate Backwards (Unwinding Recursion)2. foo2(5) = 2 * 2 = 4



1. `foo2(7) = 2`3. foo2(3) = 2 * 4 = 8

2. `foo2(5) = 2 * 2 = 4`

3. `foo2(3) = 2 * 4 = 8`4. foo2(1) = 2 * 8 = 16

4. `foo2(1) = 2 * 8 = 16`

## Final Answer

## Final AnswerThe call foo2(1) returns:

```

The call `foo2(1)` returns:16

```

```text

16## General Pattern

```For any input n ≤ 5:



## General PatternThe function keeps multiplying by 2 until n exceeds 5.



For any input n ≤ 5:Each recursive step increases n by 2.



- The function keeps multiplying by 2 until n exceeds 5.Once n > 5, the recursion stops and returns 2.

- Each recursive step increases n by 2.

- Once n > 5, the recursion stops and returns 2.Number of multiplications:



**Number of multiplications:**Starting from n, the recursion increments by 2 each time until it passes 5.



Starting from n, the recursion increments by 2 each time until it passes 5.So the number of recursive multiplications is:



So the number of recursive multiplications is:𝑘 = (6 − 𝑛) / 2 (rounded up to the nearest integer)



**k = ⌈(6 - n) / 2⌉** (rounded up to the nearest integer)## General formula:

𝑓𝑜𝑜2(𝑛) = 2^(𝑘 + 1) where 𝑘 is the number of recursive steps before exceeding 5.

## General Formula

## Example Checks

**foo2(n) = 2^(k + 1)** where k is the number of recursive steps before exceeding 5.foo2(5) → 2 * foo2(7) = 2 * 2 = 4



## Example Checksfoo2(3) → 2 * foo2(5) = 2 * 4 = 8



- `foo2(5)` → `2 * foo2(7)` = `2 * 2` = `4`foo2(1) → 2 * foo2(3) = 16 

- `foo2(3)` → `2 * foo2(5)` = `2 * 4` = `8`
- `foo2(1)` → `2 * foo2(3)` = `16`
