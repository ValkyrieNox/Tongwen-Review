# Angle 11 Rulebook — Rewriting And Normal Forms

Frozen output from `l2_consolidator_v2`.

## 31610dabc7a04d5b59 — Use simp says Over Non-Terminal simp at When a simp at h proof no longer terminates and needs replacement, use simp?

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `989e4fdb7796bf7a` Use simp says Over Non-Terminal simp at When a simp at h proof no longer terminates and needs replacement, use simp? [..] says to produce a verified replacement. Do: simp? [h₁, h₂…
  - `80b17f591f189df0` Non-Terminal simp → simp only [...] or simp? Non-terminal simp (that doesn't close the goal) should always use simp only [...] with explicit lemma list, or be replaced by simp? to…
  - `b96e5a4d50eb54c7` simp_rw over simp for Readability in Rewrite-Heavy Proofs When a proof requires multiple rewrites, simp_rw produces more readable diffs than chaining simp. Do: simp_rw [h1, h2, ←…
- Negative examples:
  - `47ddfe178b570615` Use simpa Not Non-Terminal simp When a simp call is immediately followed by another tactic, prefer simpa using. Do: simpa [h1, h2] using h3 — terminal simp Don't: simp [h1] at h;…
  - `a7d74a35ada4e10e` Use rw Not rewrite in Proofs Lean 4 prefers rw over rewrite. Use rw consistently. Do: rw [h, mul_comm] Don't: rewrite [h, mul_comm] in new proof code Note: Some older Lean 3 habit…
  - `cf629cc2224c6d6f` Fix Non-Terminal simp with simp only [...] or suffices ... by simpa When simp cannot close the goal and the simplification is intentionally bounded, make it explicit with simp onl…

## 8e763da37b0610fd8b — Rewrite hypotheses and goals precisely When the same rewrite should apply to a hypothesis and the goal, write `simp only [...] at h ⊢` or `rw [...] at h ⊢`.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ab9b85dfc9c3e5da` Prefer `simpa ... using ...` for direct simplification When a goal is solved by simplifying an existing term or hypothesis, write `simpa [...] using h` rather than `simp [...] at…
  - `b7f9511ba1e0c5f7` Use `rwa` only when the combined rewrite-and-close step is clearly better If a rewrite immediately turns the goal or hypothesis into something solved, `rwa` can be concise. Otherw…
  - `63b0d930f2114e4a` Use contextual `simp` deliberately When simplification must use hypotheses introduced inside the goal, enable contextual simplification explicitly with `simp +contextual`, `simp […
- Negative examples:
  - `d983c469320e0dd2` Rewrite hypotheses and goals precisely When the same rewrite should apply to a hypothesis and the goal, write `simp only [...] at h ⊢` or `rw [...] at h ⊢`. Avoid `at *`, which ma…

## ff275201c1850533f1 — Prefer terminal `simp` Use plain `simp` or `simp [...]` when it closes the goal.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `9b97f8384a6a87f4` Prefer terminal `simp` Use plain `simp` or `simp [...]` when it closes the goal. Only replace it with `simp only [...]` if you need tighter control for stability, performance, or…
  - `966af233a368e1a6` Use simpa only Over intro / rw When the Goal Closes When a goal can be closed by a combination of intro and rw, prefer simpa only [lemmas] to both steps combined. Do: simpa only […
  - `00a99fccc5686b07` Combine Non-Terminal Simp Only When No Dependency Conflict Non-terminal simp calls can be combined when the earlier simp doesn't create goals that prevent the later lemmas from fi…
- Negative examples:
  - `0c7c03e5ec34c38c` Prefer `simpa` when simplification closes the goal Use `simpa` or `simpa using h` when a hypothesis or lemma solves the goal up to simplification. Do not use `simpa` if no simplif…
  - `c720799c8897a87a` Use rwa When a Rewrite Closes the Goal When rw already closes the goal, use rwa instead of rw followed by exact. Do: rwa [h, mul_comm] at hB Don't: rw [h, mul_comm] at hB; exact h…

## a488e8377193bcba19 — Use simp only [...] When simp Cannot Close and Non-Terminal When simp cannot close the goal and the simplification is intentionally bounded, use simp only [...] explicitly rather than leaving a non-terminal simp.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Negative examples:
  - `61d4b1729730ac60` Use simp only [...] When simp Cannot Close and Non-Terminal When simp cannot close the goal and the simplification is intentionally bounded, use simp only [...] explicitly rather…
  - `bfe5f272e88762cf` Use · Dot for Non-Closing Tactics; Consistency Over One-Style Use · bullet for tactics that don't always close the goal (e.g., rw, simp only). For closing tactics (exact, rfl, dec…
  - `78371efca6087ec6` Use · (Dot) for Non-Closing Tactics; Consistency Over One-Style Use · bullet for tactics that don't always close the goal (e.g., rw, simp only). For closing tactics (exact, rfl, d…

## d13c64898e37f80749 — Use cast-normalization tactics for coercion cleanup When casts between numeric types are the main obstacle, use `norm_cast`, `mod_cast`, or `push_cast` rather than manual rewriting.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `ed7f834e6e03b086` Use cast-normalization tactics for coercion cleanup When casts between numeric types are the main obstacle, use `norm_cast`, `mod_cast`, or `push_cast` rather than manual rewritin…
  - `b6b85bab239b5c48` Prefer coercion and cast lemmas over low-level injectivity arguments When rewriting through bundled maps or casts, use `coe_*`, `*_apply`, `norm_cast`, and `push_cast` lemmas inst…
  - `c372d551b116bc64` Register coercions properly for cast tools If `norm_cast` or related tools must detect a coercion after unfolding, ensure the coercion is registered appropriately so cast normaliz…

## e92c36c448098cb848 — Explain unusual proof/code tricks that remain necessary If final code contains non-obvious constructs such as `_`, `change`, terminal `simp only`, unusual parser forms, or delicate elaboration tricks, add a short comment explaining why the…

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `52f40c8cc826be84` Explain unusual proof/code tricks that remain necessary If final code contains non-obvious constructs such as `_`, `change`, terminal `simp only`, unusual parser forms, or delicat…
  - `4b747be1e2107e14` Use simp only [...] with Documentation When Disabling Lemmas When a simp call intentionally excludes certain lemmas (e.g., to prevent ge_iff_le from firing), use simp only [...] w…
  - `f5a76d1f9c61abd5` Use simp? / says to Review Complex simp Calls When a simp call is complex or non-obvious, use simp? (or simp? [lemmas]) to inspect the resulting simp set, then use says to commit…

## e9d323102597c096b9 — Def by default creates semireducible definitions and abbrev creates reducible (and @[inline]) definitions.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_official_style.
- Positive examples:
  - `dacb5c43bb3f2e74` def by default creates semireducible definitions and abbrev creates reducible (and @[inline]) definitions. When designing definitions, an author should give thought to the transpa…
  - `46f7ce8b560a4f71` semireducible definitions (the default) are usually not unfolded in main tactics like rw and simp, but can be unfolded with a little effort like explicitly calling rfl or erw. Sem…
- Negative examples:
  - `d1317e42fbb7874b` Do not tag definitions themselves with `@[simp]` Put `@[simp]` on lemmas about a definition, not on the `def` or `abbrev` itself, unless global unfolding is truly intended. For st…

## 29a3ab75fdb266509b — Use Explicit HMul.hMul and LE.le for Performance in Rewrites When rewriting with multiplication or order operators, using fully-explicit @[hsimp] lemmas (HMul.hMul, LE.le) can be faster than relying on default elaboration.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cd7fc5fdd62b9c73` Use Explicit HMul.hMul and LE.le for Performance in Rewrites When rewriting with multiplication or order operators, using fully-explicit @[hsimp] lemmas (HMul.hMul, LE.le) can be…

## 71c21681bbf6bd5c23 — Lint-Style Bot = Legitimate Style Authority The lint-style bot (reviewdog) filings are treated as authoritative style corrections that must be addressed before merging, not just automated noise.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ce7de89cc3f05c8a` Lint-Style Bot = Legitimate Style Authority The lint-style bot (reviewdog) filings are treated as authoritative style corrections that must be addressed before merging, not just a…

## ef98d261a34dde9831 — Irreducible definitions are never unfolded unless the user explicitly requests it (e.g using the unfold tactic, or by using the unseal command).

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Negative examples:
  - `6754edab99b108fc` irreducible definitions are never unfolded unless the user explicitly requests it (e.g using the unfold tactic, or by using the unseal command).

## 30d883e81f91ded898 — Each diff should carry one coherent mathematical or engineering idea whenever possible.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Negative examples:
  - `e58aebead4b63e11` Each diff should carry one coherent mathematical or engineering idea whenever possible. Review Scope And Change Hygiene

## 4fc0a9860df741d0a5 — Dsimp before ext for Performance Placing dsimp before ext reduces unification work significantly — can yield 58-95% instruction reduction.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d9a1b9bd1b99ad9c` dsimp before ext for Performance Placing dsimp before ext reduces unification work significantly — can yield 58-95% instruction reduction. Do: dsimp first, then ext Don't: ext wit…

## 529bd5ac056fc12173 — Don't Rely on rw [a, b, c] Equaling rw [a]; rw [b]; rw [c] While rw [a, b, c] is syntactically equivalent to sequential rw calls, the equivalence is not always semantically transparent — especially in complex goal states where later rewrit…

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `ebaaac8541eded4c` Don't Rely on rw [a, b, c] Equaling rw [a]; rw [b]; rw [c] While rw [a, b, c] is syntactically equivalent to sequential rw calls, the equivalence is not always semantically transp…

## 460283b4356cc84aa7 — Orient rewrite lemmas and simp lemmas toward simplification State equalities with the more complicated expression on the left and the simpler normal form on the right.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 13
- Conflicts: none
- Rationale: Merged 13 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `40adcf47ce72aea3` Orient rewrite lemmas and simp lemmas toward simplification State equalities with the more complicated expression on the left and the simpler normal form on the right. Do the same…
  - `a7db69fa0415ec73` Use direct coercion and normalization lemmas when needed If downstream use needs a specific coercion equality, state it explicitly in canonical form instead of relying on unfoldin…
  - `05d234b820184b56` Prefer canonical left-hand sides and rewrite-friendly statement forms Orient equalities and `iff` lemmas so the left-hand side is the expression users naturally encounter in goals…
- Negative examples:
  - `48ab321a9cdbd6e7` Use FunLike.coe as Simp Normal Form When porting from CoeFun to FunLike, the simp normal form is FunLike.coe. Do: Use FunLike.coe in simp lemmas; don't keep toFun_eq as normal for…

## 808b77b767729ca4e8 — Avoid `erw` Do not use `erw`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 13
- Conflicts: none
- Rationale: Merged 13 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `b8581f00fa95bc91` Use `erw` only as a last resort Prefer `rw`, possibly after `dsimp` or `change`. Reach for `erw` only when ordinary rewriting fails because of transparency or definitional-equalit…
  - `d7858d11754aeb76` Repeated `simp; exact`, `erw`, `change`, cast repair, or transport repair is evidence that the surrounding API still needs abstraction work. Simplification, Rewriting, And Automat…
- Negative examples:
  - `5d60e02deaf9ee98` Avoid `erw` Do not use `erw`. If `rw` fails, normalize with `dsimp`, `change`, or `simp only`, or add the proper API lemma so ordinary rewriting works. simp_usage COVERED both
  - `859937c90c5b32a0` Avoid `unfold` in proofs when API lemmas suffice Prefer public rewrite lemmas, `rw`, `simp`, or `dsimp` over `unfold`. Use definitional unfolding only in a controlled way when no…
  - `c9ffc3a5e46c03c4` Avoid `simp_all` unless necessary `simp_all` is aggressive and rewrites the whole context. Prefer targeted `simp at h ⊢` or `simp only [...]` unless you genuinely need hypotheses…

## 79fc91086310f17588 — Use `rw` for a single targeted rewrite If you want one specific rewrite in one place, use `rw`/`rw [...] at h` rather than `simp only [...]`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `4601a5fd9b89ad30` Use `rw` for a single targeted rewrite If you want one specific rewrite in one place, use `rw`/`rw [...] at h` rather than `simp only [...]`. Reserve `simp` for simplification, no…
  - `41c5dc2f9bbd4659` Use controlled simplification when stability matters Use `simp only [...]` or `dsimp only [...]` when you want a specific simplification set or controlled definitional unfolding.…
  - `5f62d506b4a90945` Prove definitional equalities by `rfl` If a lemma is definitionally true, write it as `:= rfl` rather than `by simp` or usually even `by rfl`. This makes the lemma usable by `dsim…

## b906bfc3fdf52dc6b2 — Use `simp only [...]` when exact control matters When proof stability, performance, or intent depends on exactly which rewrites fire, use `simp only [...]` with a minimal lemma list.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `86baeadd9e8ed972` Use `simp only [...]` when exact control matters When proof stability, performance, or intent depends on exactly which rewrites fire, use `simp only [...]` with a minimal lemma li…
  - `d679020450ee0e35` Use `simp?` and tracing to debug `simp` If a `simp` call is fragile, slow, or surprising, run `simp?` to discover a good lemma list, and use tracing when needed to inspect fired r…
  - `56d0bee10291bf0e` simp only [...] to Control Lemma Firing When only specific lemmas should fire in a simplification step, use simp only [...] to exclude unwanted lemmas from the simpset. Do: simp o…
- Negative examples:
  - `a1e73c83d268ba45` simpa only over simp [list] When you know exactly which lemmas should fire, use simpa only [lemma1, lemma2] for explicitness. Do: simpa only [mul_comm, add_assoc] Don't: simp [lem…

## 863ef57e991b1070d2 — Prefer `simpa`/`simpa using` for short adaptations If a proof is just an existing lemma plus harmless rewriting, use `simpa` rather than a longer `rw`/`apply`/`exact` sequence.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `e0da68b22c5cae19` Prefer `simpa`/`simpa using` for short adaptations If a proof is just an existing lemma plus harmless rewriting, use `simpa` rather than a longer `rw`/`apply`/`exact` sequence. pr…
  - `1282f94e07865b8f` Adapt existing lemmas with rewriting instead of reproving variants If an existing theorem nearly matches the goal, use `rw`, `simp`, `simpa`, `convert`, `symm`, or argument reorde…
  - `e84b63f960c05d94` Reuse existing lemmas and APIs before writing long proofs If a proof is longer than expected, first search for a theorem that already expresses the needed fact, perhaps after a sm…
- Negative examples:
  - `8184c09f05de0f47` Prefer exact theorem application when the goal already matches If the goal is exactly an existing theorem, use `exact`, `simpa`, or direct application. Do not reconstruct a proof…

## 4744bdbd6675531543 — Keep simp lemma left-hand sides in simp-normal form Do not mark a lemma `[simp]` if its left-hand side itself simplifies further by existing simp lemmas.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `27be406ce6fb3ec6` Prioritize correct `simp` normal forms over vague “performance” explanations If an issue is really that expressions simplify to a bad normal form, describe and fix it as a `simp`/…
- Negative examples:
  - `4e3d36c50560d84b` Keep simp lemma left-hand sides in simp-normal form Do not mark a lemma `[simp]` if its left-hand side itself simplifies further by existing simp lemmas. Restate the lemma in the…
  - `01afecc561adf379` Avoid simp loops and expanding rewrites Do not add `[simp]` lemmas that rewrite back and forth, recreate their own left-hand side, or make expressions larger. In particular, avoid…
  - `c1dedb904c211b89` Keep simp lemmas compatible with `field_simp` Do not add global simp lemmas that interfere with denominator normalization or the side conditions generated by `field_simp`. Rewrite…

## 9352cc92a0820a4079 — Do not make algebraic rearrangement lemmas global simp rules Do not mark commutativity, associativity, distributivity, or similar rearrangement lemmas as global `[simp]`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d04c841122d2f659` Do not make algebraic rearrangement lemmas global simp rules Do not mark commutativity, associativity, distributivity, or similar rearrangement lemmas as global `[simp]`. Use them…
  - `21c2634fad9021e4` Do not use implications as simp rules Simp works best with equalities and `iff` lemmas. Do not try to use plain implications as simp rules. simp_usage NEW pr_reviews_only
  - `525108032a670e49` Only add `@[simp]` when it improves automation Do not mark a lemma `@[simp]` just because it is easy to prove. A simp lemma should be broadly useful, should fire often, and should…

## ddb5e5b04c18cca2d3 — Use standard simplification and aliasing mechanisms Mark genuinely useful rewrite lemmas with `@[simp]` instead of duplicating simplification logic elsewhere.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `a6644272565517ff` Use standard simplification and aliasing mechanisms Mark genuinely useful rewrite lemmas with `@[simp]` instead of duplicating simplification logic elsewhere. When introducing a n…
  - `27945a0e4a8ac88d` Provide and use automation-friendly rewrite lemmas For new definitions and bundled structures, add the standard lemmas needed for simplification and rewriting, especially for coer…
  - `cea98d3178ae6724` contrapose! Is Fragile; Use contrapose + simp Instead When contrapose! this fails (especially in ports where contrapose behavior changed), split it: Do: contrapose h; simp only [.…
- Negative examples:
  - `8c802da7d2079424` Avoid contrapose! in Ports; Use contrapose + simp Instead contrapose! this is fragile in Lean 4 ports where contrapose behavior changed. Split it: Do: contrapose h; simp only [...…

## dfe83ce112dbdf2479 — Keep simp attributes consistent across related lemmas If one lemma in a natural family is `[simp]`, analogous variants usually should be too—or none should be.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `9e7bd814a239bedc` Keep simp attributes consistent across related lemmas If one lemma in a natural family is `[simp]`, analogous variants usually should be too—or none should be. Inconsistent simp t…
  - `690c85d21d760d77` Use `to_additive` with simp attributes explicitly When a lemma’s simp behavior should transfer to its additive version, use the supported form ```lean @[to_additive (attr := simp)…
  - `18327fd4940697e1` Add simp to Symmetry Lemmas When the Original Lemma Has simp When adding @[simp] to a lemma, also add @[simp] to its symmetry variant if one exists. Do: If antidiagonal_equiv_fin…

## 79d46162368524a1a4 — Keep `dsimp` targeted Prefer `dsimp only [...]` or `dsimp at h` over broad `dsimp at *`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `4cd4f8ef0e1c73e9` Keep `dsimp` targeted Prefer `dsimp only [...]` or `dsimp at h` over broad `dsimp at *`. Uncontrolled definitional unfolding is noisy, fragile, and often makes goals larger. simp_…
  - `610cca14096b6eeb` Prefer targeted rewriting and canonical normal forms Use focused `rw`, `simp only [...]`, or local simplification at the relevant hypothesis or goal rather than broad simplificati…
  - `6248021eb673b943` simp only over Bare simp Prefer simp only [...] over bare simp for explicitness. Reference (PR 9945, eric-wieser):

## fee00908ad332508cf — ← Rewrite Direction in calc Blocks In calc blocks, the ← arrow reverses the rewrite direction.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8f4e2aa3dd74f7a0` ← Rewrite Direction in calc Blocks In calc blocks, the ← arrow reverses the rewrite direction. Use simp only [← one_add_one_eq_two] to rewrite 2 back to 1 + 1. Do: simp only [← on…
  - `cef4ef0e887c98a0` ← Rewrite Direction in calc Blocks In calc blocks, the ← arrow reverses the rewrite direction. Use it intentionally to simplify from complex to simple expressions. Do: simp only […
  - `bc6629ee2c331081` ← Rewrite Direction: When to Use the Reverse Operator In calc blocks and rewrites, the ← arrow reverses the rewrite direction. Use it intentionally. Do: simp only [← one_add_one_e…

## 2fd1f8dc9516c18e1e — Prefer automation-friendly API lemmas over repeated unfolding If a proof pattern recurs, add a dedicated simp lemma, ext lemma, congruence lemma, or other API lemma instead of repeatedly unfolding definitions by hand.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d0b59a84f6748b5f` Prefer automation-friendly API lemmas over repeated unfolding If a proof pattern recurs, add a dedicated simp lemma, ext lemma, congruence lemma, or other API lemma instead of rep…
  - `7ad79912a89a1f43` Add reusable API lemmas when proofs repeatedly need awkward rewrites If proofs repeatedly require `change`, `convert`, long `rw` chains, or transport boilerplate, that usually ind…
  - `50f183ef90a7defb` Prefer dedicated coercion simp lemmas over relying on defeq If `simp` does not rewrite through a coercion by definitional equality alone, add a targeted simp lemma matching the ex…

## 1201c41a5387f9187a — Use conv Plus rw When simp_rw Is Unstable When simp_rw times out or rewrites too broadly, switch to targeted rewrites.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5785fb9a060deb3a` Use conv Plus rw When simp_rw Is Unstable When simp_rw times out or rewrites too broadly, switch to targeted rewrites. Do: Use conv with explicit rw at the intended subterm when s…
  - `81a1a98f1328905d` Replace Non-Terminating simp with Targeted Rewrites When simp loops, times out, or burns excessive heartbeats, switch to explicit rewrites and track the missing automation hook. D…
  - `fad9db664abc890d` simp only [← lemma1, lemma2, Function.comp, Equiv.apply_symm_apply] When simp Times Out Lean 4's Function.comp is no longer reducible in the same way. When simp fails to apply com…

## bb35b0a761d4ceb3a9 — Use `simp_rw` for repeated or under-binder rewriting Use `simp_rw [...]` when you need repeated directed rewriting, especially under binders or throughout a term.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `55033a97af7d7420` Use `simp_rw` for repeated or under-binder rewriting Use `simp_rw [...]` when you need repeated directed rewriting, especially under binders or throughout a term. Prefer it over r…
  - `ed67075393e40796` Use `simp_rw` for repeated rewriting or rewriting under binders Prefer `simp_rw` when the same rewrite should happen repeatedly or inside binders, lambdas, or quantifiers. It is o…
- Negative examples:
  - `5b116d0ee6653272` Keep rewriting and simplification local and goal-directed Rewrite only the subexpressions you need, when you need them. Avoid large premature rewrites of the goal or hypotheses th…

## 50d2e071ba4f3ff76b — Prefer rewriting lemmas over `unfold` Avoid broad `unfold` in proofs.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `60455619a1dd952f` Prefer rewriting lemmas over `unfold` Avoid broad `unfold` in proofs. Add and use named lemmas such as `foo_def` or `foo_apply` so rewriting is explicit and stable. proof_style CO…
  - `ffa10ae3de59de5b` Avoid non-terminal `simp` Do not use broad `simp` in the middle of a proof when it leaves substantial work behind. For non-terminal simplification, prefer `simp only [...]`, `rw`,…
  - `54a0abe777672fbb` rw Before aesop for Single-Rewrite Goals; Don't Use aesop for Overkill When a goal can be closed by a single rewrite followed by simp, prefer suffices : new_goal · simpa or rw [←…

## b3045b70c51eaa5ccd — Pass local hypotheses explicitly to `simp` If simplification depends on local facts, include them explicitly with `simp [h]`, `simp only [h]`, or `simp [h] at hx ⊢`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `5d39ee74fbdbe23b` Pass local hypotheses explicitly to `simp` If simplification depends on local facts, include them explicitly with `simp [h]`, `simp only [h]`, or `simp [h] at hx ⊢`. Do not rely o…
  - `618ecf94208cca8f` Avoid Non-Terminal simp / dsimp Use simplification as a finishing step, or make intermediate simplification explicitly scoped. Do: Use simpa/exact to close, or use simp only [...]…
  - `18047b3359dc7d2f` Avoid Non-Terminal simp / dsimp Use simplification as a finishing step, or make intermediate simplification explicitly scoped. Do: Use simpa/exact to close, or use simp only [...]…

## ec1fecde9fafaf6f84 — Do not unfold definitions when interface lemmas already exist Treat definitions as opaque when there are named lemmas describing their behavior.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `51f421815609b700` Do not unfold definitions when interface lemmas already exist Treat definitions as opaque when there are named lemmas describing their behavior. Prefer `*_apply`, `*_def`, `mem_*`…
  - `f94ee77d707a292e` Reuse existing API; do not add redundant declarations Before adding a new lemma, definition, or instance, check whether the result already already exists, is a direct specializati…
  - `406bfc562a0bfab3` Keep abstraction boundaries opaque Do not unfold wrappers, type synonyms, structures, or proof terms just to make a proof go through unless there is a compelling reason. Prove and…

## 1a2837db7237cc1272 — Use standard cast and numeral APIs Prefer `Nat.cast`, `Int.cast`, `algebraMap`, and the associated lemmas over ad hoc cast formulations.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `f92f56a007436056` Use standard cast and numeral APIs Prefer `Nat.cast`, `Int.cast`, `algebraMap`, and the associated lemmas over ad hoc cast formulations. Use `norm_cast`, `push_cast`, and the corr…
  - `63ae839630ecfd5e` unfold is a Code Smell Prefer simp-able lemmas over unfold for definitional cleanup. Reference (PR 10057, kbuzzard): "unfold is usually regarded as a code smell as well"

## d34ec365768f9e51e5 — Use simp only [...] When simp Can't Find Expected Lemmas When simp fails to apply lemmas that should be present (e.g., WithBot.coe_lt_coe), specify the lemmas explicitly with simp only [...].

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9ecf67cc233fd82c` Use simp only [...] When simp Can't Find Expected Lemmas When simp fails to apply lemmas that should be present (e.g., WithBot.coe_lt_coe), specify the lemmas explicitly with simp…
  - `6139037ad3b421de` Use dsimp only When apply_fun Can't See the Goal Structure When apply_fun or congr fails to apply because the goal doesn't "look like" the expected relation, use dsimp only to nor…

## cab41998857e6ff4fd — Use explicit field names and standard record update syntax Construct structures with named fields and update records with `{ r with field := ...

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `97de3aa0e9a9ff00` Use explicit field names and standard record update syntax Construct structures with named fields and update records with `{ r with field := ... }` rather than positional construc…
  - `569cca1c1a5c8f13` Reuse existing structure data when constructing structures When building a structure from an existing one, use structure extension or record update syntax such as `..` or `{ r wit…

## 196f66673aaa052125 — Use `_def` for definitional unfolding lemmas When a theorem simply unfolds a definition to its defining expression, `_def` is an appropriate suffix.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d01b40e8902a3dcc` Use `_def` for definitional unfolding lemmas When a theorem simply unfolds a definition to its defining expression, `_def` is an appropriate suffix. naming NEW both
  - `3eead29feab11e84` Control expensive unfolding and computation when performance matters If elaboration or kernel checking is slow because a definition unfolds aggressively, factor expensive computat…

## 214bdd80f4945f35d6 — Use `@[simps!]` when stronger unfolding is needed If ordinary `@[simps]` does not see through the definition enough to generate useful lemmas, use `@[simps!]`, especially for non-constructor bodies or type synonyms.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `9f961926cab50f53` Use `@[simps!]` when stronger unfolding is needed If ordinary `@[simps]` does not see through the definition enough to generate useful lemmas, use `@[simps!]`, especially for non-…
  - `d1328f800112706a` Bridge Frequent Type-Synonym Rewrites in the Alias Namespace Do: Add alias-namespace lemmas when generic lemmas on the underlying type are repeatedly needed through a synonym inte…

## f6e8fa781fb0180180 — Use `@[reassoc]` without `simp` when only reassociation is wanted If a categorical lemma should support reassociation rewriting but should not be a global simp rule, use `@[reassoc]` alone.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e0953b17786bd159` Use `@[reassoc]` without `simp` when only reassociation is wanted If a categorical lemma should support reassociation rewriting but should not be a global simp rule, use `@[reasso…
  - `bc445c553d059ab0` Use `@[reassoc (attr := simp)]` for categorical composition lemmas For category-theoretic lemmas meant to rewrite under composition, use `@[reassoc (attr := simp)]` so both the or…

## 076d736d27e30555c4 — Transparency and API design Central to Lean being a practically performant proof assistant is avoiding checking of definitional equality for very large terms.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: `6f75072d9081607ea5`
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_official_style.
- Negative examples:
  - `078264fce68993dd` Transparency and API design Central to Lean being a practically performant proof assistant is avoiding checking of definitional equality for very large terms. In the elaborator (t…
  - `46cbe1c2251b3ab5` Prefer explicit API lemmas over fragile definitional equality Do not rely on accidental definitional equality across wrappers, coercions, or implementation details in library-faci…

## b653987c6a6da67f69 — Remove redundant simplification Delete `simp`, `simp only`, `rw`, or `dsimp` calls that do not materially change the proof state, including rewrites that merely repeat what a previous `simp` already did.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `6eb24c8db431eb9c` Combine consecutive rewrites When several rewrites happen in the same proof state, combine them into one `rw [...]` call. This reduces noise and makes the proof easier to read. ``…
- Negative examples:
  - `f22b60c168aca4f5` Remove redundant simplification Delete `simp`, `simp only`, `rw`, or `dsimp` calls that do not materially change the proof state, including rewrites that merely repeat what a prev…

## 50cb16b61adeeeb8c6 — Prove independence lemmas for choice-based definitions If a definition depends on an auxiliary choice such as a basis, representative, or witness, prove that the resulting object or property is independent of that choice.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `85ccf9ef3aa3c5ff` Prove independence lemmas for choice-based definitions If a definition depends on an auxiliary choice such as a basis, representative, or witness, prove that the resulting object…
- Negative examples:
  - `39b92de1b4b7df53` Do Not Put @[simp] on Match-Based Definitions When a definition is written by pattern matching, avoid tagging the definition itself with @[simp]. Do: Keep the definition untagged…

## 9da3378453657ec19e — Prefer `↔` characterizations for genuine equivalences When both directions are natural, state the result as an `iff` and use an `_iff` name.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a13263e862b29e43` Prefer `↔` characterizations for genuine equivalences When both directions are natural, state the result as an `iff` and use an `_iff` name. Prefer `P ↔ Q` over `P = Q` for propos…
  - `e2e60bdaa682a65d` Provide both forward and inverse simp lemmas for equivalences when canonical For `Equiv`, `MulEquiv`, isomorphisms, and similar objects intended for rewriting, provide simp lemmas…

## b9fb006519b07c346b — Prefer `obtain rfl | h := eq_or_ne ...` for equality splits When splitting on whether a term equals a distinguished value, use `obtain rfl | h := eq_or_ne ...` so the `rfl` branch rewrites automatically.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `aeb4da1d71ea32e4` Prefer `obtain rfl | h := eq_or_ne ...` for equality splits When splitting on whether a term equals a distinguished value, use `obtain rfl | h := eq_or_ne ...` so the `rfl` branch…
  - `e8b1ab90cd97d312` Use `subst` or `obtain rfl` for variable equalities When an equality identifies a variable with a term, rewrite it away globally with `subst` or `obtain rfl := h` rather than carr…

## 2f047303e60ceae417 — Prefer `dsimp` for pure definitional reduction Use `dsimp`/`dsimp only` when you only need definitional unfolding such as beta, zeta, iota, or projection reduction.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c36426047ff97607` Prefer `dsimp` for pure definitional reduction Use `dsimp`/`dsimp only` when you only need definitional unfolding such as beta, zeta, iota, or projection reduction. Use `simp` whe…
  - `9f812c2f601e0822` Unfold only what you need, and prefer `dsimp` for definitional simplification When unfolding is necessary, target the exact constant with `dsimp only [...]` or a narrow `unfold`.…

## a0db71a837cbc7fb7b — Prefer `calc` for readable chains When a proof is naturally a chain of equalities or inequalities, use `calc` rather than repeated transitivity lemmas or a long tactic script.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `57102268d178579b` Prefer `calc` for readable chains When a proof is naturally a chain of equalities or inequalities, use `calc` rather than repeated transitivity lemmas or a long tactic script. ```…
  - `bf2fbb25031f556f` Prefer `simp` over long chains of simp-lemma rewrites If a proof is mostly a sequence of rewrites by simp lemmas, replace it with one `simp` or `simpa` call. Conversely, if a sing…

## 19a5c084ee20149c83 — Prefer `@[simps]` to generate projection simp lemmas When defining a structure-valued object, equivalence, or homomorphism, use `@[simps]` so Mathlib generates the standard projection and evaluation lemmas automatically instead of writing…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `1709a1e8eca7cfaa` Prefer `@[simps]` to generate projection simp lemmas When defining a structure-valued object, equivalence, or homomorphism, use `@[simps]` so Mathlib generates the standard projec…
  - `df019c6678edae6b` Prefer `@[simps]` and `simps` for projection lemmas When defining structures, equivalences, or morphisms, use `@[simps]` or related projection-generation support rather than hand-…

## f3fa5e15453f001d1b — Output for Mid-Proof Simplification When simplification is needed mid-proof, keep the rewrite set explicit.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cd70ed7f56e7ace7` Prefer simp? Output for Mid-Proof Simplification When simplification is needed mid-proof, keep the rewrite set explicit. Do: Replace broad mid-proof simplification with simp?-sugg…
  - `4636dd775e9626ea` simpa rw Over simp only When Rewrites Are Needed Mid-Simplification When the primary goal is simplification but some rewrites are also needed, simpa rw [lemma] is cleaner than sep…

## 286d2cf540cbfac8a5 — Handle dependent rewriting explicitly When later arguments depend on earlier equalities, prefer `subst`, `rintro rfl`, `obtain rfl`, `dsimp`, or explicit cast lemmas.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `840f0f33a081a4d4` show _ from by simp Over exact_mod_cast When Definitional When the goal is definitional equality after a cast, exact_mod_cast Iff.rfl can replace explicit rw/norm_cast chains. Do:…
- Negative examples:
  - `e9b17a2a5bd85159` Handle dependent rewriting explicitly When later arguments depend on earlier equalities, prefer `subst`, `rintro rfl`, `obtain rfl`, `dsimp`, or explicit cast lemmas. Do not hope…

## 648def689256c8c7ff — For `iff` lemmas, keep arguments mostly implicit In `↔` lemmas, variables appearing on both sides should usually be implicit so users can write `rw [foo_iff]` or use `h.mp` and `h.mpr` without supplying extra arguments.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a2b6f4e62a884a0f` For `iff` lemmas, keep arguments mostly implicit In `↔` lemmas, variables appearing on both sides should usually be implicit so users can write `rw [foo_iff]` or use `h.mp` and `h…
  - `6dca58f756059886` Use `alias` for useful alternate names and `iff` directions When one direction of an `iff` is commonly used directly, expose it under a good name with `alias` rather than forcing…

## f76c4d57a662c98471 — Design APIs to compose with existing automation Prefer theorem shapes and attributes that work with `simp`, `norm_cast`, `gcongr`, `positivity`, `ext`, and related tools.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `285dcc71b5499a70` Design APIs to compose with existing automation Prefer theorem shapes and attributes that work with `simp`, `norm_cast`, `gcongr`, `positivity`, `ext`, and related tools. If a new…
  - `321c425c2e2bb8ea` Add automation attributes deliberately Tag lemmas with attributes such as `@[simp]`, `@[ext]`, `@[gcongr]`, `@[fun_prop]`, `@[mono]`, `@[norm_cast]`, `@[aesop]`, or `@[grind]` onl…

## 6f75072d9081607ea5 — Decide Executes at Runtime in Lean 4; Prefer Definitional Equality for Speed In Lean 4, decide executes at runtime.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: `076d736d27e30555c4`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `df6b2301401f4c13` decide Executes at Runtime in Lean 4; Prefer Definitional Equality for Speed In Lean 4, decide executes at runtime. For proofs about finite types where definitional equality can r…
  - `55acefddeb9ff2c3` erw Replaces rw After leanprover/lean4#2644 Lean 4 PR #2644 changed how definitional equality works in simp. Many rw calls became erw (explicit rewrite). Do: erw [coe_comp] when r…

## 0a06bf4663ceeb89a6 — Verify whether a configuration change affects source files or only editor display Before enforcing an editor or configuration setting, check whether it changes actual file contents or only local presentation.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `8943ed493aee43bf` Verify whether a configuration change affects source files or only editor display Before enforcing an editor or configuration setting, check whether it changes actual file content…

## d651790b19c74d8fe0 — Use standard spacing and avoid manual alignment Write `x : α`, `a + b`, `rw [h₁, h₂]`, and similar standard spacing.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d5c5ed94f0111013` Use standard spacing and avoid manual alignment Write `x : α`, `a + b`, `rw [h₁, h₂]`, and similar standard spacing. Do not align columns with extra spaces; use ordinary indentati…

## f52131b3da2f32e6f1 — Use standard `if`/`dite` rewriting lemmas For conditional expressions, use lemmas such as `if_pos`, `if_neg`, `dif_pos`, `dif_neg`, `apply_ite`, and `apply_dite` that match the position of the conditional.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `dc0238bc7aa32148` Use standard `if`/`dite` rewriting lemmas For conditional expressions, use lemmas such as `if_pos`, `if_neg`, `dif_pos`, `dif_neg`, `apply_ite`, and `apply_dite` that match the po…

## 348bf328b8b3613902 — Use reducibility terminology precisely Do not call something “opaque” unless you mean Lean’s actual notion of opacity.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `9b5f54b69e297edc` Use reducibility terminology precisely Do not call something “opaque” unless you mean Lean’s actual notion of opacity. If you mean a different reducibility behavior, say so explic…

## 997e50c27215a9cdb9 — Use extensionality lemmas for equality of functions and structures For equality of functions, morphisms, sets, or structures, use `ext`, `funext`, `SetLike.ext`, `LinearMap.ext`, and similar lemmas rather than unfolding definitions or doin…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9f59eb36179a101c` Use extensionality lemmas for equality of functions and structures For equality of functions, morphisms, sets, or structures, use `ext`, `funext`, `SetLike.ext`, `LinearMap.ext`,…

## 0a2e08ed0f1ae6524b — Use explicit or named arguments when inference is brittle When applying lemmas with many arguments or ambiguous implicits, provide explicit or named arguments to stabilize elaboration and avoid dependence on argument order.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5f9bf411fbf3e019` Use explicit or named arguments when inference is brittle When applying lemmas with many arguments or ambiguous implicits, provide explicit or named arguments to stabilize elabora…

## 071f1b460448a03ad7 — Use `where`, `termination_by`, and `decreasing_by` in standard layout Indent `where` blocks consistently as part of the surrounding declaration, and keep `termination_by` and `decreasing_by` in the usual declaration layout.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `cc353e708565cb2c` Use `where`, `termination_by`, and `decreasing_by` in standard layout Indent `where` blocks consistently as part of the surrounding declaration, and keep `termination_by` and `dec…

## b5cf9b8825931c7fa1 — Use `conv` only for genuinely targeted rewriting If ordinary rewriting is insufficient, use `conv` to target a specific occurrence or position.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5c12c16e8d56cf74` Use `conv` only for genuinely targeted rewriting If ordinary rewriting is insufficient, use `conv` to target a specific occurrence or position. Make the target occurrence unambigu…

## dba221168d3fcdfa74 — Use `_apply` for evaluation lemmas If a lemma states the value of a function-like object at an argument, use the `_apply` suffix; use `_apply_apply` for doubly applied function-like objects.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `54646cd3e9b536c4` Use `_apply` for evaluation lemmas If a lemma states the value of a function-like object at an argument, use the `_apply` suffix; use `_apply_apply` for doubly applied function-li…

## 28d9e18780e8410142 — Use `TFAE` for many equivalent characterizations When proving several equivalent formulations of the same property, prefer a `TFAE` block over a large family of pairwise `iff` lemmas.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e05a6808c467fcbe` Use `TFAE` for many equivalent characterizations When proving several equivalent formulations of the same property, prefer a `TFAE` block over a large family of pairwise `iff` lem…

## cbcef5a1c2aee6f9b6 — Unfold only enough to expose the right rewrite If `simp` does not fire because the target is hidden behind a reducible definition or partial application, first `dsimp` or unfold just enough to expose the pattern, then simplify.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `39d84e351a447336` Unfold only enough to expose the right rewrite If `simp` does not fire because the target is hidden behind a reducible definition or partial application, first `dsimp` or unfold j…

## 7197a3cc3469576832 — Unfold Function Composition Explicitly in Rewrite Steps When a rewrite depends on function-composition unfolding, make that unfolding explicit.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8d852f27cabecbea` Unfold Function Composition Explicitly in Rewrite Steps When a rewrite depends on function-composition unfolding, make that unfolding explicit. Do: Use simp_rw [Function.comp] (or…

## 3dcb567c2e29bdb378 — The best refinement reduces surface area, clarifies intent, and increases reuse at the same time.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `0122019635c2c6b7` The best refinement reduces surface area, clarifies intent, and increases reuse at the same time. Review Scope And Change Hygiene

## 6ba6405c388a62d326 — Simpa rw [← lemma] Combining Rewrite and Simplify When a rewrite in a specific direction is needed as part of a simpa chain, use the rw variant inside simpa.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cbb13375f141c288` simpa rw [← lemma] Combining Rewrite and Simplify When a rewrite in a specific direction is needed as part of a simpa chain, use the rw variant inside simpa. Do: simpa rw [← Ideal…

## 3f54a2c1cfde6a3310 — Separate moves, renames, and deprecations from substantive edits When reorganizing files, prefer a pure move or rename first and content changes afterward.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ff9ee9e3fd439b75` Separate moves, renames, and deprecations from substantive edits When reorganizing files, prefer a pure move or rename first and content changes afterward. This keeps review, git…

## 31c1752762f5a5778d — Review shell code according to how it is actually executed Only raise shell-injection concerns when code actually constructs shell-parsed commands, such as through `eval` or `sh -c`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `65c5b6bb30b0cd57` Review shell code according to how it is actually executed Only raise shell-injection concerns when code actually constructs shell-parsed commands, such as through `eval` or `sh -…

## 2c6a399598c85d6135 — Respect `simps` and projection infrastructure If `simps` generates poor lemmas, write the desired lemma manually and support it with `initialize_simps_projection` when appropriate.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `082ee8f833cde151` Respect `simps` and projection infrastructure If `simps` generates poor lemmas, write the desired lemma manually and support it with `initialize_simps_projection` when appropriate…

## 3216d1b95bb7dbab6b — Reserve `refl`, `symm`, `trans`, `assoc`, and `comm` for their standard roles Use these suffixes only when the theorem really expresses reflexivity, symmetry, transitivity, reassociation, or commutativity.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `581e40f117e32726` Reserve `refl`, `symm`, `trans`, `assoc`, and `comm` for their standard roles Use these suffixes only when the theorem really expresses reflexivity, symmetry, transitivity, reasso…

## 5339adc5e391d2ee03 — Require evidence before adding metadata-heavy simproc or checker plumbing Do not introduce metadata threading, simproc plumbing, or similar infrastructure on a hot path without evidence that the overhead is acceptable.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `f1d3cebd6b377e65` Require evidence before adding metadata-heavy simproc or checker plumbing Do not introduce metadata threading, simproc plumbing, or similar infrastructure on a hot path without ev…

## 0f2eb49645111a8531 — Refactor for structure before micro-optimizing performance If a proof or file is slow, first reduce duplication, simplify elaboration, and improve structure.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `21097f7877f927b6` Refactor for structure before micro-optimizing performance If a proof or file is slow, first reduce duplication, simplify elaboration, and improve structure. Diagnose the source o…

## 65082e02f8d36a640c — Prove the general theorem first; derive special cases afterward When a specialized lemma is needed, first prove the underlying general result and obtain the special case by instantiation, rewriting, or a short corollary.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c8c7d92612821655` Prove the general theorem first; derive special cases afterward When a specialized lemma is needed, first prove the underlying general result and obtain the special case by instan…

## 8ec81b493e3db3f621 — Preserve useful existing documentation and avoid unnecessary churn Do not remove, weaken, or rewrite good existing documentation just for stylistic preference.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `de99c5e1182d773b` Preserve useful existing documentation and avoid unnecessary churn Do not remove, weaken, or rewrite good existing documentation just for stylistic preference. In a focused PR, pr…

## 41606498b39aff1db1 — Preserve usability when generalizing or refactoring API When replacing specialized API with a more general theorem or definition, make sure the old form remains easy to recover by `simpa`, an alias, or a thin wrapper if users are likely to…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e6d9b37aefd83183` Preserve usability when generalizing or refactoring API When replacing specialized API with a more general theorem or definition, make sure the old form remains easy to recover by…

## 7d9160eae93981f362 — Prefer homomorphism lemmas like `map_*` Use `map_sum`, `map_mul`, `map_pow`, `map_smul`, `map_zero`, and similar lemmas from the appropriate hom class instead of expanding definitions and simplifying by hand.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a9e765fba69a543c` Prefer homomorphism lemmas like `map_*` Use `map_sum`, `map_mul`, `map_pow`, `map_smul`, `map_zero`, and similar lemmas from the appropriate hom class instead of expanding definit…

## 5e2c5dd3b59d25a8e9 — Prefer explicit rewrites, `rw`, and `simpa` when they expose intent more clearly or more stably than ambient automation.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `3262e6061fda81ef` Prefer explicit rewrites, `rw`, and `simpa` when they expose intent more clearly or more stably than ambient automation. Simplification, Rewriting, And Automation

## 98b085bd43d48e34f1 — Prefer existing files; create new ones only when justified Add small or moderate extensions to an existing file when possible.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b2d72f84dd6e0d37` Prefer existing files; create new ones only when justified Add small or moderate extensions to an existing file when possible. Create a new file only when the material is substant…

## d75ec9599444837d11 — Prefer established topology, analysis, filter, and measure-theory API For continuity, convergence, neighborhoods, metric and uniform structures, asymptotics, integrability, interval integrals, and measure-theoretic constructions, use the s…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9d34336b6ecc5c47` Prefer established topology, analysis, filter, and measure-theory API For continuity, convergence, neighborhoods, metric and uniform structures, asymptotics, integrability, interv…

## 15705ed6cd3b385144 — Prefer direct application over unnecessary rewriting If an existing lemma already matches the goal, apply it directly with `exact`, `refine`, `.mp`, `.mpr`, or other standard projections instead of rewriting through equivalent formulations…

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `598ea1eadbc7234f` Prefer direct application over unnecessary rewriting If an existing lemma already matches the goal, apply it directly with `exact`, `refine`, `.mp`, `.mpr`, or other standard proj…

## 79b012cd43380ebef7 — Prefer characterization lemmas and canonical rewrites Use existing `..._iff`, `..._eq_...`, `mem_...`, `range_...`, `span_...`, `closure_...`, and similar lemmas to rewrite goals into standard forms.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `4e099f3e573a53be` Prefer characterization lemmas and canonical rewrites Use existing `..._iff`, `..._eq_...`, `mem_...`, `range_...`, `span_...`, `closure_...`, and similar lemmas to rewrite goals…

## 6f12962c46ed9918dd — Prefer `fun_prop` for routine function-property goals When the goal is continuity, measurability, differentiability, or a similar tagged function property, use `fun_prop`.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3e4a5737657ed6c1` Prefer `fun_prop` for routine function-property goals When the goal is continuity, measurability, differentiability, or a similar tagged function property, use `fun_prop`. Tag int…

## ef8f5ba8a42af6cbea — Prefer `congr!` for congruence-style subexpression changes Use `congr!` to rewrite inside larger expressions or strip matching outer structure.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `38a02f5d0a8d61ed` Prefer `congr!` for congruence-style subexpression changes Use `congr!` to rewrite inside larger expressions or strip matching outer structure. Use plain `congr` only when you spe…

## f0b1b51e234eb35dfd — Pass Explicit Arguments to rw When Pattern Matching Is Ambiguous When rewrite matching fails on metavariable-heavy goals, remove ambiguity in the rewrite call.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `37b3751479b654d7` Pass Explicit Arguments to rw When Pattern Matching Is Ambiguous When rewrite matching fails on metavariable-heavy goals, remove ambiguity in the rewrite call. Do: Pass explicit r…

## 066baa6f25ef9b08ee — Override fields locally instead of changing reducibility of shared definitions If a standard definition is intentionally non-reducible and making it reducible would hurt performance elsewhere, do not change the global definition just to sp…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `bce86b8e1fdfdf83` Override fields locally instead of changing reducibility of shared definitions If a standard definition is intentionally non-reducible and making it reducible would hurt performan…

## ef72dd968ceadba08d — Minimize conversions between optimized internal representations and `Expr` In tactics, simprocs, and metaprograms, keep data in the optimized internal representation for as long as possible and convert only at the boundary where an `Expr`…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `98a7a49624906c92` Minimize conversions between optimized internal representations and `Expr` In tactics, simprocs, and metaprograms, keep data in the optimized internal representation for as long a…

## b742bcc2105ab4cf79 — Leave explicit TODOs only for concrete deferred work Add `TODO` comments when there is a specific follow-up action that is genuinely being deferred and might otherwise be forgotten.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c986d24ccddcbd4f` Leave explicit TODOs only for concrete deferred work Add `TODO` comments when there is a specific follow-up action that is genuinely being deferred and might otherwise be forgotte…

## 8c4e51e539cd0727db — Keep theorem statements usable after simplification When a theorem is intended to be used after `simp` or `dsimp`, shape its arguments and conclusion so it matches the form that actually appears in goals.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `50c15386ede79af5` Keep theorem statements usable after simplification When a theorem is intended to be used after `simp` or `dsimp`, shape its arguments and conclusion so it matches the form that a…

## 58fb8088663e43a0bf — Keep organizational PRs incremental and focused Treat file organization as part of API design and change it deliberately in small, reviewable steps.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `7fd2ae66bb115962` Keep organizational PRs incremental and focused Treat file organization as part of API design and change it deliberately in small, reviewable steps. Prefer focused PRs over large…

## 53adff9e5243b3969f — Keep changed code lint-clean New or modified code should pass the relevant linters.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `241446c9d2984ae3` Keep changed code lint-clean New or modified code should pass the relevant linters. Do not leave avoidable warnings behind. code_style NEW both

## e2c801a189d281a99a — Keep automation targeted and readable Use automation only after the goal has been put into a clean, stable shape.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `9032316acedb42f5` Keep automation targeted and readable Use automation only after the goal has been put into a clean, stable shape. Do not use `aesop`, `simp`, or similar tactics as glorified `intr…

## f0a14abeb5a75c2034 — Keep PRs small, focused, and conceptually split Do not combine unrelated cleanups, refactors, and new lemmas in one PR.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `44d4a26a91678ccd` Keep PRs small, focused, and conceptually split Do not combine unrelated cleanups, refactors, and new lemmas in one PR. Split large changes into small conceptual units so they are…

## 02c7809fd1a1f6ecd4 — Inspect and control generated `@[simps]` lemmas Check generated lemmas with `simps?` or `simps!?`, restrict to useful projections, and avoid generating noisy or unhelpful lemmas.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `79e9fe6c73d720ea` Inspect and control generated `@[simps]` lemmas Check generated lemmas with `simps?` or `simps!?`, restrict to useful projections, and avoid generating noisy or unhelpful lemmas.…

## 069376bb45006b941d — Dsimp only for Definitional Cleanup Signals Intent Using dsimp only makes intent clear when merely tidying definitional equality.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `17bed1dd083cd25a` dsimp only for Definitional Cleanup Signals Intent Using dsimp only makes intent clear when merely tidying definitional equality. Reference (PR 10057, kbuzzard):

## 96ee4a5ff15183b467 — Dot Notation Breaks with Structure Changes; Use dsimp only Workaround When dot notation on projections (e.g., Function.update) stops working after structure changes, dsimp only before the problematic tactic can restore it.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f21819c3a48eab05` dot Notation Breaks with Structure Changes; Use dsimp only Workaround When dot notation on projections (e.g., Function.update) stops working after structure changes, dsimp only be…

## 384dc2d689e95739cc — Do not overinterpret internal `simp` or discrimination-tree debug output When debugging `simp`, do not treat implementation-specific discrimination-tree keys or `no_index` artifacts as semantically meaningful.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `1fa0350c43139400` Do not overinterpret internal `simp` or discrimination-tree debug output When debugging `simp`, do not treat implementation-specific discrimination-tree keys or `no_index` artifac…

## 25d7dbc47ecbc26b32 — Do not merge specialized changes without qualified review Avoid merging code in specialized mathematical or architectural areas unless someone knowledgeable can validate both correctness and API design.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `4ae98d4668019ca8` Do not merge specialized changes without qualified review Avoid merging code in specialized mathematical or architectural areas unless someone knowledgeable can validate both corr…

## 907ea064f0cb4c9491 — Do Not Unfold Instance Declarations in Tactic Proofs Let typeclass synthesis handle instance resolution.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `5732be613379c539` Do Not Unfold Instance Declarations in Tactic Proofs Let typeclass synthesis handle instance resolution. Avoid unfolding or destructing instance declarations (e.g., instHSMul, ins…

## 77f1836176d0351c02 — Design checkers, linters, and environment extensions to be incremental Process only newly introduced or changed declarations when possible rather than rescanning the entire environment on every run.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ab593d8ad71092a5` Design checkers, linters, and environment extensions to be incremental Process only newly introduced or changed declarations when possible rather than rescanning the entire enviro…

## 675444ba5bb9fc1d11 — Classical simp only [...] When Classical Reasoning Is Needed in simp When a simp call requires classical decidability, use classical simp only [...] at the start of the proof rather than open Classical in at the statement level.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1911b82c8178d536` classical simp only [...] When Classical Reasoning Is Needed in simp When a simp call requires classical decidability, use classical simp only [...] at the start of the proof rath…

## 61b7447ab54a85ada8 — Before review, remove accidental whitespace churn, editor noise, stale experiments, and other unintentional edits.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `3af66d5695f428a5` Before review, remove accidental whitespace churn, editor noise, stale experiments, and other unintentional edits. Review Scope And Change Hygiene

## 756c1eb8bfa6c91ed0 — Avoid syntactic tautology lemmas Do not add lemmas whose two sides are definitionally the same or that merely restate syntax after unfolding or coercion simplification.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `34d4c94197b99658` Avoid syntactic tautology lemmas Do not add lemmas whose two sides are definitionally the same or that merely restate syntax after unfolding or coercion simplification. Remove suc…

## 11b265b5e443f8c37b — Avoid rw Inside Type Context Using rw in Type contexts is unreliable because it tries to rewrite equalities at all universe levels simultaneously.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `21ad6851db66a742` Avoid rw Inside Type Context Using rw in Type contexts is unreliable because it tries to rewrite equalities at all universe levels simultaneously. Use type-specific lemmas instead…

## 27bdc5182b464d6eae — Avoid rfl on Complex Coercion Goals; Use dsimp Instead When a rfl proof times out on coercion-heavy goals (e.g., structure projections, CoeSort), switch to dsimp.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `cabbb1a7bc124aea` Avoid rfl on Complex Coercion Goals; Use dsimp Instead When a rfl proof times out on coercion-heavy goals (e.g., structure projections, CoeSort), switch to dsimp. Do: by dsimp or…

## 2529c46cc5539170fa — Avoid Spawning Goals from Rewrite Prefer rewrites that do not create new unsolved goals.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b7cc32f58b39963d` Avoid Spawning Goals from Rewrite Prefer rewrites that don't create new unsolved goals. If a rewrite requires a missing hypothesis, restructure rather than spawn goals. Do: rw [←…

## 2a50845bab07dd2e13 — Avoid Locking Proofs to Raw ring_nf Output When ring_nf generates large normalized expressions, avoid committing that raw shape as the long-term proof script if a smaller explicit rewrite captures intent.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `218fe1479131d3df` Avoid Locking Proofs to Raw ring_nf Output When ring_nf generates large normalized expressions, avoid committing that raw shape as the long-term proof script if a smaller explicit…

## 987a0dbc09866f56d6 — Automation-facing declarations should minimize incidental parameters, casts, transports, and hidden elaboration burdens.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `241ea41669618b43` Automation-facing declarations should minimize incidental parameters, casts, transports, and hidden elaboration burdens. Simplification, Rewriting, And Automation

## 9f7cf2c71b9f3b10ee — Automation should discharge routine work, not supply the semantic content of the argument.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `34065112c7d07076` Automation should discharge routine work, not supply the semantic content of the argument. Simplification, Rewriting, And Automation

## b2e489f518f5b694d1 — Add small reusable simp lemmas instead of repeating local rewrites If many proofs need the same tiny rewrite, add the corresponding simp lemma near the definition rather than repeatedly introducing local helper facts.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b8c50c2d301f6651` Add small reusable simp lemmas instead of repeating local rewrites If many proofs need the same tiny rewrite, add the corresponding simp lemma near the definition rather than repe…

## fb305528b6741f4e68 — Add explicit types or arguments when elaboration is fragile If coercions, dependent types, or inference make a proof hard to read or unstable, add type annotations, named arguments, or explicit application grouping.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e7299863a0697516` Add explicit types or arguments when elaboration is fragile If coercions, dependent types, or inference make a proof hard to read or unstable, add type annotations, named argument…

## df5b11700489bc6110 — Add characteristic lemmas for new definitions and operations When introducing a new `def`, also provide the key lemmas that characterize or compute it, such as `_iff`, `_def`, `_apply`, or `@[simp]` lemmas.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `eb0ec7d163ef4526` Add characteristic lemmas for new definitions and operations When introducing a new `def`, also provide the key lemmas that characterize or compute it, such as `_iff`, `_def`, `_a…

## 33999c0846bd7f64a4 — Use @[mkiff] for Inductive Predicate Lemma Generation When an inductive predicate has associated lemmas needed in iff form, the @[mkiff] attribute can generate them automatically.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ef559a84d18f97fc` Use @[mkiff] for Inductive Predicate Lemma Generation When an inductive predicate has associated lemmas needed in iff form, the @[mkiff] attribute can generate them automatically.…
  - `1c9c8c67df2a2f52` @[mkiff] Generates iff Variants for Inductive Predicates Automatically When an inductive predicate needs iff-form lemmas (forward and backward directions), @[mkiff] can generate t…

## e9eb29242cd9f0e9a4 — Use tracing and inspection tools for debugging, not final code When debugging tactics or inference, use tracing options, simp traces, definitional-equality traces, profiler output, or `show_term` rather than guessing.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d6fcc96fe0ba0f2e` Use tracing and inspection tools for debugging, not final code When debugging tactics or inference, use tracing options, simp traces, definitional-equality traces, profiler output…

## 28428743b6b66902ad — SinglePass := true in simp_rw for Lean 4.3124 Compatibility Post-lean4#3124, simp_rw can infinite-loop.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `129524496c494f2e` singlePass := true in simp_rw for Lean 4.3124 Compatibility Post-lean4#3124, simp_rw can infinite-loop. Use simp_rw (config := {singlePass := true}) to fix. Reference (PR 9500):

## 31640fc66db3ea0a07 — Simpa vs simp Efficiency: Use simpa When Closing When a simp lemma can close the goal efficiently, use simpa for clarity.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3530c738ef8dc4b6` simpa vs simp Efficiency: Use simpa When Closing When a simp lemma can close the goal efficiently, use simpa for clarity. Do: simpa [mul_comm, add_assoc] — cleaner than simp [mul_…

## 5f13e53d4dedd79859 — Require a Concrete Use Case Before Copying Defeq-Adjacent Convenience Lemmas When a new lemma is only a short rewrite chain away from existing API through defeq-adjacent constructs, add it only if it removes real downstream friction.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6802d23a3d68cd62` Require a Concrete Use Case Before Copying Defeq-Adjacent Convenience Lemmas When a new lemma is only a short rewrite chain away from existing API through defeq-adjacent construct…

## 5e35cd1b29bb2494a2 — Custom Simp Sets for Extensibility If a tactic is rewrite-based, implement it as a custom simp set (registerSimpAttr) so it can be extended to other quantifiers.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8826ebfcad8c4f6e` Custom Simp Sets for Extensibility If a tactic is rewrite-based, implement it as a custom simp set (registerSimpAttr) so it can be extended to other quantifiers.

