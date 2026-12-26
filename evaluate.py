import time
from pathlib import Path
from runner import run_tests
from agent import app

rows, fixed, total_time = [], 0, 0
cases = sorted(p for p in Path("benchmarks").iterdir() if p.is_dir())
for case in cases:
    start, attempts = time.time(), 0
    try:
        passed, log = run_tests(str(case))
        if passed:
            result = "no bug"
        else:
            r = app.invoke({"log": log, "file": "", "code": "", "passed": False,
                            "attempts": 0, "project": case.as_posix()})
            attempts = r["attempts"]
            result = "fixed" if r["passed"] else "failed"
    except Exception as e:
        result = f"error: {e}"
    seconds = time.time() - start
    fixed += result == "fixed"
    total_time += seconds
    rows.append(f"| {case.name} | {result} | {attempts} | {seconds:.1f} |")
    print(rows[-1])

summary = f"Fixed {fixed}/{len(cases)}, average {total_time / len(cases):.1f}s per bug"
print(summary)
Path("results.md").write_text("| Case | Result | Attempts | Seconds |\n|---|---|---|---|\n"
                              + "\n".join(rows) + f"\n\n{summary}\n")