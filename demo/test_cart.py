from cart import total

def test_total_with_discount():
    assert total([100, 100], 10) == 180