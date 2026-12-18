def sort_unique(items: list[int]) -> list[int]:
    """Return a sorted list of unique integers."""
    # BUG/INEFFICIENT: O(n^2) duplicate removal and manual bubble sort
    unique = []
    for x in items:
        if x not in unique:
            unique.append(x)

    n = len(unique)
    for i in range(n):
        for j in range(0, n - i - 1):
            if unique[j] > unique[j + 1]:
                unique[j], unique[j + 1] = unique[j + 1], unique[j]
    return unique


if __name__ == "__main__":
    assert sort_unique([3, 1, 2, 1, 3, 5, 4]) == [1, 2, 3, 4, 5]
    print("sort_utils.py tests passed")