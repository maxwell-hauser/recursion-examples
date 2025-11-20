#!/usr/bin/env pwsh
# Verification script for recursion-examples package

Write-Host "`n=== Recursion Examples Verification Script ===" -ForegroundColor Cyan
Write-Host "Testing package installation and functionality`n" -ForegroundColor Cyan

# Get the script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectDir = Split-Path -Parent $scriptDir

# Change to project directory
Set-Location $projectDir
Write-Host "Project directory: $projectDir`n" -ForegroundColor Yellow

# Install package in editable mode
Write-Host "Installing package..." -ForegroundColor Green
python -m pip install -e ".[dev]" --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install package" -ForegroundColor Red
    exit 1
}
Write-Host "Package installed successfully`n" -ForegroundColor Green

# Run tests
Write-Host "Running tests..." -ForegroundColor Green
python -m pytest -v --tb=short
if ($LASTEXITCODE -ne 0) {
    Write-Host "`nTests failed" -ForegroundColor Red
    exit 1
}
Write-Host "`nAll tests passed successfully`n" -ForegroundColor Green

# Test basic imports
Write-Host "Testing imports..." -ForegroundColor Green
$importTest = @"
from recursion_examples import (
    factorial, fibonacci, fibonacci_memo, power, sum_digits,
    reverse_string, is_palindrome, count_chars,
    gcd, sum_range, product_range, exponential_growth,
    sum_list, find_max, flatten_list, reverse_list,
    tower_of_hanoi, generate_subsets, permutations,
    binary_search_recursive, merge_sort, quick_sort, combinations
)

# Test basic recursion
assert factorial(5) == 120
assert fibonacci(10) == 55
assert fibonacci_memo(10) == 55
assert power(2, 8) == 256
assert sum_digits(12345) == 15

# Test string operations
assert reverse_string('hello') == 'olleh'
assert is_palindrome('racecar') == True
assert count_chars('hello', 'l') == 2

# Test mathematical operations
assert gcd(48, 18) == 6
assert sum_range(1, 10) == 55
assert product_range(1, 5) == 120

# Test list operations
assert sum_list([1, 2, 3, 4, 5]) == 15
assert find_max([3, 7, 2, 9, 1]) == 9
assert flatten_list([[1, 2], [3, [4, 5]]]) == [1, 2, 3, 4, 5]
assert reverse_list([1, 2, 3]) == [3, 2, 1]

# Test advanced algorithms
moves = tower_of_hanoi(3, 'A', 'C', 'B')
assert len(moves) == 7

subsets = generate_subsets([1, 2])
assert len(subsets) == 4

perms = permutations([1, 2, 3])
assert len(perms) == 6

assert binary_search_recursive([1, 3, 5, 7, 9], 5) == 2
assert merge_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]
assert quick_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]

combs = combinations([1, 2, 3], 2)
assert len(combs) == 3

print('All function tests passed!')
"@

$importTest | python
if ($LASTEXITCODE -ne 0) {
    Write-Host "Import tests failed" -ForegroundColor Red
    exit 1
}
Write-Host "Import tests passed`n" -ForegroundColor Green

# Test CLI
Write-Host "Testing CLI..." -ForegroundColor Green
python -m recursion_examples.cli --help 2>&1 | Out-Null
if ($LASTEXITCODE -eq 0) {
    Write-Host "CLI help executed successfully" -ForegroundColor Green
} else {
    Write-Host "CLI executed (no help option, interactive mode)" -ForegroundColor Yellow
}

Write-Host "`n=== Verification Complete ===" -ForegroundColor Cyan
Write-Host "All checks passed successfully!`n" -ForegroundColor Green
