# Reviewer-Agent Quality Issues

This file records issues exposed by end-to-end reviewer-agent runs in Phase 5. It is intentionally descriptive only: no L0/L1/L2 data is modified in this round.

## Confirmed From Evaluation

- Reviewer recall is low on the current 10-case harness.
  Evidence: `evaluation/eval_report.md` reports aggregate recall `0.057`.
  Interpretation: the reviewer agent is conservative and often retrieves too few angles/rules for larger PRs.

- `review_process_and_compatibility` is still too broad and produces duplicate alignment findings.
  Evidence: `evaluation/reports/pr_10140.md` emits four separate `#align` comments from the same diff trigger.
  Interpretation: L2 contains several near-duplicate alignment/checklist rules that should likely collapse further or be grouped downstream before comment emission.

- The current diff-triggered angle augmentation is useful but over-eager for `#align`.
  Evidence: `pr_10140.md` is dominated by `#align` comments once the override fires.
  Interpretation: the heuristic recovers real workflow rules, but it can drown out more specific technical angles when metadata churn is incidental.

- Some high-level statement/generality rules are too abstract for direct diff adjudication.
  Evidence: `evaluation/reports/pr_10158.md` flags broad assumption minimization from file-level variable declarations.
  Interpretation: the retrieved rule is plausible, but not yet specific enough for strong automated review without richer semantic context.

- Rename/deprecation rules are strong enough to trigger useful comments, but they can over-assume missing compatibility shims from truncated diff evidence.
  Evidence: `evaluation/reports/pr_10218.md` and `pr_10256.md`.
  Interpretation: the agent sees rename-like patterns and infers missing aliases/deprecations, but the diff digest may omit nearby compatibility code.

## Data-Layer Follow-Ups Worth Considering Later

- Deduplicate `review_process_and_compatibility` further, especially around `#align`, deprecated aliases, and cleanup-scope rules.

- Add a downstream comment-collapsing layer so multiple retrieved rules about the same underlying issue become one reviewer comment.

- Tighten scope inference for proof-related rules.
  Known background issue: some `proof_structure_and_helper_lemmas` rules still carry `scope = rewrite`, which can skew retrieval filters.

- Improve examples coverage.
  Known background issue: roughly 17% of rules still lack `examples_positive`, which weakens explanation quality for reviewer comments.

- Revisit LLM retrieval planning for large PRs.
  The current planner tends to choose 2-5 angles correctly on small diffs, but large multi-commit patches still need either broader angle expansion or a second-pass sweep.
