import pytest
from shop import sell

def test_sell():
    assert sell({'pen': 5}, 'pen', 2) == 3
    with pytest.raises(ValueError):
        sell({'pen': 1}, 'pen', 2)
