# Angle 04 Rulebook — Statement Shape And Generality

Frozen output from `l2_consolidator_v2`.

## 95ab03e49076dcff5b — State results under the weakest assumptions actually used Use the minimal typeclasses and hypotheses required by the proof.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 9
- Conflicts: none
- Rationale: Merged 9 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `187cc311626aef77` State results under the weakest assumptions actually used Use the minimal typeclasses and hypotheses required by the proof. Prefer `Semiring` over `Ring`, `Preorder` over `LinearO…
  - `c0c399ea8cf6a926` State results in canonical form under the weakest natural assumptions Use the library’s standard formulation and the weakest typeclass assumptions that actually suffice. Put a lem…
  - `7cc6a62bf64d6ed9` Prefer the right abstraction level, not a stronger or more concrete one State results for the simplest abstraction that captures the proof. Prefer `LinearMap` over `LinearEquiv` i…
- Negative examples:
  - `d93a5a8079d53491` Prefer IsUnit for Invertibility-Only Arguments Do: State lemmas with IsUnit c when only invertibility of c is required by the proof. Don't: Require stronger ambient classes or ext…

## fae12e036ee5d1b224 — Prefer one central general lemma over many special cases When several statements are all consequences of a more natural general theorem, prove the central result and derive the special cases from it.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `eb082ab5a3195a57` Prefer one central general lemma over many special cases When several statements are all consequences of a more natural general theorem, prove the central result and derive the sp…
  - `0c39f18da769747f` Prefer the strongest general lemma as the simp lemma When several versions of a result exist, put `[simp]` or related automation attributes on the most general useful version rath…
  - `c61964a40822a74e` Prove results at the right categorical level, then specialize If a result is genuinely categorical, prove it in the general categorical setting and derive concrete corollaries aft…

## 92b638c794fe707c59 — Binders Use a space after binders.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_official_style, mathlib_taste.
- Positive examples:
  - `c8435bbb3bd5ecd7` Binders Use a space after binders. Also, the binder type should generally be written explicitly, even if Lean doesn't need this information.
  - `5caa188ba8baec70` Write explicit binder types Prefer binders like `{R : Type*}` over bare `{R}`. Explicit binder types make signatures easier to read and review. code_style COVERED both
  - `30c70139d80978ba` Order binders idiomatically Put type parameters and main objects first, then auxiliary data and hypotheses. Match the order users naturally encounter in expressions and the order…
- Negative examples:
  - `8337f76f1792395d` Avoid `rename_i`; name binders directly Treat `rename_i` as a code smell. Name variables explicitly in binders, `intro` patterns, `match`, `induction`, or `next =>` clauses instea…

## 0d5e798564427bdbcc — Use `exists_...` for existential statements If the main content of the theorem is an existential claim, especially one beginning with `∃`, prefer an `exists_...` name.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `55bc768bff65f49b` Use `exists_...` for existential statements If the main content of the theorem is an existential claim, especially one beginning with `∃`, prefer an `exists_...` name. ```lean the…
  - `28b1a9484f465c83` Include the main operation or construction in the name If a statement is fundamentally about `map`, `comp`, `preimage`, `smul`, `pow`, `derivWithin`, or a similar operation, that…
  - `4c3a3a53afac9ce4` Make the name accurately match the statement A declaration name must reflect the actual direction, hypotheses, operations, and conclusion of the theorem. If the statement changes,…
- Negative examples:
  - `6c1a4ccd2e77c70f` Match theorem names to their actual mathematical content Ensure the statement has the intended strength and the name accurately describes what it proves. Do not give a theorem a n…

## 8320c9d1d903a8926d — Use `generalizing` or specialized induction principles when needed If the induction hypothesis must apply to extra variables, use `generalizing` rather than revert/reintroduce boilerplate.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `569078230c897faa` Use `generalizing` or specialized induction principles when needed If the induction hypothesis must apply to extra variables, use `generalizing` rather than revert/reintroduce boi…
  - `5e62833e02d39581` Prefer `cases` over `induction` when no induction hypothesis is needed If you only need constructor splitting and no recursive hypothesis, use `cases`, not `induction`. tactic_usa…
  - `0711080c2d18e136` Prefer dedicated quotient, closure, or domain-specific induction principles For quotients, closures, or other generated predicates, use the dedicated induction or elimination prin…

## d7e1952be42a71eb52 — Avoid unnecessary `@` applications and underscore-heavy argument lists Let Lean infer implicit arguments when it can.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `7687cf53982cc222` Avoid unnecessary `@` applications and underscore-heavy argument lists Let Lean infer implicit arguments when it can. If you must specify them, prefer named arguments over `@foo _…
  - `145ecb964070ba27` Avoid unnecessary or fragmented sections Do not create a `section` for a single declaration or merely to save a little typing. Merge adjacent sections with the same context, and u…
  - `74e094edd576d196` Keep imports, parsing, and dependency footprint tidy Avoid unnecessary imports and dependency growth, especially in foundational files. When porting or refactoring, preserve the i…

## b1d423c4610e039320 — Prefer pure return types for metaprogramming helpers when effects are unnecessary If a helper only computes data, return `Option`, `Except`, or another pure type rather than `MetaM` or `IO` unless effects are genuinely required.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `32ca89f68ed20508` Prefer pure return types for metaprogramming helpers when effects are unnecessary If a helper only computes data, return `Option`, `Except`, or another pure type rather than `Meta…
  - `854454c3537a0b3f` Prefer Simpler Hypotheses Over More Specific Ones When a choice must be made between [DecidablePred ...] and simpler [DecidableEq M] [Nontrivial M] [NoZeroDivisors M], prefer the…

## 2902bea9b16ea7b0f1 — Keep Non-Strict Generalizations as Additional Lemmas If a proposed generalization changes assumptions in a non-comparable way, keep both lemmas.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8597662a3e6228a9` Keep Non-Strict Generalizations as Additional Lemmas If a proposed generalization changes assumptions in a non-comparable way, keep both lemmas. Do: Add generalized variants along…
  - `a135186c5cf1b027` Add Both On and Non-On Variants Upfront When adding a definition or lemma about a property on a set (e.g., IsLocalDiffeomorph), add both the plain and On variants at the same time…

## cb5422076aa46fb48f — Give top-level `def`s explicit return types Do not rely on inference for the result type of a top-level definition.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `f462fefcbbb3ec5b` Statement Style Always give explicit types for all arguments and return types.
- Negative examples:
  - `278c850f8b36da7a` Give top-level `def`s explicit return types Do not rely on inference for the result type of a top-level definition. Write the return type in the header. ```lean def foo (x : α) :…

## 9828fd3560c3b925a9 — For Modules over Rings, Default to AddCommGroup When scalar assumptions already include a ring (for example ZMod n-modules), theorem surfaces should normally use additive-group assumptions.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d864c43f77a337cd` For Modules over Rings, Default to AddCommGroup When scalar assumptions already include a ring (for example ZMod n-modules), theorem surfaces should normally use additive-group as…
  - `fb37e544da9b3e22` Group/Ring → [AddCommGroup]

## 168c3f7c745f0c56c4 — Verify That SMulCommClass Is Actually Constructible Before Generalizing When generalizing from a commutative scalar action to SMulCommClass, the generalization is only valid if the SMulCommClass instance can actually be constructed.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `482b17ea92869182` Verify That SMulCommClass Is Actually Constructible Before Generalizing When generalizing from a commutative scalar action to SMulCommClass, the generalization is only valid if th…

## bb410dc9f014304a0d — Use Infimum to Reduce Unnecessary Measurability Hypotheses When a definition requires m ≤ mΩ to hold, consider redefining the definition to use m ⊓ mΩ instead, eliminating the need for the user to establish m ≤ mΩ.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c0708537d2804407` Use Infimum to Reduce Unnecessary Measurability Hypotheses When a definition requires m ≤ mΩ to hold, consider redefining the definition to use m ⊓ mΩ instead, eliminating the nee…

## e323d04633572968eb — Structuring definitions and theorems All declarations (e.g., def, lemma, theorem, class, structure, inductive, instance, etc.) and commands (e.g., variable, open, section, namespace, notation, etc.) are considered top-level and these words…

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `3204cca4ff329109` Structuring definitions and theorems All declarations (e.g., def, lemma, theorem, class, structure, inductive, instance, etc.) and commands (e.g., variable, open, section, namespa…

## b9039851c96a43eaf4 — Package related data and coherence assumptions together If several arguments are always used together and must satisfy compatibility conditions, bundle them into a structure rather than repeating a long list of loosely related assumptions…

- Severity: `must`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `198f1246cc082e76` Package related data and coherence assumptions together If several arguments are always used together and must satisfy compatibility conditions, bundle them into a structure rathe…

## 3d764c0f719203167d — Finishing Tactics Must Not Leak Goals Closing tactic APIs must behave as true finishers.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c82cdf03f9908b37` Finishing Tactics Must Not Leak Goals Closing tactic APIs must behave as true finishers. Do: Implement finishers as MetaM Unit and run them through finishing wrappers that report…

## 9ccccd2bd74276c9fa — Reuse existing definitions and keep one canonical abstraction Before adding a new definition, check whether Mathlib already has the concept.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `7d6f3066b1259408` Reuse existing definitions and keep one canonical abstraction Before adding a new definition, check whether Mathlib already has the concept. Prefer expressing specialized construc…
  - `df46a47d451e62ba` Reuse existing canonical names Before adding a declaration, check whether Mathlib already has the same concept or statement under an established name. Reuse that name instead of c…
  - `49b1482884cb3c2e` Reuse existing induction and recursion principles Before writing custom recursion or induction, check for a library principle tailored to the type, such as `Fin.induction`, `Fin.c…

## f1bd2ff80237a1349b — Order declarations by dependency and strength Place foundational lemmas before results that use them, and weaker-assumption sections before stronger-assumption sections.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `0c0b403f0f13605c` Order declarations by dependency and strength Place foundational lemmas before results that use them, and weaker-assumption sections before stronger-assumption sections. For examp…
  - `55cc48d37c37f16d` Put declarations in the most general appropriate namespace and file If a result is not specific to the current specialized context, place it in the more general namespace or earli…
  - `e0320ac702f07498` Split `iff` directions when they need different hypotheses If one direction of an equivalence needs weaker assumptions than the other, prove separate directional lemmas at their n…

## a6dad77f22ff5fa6f9 — Implicit Parameters Use {param : Type} when: Type is inferrable from other parameters Parameter appears in types but not needed at call site

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_style.
- Positive examples:
  - `7b5e3ce67c8ca315` Implicit Parameters Use {param : Type} when: Type is inferrable from other parameters Parameter appears in types but not needed at call site
  - `18697ccbecab371e` Use (param : Type) when: Primary data arguments Parameter used in function body, not in types Named hypotheses/proofs Parameters in return types
  - `6ee54ac6d8d05c25` Example: See [domain-patterns.md](domain-patterns.md) for detailed implicit parameter conversion patterns.

## eb07f8363c19a56828 — Keep theorem statements semantically precise and free of proof artifacts Do not expose arbitrary choices, chosen witnesses, auxiliary points, implementation details, or intermediate constructions that arose only in the proof.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `83e3f8fa88c5b43e` Generalize Definitions: Push Complexity into Helper Definitions When a lemma requires complex intermediate constructions (e.g., piComparison), generalize the statement by taking a…
  - `90af034b580f38d0` Not acceptable: Baked-in as an implementation detail that prevents computational use.
- Negative examples:
  - `df580128dcfeb249` Keep theorem statements semantically precise and free of proof artifacts Do not expose arbitrary choices, chosen witnesses, auxiliary points, implementation details, or intermedia…
  - `ec7e48bfb2f329f4` Do not contort public statements just to get an `rfl` proof Use `rfl` when it is the natural proof, but do not expose implementation details or choose unnatural statement forms me…

## 3b3cdc156c2559970e — Keep assumptions minimal and do not expose proof-only hypotheses Remove unused variables and avoid stronger typeclass assumptions than the statement needs.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `8a4d215f64f9d7e5` Remove unused, redundant, and proof-only hypotheses Every binder should affect the statement, another binder’s type, or typeclass inference. Drop assumptions implied by others, an…
  - `c6a243e37afa4a96` Remove unused, redundant, or derivable variables and hypotheses instead of letting theorem headers fossilize old proof states. Statement Design And Generality
- Negative examples:
  - `46e7ea12c26ef216` Keep assumptions minimal and do not expose proof-only hypotheses Remove unused variables and avoid stronger typeclass assumptions than the statement needs. Do not burden users wit…
  - `f58cebdcb3214e7b` Keep theorem statements and local contexts minimal Do not introduce unnecessary variables, hypotheses, or local instances. Extra context makes elaboration, automation, and case sp…

## 533bcea9b6eb913655 — Use one canonical representation; avoid duplicate APIs Choose a canonical spelling or normal form for each concept and state the main lemmas there.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `58d6076b7796cf40` Normal Forms Settle on one standard form (normal form) for equivalent statements:
- Negative examples:
  - `d1a48ca5790ec5bb` Use one canonical representation; avoid duplicate APIs Choose a canonical spelling or normal form for each concept and state the main lemmas there. Provide translation lemmas for…
  - `f38af473a44f5253` Prefer canonical normal forms in conclusions and hypotheses so users do not need local bookkeeping to apply the theorem. Statement Design And Generality

## d9d7a4ec00bbfc1e02 — Use conventional binder names and established argument order in statements Within declarations, use standard variable names (`f g`, `x y`, `s t`, `R`, `M`, `ι`, etc.) and follow the established argument order of the surrounding API.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: `ad9c5cfacb33a2e8c1`
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3d8827c24fb25346` Use conventional binder names and established argument order in statements Within declarations, use standard variable names (`f g`, `x y`, `s t`, `R`, `M`, `ι`, etc.) and follow t…
  - `8b6f577b54acc76c` Preserve established binder order, explicitness, naming, and statement shape When generalizing or refactoring an existing theorem, keep variable names, binder order, explicitness,…
  - `47f6306103a54a18` Use conventional Mathlib names Choose standard names such as `α β`, `R`, `G`, `x y`, `s t`, `i j`, and hypothesis names like `h`, `h₁`, `h₂`. Match nearby files’ naming and argume…

## 74f2dd8a5b3a5c6dce — Use `..._of_...` for implication lemmas Reserve `of` for names read as “conclusion from hypothesis,” and put the conclusion before the hypothesis: `conclusion_of_hypothesis`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `693df10dafb91c0c` Use `..._of_...` for implication lemmas Reserve `of` for names read as “conclusion from hypothesis,” and put the conclusion before the hypothesis: `conclusion_of_hypothesis`. ```l…
  - `66a253868a3f56ae` Put parameters and hypotheses in binder form before the colon Prefer declaration headers like `lemma foo (x : α) (h : P x) : Q x := ...` rather than encoding assumptions with a le…
- Negative examples:
  - `d7fec5e3ed1d730e` Use `congr` only for congruence lemmas Reserve `congr`, `congrLeft`, and `congrRight` for lemmas about congruence or transport along equalities/equivalences. Do not use `congr` fo…

## 5128f03d3c8694467d — Prefer the most general reusable lemma when the argument is abstract If a proof only uses general structure, use or state the theorem at that level of generality.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f8242d5c40cb01d9` Prefer the most specific existing lemma when it matches the concrete goal When a structure-specific lemma already fits, use it instead of coercing to a more general setting and re…
  - `9b3284072919ba4b` Extract reusable lemmas from long instance or construction proofs If an instance or construction requires a long proof, factor out supporting lemmas instead of keeping everything…
- Negative examples:
  - `e8aecf4f4b94d25d` Prefer the most general reusable lemma when the argument is abstract If a proof only uses general structure, use or state the theorem at that level of generality. Do not specializ…

## 9fd09f012dbea48463 — Prefer local `classical` and narrowly scoped options When classical reasoning or special options are needed, introduce them locally rather than globally.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `a518917620ac7778` Prefer local `classical` and narrowly scoped options When classical reasoning or special options are needed, introduce them locally rather than globally. Use `classical`, `set_opt…
  - `145bcc65cb9426c0` Keep Proof Convenience Assumptions Out of Statement Surfaces Do: Use local classical blocks and proof-local instance synthesis when extra decidability is only needed in the proof.…
  - `d69c797ccaee5a2f` Prefer Local Classical Scope Classical reasoning should be scoped as tightly as possible. Do: Use local classical blocks or local instance declarations around the proofs that need…

## 451e77e21c5831fefc — Prefer `refine` for partial constructions and controlled subgoals Use `refine` when you want to build part of a term now and leave explicit holes for later.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `835f086b2f0232a0` Prefer `refine` for partial constructions and controlled subgoals Use `refine` when you want to build part of a term now and leave explicit holes for later. Prefer `?_` placeholde…
  - `d65efa232e4f92d6` Prefer `apply_fun` for transporting equalities through functions When you want to apply a function to both sides of an equality or equality hypothesis, use `apply_fun`. This is cl…
- Negative examples:
  - `0a539bbaba165889` Use `apply` only for backward reasoning that should create subgoals Use `apply` when the goal matches the conclusion of a lemma and you want its premises as new goals. Do not use…

## 8308659416e3202b44 — Prefer Universe-Polymorphic Declarations When Generalizing When a lemma or definition is generalizable across universes, make it universe-polymorphic rather than fixing a specific universe level.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9f0e7393b550352d` Prefer Universe-Polymorphic Declarations When Generalizing When a lemma or definition is generalizable across universes, make it universe-polymorphic rather than fixing a specific…
  - `d97b5230df3b3f0b` Question LinearOrder When PartialOrder Suffices When a lemma or definition uses LinearOrder as a hypothesis, verify that the full linear order is actually necessary. Often Partial…
  - `13b451457f41a251` Universe Polymorphism: Make Universe Parameters Explicit When Possible When a theorem or definition can be made universe-polymorphic, do so explicitly rather than leaving universe…

## eed5574470db7cadff — List the key exported declarations rather than every auxiliary lemma.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 3 source familyies: agent_b_prompt.core, mathlib_conventions, mathlib_taste.
- Positive examples:
  - `5cea9b10add3da26` Tags` when applicable. List the key exported declarations rather than every auxiliary lemma. documentation NEW both
  - `17abe7b0a0bde4f8` Make Semantically Important Binders Explicit Public declarations should keep key parameters visible in the binder list. Do: Write semantically central binders explicitly in theore…
  - `c636222ca80f0d3d` If such auxiliary chosen data still appears, making it an explicit parameter is not treated as sufficient unless the resulting declaration is clearly auxiliary rather than the int…

## 62ce89e9075a82e7b6 — For proof-oriented fixed-size data, prefer `Fin n → α` over `Vector α n` In theorem statements and proofs, `Fin n → α` is often easier to use than `Vector α n`.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `64d44c099767f641` For proof-oriented fixed-size data, prefer `Fin n → α` over `Vector α n` In theorem statements and proofs, `Fin n → α` is often easier to use than `Vector α n`. Reserve `Vector` f…
  - `701aa21c9947684e` Prefer arbitrary finite index types over hard-coded `Fin n` If a result is conceptually about a finite family, state it for a general index type `ι` with `[Finite ι]` or `[Fintype…
  - `3f8c4b53ad91ddbe` Use classical Locally Instead of Adding Proof-Only Decidability Hypotheses If decidability is only needed for proof search and not part of the theorem statement, use local classic…

## 8004c0d584a16e1875 — Follow local conventions for specialized families For specialized APIs, follow entrenched local naming rather than inventing a new pattern.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `2658e8444cc8b6a1` Follow local conventions for specialized families For specialized APIs, follow entrenched local naming rather than inventing a new pattern. Examples include `symm` placement, `suc…
  - `b24dd62d84fd6a36` Preserve metadata and deprecation behavior in generated or migrated APIs Automatically generated or migrated declarations should preserve relevant attributes, naming conventions,…
  - `66795dc179913025` Is-Prefix Convention for Predicate Classes New predicate classes should use Is-prefix naming. Reference (PR 10215, jcommelin):

## ad9c5cfacb33a2e8c1 — Do not encode local binder names into declaration names Do not build theorem names from variable letters like `n`, `p`, `α`, or `q` unless they are part of an established concept.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: `d9d7a4ec00bbfc1e02`
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `6e05641ce30e353e` Build theorem names from the statement, left to right Arrange words in theorem names to follow the left-to-right order of the main symbols and arguments in the statement. For exam…
- Negative examples:
  - `d3ba9c195e0e6b17` Do not encode local binder names into declaration names Do not build theorem names from variable letters like `n`, `p`, `α`, or `q` unless they are part of an established concept.…
  - `9c67b3011c911fa9` Do not commit placeholders or non-source artifacts Do not commit `sorry`, generated build artifacts, or environment-specific files unless they are intentionally part of the source…

## aff56fe57c0db029e8 — Break long declarations at logical boundaries Keep short declarations on one line when they remain readable.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `e6a10bc072d57a05` Break long declarations at logical boundaries Keep short declarations on one line when they remain readable. For longer ones, break after binders or before the conclusion in a way…
  - `92e4ea0bc50e6fdf` Keep Prop Assumptions in Theorem Binders, Not Shared variable Blocks Theorem-specific proposition assumptions should be written in each theorem statement so declarations remain re…
  - `80d5f5187f46e0e5` Keep Wrapped Binders Attached to Their Expression Line breaks should preserve visual grouping in long applications and theorem statements. Do: Place wrapped binders and key argume…

## 1a1020a117d932af8e — Write statements in canonical forms targeted by existing API Prefer standard formulations such as `iSup` over `sSup (Set.range f)`, `Function.Surjective` over `∀ y, ∃ x, ...`, and the correct cardinality API for the object involved.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `44b5bf0b5c13c87a` Write statements in canonical forms targeted by existing API Prefer standard formulations such as `iSup` over `sSup (Set.range f)`, `Function.Surjective` over `∀ y, ∃ x, ...`, and…
  - `0c9a16a8aae465aa` Prefer standard predicates and canonical formulations Use established Mathlib predicates and formulations such as `Set.MapsTo`, `Set.EqOn`, `Function.Surjective`, `Filter.Tendsto`…

## e5ad9d9a7b528bf61e — Use standard mathematical notation and statement forms Prefer canonical forms such as `x ∈ s`, `s ⊆ t`, `{x | P x}`, `∀ x ∈ s, ...`, `∃ x ∈ s, ...`, `S.Nonempty`, `∑ x ∈ s, ...`, and `∃!

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ba283385a81c49af` Use standard mathematical notation and statement forms Prefer canonical forms such as `x ∈ s`, `s ⊆ t`, `{x | P x}`, `∀ x ∈ s, ...`, `∃ x ∈ s, ...`, `S.Nonempty`, `∑ x ∈ s, ...`,…
  - `46084ee42d7aad72` In analysis, prefer the strongest reusable standard formulation State analytic results in the form that composes best with existing API, such as `HasDerivAt` rather than only `der…

## 8b33b3c51442fa1844 — Use proposition-level finiteness and the right cardinality notion Prefer `[Finite α]`, `s.Finite`, `Nat.card`, or `Set.ncard` when only finiteness or cardinality is needed, and obtain a `Fintype` locally only if the proof requires computat…

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `37bdb694a7247e1d` Use proposition-level finiteness and the right cardinality notion Prefer `[Finite α]`, `s.Finite`, `Nat.card`, or `Set.ncard` when only finiteness or cardinality is needed, and ob…
  - `1798cb6f02d1cc84` Prefer standard finite/cardinality/finiteness APIs Use the correct API for the object being counted: `Fintype.card` or `Nat.card` for types, `Finset.card` for finite containers, `…

## 9a3ea5e593316bf5de — Use `rcases` and `rintro` when destructuring with generalization When pattern matching while also generalizing dependent variables, prefer `rcases` and `rintro` over plain `cases` and `intro` when they produce a cleaner and more robust pro…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `1d8998fa8e7b9458` Use `rcases` and `rintro` when destructuring with generalization When pattern matching while also generalizing dependent variables, prefer `rcases` and `rintro` over plain `cases`…
  - `c2aaf3a47375e2d8` tsupport Generalization Pattern When a theorem requires behavior at a point, also provide the "obviously zero at this point" case explicitly. Reference (PR 9669):

## 90cdc2c64f4981418f — Use `_left` and `_right` systematically for side-specific variants For binary operations or side-specific statements, use `_left` and `_right` to indicate which side varies, is fixed, or is cancelled.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0ba6bfa234dadf40` Use `_left` and `_right` systematically for side-specific variants For binary operations or side-specific statements, use `_left` and `_right` to indicate which side varies, is fi…
  - `f746bdc25da348e4` Explain how variants differ When introducing `foo'`, left/right variants, specialized/generalized versions, converses, or similar nearby declarations, say explicitly how they diff…

## 1ae6eef8f13b526394 — State assumptions, caveats, and exact behavior accurately Mention non-obvious hypotheses, quantifiers, coercions, and limitations, and ensure the docstring matches the code exactly.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f76ef00d19355ff9` State assumptions, caveats, and exact behavior accurately Mention non-obvious hypotheses, quantifiers, coercions, and limitations, and ensure the docstring matches the code exactl…
  - `4eb6d0aab6412beb` Explain non-obvious parameters, fields, and return values Document parameters, indices, bundled data, structure fields, and return values when their role is not clear from the typ…

## ca46f4c8a475a8a7c2 — Prefer local or filter-based hypotheses when the conclusion is local For within-set, neighborhood, asymptotic, or convergence statements, state assumptions on the same set or filter as the conclusion.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `8998b0b49a17935b` Prefer local or filter-based hypotheses when the conclusion is local For within-set, neighborhood, asymptotic, or convergence statements, state assumptions on the same set or filt…
  - `a1e870f7edce1521` Generalize filter and measure statements appropriately State convergence lemmas for arbitrary filters when the proof only uses filter properties. In measure theory, parameterize r…

## ab06d9fa3ad20da0e4 — Prefer direct, curried hypotheses over bundled existential or conjunctive assumptions If users naturally supply separate facts or witnesses, take them as separate arguments rather than hiding them inside `A ∧ B`, `∃ x, ...`, or implication…

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `4097d29cafa761d8` Prefer direct, curried hypotheses over bundled existential or conjunctive assumptions If users naturally supply separate facts or witnesses, take them as separate arguments rather…
  - `456308e34f0ed2ea` Prefer mathematically meaningful statements over representation lemmas State lemmas in the language users naturally reason in, not in terms of helper defs or low-level encodings.…

## dcb5125ee1aad5ef70 — Prefer direct projections when destructuring is unnecessary If you only need fields like `h.1` and `h.2`, use them directly instead of destructuring the whole hypothesis.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `661f10b9c02f0914` Prefer direct projections when destructuring is unnecessary If you only need fields like `h.1` and `h.2`, use them directly instead of destructuring the whole hypothesis. tactic_u…
  - `08d6700a93df0ba0` Prefer named projections over numeric projections Write `.val`, `.prop`, `.fst`, `.snd`, or a structure field name instead of `.1`, `.2`, `.3` when possible. Named projections are…

## fe7265c06461387fa2 — Prefer ambient-type membership hypotheses over subtype formulations When a theorem is about elements of a set or substructure, prefer hypotheses like `x ∈ s` over introducing subtype variables `(x : s)` unless the subtype itself is essenti…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `76f727fa5b380c82` Prefer ambient-type membership hypotheses over subtype formulations When a theorem is about elements of a set or substructure, prefer hypotheses like `x ∈ s` over introducing subt…
  - `889221f6687a4d1c` Prefer Concrete Subclasses Over Membership-Class Hypotheses When a theorem can assume a concrete subclass of the ambient structure, prefer that over a weak membership class hypoth…

## 94e8769f9690ecc5b2 — Prefer `fun x ↦ ...` for lambdas In Mathlib code, write lambda expressions with `↦`.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `465ed8c5bf5f9f18` Prefer `fun x ↦ ...` for lambdas In Mathlib code, write lambda expressions with `↦`. Reserve `=>` for match arms and other standard syntax roles. ```lean def f : ℕ → ℕ := fun x ↦…
  - `8a487e45c7aa7dac` Prefer `induction` over legacy induction variants In Lean 4 / Mathlib code, use `induction`, not `induction'`. Prefer structured `induction ... with | ... => ...` syntax and `case…

## d7c5a644d7b5ecdcba — Prefer `choose` for uniform existential witnesses When a hypothesis has the form `∀ x, ∃ y, P x y`, use `choose` instead of manually chaining `Exists.choose`.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5e633bd55d9493fa` Prefer `choose` for uniform existential witnesses When a hypothesis has the form `∀ x, ∃ y, P x y`, use `choose` instead of manually chaining `Exists.choose`. tactic_usage NEW both
  - `36a7824ddfe72cfa` Prefer `obtain` for forward witness extraction in a single goal When destructuring an existential or structured hypothesis without branching into multiple goals, prefer `obtain`.…

## 54159dc7f321786c32 — Prefer `:= rfl` for definitional facts If a declaration is definitionally true, write `:= rfl` rather than `:= by rfl`.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5b4f4a73252c64e7` Prefer `:= rfl` for definitional facts If a declaration is definitionally true, write `:= rfl` rather than `:= by rfl`. This is shorter and keeps the definitional nature obvious.…
  - `5a6814fda593bd60` Use `abbrev` only for true definitional aliases Use `abbrev` when a declaration is just a transparent synonym and should not create a new API boundary. Use `def` when the concept…

## 44bb21bedf2f2ce095 — Prefer Structured Equality Hypotheses Use structured assumptions such as EqOn f g s and f =ᶠ[𝓝[s] x] g for local congruence results.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `cbced66deb9e41fb` Prefer Structured Equality Hypotheses Do: Use structured assumptions such as EqOn f g s and f =ᶠ[𝓝[s] x] g for local congruence results. Don't: Use ad hoc assumptions of the form…
  - `fc476950d3a228a6` Remove Assumptions Implied by Stronger Typeclasses Do: Keep [Field K] without extra implied assumptions such as [CommRing K] and [IsDomain K]. Don't: Keep redundant implied assump…

## 91d5915fe0e419e29f — Parent outParam Already Fixes the Type When a parent class already determines a parameter through outParam, do not repeat that outParam in child classes.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `721270534ff37b0e` Generalize along the real mathematical axis, not by threading arbitrary implementation parameters through the statement. Statement Design And Generality
- Negative examples:
  - `6be6c9acb136f72b` Parent outParam Already Fixes the Type When a parent class already determines a parameter through outParam, do not repeat that outParam in child classes. Do: Let child classes inh…

## a9a0b5040ce8de2b8b — Mirror existing APIs when adding analogous constructions If you add a construction parallel to an existing one, copy the established naming pattern, assumptions, companion lemmas, ext lemmas, and simp behavior.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `4370128fbd4cb0c8` Mirror existing APIs when adding analogous constructions If you add a construction parallel to an existing one, copy the established naming pattern, assumptions, companion lemmas,…
  - `c331bed54cf90448` Follow existing naming, argument order, statement shape, and file placement When adding new API, mirror analogous existing lemmas in naming, assumptions, orientation, and argument…

## 05f0cb0087dfc9fa23 — Inline one-use helpers; name repeated nontrivial expressions If a short local helper is used only once, inline it.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `2efcd1979f338410` Inline one-use helpers; name repeated nontrivial expressions If a short local helper is used only once, inline it. If a nontrivial expression or fact is used several times, give i…
  - `a219ab4bb23beebb` Extract reusable intermediate facts, but inline one-off helpers If a local `have` captures a nontrivial fact likely to be reused, factor it into a named lemma with appropriate gen…

## f029b15264b4f8ccbe — In metaprograms, distinguish local variables from metavariables Do not identify variables by user-facing names alone or conflate free variables with metavariables.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `3d3836f0f14b815e` In metaprograms, distinguish local variables from metavariables Do not identify variables by user-facing names alone or conflate free variables with metavariables. Use stable iden…
  - `2b78e9e925526d4a` Keep user-facing metaprogramming configuration separate from internal plumbing Do not expose internal debugging or implementation flags in public config structures unless users ar…

## 44830fce14e778aafc — In category theory, prefer isomorphism over equality of objects Use `Iso` or equivalence-style statements rather than literal equality of categorical objects unless equality is truly the right notion.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d83c9b7d07ea89db` In category theory, prefer isomorphism over equality of objects Use `Iso` or equivalence-style statements rather than literal equality of categorical objects unless equality is tr…
  - `261aef8e339249c8` Prefer explicit equivalences and isomorphisms over equalities When relating types or structured objects, prefer `Equiv`, `Iso`, `LinearEquiv`, `OrderIso`, and similar bundled equi…

## 885ab972c04b493e27 — Generalize to the most natural useful form, but not speculatively Generalize over types, parameters, indices, domains, codomains, filters, and measures when the proof supports a broader mathematically natural statement.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `93320013d772c4cf` Generalize to the most natural useful form, but not speculatively Generalize over types, parameters, indices, domains, codomains, filters, and measures when the proof supports a b…
  - `fcd170bec7f51876` Ensure Class Parameters Are Recoverable from the Carrier Type Hom-class style APIs should let inference recover domain and codomain from the carrier parameter. Do: Design classes…

## 6f654a09e95cf299c3 — Generalize Type Class Assumptions When No Counterexample Exists When a hypothesis is not actually needed for the result, remove it.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7676a239dceee4f9` Generalize Type Class Assumptions When No Counterexample Exists When a hypothesis is not actually needed for the result, remove it. If you're unsure whether it's truly unused, try…
  - `975f9caa249787d9` Drop Unnecessary Hypotheses That Follow from Other Premises When a hypothesis is logically redundant (it follows from other premises), remove it from the statement and strengthen…

## e9acf22f7c688bf839 — For metaprogramming APIs, prefer explicit configuration and clear errors Thread user-facing configuration explicitly through tactic, command, and elaborator APIs rather than relying on hidden global state or internal flags.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `05506c2db86046e4` For metaprogramming APIs, prefer explicit configuration and clear errors Thread user-facing configuration explicitly through tactic, command, and elaborator APIs rather than relyi…
  - `4bd5c2af5ffe4f5e` Use precise, informative error messages in user-facing metaprograms When throwing errors in `MetaM`, tactics, commands, or other user-facing metaprogramming code, provide specific…

## 12b0111fa5366cbe77 — Avoid awkward `Nat` subtraction in statements Remember that `Nat` subtraction is truncated.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `900d088d9ba8310b` Keep specialized convenience corollaries when they improve usability After proving a general theorem, keep or add short specialized lemmas for common cases if they improve discove…
- Negative examples:
  - `7723fadac6c99332` Avoid awkward `Nat` subtraction in statements Remember that `Nat` subtraction is truncated. Prefer addition-based reparameterizations such as `n = k + t`, `n + 1`, or equivalent f…

## a4c0b7be6bcd9f96a4 — Avoid Speculative Abstractions Without Concrete Use Cases Generalization should be justified by real downstream use or standard literature terminology.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2d2525896c50b2a6` 🔶 Experience Rules (Domain-Specific) 泛化层级 (generalization ladder):
- Negative examples:
  - `d967050709c451ec` Avoid Speculative Abstractions Without Concrete Use Cases Generalization should be justified by real downstream use or standard literature terminology. Do: Keep statements at the…

## 1c212e13be29959bac — Add reusable bridge lemmas instead of repeating local workarounds If several proofs need the same small conversion or rewrite fact, add it once as reusable API in the appropriate place.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d1e78873362d3092` Add reusable bridge lemmas instead of repeating local workarounds If several proofs need the same small conversion or rewrite fact, add it once as reusable API in the appropriate…
  - `418a8ebdf71acdd5` Factor reusable helpers into named lemmas; keep local helpers private If a helper fact is useful beyond one proof or file, extract it into a standalone theorem in the appropriate…

## 7243cafcbc54fb9bc5 — Add Return Type Annotation on simps Projections When using @[simps], add an explicit return type annotation on projections that would otherwise require @ at call sites.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f8257b52d5cf9555` Add Return Type Annotation on simps Projections When using @[simps], add an explicit return type annotation on projections that would otherwise require @ at call sites. Do: @[simp…
  - `e84e83159a33b7ab` Official Lean Convention Capitalization follows return type:

## 826f80c5e4bfa0fc7d — When both bundled and unbundled or abstract and concrete consumers matter, provide the general theorem and the minimal companion wrappers both styles need.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `c4fd512816311530` When both bundled and unbundled or abstract and concrete consumers matter, provide the general theorem and the minimal companion wrappers both styles need. Statement Design And Ge…

## 19e264105b0f1afc92 — When Local Decidable Inference Is Still Missing Upgrade a proof-local classical block to classical!

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e0cca695087877e9` Use classical! When Local Decidable Inference Is Still Missing Do: Upgrade a proof-local classical block to classical! when Lean 4 still needs local decidable instances to close g…

## 7bc4abc4e0c4eae37a — Weaken Equivalence Assumptions to Surjective Homomorphisms When Possible When a proof only needs image-surjectivity behavior, do not keep an Equiv assumption.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `53f26cc22a1eb2df` Weaken Equivalence Assumptions to Surjective Homomorphisms When Possible When a proof only needs image-surjectivity behavior, do not keep an Equiv assumption. Do: Restate lemmas w…

## 5139d0a1c189f8a8fd — Use variable Scope to Eliminate Redundant Type Variables When f and g are already defined on different types via a variable line, no need to reintroduce a new type variable.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1b32b22643fa6b0f` Use variable Scope to Eliminate Redundant Type Variables When f and g are already defined on different types via a variable line, no need to reintroduce a new type variable. Do: U…

## 0fc51714b0b3e1e61a — Use the most structured standard representation of the mathematics Prefer the representation with the strongest existing API support, such as `Equiv` for bijections, `PartialEquiv` for partial equivalences, `Finset` for finite unordered co…

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c7ede3c1dc1c9300` Use the most structured standard representation of the mathematics Prefer the representation with the strongest existing API support, such as `Equiv` for bijections, `PartialEquiv…

## b4f415cccb8e092edb — Use standard parser, elaborator, command, and extension infrastructure When adding syntax, commands, attributes, or tactic interfaces, use the established Lean and Mathlib parser/elaborator mechanisms and match the style of analogous exist…

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `12049634f8f18038` Use standard parser, elaborator, command, and extension infrastructure When adding syntax, commands, attributes, or tactic interfaces, use the established Lean and Mathlib parser/…

## f9c8df2233972505e5 — Use bundled morphisms and equivalences when they are the standard interface If a map preserves structure, define it as the appropriate bundled object such as `RingHom`, `LinearMap`, `AlgHom`, `ContinuousLinearMap`, `Equiv`, or `OrderIso` r…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `59390a89d84b24ae` Use bundled morphisms and equivalences when they are the standard interface If a map preserves structure, define it as the appropriate bundled object such as `RingHom`, `LinearMap…

## a1ef0541187e4eeae8 — Use `library_note` only for reusable library-wide rationale Create a `library_note` only for design guidance that matters across multiple files or the whole library.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `7eac629fe03f0af5` Use `library_note` only for reusable library-wide rationale Create a `library_note` only for design guidance that matters across multiple files or the whole library. Reference it…

## 4ea997e91340847fae — Use `lia` for linear arithmetic over `Nat` and `Int` For linear arithmetic over naturals and integers, prefer `lia`.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0a5c5c2db6ed0f8e` Use `lia` for linear arithmetic over `Nat` and `Int` For linear arithmetic over naturals and integers, prefer `lia`. Use other arithmetic tactics only when the domain or goal shap…

## 36139ea49015f9d668 — Use `gcongr` for monotonicity-style relational goals For inequalities and similar goals that follow from monotonicity or generalized congruence, prefer `gcongr` over manual monotonicity lemmas.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3fdecff78b9eb0f3` Use `gcongr` for monotonicity-style relational goals For inequalities and similar goals that follow from monotonicity or generalized congruence, prefer `gcongr` over manual monoto…

## b7c3ff19b278c63f09 — Use `_root_` or `nonrec` only to avoid real shadowing problems Do not write `_root_.foo` unnecessarily, but do use `_root_` or `nonrec` when needed to refer to an existing declaration rather than a shadowing local one.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `bfe9052f5bc6768c` Use `_root_` or `nonrec` only to avoid real shadowing problems Do not write `_root_.foo` unnecessarily, but do use `_root_` or `nonrec` when needed to refer to an existing declara…

## 71cb068e923d7d37c0 — Use `Stronger.toWeaker` for explicit inheritance maps When naming explicit inheritance or forgetful instances outside the `inst...` pattern, use `Stronger.toWeaker`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b6910edb48f9be94` Use `Stronger.toWeaker` for explicit inheritance maps When naming explicit inheritance or forgetful instances outside the `inst...` pattern, use `Stronger.toWeaker`. ```lean insta…

## b75e7fe3da172da289 — Use `@[implemented_by]` only to improve performance without changing semantics When a clean specification is slow to compute, keep the user-facing definition and connect it to a more efficient implementation with `@[implemented_by]`.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f237751affd29100` Use `@[implemented_by]` only to improve performance without changing semantics When a clean specification is slow to compute, keep the user-facing definition and connect it to a m…

## fa227da04b85292104 — Use `#guard_msgs` and related tools for tactic tests When testing tactics, elaborators, warnings, or expected failures, use `#guard_msgs`, `fail_if_success`, and similar tools rather than unchecked comments or informal examples.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `642a87d9601acc01` Use `#guard_msgs` and related tools for tactic tests When testing tactics, elaborators, warnings, or expected failures, use `#guard_msgs`, `fail_if_success`, and similar tools rat…

## 36d54f69cb11f7111d — Use Explicit [DecidableEq] Arguments Rather Than Classical.decidableEq Fields When a definition or theorem needs decidable equality, add explicit [DecidableEq α] arguments rather than relying on Classical.decidableEq as a field or implicit…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e4e38b7f52c5c430` Use Explicit [DecidableEq] Arguments Rather Than Classical.decidableEq Fields When a definition or theorem needs decidable equality, add explicit [DecidableEq α] arguments rather…

## 83cde7db2a4b6c5348 — Use (i : ...) Over ∀ i for Hypotheses When stating a hypothesis that quantifies over an index, use (i : ...) binder syntax rather than ∀ i, ....

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9f6bac76042e6f3c` Use (i : ...) Over ∀ i for Hypotheses When stating a hypothesis that quantifies over an index, use (i : ...) binder syntax rather than ∀ i, .... Do: (i : n) in theorem statements…

## 06743944f9ec8e8835 — Upgrade One-Way Theorems to iff When Naturally Bidirectional Proactively convert directional theorems to iff form.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b2aa6f0689b4d48d` Upgrade One-Way Theorems to iff When Naturally Bidirectional Proactively convert directional theorems to iff form. Reference (PR 10119):

## 4db0e3664eb1f7be5b — Treat `simpNF` linter failures as real issues If the `simpNF` linter reports a problem, fix the lemma statement or attribute rather than silencing it with `nolint simpNF`, except as a documented last resort.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `feede361c3418630` Treat `simpNF` linter failures as real issues If the `simpNF` linter reports a problem, fix the lemma statement or attribute rather than silencing it with `nolint simpNF`, except…

## a020962ee16875bc41 — State the strongest natural conclusion the proof gives If the proof naturally yields an equality rather than an inequality, an `iff` rather than an implication, or a stronger structural conclusion such as `Subsingleton`, state that stronge…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5ec8f528bc947dab` State the strongest natural conclusion the proof gives If the proof naturally yields an equality rather than an inequality, an `iff` rather than an implication, or a stronger stru…

## 412586753d7dbefd35 — Split large or mixed-purpose files along real boundaries If a file becomes too large, mixes distinct topics, or accumulates heavier dependencies, split it into smaller focused modules.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b7a87c68f93f1f5b` Split large or mixed-purpose files along real boundaries If a file becomes too large, mixes distinct topics, or accumulates heavier dependencies, split it into smaller focused mod…

## f9060c09b1eae24386 — Split conjunctions and independent conclusions into separate lemmas Avoid bundling reusable facts into a single theorem with conclusion `A ∧ B` unless the conjunction itself is the natural API.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `c8e9b9203a6149ca` Split conjunctions and independent conclusions into separate lemmas Avoid bundling reusable facts into a single theorem with conclusion `A ∧ B` unless the conjunction itself is th…

## 69849478ceb5efbfa8 — Set/metric → [Continuous]

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9b052b01b18c68fe` Set/metric → [Continuous]

## de4a87ef235abfede5 — Remove Unnecessary Lambdas from Theorem Statements When a theorem is intended to be used for rewriting, do not add unnecessary fun lambdas to its statement.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d6f64b39633c82f0` Remove Unnecessary Lambdas from Theorem Statements When a theorem is intended to be used for rewriting, do not add unnecessary fun lambdas to its statement. Each extra lambda bloc…

## 7baad63c823843fe68 — Remove Unnecessary Hypotheses If a theorem is provable without a hypothesis, prove it without that hypothesis.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d10509d983376d09` Remove Unnecessary Hypotheses If a theorem is provable without a hypothesis, prove it without that hypothesis. Do: State the theorem with the minimal necessary hypotheses Don't: K…

## 76b11e453df994966a — Remove Redundant haveI Scaffolding Local instance scaffolding should disappear once inference works directly.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `01e38f81cbe8d480` Remove Redundant haveI Scaffolding Local instance scaffolding should disappear once inference works directly. Do: Delete temporary local haveI declarations after typeclass inferen…

## 5cfe053d45128ef0c2 — R1Space over T2OrLocallyCompactRegularSpace Use R1Space (weaker but sufficient) over T2OrLocallyCompactRegularSpace.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `04a6e01e92187479` R1Space over T2OrLocallyCompactRegularSpace Use R1Space (weaker but sufficient) over T2OrLocallyCompactRegularSpace. Reference (PR 10084):

## eb7745b141d2aaf940 — Prefer the earliest appropriate file in the hierarchy If a result is broadly useful and does not depend on later theory, move it upstream to the earliest reasonable module.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d7709c13a70199f3` Prefer the earliest appropriate file in the hierarchy If a result is broadly useful and does not depend on later theory, move it upstream to the earliest reasonable module. Do not…

## 3207b48c0cd6dead0a — Prefer standard container APIs and match their assumptions Use the dedicated API for `Set`, `Finset`, `List`, `Multiset`, `Finsupp`, `DirectSum`, and similar structures rather than ad hoc recursive definitions or manual conversions.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `dbb4cdb2e47c7633` Prefer standard container APIs and match their assumptions Use the dedicated API for `Set`, `Finset`, `List`, `Multiset`, `Finsupp`, `DirectSum`, and similar structures rather tha…

## 336c588dabd73d7d5a — Prefer set-level formulations over finitary encodings when the mathematics is set-based Do not force a `Finset` or `List` representation when the statement is really about sets or unordered collections.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `cfbfa7266585e325` Prefer set-level formulations over finitary encodings when the mathematics is set-based Do not force a `Finset` or `List` representation when the statement is really about sets or…

## a912f1f5a99bed3ccc — Prefer fixing documentation over suppressing doc lints Do not use `@[nolint]` or `@[inherit_doc]` as a generic escape hatch for missing or poor documentation.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `6b95f579040267db` Prefer fixing documentation over suppressing doc lints Do not use `@[nolint]` or `@[inherit_doc]` as a generic escape hatch for missing or poor documentation. Add real documentati…

## 34a6ba6bacb51d0b32 — Prefer concise, guessable, statement-driven names Use the shortest conventional name that remains clear.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3c5a19adcbc1a20d` Prefer concise, guessable, statement-driven names Use the shortest conventional name that remains clear. A user should be able to plausibly guess the name from the statement, and…

## c3ae46d4e5a1f38f2b — Prefer compact constructor and existential syntax When building conjunctions, existentials, or structures, use `⟨..., ...⟩`, `use`, or `refine ⟨..., ?_⟩` rather than `constructor`/`existsi` boilerplate.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `709b2d4497573d75` Prefer compact constructor and existential syntax When building conjunctions, existentials, or structures, use `⟨..., ...⟩`, `use`, or `refine ⟨..., ?_⟩` rather than `constructor`…

## 5a510e24bbfa1a8d69 — Prefer aliases and projections over reproving equivalent lemmas If a new lemma is just a symmetric form, one direction of an `iff`, or a renamed restatement, define it via `.symm`, `.mp`, `.mpr`, or `alias` rather than giving a new proof.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `330212df9bd1537a` Prefer aliases and projections over reproving equivalent lemmas If a new lemma is just a symmetric form, one direction of an `iff`, or a renamed restatement, define it via `.symm`…

## 329ba54f19d9e836ac — Prefer a new simp-normal-form copy over forcing a bad statement If an existing theorem has a useful noncanonical statement, keep it, and add a separate simp-normal-form version tagged `@[simp]`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `1951f4f1eed26dca` Prefer a new simp-normal-form copy over forcing a bad statement If an existing theorem has a useful noncanonical statement, keep it, and add a separate simp-normal-form version ta…

## b6a910dbddf9c7bc93 — Prefer `<|` and `|>` over `$` Use `<|` for right-associative application and `|>` for pipelines.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `fc23f087ca6931d8` Prefer `<|` and `|>` over `$` Use `<|` for right-associative application and `|>` for pipelines. Avoid `$` in Mathlib code. code_style COVERED both

## 5e47756823db231b33 — Prefer Type Classes Over Concrete Types When a lemma about group/ring/monoid homomorphisms can be stated with a type class, generalize to the type class before merging.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9eca15e5fccdb7e7` Prefer Type Classes Over Concrete Types When a lemma about group/ring/monoid homomorphisms can be stated with a type class, generalize to the type class before merging. Do: Genera…

## 2cf3736f214ffd03dc — Prefer Structures Over Classes When Class Status Adds No Convenience Classes are useful when typeclass resolution provides automatic inference.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cab817422469cdc2` Prefer Structures Over Classes When Class Status Adds No Convenience Classes are useful when typeclass resolution provides automatic inference. When that convenience is not needed…

## 08d660de3b042cfcc2 — Prefer Structured Nonemptiness Predicates Use canonical Nonempty predicates when the API already supports them, rather than inequality-to-empty-set encodings.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `88b339d8b0fe6e34` Prefer Structured Nonemptiness Predicates Use canonical Nonempty predicates when the API already supports them, rather than inequality-to-empty-set encodings. Do: use forms like s…

## 0a8e7b906d6d23f85c — Prefer Semilinear Maps Over Domain-Specific Module Copies When the same mathematical result can be expressed in terms of a semilinear map or a specialized domain-module copy, prefer the semilinear map formulation.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `825191e54e7ae700` Prefer Semilinear Maps Over Domain-Specific Module Copies When the same mathematical result can be expressed in terms of a semilinear map or a specialized domain-module copy, pref…

## 0985c4dbfe5f3969b8 — NormedDivisionRing over NormedField When generalizing asymptotic theorems, prefer NormedDivisionRing (non-commutative-safe) over NormedField.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fb5ae3f5bbea5978` NormedDivisionRing over NormedField When generalizing asymptotic theorems, prefer NormedDivisionRing (non-commutative-safe) over NormedField. Reference (PRs 9808, 9814, YaelDillie…

## 057b31e12fb8825d41 — NonZeroSMulDivisors Extends nonZeroDivisors Pattern When defining a "non-zero divisors" concept for a monoid action M × α → α, name it nonZeroSMulDivisors and structure the API as an extension of nonZeroDivisors.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9035b3094a228634` nonZeroSMulDivisors Extends nonZeroDivisors Pattern When defining a "non-zero divisors" concept for a monoid action M × α → α, name it nonZeroSMulDivisors and structure the API as…

## 2795a777a4a9d832e8 — Model Combinatorial Families as Predicates Before Enumerations When formalizing a new combinatorial notion, default to a predicate carrier (Finset α → Prop or Set α → Prop) unless explicit finite enumeration is a core computational require…

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2e24958e343bc9fb` Model Combinatorial Families as Predicates Before Enumerations When formalizing a new combinatorial notion, default to a predicate carrier (Finset α → Prop or Set α → Prop) unless…

## d5bf2e1199aaae6d39 — Make names reflect theorem shape faithfully: equivalence, equality, implication, transport, and specialization should be legible from the name.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `bde5a9cc9e4e9655` Make names reflect theorem shape faithfully: equivalence, equality, implication, transport, and specialization should be legible from the name. Statement Design And Generality

## f6a1cb0035a2aebd0c — Make inferable arguments implicit and non-inferable ones explicit Use implicit binders `{...}` for parameters Lean can reliably infer from explicit arguments or the goal.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c0dff203d4dd7f2f` Make inferable arguments implicit and non-inferable ones explicit Use implicit binders `{...}` for parameters Lean can reliably infer from explicit arguments or the goal. Keep cen…

## 6554cb76ddd28e4f7f — Let/have over Anonymous I Binders Prefer let/have over anonymous implicit binders (I) for readability in proof blocks.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cf90abf4caed35ae` let/have over Anonymous I Binders Prefer let/have over anonymous implicit binders (I) for readability in proof blocks. Reference (PR 9709, 9714, ADedecker): "could you turn them t…

## 72b236fb88af4d9ab5 — Land prerequisites and broad refactors separately If a change depends on a missing general lemma, new abstraction, or large reorganization, introduce that in a preliminary or follow-up PR rather than burying it inside a domain-specific cha…

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `97109f5f28271ba3` Land prerequisites and broad refactors separately If a change depends on a missing general lemma, new abstraction, or large reorganization, introduce that in a preliminary or foll…

## 21e36fdcdc7717da76 — Keep terminology consistent within the file and API Use one term consistently for the same concept rather than alternating between synonyms.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `74f9cf618e0daef8` Keep terminology consistent within the file and API Use one term consistently for the same concept rather than alternating between synonyms. Match existing Mathlib terminology unl…

## b2be2438c4bbd5c3b9 — Keep structures minimal and derive redundant fields Store only essential data in structures.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `1d9a3b5cdd0c3c60` Keep structures minimal and derive redundant fields Store only essential data in structures. Do not add fields that can be derived from other fields or from a universal property,…

## b81c7533dba7dfeff6 — Keep lines within project limits Break long lines rather than exceeding the repository’s line-length conventions, except for rare unavoidable cases such as URLs.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d4d2bc65b0c6f6b2` Keep lines within project limits Break long lines rather than exceeding the repository’s line-length conventions, except for rare unavoidable cases such as URLs. code_style COVERE…

## f765b0c62ffc7cf55a — Keep files mathematically cohesive Do not leave declarations in a file merely because they were first needed there.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `99b99031da9cb2e9` Keep files mathematically cohesive Do not leave declarations in a file merely because they were first needed there. If a result is not really about the file’s subject, move it to…

## 99919a46fc98d3ad2b — Keep definitions minimal; move assumptions to lemmas Do not bake unnecessary finiteness, decidability, nonemptiness, or side conditions into definitions.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `18a4d275d0dc09da` Keep definitions minimal; move assumptions to lemmas Do not bake unnecessary finiteness, decidability, nonemptiness, or side conditions into definitions. Put such requirements on…

## 589322a1254c3ccc27 — Keep `:=`, `by`, and infix operators at the end of the previous line Do not start a new line with `:`, `:=`, `by`, or infix operators such as `=`, `+`, `*`, `≫`, or `∘`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `18a1f234db9000f2` Keep `:=`, `by`, and infix operators at the end of the previous line Do not start a new line with `:`, `:=`, `by`, or infix operators such as `=`, `+`, `*`, `≫`, or `∘`. Break lin…

## 9f784361ca6b7db09d — Keep Fintype Local When It Is Only a Proof Device If a theorem statement only needs structural finiteness or emptiness facts, do not force a global Fintype assumption just to run a proof.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `a41cfb4f0b1e0d93` Keep Fintype Local When It Is Only a Proof Device If a theorem statement only needs structural finiteness or emptiness facts, do not force a global Fintype assumption just to run…

## 1d85d8d8bd600e47aa — Keep Existence Statements Universe-Stable Existence theorems should not accidentally allow witnesses to vary with irrelevant universe choices.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8e55387011a1b542` Keep Existence Statements Universe-Stable Existence theorems should not accidentally allow witnesses to vary with irrelevant universe choices. Do: State existential results so wit…

## fd999fb16f3da15be6 — IsMaxOn Lemmas over Direct IsMaxOn/IsMaxFilter Prefer isMaxOn lemmas (e.g., isMaxOn_iff) over directly using IsMaxOn/IsMaxFilter.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7de89ad33b3e9fa0` isMaxOn Lemmas over Direct IsMaxOn/IsMaxFilter Prefer isMaxOn lemmas (e.g., isMaxOn_iff) over directly using IsMaxOn/IsMaxFilter. Reference (PR 9933):

## f5c98c8870f8c3776f — Instance Generalizations: Use ∀ i, HasProduct (g i) Over (Π i, g i) Form When adding an instance for iterated products, use the ∀ i, ...

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `81650cc33c8bd405` Instance Generalizations: Use ∀ i, HasProduct (g i) Over (Π i, g i) Form When adding an instance for iterated products, use the ∀ i, ... form rather than a bundled Π type for the…

## 950b41cd3e0317359d — In meta code, manage context and reduction explicitly Use `withMainContext` when interacting with the local context, but do not confuse it with goal focusing.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `bd4eaff57eb051ab` In meta code, manage context and reduction explicitly Use `withMainContext` when interacting with the local context, but do not confuse it with goal focusing. Normalize expression…

## f576c54d903a3905c3 — Import DAG: Specialized Files Should Be Leaves Specialized results should import from generic files, not the reverse.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e700cfb4b6ae5630` Import DAG: Specialized Files Should Be Leaves Specialized results should import from generic files, not the reverse. A specialized file (e.g., super factorials) should not import…

## 0a0d38539063b73787 — Implementation Note for Deferred Generalization When generalizing a definition is deferred (e.g., for MulDistribMulAction version), add an explicit implementation note.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b017db1f0086a6ec` Implementation Note for Deferred Generalization When generalizing a definition is deferred (e.g., for MulDistribMulAction version), add an explicit implementation note. Reference…

## 4821cd79efe08705a4 — Hypotheses Left of Colon Generally, having arguments to the left of the colon is preferred over having arguments in universal quantifiers or implications, if the proof starts by introducing these variables.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `1ce1d44476e5341f` Hypotheses Left of Colon Generally, having arguments to the left of the colon is preferred over having arguments in universal quantifiers or implications, if the proof starts by i…

## a2edd87d3b1ae121a2 — Hne : x ≠ ⊥ in assumptions (easier to check)

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0e854e5094dc4b71` hne : x ≠ ⊥ in assumptions (easier to check)

## d26209ec1307e08dc9 — Hlt : ⊥ < x in conclusions (more powerful)

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5e81382af22e7ddc` hlt : ⊥ < x in conclusions (more powerful)

## 519512871816876c0d — Handle edge cases with total, uniform APIs Prefer total definitions with a fixed codomain and sensible edge-case behavior over APIs that become partial or require extra hypotheses just to state them.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f0a79f5c8b9118c2` Handle edge cases with total, uniform APIs Prefer total definitions with a fixed codomain and sensible edge-case behavior over APIs that become partial or require extra hypotheses…

## 4cf7962168c657f6a1 — Handle degenerate and boundary cases explicitly instead of assuming them away Avoid unnecessary assumptions like `n ≠ 0`, `Nonempty α`, or positivity hypotheses when the zero, empty, or boundary case can be handled directly by `by_cases`,…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `dc5dff6488b06555` Handle degenerate and boundary cases explicitly instead of assuming them away Avoid unnecessary assumptions like `n ≠ 0`, `Nonempty α`, or positivity hypotheses when the zero, emp…

## dab2cf45fa568f475b — Generalize to Weakest Assumptions Prefer the weakest sufficient assumptions (e.g., ContinuousAt over ContinuousOn when neighborhood suffices).

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8675c6c0114dea71` Generalize to Weakest Assumptions Prefer the weakest sufficient assumptions (e.g., ContinuousAt over ContinuousOn when neighborhood suffices). Reference (PR 10303, sgouezel):

## 92f22c67d46fc885b1 — Generalize Whole Theorem Families to the Weakest Working Assumptions When reviewers point out weaker assumptions (CommSemiring, IsDomain, IsReduced, etc.), apply that generalization coherently across the family instead of keeping mixed-str…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4dea9b47f725f3af` Generalize Whole Theorem Families to the Weakest Working Assumptions When reviewers point out weaker assumptions (CommSemiring, IsDomain, IsReduced, etc.), apply that generalizati…

## 9e5e2d41f69b8627b1 — Generalize Results to Kernels When the Generalization Is Natural When a result about independence, conditional expectation, or measure theory is proved for a specific measure, consider whether it generalizes naturally to independence with…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3d0a34a53f2dbdf5` Generalize Results to Kernels When the Generalization Is Natural When a result about independence, conditional expectation, or measure theory is proved for a specific measure, con…

## f5db9f8166b8d2e933 — Generalize IsConstant Beyond Germ (𝓝 x) to Arbitrary Filter When a property like IsConstant makes sense more generally, generalize to arbitrary filter even if proof is slightly more complex.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0e87900bcc3bb863` Generalize IsConstant Beyond Germ (𝓝 x) to Arbitrary Filter When a property like IsConstant makes sense more generally, generalize to arbitrary filter even if proof is slightly mo…

## 0c7b967612726bf2f6 — For metaprogramming, keep syntax lightweight and implementation structured Use hygienic syntax and structured APIs rather than string hacking or disabled hygiene.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d5180a2036c20170` For metaprogramming, keep syntax lightweight and implementation structured Use hygienic syntax and structured APIs rather than string hacking or disabled hygiene. Keep macros ligh…

## 01991bb223fbe9d78e — Document linter, checker, and tool behavior precisely For linters and similar tools, state what pattern they detect, why it is discouraged, what they guarantee, and any important limitations or false positives/false negatives.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b43da3ddbb7a0408` Document linter, checker, and tool behavior precisely For linters and similar tools, state what pattern they detect, why it is discouraged, what they guarantee, and any important…

## c939b64ac24a3f0756 — Distinguish type-level and subset-level properties consistently When both a property of a type and a property of subsets exist, follow the established pairing and do not blur them.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `7a28b5a19fdc5a26` Distinguish type-level and subset-level properties consistently When both a property of a type and a property of subsets exist, follow the established pairing and do not blur them…

## 4047389df832cc3ed8 — Derive Class Assumptions from Structural Witnesses Recover class instances from existing structural hypotheses when possible, for example deriving TopologicalAddGroup from a WithSeminorms witness inside the proof.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `14464eff5c033c7f` Derive Class Assumptions from Structural Witnesses Do: Recover class instances from existing structural hypotheses when possible, for example deriving TopologicalAddGroup from a W…

## 7ee932569481e42a5c — Class-vs-Structure Generalization Requires File-Level Restructuring LinearIsometryEquivClass exists but is "basically useless" without parent file restructuring.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d28c6af34b1d9e10` Class-vs-Structure Generalization Requires File-Level Restructuring LinearIsometryEquivClass exists but is "basically useless" without parent file restructuring. Reference (PR 101…

## 5cb93fe0baaf349178 — Class-Based Entry Points over Explicit Comparator Arguments When both an explicit comparator-argument API and a [Ord α] class-based API are possible, prefer the class-based entry point.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `12f09b3b31b8e25e` Class-Based Entry Points over Explicit Comparator Arguments When both an explicit comparator-argument API and a [Ord α] class-based API are possible, prefer the class-based entry…

## c0925d3b2acdd1782b — Borelize E to Avoid Explicit [MeasurableSpace E] in Statement When a measure theory lemma's proof needs [MeasurableSpace E] but the statement does not logically require it, use borelize E inside the proof body.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `7f57b6903de9db17` borelize E to Avoid Explicit [MeasurableSpace E] in Statement When a measure theory lemma's proof needs [MeasurableSpace E] but the statement does not logically require it, use bo…

## 2e684ed21037402ed8 — Avoid overlapping or competing simp lemmas If two simp lemmas cover essentially the same pattern and one subsumes the other, keep only the stronger or more general one as `[simp]`.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `c5ddd2ae7afd3a36` Avoid overlapping or competing simp lemmas If two simp lemmas cover essentially the same pattern and one subsumes the other, keep only the stronger or more general one as `[simp]`…

## 1721480aaf2bcb13b9 — Avoid Autoimplicit Parameters with Single-Letter Names; Use Explicit Named Parameters Autoimplicit parameters with single-letter names (e.g., {m : ℕ}) should be avoided in favor of explicit named parameters.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f4a5a1f46f0d0b20` Avoid Autoimplicit Parameters with Single-Letter Names; Use Explicit Named Parameters Autoimplicit parameters with single-letter names (e.g., {m : ℕ}) should be avoided in favor o…

## 834d7748991a1b1b9c — Avoid Artificial Source-Side Order Assumptions Do not add ad hoc order structure on a source type just to make one proof route go through.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1b0736477c09774f` Avoid Artificial Source-Side Order Assumptions Do not add ad hoc order structure on a source type just to make one proof route go through. Do: reformulate results with map/injecti…

## ae738cd8369bd6252d — As a client-side fallback passed to a definition with an explicit function parameter

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `908204409cb988f5` As a client-side fallback passed to a definition with an explicit function parameter

## b79647889dedabbe13 — Align changes with the intended existing API If a proposed change comes from misreading the current API, revise the change to fit the intended abstraction rather than patching around the misunderstanding.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `1a151277376744cf` Align changes with the intended existing API If a proposed change comes from misreading the current API, revise the change to fit the intended abstraction rather than patching aro…

## b2f8d1159a24151c7e — Add choose_spec Theorems Alongside choose Definitions When adding a definition that uses choose, add the corresponding choose_spec theorem documenting the choice property.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e1134f43f3178c3f` Add choose_spec Theorems Alongside choose Definitions When adding a definition that uses choose, add the corresponding choose_spec theorem documenting the choice property. Do: Add…

## 6d85397df7937663a1 — Use Canonical Elements Instead of Classical.arbitrary When a type has a canonical element (e.g., 0 for LinearOrderedAddCommGroup), use it directly.

- Severity: `may`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ef3c0625e0367178` Use Canonical Elements Instead of Classical.arbitrary When a type has a canonical element (e.g., 0 for LinearOrderedAddCommGroup), use it directly. Do: Use 0 as a canonical elemen…
  - `870a12e5908c5c47` Bake Explicit Parameters Instead of Using Classical.arbitrary Define functions with explicit parameters so clients can pass Classical.arbitrary as a fallback if needed, rather tha…
  - `3242f72dc731162c` When the definition genuinely requires a choice and no canonical element exists

## 45e8f95c3392786f97 — Split Strong-Hypothesis Equalities from Weak-Hypothesis Bounds When an elegant equality theorem needs a strong assumption but the core monotone/bound statement does not, publish both layers instead of forcing all users into the strong assu…

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4feca99e931df4b8` Split Strong-Hypothesis Equalities from Weak-Hypothesis Bounds When an elegant equality theorem needs a strong assumption but the core monotone/bound statement does not, publish b…

## 4ad011d39e8826f09a — Same-Universe Primed Lemma Convenience When generalizing to multiple universes, also provide a primed simpler version for the same-universe case.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `37da334e69267105` Same-Universe Primed Lemma Convenience When generalizing to multiple universes, also provide a primed simpler version for the same-universe case. Reference (PR 9674, riccardobrasc…

## 0042a1b76d01853211 — Nonempty-Wrapper Typeclass Pattern [Nonempty GCDMonoid α] as explicit parameter is unusual but acceptable given MetrizableSpace precedent.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a418b07cc6449df0` Nonempty-Wrapper Typeclass Pattern [Nonempty GCDMonoid α] as explicit parameter is unusual but acceptable given MetrizableSpace precedent. Reference (PR 10327, ocfnash):

## 5a07af6a31b60eac70 — Named Accessors Over Numeric Projections When a structure has a field with a meaningful name, use the named accessor (.field) in lemma statements and projections rather than numeric projections (.1, .2).

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3cf549b4b4aadc90` Named Accessors Over Numeric Projections When a structure has a field with a meaningful name, use the named accessor (.field) in lemma statements and projections rather than numer…

## bb850353eece631b35 — Mixed Type Parameters Can Break Universe Polymorphism When universe parameters are applied to mixed type parameters, polymorphism can break unexpectedly.

- Severity: `may`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `39320de5fd53dec7` Mixed Type Parameters Can Break Universe Polymorphism When universe parameters are applied to mixed type parameters, polymorphism can break unexpectedly. Reference (PR 9474, eric-…

## 4d2e659154302bdf1a — Localize options and lint suppressions Use `set_option ...

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `7690ccec0690cdc9` Localize options and lint suppressions Use `set_option ... in` and other suppressions on the smallest possible region. Fix the underlying issue rather than disabling linters or ad…

## ffaf7cc4321dede749 — Generalize CommSemiring → Semiring When Possible Don't require commutativity unless the proof actually needs it.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `0781cbd3fa463cf1` Generalize CommSemiring → Semiring When Possible Don't require commutativity unless the proof actually needs it. Reference (PR 9801, Eric Wieser): "[CommSemiring R] can probably b…

## 5b47eeadb8ce6337f5 — Clear Irrelevant Variables Before Statement-Shaping Steps Clear section variables that are not semantically part of the target theorem before rintro, cases, or rfl-driven steps that can pull them into generated statement terms.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b2cbdf39021ad9ad` Clear Irrelevant Variables Before Statement-Shaping Steps Do: Clear section variables that are not semantically part of the target theorem before rintro, cases, or rfl-driven step…

## 2bfd71428dd9836dcd — Choose statement shapes that downstream rewriting, `simp`, and typeclass search can consume without transport or elaboration scaffolding.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `00ca73bd33df7f49` Choose statement shapes that downstream rewriting, `simp`, and typeclass search can consume without transport or elaboration scaffolding. Statement Design And Generality

## 542c62c03245576f4f — Add type ascriptions for ambiguous numerals If Lean may infer the wrong type for a numeral, add an explicit type ascription or cast.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d6cd44cad70ea19d` Add type ascriptions for ambiguous numerals If Lean may infer the wrong type for a numeral, add an explicit type ascription or cast. ```lean (1 : ℝ) ``` code_style NEW both

