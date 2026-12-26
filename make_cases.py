from pathlib import Path

CASES = {
    "average": ("def average(n):\n    return sum(n) / (len(n) - 1)\n", "average([2, 4, 6]) == 4"),
    "is_even": ("def is_even(n):\n    return n % 2 == 1\n", "is_even(4) is True"),
    "largest": ("def largest(n):\n    best = 0\n    for x in n:\n        best = max(best, x)\n    return best\n", "largest([-5, -2]) == -2"),
    "reverse": ("def reverse(s):\n    return ' '.join(s.split())\n", "reverse('a b') == 'b a'"),
    "factorial": ("def factorial(n):\n    r = 1\n    for i in range(1, n):\n        r *= i\n    return r\n", "factorial(5) == 120"),
}

for name, (code, check) in CASES.items():
    folder = Path("benchmarks") / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "main.py").write_text(code)
    (folder / "test_main.py").write_text(
        f"from main import {name}\n\ndef test_{name}():\n    assert {check}\n")