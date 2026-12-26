from report import summary

def test_summary():
    assert summary([3, 1, 2])['median'] == 2
    assert summary([4, 1, 3, 2])['median'] == 2.5
