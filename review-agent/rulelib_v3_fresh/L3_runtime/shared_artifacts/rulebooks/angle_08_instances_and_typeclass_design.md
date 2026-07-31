# Angle 08 Rulebook — Instances And Typeclass Design

Frozen output from `l2_consolidator_v2`.

## faf0cc1a348f1ada55 — Declare something as an `instance` only if typeclass search should use it Use `instance` only for results intended to be found automatically by inference.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `3c36655047172384` Declare something as an `instance` only if typeclass search should use it Use `instance` only for results intended to be found automatically by inference. If a result is not meant…
  - `6cb0545dd08a76b8` Use the `Fact` pattern when a proposition must be supplied as an instance If typeclass inference needs a proposition as an instance, wrap it in `Fact p` rather than inventing a cu…
  - `0e1672b3bc5ff295` Use explicit type ascriptions or `inferInstanceAs` to guide inference When elaboration or typeclass search is ambiguous, add a type annotation, named arguments, or `inferInstanceA…

## a7c3df263ef109ebdf — Prefer concrete bundled morphism types in APIs In theorem statements and definitions, use concrete morphism types such as `MonoidHom`, `RingHom`, `LinearMap`, or `ContinuousLinearMap` rather than `...HomClass` unless the extra abstraction…

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `deaa6e0fff07edac` Prefer concrete bundled morphism types in APIs In theorem statements and definitions, use concrete morphism types such as `MonoidHom`, `RingHom`, `LinearMap`, or `ContinuousLinear…
  - `3b1e146760db91b0` Prefer `Finite` to `Fintype` unless enumeration is required Use `[Finite α]` when only finiteness is needed mathematically, and require `[Fintype α]` only when the statement or de…
  - `00b5782bab38e180` State results at the natural bundled morphism level Use the morphism type that carries the relevant structure: for example `AlgHom` rather than `RingHom` when algebra structure ma…

## 73de3384d8b32545aa — Usually leave instances unnamed, but name them if they must be referenced In general, let Lean use instances structurally rather than by generated names.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `c4ebcf21cf97b7ad` Usually leave instances unnamed, but name them if they must be referenced In general, let Lean use instances structurally rather than by generated names. Give an instance an expli…
  - `780f4de5d3135745` Leave Instances Unnamed Unless Name Lookup Requires It Unnamed instances are the default style. Do: Keep instances anonymous unless another declaration must reference the instance…

## 61fd5070e652d2ed8b — Use `@[norm_cast]` only for genuine cast-normalization lemmas Add `@[norm_cast]` only to lemmas that normalize casts, with an explicit coercion on the left-hand side.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `5e2079c718a9238b` Use `@[norm_cast]` only for genuine cast-normalization lemmas Add `@[norm_cast]` only to lemmas that normalize casts, with an explicit coercion on the left-hand side. Prefer the `…
  - `0fb3756f903505ae` norm_cast Lemmas Require Explicit Coercion on RHS norm_cast lemma statements must have the explicit coercion appear on the right-hand side. The lemma moves the explicit coercion f…

## 216de3fd0be255ede9 — Expose Coupled Meta Features Through One Entrypoint Module When helper typeclasses and deriving machinery must be imported together for correctness, provide a single user-facing module.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1dee665aed31801c` Expose Coupled Meta Features Through One Entrypoint Module When helper typeclasses and deriving machinery must be imported together for correctness, provide a single user-facing m…
  - `937d106f8dce24a8` Prefer Explicit Subtype Coercion Lambdas in API Statements When writing user-facing statements over subtype coercions, prefer explicit lambda coercions. Do: Write (fun x : s => (x…

## dde71cecaddd2ae31a — Place instances in the earliest natural module Define typeclass instances in the earliest reasonable file where all required definitions are available and where the instance conceptually belongs.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `844dd6525060c888` Place instances in the earliest natural module Define typeclass instances in the earliest reasonable file where all required definitions are available and where the instance conce…

## 1152e7791b63e18dc4 — Parenthesize only when helpful Remove unnecessary parentheses around simple expressions, but add them whenever precedence or parsing could be unclear, especially with custom notation, coercions, arrows, or unary operators.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `9598a33e9a21b536` Parenthesize only when helpful Remove unnecessary parentheses around simple expressions, but add them whenever precedence or parsing could be unclear, especially with custom notat…

## d5a5fdb989006f31cf — Incremental Algebra Structure Instances Over Monolithic Ones When adding multiple algebra structure instances to a new type, prefer registering intermediate structures like NonUnitalNonAssocSemiring, NonUnitalSemiring, etc.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8f372c871e40f8c1` Incremental Algebra Structure Instances Over Monolithic Ones When adding multiple algebra structure instances to a new type, prefer registering intermediate structures like NonUni…

## 48f5a31dde6cc2872f — Coercion Instances Must Avoid Inference Loops Coercions are high-risk for global inference behavior and macro elaboration.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `184523fb674021e2` Coercion Instances Must Avoid Inference Loops Coercions are high-risk for global inference behavior and macro elaboration. Do: Prefer stricter coercion patterns that keep inferenc…

## ae54e5b148f6addd99 — Avoid Redundant Concrete Cast Instances Concrete cast instances should follow one canonical path per type.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: `c563807a04cd554f25`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1fdd8e388262f0b5` Avoid Redundant Concrete Cast Instances Concrete cast instances should follow one canonical path per type. Do: Reuse the existing cast-class pipeline and keep only the required ca…

## 2566c394b48efd2af6 — Avoid Ad Hoc Instance Priority Tweaks Instance priorities must be justified by reproducible resolution behavior.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `14a29ab069e71a08` Avoid Ad Hoc Instance Priority Tweaks Instance priorities must be justified by reproducible resolution behavior. Do: Remove temporary priority overrides once the resolution issue…

## 5c2edb50285e89ef39 — Use `letI`/`haveI` only for actual local instances Introduce local instances with `letI` or `haveI` only when typeclass inference should use them.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 12
- Conflicts: none
- Rationale: Merged 12 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `79e253aa356d485f` Use `letI`/`haveI` only for actual local instances Introduce local instances with `letI` or `haveI` only when typeclass inference should use them. For ordinary auxiliary facts or…
  - `c6b59de249ea98f8` Prefer direct shortcut instances over long inference chains If typeclass search repeatedly reaches a target through a long chain of intermediate instances, add a direct canonical…
  - `461f24bf573a78f7` Keep proof-only assumptions local If `DecidableEq`, `DecidablePred`, `Classical`, `Nontrivial`, `Fact p`, or similar assumptions are needed only inside the proof, introduce them l…

## d24e596afbd158417b — Use standard typeclass formulations for common properties Prefer canonical Mathlib classes and predicates over ad hoc hypotheses.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `475b59b4f7ee533d` Use standard typeclass formulations for common properties Prefer canonical Mathlib classes and predicates over ad hoc hypotheses. Examples: use `[NeZero n]` instead of `h : n ≠ 0`…
  - `dda4b1349f10cc23` Prefer standard bundled assumptions when they already exist Use the canonical Mathlib class that packages the intended structure instead of ad hoc combinations of hypotheses. For…
  - `2f3f879496cebafa` Prefer standard coercions and conversion lemmas over ad hoc conversions Use existing coercions, `to...` maps, and bridge lemmas rather than inventing local conversion functions. I…

## 9e6874e1a917ace1e2 — Avoid pattern matching on typeclass instances Do not destructure instances directly in proofs or definitions.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `3ccdb94a12468b12` Resolve Instance Diamonds Before Merging Instance diamonds (conflicting typeclass instances for the same type) should be resolved before a PR is merged, not left as known issues.…
- Negative examples:
  - `ecff4f57e938f123` Avoid pattern matching on typeclass instances Do not destructure instances directly in proofs or definitions. Use typeclass inference, explicit arguments, projections, or lemmas a…
  - `cff9908ba074076b` Reuse existing typeclass instances via inference Do not manually construct or redeclare instances that typeclass search can already find. Use `inferInstance` or `inferInstanceAs`,…
  - `a0fa5db1bbc8e0dd` Avoid asserting equality of typeclass instances Do not prove equalities between instances unless absolutely necessary. Prove the mathematical property you need instead. proof_styl…

## 3649dc6cd75b1bc674 — Use the weakest sufficient assumptions: state lemmas, definitions, and instances with the minimal hypotheses and weakest typeclass requirements actually needed.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `4156b143a36e2639` Use the weakest sufficient typeclass assumptions State lemmas, definitions, and instances with the minimal algebraic, order, topological, or categorical assumptions actually used.…
- Negative examples:
  - `92e92e0fe0b781c1` Use the weakest sufficient hypotheses Do not require stronger typeclasses or assumptions than necessary. Match theorem statements to the weakest standard hypotheses under which th…
  - `397420474754921b` Remove redundant assumptions implied by stronger ones Do not list typeclass assumptions already implied by others in context. For example, omit `[Nontrivial R]` if `[IsDomain R]`…
  - `48d692c99d47500e` Keep binder and universe order consistent When related declarations repeat binders, preserve the established order of variables, universes, and typeclass assumptions. Avoid arbitr…

## 34f767843dbf14e469 — Use `@[simp]`, `@[simps]`, and simp-normal forms deliberately Add simp lemmas for obvious computational behavior, projections, coercions, constructor identities, and `_apply` lemmas.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `7e2fbd62472fcc16` Use `@[simp]`, `@[simps]`, and simp-normal forms deliberately Add simp lemmas for obvious computational behavior, projections, coercions, constructor identities, and `_apply` lemm…
  - `b0065248f6e76bcf` Mark genuinely useful canonical lemmas with `@[simp]` Add `@[simp]` to canonical evaluation, coercion, projection, constructor, and membership lemmas that users should rewrite wit…
  - `62e05a50ff30aa97` Add foundational API for new definitions and structures A new definition should usually come with the expected characterization lemmas, `ext` or `ext_iff`, coercion and `*_apply`…

## a705d209bb54a60168 — In instance declarations, prefer `letI` over `haveI` for short-cut auxiliary instances (e.g. proposition-style instances such as `SMulCommClass`) to speed up instance synthesis and avoid heartbeat timeouts.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `457cc8d030bfb8da` Add letI Short-Cut Instances to Speed Up Instance Synthesis Adding letI : SMulCommClass ... declarations before instance declarations makes TC search nearly instantaneous instead…
  - `93486e807ca57e8a` TC Search Can Timeout Even When Instances Are Findable Typeclass search can heartbeat-timeout on instances that "should" be findable. This is a real Lean 4 issue, not a proof bug.…
  - `77f5d4461ffbb5d6` haveI in Proof Bodies Is Usually a Performance Signal haveI in a proof body (not at instance declaration level) signals that a typeclass instance is being synthesized. This can ca…
- Negative examples:
  - `f452537db1c3acd8` letI vs haveI for Instance Declarations Use letI for short-cut prop instances in instance declarations to avoid heartbeat timeouts. Use haveI when the instance is needed as a loca…
  - `978a0c1dbe2ad9a1` haveI vs letI for Instance Declarations Use letI for short-cut prop instances in instance declarations to avoid heartbeat timeouts. Use haveI when the instance is needed as a hypo…

## 7f8b8ad46928185aa8 — Set explicit priorities for overlapping instances When an instance may overlap with others, assign an explicit priority so more specific instances are tried before generic fallback ones.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `8f91672b688b3583` Set explicit priorities for overlapping instances When an instance may overlap with others, assign an explicit priority so more specific instances are tried before generic fallbac…
  - `c3a251f84dabe774` Pair Dual Well-Founded Instances Do: Add both WellFoundedLT and WellFoundedGT instances for new constructions, and derive one from the other through order duality when possible. D…
  - `774ee6f97497a945` Explicit Instance Construction with by infer_instance When constructing an instance that follows from other instances, prefer the explicit by infer_instance form rather than relyi…

## 8fe32128d99b856506 — Prefer `FunLike`/`DFunLike` and `SetLike` interfaces For function-like structures, provide the standard `FunLike` or `DFunLike` interface; for set-like subobjects, provide `SetLike`.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `0b599008760a64f5` Prefer `FunLike`/`DFunLike` and `SetLike` interfaces For function-like structures, provide the standard `FunLike` or `DFunLike` interface; for set-like subobjects, provide `SetLik…
  - `53c311b2434d22bd` Prefer standard coercions and `FunLike` infrastructure for wrapper types If a wrapper naturally acts like a function or underlying object, provide the expected coercions and `FunL…
  - `7bd2bf00585010c3` Use `FunLike` coercions as the canonical form For morphism-like structures, use the standard `FunLike`/`CoeFun` machinery so elaborated terms have stable heads and existing simp l…

## a6983e51312c4d9696 — Choose `abbrev`, `def`, and one-field `structure` intentionally Use `abbrev` for transparent aliases that should inherit reducibility and existing instances.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `ed090723770cbdac` Choose `abbrev`, `def`, and one-field `structure` intentionally Use `abbrev` for transparent aliases that should inherit reducibility and existing instances. Use a one-field `stru…
  - `4a70c752b94ebf7f` Use `def`, `lemma`, `theorem`, `abbrev`, and `instance` appropriately Use `def` for data, `lemma`/`theorem` for propositions, and `instance` for typeclass instances rather than `@…
  - `4df7c0479045d5a0` Choose bundled structures, predicates, and wrappers intentionally Use a `Prop` predicate for a mere property, and use a `structure` when you need stored data, named fields, coerci…

## ef1cdf947685aff749 — Reuse surrounding binders, but keep declaration signatures explicit Do not redeclare parameters or typeclass assumptions already in scope, and factor shared binders into a local `variable` block or `section` when several nearby declaration…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `cc741871d1c76e2f` Order binders in standard Mathlib order List type parameters first, then typeclass assumptions, then term arguments, then hypotheses. Keep dependent arguments after the data they…
- Negative examples:
  - `45d00ad9e0beac92` Reuse surrounding binders, but keep declaration signatures explicit Do not redeclare parameters or typeclass assumptions already in scope, and factor shared binders into a local `…
  - `e3d7c7c9e737d965` Scope `variable` declarations and assumptions tightly Do not overuse broad section-wide `variable` blocks. Introduce shared parameters and stronger typeclass assumptions only wher…

## 18b3d1ee930edb5449 — Be careful with `@[simp]` lemmas and rewrites that force extra instance search Do not add or rely on simp rewrites that require synthesizing substantial typeclass evidence on each rewrite attempt.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `9af99f3e41026e14` Be careful with `@[simp]` lemmas and rewrites that force extra instance search Do not add or rely on simp rewrites that require synthesizing substantial typeclass evidence on each…
  - `f10b916f5018d934` Avoid `@[simp]` lemmas with hard side conditions Do not mark lemmas `[simp]` if they require hypotheses that `simp` usually cannot infer or discharge cheaply. Prefer formulations…
  - `a26d82b81da19553` Do Not Tag @[simp] on Lemmas That Reduce to a Typeclass If a lemma would rewrite a goal TO a typeclass (e.g., PreconnectedSpace α), do not tag it @[simp]. Do: Leave such lemmas un…

## 9d081e7a36f6cd2a4c — Avoid unnecessary decidability assumptions Do not add `[DecidableEq α]`, `[DecidablePred p]`, or `[Decidable p]` unless the statement or definition genuinely depends on computable decidability.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `53d08ac071c78995` Avoid unnecessary decidability assumptions Do not add `[DecidableEq α]`, `[DecidablePred p]`, or `[Decidable p]` unless the statement or definition genuinely depends on computable…
  - `91e05c85a9b6af61` Avoid unnecessary coercions in theorem statements Keep theorem statements at the natural abstraction level. Do not coerce morphisms, subobjects, or bundled structures to concrete…
  - `6d4c7f1bcd2a1014` Use standard coercion notation and avoid unnecessary coercions When an explicit coercion is needed, write `↑x` or `⇑f`, not raw coercion constants. Omit explicit coercions when Le…

## d4c6d832ab9ad60d6b — Use standard coercion classes and keep coercions canonical Define coercions through the appropriate coercion classes such as `Coe`, `CoeSort`, and `CoeFun`, and ensure the coercion really has the advertised type.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c286dccb48c2515e` Use standard coercion classes and keep coercions canonical Define coercions through the appropriate coercion classes such as `Coe`, `CoeSort`, and `CoeFun`, and ensure the coercio…
  - `5f618b521ab75497` Use `class` for canonical inferable structure and `structure` for explicit data If data is meant to be passed explicitly rather than synthesized by typeclass search, define it as…

## 52dde17c8a0e06040e — Use constructor-shaped instance definitions when defeq matters Prefer `instance ...

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `2990e9c43b2529ab` Use constructor-shaped instance definitions when defeq matters Prefer `instance ... where` or direct structure literals, explicitly assigning parent fields when necessary to prese…
  - `279c0811425b1eb9` := by Over by exact in Structure Instances Lean 4 mathlib style prefers := by with subgoals for structure instance definitions over by exact with a single proof expression. Use: o…

## 5c5dbd60034d4b4d6c — Use automation and transport mechanisms for parallel APIs Prefer `@[to_additive]`, `OrderDual`, standard coercion lemmas, and other transport infrastructure over manually duplicating proofs.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `8846172c522a50f1` Use automation and transport mechanisms for parallel APIs Prefer `@[to_additive]`, `OrderDual`, standard coercion lemmas, and other transport infrastructure over manually duplicat…
- Negative examples:
  - `a959457b52a094e5` Prefer Fin.castAdd and Fin.natAdd Over Coercion Chains Do: Use explicit Fin transport combinators such as Fin.castAdd and Fin.natAdd for index arithmetic. Don't: Depend on implici…

## a7a6fb326db3874314 — Use `where` blocks and named fields for structures and instances Prefer `where` syntax and named fields over anonymous constructors or positional structure syntax, especially for multi-field structures.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `0726a74511b906eb` Use `where` blocks and named fields for structures and instances Prefer `where` syntax and named fields over anonymous constructors or positional structure syntax, especially for…
  - `c296390b07c15f09` Lean 4 by Block Style: No Curly Braces for Single-Line by Blocks Lean 4 convention prefers fun _ _ ↦ by aesop (arrow syntax, no braces) over { fun _ _ => by aesop } (curly braces,…

## e9791880eddfb823d3 — Use `inferInstanceAs` for definitionally inherited instances When an instance for a derived object is definitionally the same as an existing one, define it via `inferInstanceAs` rather than naming a deep implementation detail.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `d4de7eaa21b0fb0a` Use `inferInstanceAs` for definitionally inherited instances When an instance for a derived object is definitionally the same as an existing one, define it via `inferInstanceAs` r…
  - `7cb7c9152659bf3e` Fill Cast Fields Explicitly in Composite Instances Composite instances should not rely on inherited default cast implementations. Do: Define natCast and intCast fields explicitly,…

## 7fb4449abf55bb0b5c — Use `extends` only when parameters align cleanly Use bundled inheritance when the subclass naturally extends a superclass on the same parameters.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `364384c7da70f43c` Universe Variable Alignment for Typeclass Parameters When a class has parameterized structure, universe parameters should align with existing universe variables (u₂ not arbitrary…
- Negative examples:
  - `e56e3f40d171b805` Use `extends` only when parameters align cleanly Use bundled inheritance when the subclass naturally extends a superclass on the same parameters. If parameters do not line up well…

## 009d171de540840451 — Use `Fact` sparingly and usually locally Avoid global `Fact` instances unless they are extremely safe and canonical.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `8d54433dc74d00cf` Use `Fact` sparingly and usually locally Avoid global `Fact` instances unless they are extremely safe and canonical. Prefer explicit hypotheses, or introduce `haveI : Fact p := ⟨h…
  - `2729a2109e922bb0` Keep global instances narrow, canonical, and fast Avoid broad, variable-headed, or expensive global instances that match too many goals. An instance should either apply quickly or…

## e0f1081348527b8330 — Prop-valued hom → prefer [Mono/Epi]

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a35e558c79d84312` Prop-valued hom → prefer [Mono/Epi]
  - `0df8bfccc124334b` Type-valued hom → prefer [Mono/Epi]

## dbd4a7304f9da7023b — Private Instances Can Block External Use Private instances in theorem type signatures prevent downstream files from using those theorems.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ee8055e876c380d6` Private Instances Can Block External Use Private instances in theorem type signatures prevent downstream files from using those theorems. Do: Make instances non-private or documen…
  - `55d6b359c70ae33c` Generalize Early When Late Refactors Are Non-Drop-In If a new API family will need typeclass-backed and wrapper-type-backed variants, do the generalization before downstream files…

## 6b99961985f74513f7 — Prefer existing standard wrappers Use standard wrappers such as `Subtype`, `Opposite`, `Lex`, `WithOne`, and similar constructions when they fit the intended meaning.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d9bb056cf06808af` Use the standard hierarchy’s intended classes Prefer existing Mathlib hierarchy nodes such as `SMulCommClass`, `IsScalarTower`, `ContinuousSMul`, `CovariantClass`, and `Contravari…
- Negative examples:
  - `854150a919ee2214` Prefer existing standard wrappers Use standard wrappers such as `Subtype`, `Opposite`, `Lex`, `WithOne`, and similar constructions when they fit the intended meaning. Do not inven…

## b156f2cbb55799ab78 — Prefer `let` for data and `have` for propositions Use `let` for non-`Prop` local definitions and `have` for local facts.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `1012d875dbeb15ed` Prefer `let` for data and `have` for propositions Use `let` for non-`Prop` local definitions and `have` for local facts. Use `letI` or `haveI` only when introducing local instance…
  - `8159dd8cdfe618a6` Use `let` for data, `have` for propositions, and `letI`/`haveI` for instances Keep the distinction between data, facts, and instances clear. Use `let` for values, `have` for propo…

## e1585f4326ac473871 — Prefer Hom-Class Instances Over Ad Hoc Coercion Patches Use the canonical morphism class surface for bundled order and algebraic homs.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5f040179316536ed` Prefer Hom-Class Instances Over Ad Hoc Coercion Patches Use the canonical morphism class surface for bundled order and algebraic homs. Do: Add or reuse canonical ...HomClass insta…
  - `740e985abb5dbaee` Add Category-Hom FunLike Instances in Owning Basic Files Morphisms in concrete algebraic categories should expose the same coercion interfaces across files. Do: Define FunLike ins…

## cdcf6065891f0af216 — Prefer Canonical Coercions Over toFun Workarounds When coercion elaboration becomes fragile, fix the coercion path instead of adding projection-heavy workarounds.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c2727119f0580d75` Prefer Canonical Coercions Over toFun Workarounds When coercion elaboration becomes fragile, fix the coercion path instead of adding projection-heavy workarounds. Do: Add or repai…
  - `ba7ae4f568f47ae3` Prefer Readable Type-Ascription Coercions Over FunLike.coe User-facing theorem statements should prioritize readable coercion forms when elaboration allows. Do: Use type ascriptio…

## aaf705d11b8f893fae — PosMulMono / PosMulStrictMono over OrderedCommSemiring Prefer PosMulMono (weaker typeclass) over OrderedCommSemiring for positivity-based monotonicity.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2efb6223019b7b4a` PosMulMono / PosMulStrictMono over OrderedCommSemiring Prefer PosMulMono (weaker typeclass) over OrderedCommSemiring for positivity-based monotonicity. Reference (PR 10481):
  - `8da023c93b9b5ee1` Core Principles Minimize hypotheses — delete unnecessary ones; prefer weaker typeclasses. Prefer typeclass over explicit hypothesis when both suffice. When generalizing:必须有明确数学动机；…

## 4d00546a0754e8a18c — Order arguments for ergonomics and compatibility Match the argument order of the canonical existing API.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a907ef7ed6c49f97` Order arguments for ergonomics and compatibility Match the argument order of the canonical existing API. Usually this means implicit and typeclass parameters first, then the main…
  - `b55d2e7a669e335c` Order typeclass arguments to reflect dependencies and help search List foundational classes before structures that depend on them, and compatibility classes after the structures t…

## 3623aa75c0e62aed90 — Make inferable parameters implicit, but keep ambiguous structure parameters explicit Make parameters implicit when Lean can reliably recover them from later arguments or instance search.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b29509c06629f8c8` Make inferable parameters implicit, but keep ambiguous structure parameters explicit Make parameters implicit when Lean can reliably recover them from later arguments or instance…
  - `499005ef103ac69a` Use typeclass arguments only for assumptions meant to be inferred Write a hypothesis as `[P]` only if instance search is expected to supply it. If a parameter or proposition is no…

## 63e7c66d72ad9224ad — Keep theorem APIs and instance APIs separate Do not make ordinary theorems into instances or use instances as disguised lemmas.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `a7bcd6c8f3d709ab` New Typeclass Proposals Need Concrete Downstream Payoff When proposing a new hierarchy node or class, include at least one concrete theorem or API simplification that is blocked w…
- Negative examples:
  - `26086ebca208a8d3` Keep theorem APIs and instance APIs separate Do not make ordinary theorems into instances or use instances as disguised lemmas. If a fact is useful both as a theorem and for infer…

## 3693be4068e8732fa4 — Keep parent fields disjoint in `extends` When a structure extends multiple parents, ensure the parents do not share fields.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `1847b0c1c3432bd0` Keep parent fields disjoint in `extends` When a structure extends multiple parents, ensure the parents do not share fields. Shared fields create diamonds and usually destroy defin…
  - `e383b59ec433af3a` Remove Redundant Structure Fields in Instances When a structure instance inherits fields from parent structures, do not repeat fields that are already determined by the parent ins…

## b24863fde851bd7a6b — Introduce new typeclasses only when inference is genuinely useful Do not turn every reusable property into a class.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `4c9b16a277a47f2e` Make property classes `Prop`-valued mixins If a class expresses a reusable law or property rather than data, define it as `: Prop`, typically with an `Is...` name or as a small mi…
- Negative examples:
  - `2ac8a87e269c1c75` Introduce new typeclasses only when inference is genuinely useful Do not turn every reusable property into a class. Use a `class` only when there is a canonical instance and autom…

## 4b0189bbfa336ade3a — Instances When providing terms of structures or instances of classes, the where syntax should be used to avoid the need for enclosing braces, as in: If there is already an instance instBot, then one can write

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_official_style.
- Negative examples:
  - `545a6d5b59fb576f` Instances When providing terms of structures or instances of classes, the where syntax should be used to avoid the need for enclosing braces, as in: If there is already an instanc…
  - `7b87d503d5c127ca` Avoid duplicate, overlapping, or looping instances Before adding an instance, check whether `inferInstance` already finds one or whether a more general existing instance subsumes…

## 775e88ee9c861b22f5 — Explicit Instance Names for Key Typeclass Instances When an instance is structurally important (e.g., a CoeSort instance for a canonical type), give it an explicit name like instCoeSortTopCatType rather than leaving it anonymous.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6d6df1aea88d4698` Explicit Instance Names for Key Typeclass Instances When an instance is structurally important (e.g., a CoeSort instance for a canonical type), give it an explicit name like instC…
  - `5fb990425d689f77` Instance Naming: Anonymous Instances Need Explicit Names Anonymous instances should be given explicit names like Type.instThing or Namespace.instThingStructure. Do: instance Eucli…

## 0134c60bebe6fb0c69 — Document omitted instances and non-obvious typeclass behavior If a natural instance is intentionally omitted to avoid loops, diamonds, or poor inference, explain why.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `631df27f0da82f85` Document instances and coercions by their mathematical meaning For instances and coercions, explain the intended mathematical relationship between the source and target structures…
- Negative examples:
  - `cb02ce18d04755a8` Document omitted instances and non-obvious typeclass behavior If a natural instance is intentionally omitted to avoid loops, diamonds, or poor inference, explain why. Also comment…

## e8f872f7487ae14fa1 — Current Standard: Class Style Class style (MonoidHomClass) is the current default.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `71614c1aa48d802a` Current Standard: Class Style Class style (MonoidHomClass) is the current default. Reviewers will not ask you to change from class style to explicit style in an existing PR withou…
  - `b90c211d6a1cc5ae` Tradeoffs | Class Style | Explicit Style | |-------------|----------------| | Less verbose | More transparent | | Harder error messages | Easier error messages | | Type class infe…

## db05580a7473f0b554 — Avoid repeated expensive elaboration or inference in tactic code Do not repeatedly elaborate the same syntax or synthesize the same instances inside loops.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `8982950951d58803` When Making a New Structure a Class, Verify Inference Will Actually Work Before marking a structure as a @[class], confirm that Lean will be able to synthesize instances in practi…
- Negative examples:
  - `619d8580c72c8142` Avoid repeated expensive elaboration or inference in tactic code Do not repeatedly elaborate the same syntax or synthesize the same instances inside loops. Cache results and provi…

## c05b0bd2512ea78609 — Avoid overlapping coercions to functions Do not define multiple competing coercions from the same structure to function types.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `f05c86e0db49c53e` Avoid overlapping coercions to functions Do not define multiple competing coercions from the same structure to function types. Route function coercions through the canonical `FunL…
  - `db62e58e9cfd40b0` Avoid coercions that obscure meaning or create ambiguity Do not add coercions when there are multiple plausible interpretations or when the coercion hides important structure. In…

## 500f8c670a49523aab — Avoid expensive coercions, wrapper projections, and non-definitional structure reuse When a stronger structure is not definitionally an extension of the weaker one, do not rely on automatic coercions, unpack/repack projections, or rebuildi…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `de4a27d97091a3fe` Avoid expensive coercions, wrapper projections, and non-definitional structure reuse When a stronger structure is not definitionally an extension of the weaker one, do not rely on…
  - `ead1f4bc64decc07` Do Not Add Redundant Weaker Instances If a stronger instance already implies the target structure, reuse it instead of adding a duplicate instance declaration. Do: Derive from exi…

## 7aa836339e1dbdde2b — Avoid `let` bindings inside `instance` definitions Inside an `instance`, avoid local `let` bindings that complicate unfolding and search.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `1853177bc7824326` Avoid `let` bindings inside `instance` definitions Inside an `instance`, avoid local `let` bindings that complicate unfolding and search. If helper terms are needed, move them out…
  - `cb1cce71120023b1` Cache typeclass synthesis outside hot paths Do not repeatedly call `synthInstance` or trigger equivalent instance search inside tight loops, recursive numeral code, tactic inner l…

## d62040894fba2c892d — Avoid Convenience Instances with No Search Value Prefer explicit definitions plus inferInstance when typeclass search already finds the needed structure.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f980f3864e457619` let vs letI When the Type Is Already Determined When a type is already determined by existing information (not needed for typeclass search), both let and letI work. Prefer let for…
- Negative examples:
  - `f46d4af1e7267c39` Avoid Convenience Instances with No Search Value Do: Prefer explicit definitions plus inferInstance when typeclass search already finds the needed structure. Don't: Add new global…

## 7efd0f3869afc96b26 — AddMonoid (Additive α) instances: remove zero := 0, add := (· + ·) when parent supplies them

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ae0d72347d06e301` AddMonoid (Additive α) instances: remove zero := 0, add := (· + ·) when parent supplies them
  - `56aa6092363c0b38` Group αˣ instances: remove one := 1 when parent supplies it

## 705e5b9d901a022cd2 — Add regression examples for delicate instance behavior When changing or adding instances to fix inference, coherence, or definitional-equality issues, include a small `example`, `#synth`, or similar test showing that the intended instance…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `19f3bced02d47aaf` Add regression examples for delicate instance behavior When changing or adding instances to fix inference, coherence, or definitional-equality issues, include a small `example`, `…
  - `5dc052d453a72803` Preserve definitional equality in instance design Design inheritance and derived instances so there is a single canonical path to each structure, and important inherited fields re…

## c563807a04cd554f25 — Add CoeFun Instances Only When FunLike Is Insufficient Coercion behavior should remain on the canonical FunLike path unless a concrete failure requires more.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: `ae54e5b148f6addd99`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4b11fe6657cd7782` Add CoeFun Instances Only When FunLike Is Insufficient Coercion behavior should remain on the canonical FunLike path unless a concrete failure requires more. Do: Keep FunLike coer…
  - `1ed345e0406ef3ad` FunLike over CoeFun for new typeclass design. IsCobounded over IsBounded — only for BoundedFilter API. SFinite over SigmaFinite — for measure theory API. NullMeasurableSet over Me…

## d349895819ee4992a7 — Zero_pow (Fact.out...).ne_zero over pos For zero_pow on ℕ-to-ℤ coercions, prefer ne_zero over pos — cleaner and more direct.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fce364521e10e951` zero_pow (Fact.out...).ne_zero over pos For zero_pow on ℕ-to-ℤ coercions, prefer ne_zero over pos — cleaner and more direct. Reference (PR 9611):

## 15173eaaeac0eadeaa — When to Change Style A style change requires formal adoption, not just a reviewer's preference.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `3f482f1486776cd1` When to Change Style A style change requires formal adoption, not just a reviewer's preference. Do not introduce style changes in non-design PRs.

## ff64caf3897c062ab8 — Use `to_additive` carefully and define multiplicative versions first When using `@[to_additive]`, define the multiplicative declaration first and ensure helper declarations, parent classes, and coercion-related names translate correctly.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e255956a7af465db` Use `to_additive` carefully and define multiplicative versions first When using `@[to_additive]`, define the multiplicative declaration first and ensure helper declarations, paren…

## 5cd45623c1d4fe803c — Use `deriving` for straightforward standard instances When a new type can derive standard classes such as `Repr`, `DecidableEq`, `Zero`, or `One`, prefer `deriving` over manual boilerplate, provided the derived instances are the intended o…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `8c66219d3327ac7f` Use `deriving` for straightforward standard instances When a new type can derive standard classes such as `Repr`, `DecidableEq`, `Zero`, or `One`, prefer `deriving` over manual bo…

## ab88c5f1a21ef417bf — Use `coe_...` for coercion lemmas, and name casts with the local cast vocabulary Name coercion lemmas with `coe_...` only when the coercion itself is the point; use `val` instead when the API is really about `Subtype.val`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ad7d2aed6037aa01` Use `coe_...` for coercion lemmas, and name casts with the local cast vocabulary Name coercion lemmas with `coe_...` only when the coercion itself is the point; use `val` instead…

## 31cce5e962c4377c5a — Use IsLeftCancelMul Structure + [Mul] Over LeftCancelSemigroup in Lean 4 When writing Lean 4 instances involving left-cancellative multiplication, prefer the IsLeftCancelMul structure with a [Mul G] hypothesis over the older LeftCancelSemi…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `24a9e8f2f1d2cf93` Use IsLeftCancelMul Structure + [Mul] Over LeftCancelSemigroup in Lean 4 When writing Lean 4 instances involving left-cancellative multiplication, prefer the IsLeftCancelMul struc…

## 6f73c68ac3b3a5e803 — Use Explicit Core Operators When Notation Picks the Wrong Instance When overloaded notation resolves to an unintended instance path, call the intended core operator explicitly.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `98fa345aae414cd7` Use Explicit Core Operators When Notation Picks the Wrong Instance When overloaded notation resolves to an unintended instance path, call the intended core operator explicitly. Do…

## 58bc68464587394351 — Use CanLift Instance for Clean Bundled-from-Unbundled Construction When defining a coercion or lifting from an unbundled predicate (e.g., Summable from a countably-supported function) to a bundled structure, prefer a CanLift instance over…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2d778c7ab83416b3` Use CanLift Instance for Clean Bundled-from-Unbundled Construction When defining a coercion or lifting from an unbundled predicate (e.g., Summable from a countably-supported funct…

## 4c251234f2c4fe09eb — Upstream Shared Compatibility Instances and Remove Local Duplicates Compatibility instances that belong to Std or core should be upstreamed and then cleaned locally.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e5da78f55a4bb0fb` Upstream Shared Compatibility Instances and Remove Local Duplicates Compatibility instances that belong to Std or core should be upstreamed and then cleaned locally.

## e0d7e042b8d07bafe5 — TC Loops from @[instance]: Use letI When Needed When adding @[instance] creates a typeclass resolution loop, it may still be necessary to add the instance explicitly — test whether the loop is actually harmful or resolves correctly.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `42c3db89731dc7a2` TC Loops from @[instance]: Use letI When Needed When adding @[instance] creates a typeclass resolution loop, it may still be necessary to add the instance explicitly — test whethe…

## 1740bb55eb524a62e2 — Show Term from for Explicit Type Casting in Term Mode When elaborating a term that needs an explicit cast, use show ...

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c21a0913d2cac5a2` show Term from for Explicit Type Casting in Term Mode When elaborating a term that needs an explicit cast, use show ... from .... Do: show ℂ → ℝ from (fun x ↦ ℝ) z — explicit cast…

## f3f3989f5868512c47 — Remove Redundant TC Fields When Lean Can Infer When a structure wraps another and exposes fields like toInv, toMonoid (or similar) solely for TC inference, consider removing them — Lean can synthesize the TC via inferInstance during struct…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f2230afcb8b054d0` Remove Redundant TC Fields When Lean Can Infer When a structure wraps another and exposes fields like toInv, toMonoid (or similar) solely for TC inference, consider removing them…

## 9dae95d6e998bc6439 — Remove Ad Hoc Cast Instances that Compete with Canonical Paths Cast-instance cleanup should eliminate parallel coercion routes.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9382b17cb4484b7c` Remove Ad Hoc Cast Instances that Compete with Canonical Paths Cast-instance cleanup should eliminate parallel coercion routes. Do: Remove extra cast instances such as ad hoc NatC…

## 05f9191ce7e5e98cf5 — Register companion instances expected by the hierarchy When defining a new structure or action that should interact with standard automation, also provide the expected companion instances or lemmas.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a0ed41d744cc97e9` Register companion instances expected by the hierarchy When defining a new structure or action that should interact with standard automation, also provide the expected companion i…

## 13a6677598f50350b5 — Put Related Instances Near Each Other in the Library When adding a new instance, place it near the most closely related existing instance, not in a random location.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `088f1d6f53db8381` Put Related Instances Near Each Other in the Library When adding a new instance, place it near the most closely related existing instance, not in a random location. Do: Put Infini…

## 46f7862d87146c56e9 — PullbackIsoPullback Explicit Isomorphism Pattern When a structure has both explicit construction and abstract limit, add explicit isomorphism lemmas between them.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `25b33bdc8654c096` pullbackIsoPullback Explicit Isomorphism Pattern When a structure has both explicit construction and abstract limit, add explicit isomorphism lemmas between them. Do: pullbackIsoP…

## 063b96ccfad31c37e6 — Protect Unbundled Instances Unbundled instances should use protected visibility.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `93c3c6c6432c02b3` Protect Unbundled Instances Unbundled instances should use protected visibility. Reference (PR 9747):

## abf09d31b5c0354f49 — Prefer standard transitivity registration via `Trans` Use the `Trans` typeclass rather than the legacy `@[trans]` attribute for transitivity behavior, especially for heterogeneous or nonuniform relations.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `879d529f4c78b61f` Prefer standard transitivity registration via `Trans` Use the `Trans` typeclass rather than the legacy `@[trans]` attribute for transitivity behavior, especially for heterogeneous…

## 9b4f6d17b63518813a — Prefer specialized lemmas and implementations over generic abstractions when performance matters Use specialized APIs and lemmas for the concrete type or property at hand instead of routing through more general machinery that introduces ex…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `87886aeb81df2f17` Prefer specialized lemmas and implementations over generic abstractions when performance matters Use specialized APIs and lemmas for the concrete type or property at hand instead…

## 154cf63a59e053efbc — Prefer `Type*`/`Sort*` by default; follow local universe conventions in sensitive areas Use implicit universe polymorphism with `Type*` or `Sort*` in ordinary declarations.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9e45d00f0a5a07cd` Prefer `Type*`/`Sort*` by default; follow local universe conventions in sensitive areas Use implicit universe polymorphism with `Type*` or `Sort*` in ordinary declarations. Add ex…

## 0d7035efcc322e475c — Prefer `Nonempty` over `Inhabited` for mere existence Use `Nonempty α` when only existence matters.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `87e6dc9e05a45561` Prefer `Nonempty` over `Inhabited` for mere existence Use `Nonempty α` when only existence matters. Assume or define `Inhabited α` only when a distinguished default element is gen…

## 423644e3b2101f40ba — Prefer `AEMeasurable` when full measurability is unnecessary If a theorem only needs almost-everywhere measurability, state it with `AEMeasurable` rather than `Measurable`.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `92881c81b8501e4d` Prefer `AEMeasurable` when full measurability is unnecessary If a theorem only needs almost-everywhere measurability, state it with `AEMeasurable` rather than `Measurable`. Do not…

## e222c7d9ca45229236 — Prefer Small Constraints over UnivLE When Shrinking Types For "shrink this type and transfer structure" APIs, prefer Small.{v} α assumptions when they are sufficient.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `13ca43b3d0614127` Prefer Small Constraints over UnivLE When Shrinking Types For "shrink this type and transfer structure" APIs, prefer Small.{v} α assumptions when they are sufficient. Do: Use Smal…

## 65e5f2d1292ee80d53 — Prefer Local Deinstancing Before Heartbeat Increases Typeclass timeouts should be solved by reducing conflicting search space before raising resource limits.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `61f8eaec866fc990` Prefer Local Deinstancing Before Heartbeat Increases Typeclass timeouts should be solved by reducing conflicting search space before raising resource limits. Do: Disable or sectio…

## 4a339d44913735803c — Prefer Existing Closure-Class APIs Over New Ad Hoc Subtype Instances When an API already has a closure class expressing membership stability (for example scalar actions preserving a subtype), reuse that class instead of adding bespoke subt…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `03be5c488c0c0649` Prefer Existing Closure-Class APIs Over New Ad Hoc Subtype Instances When an API already has a closure class expressing membership stability (for example scalar actions preserving…

## 7ab0a161181cd79e4d — Place Typeclass Variables Before variable Declarations in Sections When a section mixes typeclass variables and regular variables, put the typeclass declarations first.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `3f46bb2adeab167b` Place Typeclass Variables Before variable Declarations in Sections When a section mixes typeclass variables and regular variables, put the typeclass declarations first. Do: Don't:…

## 0116c8be0b3f49bc7e — Place Foundational Instances Near the Owning Type Keep core instances close to the defining type to reduce API drift and discovery friction.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c267eb7486078591` Place Foundational Instances Near the Owning Type Keep core instances close to the defining type to reduce API drift and discovery friction. Do: Place manually-added foundational…

## e31bf0ccbd41149894 — Omit names for typeclass binders unless needed Write `[Ring R]`, not `[hR : Ring R]`, unless the instance name is used in the proof.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `97d78c1c7f376cda` Omit names for typeclass binders unless needed Write `[Ring R]`, not `[hR : Ring R]`, unless the instance name is used in the proof. This keeps signatures shorter and clearer. cod…

## 2424523a56695dfcbd — Non-Obvious Abstractions Need Concrete Motivation in the PR Body PRs introducing new abstractions (typeclasses, hierarchy nodes, framework layers) should state the concrete downstream problem they solve.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `93615bf291a76945` Non-Obvious Abstractions Need Concrete Motivation in the PR Body PRs introducing new abstractions (typeclasses, hierarchy nodes, framework layers) should state the concrete downst…

## c73f58ad69c1b99b88 — Module.compHom: remove smul := SMul.comp.smul f when SMul is inherited

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4ddaf92adca5c893` Module.compHom: remove smul := SMul.comp.smul f when SMul is inherited

## 2805b9b1e534cc852e — Mirror Derive-Handler Shape for Manual ConcreteCategory Instances When deriving fails for ConcreteCategory, use the same shape as derive-handler output.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0cf70068744d7e89` Mirror Derive-Handler Shape for Manual ConcreteCategory Instances When deriving fails for ConcreteCategory, use the same shape as derive-handler output. Do: Write manual instances…

## 27edb7c49361a5874d — Make Parameters Explicit When Needed for Type Class Resolution In statements involving typeclass-dependent parameters (especially n : ℕ used in Dirichlet character contexts), make those parameters explicit in the theorem statement when the…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `14cfd339d758cbde` Make Parameters Explicit When Needed for Type Class Resolution In statements involving typeclass-dependent parameters (especially n : ℕ used in Dirichlet character contexts), make…

## d828df86b997c5ffea — Make Decidable Relation Instances Maximally General Relation decider instances should assume only what the relation needs.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `406d05c59ec6b447` Make Decidable Relation Instances Maximally General Relation decider instances should assume only what the relation needs. Do: Parameterize relation-decider instances by component…

## cf152807e89442cad6 — LinearOrderedSemiring Over Weaker Assumptions When Generalizing When generalizing a lemma about ENNReal or non-negative reals, LinearOrderedSemiring may be more general than LinearOrderedField or other assumptions — use the weakest suffici…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1d702364eba36521` LinearOrderedSemiring Over Weaker Assumptions When Generalizing When generalizing a lemma about ENNReal or non-negative reals, LinearOrderedSemiring may be more general than Linea…

## 548780173149b25980 — Keep numeral support canonical and total Use `OfNat` only when numerals have a total, canonical interpretation on the type.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `edaefc760993cca7` Keep numeral support canonical and total Use `OfNat` only when numerals have a total, canonical interpretation on the type. Do not define numeral instances for types that interpre…

## 389280ea4d12ce63b3 — Keep core classes minimal and avoid redundant fields Do not add ad hoc, duplicate, or derivable fields to foundational classes.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `4e60701aaf8248ae` Keep core classes minimal and avoid redundant fields Do not add ad hoc, duplicate, or derivable fields to foundational classes. Every extra field becomes a permanent burden for al…

## 33bf71486586319dc3 — Keep a Single Canonical Hom Coercion Path Hom-like APIs should coerce through one canonical symbol.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `25bbd39768c753ca` Keep a Single Canonical Hom Coercion Path Hom-like APIs should coerce through one canonical symbol. Do: Route coercions through FunLike.coe and keep canonical coercion projections…

## 21652a821886567660 — Keep `Classical` and `noncomputable` as local as possible Use `classical` or `open Classical` only in the smallest scope that needs it, and mark only the smallest appropriate definition or instance as `noncomputable`.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b42f378af7568dbc` Keep `Classical` and `noncomputable` as local as possible Use `classical` or `open Classical` only in the smallest scope that needs it, and mark only the smallest appropriate defi…

## 1653eccb71e5940232 — Keep Long Instance Names Aligned with Assumption Wording For generated long names, reviewers expect assumption tokens to match binder wording exactly.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d720c160f3a02a53` Keep Long Instance Names Aligned with Assumption Wording For generated long names, reviewers expect assumption tokens to match binder wording exactly. Do: keep names like ...ofPse…

## 957c63f034758f136a — Handle measurable-space assumptions carefully In measure-theoretic APIs, do not force a global `[MeasureSpace α]` when an explicit measure `μ` and a measurable-space structure suffice.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `f7a9eb991e0a6271` Handle measurable-space assumptions carefully In measure-theoretic APIs, do not force a global `[MeasureSpace α]` when an explicit measure `μ` and a measurable-space structure suf…

## ed000b88145d6897bb — Give every new public definition a usable API immediately Do not add a bare public definition.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `9f3d7ce087c5dfed` Give every new public definition a usable API immediately Do not add a bare public definition. Also provide the obvious supporting lemmas and instances: `_apply`/evaluation lemmas…

## d841d20fa86126ec50 — Extend only minimal compatible superclasses When defining a class with `extends`, include only the weakest superclasses whose operations and axioms genuinely match your structure.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9e0bebebca815e2b` Extend only minimal compatible superclasses When defining a class with `extends`, include only the weakest superclasses whose operations and axioms genuinely match your structure.…

## bc18f4a9a5f8316628 — Ensure instance parameters are genuinely inferable Do not introduce instance arguments whose applicability depends on unresolved metavariables or ambiguous inputs.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `983734d94371f2b7` Ensure instance parameters are genuinely inferable Do not introduce instance arguments whose applicability depends on unresolved metavariables or ambiguous inputs. Use `outParam`…

## a200448e6c0adbf036 — Do not use `Fact` to make typeclass search prove arbitrary logic Use `Fact` only for simple isolated assumptions that naturally behave like data carried by typeclass search.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `47d5fd4916abe495` Do not use `Fact` to make typeclass search prove arbitrary logic Use `Fact` only for simple isolated assumptions that naturally behave like data carried by typeclass search. Do no…

## 744fd76c425c700fd9 — Do Not Make Structure Projections into CoeSort Structure projections are not automatically CoeSort instances.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `96752ec45afb7386` Do Not Make Structure Projections into CoeSort Structure projections are not automatically CoeSort instances. Do not add CoeSort instances for structure field projections without…

## 9263c9cfaf2dd3dc32 — Define foundational operations before higher-level structure Introduce basic operations such as `Zero`, `Add`, `Mul`, or `SMul` before defining structures like `Ring`, `Module`, or similar classes that depend on them.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `7fcabb8d9c5c0574` Define foundational operations before higher-level structure Introduce basic operations such as `Zero`, `Add`, `Mul`, or `SMul` before defining structures like `Ring`, `Module`, o…

## 896303bd617c9a9631 — Configure simps projections after coercion setup For custom structures, register the intended projections with `initialize_simps_projections` after the relevant `FunLike`/`CoeFun` instance is in place, so generated lemmas use the right nam…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `4f73afe3ca51c80a` Configure simps projections after coercion setup For custom structures, register the intended projections with `initialize_simps_projections` after the relevant `FunLike`/`CoeFun`…

## 9b4f7cecaac8c8f32b — Classical + DecidableEq Explicitly Rather Than Classical Alone When classical pulls in unwanted instances, pass explicit typeclass arguments or use classical!.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6c3cf33178a1dd6b` Classical + DecidableEq Explicitly Rather Than Classical Alone When classical pulls in unwanted instances, pass explicit typeclass arguments or use classical!.

## 36a1f4363b53d88f6e — Choose the Correct Coercion Class Pick coercion classes by side-condition fit, not by convenience.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b02a306adea36626` Choose the Correct Coercion Class Pick coercion classes by side-condition fit, not by convenience. Do: Use CoeTC when neither CoeHead nor CoeTail side conditions apply. Don't: For…

## fbd23b1a5a0cf0cdf4 — Cache expensive intermediate results instead of recomputing them If a nontrivial expression, proof, or computed object is used more than once, bind it with `let`, `have`, or a `match h : ...

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `6868df7ed8cdf345` Cache expensive intermediate results instead of recomputing them If a nontrivial expression, proof, or computed object is used more than once, bind it with `let`, `have`, or a `ma…

## 37fbff8d03dc2ff3c2 — Base-Class Instances Use to* Naming, Not inst* For typeclass instances that are base classes of a bundled type (like StarOrderedRing K for a field K), prefer to* naming over inst* naming, because inst* is auto-generated convention and to*…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b1f2d19e4a8ece11` Base-Class Instances Use to* Naming, Not inst* For typeclass instances that are base classes of a bundled type (like StarOrderedRing K for a field K), prefer to* naming over inst*…

## f7e8355970bcade3d5 — Avoid Blanket Typeclass Matrices Do not add broad instance coverage for all type combinations (e.g., HDiv * * * for all numeric types).

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `be52e5c8f493acf5` Avoid Blanket Typeclass Matrices Do not add broad instance coverage for all type combinations (e.g., HDiv * * * for all numeric types).

## c972c518497a33fc0b — Attribute [instance] for Explicit Instance Declarations When declaring instances, use the explicit attribute [instance] annotation rather than relying on implicit inference.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `79118c416c128926` attribute [instance] for Explicit Instance Declarations When declaring instances, use the explicit attribute [instance] annotation rather than relying on implicit inference. Do: a…

## ca8f3548515d15434e — When Explicit Style Is Acceptable Explicit style can be proposed when it significantly improves readability or error message clarity for a specific case — but requires justification.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `edd47262f246aa10` When Explicit Style Is Acceptable Explicit style can be proposed when it significantly improves readability or error message clarity for a specific case — but requires justificati…

## 12e0518f7aae9077e9 — Use noncomputable to Stop Excess Compilation When a definition would cause compilation time issues due to its interaction with the typeclass elaborator, mark it noncomputable with a comment linking to the upstream issue.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4b66572e9bcb6b8a` Use noncomputable to Stop Excess Compilation When a definition would cause compilation time issues due to its interaction with the typeclass elaborator, mark it noncomputable with…

## c89b05404de9d45533 — Split Infrastructure Instances (e.g., ᵐᵃᵗʳⁱˣ) from Semantic Changes When a PR adds both semantic changes and new infrastructure instances (e.g., matrix homomorphism instances), consider splitting the infrastructure into its own PR for focu…

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e0b303a16edcbadd` Split Infrastructure Instances (e.g., ᵐᵃᵗʳⁱˣ) from Semantic Changes When a PR adds both semantic changes and new infrastructure instances (e.g., matrix homomorphism instances), co…

## 1ecde2d875df19d058 — Scope noncanonical or context-dependent instances narrowly If an instance is noncanonical, expensive, or only useful in one context, make it `local`, `scoped`, or attach it to a wrapper type rather than declaring it globally.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `87b9b773cfb728da` Scope noncanonical or context-dependent instances narrowly If an instance is noncanonical, expensive, or only useful in one context, make it `local`, `scoped`, or attach it to a w…

## 368e4eed8c9b6fa789 — Reuse canonical instances with `inferInstance` and projections When an instance already exists, use `inferInstance`, `inferInstanceAs`, or parent projections instead of manually rebuilding it from fields.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `037336837679b89d` Reuse canonical instances with `inferInstance` and projections When an instance already exists, use `inferInstance`, `inferInstanceAs`, or parent projections instead of manually r…

## f09ac822f8e63c68aa — Register canonical derived instances once, upstream If a structure or property is routinely derivable from another, add the general canonical instance in the appropriate foundational file rather than duplicating ad hoc local instances down…

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `295f232dd72c5797` Register canonical derived instances once, upstream If a structure or property is routinely derivable from another, add the general canonical instance in the appropriate foundatio…

## ea47b4826c083fc83f — Generalize Map Lemmas to Interface Typeclasses Generalize reusable map lemmas to interface classes such as SemilinearMapClass when many call sites otherwise require representational coercion rewrites.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `68ceef480d5351f8` Generalize Map Lemmas to Interface Typeclasses Do: Generalize reusable map lemmas to interface classes such as SemilinearMapClass when many call sites otherwise require representa…

## 3b5069eaa36085e095 — DecidableEq Cannot Be Assumed Constructively; Explicit When Needed DecidableEq cannot be assumed constructively in many settings.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `006de9a00bab194f` DecidableEq Cannot Be Assumed Constructively; Explicit When Needed DecidableEq cannot be assumed constructively in many settings. When a definition requires decidable equality on…

## 4b6c57b1f0f4ef31e6 — CanLift Takes a Prop as Third Argument The canLift typeclass takes a Prop as its third argument (the pred), not a Sort.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `ccb3eb9a3299be31` canLift Takes a Prop as Third Argument The canLift typeclass takes a Prop as its third argument (the pred), not a Sort. Do: Use canLift α γ p : Sort _ where p : γ → Prop Don't: Us…

## 6ec63e19e2cabec2d4 — AssertInstancesCommute for Non-Canonical Norms When defining non-canonical norm instances, use assertInstancesCommute to verify instance coherence.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1ae741c2de256774` assertInstancesCommute for Non-Canonical Norms When defining non-canonical norm instances, use assertInstancesCommute to verify instance coherence. Reference (PR 10276, eric-wiese…

