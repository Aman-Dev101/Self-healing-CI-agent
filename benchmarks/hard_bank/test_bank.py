from bank import preview

def test_preview():
    start = {'x': 50, 'y': 0}
    assert preview(start) == {'x': 40, 'y': 10}
    assert start == {'x': 50, 'y': 0}
