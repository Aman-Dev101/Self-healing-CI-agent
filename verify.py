import shutil, subprocess, tempfile
from pathlib import Path
from runner import run_tests
from fixer import propose_fix

def check_fix(new_code, project="demo", filename="calculator.py"):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "work"
        shutil.copytree(project, work, ignore=shutil.ignore_patterns("__pycache__"))
        (work / filename).write_text(new_code)
        r = subprocess.run(["docker", "run", "--rm", "--network", "none",
                            "-e", "PYTHONDONTWRITEBYTECODE=1",
                            "-v", f"{work}:/work", "ci-sandbox",
                            "python", "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                           capture_output=True, text=True)
        return r.returncode == 0, r.stdout + r.stderr

if __name__ == "__main__":
    passed, log = run_tests()
    if not passed:
        ok, out = check_fix(propose_fix(log))
        print("FIX WORKS" if ok else "FIX FAILED")
        print(out)