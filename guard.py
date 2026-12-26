import ast, difflib
from pathlib import Path

def function_names(code):
    return {n.name for n in ast.walk(ast.parse(code)) if isinstance(n, ast.FunctionDef)}

def check_patch(new_code, path, max_changes=20):
    if Path(path).name.startswith("test_"):
        raise ValueError("Editing tests is not allowed")
    old = Path(path).read_text()
    if function_names(old) - function_names(new_code):
        raise ValueError("Patch removes a function")
    diff = difflib.ndiff(old.splitlines(), new_code.splitlines())
    if sum(line.startswith(("+ ", "- ")) for line in diff) > max_changes:
        raise ValueError("Patch is too large")