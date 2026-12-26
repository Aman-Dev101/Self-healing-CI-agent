from invoice import total

def test_total():
    assert total([100, 100]) == 220
