from pathlib import Path
from runner import run_tests
from fixer import propose_fix
from verify import check_fix

def heal(case):
    passed, log = run_tests(str(case))
    if passed:
        return "no bug"
    for attempt in range(1, 4):
        code = propose_fix(log, file=case / "main.py")
        ok, out = check_fix(code, project=str(case), filename="main.py")
        if ok:
            return f"fixed (attempt {attempt})"
        log = f"{out}\nPREVIOUS ATTEMPT:\n{code}"
    return "failed"

rows = []
for case in sorted(p for p in Path("benchmarks").iterdir() if p.is_dir()):
    try:
        result = heal(case)
    except Exception as e:
        result = f"error: {type(e).__name__}"
    print(case.name, result)
    rows.append(f"| {case.name} | {result} |")

fixed = sum("fixed" in r for r in rows)
summary = f"Fixed {fixed}/{len(rows)}"
print(summary)
Path("results.md").write_text("| Case | Result |\n|---|---|\n" + "\n".join(rows) + f"\n\n{summary}\n")