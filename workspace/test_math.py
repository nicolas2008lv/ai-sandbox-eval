def calculate_discount(price: float, percent: float) -> float:
    """Return final price after applying a percentage discount."""
    # BUG: Subtracts raw percent instead of percentage of price
    return price - percent


def test_calculate_discount():
    assert calculate_discount(100.0, 20.0) == 80.0
    assert calculate_discount(50.0, 10.0) == 45.0


if __name__ == "__main__":
    test_calculate_discount()
    print("test_math.py tests passed")