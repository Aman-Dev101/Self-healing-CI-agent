from pr import open_pr
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from runner import run_tests
from fixer import propose_fix
from verify import check_fix

class State(TypedDict):
    log: str
    code: str
    passed: bool
    attempts: int

def fix(s):
    return {"code": propose_fix(s["log"]), "attempts": s["attempts"] + 1}

def verify(s):
    ok, out = check_fix(s["code"])
    return {"passed": ok, "log": f"{out}\nPREVIOUS ATTEMPT:\n{s['code']}"}

def route(s):
    return END if s["passed"] or s["attempts"] >= 3 else "fix"

g = StateGraph(State)
g.add_node("fix", fix)
g.add_node("verify", verify)
g.add_edge(START, "fix")
g.add_edge("fix", "verify")
g.add_conditional_edges("verify", route, ["fix", END])
app = g.compile()

if __name__ == "__main__":
    passed, log = run_tests()
    if not passed:
        r = app.invoke({"log": log, "code": "", "passed": False, "attempts": 0})
        print("Fixed" if r["passed"] else "Gave up", "after", r["attempts"], "attempt(s)")
        if r["passed"]:
            print(open_pr(r["code"]))