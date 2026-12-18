def sum_inclusive(n: int) -> int:
    """Return the sum of all integers from 1 to n, inclusive."""
    total = 0
    # BUG: range(1, n) stops at n - 1 instead of n
    for i in range(1, n):
        total += i
    return total


if __name__ == "__main__":
    assert sum_inclusive(5) == 15, f"Expected 15, got {sum_inclusive(5)}"
    assert sum_inclusive(1) == 1, f"Expected 1, got {sum_inclusive(1)}"
    print("app.py tests passed")