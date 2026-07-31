# Angle 06 Rulebook — Bridges And API Completeness

Frozen output from `l2_consolidator_v2`.

## 5c42557c9451c8571b — Use to_additive existing for Pre-Existing Additive Declarations When the additive counterpart already exists, ports should link to it explicitly.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d1ff15ff24215a54` Use to_additive existing for Pre-Existing Additive Declarations When the additive counterpart already exists, ports should link to it explicitly. Do: Use to_additive existing exis…
  - `b4aa4585df48c603` to_additive existing for Pre-Existing Additive Declarations When the additive counterpart already exists in the file, use to_additive existing ExistingName rather than plain to_ad…
  - `edfe2311b0d2893b` Use to_additive existing for Pre-Existing Additive Declarations in Ports When an additive counterpart already exists in the codebase, ports should link to it explicitly. Do: to_ad…

## 33efa63412919594b6 — Use Canonical Constructors to Avoid Instance Diamonds Build instances from canonical constructors such as Function.Injective.addCommMonoidWithOne and direct subtype constructors like ⟨n, n.cast_nonneg'⟩.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `dcaa0b11b2fed874` Use Canonical Constructors to Avoid Instance Diamonds Do: Build instances from canonical constructors such as Function.Injective.addCommMonoidWithOne and direct subtype constructo…

## 5005be7c622c3287ea — Structure Inheritance Must Preserve All Fields Throwing away zpow/div fields from groupWithZero creates instance diamonds.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5520c0566f855bef` Structure Inheritance Must Preserve All Fields Throwing away zpow/div fields from groupWithZero creates instance diamonds. All structure fields must be carried through. Reference…

## 7d9dc95db73994752d — Extend the Strongest Correct Base Instance When composing instances, start from the largest already-correct base instance to avoid drift and duplicated obligations.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `0ffe75a270c44aaf` Extend the Strongest Correct Base Instance When composing instances, start from the largest already-correct base instance to avoid drift and duplicated obligations. Do: Extend the…

## 30752310cdc540462b — Cross-reference closely related declarations Use `See also` or similar wording to point to converses, special cases, generalizations, additive/multiplicative counterparts, and alternative APIs.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `67cfc0a882cf321b` Cross-reference closely related declarations Use `See also` or similar wording to point to converses, special cases, generalizations, additive/multiplicative counterparts, and alt…
  - `802c5527029944b0` Keep Particular Cases Near General Cases When splitting files, keep closely related particular cases near their general counterparts. Reference (PR 10207, sgouezel):
  - `5096991bb411009a` Preserve easy recovery of familiar special cases even after generalizing the core API. Families, Completeness, And Bridges

## d9c636b33be0bc6eb7 — Add the expected symmetric, dual, and parallel variants When a lemma belongs to a standard family, provide the corresponding left/right, dual, additive/multiplicative, image/preimage, `WithinAt`/`At`, `norm`/`nnnorm`, or similar variants w…

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `761be072e246c529` Add the expected symmetric, dual, and parallel variants When a lemma belongs to a standard family, provide the corresponding left/right, dual, additive/multiplicative, image/preim…
  - `7dd7b2d441c1e37a` Provide the expected companion lemmas and symmetric variants When a result naturally has left/right, source/target, inverse, additive/multiplicative, dual, or similar variants, ad…
  - `92b9c3420fbebb9b` Mirror additive, dual, opposite, and analogous API When adding a lemma in a standard family, check whether the corresponding additive, dual, opposite, left/right, `sup`/`inf`, `iS…

## 30317a02f8900200ab — Use automation-generating attributes instead of duplicating parallel APIs Use attributes such as `@[to_additive]`, `@[to_dual]`, and `@[mk_iff]` when they fit the design.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `bb2213b4d51df0ef` Use automation-generating attributes instead of duplicating parallel APIs Use attributes such as `@[to_additive]`, `@[to_dual]`, and `@[mk_iff]` when they fit the design. This kee…
  - `7f009f07e03219fd` Generate symmetric APIs automatically when possible For paired additive/multiplicative or order-dual results, state one canonical lemma and derive the others with automation such…

## 4a0f583ea0bc7166ce — Keep Exactly One Most-General Instance Implementation When multiple implementation routes are possible for the same class behavior, keep one canonical most-general implementation.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2ae27dc50c353901` Keep Exactly One Most-General Instance Implementation When multiple implementation routes are possible for the same class behavior, keep one canonical most-general implementation.…
  - `60faf1d8808761b2` Promote Repeated Local Workarounds to One Canonical Instance When one file needs the same local instance workaround repeatedly, lift it to one canonical instance. Do: Add one glob…

## 1cd1aea7c5701e554c — Distinguish bundled and unbundled variants in names When the same underlying notion appears at different bundling levels, encode that in the name.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `ab482afc2512942b` Distinguish bundled and unbundled variants in names When the same underlying notion appears at different bundling levels, encode that in the name. ```lean foo fooHom fooLinearMap…
  - `c318e1fee4f8611e` Land natural families together: restricted and unrestricted, bundled and unbundled, additive and multiplicative, pointwise and global, local and global. Families, Completeness, An…

## afc854120eb6fb7f26 — When the core shape of a theorem or definition changes, re-audit neighboring declarations and existing call sites that should now follow the new pattern.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `c86b13b69552236d` When the core shape of a theorem or definition changes, re-audit neighboring declarations and existing call sites that should now follow the new pattern. Families, Completeness, A…

## c05727e9d8f7ebf154 — When a theorem has an obvious dual, converse, symmetry, or transport form that users will immediately need, assess the whole family before merging one fragment.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `10ede1efa7af5a92` When a theorem has an obvious dual, converse, symmetry, or transport form that users will immediately need, assess the whole family before merging one fragment. Families, Complete…

## afb80b8f9751c52978 — Use only established abbreviations Use established Mathlib abbreviations such as `fg`, `finrank`, `zpow`, `nsmul`, `rpow`, `logDeriv`, and `supp`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `e8e3cebd1ce6b827` Use only established abbreviations Use established Mathlib abbreviations such as `fg`, `finrank`, `zpow`, `nsmul`, `rpow`, `logDeriv`, and `supp`. Do not invent ad hoc shortenings…

## ad909630b9ba4b9510 — Ship Constructor Characterization Lemmas with New Lift APIs Add simp lemmas such as finLiftOn_mk and finRecOn_mk when adding quotient-family lift or recursion APIs.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `99f8e324fff62546` Ship Constructor Characterization Lemmas with New Lift APIs Do: Add simp lemmas such as finLiftOn_mk and finRecOn_mk when adding quotient-family lift or recursion APIs. Don't: Add…

## 775dffc41d52a33769 — Remove Stale dangerousInstance Suppressions Lint suppressions should exist only when a live issue remains.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bafbb8f622977407` Remove Stale dangerousInstance Suppressions Lint suppressions should exist only when a live issue remains. Do: Remove @[nolint dangerousInstance] when the linter does not report a…

## 2ced8901b4fc424b81 — Reject Non-Commuting Instance Cycles Do not create non-commuting instance cycles.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `e73dda5476e2a020` Reject Non-Commuting Instance Cycles Do not create non-commuting instance cycles.

## 0da8ddf658341e5348 — Preserve Syntax Shape While Gradually Implementing Behavior Partial tactic ports should preserve parser compatibility first, then fill behavior incrementally.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2b3ffe5e6d85c9f3` Preserve Syntax Shape While Gradually Implementing Behavior Partial tactic ports should preserve parser compatibility first, then fill behavior incrementally. Do: Keep the full sy…

## 9de0720137800190f8 — Prefer explicit bridge names such as toSpectralSequence, toComplex, toFunctor, toPresheaf, and similar canonical toXxx APIs.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `247b938ee1adf4fd` Prefer explicit bridge names such as toSpectralSequence, toComplex, toFunctor, toPresheaf, and similar canonical toXxx APIs.

## e3c4b29b64e4d37b17 — Prefer a small complete family over a large pile of disconnected special lemmas.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `51d85716bd0f5db5` Prefer a small complete family over a large pile of disconnected special lemmas. Families, Completeness, And Bridges

## 2ef6b5c5c067c11ef2 — Prefer TypeMax Universe Forms When They Reduce Manual Instance Scaffolding Use TypeMax universe forms when they allow canonical instances to synthesize directly.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `41bcbb7f818a75e0` Prefer TypeMax Universe Forms When They Reduce Manual Instance Scaffolding Do: Use TypeMax universe forms when they allow canonical instances to synthesize directly. Don't: Use eq…

## 1f1cc1a55d75558e12 — Pair Lenient and Strict Synthesis APIs Synthesis helpers should expose explicit behavior for unresolved goals.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `82e469b2606f43cb` Pair Lenient and Strict Synthesis APIs Synthesis helpers should expose explicit behavior for unresolved goals. Do: Provide a lenient variant that returns unresolved goals and a st…

## fd27a939270d6f7f3b — Match Core Instance Head Shapes for Shared Classes Match core parameter and out-parameter layout when adding shared class instances such as GetElem.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `9df63b78724d0b80` Match Core Instance Head Shapes for Shared Classes Do: Match core parameter and out-parameter layout when adding shared class instances such as GetElem. Don't: Introduce alternate…

## 325b142fa35486b14f — Make names `to_additive`-friendly Choose multiplicative names so the additive translation is sensible, and provide an explicit additive name when the automatic result would be poor.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5b2b84e396f3cef0` Make names `to_additive`-friendly Choose multiplicative names so the additive translation is sensible, and provide an explicit additive name when the automatic result would be poo…

## c7b6e8e8cca67e9ea4 — Keep one concept one name, and keep naming families parallel Use one canonical public name per concept, and mirror naming across analogous APIs and variants (`Set`, `Finset`, `List`, `LinearMap`, `RingHom`, left/right, additive/multiplicat…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `06fad76997127dc4` Keep one concept one name, and keep naming families parallel Use one canonical public name per concept, and mirror naming across analogous APIs and variants (`Set`, `Finset`, `Lis…

## b171b40b4a389ce5d6 — Keep mathlib3-pair Changes Explicitly Paired When a PR is expected to track a mathlib3 counterpart, keep the pairing explicit.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d25e7db317ded2fd` Keep mathlib3-pair Changes Explicitly Paired When a PR is expected to track a mathlib3 counterpart, keep the pairing explicit. Do: Link or land the matching mathlib3 backport or f…

## 66b6a40fb7491fb740 — Keep Statement APIs Bundled with Their Well-Posedness Witnesses When an existing theorem family intentionally bundles a value formula with the assumptions that make it meaningful (for example HasDerivAt-style patterns), avoid splitting int…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3c1ede3c460ead0b` Keep Statement APIs Bundled with Their Well-Posedness Witnesses When an existing theorem family intentionally bundles a value formula with the assumptions that make it meaningful…

## faf319399b22087f8b — Keep Exactly One Declaration per Instance Head Duplicate instances with the same head create review noise and fragile behavior.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `59790512635ee648` Keep Exactly One Declaration per Instance Head Duplicate instances with the same head create review noise and fragile behavior. Do: Keep a single canonical declaration for each in…

## a274151c2831ba5cde — Keep Default Operation Bodies Behind Named Definitions Default class operations should stay opaque at instance transparency boundaries.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `55caa7a9f5cc6c61` Keep Default Operation Bodies Behind Named Definitions Default class operations should stay opaque at instance transparency boundaries. Do: Put default operation bodies in named h…

## 334735d21cd3a070dd — Do not leave the general and specific notions disconnected when a natural conversion exists.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `f8e7e4e38fafaf43` Do not leave the general and specific notions disconnected when a natural conversion exists.

## 97f64ad1a0e2abe5af — Derive dual_injective from dual_involutive When a function is involutive (f (f x) = x), derive injectivity from that fact rather than reproving it from scratch.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7f899dce25bca3f3` Derive dual_injective from dual_involutive When a function is involutive (f (f x) = x), derive injectivity from that fact rather than reproving it from scratch. Pattern: This avoi…

## e9f2c925f086aef957 — Bourbaki Ordering Conventions When literature has multiple conventional orderings (e.g., quaternion algebra constants), Bourbaki is an accepted authority.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `99b909f3ebd612fd` Bourbaki Ordering Conventions When literature has multiple conventional orderings (e.g., quaternion algebra constants), Bourbaki is an accepted authority. Note deviations in docum…

## 2a8492569e86eac5d9 — Add coercions, equivalences, `↔` lemmas, or `toXxx` maps where they are the natural route between adjacent abstractions.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `e084fa4deb4473de` Add coercions, equivalences, `↔` lemmas, or `toXxx` maps where they are the natural route between adjacent abstractions. Families, Completeness, And Bridges

## d19824d0046b342b52 — 1 vs one Absorbing Element Naming Prefer one in Pi contexts where Pi.single 1 would conflict with 1.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `7170e0238a21c3c8` 1 vs one Absorbing Element Naming Prefer one in Pi contexts where Pi.single 1 would conflict with 1. Use explicit one to avoid ambiguity. Do: one : α in Pi contexts where 1 is amb…

## 736b0b659564e10224 — Treat missing bridge lemmas as API holes, not as optional follow-up cleanup.

- Severity: `may`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `baff5c70f45e0475` Treat missing bridge lemmas as API holes, not as optional follow-up cleanup. Families, Completeness, And Bridges

## e7a5d756e5bc04433d — Promote Repeated Elementwise Rewrites to Shared Attributes When many proofs need the same elementwise rewrite bridge, promote it once in a shared owning module.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6a9da40210afc16b` Promote Repeated Elementwise Rewrites to Shared Attributes When many proofs need the same elementwise rewrite bridge, promote it once in a shared owning module. Do: Add shared ele…

## 2e4ac42f87e126db73 — Performance-Driven Instance Rewrites Need Evidence Plus a Maintainability Plan When replacing canonical helper-based instance derivations with explicit/direct inheritance for performance, reviewers expect both reproducible evidence and an…

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ec3bd3d4a70cd889` Performance-Driven Instance Rewrites Need Evidence Plus a Maintainability Plan When replacing canonical helper-based instance derivations with explicit/direct inheritance for perf…

## 222c43cd6b70bbd41d — If a repeated downstream workaround can be eliminated by a bridge once, add the bridge and delete the workaround pattern.

- Severity: `may`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `5338f6a7069bd1cf` If a repeated downstream workaround can be eliminated by a bridge once, add the bridge and delete the workaround pattern. Families, Completeness, And Bridges

## 64214bea662fab0c5a — Generalization Before Specialization: Nat.iterateM before TM-specific step_chain Consider general monadic iteration patterns before specialized variants.

- Severity: `may`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9462ccdd898ec9e7` Generalization Before Specialization: Nat.iterateM before TM-specific step_chain Consider general monadic iteration patterns before specialized variants. Reference (PR 9449, eric-…

## fa9fc94e7980a976c1 — Do not erase the more general source object by collapsing it to the specific canonical object.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `2a281c6f317c1358` Do not erase the more general source object by collapsing it to the specific canonical object.

