# Angle 03 Rulebook — Documentation And Exposition

Frozen output from `l2_consolidator_v2`.

## 772f941ec770ec6daf — Module docstrings After the copyright header and the imports, please add a module docstring (delimited with /-!

- Severity: `must`
- Scope: `module`
- Provenance atoms: 11
- Conflicts: none
- Rationale: Merged 11 provenance atoms across 4 source familyies: mathlib_conventions, mathlib_official_style, mathlib_style, mathlib_taste.
- Positive examples:
  - `e1b897eeb3028fb2` Module docstrings After the copyright header and the imports, please add a module docstring (delimited with /-! and -/) containing
  - `ceff28a51cbcc47e` In total, the module docstring should look something like this: New bibliography entries should be added to docs/references.bib. See our [documentation requirements](doc.html) for…
  - `5332092e52be0bae` Module Docstrings (REQUIRED) Every file must have a module docstring with /-! delimiter:

## 72cd521afe75926cb2 — Citing Other Works Add bibliography entries to docs/references.bib: Reference in doc strings: See [[AuthorYear]]

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bd8a4503ad74c343` Citing Other Works Add bibliography entries to docs/references.bib: Reference in doc strings: See [[AuthorYear]]
  - `a2a37b1cfe0a2094` Write doc strings that convey mathematical meaning, not implementation
  - `b9f2a7b943152f33` LaTeX in Doc Strings

## a32d70a66d063f66b0 — Use backticks for Lean identifiers and valid Lean code Wrap declaration names, notation, and Lean expressions in backticks in docstrings and comments.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `2af83e635290adfa` Use backticks for Lean identifiers and valid Lean code Wrap declaration names, notation, and Lean expressions in backticks in docstrings and comments. Only backtick valid Lean ide…
  - `6cf1d48e931597b1` Docstring Names Mirror Lean Identifiers When documenting operations with explicit names (like toFn/ofFn), the docstring must use the same terminology as the Lean identifier.
  - `35fa0c6d3060c56a` Use Backticks for All Lean Identifiers and Notation in Docstrings Lean identifiers, notation symbols, and type names appearing in docstrings should be wrapped in backticks so they…

## e3c509289295843a0d — A title of the file, a summary of the contents (the main definitions and theorems, proof techniques, etc…) notation that has been used in the file (if any) references to the literature (if any)

- Severity: `must`
- Scope: `module`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_official_style, mathlib_taste.
- Positive examples:
  - `ec498338e28b5045` a title of the file, a summary of the contents (the main definitions and theorems, proof techniques, etc…) notation that has been used in the file (if any) references to the liter…
  - `000724169afca323` Keep module docstrings high-level and synchronized with the file Module docs should describe the file’s actual contents and main ideas, not PR history or future promises. Update t…
  - `909f5a3eafafa542` Add references for major mathematical content For important definitions, theorems, or files, include literature references in a ` documentation NEW both

## 6a0cfaebef993ad6ac — References` section or a declaration docstring using Mathlib’s standard citation style.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `59a6d11dfdcc156d` References` section or a declaration docstring using Mathlib’s standard citation style. Reuse existing bibliography entries and standard references where possible. documentation N…
  - `e627d847d8bbdac0` Module Docstring Must Precede section Declaration The module docstring must appear before any section declaration in the file. A section before the docstring means the docstring i…
  - `10b448827150c52c` Make Universe Parameters Explicit in Category Theory Definitions In category theory definitions with multiple universe parameters, make the second universe parameter explicit in b…

## 783d834dc9148d3fe8 — Official Lean Convention Complete sentences end with periods; imperative descriptions (e.g., "Apply...") do not.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `da19883eb2a37c5c` Complete sentences end with period
- Negative examples:
  - `955786a1d3ce9b5a` Official Lean Convention Complete sentences end with periods; imperative descriptions (e.g., "Apply...") do not. Mathematical terms in correct case (subgroup, not SubGroup). Capit…
  - `c730ad944b4b64bf` Imperative descriptions ("Apply ...") do not end with period

## 751dd16f18de84babe — Keep module docstrings aligned with actual contents The file-level docstring should accurately describe what the file contains and, when relevant, why it is organized that way.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `f0b9551178c57f4c` Keep module docstrings aligned with actual contents The file-level docstring should accurately describe what the file contains and, when relevant, why it is organized that way. If…
  - `17e226e24ae305d8` Update Module Docstrings to Reflect What the File Actually Contains When a file's content changes significantly (e.g., removing a commutativity requirement), update the module doc…
  - `8917e51e08ecc832` Docstrings Must Describe the Actual Definition, Not Original Intent Docstrings should accurately describe what the definition *does*, not what it was originally *intended* to do o…

## 8fc6d8204ac20d8357 — Explain every lint suppression or intentional exception Whenever you use `@[nolint]`, suppress a warning, or keep an intentional exception, add a nearby comment explaining why.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `d281af1fb18240b6` Implementation notes` or nearby comments. Help users and maintainers understand why the API is designed that way. documentation NEW both
  - `30f38b0ab20a366f` Explain no_index When Used in Proofs When no_index is used in a proof to suppress implicit index renaming, explain why it is necessary. Do: Add a comment explaining why no_index i…
- Negative examples:
  - `144a8d17b133ab98` Explain every lint suppression or intentional exception Whenever you use `@[nolint]`, suppress a warning, or keep an intentional exception, add a nearby comment explaining why. Th…

## c6ae424549f73a6010 — Document tactics, commands, attributes, and tools at the user-facing entry point Ensure the thing users invoke has the docstring, not only internal helpers.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `826e3637030166fb` Document tactics, commands, attributes, and tools at the user-facing entry point Ensure the thing users invoke has the docstring, not only internal helpers. Describe behavior, syn…
  - `acd37195512771fb` Write Docstrings for New Public Functions New public tactic helpers and functions must ship with docstrings, not deferred placeholders. Do: Add docstrings for new public definitio…
  - `1ac8703693fa420f` Command and Tactic Docstrings Must State Outcome User-facing command docs must describe the concrete effect on code and the reason to use the command. Do: State what the command p…

## 647476ca03e106c376 — Why the non-default value was chosen

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fb370a8d121fd631` Why the non-default value was chosen
  - `c04dfe087c9baf90` Comment Non-Default Options When enabling non-default set_option values, document the reasoning in a comment. Future maintainers need to understand why the option was modified. Th…

## 0544b6db19a58e72b4 — Global Linter Policy Changes Need In-Tree Rationale When changing lint behavior in scripts or shared tooling, keep rationale in source, not only in review chat.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `817c6d0be78a0457` Global Linter Policy Changes Need In-Tree Rationale When changing lint behavior in scripts or shared tooling, keep rationale in source, not only in review chat. Do: Add a short so…
  - `888f5e83960b2183` Relaxed Linter Rules Must Include Immediate Cleanup When a linter rule is relaxed in shared tooling, apply easy local cleanup in the same PR. Do: Fix straightforward style violati…

## 3f01a47b163162c34e — Explain Notation When Docstring Differs from Formalization When a docstring describes notation or a mathematical concept that doesn't directly match the Lean formalization, explain the relationship explicitly.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `40f93d051ffb90b1` Explain Notation When Docstring Differs from Formalization When a docstring describes notation or a mathematical concept that doesn't directly match the Lean formalization, explai…
  - `b0e82cd16d9f8b9a` Notation in Docstrings Must Match Actual Lean Notation When describing notation in a docstring, verify that the notation shown matches what Lean actually accepts. Incorrect notati…

## 9fedfee7d5bb545179 — Do Not Leave namespace or section Blocks Open at End of File Every section or namespace opened in a file must be closed.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7c9b33db9b7661a9` "Examples:" section with code blocks
- Negative examples:
  - `74293e0011d5bda5` Do Not Leave namespace or section Blocks Open at End of File Every section or namespace opened in a file must be closed. An unclosed section is a bug. Reviewers check for balance.…

## fdbba0eaca253e1b88 — To_additive Docstrings Must Include Full Original Theorem Name When a to_additive docstring comment references the original theorem, include the full theorem name.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f1b04f244b655351` to_additive Docstrings Must Include Full Original Theorem Name When a to_additive docstring comment references the original theorem, include the full theorem name. Do: @[to_additi…

## 4a7c21fd26eec3db8c — Remove Temporary maxHeartbeats Overrides Before Merge Heartbeat overrides are temporary scaffolding and should not remain once the proof compiles without them.

- Severity: `must`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ac66b8f04d254bec` Remove Temporary maxHeartbeats Overrides Before Merge Heartbeat overrides are temporary scaffolding and should not remain once the proof compiles without them. Do: Re-test after p…

## 72977b3283772bb3d9 — Lean 4 norm_smul Explicit First-Arg Requirement Lean 4 requires explicit first argument for norm_smul when type can't be inferred.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e83ae0218fc10a4d` Lean 4 norm_smul Explicit First-Arg Requirement Lean 4 requires explicit first argument for norm_smul when type can't be inferred. Reference (PR 9700, 9703): norm_smul c (iterated…

## f70cbb0fb9bb96a7a2 — Heartbeat Guards Must Handle Unlimited Mode Heartbeat-based throttling helpers must support the unlimited-heartbeat setting.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8854bf27cc430b97` Heartbeat Guards Must Handle Unlimited Mode Heartbeat-based throttling helpers must support the unlimited-heartbeat setting. Do: Treat maxHeartbeats = 0 as unlimited and skip perc…

## 014ec55c51a007c41c — Give stable names to instances or generated declarations when docs must refer to them If documentation or links need to mention an instance or generated declaration, give it an explicit stable name rather than relying on autogenerated name…

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `473e9346af37757e` Give stable names to instances or generated declarations when docs must refer to them If documentation or links need to mention an instance or generated declaration, give it an ex…

## 38263a148563406a6a — Docstrings Must Use Complete Sentences Docstrings should read as standalone prose, not label fragments.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `424d13ae7086dae0` Docstrings Must Use Complete Sentences Docstrings should read as standalone prose, not label fragments. Do: Write full sentences with clear subject and verb. Don't: Leave fragment…

## d104073aa530097960 — Docstring Must Match the Definition It Documents When a definition is refactored, renamed, or changed, its docstring must be updated to match the new definition.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `47c1f6510c2a6a4e` Docstring Must Match the Definition It Documents When a definition is refactored, renamed, or changed, its docstring must be updated to match the new definition. A stale docstring…

## 811e628fe6895c0d30 — Deprecated-Linter Exceptions Must Be Narrow Compatibility shims may require temporary deprecated-linter exceptions, but they must stay tightly scoped.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1bcba98c5bc244cf` Deprecated-Linter Exceptions Must Be Narrow Compatibility shims may require temporary deprecated-linter exceptions, but they must stay tightly scoped. Do: Limit deprecated-linter…

## defc65d933ad850ad3 — What the option controls

- Severity: `should`
- Scope: `general`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2251bf6021a862e5` What the option controls
  - `a1e5f31db9bcf983` What the consequence of the default would be (e.g., 7-10 percent slowdown)
  - `80ac7e3596585394` What is the key insight?

## 9906527be1e1f38661 — Keep theorem docstrings about the result, not the proof Use theorem and lemma docstrings to describe the statement and intended use.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `5a284e24a6290e37` Keep theorem docstrings about the result, not the proof Use theorem and lemma docstrings to describe the statement and intended use. Put proof sketches, tactic commentary, and imp…
  - `6fc489e6d9e0993e` Link to Related Famous Theorems in Module Docstrings When a module contains results related to a famous theorem (e.g., Wilson's theorem, Fitting lemma), add a See also pointer in…
  - `a467bdc97607577c` Theorem Docstrings Are Encouraged, Not Mandatory Theorem docstrings improve discoverability but are not a merge blocker by default. Do: Add theorem docstrings when they clarify no…

## c66b5f26d4588a5c43 — Keep maxHeartbeats Budgets Stable Heartbeat limits should leave small headroom so unrelated elaboration drift does not cause repeated churn.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `27ca0e1b93fe7bdc` Keep maxHeartbeats Budgets Stable Heartbeat limits should leave small headroom so unrelated elaboration drift does not cause repeated churn. Do: Pick a stable maxHeartbeats budget…
  - `eb95876d88d561f2` set_option maxHeartbeats N in for Expensive Proofs Explicit heartbeat limits before computationally expensive proofs prevent timeouts during porting. Reference (PRs 9644, 9654): s…
- Negative examples:
  - `52f4248b599ab688` Round Heartbeat Limits Up to Stable Buckets Do: Round maxHeartbeats to a coarse stable bucket so small elaboration drift does not trigger repeated edits. Don't: Tune each declarat…

## 33c80c9ff450ef0394 — Write self-contained docstrings Make each docstring understandable in hover view without relying on surrounding file context.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `36fbc1c84c2e6529` Header Comment Each file starts with:
- Negative examples:
  - `5d61be66c985f8f1` Write self-contained docstrings Make each docstring understandable in hover view without relying on surrounding file context. Do not say “above”, “below”, or “this” ambiguously; n…

## 75b9ebf0fdd1a15b8a — Use the correct doc comment form and placement Use `/-- ...

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `b96443826bbf46d6` Use the correct doc comment form and placement Use `/-- ... -/` for declaration docstrings and `/-! ... -/` for module docstrings. Place module docstrings immediately after import…
  - `af387ce62bef9812` Keep Doc Comment Body Indentation Uniform Doc comment bodies should stay visually flat unless structure requires a list. Do: Keep body lines uniformly aligned inside /-- ... -/ bl…

## 6211ae1d1c6cb3ba19 — Use comments for local rationale, not as a substitute for docs Use ordinary comments for local explanations, workarounds, proof strategy, and maintenance notes.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `9d04ffd51fb5cc4a` Use comments for local rationale, not as a substitute for docs Use ordinary comments for local explanations, workarounds, proof strategy, and maintenance notes. Keep them close to…
  - `ac080236fa7e6f79` Comment Proofs Over ~50 Lines For proofs exceeding ~50–70 lines, add comments describing the mathematical strategy — not the tactic steps. Comment what to include:

## 5b86ab301cff3c663f — Reference named theorems in bold: Use @[mul_left_inv].

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5a64e7bf8b10c3e8` Reference named theorems in bold: Use @[mul_left_inv].
  - `c08a0775d74f6163` Citing in Doc Strings Reference named theorems in bold: Reference papers with citation keys:

## c4da1f64900c110e5c — Record TODOs and temporary workarounds clearly Put important future work in a module docstring or a clearly marked nearby `TODO` comment, with enough context to revisit it later.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `06c5e9bd17b0dc40` Record TODOs and temporary workarounds clearly Put important future work in a module docstring or a clearly marked nearby `TODO` comment, with enough context to revisit it later.…
  - `0c08b0c9f7bb0afe` Major Theorems in Module Docstrings Should Be in Bold When important theorems are listed in a module docstring, render them in bold for scannability. Do: /-- Main results: Stone-W…

## cd82a65c981ea145c7 — Prefer Local Scope: set_option ...

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `39e98f9bbc07a617` Prefer Local Scope: set_option ... in When an option change is needed for one declaration or one local block, scope it locally. Do: set_option linter.deprecated false in theorem .…
  - `dde2edaf15afa520` Scope synthInstance.checkSynthOrder Locally and Document Why Search-order workarounds should be local and justified. Do: Use set_option synthInstance.checkSynthOrder false in at t…

## a4dcd800a082d9506d — Place TODO comments for incomplete documentation

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f48eb22aedb0e980` Place TODO comments for incomplete documentation
- Negative examples:
  - `c1240b85d765e75d` Comments on Own Line Before Relevant Code Place explanatory comments on their own line, before the code they explain — not on the same line as the code. Use: Avoid: exact h -- exp…

## a93e360e06a1f1b0e4 — Implementation notes` or comments for non-obvious design choices Explain surprising representations, omitted instances, one-sided APIs, inference workarounds, arbitrary choices, or performance-driven decisions in ` documentation NEW both

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `f5583816c76203fc` Implementation notes` or comments for non-obvious design choices Explain surprising representations, omitted instances, one-sided APIs, inference workarounds, arbitrary choices, o…
  - `4f621355cc5d4645` Comments should explain non-obvious intent, invariants, workarounds, or migration obligations, not narrate routine code. Documentation, Diagnostics, And Compatibility

## e41dadeecb238f40b7 — Format docstrings so generated docs render correctly Use renderer-friendly Markdown/CommonMark, with sensible indentation for wrapped paragraphs and lists.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e87931b014f9f424` Use fenced code blocks for examples, syntax, and diagrams When including examples, syntax forms, or ASCII diagrams in docstrings, wrap them in triple backticks so they render corr…
- Negative examples:
  - `412b7cd3a4a209e2` Format docstrings so generated docs render correctly Use renderer-friendly Markdown/CommonMark, with sensible indentation for wrapped paragraphs and lists. Avoid malformed formatt…

## 5f639a9e5df5bc642a — Do Not Treat etaExperiment as a Lint Fix A declaration that passes with eta-experiment enabled can still fail linting in the default environment.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3fc4f574db008716` Scope synthInstance.etaExperiment to the Smallest Site Eta-experiment options are temporary compatibility tools and should stay narrowly contained. Do: Apply set_option synthInsta…
- Negative examples:
  - `dba5150090e7fd26` Do Not Treat etaExperiment as a Lint Fix A declaration that passes with eta-experiment enabled can still fail linting in the default environment. Do: Re-check lint and simplificat…

## 5ae076b29d822a9053 — Delimiters /-! and -/ on own lines

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `380746b54a33d578` Delimiters /-! and -/ on own lines
  - `d001adf2907d1f59` Indent continuation lines by 2 spaces (markdown rule)

## cf27934cb1a10b83ca — Compress Related Lemmas into Tight Groups Group related lemmas without blank lines between them (3 consecutive lines is a common pattern).

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2314dfc4eefbcd16` Compress Related Lemmas into Tight Groups Group related lemmas without blank lines between them (3 consecutive lines is a common pattern). Reference (PR 9436, alreadydone): "I thi…
  - `71e097f8a3a92705` Large Files Need Style Exception, Compression, or Split Files exceeding ~1500 lines require either style-exception, compression (group lemmas tightly in 3-line groups), or split i…

## a4c11bcecb9f969459 — Avoid Over-Indented Proof Bodies Proof bodies should not be over-indented; main proof starts at column 0.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5cbccbdea89cc4dd` Multi-line Doc Strings Subsequent lines not indented:
- Negative examples:
  - `d6a709120eca28d2` Avoid Over-Indented Proof Bodies Proof bodies should not be over-indented; main proof starts at column 0. Reference (PR 9734, YaelDillies): "No point indenting the main part of a…

## bdf3deb4cacccd3c05 — Avoid Development History References Don't reference "earlier drafts", "previous versions", or development history: Rationale: Comments should be timeless documentation of current state.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_style, mathlib_taste.
- Positive examples:
  - `19492d771fd36bf0` Cross-Reference Related Theorems When Adding New Results When adding a new theorem that has a known counterpart (e.g., LinearEquiv version of a LinearMap theorem), cross-reference…
- Negative examples:
  - `1660b17266e240ab` Avoid Development History References Don't reference "earlier drafts", "previous versions", or development history: Rationale: Comments should be timeless documentation of current…

## ca72543ab1221d5295 — Add Docstring Inline Directly at Declaration Rather than adding a docstring separately, add it inline at the declaration site.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `5d07c6ca2b886886` Add Docstring Inline Directly at Declaration Rather than adding a docstring separately, add it inline at the declaration site. Do: /-- docstring --/ def foo := ... Don't: Separate…
  - `6f6d28c1624901b3` @[simp] Inline with Declaration Is Idiomatic Placing @[simp] on the same line as def/lemma is common and idiomatic. Do: @[simp] theorem foo := ... Don't: Separate @[simp] onto its…

## 6ba321f84593d3338a — "Determined" Over "Defined" for Non-Unique Presentations When a definition corresponds to a non-unique construction (e.g., a group from a presentation), prefer "determined" over "defined".

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a752383b90b0432c` "Determined" Over "Defined" for Non-Unique Presentations When a definition corresponds to a non-unique construction (e.g., a group from a presentation), prefer "determined" over "…
  - `f133692ba33eb09a` "A [Thing]" Not "The [Thing]" When Presentation Is Non-Unique When defining structures that have multiple equivalent presentations (e.g., groups defined by presentations), use the…

## 6de2b3cf6f10c89c6f — ℝ≥0 over ENNReal for Non-Negative Real Constants Use ℝ≥0 over ENNReal for non-negative real constants in volume computations.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `be9496dbf68f6365` ℝ≥0 over ENNReal for Non-Negative Real Constants Use ℝ≥0 over ENNReal for non-negative real constants in volume computations. Reference (PR 10029):

## 7ca3aee174d2c97699 — Workaround Options Need Upstream Tracking Compiler and elaborator workarounds should be reversible once upstream fixes land.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `02bfdc8f87f40e57` Workaround Options Need Upstream Tracking Compiler and elaborator workarounds should be reversible once upstream fixes land. Do: Add a nearby TODO comment with upstream issue cont…

## 0d599e8a99827f19da — Why is this approach taken?

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `67923f1f94194c7a` Why is this approach taken?

## 2a2dd25697809ce5a9 — What does each major proof block accomplish?

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `82d1d97ea5d2cb4a` What does each major proof block accomplish?

## d865e680b522a93a17 — Use `@[stacks "TAG"]` for Stacks Project references When a result corresponds to the Stacks Project, attach the exact `@[stacks "TAG"]` attribute with the correct tag.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `eabfdb13fff7351c` Use `@[stacks "TAG"]` for Stacks Project references When a result corresponds to the Stacks Project, attach the exact `@[stacks "TAG"]` attribute with the correct tag. documentati…

## 96e0a85b2d8b41924d — Use Lean/Mathlib notation and Unicode in documentation Prefer Lean-friendly notation and standard Unicode already used in Mathlib, such as `f ⁻¹' s`, `Icc a b`, `ℝ`, `≤`, and `∘`.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `962a3182dde4c00b` Use Lean/Mathlib notation and Unicode in documentation Prefer Lean-friendly notation and standard Unicode already used in Mathlib, such as `f ⁻¹' s`, `Icc a b`, `ℝ`, `≤`, and `∘`.…

## 345e8a0581ee189cf3 — Use @- to avoid hyperlinking in generated docs

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8199b0785714fa1f` Use @- to avoid hyperlinking in generated docs

## f31fc4e56ea5bf7a46 — Structure Field Docstrings: Reference the Structure, Not Individual Fields When documenting structure fields, avoid referencing specific field names (like .1, .2) since subtypes may extend the parent structure and change field indices.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `82fbae2f984ddf4c` Structure Field Docstrings: Reference the Structure, Not Individual Fields When documenting structure fields, avoid referencing specific field names (like .1, .2) since subtypes m…

## 94e1ac80125eaab6d5 — Start with full sentence having tactic as subject

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8803121026f5b81d` Start with full sentence having tactic as subject

## 4bf039e8b0bdc8e37b — Start Docstrings with Lemma Name + Arguments Docstrings for lemmas should begin with the lemma name in backticks followed by the arguments, then the description.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2c6570ebc9358ab3` Start Docstrings with Lemma Name + Arguments Docstrings for lemmas should begin with the lemma name in backticks followed by the arguments, then the description. Do: /-- map_one b…

## 41006f33435d47dc8f — Review and clean the full local pattern, not only the one line or file that first triggered the comment.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `e989edd1298fdfb6` Review and clean the full local pattern, not only the one line or file that first triggered the comment. Review Scope And Change Hygiene

## 16988710ef27245123 — Reserve `example` for tests and documentation Use `example` for tests or demonstrations, especially inside docstrings or test files.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d26588b1520c2b8b` Reserve `example` for tests and documentation Use `example` for tests or demonstrations, especially inside docstrings or test files. Do not use unexplained `example` declarations…

## 9d1fb282e517df666c — Proof Layout: Conclusion on Own Line When Spanning Multiple Lines When a theorem conclusion breaks across multiple lines, the := proof should start on a new line.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f1d9b5ae4b169d2f` Proof Layout: Conclusion on Own Line When Spanning Multiple Lines When a theorem conclusion breaks across multiple lines, the := proof should start on a new line. Reference (PR 10…

## 118710b00781f4fee4 — Prefer fully qualified names in docstring references When referring to other declarations, prefer fully qualified backticked names when that improves reliability of doc-gen links or avoids ambiguity.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c0282ab2e2ca1998` Prefer fully qualified names in docstring references When referring to other declarations, prefer fully qualified backticked names when that improves reliability of doc-gen links…

## 9dcf0c5867386ccafb — Notation (omit if none)

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `91ee4980cf0afb1a` Notation (omit if none)

## c5d2541fb3129a1d17 — Name Sections with Descriptive Names Give sections descriptive names for easier file splitting and navigation.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `64828ddc9b3c5e59` Name Sections with Descriptive Names Give sections descriptive names for easier file splitting and navigation. Anonymous sections make file splitting harder and reduce discoverabi…

## 2363d96ee445f88d2f — Module Authors: Field Lists People Who Take Responsibility The Authors: field in a module docstring should list people who take responsibility for the module, not everyone who contributed to it.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bb2b5c6df15ccdb5` Module Authors: Field Lists People Who Take Responsibility The Authors: field in a module docstring should list people who take responsibility for the module, not everyone who con…

## f4f58835323c7d8ea2 — Math terms in correct case: subgroup not SubGroup

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fc185b55c39c1e63` Math terms in correct case: subgroup not SubGroup

## 18a5de068df8804a89 — Keep module docs, declaration docs, examples, and cross-references synchronized with the actual API after refactors.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `de817fa85f1e3189` Keep module docs, declaration docs, examples, and cross-references synchronized with the actual API after refactors. Documentation, Diagnostics, And Compatibility

## a8de91368c16dd6934 — Keep imports at the top in standard order Put all imports at the top of the file.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `1e947bbceb0dabf4` Keep imports at the top in standard order Put all imports at the top of the file. Use the standard header order: copyright header, then `module` if present, then imports, then the…

## fec56e42f3fae8cab2 — Keep docstrings concise and readable Use clear natural English, put the key point first, and keep one-line docstrings on one line when possible.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3b89db4df78eb92f` Keep docstrings concise and readable Use clear natural English, put the key point first, and keep one-line docstrings on one line when possible. Add detail only when it genuinely…

## ef3125b870f82b6c7e — Import list (one per line)

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8ffd640069956a3e` Import list (one per line)

## 50dcc419cb92b207e7 — Follow normal sentence-style punctuation and capitalization Capitalize the first word of a docstring.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a151eb58b3661e6f` Follow normal sentence-style punctuation and capitalization Capitalize the first word of a docstring. End complete sentences with periods, and use consistent punctuation style wit…

## 6c41a3843818227aa5 — Document edge cases and default or junk values explicitly If a definition returns a default value outside its intended domain, or has important degenerate cases, say so explicitly in the docstring.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b62db456455df5cc` Document edge cases and default or junk values explicitly If a definition returns a default value outside its intended domain, or has important degenerate cases, say so explicitly…

## 4235e1cc8f9a29ba4a — Document New Notation in Module Header Docstrings When a file introduces new notation (especially notation for algebraic roots or similar concepts), document what notation is introduced in the module docstring so users know what to expect.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f815a48a5dd58531` Document New Notation in Module Header Docstrings When a file introduces new notation (especially notation for algebraic roots or similar concepts), document what notation is intr…

## fd4f2113999dee8a43 — Doc Comments for Example Purposes in Meta Code When implementing meta-level helpers (tactics, parsers), add doc comments that describe the purpose of example code or illustrate intended usage.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `488cd15266d8c3e4` Doc Comments for Example Purposes in Meta Code When implementing meta-level helpers (tactics, parsers), add doc comments that describe the purpose of example code or illustrate in…

## 83eae55f65c44934ca — Do not: Comment every tactic step.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `ec925fedcfa2a604` Do not: Comment every tactic step. Comment at the level of mathematical reasoning.

## b4e8b93d038f89a966 — Calibrate maxHeartbeats with count_heartbeats Measure declarations with count_heartbeats in and derive maxHeartbeats limits from that output.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f08199d2235782bb` Calibrate maxHeartbeats with count_heartbeats Do: Measure declarations with count_heartbeats in and derive maxHeartbeats limits from that output. Don't: Set heartbeat limits by gu…

## c66cee8369d92acb56 — Avoid Discussing Lean axiom Declarations (After Proved) Once a theorem has been proved (removing the axiom keyword), do not highlight that it no longer uses axioms: Exception: During development, documenting axiom placeholders is appropria…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_style.
- Negative examples:
  - `a5ca54b52f47ead3` Avoid Discussing Lean axiom Declarations (After Proved) Once a theorem has been proved (removing the axiom keyword), don't highlight that it no longer uses axioms: Exception: Duri…

## dc0c25e5fa341f4a45 — All_goals decreasing_with Idiom decreasing_by all_goals ...

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9cfbeba22a67563b` all_goals decreasing_with Idiom decreasing_by all_goals ... is idiomatic for applying WF tactics across all goals. Reference (PRs 9642, 9649):

## 51fd223d822a84464f — ATX-style headers (#, ##)

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `56097c2d3118b46d` ATX-style headers (#, ##)

## 7ad791643a12e8186f — 2⁻¹ over 1/2 in Theorem Statements Prefer x⁻¹ over 1/x in theorem statements — mathlib has almost eliminated 1/x.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `76c457d0aaeb7cee` 2⁻¹ over 1/2 in Theorem Statements Prefer x⁻¹ over 1/x in theorem statements — mathlib has almost eliminated 1/x. Reference (PR 9734, YaelDillies): "Use 2⁻¹" (not 1/2)

## f3bef23fa3b72a7ed2 — / for Hover-Visible Comments; -- Comments Are Invisible Comments using -- syntax do not appear in Lean tooltips.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c8d0eec4b9b2f861` /-- ... --/ for Hover-Visible Comments; -- Comments Are Invisible Comments using -- syntax do not appear in Lean tooltips. Use /-- ... --/ for documentation that should be visible…

## fedb1be989449d400c — Main statements (optional)

- Severity: `may`
- Scope: `general`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `75f5431970b5733b` Main statements (optional)
  - `7fe2534f0cafee71` Main definitions (optional)
  - `a0ea041cebf7b399` Implementation notes (optional)

## f4800e3307c4b64d17 — Match Mathematical Literature Naming Use standard mathematical terminology from canonical references (Wikipedia, Bourbaki).

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8363b87fc8d38ca7` Match Mathematical Literature Naming Use standard mathematical terminology from canonical references (Wikipedia, Bourbaki). If mathlib conventions diverge from the literature, not…
  - `637dc1fe75d32053` References (optional)

## 53d565ab6e14ad8db8 — Where Syntax for Bundled Structure Fields with Docstrings When a structure has many fields with docstrings, the where syntax can provide cleaner separation than a single := block with all fields listed.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `34affcf3ad72758a` where Syntax for Bundled Structure Fields with Docstrings When a structure has many fields with docstrings, the where syntax can provide cleaner separation than a single := block…

## 298dcb059a6e6a5ac8 — Stabilize Golden Message Tests with Explicit Unicode Settings Use set_option pp.unicode.fun true in in #guard_msgs tests that assert lambda pretty-printing.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `7ca4240b19ebc0cc` Stabilize Golden Message Tests with Explicit Unicode Settings Do: Use set_option pp.unicode.fun true in in #guard_msgs tests that assert lambda pretty-printing. Don't: Rely on env…

## ed9d7d75b924fd56c5 — Set_option simprocs false in simp For bypassing simproc loops that cause infinite simp recursion (lean4#3124 workaround).

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `72b94afb319c997d` set_option simprocs false in simp For bypassing simproc loops that cause infinite simp recursion (lean4#3124 workaround). Reference (PRs 9642, 9644, 9649):

## 5558d8ff13b1e5c3c3 — Match Unused-Variable Suppression to the Correct Linter Lean core and mathlib lint passes use different suppression mechanisms.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a44b77aa440b9933` Match Unused-Variable Suppression to the Correct Linter Lean core and mathlib lint passes use different suppression mechanisms. Do: Use set_option linter.unusedVariables false in…

## f466289b48c35d20eb — Explain Specialized Terminology in Docstrings When using specialized terminology (e.g., "junk value"), explain what it means in context.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `084d7c119425821c` Explain Specialized Terminology in Docstrings When using specialized terminology (e.g., "junk value"), explain what it means in context. Do: "e can be used as a junk value if you…

## 846fafa04f2bce2de5 — Do Not Guess the Previous Option Value Manual turn-it-back-on edits assume you know the old value.

- Severity: `may`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d763d6c3ba6ff354` Do Not Guess the Previous Option Value Manual turn-it-back-on edits assume you know the old value. Use lexical scoping instead, so restoration is automatic.

## fca8cccb899fe4b080 — Can lie slightly about implementation to convey mathematical meaning

- Severity: `may`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `968fd689dcfbd61a` Can lie slightly about implementation to convey mathematical meaning

