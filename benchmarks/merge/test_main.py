from main import merge

def test_merge():
    assert merge([[5, 6], [1, 4], [2, 3]]) == [[1, 4], [5, 6]]
