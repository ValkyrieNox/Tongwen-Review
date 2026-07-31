# Evaluation

This directory contains a lightweight evaluation harness for the MCP-backed reviewer agent.

- `fetch_cases.py` downloads historical mathlib4 PR patches and human comments.
- `run_eval.py` runs `L3_runtime/codex_adapter/reviewer_agent.py` on each case and computes approximate precision/recall plus grounding metrics.
- `cases/` stores downloaded diffs and comment snapshots.
- `reports/` stores reviewer-agent outputs for each case.

Typical workflow:

```bash
python evaluation/fetch_cases.py
OPENAI_API_KEY=... OPENAI_BASE_URL=... python evaluation/run_eval.py
```
