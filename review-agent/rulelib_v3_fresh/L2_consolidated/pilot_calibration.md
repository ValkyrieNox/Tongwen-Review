# Pilot Calibration Report

- Pilot angles: formatting_and_readability, review_process_and_compatibility
- Chosen Stage A threshold: 0.18

## Threshold Grid

| Angle | Threshold | Before | Clusters | Avg Cluster Size |
|---|---:|---:|---:|---:|
| `formatting_and_readability` | 0.16 | 33 | 23 | 1.43 |
| `review_process_and_compatibility` | 0.16 | 454 | 263 | 1.73 |
| `formatting_and_readability` | 0.18 | 33 | 23 | 1.43 |
| `review_process_and_compatibility` | 0.18 | 454 | 285 | 1.59 |
| `formatting_and_readability` | 0.20 | 33 | 24 | 1.38 |
| `review_process_and_compatibility` | 0.20 | 454 | 305 | 1.49 |
| `formatting_and_readability` | 0.22 | 33 | 25 | 1.32 |
| `review_process_and_compatibility` | 0.22 | 454 | 327 | 1.39 |
| `formatting_and_readability` | 0.24 | 33 | 26 | 1.27 |
| `review_process_and_compatibility` | 0.24 | 454 | 351 | 1.29 |
| `formatting_and_readability` | 0.26 | 33 | 27 | 1.22 |
| `review_process_and_compatibility` | 0.26 | 454 | 364 | 1.25 |

## formatting_and_readability

- Before: 33
- After: 23

- `cluster_c2a3740b32d967` size=4 rep=`985cf0494d6484a3` statement=Line length Lines should not be longer than 100 characters.
- `cluster_4497b9d5fa84d4` size=3 rep=`0419f23f0c199d39` statement=Have and let Short justification: single line Long justification: put on next line, indented Tactic mode justification: by on same line regardless of length
- `cluster_34a53fa4e5e0ae` size=2 rep=`a58a5a79a3a063f5` statement=⟨{ + } for Anonymous Struct Constructor on Multiple Lines When constructing an anonymous struct with multiple fields across lines, use ⟨{ ...
- `cluster_6a1ee10d9e73f7` size=2 rep=`e3e9fd2a8cd803ab` statement=Trailing : Over Leading : In theorem declarations, prefer trailing : (the Lean 4 standard) over leading :.
- `cluster_e37f7e0bda7132` size=2 rep=`d356bccd6121a46e` statement=Tactic mode As we have already mentioned, when opening a tactic block, by is placed at the end of the line *preceding* the start of the tactic block, but not on its own line.
- `cluster_08ea1a1bf10630` size=2 rep=`711b6d06717fe630` statement=Empty Lines No empty lines inside declarations — linter enforces this.
- `cluster_437a6c64284395` size=2 rep=`f385a85b65167086` statement=Calculation Proofs (calc) Pattern: Key points: Align relation symbols (=, ≤, <) Justify each step Can use by for rewrites or direct proof terms
- `cluster_62d469c4bf335a` size=1 rep=`94e1be4627f5f279` statement=Use one blank line between top-level declarations Separate consecutive top-level declarations with a single blank line.
- `cluster_16cc76c73d60ff` size=1 rep=`ebc173889803112c` statement=Two-Space Indentation Inside Proof Blocks Proof lines inside by blocks should use two spaces of indentation per nesting level, matching standard Lean 4 mathlib style.
- `cluster_f6129dfc8a9907` size=1 rep=`54e13a47a18d1108` statement=Theorem and Definition Formatting Indent: 2 spaces additional indentation after theorem statement.
- `cluster_18406df8621707` size=1 rep=`c822815350e8dd77` statement=Style Linter Auto-Fixes Are Advisory, Not Canonical Layout Rules Lint output is useful but not a full style oracle for indentation and layout.
- `cluster_aae1bbd355efaf` size=1 rep=`cfe9560fb06a9101` statement=Structure Literals: Single-Line or One-Field-Per-Line When formatting structure literals, use one consistent layout strategy.

## review_process_and_compatibility

- Before: 454
- After: 285

- `cluster_27c8769a651b22` size=16 rep=`7b7f3a8c65c2d3a1` statement=Forward-Ports: One Commit per Mathlib3 PR When forward-porting, keep commits one-to-one with mathlib3 commits.
- `cluster_9c1c3fc2d7aabf` size=9 rep=`c54e0ad04c7a3174` statement=Don't Merge Before CI Finishes
- `cluster_a840d0f207319b` size=7 rep=`c9684acfbd6d80d1` statement=Use #noalign for Intentional Non-Correspondence When a Lean 3 declaration no longer has a direct Lean 4 counterpart, mark that explicitly.
- `cluster_db058e767566c4` size=7 rep=`76c313dc4278c4d9` statement=Porting Note for Deleted @[simp] Lemmas When removing a @[simp] lemma that was in mathlib3, add a porting note explaining why.
- `cluster_4c50098f2aff83` size=7 rep=`d7a97966cd20c435` statement=Keep Scope Tight Unrelated files and features must be split into separate PRs.
- `cluster_25e2986be3408f` size=5 rep=`12df59a0e6057788` statement=Rebase Branches Without Follow-Up Merge Commits After rebasing a port branch, keep history linear.
- `cluster_e67a1eb48ddbed` size=5 rep=`b1fefca0d4981a29` statement=Preserve compatibility when renaming declarations or modules When renaming or moving declarations, provide `@[deprecated]` aliases; when moving files, leave a deprecated shim modu…
- `cluster_baa46727618bf8` size=5 rep=`987e8ef6f0b4a205` statement=New Linter Suppressions Must Be Local and Justified For new temporary lint suppressions, prefer explicit local @[nolint ...] with a reason and upstream tracking link.
- `cluster_e2b1465d8b4941` size=5 rep=`31caa001c37cf0d8` statement=Missing Conditions in Docstrings Should Be Added When a docstring is missing a necessary condition, add it.
- `cluster_19a543e3a5fdf0` size=5 rep=`ceee5c904f1a5f9c` statement=Keep Existing #align Entries During Cleanup Cleanup PRs should preserve valid alignment metadata.
- `cluster_f59a0c8c97ec6f` size=5 rep=`65be1f99c6baf284` statement=#align Targets Must Already Exist Only add #align entries when the target mathlib4 declaration is present.
- `cluster_8b18715be77722` size=4 rep=`ee4569787e05d0f5` statement=Use ` documentation COVERED pr_reviews_only

