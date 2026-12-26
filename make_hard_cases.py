from pathlib import Path

CASES = {
    "hard_invoice": {
        "tax.py": "def add_tax(amount, percent):\n    return amount + percent\n",
        "invoice.py": "from tax import add_tax\n\ndef total(items):\n    return add_tax(sum(items), 10)\n",
        "test_invoice.py": "from invoice import total\n\ndef test_total():\n    assert total([100, 100]) == 220\n",
    },
    "hard_stock": {
        "store.py": "def remove(stock, item, qty):\n    stock[item] = stock.get(item, 0) - qty\n",
        "shop.py": "from store import remove\n\ndef sell(stock, item, qty):\n    remove(stock, item, qty)\n    return stock[item]\n",
        "test_shop.py": "import pytest\nfrom shop import sell\n\ndef test_sell():\n    assert sell({'pen': 5}, 'pen', 2) == 3\n    with pytest.raises(ValueError):\n        sell({'pen': 1}, 'pen', 2)\n",
    },
    "hard_median": {
        "stats.py": "def median(n):\n    return n[len(n) // 2]\n",
        "report.py": "from stats import median\n\ndef summary(n):\n    return {'median': median(n)}\n",
        "test_report.py": "from report import summary\n\ndef test_summary():\n    assert summary([3, 1, 2])['median'] == 2\n    assert summary([4, 1, 3, 2])['median'] == 2.5\n",
    },
    "hard_leap": {
        "leap.py": "def is_leap(y):\n    return y % 4 == 0\n",
        "feb.py": "from leap import is_leap\n\ndef days(y):\n    return 29 if is_leap(y) else 28\n",
        "test_feb.py": "from feb import days\n\ndef test_days():\n    assert days(2000) == 29\n    assert days(1900) == 28\n",
    },
    "hard_bank": {
        "account.py": "def transfer(balances, a, b, amount):\n    result = balances\n    result[a] -= amount\n    result[b] += amount\n    return result\n",
        "bank.py": "from account import transfer\n\ndef preview(balances):\n    return transfer(balances, 'x', 'y', 10)\n",
        "test_bank.py": "from bank import preview\n\ndef test_preview():\n    start = {'x': 50, 'y': 0}\n    assert preview(start) == {'x': 40, 'y': 10}\n    assert start == {'x': 50, 'y': 0}\n",
    },
}

for name, files in CASES.items():
    folder = Path("benchmarks") / name
    folder.mkdir(parents=True, exist_ok=True)
    for filename, content in files.items():
        (folder / filename).write_text(content)