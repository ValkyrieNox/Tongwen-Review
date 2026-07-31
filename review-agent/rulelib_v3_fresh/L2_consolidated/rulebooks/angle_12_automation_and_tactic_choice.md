# Angle 12 Rulebook — Automation And Tactic Choice

Frozen output from `l2_consolidator_v2`.

## afe29bcea18441abc4 — Use lt_succ_self Not lt.base for n < n + 1 When referring to n < n + 1, use lt_succ_self rather than lt.base.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1b9ab307073b5ff9` Use lt_succ_self Not lt.base for n < n + 1 When referring to n < n + 1, use lt_succ_self rather than lt.base. Do: exact lt_succ_self Don't: exact lt.base — less descriptive name R…

## 146352f5b053b29309 — Unsafe Functions Need Docstrings Explaining Why They're Unsafe Functions that assert data validity without proving it are marked unsafe.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `055971ff1b1f29b6` Unsafe Functions Need Docstrings Explaining Why They're Unsafe Functions that assert data validity without proving it are marked unsafe. The docstring must explain what the caller…

## 1305612ef1324d3b21 — Parser .missing Nodes Require Defensive Coding When parsing or traversing syntax, .missing nodes indicate parse failures.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b90e0e417e9172e4` Parser .missing Nodes Require Defensive Coding When parsing or traversing syntax, .missing nodes indicate parse failures. Metaprograms must handle these defensively or they will s…

## 08a0d4dd42539551b9 — Do Not Drop Simp.Result in Abstraction Layers When implementing abstraction layers that consume and propagate simp results (e.g., AtomM.addAtom), never silently discard the Simp.Result.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8839e8c1f224c18c` Do Not Drop Simp.Result in Abstraction Layers When implementing abstraction layers that consume and propagate simp results (e.g., AtomM.addAtom), never silently discard the Simp.R…

## 34762201e0fda32e79 — Auto-Param Tactic Wrappers Must Be Terminal Tactic wrappers used by auto-params must fail fast when they do not close goals.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `e82d0d3472f5738a` Auto-Param Tactic Wrappers Must Be Terminal Tactic wrappers used by auto-params must fail fast when they do not close goals. Do: Set wrapper options such as terminal := true for a…

## 770234ccab109902f6 — Simplify before arithmetic normalization Run targeted `simp` first to rewrite definitions and obvious identities, then call `ring_nf`, `norm_num`, `field_simp`, `linarith`, or similar tactics.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 4
- Conflicts: `b50e4d2c976833e875`
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `341811728621eeac` Simplify before arithmetic normalization Run targeted `simp` first to rewrite definitions and obvious identities, then call `ring_nf`, `norm_num`, `field_simp`, `linarith`, or sim…
  - `079c9b9358ae0031` Prefer the simplest applicable specialized lemma or tactic Use the straightforward API lemma or domain tactic first, such as `positivity`, `norm_num`, `ring`, `linarith`, `omega`,…
  - `f37d376c1940f008` Prefer the right normalization tactic for the domain Use specialized tactics such as `ring`, `ring_nf`, `abel`, `field_simp`, `field`, `linarith`, `nlinarith`, `norm_num`, `norm_c…

## 53cb2bbb22d5167318 — Prefer structured destructuring tactics Use `rcases`, `obtain`, and `rintro` to unpack `∃`, `∧`, `∨`, sigma types, and constructor arguments.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `955bed7f5249a91d` Use `rintro` to combine introduction and destructuring When you immediately destruct introduced hypotheses, use `rintro` instead of `intro` followed by `rcases` or `cases`. tactic…
  - `775403fe543759a7` rintro over obtain/cases Chains Prefer rintro over obtain/cases chains for destructuring. Reference (PR 9992, jcommelin):
  - `df09d67ddc36b8fd` obtain ⟨a, b⟩ with Anonymous Constructor Use obtain ⟨a, b⟩ with the anonymous constructor \<a, b\> syntax for destructuring exists/prod witnesses cleanly. Do: obtain ⟨a, b⟩ := hwi…
- Negative examples:
  - `6fb7c3b44e6a7365` Prefer structured destructuring tactics Use `rcases`, `obtain`, and `rintro` to unpack `∃`, `∧`, `∨`, sigma types, and constructor arguments. Avoid manual `cases` chains when stru…

## ac6eea05729fac9ab7 — Meta-Level Changes Require Corresponding Test Cases When changing meta-level code (linters, tactics, formatters), add test cases to verify the change works correctly.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5bd4d1480f8cb7d5` Meta-Level Changes Require Corresponding Test Cases When changing meta-level code (linters, tactics, formatters), add test cases to verify the change works correctly. A meta-level…
  - `3735f81839eebda7` Linter Code Written in Python Is Fragile; Lean Is Preferred Meta-level automation (linters, formatters) should be written in Lean when possible. Python scripts that parse Lean cod…
  - `7f69ee2cf7ab1589` Add Test Cases for All Meta-Level Changes When changing meta-level code (tactics, pp options, elaborator behavior), add explicit test cases demonstrating the new behavior. Do: Add…

## 65a5121cbde83fdb3e — Use aesop_cat for Proposition Automation in Category Ports Category-port cleanup should replace legacy proposition automation with the current tactic.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c8eb392f31f60781` Use aesop_cat for Proposition Automation in Category Ports Category-port cleanup should replace legacy proposition automation with the current tactic. Do: Replace legacy obviously…
  - `7dbf8cf8dbbd1937` aesop_cat for Category Theory Proofs In category theory, prefer aesop_cat for closing proposition goals. Reserve explicit simp/rw for when aesop_cat doesn't suffice. Do: by aesop_…
  - `6946c65333bdbef3` aesop_cat for Category Theory Proposition Automation Replace legacy obviously or tidy automation with aesop_cat in category theory ports. Do: by aesop_cat for closing proposition…

## 4eb92e6abc7e035340 — WithNewMCtxDepth Makes Most Metavariables Unassignable After withNewMCtxDepth, most existing metavariables become unassignable.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c9f850c092c7bcfe` withNewMCtxDepth Makes Most Metavariables Unassignable After withNewMCtxDepth, most existing metavariables become unassignable. Only metavariables created during constant instanti…
  - `83e66ff558dc1d53` mkAppM Checks for Unassignable Metavariables mkAppM checks that the result does not contain unassignable metavariables — it does not check for all metavariables. Do: Be aware that…

## 9b285693e6fcd29860 — Use heavy automation sparingly and usually terminally Avoid search tactics when a short direct proof is clearer.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `af2c7429fd01d21b` Replace search tactics with explicit final code Tactics such as `exact?`, `apply?`, and `simp?` are for discovery, not committed proof scripts. Replace them with the concrete lemm…
- Negative examples:
  - `d1d8f83243956f82` Use heavy automation sparingly and usually terminally Avoid search tactics when a short direct proof is clearer. If you use them, prefer terminal use or tightly controlled rule se…

## 3a4af922b8bd4238e8 — Use Interpolated Strings in throwError Messages When writing error messages in meta code, use interpolated strings (s!"...") for readable, variable-containing error output.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `eb7d9ce7d4cf0f1c` Use Interpolated Strings in throwError Messages When writing error messages in meta code, use interpolated strings (s!"...") for readable, variable-containing error output. Do: th…
  - `ebb9c87153006f01` Quotient Type Structure Parameters Can Cause Type Mismatch When constructing R ⧸ I or similar quotient types, the structure parameters (reducible arguments) can cause type mismatc…

## a61ddb561d3921f524 — Squeezing simp calls Unless performance is particularly poor or the proof breaks otherwise, *terminal simp calls* (a simp call is terminal if it closes the current goal or is only followed by flexible tactics such as ring, field_simp, aeso…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `49d0a4cfa938c86c` Squeezing simp calls Unless performance is particularly poor or the proof breaks otherwise, *terminal simp calls* (a simp call is terminal if it closes the current goal or is only…
- Negative examples:
  - `a605eb043916056c` simp Calls Do not squeeze terminal simp calls (those closing the goal or followed only by ring, field_simp, aesop). Reasons:

## 9ffe4218c9484f6d58 — Simp.Result Pipelines over Manual Plumbing When implementing simp-driven tactics, prefer Simp.Result combinators over manual Expr × Expr pairing.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `be59369d54e56bfa` Simp.Result Pipelines over Manual Plumbing When implementing simp-driven tactics, prefer Simp.Result combinators over manual Expr × Expr pairing.
  - `b1411ee8e04f4e79` positivity over Manual Nonnegativity Reasoning Replace explicit mul_nonneg, div_nonneg, norm_nonneg, pow_nonneg with {by positivity} throughout analysis/measure theory. Reference…

## c73b9d0597fcc6e8a2 — Should Use Minimal Imports for Actionable Suggestions When implementing rewrite suggestion tactics, keep the import set as small as possible.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `926b152a8b27c097` rw? Should Use Minimal Imports for Actionable Suggestions When implementing rewrite suggestion tactics, keep the import set as small as possible. Too many imports causes rw? to pr…
  - `5f00c765e8730fe5` Filter Low-Value Injectivity Rewrites in Rewrite-Suggestion Tactics Rewrite-suggestion tactics should prioritize actionable rewrites. Do: Exclude injectivity-only artifacts such a…

## 89e129c56081cb8f69 — Rcases Over cases' in Lean 4 For recursive destructuring, rcases is preferred over cases' in new Lean 4 code.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2d3ce1411a6fb221` cases / intro Patterns: Prefer rcases / rintro in Lean 4 For new Lean 4 code, use rcases directly and rintro for introduction with pattern matching. Reserve cases/intro for compat…
- Negative examples:
  - `11fc9488de11e22c` rcases Over cases' in Lean 4 For recursive destructuring, rcases is preferred over cases' in new Lean 4 code. Do: rcases h with ⟨a, b⟩ — recursive destructuring in one step Don't:…

## ce7776f293d2103e5f — Prefer specialized automation over broad automation When a specialized tactic matches the domain, use it instead of broad search tactics like `aesop`, `grind`, `library_search`, `exact?`, or `apply?`.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0e5a73dcf37a2055` Prefer specialized automation over broad automation When a specialized tactic matches the domain, use it instead of broad search tactics like `aesop`, `grind`, `library_search`, `…
- Negative examples:
  - `88bee21c303dc823` Keep automation focused and curated When using tactics like `grind` or `apply_rules`, supply only the lemmas they actually need, for example with `only [...]`. Do not stack heavy…

## 9559cc63740ea84479 — Prefer `rfl` for definitional equalities If the goal is definitionally true, close it with `rfl` rather than heavier automation.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `1bbf545633ea4d3c` Prefer `rfl` for definitional equalities If the goal is definitionally true, close it with `rfl` rather than heavier automation. Also use `rfl` patterns in destructuring when they…
  - `c2b47fee3791fcf9` Use deriveNat for Numerals in norm_num Extensions The canonical way to get a numeral expression in norm_num extensions is deriveNat, which handles definitional equality correctly.…

## 7d12e651f42c8fb7b5 — Note Returns (term, newGoal) in Tactic Code When using note inside tactic code, it returns a pair where the second element is the new goal.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `047929154f73661c` note Returns (term, newGoal) in Tactic Code When using note inside tactic code, it returns a pair where the second element is the new goal. Do: Destructure as let ⟨p, goal'⟩ := No…
  - `6705e18e71cf5fef` elabTermWithHoles Returns (type, newGoal) When using elabTermWithHoles, the return value is a pair: the synthesized type and the remaining goal. Do: Destructure as (type, newGoal)…

## b50e4d2c976833e875 — Do not use `simp` as a substitute for arithmetic automation Use `norm_num`, `omega`, `linarith`, `positivity`, `ring`, `ring_nf`, `field_simp`, and similar tactics for numeric or algebraic side conditions.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: `770234ccab109902f6`, `7e578a9a4bf73dd807`, `de8e359d157bdbf885`
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `b67d38db38b1cafd` all_goals positivity with field_simp Batch-discharge multiple side conditions using all_goals positivity with field_simp. Reference (PRs 9548-9549):
- Negative examples:
  - `321e99287f2f4569` Do not use `simp` as a substitute for arithmetic automation Use `norm_num`, `omega`, `linarith`, `positivity`, `ring`, `ring_nf`, `field_simp`, and similar tactics for numeric or…

## 647ee897545ba7b21f — Configure Category Automation with Local aesop Rule Attributes Use local attribute [aesop ...

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a8c29cc513ea9261` Configure Category Automation with Local aesop Rule Attributes Do: Use local attribute [aesop ... (rule_sets [CategoryTheory])] declarations when aesop_cat needs category-specific…
  - `baf9c3b344011320` Tune aesop Rule Penalties in Rule Sets When broad and specific automation lemmas compete, explicitly set penalties so search order matches proof intent. Do: Assign higher penaltie…

## b97c65ceb3301bd4fa — Avoid Sledgehammer Arithmetic Tactics for Simple Goals Performance-sensitive reviews regularly ask to replace heavy arithmetic tactics when the goal is elementary.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `996fe34469844ed0` Avoid Sledgehammer Arithmetic Tactics for Simple Goals Performance-sensitive reviews regularly ask to replace heavy arithmetic tactics when the goal is elementary. Do: prefer ligh…
  - `70febb7fe32084fb` Avoid Heavy Tactics for Trivial Goals Avoid heavy tactics (nlinarith, field_simp) for trivial goals — prefer library norms. Reference (PR 10377, loefflerd):

## 753f74713cc0d8b254 — WithSynthesize for Meta/Elaborator Tactics Use withSynthesize | withMainContext pattern for elaborators that need to synthesize universe metavariables before pretty-printing.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `182431bfe169963d` withSynthesize for Meta/Elaborator Tactics Use withSynthesize | withMainContext pattern for elaborators that need to synthesize universe metavariables before pretty-printing. Refe…

## f47237923f0ccefa0a — Use withUnpickle to Avoid Use-After-Free Bugs Calling .1 (projection) directly on unpickle results risks use-after-free bugs in the Lean 4 memory model.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `4e4483d6b1020d4b` Use withUnpickle to Avoid Use-After-Free Bugs Calling .1 (projection) directly on unpickle results risks use-after-free bugs in the Lean 4 memory model. Do: Use withUnpickle which…

## bc49996a8d6dbbb4e5 — Use theorem for Purely Propositional Declarations, def for Data When a declaration is purely propositional (no data is computed), use theorem rather than def.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bd5edf492996e658` Use theorem for Purely Propositional Declarations, def for Data When a declaration is purely propositional (no data is computed), use theorem rather than def. This makes the decla…

## 21fbd693df914ca6ab — Use dedicated automation for function properties For continuity, measurability, and similar goals, use the dedicated automation such as `fun_prop` and measurability tactics, and tag supporting lemmas with the appropriate attributes rather…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `25334afdb06ec366` Use dedicated automation for function properties For continuity, measurability, and similar goals, use the dedicated automation such as `fun_prop` and measurability tactics, and t…

## 0ad87bb964c66ac4a7 — Use `positivity` for positivity and nonnegativity side goals When the goal is of the form `0 ≤ _` or `0 < _`, especially after `gcongr` or algebraic preprocessing, try `positivity` first.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f345fb098e293f1e` Use `positivity` for positivity and nonnegativity side goals When the goal is of the form `0 ≤ _` or `0 < _`, especially after `gcongr` or algebraic preprocessing, try `positivity…

## 1fb8aaa0e2a9df90e4 — Use `norm_num` for concrete numerical goals When the goal is straightforward arithmetic with concrete numerals, prefer `norm_num`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `449dd5067f7631fc` Use `norm_num` for concrete numerical goals When the goal is straightforward arithmetic with concrete numerals, prefer `norm_num`. Use `by decide` only after simplification has re…

## de8e359d157bdbf885 — Use `field_simp` or `field` only when denominators are the issue Use `field_simp` as preprocessing to clear denominators once the goal is in the right shape, and provide the needed nonzero side conditions explicitly.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: `b50e4d2c976833e875`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f92f7d3be95943d9` Use `field_simp` or `field` only when denominators are the issue Use `field_simp` as preprocessing to clear denominators once the goal is in the right shape, and provide the neede…

## edbf0293958936920b — Use `field_simp` only in its proper role Use `field_simp` to clear denominators in expressions involving division or inverses, typically near the end of a proof and often followed by `ring`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d9518df51690f070` Use `field_simp` only in its proper role Use `field_simp` to clear denominators in expressions involving division or inverses, typically near the end of a proof and often followed…

## d43f8ca9916e4a0b27 — Use Explicit Terms for Data Fields Data-valued structure fields should be filled explicitly, not by proposition-oriented automation.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fcc667446eb82726` Use Explicit Terms for Data Fields Data-valued structure fields should be filled explicitly, not by proposition-oriented automation. Do: Write explicit constructor terms for data…

## e16559f5e2517f90fd — Use Arithmetic Solvers for Arithmetic Contradictions Arithmetic contradictions should use arithmetic tactics, not propositional fallback.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `50b8349714fe5559` Use Arithmetic Solvers for Arithmetic Contradictions Arithmetic contradictions should use arithmetic tactics, not propositional fallback. Do: Use linarith or nlinarith for linear…

## cd3e805bfb78165095 — Suppress_compilation Attribute for Development Use suppress_compilation attribute to suppress compilation warnings during development of complex proofs.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f10053a6214abfa0` suppress_compilation Attribute for Development Use suppress_compilation attribute to suppress compilation warnings during development of complex proofs. Reference (PR 9556):

## 8b6e1b7194df73204e — Subtype.mk <| by Idiom for Readable toFun Writing action toFun as Subtype.mk (Y.ρ g y.val) <| by intro hx; ...

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e9dcccdd633bd703` Subtype.mk <| by Idiom for Readable toFun Writing action toFun as Subtype.mk (Y.ρ g y.val) <| by intro hx; ... instead of nested Exists destructuring. Reference (PR 9879, joelriou…

## 69ffe7311148f3f657 — Space After ← in Do-Blocks In do blocks, use a space after the ← arrow for readability.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d90d8fef9afe0198` Space After ← in Do-Blocks In do blocks, use a space after the ← arrow for readability. Do: x ← expr Avoid: x←expr without space Reference (PR 7890, thorimur): "Use a space after…

## bc5182d501851433ee — Simp (config := { singlePass := true }) With Comment When Restoring When a simp configuration option like singlePass := true is needed for correctness and was previously removed, restore it with a comment explaining the PR reference.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9cc9c305062a9cb6` simp (config := { singlePass := true }) With Comment When Restoring When a simp configuration option like singlePass := true is needed for correctness and was previously removed,…

## 8a2fd59727c1d09cf7 — Scope attribute [-simp] Edits and Verify Restoration Simp-attribute edits for local proof repair should stay local and should not leak globally.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `115e007150cfd3de` Scope attribute [-simp] Edits and Verify Restoration Simp-attribute edits for local proof repair should stay local and should not leak globally. Do: Apply attribute [-simp] in the…

## c56623dafbb0fb6c63 — Qq-ify Should Be Comprehensive Across a Module When Qq-ifying a module, extend it to follow-up functions as well.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cfcca2e13c259928` Qq-ify Should Be Comprehensive Across a Module When Qq-ifying a module, extend it to follow-up functions as well. Do: Qq-ify synthesizeUsingTactic' alongside synthesizeUsingTactic…

## a1c4d61db7a8f3a75b — Put tests and non-library material outside core library files Do not leave regression tests, tactic tests, exploratory `example`s, scripts, or counterexamples in production `Mathlib` files.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `afbbdbe4a3e9e1f8` Put tests and non-library material outside core library files Do not leave regression tests, tactic tests, exploratory `example`s, scripts, or counterexamples in production `Mathl…

## 8c970f97327de1f895 — Preserve source positions and good error messages in macros Macro expansions should keep errors pointing at the relevant user syntax.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `f3dc9a9145e5064a` Preserve source positions and good error messages in macros Macro expansions should keep errors pointing at the relevant user syntax. Do not obscure failures by losing source loca…

## 67c576d978cd119731 — Preserve Established Tactic Semantics During Ports When porting Lean 3 tactics, match established behavior unless an intentional change is documented and justified.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2eb4213961f88a1e` Preserve Established Tactic Semantics During Ports When porting Lean 3 tactics, match established behavior unless an intentional change is documented and justified.

## 927b67eea76399f6d6 — Preprocessor Bail-Out Guard Use if e.hasLooseBVars then return s else with "should be rewritten" comment as a preprocessor bail-out guard.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1b9b2665f15a7650` Preprocessor Bail-Out Guard Use if e.hasLooseBVars then return s else with "should be rewritten" comment as a preprocessor bail-out guard. Reference (PR 10343):

## 7e578a9a4bf73dd807 — Prefer existing automation when it is the intended tool When a goal is a standard algebraic, arithmetic, bitvector, positivity, or regularity consequence already supported by Mathlib, use tools like `ring`, `omega`, `norm_num`, `positivity…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: `b50e4d2c976833e875`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `6a7a6601f0035214` Prefer existing automation when it is the intended tool When a goal is a standard algebraic, arithmetic, bitvector, positivity, or regularity consequence already supported by Math…

## 91d5bbe49559e62815 — Place Utility Functions in Mathlib/Lean/Meta/Basic.lean When defining meta-level helper functions or utilities that are used across multiple files, place them in the appropriate location in Mathlib/Lean/Meta/ (e.g., Basic.lean for foundati…

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `153cb841f14b0783` Place Utility Functions in Mathlib/Lean/Meta/Basic.lean When defining meta-level helper functions or utilities that are used across multiple files, place them in the appropriate l…

## 89c79101a0bfa4ee31 — Performance Improvements Require Benchmarking Before Merge Performance-related changes (especially compilation speedups or heartbeat reductions) need benchmarking to verify they actually help and do not cause regressions elsewhere.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b59422d9e9d74bb6` Performance Improvements Require Benchmarking Before Merge Performance-related changes (especially compilation speedups or heartbeat reductions) need benchmarking to verify they a…

## 3bd07b1a583d068c45 — Omega over linarith for Performance + Style Prefer omega over linarith for arithmetic goals — faster and cleaner.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5b36b0c9109dd7d7` omega over linarith for Performance + Style Prefer omega over linarith for arithmetic goals — faster and cleaner. Reference (PR 9589, alexjbest):

## a8d56f990987940ac1 — Mk_eq Attribute New attribute generating equality lemmas foo_eq : @foo = fun ...

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `617fb4b0d93f727c` mk_eq Attribute New attribute generating equality lemmas foo_eq : @foo = fun ... ↦ _ (vs mkIff which generates iff lemmas). Reference (PR 9659): Generalization of the mkIff attrib…

## cdc9498f695ee1dd48 — Match Lean 3 Edge Behavior in Ports When porting a tactic, read the implementation to understand edge cases.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e0166fa9851e40a8` Match Lean 3 Edge Behavior in Ports When porting a tactic, read the implementation to understand edge cases. Test that the port matches Lean 3 behavior exactly.

## c47212a44b5ecb99e1 — Linarith Preference for Equality Proofs For equality proofs, linarith avoids definitional equality issues.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `126b39830f7e530f` linarith Preference for Equality Proofs For equality proofs, linarith avoids definitional equality issues. Do: linarith for arithmetic equality proofs Don't: rw/simp when linarith…

## da21919a1845015e21 — Lambda Abstraction in norm_num Proofs Hinders Subterm Sharing When implementing norm_num rewrite rules, lambda-abstracting subterms prevents pointer sharing for identical subterms, which is important for efficiency.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e04e034cdf87c0fc` Lambda Abstraction in norm_num Proofs Hinders Subterm Sharing When implementing norm_num rewrite rules, lambda-abstracting subterms prevents pointer sharing for identical subterms…

## 7c4a0780c3a9788295 — Keep Nonterminal Wrappers as Explicit Exploration Tools Nonterminal variants are useful for local debugging and tactic exploration only.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `51570513e35e9160` Keep Nonterminal Wrappers as Explicit Exploration Tools Nonterminal variants are useful for local debugging and tactic exploration only. Do: Provide clearly named exploratory vari…

## 979f6e196761c77c72 — For Quoted Natural Literals with Known Type When elaborating a quoted natural number literal with a known type, prefer natLit!

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cd107bd6d5ddb2bf` Use natLit! for Quoted Natural Literals with Known Type When elaborating a quoted natural number literal with a known type, prefer natLit! over natLit? — natLit! produces a compil…

## d24881a4c9cdbdfad0 — Drop elab_as_elim When It Blocks Recursor Inference Remove elab_as_elim and pass explicit recursor fields when apply no longer infers induction data.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f032a893a2538f37` Drop elab_as_elim When It Blocks Recursor Inference Do: Remove elab_as_elim and pass explicit recursor fields when apply no longer infers induction data. Don't: Keep elab_as_elim…

## 34817e90df51c39173 — DeriveBool Replaces Manual haveI' in Norm Num Extensions In norm_num extensions, using deriveBool rather than manually constructing haveI' instances.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `90666cb36e4566d2` deriveBool Replaces Manual haveI' in Norm Num Extensions In norm_num extensions, using deriveBool rather than manually constructing haveI' instances. Reference (PR 9532, dwrensha)…

## 169ca6bfd999406b2a — Change with Placeholder ?_ Doesn't Work as Expected change followed by ?_ does not produce the intended placeholder goal.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e023abdbd0469823` change with Placeholder ?_ Doesn't Work as Expected change followed by ?_ does not produce the intended placeholder goal. Structure updates should be done differently. Do: Use exp…

## d07052e9be651acea6 — Add focused tests for new tactic or extension behavior For changes such as tactic registrations, positivity extensions, syntax extensions, or custom attributes, add a small dedicated test so the new behavior is exercised explicitly.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e3f3472959a4dcb2` Add focused tests for new tactic or extension behavior For changes such as tactic registrations, positivity extensions, syntax extensions, or custom attributes, add a small dedica…

## 176bf37616fb0467d7 — Add Axiom-Freedom Regression Tests for Choice Removal Add executable checks such as #guard_msgs in #print axioms ...

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `73b00b39247cd275` Add Axiom-Freedom Regression Tests for Choice Removal Do: Add executable checks such as #guard_msgs in #print axioms ... when refactoring tactics to remove Classical.choice depend…

## 37bdfcc3f03c1d57e5 — @[simps (cfg := { simpAP osy })] — Controlling Simp Attribute Priority When simps-generated lemmas compete with each other or with existing simp lemmas, control firing order with simpAP in the simps config.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7568c9e169a46070` @[simps (cfg := { simpAP osy })] — Controlling Simp Attribute Priority When simps-generated lemmas compete with each other or with existing simp lemmas, control firing order with…

## 421905b599df75b22f — @[grw] Attribute for Rewrite-Specialized Lemmas The @[grw] attribute tags lemmas for the grw (generalized rewrite) tactic, which handles relation-specific rewrite steps (e.g., <, ≤).

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d6fba3f0ab1cc4be` @[grw] Attribute for Rewrite-Specialized Lemmas The @[grw] attribute tags lemmas for the grw (generalized rewrite) tactic, which handles relation-specific rewrite steps (e.g., <,…

## d272fb2265d97d2606 — Wrap Tactic Function Bodies in Id.run do for Early Returns When implementing multi-case tactic functions with early returns, wrap the body in Id.run do so that return exits early from the function rather than from the monad.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c853a6b890f99f1b` Wrap Tactic Function Bodies in Id.run do for Early Returns When implementing multi-case tactic functions with early returns, wrap the body in Id.run do so that return exits early…

## 600adfbae733248a4a — Where Sections for Organizing Related Instance Sections When a file has multiple related section blocks (e.g., a theorem with multiple variable scopes), where blocks can provide better locality than top-level variable declarations.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1a17c0552fc23221` where Sections for Organizing Related Instance Sections When a file has multiple related section blocks (e.g., a theorem with multiple variable scopes), where blocks can provide b…

## 1d2730fab4e149df59 — Use initialize registerTraceClass Over Debug Flags When implementing tactics, use the standard initialize registerTraceClass interface instead of debug flags.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8ed1f04f51625717` Use initialize registerTraceClass Over Debug Flags When implementing tactics, use the standard initialize registerTraceClass interface instead of debug flags. Do: Don't: Use debug…

## 44c968de28ecaea190 — Use attribute [refl] Eq.refl for Focused rw?

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4b8494c7a6f7523a` Use attribute [refl] Eq.refl for Focused rw? Suggestions When you need a single rw? suggestion and the environment is noisy, add attribute [refl] Eq.refl locally. This limits sugg…

## c5d9933052a622eb90 — Use Explicit Automation Attributes for Reusable Measurability Paths For reusable measurability and strong-measurability lemmas, declare the intended automation entrypoint directly.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9fa4a9c9dda098e8` Use Explicit Automation Attributes for Reusable Measurability Paths For reusable measurability and strong-measurability lemmas, declare the intended automation entrypoint directly…

## 57c250a45ed5ecf231 — Make Internal Tactic Limits User-Settable Options When a tactic has an internal limit that may need adjustment (e.g., to handle large inputs), expose it as a user-settable option rather than changing the default.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9d2618dcbccea430` Make Internal Tactic Limits User-Settable Options When a tactic has an internal limit that may need adjustment (e.g., to handle large inputs), expose it as a user-settable option…

## 405c4f46abf8153e61 — Instantiate Metavariables Before Using Them in apply_fun and Similar Tactics When a metavariable appears in the goal type and apply_fun or congr fails, instantiate the metavariables first.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3a3d5bc1c213f2f1` Instantiate Metavariables Before Using Them in apply_fun and Similar Tactics When a metavariable appears in the goal type and apply_fun or congr fails, instantiate the metavariabl…

## 5ea63d44090a55d6f3 — For Partial Definitions That Might Fail When defining a function that represents a partial algorithm (i.e., it may fail to find a result), use def fix?

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2517103be9ad165f` def fix? for Partial Definitions That Might Fail When defining a function that represents a partial algorithm (i.e., it may fail to find a result), use def fix? as the naming conv…

## d022720429bab04f87 — Compile-Time vs Runtime Instance Search Distinction in Qq Variants Qq variants can differ in when instance search happens: compile-time vs runtime.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8d405630d35c65a5` Compile-Time vs Runtime Instance Search Distinction in Qq Variants Qq variants can differ in when instance search happens: compile-time vs runtime. Reference (PR 9421, eric-wieser…

