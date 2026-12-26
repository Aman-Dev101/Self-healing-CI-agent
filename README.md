# Self-Healing CI Agent
 
An AI agent that reacts to failing Python tests. It finds the broken file, proposes a fix, checks the patch against safety rules, verifies it in a network-isolated Docker sandbox and opens a pull request for a human to review.
 
## Contents
- [Why this project](#why-this-project)
- [Architecture](#architecture)
- [How it works](#how-it-works)
- [Tech stack](#tech-stack)
- [Project structure](#project-structure)
- [Setup](#setup)
- [Results](#results)
- [Challenges and fixes](#challenges-and-fixes)
- [Limitations](#limitations)
- [Future improvements](#future-improvements)
 
## Why this project
A red build interrupts a developer, even when the fix is one line. An LLM can suggest a fix, but a suggestion alone is not trustworthy. This project focuses on the engineering around the model: verification, safety limits, retries, measurement and human review.
 
## Architecture
```mermaid
flowchart TD
  A[Push or manual trigger] --> B[Run pytest]
  B -->|pass| Z[Nothing to do]
  B -->|fail| C[Locate broken file]
  C --> D[Generate fix]
  D --> E{Guardrails}
  E -->|rejected| F{Attempts left?}
  E -->|ok| G[Docker sandbox tests]
  G -->|fail| F
  F -->|yes| D
  F -->|no| H[Give up]
  G -->|pass| I[Branch, commit, pull request]
```
 
## How it works
1. **Detect.** `runner.py` runs pytest and captures the output.
2. **Locate.** `locator.py` shows the model the source files and the failure log. The answer must be one of the known non-test files, otherwise it is rejected.
3. **Fix.** `fixer.py` asks the model for the full corrected file.
4. **Guard.** `guard.py` rejects patches that edit a test file, contain invalid syntax, remove a function or change more than 20 diff lines.
5. **Verify.** `verify.py` copies the project to a temporary folder, applies the patch and runs pytest in Docker with `--network none`.
6. **Retry.** A LangGraph loop feeds the failure or rejection back to the model, for at most 3 attempts.
7. **Propose.** `pr.py` creates a branch and opens a pull request. Nothing is merged automatically.
 
### Agent state
The LangGraph state holds the failure log, project folder, chosen file, latest patch, pass flag and attempt count.
 
## Tech stack
| Area | Technology |
|---|---|
| Language | Python 3.13 |
| Orchestration | LangGraph |
| Model | Gemini 3.5 Flash-Lite |
| Sandbox | Docker (`python:3.13-slim`) |
| Testing | pytest |
| Automation | GitHub Actions, GitHub REST API |
 
## Project structure
| Path | Purpose |
|---|---|
| `agent.py` | LangGraph workflow |
| `runner.py` | Runs tests and captures logs |
| `locator.py` | Finds the broken file |
| `fixer.py` | Model calls with timeout and retries |
| `guard.py` | Patch safety rules |
| `verify.py` | Sandbox verification |
| `pr.py` | Branch and pull request |
| `evaluate.py` | Benchmark runner |
| `make_cases.py`, `make_hard_cases.py` | Generate benchmark bugs |
| `sandbox/Dockerfile` | Test image |
| `demo/` | Intentionally broken example project |
| `benchmarks/` | Benchmark cases |
| `tests/` | Guardrail unit tests |
| `.github/workflows/heal.yml` | CI workflow |
 
## Setup
Requirements: Python 3.13, Docker, Git, a Gemini API key and a GitHub fine-grained token (Contents and Pull requests: read and write).
 
```bash
git clone https://github.com/Aman-Dev101/Self-healing-CI-agent.git
cd Self-healing-CI-agent
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
docker build -t ci-sandbox sandbox
```
Create `.env`:
```
GEMINI_API_KEY=your_key
GITHUB_TOKEN=your_token
```
Run:
```bash
python agent.py              # fix the demo project and open a PR
python evaluate.py           # benchmark
python -m pytest tests       # unit tests
```
 
### In GitHub Actions
Add the `GEMINI_API_KEY` repository secret, give workflows read and write permission, and allow Actions to create pull requests. The workflow runs on pushes to `demo/**` or manually.
 
## Results
| Benchmark | Fixed |
|---|---|
| Single-file bugs | 8/8 |
| Two-file bugs | 5/5 |
| **Total** | **13/13, all on the first attempt, 12.0s average** |
 
See `results.md`. All cases are small and hand-written, so this is not evidence of performance on large real codebases.
 
**An honest observation:** in the `hard_stock` case the bug was planted in `store.py`, but the agent patched the caller, `shop.py`. The tests passed, yet the root cause remained. Passing tests do not guarantee the best fix, which is why a human reviews every PR.
 
## Challenges and fixes
| Problem | Cause | Fix |
|---|---|---|
| "client has been closed" | A temporary API client was cleaned up before the request | Keep the client in a variable |
| 503 and 504 errors, long hangs | Model overloaded and no time limit | 60s timeout, retry with backoff, lighter model |
| Locator chose the test file | Prompt was too open | Restrict the answer to an allowed list and validate it |
| Benchmark measured a copy of the logic | Evaluation had its own fix loop | Benchmark the real agent graph |
| All cases errored after that refactor | A variable was undefined in a graph node | Rewrote the node functions |
 
## Limitations
- Fixes one file per run
- CI targets the `demo/` project only
- Sends source code to an external model API
- The sandbox isolates test runs, not the whole workflow
- Benchmarks are small
 
## Future improvements
- Multi-file patches
- Run against any repository through configuration
- Root-cause checks with extra hidden tests
- Benchmark on real open-source bugs
- Track token usage and cost per fix