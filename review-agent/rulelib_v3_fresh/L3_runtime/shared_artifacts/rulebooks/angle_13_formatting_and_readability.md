# Angle 13 Rulebook — Formatting And Readability

Frozen output from `l2_consolidator_v2`.

## 5196f220b2b2f2a6b3 — Line length Lines should not be longer than 100 characters.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 3 source familyies: mathlib_official_style, mathlib_style, mathlib_taste.
- Positive examples:
  - `985cf0494d6484a3` Line length Lines should not be longer than 100 characters. This makes files easier to read, especially on a small screen or in a small window. If you are editing with VS Code, th…
  - `99dcd0070980cdf8` Line Length Rule: Lines should not exceed 100 characters Breaking strategies: Metaprogramming (MetaM/TacticM) — same 100-char rule: Check for violations:
  - `a876f3bfc92110f0` Keep Lines Within 100 Characters All lines must stay within the 100-character width limit. This is enforced by linter even in porting PRs.

## fc1786e4f89f3cb33f — Tactic mode As we have already mentioned, when opening a tactic block, by is placed at the end of the line *preceding* the start of the tactic block, but not on its own line.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `d356bccd6121a46e` Tactic mode As we have already mentioned, when opening a tactic block, by is placed at the end of the line *preceding* the start of the tactic block, but not on its own line. Ever…
- Negative examples:
  - `0ebc43d2e4254ab0` Keep by on Its Own Line with Proper Block Indentation When the proof body for a line is a by block, keep by on its own line and indent the block contents. Do: Don't: Put by at the…

## 7b8c7461b4440c775f — Style Linter Auto-Fixes Are Advisory, Not Canonical Layout Rules Lint output is useful but not a full style oracle for indentation and layout.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c822815350e8dd77` Style Linter Auto-Fixes Are Advisory, Not Canonical Layout Rules Lint output is useful but not a full style oracle for indentation and layout. Do: follow the style guide for final…

## 338ae438c829c89014 — Have and let Short justification: single line Long justification: put on next line, indented Tactic mode justification: by on same line regardless of length

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0419f23f0c199d39` have and let Short justification: single line Long justification: put on next line, indented Tactic mode justification: by on same line regardless of length
  - `d03cad270be08d49` Line length：≤ 100 字符
  - `896da66a969aa61d` No ; in tactic sequences except for short single-line proofs

## b1b32338746e129685 — ⟨{ + } for Anonymous Struct Constructor on Multiple Lines When constructing an anonymous struct with multiple fields across lines, use ⟨{ ...

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a58a5a79a3a063f5` ⟨{ + } for Anonymous Struct Constructor on Multiple Lines When constructing an anonymous struct with multiple fields across lines, use ⟨{ ... }⟩ syntax with all fields at the same…
  - `ebacf951317c78fd` Struct Field Indentation: All Fields at Same Level in ⟨{...}⟩ When struct fields span multiple lines inside an anonymous constructor ⟨{...}⟩, all fields should be at the same inde…

## c9696243b238a38e9b — Trailing : Over Leading : In theorem declarations, prefer trailing : (the Lean 4 standard) over leading :.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e3e9fd2a8cd803ab` Trailing : Over Leading : In theorem declarations, prefer trailing : (the Lean 4 standard) over leading :.
- Negative examples:
  - `fa20ea94ec855d6e` Break at : First When wrapping theorem declarations or definitions, break at the : before breaking anywhere else in the type signature. Do: Don't: Break argument binders first whe…

## f9d79fa9652d0156cc — Empty Lines No empty lines inside declarations — linter enforces this.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `711b6d06717fe630` Empty Lines No empty lines inside declarations — linter enforces this. Use comments to separate logical blocks instead of blank lines.
  - `579c3e90adb645c3` No Blank Lines in Proof Bodies Without Comments Mathlib discourages blank lines inside proof bodies. If visual separation is needed, add a comment explaining the split. Do: Add a…

## 7a91c5d1fe996c71cb — Calculation Proofs (calc) Pattern: Key points: Align relation symbols (=, ≤, <) Justify each step Can use by for rewrites or direct proof terms

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: `d5577c00f04d23bdec`
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_style, mathlib_taste.
- Positive examples:
  - `f385a85b65167086` Calculation Proofs (calc) Pattern: Key points: Align relation symbols (=, ≤, <) Justify each step Can use by for rewrites or direct proof terms
  - `6785e5b133a18bda` Calculations (calc) Format: left-aligned, underscore _ left-justified for placeholders.

## 3e028812b1f7614c13 — Use one blank line between top-level declarations Separate consecutive top-level declarations with a single blank line.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `94e1be4627f5f279` Use one blank line between top-level declarations Separate consecutive top-level declarations with a single blank line. Avoid both cramped formatting and multiple blank lines. cod…

## db65e3b1d3ec504b03 — Two-Space Indentation Inside Proof Blocks Proof lines inside by blocks should use two spaces of indentation per nesting level, matching standard Lean 4 mathlib style.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ebc173889803112c` Two-Space Indentation Inside Proof Blocks Proof lines inside by blocks should use two spaces of indentation per nesting level, matching standard Lean 4 mathlib style. Do: Two spac…

## 84c06654837fcbc711 — Theorem and Definition Formatting Indent: 2 spaces additional indentation after theorem statement.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `54e13a47a18d1108` Theorem and Definition Formatting Indent: 2 spaces additional indentation after theorem statement. Operators: spaces both sides of :, :=, and infix operators. Multi-line arguments…

## 8058d8686b1ffa14aa — Structure Literals: Single-Line or One-Field-Per-Line When formatting structure literals, use one consistent layout strategy.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cfe9560fb06a9101` Structure Literals: Single-Line or One-Field-Per-Line When formatting structure literals, use one consistent layout strategy. Do: Keep all fields on one line for short literals, o…

## 6f8fe226cb1f854ea3 — Prefer <| Over $ in New Application Rewrites Keep application style aligned with current Lean 4 mathlib conventions in new edits.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bc7e5c6251a047da` Prefer <| Over $ in New Application Rewrites Keep application style aligned with current Lean 4 mathlib conventions in new edits. Do: Use <| for right-associated application chain…

## 9de7b07f6a6ad3780a — Maintain Consistent calc Block Style Within a File When a file uses calc blocks, maintain consistent style (e.g., all left-aligned or all indented) within the same file.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c253e1cc0a2dc665` Maintain Consistent calc Block Style Within a File When a file uses calc blocks, maintain consistent style (e.g., all left-aligned or all indented) within the same file. Mixing st…

## 38d4efcae429b51bd3 — Lean 4 Definition Bodies Use Indented Layout Lean 4 style enforces indented layouts in definition bodies, not just declaration signatures.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e8556c9c8b80528c` Lean 4 Definition Bodies Use Indented Layout Lean 4 style enforces indented layouts in definition bodies, not just declaration signatures.

## f29b6d03592339a5c1 — Keep Section-Level Indentation Flat Local sections organize declarations but do not change declaration indentation policy.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `622628b8c2733e93` Keep Section-Level Indentation Flat Local sections organize declarations but do not change declaration indentation policy. Do: Keep declarations inside section blocks aligned with…

## f19839650f32944fbf — Error Messages In linters and metaprogrammes, format printed data as: or indented multi-line:

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ef62f74163f2da38` Error Messages In linters and metaprogrammes, format printed data as: or indented multi-line:

## 69b659a110b9c84d42 — Don't Force a Newline After : If It Already Fits If a declaration fits within the width limit, keep the return type on the same line.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `44c51ec231fd11df` Don't Force a Newline After : If It Already Fits If a declaration fits within the width limit, keep the return type on the same line. If wrapping is needed, break at the : rather…

## 581e05f86cd719a669 — Docstring Wrapping at Semantic Boundaries Docstring fixes are reviewed for phrasing layout, not just wording correctness.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fef2142726e9221d` Batch 92 Signals: Docstring Wrapping at Semantic Boundaries Docstring fixes are reviewed for phrasing layout, not just wording correctness. Do: Split long docstrings at logical ph…

## d86888683c642cb31d — Continuation Indentation: 4 for Signatures, 2 for Bodies Use a consistent continuation offset in declarations and proofs.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `93b23a58a0dacdf9` Continuation Indentation: 4 for Signatures, 2 for Bodies Use a consistent continuation offset in declarations and proofs. Do: Indent wrapped type signatures by 4 spaces and proof…

## 26dba32b1f61f1e865 — Calculations There is some flexibility in how you write calculational proofs, although there are some rules enforced by the syntax requirements of calc itself.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `f50717085b92bc6b` Calculations There is some flexibility in how you write calculational proofs, although there are some rules enforced by the syntax requirements of calc itself. However, there are…

## d5577c00f04d23bdec — Avoid Hanging by in Tuple and Constructor Arguments Break before by so each tuple or constructor argument stays visually attached to its parent term.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: `7a91c5d1fe996c71cb`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1354405126e3722d` Avoid Hanging by in Tuple and Constructor Arguments Do: Break before by so each tuple or constructor argument stays visually attached to its parent term. Don't: Start a later tupl…

## 0b75023fec8fdd8735 — Avoid Gratuitous Vertical Expansion Port cleanups should not add extra blank-line blocks when the proof is already readable.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f3a63cb599499932` Avoid Gratuitous Vertical Expansion Port cleanups should not add extra blank-line blocks when the proof is already readable. Do: Keep short proofs compact when each step is clear…

