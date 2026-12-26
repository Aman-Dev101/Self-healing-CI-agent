# Self-Healing CI Agent
When tests fail, an AI agent proposes a fix, verifies it in a
network-isolated Docker sandbox, and opens a pull request.

## Flow
Tests fail → Gemini proposes fix → Docker verifies (max 3 tries) → PR

## Stack
Python, LangGraph, Gemini 3.5 Flash-Lite, Docker, GitHub Actions

## Results
8/8 small single-file Python bugs fixed on the first attempt (see results.md).

## Run locally
1. `pip install -r requirements.txt`
2. Add `GEMINI_API_KEY` and `GITHUB_TOKEN` to `.env`
3. `docker build -t ci-sandbox sandbox`
4. `python agent.py`

## Limitations
The PR flow currently targets one file (`demo/calculator.py`).