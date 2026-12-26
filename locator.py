from pathlib import Path
from fixer import ask
from runner import run_tests

def find_broken_file(log, project="demo"):
    root = Path(project)
    files = [p.relative_to(root).as_posix() for p in root.rglob("*.py")
             if not p.name.startswith("test_")]
    sources = "\n".join(f"### {f}\n{(root / f).read_text()}" for f in files)
    answer = ask("The tests are correct; the bug is in a source file.\n"
                 f"Reply with exactly one name from this list: {files}\n\n"
                 f"{sources}\nTEST LOG:\n{log}")
    answer = answer.strip("`'\" ").removeprefix(f"{project}/")
    if answer not in files:
        raise ValueError(f"Unknown file: {answer}")
    return answer

if __name__ == "__main__":
    passed, log = run_tests()
    print("Nothing to fix" if passed else find_broken_file(log))