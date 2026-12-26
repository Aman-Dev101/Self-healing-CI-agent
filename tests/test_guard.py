import pytest
from guard import check_patch

OLD = "def add(a, b):\n    return a - b\n"

def make(tmp_path, name="calc.py"):
    path = tmp_path / name
    path.write_text(OLD)
    return path

def test_accepts_small_fix(tmp_path):
    check_patch(OLD.replace("-", "+"), make(tmp_path))

@pytest.mark.parametrize("name, code", [
    ("test_calc.py", OLD),
    ("calc.py", "x = 1\n"),
    ("calc.py", "def add(:\n"),
])
def test_rejects_bad_patch(tmp_path, name, code):
    with pytest.raises((ValueError, SyntaxError)):
        check_patch(code, make(tmp_path, name))