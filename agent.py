from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from runner import run_tests
from locator import find_broken_file
from fixer import propose_fix
from verify import check_fix
from pr import open_pr
from guard import check_patch

class State(TypedDict):
    log: str
    file: str
    code: str
    passed: bool
    attempts: int

def locate(s):
    file = find_broken_file(s["log"])
    print("Broken file:", file)
    return {"file": file}

def fix(s):
    code = propose_fix(s["log"], file=f"demo/{s['file']}")
    return {"code": code, "attempts": s["attempts"] + 1}

def verify(s):
    try:
        check_patch(s["code"], f"demo/{s['file']}")
    except (ValueError, SyntaxError) as e:
        print("Patch rejected:", e)
        return {"passed": False, "log": f"{s['log']}\nPATCH REJECTED: {e}"}
    ok, out = check_fix(s["code"], filename=s["file"])
    return {"passed": ok, "log": f"{out}\nPREVIOUS ATTEMPT:\n{s['code']}"}

def route(s):
    return END if s["passed"] or s["attempts"] >= 3 else "fix"

g = StateGraph(State)
g.add_node("locate", locate)
g.add_node("fix", fix)
g.add_node("verify", verify)
g.add_edge(START, "locate")
g.add_edge("locate", "fix")
g.add_edge("fix", "verify")
g.add_conditional_edges("verify", route, ["fix", END])
app = g.compile()

if __name__ == "__main__":
    passed, log = run_tests()
    if not passed:
        r = app.invoke({"log": log, "file": "", "code": "", "passed": False, "attempts": 0})
        print("Fixed" if r["passed"] else "Gave up", "after", r["attempts"], "attempt(s)")
        if r["passed"]:
            print(open_pr(r["code"], path=f"demo/{r['file']}"))