import os, subprocess, time, requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
REPO = "Aman-Dev101/self-healing-ci-agent"

def git(*args):
    subprocess.run(["git", *args], check=True)

def open_pr(new_code, path="demo/calculator.py"):
    branch = f"fix/{int(time.time())}"
    git("switch", "-c", branch)
    Path(path).write_text(new_code)
    git("add", path)
    git("commit", "-m", "Fix failing test (AI agent)")
    git("push", "-u", "origin", branch)
    git("switch", "-")
    r = requests.post(f"https://api.github.com/repos/{REPO}/pulls",
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
        json={"title": "AI fix for failing test", "head": branch, "base": "main",
              "body": "Verified in a Docker sandbox."}, timeout=30)
    r.raise_for_status()
    return r.json()["html_url"]