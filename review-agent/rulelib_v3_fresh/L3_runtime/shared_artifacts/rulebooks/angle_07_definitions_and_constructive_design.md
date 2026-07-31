# Angle 07 Rulebook — Definitions And Constructive Design

Frozen output from `l2_consolidator_v2`.

## 86b09a4ffb045c3c36 — Prefer definitional equality and coherent instance inheritance When designing derived instances, make them definitionally equal to existing constructions whenever possible.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `8262783e78fc5ec7` isDefEq Does Not Typecheck isDefEq compares expressions for definitional equality without typechecking them. When comparing toExpr or toTypeExpr results, add explicit typechecks.…
- Negative examples:
  - `d114c22278c460ba` Prefer definitional equality and coherent instance inheritance When designing derived instances, make them definitionally equal to existing constructions whenever possible. Avoid…
  - `3e462b12c80b3d8a` Keep Defeq Instance Shims Local Definitional-equality bridge instances should be local to avoid global search loops. Do: Use local haveI bridges inside affected proofs when conver…

## d79f6e2ac6fc78123c — Keep definitions computable when possible Do not mark declarations `noncomputable` unless they genuinely require noncomputable machinery.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `8893dd85c019ac06` Mark noncomputable definitions honestly, but preserve computability when possible If a construction is inherently classical, mark it `noncomputable` rather than forcing an artific…
  - `06ecad858fc76102` Mark Noncomputable Definitions with noncomputable All definitions that are intentionally noncomputable must be marked noncomputable. Do: noncomputable def SVD.finRankEquivEigsConj…
- Negative examples:
  - `88c861d6d0a5451b` Keep definitions computable when possible Do not mark declarations `noncomputable` unless they genuinely require noncomputable machinery. Prefer constructive definitions when avai…

## 10c382d4ad77d94e94 — Do not weaken recursively defined objects to arbitrary chosen subobjects or packaged witnesses unless the source itself is explicitly existential or axiomatic.

- Severity: `must`
- Scope: `definition`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `698a289cacdc5a02` Do not weaken recursively defined objects to arbitrary chosen subobjects or packaged witnesses unless the source itself is explicitly existential or axiomatic.
  - `6e3f936f42f32a32` Recursive source-defined objects must not be replaced by ...Data, ...Package, ...Presentation, ...Filtration, structure, or chosen/existential wrappers merely for organization.

## 3165d4e18030009424 — Transparency and API Design | Level | Unfolds | Use | |-------|---------|-----| | reducible | Always | Fast transparent definitions | | semireducible (default) | On demand | Default for def | | irreducible | Never (without unfold) | Sealed…

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `55270ae867c27115` Transparency and API Design | Level | Unfolds | Use | |-------|---------|-----| | reducible | Always | Fast transparent definitions | | semireducible (default) | On demand | Defau…

## efa1266009db52f158 — Scope Required noncomputable Locally and Document Why When current Lean limitations force noncomputable definitions, keep the blast radius small and leave explicit context.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `efd710d6502282a5` Scope Required noncomputable Locally and Document Why When current Lean limitations force noncomputable definitions, keep the blast radius small and leave explicit context. Do: Ma…

## a785aebfaa281cbfb9 — Recursive definitions override packaging If the source gives a recursive, inductive, iterative, or filtration-style construction, and Lean can express that construction faithfully, then you must define it recursively.

- Severity: `must`
- Scope: `definition`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `02bc69d46450a02a` Recursive definitions override packaging If the source gives a recursive, inductive, iterative, or filtration-style construction, and Lean can express that construction faithfully…

## a0f8e928918daccad4 — Do Not Force Defeq Between Non-Comparable Instance Paths When two instance paths are not comparable in the hierarchy, do not force them to commute globally.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d4a4e1033c642066` Do Not Force Defeq Between Non-Comparable Instance Paths When two instance paths are not comparable in the hierarchy, do not force them to commute globally. Do: Restate hypotheses…

## fd0796fc532b27f4c7 — Do not abuse definitional equality or implementation details Do not rely on fragile defeq coincidences between wrappers, coercions, or structures, and do not use low-level projections or fields when the intended API provides named lemmas o…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `214de2480f5bdc4f` Do not abuse definitional equality or implementation details Do not rely on fragile defeq coincidences between wrappers, coercions, or structures, and do not use low-level project…
  - `404dc78daf53ef54` Do not rely on fragile definitional equality Avoid proofs that depend on implementation-specific `rfl` or defeq behavior across abstraction boundaries, bundled/unbundled forms, op…
  - `614a9cfd68ba1c02` Avoid Defeq Between Structurally Different Types Do not rely on definitional equality between types that are structurally different. Do: Give newtypes an explicit constructor (e.g…

## 818c11d5f30362a601 — Preserve useful definitional equalities when they are cheap and intentional If a construction is meant to reduce by `rfl` in common cases and preserving that behavior is easy, prefer the design that keeps the useful definitional equality.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `0b07b9e446ab4f5f` Preserve useful definitional equalities when they are cheap and intentional If a construction is meant to reduce by `rfl` in common cases and preserving that behavior is easy, pre…
  - `0f983e466d829f8d` Use Functor Equalities Only for Definitional (rfl) Cases At the functor level, equation statements are reserved for definitional equalities. When equality is not definitional, exp…

## 5faa765524fa4f8f47 — Prefer `rfl` for trivial definitional goals When the goal is exactly a definitional equality, use `rfl` rather than a gratuitous `simp`, unless you are intentionally proving a simp lemma.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `6f1c1d8ff2dcc0f6` Prefer `rfl` for trivial definitional goals When the goal is exactly a definitional equality, use `rfl` rather than a gratuitous `simp`, unless you are intentionally proving a sim…
  - `c1a2b64997efde1d` Factor Instance Fields into Standalone Definitions When a definition in an instance has non-trivial definitional equalities, extract it as a standalone named definition and refere…

## 75b85f7e7ed980f1bf — No gratuitous packaging of source-defined objects Do not introduce a new public structure, class, ...Data, ...Package, ...Presentation, or ...Filtration merely to reorganize objects that the source defines separately.

- Severity: `should`
- Scope: `definition`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `46d7634afb3ccac0` a recursively defined source object is replaced by packaging (...Data, ...Presentation, ...Filtration, structure, chosen witnesses) without mathematical necessity
- Negative examples:
  - `cfe640456afe5b3f` No gratuitous packaging of source-defined objects Do not introduce a new public structure, class, ...Data, ...Package, ...Presentation, or ...Filtration merely to reorganize objec…

## a98e5114a237b4d114 — Do not add new axioms to fill API gaps Develop missing theory as definitions, instances, and lemmas rather than postulating new axioms.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_conventions.
- Positive examples:
  - `e5b4159d598f217b` No axiom.
- Negative examples:
  - `6f5489a51d813e02` Do not add new axioms to fill API gaps Develop missing theory as definitions, instances, and lemmas rather than postulating new axioms. If a result is temporarily unavailable, use…

## 71f138e704e9225c58 — Use `noncomputable section` for noncomputable developments When a file or substantial block is noncomputable, wrap it in a `noncomputable section` rather than tagging each declaration individually.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `674913db2028a5f3` Use `noncomputable section` for noncomputable developments When a file or substantial block is noncomputable, wrap it in a `noncomputable section` rather than tagging each declara…

## 2e961694fa4ae63f9d — Use `def` for data and `theorem` for propositions If a declaration constructs data, maps, or structures, make it a `def`; reserve `theorem` for propositions.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `93a449e39fb25aab` Use `def` for data and `theorem` for propositions If a declaration constructs data, maps, or structures, make it a `def`; reserve `theorem` for propositions. Prefer a definitional…

## 1759719178658e4ae0 — Upstream Shared Recursion Support When many downstream declarations need the same recursion support, move the solution upward.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4aa5a8a6ab931c65` Upstream Shared Recursion Support When many downstream declarations need the same recursion support, move the solution upward. Do: Land shared recursion support in Std or core, th…

## 23463d2267a9c620a6 — Scope `noncomputable` and classical reasoning locally If code is noncomputable, mark only the relevant declaration or use `noncomputable section` only when many nearby declarations need it.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3616179b18016047` Scope `noncomputable` and classical reasoning locally If code is noncomputable, mark only the relevant declaration or use `noncomputable section` only when many nearby declaration…

## 02676b6de19081eb5e — Restrict Codegen-Driven noncomputable to the Smallest Region Equation compiler and recursor codegen limits should not broaden noncomputable scope.

- Severity: `should`
- Scope: `definition`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3bd2c12b7502063d` Restrict Codegen-Driven noncomputable to the Smallest Region Equation compiler and recursor codegen limits should not broaden noncomputable scope. Do: Isolate affected declaration…

## 4336f519f3f4f240b6 — Replace choose with Destructuring Let-Bindings When using choose to extract a witness from a existential, prefer let ⟨k, hk⟩ := h destructuring over let ⟨k, hk⟩ := Classical.choose h.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7e4b5d8424131660` Replace choose with Destructuring Let-Bindings When using choose to extract a witness from a existential, prefer let ⟨k, hk⟩ := h destructuring over let ⟨k, hk⟩ := Classical.choos…

## b4af557eb06d37f562 — Remove APIs with Misleading Performance Characteristics If an API shape suggests memoization or efficiency the implementation does not provide, remove or redesign it before merge.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a5470311e3190f5d` Remove APIs with Misleading Performance Characteristics If an API shape suggests memoization or efficiency the implementation does not provide, remove or redesign it before merge.…

## 33a131ca56e98f8126 — Prefer standard logical projection and witness-extraction APIs Use `Iff.mp`, `Iff.mpr`, and standard elimination/projection lemmas rather than custom helpers.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `790f62a17efe5f9e` Prefer standard logical projection and witness-extraction APIs Use `Iff.mp`, `Iff.mpr`, and standard elimination/projection lemmas rather than custom helpers. When a reusable chos…

## 30643135ee18587e81 — Prefer one canonical representation and bridge alternatives explicitly When multiple equivalent representations exist, choose one as the source of truth and build the API around it.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `fde0fce8021123e1` Prefer one canonical representation and bridge alternatives explicitly When multiple equivalent representations exist, choose one as the source of truth and build the API around i…

## c67669ceaf915bd8e5 — Prefer object-specific and category-theory infrastructure Use the dedicated API for structures like `Matrix`, `TensorProduct`, `Polynomial`, `Submodule`, `Ideal`, `Subgroup`, `LinearMap`, and `ContinuousLinearMap`, and use standard categor…

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0de444b8e45d1f5e` Prefer object-specific and category-theory infrastructure Use the dedicated API for structures like `Matrix`, `TensorProduct`, `Polynomial`, `Submodule`, `Ideal`, `Subgroup`, `Lin…

## 39c03e7410d5b84145 — Prefer Structured Computable Recursion Over Unsafe Fallbacks If recursion can be expressed with supported well-founded tools, keep the definition computable.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9ea75e669ff8f5f7` Prefer Structured Computable Recursion Over Unsafe Fallbacks If recursion can be expressed with supported well-founded tools, keep the definition computable. Do: Use termination_b…

## 905c5e4a73a2ef493c — Prefer Native Arrow-Type Instances Over Defeq Re-Encodings When category infrastructure already provides an instance on arrow types, use it directly.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1e23ae1313b69f71` Prefer Native Arrow-Type Instances Over Defeq Re-Encodings When category infrastructure already provides an instance on arrow types, use it directly. Do: Work with the existing in…

## f5a06aa5bd59f74859 — Prefer Computable Enumeration over Noncomputable Injective Encodings Finiteness instances should stay computable when explicit enumeration is available.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e6514758f188ae5b` Prefer Computable Enumeration over Noncomputable Injective Encodings Finiteness instances should stay computable when explicit enumeration is available. Do: Build Fintype instance…

## 65fee2577e8be46f5c — No numeric projection chains left (for example Classical.choose_spec h).2.1 / .2.2); replaced by named accessors or atomic named declarations.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `05bee1a7506d43e2` No numeric projection chains left (for example Classical.choose_spec h).2.1 / .2.2); replaced by named accessors or atomic named declarations.

## a09fa71ca617957abc — Mark Entire Files noncomputable Over Individual Definitions When Possible When a file contains many noncomputable definitions (especially due to a transitive dependency), prefer marking the entire file noncomputable rather than marking ind…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: `906674c6d9f6fcd8cd`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ed26d1b33da8c9a2` Mark Entire Files noncomputable Over Individual Definitions When Possible When a file contains many noncomputable definitions (especially due to a transitive dependency), prefer m…

## 0f65ff36a260ff1063 — Keep Instance Dependencies Direct Avoid indirect instance chains that introduce noncomputability.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `0ea1e31b7879dc90` Keep Instance Dependencies Direct Avoid indirect instance chains that introduce noncomputability. Keep structurally related instances defined near each other. Do: Finset.monoid sh…

## fd9b12bdde8b2b4ea5 — Hide implementation details behind user-facing lemmas Public statements should use the intended mathematical interface, not quotient representatives, `Classical.choose`, internal wrappers, coercion internals, or awkward encodings.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `af84229618763419` Hide implementation details behind user-facing lemmas Public statements should use the intended mathematical interface, not quotient representatives, `Classical.choose`, internal…

## 906674c6d9f6fcd8cd — Don't Propagate noncomputable Unnecessarily When a structure instance becomes noncomputable due to a transitive dependency, restructure to keep it computable.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: `a09fa71ca617957abc`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d61f71d610a8e396` Don't Propagate noncomputable Unnecessarily When a structure instance becomes noncomputable due to a transitive dependency, restructure to keep it computable. Do: Investigate and…

## 809d851bedaf8ce06a — Benchmark Before Changing Instance Reducibility Before changing an instance to reducible or modifying instance structure, benchmark first.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bd9f0bc8bf648c9e` Benchmark Before Changing Instance Reducibility Before changing an instance to reducible or modifying instance structure, benchmark first. Anecdotal frustration is not sufficient…

## 1aa034fad6b2ff9224 — Avoid Piecemeal Computability Flips in Shared API Families When changing computability status in a shared family (Finsupp, DFinsupp, etc.), keep the design coherent across sibling operations.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `e3c0aa7095830e90` Avoid Piecemeal Computability Flips in Shared API Families When changing computability status in a shared family (Finsupp, DFinsupp, etc.), keep the design coherent across sibling…

## 87a47c7fae9f91341d — Avoid Defeq-Based Theorem Definitions That Could Cause TC Confusion When a theorem is defined as := rfl and relies on implicit coercion defeq, consider whether the explicit expansion form is clearer and avoids potential TC loops.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `794be3d180d7a5b2` Avoid Defeq-Based Theorem Definitions That Could Cause TC Confusion When a theorem is defined as := rfl and relies on implicit coercion defeq, consider whether the explicit expans…

## 52dcb227934b8073d2 — Avoid Defeq via Arrow Type in Structure Parameters Defining a structure as def Equiv.setOrderIso (e : α ≃ β) where the type of e is given as an arrow type is defeq abuse — it relies on the fact that Equiv unfolds to a function arrow type i…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `fe983582aeb767f6` Avoid Defeq via Arrow Type in Structure Parameters Defining a structure as def Equiv.setOrderIso (e : α ≃ β) where the type of e is given as an arrow type is defeq abuse — it reli…

## cc35f5d6ec475b35ec — Avoid Both Injective and Involutive Lemmas — Use the Class Directly When a function is involutive, avoid separately named dual_injective and dual_involutive lemmas.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c9b80cf8ed18bac9` Avoid Both Injective and Involutive Lemmas — Use the Class Directly When a function is involutive, avoid separately named dual_injective and dual_involutive lemmas. The Involutive…

## 0c5ebc0db5d86344df — Add noncomputable to Computationally Complex Definitions Definitions that are mathematically important but computationally complex (e.g., involving complex algorithmic constructions) should be marked noncomputable to prevent code generatio…

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `20df700b5534abf4` Add noncomputable to Computationally Complex Definitions Definitions that are mathematically important but computationally complex (e.g., involving complex algorithmic constructio…

## a143b570a3d5d4d8a4 — Do Not Define Non-Canonical Structure Embeddings with Classical.choose When a structure (e.g., a quotient type like PSL) lacks a canonical embedding into another structure (like SL), do not define one using Classical.choose.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8a3b00aa8bd8c1a1` Do Not Define Non-Canonical Structure Embeddings with Classical.choose When a structure (e.g., a quotient type like PSL) lacks a canonical embedding into another structure (like S…
  - `b37aa436e099ee84` Do Not Define Non-Canonical Embeddings Using Classical.choose When a structure (e.g., a quotient type) lacks a canonical embedding into another type, do not define one using Class…

## 1fbc365bf3c6a2b9e0 — Set_option maxHeartbeats 250000 in — Local Performance Safety Net When a complex noncomputable proof (especially in tensor products, algebra categories, or complex haveI chains) risks heartbeat timeouts, add set_option maxHeartbeats 250000…

- Severity: `may`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `687bddc9270e4205` set_option maxHeartbeats 250000 in — Local Performance Safety Net When a complex noncomputable proof (especially in tensor products, algebra categories, or complex haveI chains) r…

## 2beb40e0aff64f171d — No public def/abbrev is introduced via Classical.choose / Classical.choice from a bare existence theorem unless canonical uniqueness is already established; chosen witnesses stay private when needed.

- Severity: `may`
- Scope: `definition`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `6b381c42095e1528` No public def/abbrev is introduced via Classical.choose / Classical.choice from a bare existence theorem unless canonical uniqueness is already established; chosen witnesses stay…

## 1a7eb013be5e65f3d7 — Inline Short Proofs in calc; Use by exact Only When Needed In calc blocks, short proof steps can be inlined without exact wrapper when they are definitional or one-liners.

- Severity: `may`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `275c7019e6175b15` Inline Short Proofs in calc; Use by exact Only When Needed In calc blocks, short proof steps can be inlined without exact wrapper when they are definitional or one-liners. Do: cal…

## 6f286a53e44c19919b — Initialize Repository-Dependent State at Runtime Load repository-dependent values such as root hashes inside explicit IO entry points and store them in runtime state records.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3947be070975ee78` Initialize Repository-Dependent State at Runtime Do: Load repository-dependent values such as root hashes inside explicit IO entry points and store them in runtime state records.…

