from feb import days

def test_days():
    assert days(2000) == 29
    assert days(1900) == 28
