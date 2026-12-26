# Self-Healing CI Agent
An AI agent that reacts to failing tests: it finds the broken file, writes a fix,
checks it against safety rules, tests it in a Docker sandbox and opens a pull request.

## Architecture
```mermaid
flowchart LR
  A[Tests fail] --> B[Locate file]
  B --> C[Generate fix]
  C --> D{Guardrails}
  D -- pass --> E{Docker tests}
  D -- reject --> C
  E -- fail --> C
  E -- pass --> F[Pull request]
```
It makes at most 3 attempts.

## Features
- Finds the faulty file, including bugs reached through imports
- LangGraph workflow with feedback from failed attempts
- Guardrails: no test edits, valid syntax, no removed functions, max 20 changed lines
- Network-isolated test runs
- Runs in GitHub Actions; a human reviews every PR

## Tech stack
Python, LangGraph, Gemini 3.5 Flash-Lite, Docker, GitHub Actions, pytest


## Results
13/13 bugs fixed on the first attempt, 12.0s average (see `results.md`):
8 single-file and 5 two-file bugs, all small and hand-written.

In one two-file case the agent patched the calling file instead of
the root cause: passing tests do not guarantee the best fix.

## Project structure
| File | Purpose |
|---|---|
| `agent.py` | LangGraph workflow |
| `locator.py` | Finds the broken file |
| `fixer.py` | Gemini calls with retries |
| `guard.py` | Patch safety rules |
| `verify.py` | Sandbox testing |
| `pr.py` | Branch and pull request |
| `evaluate.py` | Benchmark |

## Setup
1. `pip install -r requirements.txt`
2. Add `GEMINI_API_KEY` and `GITHUB_TOKEN` to `.env`
3. `docker build -t ci-sandbox sandbox`
4. `python agent.py`
5. Benchmark: `python evaluate.py`; unit tests: `python -m pytest tests`

## Limitations
- Fixes one file per run
- CI currently targets the `demo/` project