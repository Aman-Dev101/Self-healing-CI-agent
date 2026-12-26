from main import add_item

def test_add_item():
    assert add_item(1) == [1] and add_item(2) == [2]
