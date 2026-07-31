# Angle 05 Rulebook — Abstraction And API Ownership

Frozen output from `l2_consolidator_v2`.

## fe934b1cb4fb025acb — Reuse existing tactic infrastructure in metaprograms Before adding a new tactic, check whether core Lean or Mathlib already provides the needed behavior.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 8
- Conflicts: `4f85c518556d583061`
- Rationale: Merged 8 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `bf7d65b7a9161e2d` Reuse existing tactic infrastructure in metaprograms Before adding a new tactic, check whether core Lean or Mathlib already provides the needed behavior. Prefer thin wrappers arou…
  - `6b089b32827f7a48` Reuse existing Mathlib abstractions and keep one canonical API Before adding a new definition, theorem, notation, or wrapper, search Mathlib for the canonical existing concept and…
  - `7fc6e7a8a5173ce1` Thin Wrappers Need Broad Reuse Justification A definition that is just a simple composition of existing APIs is only worth adding if it has wide reuse. Do: Inline at use sites if…
- Negative examples:
  - `d6a956e23eb1da98` Prefer the canonical Lean 4 / Mathlib tactic Use the standard, non-legacy tactic or syntax for the job. Avoid deprecated or duplicate variants such as `cases'`, `induction'`, `spl…

## ee816253ec352e8a87 — Start from the best existing owner abstraction in mathlib or the project; typechecking alone is not evidence that the chosen level is right.

- Severity: `must`
- Scope: `bridge`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `e9d9fc9410ac78e0` Start from the best existing owner abstraction in mathlib or the project; typechecking alone is not evidence that the chosen level is right. Mathematical Semantics And Abstraction
  - `2878c459cdf42493` No parallel public wrapper API remains around the owner abstraction unless the wrapper contributes genuine new mathematics from the source.
  - `fcebb3c07068809c` The review identified the most plausible owner abstraction for the notion and verified that the refined API is organized around it when appropriate.
- Negative examples:
  - `298894a49b60a565` Do not promote a bridge/view construction into a second root owner abstraction.

## 1adbf047a7feb328ad — If the item is a numbered Definition that only recalls/specifies a canonical notion, there must not be a bare public compatibility alias such as abbrev Foo := CanonicalFoo as the main declaration.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `ab93e67315ad9a9e` Any _iff/specification for that canonical notion appears only as companion.
  - `da791df1a701a491` Main entry follows canonical-recall shape when applicable: if a canonical notion already exists, the main public entry is direct canonical recall/use, not an _iff/unpacking theore…
  - `faea4569d09c6a3d` For such canonical-recall items, a large _iff / conjunction-heavy theorem is not an acceptable substitute for the main entry. Concrete bad example: Definition 5.5.1 should not be…
- Negative examples:
  - `0f5ea20e3e9feac6` If the item is a numbered Definition that only recalls/specifies a canonical notion, there must not be a bare public compatibility alias such as abbrev Foo := CanonicalFoo as the…

## ab7e48a29f5c5b886a — Control-metadata must not enter the public API: if such a quantity is only helping the formalization/recursion/automation run, keep it out of the mathematical declarations entirely rather than packaging it as data.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `88464c81006f10e2` Public API reflects the mathematical core idea rather than a surface presentation, coordinate model, or packaging artifact.
  - `5a2f1ca6d5bec433` The public API is automation-friendly: routine side conditions should mostly reduce to standard automation instead of manual transport code.
- Negative examples:
  - `94548000bf49abfe` Control-metadata must not enter the public API: if such a quantity is only helping the formalization/recursion/automation run, keep it out of the mathematical declarations entirel…

## acffde313272ee791f — Use Fail-Fast Network Flags in Automation Automation that downloads metadata or artifacts must treat HTTP failures as hard failures.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste.
- Positive examples:
  - `e35c2790a0e2a291` Use Fail-Fast Network Flags in Automation Automation that downloads metadata or artifacts must treat HTTP failures as hard failures. Do: Pass fail-fast flags such as --fail alongs…
  - `f679aeb6b2a4ca64` Hard rules:

## 4b5e5a6e3e2768d300 — Use Canonical Try-This APIs Instead of Parallel Stubs Tactic suggestion infrastructure should converge on the active upstream API.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e52857580f3144b7` Use Canonical Try-This APIs Instead of Parallel Stubs Tactic suggestion infrastructure should converge on the active upstream API. Do: Rewrite suggestion tooling to the current Tr…
  - `09bbbce7e974b6ab` Run Term Elaboration in Main Context Tactic elaboration must use the active local context and goal metadata. Do: Wrap tactic term elaboration in withMainContext before calls such…

## cf45641675f0290a55 — Reducible definitions are always unfolded

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_official_style.
- Positive examples:
  - `240057a45d2b5f0d` reducible definitions are always unfolded
  - `5a548507061a0fa4` Control reducibility deliberately in typeclass-facing definitions If instance search should find an instance by unfolding a wrapper, use `abbrev` or `@[reducible]` intentionally.…

## c30cf1fce6acb01a4a — Prefer protected Fields over Restoring @[protect_proj] Mark structure fields protected when namespace-qualified access is required.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste.
- Positive examples:
  - `5817d1ac81f10a27` No 4+-level namespace-qualified names left in declarations/proof terms (for example A.B.C.D.f); use short unambiguous names via open.
- Negative examples:
  - `01fcc3352df7b1a4` Prefer protected Fields over Restoring @[protect_proj] Do: Mark structure fields protected when namespace-qualified access is required. Don't: Restore deprecated or commented @[pr…

## a0276be68aa5f375a9 — Normalize CLI Paths Before Lookup Cross-platform tooling should normalize user path input before key matching.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `06f89c2055919f5d` Normalize CLI Paths Before Lookup Cross-platform tooling should normalize user path input before key matching. Do: Convert path strings into normalized FilePath values before cach…
  - `a89a61d65c4b081d` Normalize Line Endings Before Hashing Source Text Cross-platform hashing must be invariant under line-ending conversion. Do: Canonicalize source text line endings before computing…

## 368f6ddd3051ec852e — If the source names recursive objects such as B_r, Z_r, B_∞, Z_∞, E_∞, or analogous stages, those objects or exact canonical equivalents must remain directly visible in the public API; they must not survive only as fields of a wrapper stru…

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `88c6dedc3f3202d5` If the source names recursive objects such as B_r, Z_r, B_∞, Z_∞, E_∞, or analogous stages, those objects or exact canonical equivalents must remain directly visible in the public…
  - `490c4a78d68e27a8` Named recursive objects from the source must remain visible in the public API, using the same names or exact canonical equivalents.

## 9c0288cca3d176f3e3 — Stage Downloads and Rewrites Through Temporary Paths External fetches and file rewrites must avoid leaving partial outputs after interruption.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `712f728bb852cd43` Stage Downloads and Rewrites Through Temporary Paths External fetches and file rewrites must avoid leaving partial outputs after interruption. Do: Write to temporary paths first a…

## c7231f0826e7561b1b — Respect Documented Core API Return Shapes Core tactic APIs often return structured tuples with semantic ordering.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dc6f7f4e0e087492` Respect Documented Core API Return Shapes Core tactic APIs often return structured tuples with semantic ordering. Do: Destructure tuple results in documented order and thread all…

## c76762305499616739 — No non-mathematical control fields (hard): do not introduce fields/parameters/declarations whose role is only implementation control, search budget, timeout, heartbeat, iteration count, bookkeeping, or orchestration metadata.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `d3a147bdeddebfd8` No non-mathematical control fields (hard): do not introduce fields/parameters/declarations whose role is only implementation control, search budget, timeout, heartbeat, iteration…

## e58ab11a9b7b1d9f4b — Keep Unpickled Region Lifetimes Explicit Unpickled data is tied to region lifetime and must not outlive its backing region.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `163c99028a7e5f49` Keep Unpickled Region Lifetimes Explicit Unpickled data is tied to region lifetime and must not outlive its backing region. Do: Use withUnpickle or keep the returned CompactedRegi…

## 8664a9560de8db08c8 — Keep Membership Work in Set-Like Structures Until Output Set-membership checks in utility code should stay in set-like containers through the main algorithm.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `34c399d886474d8c` Keep Membership Work in Set-Like Structures Until Output Set-membership checks in utility code should stay in set-like containers through the main algorithm. Do: Keep import or de…

## ecf204f7721a488fc6 — Handle Malformed Syntax Without Panicking Parser recovery may inject missing nodes, so elaborators must fail gracefully.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bf6d182cb2e7efab` Handle Malformed Syntax Without Panicking Parser recovery may inject missing nodes, so elaborators must fail gracefully. Do: Validate recovered syntax and raise structured errors…

## 4e14072d606cd39cd6 — Even below that threshold, simplify to the shortest unambiguous namespace form whenever possible.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `4b2d6ef86d5e5283` Even below that threshold, simplify to the shortest unambiguous namespace form whenever possible.

## 950e91e01b11096f68 — Concrete bad example: Definition 12.20.2 should not end in PageOneFiltration, PageOnePresentation, or LimitOneData; it must keep the recursive filtration pieces and resulting E_∞ / degeneration layer as direct public declarations.

- Severity: `must`
- Scope: `definition`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `bb1d484ea93fac7b` Concrete bad example: Definition 12.20.2 should not end in PageOneFiltration, PageOnePresentation, or LimitOneData; it must keep the recursive filtration pieces and resulting E_∞…

## 262c45660ed02e524a — A rewrite must state which of the three layers it is targeting.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `170a82c368e4cb0e` A rewrite must state which of the three layers it is targeting.

## 492a34b5ddad8a3ed8 — Place declarations near related material Put new lemmas and definitions next to the existing declarations they extend or characterize.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `dfe89a7eecb41056` Place declarations near related material Put new lemmas and definitions next to the existing declarations they extend or characterize. Basic API lemmas should appear immediately a…
  - `4168540564d4a0c1` Place declarations near the API they belong to Put a theorem, simp lemma, alias, or instance immediately after the definition or core lemma it elaborates when possible. Keep close…
  - `b330706f69bcc31a` Put declarations in their canonical home Place each new definition, theorem, or instance in the existing Mathlib file whose mathematical topic, abstraction level, and dependencies…

## 9a94e4ee2f52c790cd — Exact-interface reuse rule: if the current file wraps a canonical theorem/lemma/iso/equiv/def with the same interface via a renamed abbrev/def/theorem, remove that wrapper and refine to direct recall/reuse.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `b1daa3100491cb6c` Exact-interface reuse rule: if the current file wraps a canonical theorem/lemma/iso/equiv/def with the same interface via a renamed abbrev/def/theorem, remove that wrapper and ref…
  - `182f9840068b4499` Natural-growth rule: if the current file exposes a public API that does not grow naturally from the existing current-chapter/project or mathlib concept graph, revise it to reuse t…
  - `c28121bbb1d40807` Semantic-priority rule: if the current file uses a canonical theorem/API that shifts the textbook semantics, refine the main labeled entry back to the source-faithful local semant…

## f11f9ff7c8b50fef15 — Do not collapse a source-facing item directly into a core/canonical owner when the source item is defining additional mathematical content.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 5
- Conflicts: `d07f6f63db24e8f2e8`
- Rationale: Merged 5 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `5f3a2917e8379247` core/canonical: the project or mathlib owner object that gives the most unified foundational interface.
  - `c47480ced2673ef2` source-facing: the numbered item is directly defining the mathematical objects or predicates named in the source text.
  - `6ae6e96cbdd55776` a source-facing item is collapsed into a more canonical owner while erasing source-defined mathematical content
- Negative examples:
  - `c232668a6fe828ec` Do not collapse a source-facing item directly into a core/canonical owner when the source item is defining additional mathematical content.

## d07f6f63db24e8f2e8 — When the source notion is more general than the canonical owner, keep the source-facing notion and add a canonical `toXxx` bridge instead of collapsing it.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 4
- Conflicts: `f11f9ff7c8b50fef15`
- Rationale: Merged 4 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `0c0d331f63139e89` When the source notion is more general than the canonical owner, keep the source-facing notion and add a canonical `toXxx` bridge instead of collapsing it. Mathematical Semantics…
  - `4f72162ac0ce41df` bridge/view: a conversion, specialization, presentation, or comparison layer relating a source-facing object to a more canonical one.
  - `f8bcfe0eaf3b8aeb` No duplicate wheel declarations left when canonical/owner declaration exists.

## 6dc22706867be2746d — Rename public API only for a clear benefit Do not rename declarations gratuitously.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_conventions.
- Positive examples:
  - `a31c0cdc6e0403c9` No pervasive cast/transport/index-arithmetic bookkeeping remains in the public API when a better abstraction could remove it.
- Negative examples:
  - `a3a96f19c85f5c82` Rename public API only for a clear benefit Do not rename declarations gratuitously. Rename only when the old name is misleading, conflicts badly, or clearly violates convention; w…
  - `e979813e5b8c0435` Prefer incremental, low-churn refactors and stable public APIs Avoid disruptive redesigns unless the payoff is clear. Internal refactors should not force users to rewrite code whe…
  - `a849f1b63b0bc9fd` Treat binder structure as public API Do not casually rename, reorder, regroup, or change explicitness of binders in existing public declarations. In Lean, these changes can break…

## 9100a6eebe4c714cb9 — Prefer short term-style proofs over tactic blocks If a proof is naturally a single term, write it directly instead of opening tactic mode.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 3 source familyies: agent_b_prompt.core, mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `b929d27c4f71a37b` Prefer direct terms over redundant wrapper syntax If a proof or definition can be written cleanly as a direct term, do so instead of wrapping it in unnecessary `by exact ...`. Con…
  - `3f50ff4762fc8289` If a canonical type expression is already readable, expose it directly instead of naming it with a one-off `abbrev`. API Ownership And Public Surface
  - `00a8d4da68e44b30` No (X := Y)-style named-argument forwarding left in declarations/proof terms.
- Negative examples:
  - `c22db31df8087d2c` Prefer short term-style proofs over tactic blocks If a proof is naturally a single term, write it directly instead of opening tactic mode. Avoid wrappers like `by exact` or `by ap…

## 6f39bb7d128e75e2ab — Expose real mathematical objects directly; do not hide them behind `...Data`, `...Package`, chosen witnesses, or implementation wrappers unless that packaging is mathematically essential.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `fe5d08bb6985e4dd` No meaningless wrapper/package/data APIs left in public surface.
  - `298cb600dd76a248` No large public ...Data / ...Package / ...Wrapper convenience declarations used to hide abstraction issues.
  - `e7ae351ce2ca9ff1` Faithful recursive definitions take priority over ...Data / ...Package / ...Structure encodings when the source item itself defines the recursive family.
- Negative examples:
  - `4c2f10609a3a3ef6` Expose real mathematical objects directly; do not hide them behind `...Data`, `...Package`, chosen witnesses, or implementation wrappers unless that packaging is mathematically es…

## 8db0557ae8ef1966d3 — Use standard constructor and helper names Use `mk` for canonical constructors, `mk'` for established nearby constructor variants, and `of`/`ofX` for standard wrappers.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c52678524a2026ca` Use standard constructor and helper names Use `mk` for canonical constructors, `mk'` for established nearby constructor variants, and `of`/`ofX` for standard wrappers. Use `Core`,…
  - `63caf59ec4e16efd` Use standard transport and identity constructors When transporting data along equality, use standard APIs such as `eqToIso`, `eqToHom`, `Eq.ndrec`, `.refl`, `copy`, or analogous c…
  - `2b7b3a49a96e8abe` Prefer standard constructors and helper APIs over manual constructions When Mathlib provides canonical constructors or helper functions, use them instead of rebuilding structures…

## edfc2e95d5eb890a96 — Stream Long-Running Command Output Spawn processes with piped output and process result lines incrementally.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste.
- Positive examples:
  - `d9077e0c21756da5` Output contract:
- Negative examples:
  - `e3b11963394e4723` Stream Long-Running Command Output Do: Spawn processes with piped output and process result lines incrementally. Don't: Buffer full command output first when the workflow needs pr…
  - `0fbff415fc0e4d7f` Do not output anything else.

## 8f0fae1d01c388733a — Separate core data from auxiliary properties when that sharpens the object and improves reuse.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `63a6ae11f0d504a0` Separate core data from auxiliary properties when that sharpens the object and improves reuse. Mathematical Semantics And Abstraction
  - `530ae44552ce4689` Core data has been separated from logical properties/auxiliary structure when that yields a cleaner public object.
  - `c260f2187561f403` No apparently intrinsic source-level object is defined only after choosing auxiliary realization/package/filter/representative data unless the source explicitly treats that choice…

## 2c527be3944863a8a8 — Keep the public API surface minimal and stable Expose clean characterization lemmas rather than implementation-heavy details, and avoid forcing users to rely on unfolding internal definitions.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: `1b08368f9c3125603c`
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `ba0fa6b6d06a88c4` Keep the public API surface minimal and stable Expose clean characterization lemmas rather than implementation-heavy details, and avoid forcing users to rely on unfolding internal…
  - `86bb3cd59e2a129a` Do not expose implementation details in simp normal forms Simp should rewrite toward the public API, not toward internal fields, recursors, `.1`/`.2`, or low-level representations…
  - `0c71650e3315f4fc` Do not rely on definitional equality as public API If users are expected to rewrite or compute with a definition, provide explicit lemmas such as `*_def`, `*_apply`, `coe_*`, or `…

## 2f81e33793a577969a — Keep module hierarchy clear, canonical, and non-redundant Organize modules by the main mathematical object or logical strength, using established Mathlib hierarchy and naming.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a56321976ca284a9` Keep module hierarchy clear, canonical, and non-redundant Organize modules by the main mathematical object or logical strength, using established Mathlib hierarchy and naming. Avo…
  - `6aecf9bdd1fc1a9b` Keep bundled objects bundled when that is the standard API State results using the standard bundled representation or canonical type used elsewhere in Mathlib, rather than an equi…
- Negative examples:
  - `5cd9e0a88b9bfff0` Use canonical import paths and exact casing Import each module at most once, using its full canonical Mathlib path with exact on-disk capitalization. Do not use outdated, shortene…

## 1b08368f9c3125603c — Keep internal helpers out of the public API Mark proof-specific or implementation-only helpers as `private` when they are only internal details.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: `2c527be3944863a8a8`
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `4b2b50993269bffd` Keep internal helpers out of the public API Mark proof-specific or implementation-only helpers as `private` when they are only internal details. If a result is mathematically reus…
  - `160a6b42819bbd87` Mark internal or auxiliary declarations as such If a declaration is private, auxiliary, or an implementation detail not meant for direct use, say so and point users to the preferr…
  - `abf9f0b3d4ede980` Keep the public surface smaller than the implementation: local helpers stay local, debugging metadata stays private, and reusable vocabulary alone earns an alias. API Ownership An…

## 37423808f43e1ccb15 — Introduce new public declarations only when they are independently useful Minimize the public API surface: add new public `def`s, lemmas, structures, and instances only if they are genuinely reusable.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a60ae5fc5568e2c5` Introduce new public declarations only when they are independently useful Minimize the public API surface: add new public `def`s, lemmas, structures, and instances only if they ar…
  - `113aab02e2bce27e` Reuse inherited API from parent structures and wrappers If a structure extends another or is a subtype/wrapper, use the parent API directly unless a genuinely structure-specific l…
- Negative examples:
  - `8e63ff8c72bf8741` State lemmas in a canonical, reusable, and appropriately general form Keep theorem statements short and in the normal API form. Avoid awkward coercions, wrappers, contrapositive f…

## 03023fb8a8350baa1f — Do not add tautological or purely definitional lemmas without API value Avoid lemmas whose statement is just a syntactic tautology or trivial `rfl` unless the named lemma materially improves rewriting, discoverability, or the public API.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `cfbf624578cbeb6a` Do not add tautological or purely definitional lemmas without API value Avoid lemmas whose statement is just a syntactic tautology or trivial `rfl` unless the named lemma material…
  - `7329da2e3a483af9` Avoid redundant wrappers and trivial lemmas Do not add one-off lemmas that merely compose existing results, restate a theorem for a single use site, or are just `rfl`/`inferInstan…
  - `a87ebff0a67fe6ad` Remove Deprecated Helpers Once Replacements Exist Do not keep deprecated aliases that just add noise without providing value.

## 9709f79b5eaa7a0a4b — Use public coercion syntax in simp lemmas State coercion and evaluation lemmas using public syntax such as `⇑f` and `(x : α)`, not internal fields like `toFun` or `.1`, unless those are the stable public API.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `26ae32d38005b5c8` Use public coercion syntax in simp lemmas State coercion and evaluation lemmas using public syntax such as `⇑f` and `(x : α)`, not internal fields like `toFun` or `.1`, unless tho…
  - `a8316961d6691d9f` Provide evaluation and coercion simp lemmas for function-like objects For maps, homs, embeddings, equivalences, and wrappers, add the evaluation lemmas users actually need, typica…

## 7c7dfbdf5b835304f8 — Use Structured Process APIs for External Commands When running external tools from Lean, keep command shape explicit and shell-free.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ff4f9fb575d7b5d3` Use Structured Process APIs for External Commands When running external tools from Lean, keep command shape explicit and shell-free. Do: Use process APIs with separate command and…
  - `3f9d4833f440551d` Validate External Tool Versions Before Running Workflows If a workflow depends on specific external-tool features, check minimum supported versions up front. Do: Probe tool versio…

## 7fe555e4bda18952a0 — Use Core Private-Name Helpers Metaprogramming code should not assume the current string encoding of private declaration names.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a45bfadfa0a0ef27` Use Core Private-Name Helpers Metaprogramming code should not assume the current string encoding of private declaration names. Do: Use helpers such as privateToUserName? and mkPri…
  - `767439cb4ae6cf83` Use Lean 4 Indexed and Set Lattice APIs Prefer current indexed and set-lattice API names when writing declarations, proofs, and docs. Do: Use unionᵢ, interᵢ, unionₛ, interₛ, supᵢ,…

## 4e1f813e96244ec204 — Split Independent Tactic Evaluators into Separate Extensions Rule evaluators with different semantics should remain separately registered.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste.
- Positive examples:
  - `1eb6167756eeeb4f` Split Independent Tactic Evaluators into Separate Extensions Rule evaluators with different semantics should remain separately registered. Do: Put each evaluator in its own tactic…
  - `a6746dabbfbd2e06` Semantics preserved.

## 36177707547ee8c7f4 — Route Version-Conditional Tool Calls Through One Helper Fallback binaries and system binaries should share one invocation path.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3ae9ce629d949f5c` Route Version-Conditional Tool Calls Through One Helper Fallback binaries and system binaries should share one invocation path. Do: Call external tools through a single helper tha…
  - `cd9c30b0e19c2808` Factor Shared Related-Declaration Logic into One Helper Attributes that generate companion declarations should share one construction helper. Do: Reuse a common helper for declara…

## 4f85c518556d583061 — Reuse existing Mathlib APIs and notation Do not reimplement standard lemmas, wrappers, encodings, or notation that already exist in Mathlib/Core.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: `fe934b1cb4fb025acb`
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_conventions.
- Positive examples:
  - `3482acb047ed0731` When such a higher-level object exists, the refined public API uses it as the core object and leaves the coordinate-level interface only as wrappers/lemmas.
- Negative examples:
  - `7258e0190a7b6f12` Reuse existing Mathlib APIs and notation Do not reimplement standard lemmas, wrappers, encodings, or notation that already exist in Mathlib/Core. Prefer canonical forms such as `x…

## de931eae55c467f6d5 — Reuse canonical declarations directly; wrappers, shadow APIs, and same-shape aliases need real new mathematical content or they should disappear.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `288250b932f0a055` Reuse canonical declarations directly; wrappers, shadow APIs, and same-shape aliases need real new mathematical content or they should disappear. API Ownership And Public Surface
  - `a888ca514a5075d6` Downstream usage in touched files migrated to canonical declaration.

## 59f74ea101e12ca00d — Repeated index arithmetic/source-target bookkeeping has been replaced by an appropriate shape/relation/translation abstraction when possible.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `8b75a45b3c92e2ba` Repeated index arithmetic/source-target bookkeeping has been replaced by an appropriate shape/relation/translation abstraction when possible.
  - `97297ba8a68a3670` Repeated patterns such as page r p q, d r p q, explicit index arithmetic, and transport/cast repair were treated as evidence that the abstraction level might be too low.

## c37bff32b008fa192d — Repairs increased reuse and reduced overall surface length where semantics were unchanged.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `afdedc1e4db42dbd` Repairs increased reuse and reduced overall surface length where semantics were unchanged.
  - `2ae2e96fb51c18a9` Long/noisy declarations were abstracted to cleaner canonical interfaces when semantics were unchanged.

## ef3b7db6c3a7e14112 — Register aesop Ext Rules Through Tactic Entry Points aesop ext automation should be registered as tactic rules, not plain apply lemmas.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `55a5ed9b057b5bfc` Register aesop Ext Rules Through Tactic Entry Points aesop ext automation should be registered as tactic rules, not plain apply lemmas. Do: Register ext automation with the tactic…
  - `a10ec8e566c98b28` The public API should have one obvious entry point; derived views belong as lemmas, coercions, or `toXxx` bridges rather than competing roots. API Ownership And Public Surface

## e4033e294b0ff80bf8 — Quote Generated External-Tool Config Values Quote generated file paths and arguments in tool config files.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `e40bd74e00b138d0` Quote Generated External-Tool Config Values Do: Quote generated file paths and arguments in tool config files. Don't: Emit raw unquoted paths in generated config content for downl…
  - `36a0c2c975ec00d3` Convert Module Names with Lean Name Components Do: Convert module names to file paths via Name components and FilePath constructors. Don't: Parse module strings with ad hoc delimi…

## 93d83c0feabcdd82cd — Put documentation on the canonical user-facing declaration Attach the main docstring to the declaration users should hover or search for, not to a wrapper, helper, or re-export.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `1675b2e5f3d54f2b` Put documentation on the canonical user-facing declaration Attach the main docstring to the declaration users should hover or search for, not to a wrapper, helper, or re-export. F…
- Negative examples:
  - `dcb3d2805cdd0f16` Enter Main Goal Context Before Tactic Elaboration Do: Start user-facing tactic elaborators with withMainContext before reading local hypotheses or reverting context. Don't: Manipu…

## 8f85a0ad607321b1ee — Preserve downstream compatibility when changing existing API When generalizing or refactoring an existing theorem, avoid unnecessary breaking changes in argument order, explicitness, names, or statement shape.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a5c12872ba46c28a` Follow local naming, statement, and attribute conventions Match the naming scheme, argument order, namespace placement, `@[simp]` usage, and overall style of nearby analogous decl…
- Negative examples:
  - `f07b90b72ab9ef67` Preserve downstream compatibility when changing existing API When generalizing or refactoring an existing theorem, avoid unnecessary breaking changes in argument order, explicitne…

## d726035587198fbd10 — Preserve backward compatibility when changing public API When renaming, moving, or replacing a public declaration, keep a deprecated alias or wrapper so downstream code still compiles with a warning.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste_loop_abstract.
- Positive examples:
  - `1f3fa115a080da90` Preserve backward compatibility when changing public API When renaming, moving, or replacing a public declaration, keep a deprecated alias or wrapper so downstream code still comp…
  - `fb5e58a37bef4d3a` Repeated casts, transports, index repair, or bookkeeping in the public API are evidence that the abstraction level is still too low. Mathematical Semantics And Abstraction

## 47b10b2f9a823a322d — Prefer invariant, structural, universal, and functorial interfaces over coordinate, presentation, realization, or index-heavy encodings.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `8b1311c5887cdbdc` Prefer invariant, structural, universal, and functorial interfaces over coordinate, presentation, realization, or index-heavy encodings. Mathematical Semantics And Abstraction
  - `8d2eedef470846ba` Definitions favor invariant structure / universal properties / natural maps over coordinate-level encodings and arbitrary wrappers.

## 433a220b3930a4cc06 — Prefer `abbrev`, notation, or canonical definitions over parallel wrappers If a new `def` would only create an unnecessary abstraction barrier, prefer `abbrev`, notation, or a single canonical definition with specialized lemmas.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `03a69d3834eadc52` Prefer `abbrev`, notation, or canonical definitions over parallel wrappers If a new `def` would only create an unnecessary abstraction barrier, prefer `abbrev`, notation, or a sin…
  - `6ee74a28b5a54b0f` Use canonical definitions, bundled structures, and standard abstractions Prefer Mathlib’s standard notion over ad hoc reformulations. Use bundled objects such as `AlgHom`, `Contin…

## c12001775cfeee16e6 — Prefer Stable Identifier APIs Over Name-Based Context Scans Metaprograms should read local declarations through stable identifier APIs.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e088f6afb8744e9d` Prefer Stable Identifier APIs Over Name-Based Context Scans Metaprograms should read local declarations through stable identifier APIs. Do: Access hypotheses through FVarId operat…
- Negative examples:
  - `bd3e9ba6c49a1184` Build Generated Declarations from Syntax Pipelines Do: Generate declarations through syntax or delaborator pipelines with typed elaboration helpers. Don't: Assemble declarations w…

## 26f8c3fbe2c828fbf3 — Prefer Idiomatic Core Building Blocks Use core idioms (mkFVar, core traversals) over bespoke structures.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `35e6593f2dffba24` Prefer Idiomatic Core Building Blocks Use core idioms (mkFVar, core traversals) over bespoke structures. Prefer withMCtx, Lean.Meta.transform.
  - `242c8d973f935534` saveState / restore for Tactic State Use core state/context helpers (saveState, restore, withNewMCtxDepth) and MetaM-level implementations over bespoke TacticM combinator stacks.

## d46df5761bbe32d39d — Keep concrete models as specializations or views of an intrinsic interface, not as the public root object.

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: agent_b_prompt.core, mathlib_taste_loop_abstract.
- Positive examples:
  - `7048d6f26dba2eb0` Keep concrete models as specializations or views of an intrinsic interface, not as the public root object. Mathematical Semantics And Abstraction
  - `aa60b39a0ea19b85` When a concrete model and an intrinsic concept were both available, the intrinsic concept remains the public core and the model is only a specialization/bridge.

## f7ca85f95d28d15e1a — Elab_rules Over Manual Elaboration Attributes Use elab_rules rather than @[commandElba], @[termElab], or @[tactic].

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `acdf8a6d09406b62` elab_rules Over Manual Elaboration Attributes Use elab_rules rather than @[commandElba], @[termElab], or @[tactic].
  - `53c71951cdd5f6c4` Prefer Simp.Result over Manual Expr × Expr Plumbing For simp-driven tactics, Simp.Result has a rich API and is more readable than manual Expr × Expr pairing.

## d21296ecbec8cba16e — Centralize Shared Attribute Registration Register shared simp-attribute infrastructure in dedicated attr modules and annotate concrete lemmas at declaration sites.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `176def4be74e84fb` Upstream Reused Localization Rewrites as Shared Lemmas Do: Promote repeated localization rewrites into shared simp lemmas in localization modules before reusing them across proofs…
- Negative examples:
  - `826b438fee107d5e` Centralize Shared Attribute Registration Do: Register shared simp-attribute infrastructure in dedicated attr modules and annotate concrete lemmas at declaration sites. Do not: Sca…

## 654a088461eba1c292 — Avoid `_root_` unless it is genuinely needed Do not use `_root_` to work around poor namespace choices.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `78df7d307a3f414c` Avoid `_root_` unless it is genuinely needed Do not use `_root_` to work around poor namespace choices. Use it only when the intended public API really belongs in the root or anot…
  - `400835c6f2d5ebc5` Avoid redundant API and thin wrapper lemmas Do not add lemmas or definitions that merely restate obvious consequences of existing API unless they are genuinely useful for automati…

## e5dfd5c57fa9d19bb9 — When a new owner abstraction lands, migrate the nearby obvious call sites in the same change so the codebase stops speaking two dialects.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `feeed8a31f961328` When a new owner abstraction lands, migrate the nearby obvious call sites in the same change so the codebase stops speaking two dialects. API Ownership And Public Surface

## bcd900784c23e8b658 — Use Named Field Projections After Structure Refactors Replace legacy anonymous projections such as .1.field with named field accessors such as .field when a type is promoted to a structure.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `50578999541b3694` Use Named Field Projections After Structure Refactors Do: Replace legacy anonymous projections such as .1.field with named field accessors such as .field when a type is promoted t…

## dec27e3c5c94b5e650 — Use High Priority in Task-Wrapping Combinators Task wrappers that race or aggregate tasks should keep completion responsiveness explicit.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5969216f70a8c6c2` Use High Priority in Task-Wrapping Combinators Task wrappers that race or aggregate tasks should keep completion responsiveness explicit. Do: Use prio := .max when mapping and bin…

## 2bfa35547f006ba75b — Use Broad Internal-Declaration Predicates in Meta Filters Metaprogramming filters should exclude all implementation-detail declarations, not just one subtype.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e2b0acc77a2fcf63` Use Broad Internal-Declaration Predicates in Meta Filters Metaprogramming filters should exclude all implementation-detail declarations, not just one subtype. Do: Use broad predic…

## 840192d65278895b5e — State definitions and lemmas at the greatest natural generality Use the weakest reasonable assumptions and the broadest natural domain.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c0e11a4f43b8002b` State definitions and lemmas at the greatest natural generality Use the weakest reasonable assumptions and the broadest natural domain. Prove the general result first, then add sp…

## 7d5b4e21de00b46bc0 — State Localization APIs on Universal-Property Interfaces Write reusable localization theorems against interfaces such as IsLocalization or Submonoid.LocalizationMap.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `0cea6b253aad1120` State Localization APIs on Universal-Property Interfaces Do: Write reusable localization theorems against interfaces such as IsLocalization or Submonoid.LocalizationMap. Don't: Ti…

## d3f65625697b576987 — Source/core/bridge triage When an item admits multiple abstraction levels, classify it before proposing any rewrite:

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `b92ca670b97cd304` Source/core/bridge triage When an item admits multiple abstraction levels, classify it before proposing any rewrite:

## 7dce432d92630ac8cd — Sorry only in proof positions.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `4a65de63da0bb9b4` sorry only in proof positions.

## ede74b97a6a07176b5 — Shared assumptions/context were factored out when reusable; no repeated long hypothesis prefixes across nearby declarations.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `8dbae13c3af4ce4d` Shared assumptions/context were factored out when reusable; no repeated long hypothesis prefixes across nearby declarations.

## 557bd497bc98a18d85 — Scope instances carefully and keep them canonical Global instances should be canonical and broadly appropriate.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c29460bd3f01ffb6` Scope instances carefully and keep them canonical Global instances should be canonical and broadly appropriate. Use `local instance` or `scoped instance` for specialized or potent…

## 173d17a51527bb96c0 — Review the final public statement/body for idiomatic short form after typechecking: prefer ordinary calls over @...

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `d5016cd7dc5bb936` Review the final public statement/body for idiomatic short form after typechecking: prefer ordinary calls over @... prefer dotted constructors such as .some when the codomain is c…

## 6652aff5a8a13cc69a — Reuse Shared Error-Decoration Helpers Layered tactic error reporting should reuse shared helper utilities.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ba7487717c991688` Reuse Shared Error-Decoration Helpers Layered tactic error reporting should reuse shared helper utilities. Do: Use existing shared helpers such as Std.Tactic.Lint.decorateError wh…

## d396856846da74214e — Return exactly one of: APPROVED REVISE: <one concise paragraph>

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `0f536bae40b79e9b` Return exactly one of: APPROVED REVISE: <one concise paragraph>

## 211d904a6069dbc691 — Remove redundant public parameters when they can be derived internally; do not keep constructor clutter for the implementation's sake.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Negative examples:
  - `0314b56226a06b18` Remove redundant public parameters when they can be derived internally; do not keep constructor clutter for the implementation's sake. API Ownership And Public Surface

## 32e99e0e3f3d57dfcb — Remove dead code and duplicates Delete commented-out code, obsolete declarations, duplicate lemmas, unreachable branches, and unnecessary alternate names unless there is a clear API reason to keep them.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ac2c9cb305f1a72b` Remove dead code and duplicates Delete commented-out code, obsolete declarations, duplicate lemmas, unreachable branches, and unnecessary alternate names unless there is a clear A…

## 3f69c90c5945162f71 — Read Secrets from Environment Variables Credentials should be injected by environment, not embedded in code paths.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6c9906990f4748a5` Read Secrets from Environment Variables Credentials should be injected by environment, not embedded in code paths. Do: Read upload tokens and credentials from environment variable…

## 1d30f2a76d410e13a0 — Quarantine deprecated or transitional API If deprecated names or wrappers would clutter an active file, move them to a dedicated deprecated section or file.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `45dfce500cbce03a` Quarantine deprecated or transitional API If deprecated names or wrappers would clutter an active file, move them to a dedicated deprecated section or file. Keep the live API clea…

## dce6e8689ccf62b972 — Put each declaration, instance, and theorem under its natural owner namespace and in the lowest dependency layer where it belongs.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `1e48ee6e6b7ff7bf` Put each declaration, instance, and theorem under its natural owner namespace and in the lowest dependency layer where it belongs. API Ownership And Public Surface

## 97b743657d51bbe3f0 — Provide smart constructors when they remove routine proof obligations When constructor proofs can be filled in canonically or computed internally, offer smart constructors for common use.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c187b6cbb63aa4c0` Provide smart constructors when they remove routine proof obligations When constructor proofs can be filled in canonically or computed internally, offer smart constructors for com…

## 2299258d33c7e58e0f — Prevent accidental global instances Do not introduce global instances unless they are canonical and intended everywhere.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `90e9df455c3ca690` Prevent accidental global instances Do not introduce global instances unless they are canonical and intended everywhere. Prefer `scoped instance` or `local instance` when the inst…

## d8883b14ffeab92917 — Preserve source mathematics; do not accept an abstraction upgrade that changes the object, the notion, or the domain of validity.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Negative examples:
  - `f92aa26ba56bcc53` Preserve source mathematics; do not accept an abstraction upgrade that changes the object, the notion, or the domain of validity. Mathematical Semantics And Abstraction

## 8e88e50cb141626152 — Preserve Diagnostic Messages in Tactic Wrappers Save existing message state, capture new messages during wrapped tactic execution, and restore or merge messages correctly on both success and failure.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `afb4c700a0da646c` Preserve Diagnostic Messages in Tactic Wrappers Do: Save existing message state, capture new messages during wrapped tactic execution, and restore or merge messages correctly on b…

## 3a5e2e72d74c2eb7c4 — Prefer the most specific nested open for repeated calls (for example open SemiRepresentableFamily.Hom then presheafApp, not SemiRepresentableFamily.Hom.presheafApp).

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `bd510f94b440992e` Prefer the most specific nested open for repeated calls (for example open SemiRepresentableFamily.Hom then presheafApp, not SemiRepresentableFamily.Hom.presheafApp).

## fef1bddfdad6580f11 — Prefer Term.elabAppArgs for Dependent Application Elaboration Tactics that apply expressions to generated arguments should use term-elaborator helpers.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7bf78d44016fdeb5` Prefer Term.elabAppArgs for Dependent Application Elaboration Tactics that apply expressions to generated arguments should use term-elaborator helpers. Do: Use runTermElab with Te…

## 0a613c7ada10f52c00 — Prefer Declaration Attributes Over Detached Pretty-Printer Commands Attach pretty-printer behavior to declarations with attributes such as @[pp_dot] or @[pp_with_univ].

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c37c638d2050129c` Prefer Declaration Attributes Over Detached Pretty-Printer Commands Do: Attach pretty-printer behavior to declarations with attributes such as @[pp_dot] or @[pp_with_univ]. Do not…

## 69383adf0dfb5c6c9f — No essential carrier/ring/module parameter should remain implicit when later binders do not determine it uniquely.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `65a23309f7b9eb2e` No essential carrier/ring/module parameter should remain implicit when later binders do not determine it uniquely.

## 7bdeab4eb7bac9561c — No derived layer has been left as primitive public data when it should naturally come from the owner abstraction (for example homology views, short-complex views, canonical maps, page transitions, universal-property API, coercions, instanc…

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `58f4dfdf4ce51fb5` No derived layer has been left as primitive public data when it should naturally come from the owner abstraction (for example homology views, short-complex views, canonical maps,…

## f631a9df34abb7e939 — No Duplicate Syntax Declarations Across Port and Main Implementations When promoting a partially ported tactic or command, keep one canonical syntax declaration.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fa5857022b23fa28` No Duplicate Syntax Declarations Across Port and Main Implementations When promoting a partially ported tactic or command, keep one canonical syntax declaration. Do: Move canonica…

## ff6c4842fd7e04692a — No ASCII lambda arrows fun ...

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `5dd20a2e1565a223` No ASCII lambda arrows fun ... => left in declarations/proof terms; use fun ... ↦.

## ed877af1744b4b2dbe — List.splitAt — not custom split logic

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8353f391463159d0` List.splitAt — not custom split logic

## a66dac4989e7e61401 — Keep `autoImplicit` off and declare variables explicitly Do not rely on undeclared implicit variables.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `b0a3973ee0c4694b` Keep `autoImplicit` off and declare variables explicitly Do not rely on undeclared implicit variables. Mathlib convention is to declare all variables explicitly. code_style NEW bo…

## 58f69522700a344429 — Keep Tooling Defaults Portable Automation defaults should rely on tools commonly present in CI and developer environments.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `203580d623b31ea7` Keep Tooling Defaults Portable Automation defaults should rely on tools commonly present in CI and developer environments. Do: Prefer tar and gzip as default archive tooling. Don'…

## 2b6e3a6a4f725eddd6 — Keep Shared Helpers in the Package That Owns the Type Cross-package helper APIs should live in the upstream package that owns the extended type.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `50702a44888cdcfa` Keep Shared Helpers in the Package That Owns the Type Cross-package helper APIs should live in the upstream package that owns the extended type. Do: Upstream widely shared helpers…

## 1683d3c7d62854e50a — Keep Reusable Tactic Kernels in MetaM Reusable tactic machinery should be expressed at the metavariable layer.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3fc5e4435fdddc67` Keep Reusable Tactic Kernels in MetaM Reusable tactic machinery should be expressed at the metavariable layer. Do: Implement reusable goal-transforming helpers as MVarId based Met…

## 1df9ff63781e67d2cd — Keep Quoted Proof Builders Shallow Structure quoted helper proofs so each q step applies one focused lemma and uses direct reflexive subproofs where possible.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b6d44d5f8efea051` Keep Quoted Proof Builders Shallow Do: Structure quoted helper proofs so each q step applies one focused lemma and uses direct reflexive subproofs where possible. Don't: Build dee…

## 0372c35fe69eba7997 — Keep Mathport Syntax Reachable Through Mathlib.Mathport.Syntax When tactic syntax is moved or removed, preserve mathport entrypoint compatibility.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `78f44858263d2d6b` Keep Mathport Syntax Reachable Through Mathlib.Mathport.Syntax When tactic syntax is moved or removed, preserve mathport entrypoint compatibility. Do: Add compensating imports so…

## b8b01a8a8df994895e — Keep Lake Configuration Lightweight Keep lakefile.lean focused on package configuration and move heavy traversal or generation logic to dedicated scripts or executables.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `87545842d9c91fc9` Keep Lake Configuration Lightweight Do: Keep lakefile.lean focused on package configuration and move heavy traversal or generation logic to dedicated scripts or executables. Don't…

## 4e8f4dc94079f9c96b — Instantiate Metavariables Before Goal-Shape Checks Run instantiateMVars on goal types before checking predicates such as isProp or pattern-matching on target shape.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1dd53108de1523c5` Instantiate Metavariables Before Goal-Shape Checks Do: Run instantiateMVars on goal types before checking predicates such as isProp or pattern-matching on target shape. Don't: Dec…

## f5b0b52ddce437d293 — In metaprograms, prefer macros for syntax sugar and `MetaM` for real logic If custom syntax is only a wrapper around existing syntax, implement it with `macro_rules`.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9780d7c770893cb5` In metaprograms, prefer macros for syntax sugar and `MetaM` for real logic If custom syntax is only a wrapper around existing syntax, implement it with `macro_rules`. Put substant…

## 8d20164d69b2c42f92 — If the source itself gives a recursive / inductive / iterative construction and Lean can express it faithfully, the reviewed file should keep that recursive construction rather than replacing it by chosen data or a public wrapper structure.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `ee946f4887705f6d` If the source itself gives a recursive / inductive / iterative construction and Lean can express it faithfully, the reviewed file should keep that recursive construction rather th…

## 31b1827c78b5b568d3 — If the file exposed entrywise/coordinate-level data, the review checked whether those entries are really the coordinates of a known higher-level object such as a HomologicalComplex, Functor, GradedObject, FilteredObject, sheaf, or represen…

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `dbc27dc8120cb5c6` If the file exposed entrywise/coordinate-level data, the review checked whether those entries are really the coordinates of a known higher-level object such as a HomologicalComple…

## 910051c8051aa63eab — GetConstInfo — not raw constant inspection

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `01c8e3bbad3d87db` getConstInfo — not raw constant inspection

## bdf2705809ff65742c — GetAppFn / getAppArgs — not bespoke parsing

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c48320b484baa9b7` getAppFn / getAppArgs — not bespoke parsing

## a8a79f7c525264953e — Formalization abstractions introduced to remove dependent-type bookkeeping and unify reuse are accepted when mathematically faithful, even if textbooks do not name them explicitly.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `fe80e4f00a410667` Formalization abstractions introduced to remove dependent-type bookkeeping and unify reuse are accepted when mathematically faithful, even if textbooks do not name them explicitly.

## fdaf272bc46f2ab6ec — ForallTelescope — not manual telescope builders

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f306bfa3afee7de4` forallTelescope — not manual telescope builders

## 96e0517216f2cdb17d — Filter Non-Specific Discriminator Keys in Search Indexes Search structures should reject wildcard-only keys that produce low-signal candidates.

- Severity: `should`
- Scope: `tooling`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `02624dc2bb2b5429` Filter Non-Specific Discriminator Keys in Search Indexes Search structures should reject wildcard-only keys that produce low-signal candidates. Do: Skip insertion of fully generic…

## 0db48f4eccf7aa60da — File compiles under lake env lean {{TARGET_FILE}}.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `03e60dad39693fea` File compiles under lake env lean {{TARGET_FILE}}.

## 5eb95b4aadd18265e2 — Elab_rules Pattern for Extending Existing Syntax When adding behavior to existing tactics, use pattern-based elab_rules and avoid fresh elab declarations that shadow existing implementations.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `499284dfba200a83` elab_rules Pattern for Extending Existing Syntax When adding behavior to existing tactics, use pattern-based elab_rules and avoid fresh elab declarations that shadow existing impl…

## 37c5a70164fb6d55be — Do not let proof convenience, implementation boundaries, or temporary porting scaffolding determine the public interface.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Negative examples:
  - `aa8de808c0b81172` Do not let proof convenience, implementation boundaries, or temporary porting scaffolding determine the public interface. API Ownership And Public Surface

## 218a1ce21d3d71b681 — Disambiguate Overloaded Root Names with Qualified Constants Use fully qualified constants such as MeasureTheory.Measure when root-level names are overloaded or cause elaboration slowdowns.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `87053299f9d91843` Disambiguate Overloaded Root Names with Qualified Constants Do: Use fully qualified constants such as MeasureTheory.Measure when root-level names are overloaded or cause elaborati…

## 7c98f5a52f04a38e75 — Clean Annotations Before Head-Symbol Matching Expression-shape checks should ignore metadata and annotation wrappers.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b9f424ee81ef3150` Clean Annotations Before Head-Symbol Matching Expression-shape checks should ignore metadata and annotation wrappers. Do: Run instantiateMVars and then cleanupAnnotations before g…

## ba310f9aa4d81f282c — Build Optional Rewrite Locations from Typed Location Values Syntax-generation code should keep location fragments typed until final quotation.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `512fd08c169e3770` Build Optional Rewrite Locations from Typed Location Values Syntax-generation code should keep location fragments typed until final quotation. Do: Represent optional rewrite targe…

## fe36a7c9736c38b7e3 — Avoid unnecessary or overly deep namespaces Do not introduce wrapper namespaces that add no semantic value or force users through internal paths.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `f0db2636bddfc3ab` Avoid unnecessary or overly deep namespaces Do not introduce wrapper namespaces that add no semantic value or force users through internal paths. Prefer flatter, discoverable name…

## 61e0030230b124beb1 — Avoid shadowing local names Do not reuse an existing name for a different object in a nested scope unless there is a compelling reason.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `490dbd782028dec0` Avoid shadowing local names Do not reuse an existing name for a different object in a nested scope unless there is a compelling reason. Use descriptive fresh names for intermediat…

## a8146c5ee3108e9e32 — Avoid redundant evaluation simp lemmas Do not add extra `_apply_apply`-style simp lemmas if they are already derivable from a simpler `_apply` lemma.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `67771f937d7564b8` Avoid redundant evaluation simp lemmas Do not add extra `_apply_apply`-style simp lemmas if they are already derivable from a simpler `_apply` lemma. Keep the simp API minimal. si…

## 29725f079d8b38c8af — Avoid arbitrary noncanonical choices in core definitions Do not bake unnecessary choices into public definitions.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `e3ae0cfd33cee6c5` Avoid arbitrary noncanonical choices in core definitions Do not bake unnecessary choices into public definitions. If choice is essential, isolate it in a separate definition and e…

## ee0bcdffc8bbd348a4 — Avoid Raw Syntax Indexing Do not use direct syntax accesses like stx.raw[0][2].

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `034ac2a7db0e49c3` Avoid Raw Syntax Indexing Do not use direct syntax accesses like stx.raw[0][2]. These are brittle and untyped. Do: Use Lean.Meta.transform or typed syntax traversals

## 2103ba9ff8e3f07bdb — Allowed abbrev exception: keep an abbrev only if it is a short, stable, high-reuse core vocabulary name with strong downstream reuse.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `1cbe7b046c8640c4` Allowed abbrev exception: keep an abbrev only if it is a short, stable, high-reuse core vocabulary name with strong downstream reuse. Example: Presheaf is acceptable; one-off alia…

## abd3cc7ead539d0cd1 — Add extensionality and eliminator support for new types For new structures, bundled maps, and wrapper types, provide `@[ext]` lemmas and `ext_iff` when useful.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `7231d974305cc7e2` Add extensionality and eliminator support for new types For new structures, bundled maps, and wrapper types, provide `@[ext]` lemmas and `ext_iff` when useful. Also add custom ind…

## 5ddbaa7a6e982a04ea — A bridge/view construction is presented as a second core owner

- Severity: `should`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `dbb39f76113aea5d` a bridge/view construction is presented as a second core owner

## faaf382da3eec0ad99 — / followed by recall CategoryTheory.Over is correct; /-- ...

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `2478f185ec099868` Concrete example: /- Example 4.2.13: ... -/ followed by recall CategoryTheory.Over is correct; /-- ... -/ before recall CategoryTheory.Over is incorrect.

## db86cbd0e8da632f04 — Term.addTermInfo' + mkConstWithLevelParams for IDE Info For elaborator-generated declarations, use canonical constant paths so editor features (doc hover, go-to-definition) work correctly.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e20a0cb5762963b9` Term.addTermInfo' + mkConstWithLevelParams for IDE Info For elaborator-generated declarations, use canonical constant paths so editor features (doc hover, go-to-definition) work c…
- Negative examples:
  - `537c7ddde3099952` Mark Best-Effort Generation Explicitly Do: Emit explicit warnings when generated declaration output is best effort and may require manual edits. Don't: Present generated output as…

## 1eefa1feeff464f250 — Strip Metadata Before Expr Head Matching Use metadata-safe decomposition such as e.consumeMData.getAppFnArgs when matching expression heads in metaprograms.

- Severity: `may`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `2230d4a51d0f95b9` Strip Metadata Before Expr Head Matching Do: Use metadata-safe decomposition such as e.consumeMData.getAppFnArgs when matching expression heads in metaprograms. Don't: Match direc…

## d2df12fc587f9db75b — Reuse existing transport and congruence constructions When moving data across equalities, equivalences, or isomorphisms, use standard helpers such as `Submodule.equivOfEq`, `TensorProduct.congr`, `LinearEquiv.arrowCongr`, `Equiv.arrowCongr…

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `23b37063beab55b2` Reuse existing transport and congruence constructions When moving data across equalities, equivalences, or isomorphisms, use standard helpers such as `Submodule.equivOfEq`, `Tenso…

## ebf672be7121dd0f2c — Reuse Canonical Filter-Set Bridge Lemmas Rewrite neighborhood-set and filter-set equivalences through set_eventuallyLE_iff_mem_inf_principal, set_eventuallyLE_iff_inf_principal_le, and set_eventuallyEq_iff_inf_principal.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c919bbbc88cf651f` Reuse Canonical Filter-Set Bridge Lemmas Do: Rewrite neighborhood-set and filter-set equivalences through set_eventuallyLE_iff_mem_inf_principal, set_eventuallyLE_iff_inf_principa…

## be1ff110f9fef39824 — Promote Invertibility Transport to Reusable Lemmas Add canonical transport lemmas such as IsUnit.op and IsUnit.unop once and reuse them downstream.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `a5201e8a0aa340ef` Promote Invertibility Transport to Reusable Lemmas Do: Add canonical transport lemmas such as IsUnit.op and IsUnit.unop once and reuse them downstream. Don't: Duplicate near-ident…

## 7e293e62f3e66ad2bb — No inappropriate Nonempty (...) wrappers for canonical constructions; direct named objects/maps are used unless the source is explicitly existential.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `9f367ce7978b2243` No inappropriate Nonempty (...) wrappers for canonical constructions; direct named objects/maps are used unless the source is explicitly existential.

## 68e43f02ffbce7d718 — Mathematical semantics still match the original textbook content, even when refinement uses abstraction upgrades, equivalent reformulations, or mathlib-grown canonical interfaces.

- Severity: `may`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `d42d70b9b6067032` Mathematical semantics still match the original textbook content, even when refinement uses abstraction upgrades, equivalent reformulations, or mathlib-grown canonical interfaces.

## 94a5a562663846c7e6 — Generalize Positive Subobject APIs Through Existing Nonneg Abstractions Define shared nonneg subobject constructors and lemmas in canonical nonneg or subobject files first, then expose specialized aliases where needed.

- Severity: `may`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cbab3c6d23745d0a` Generalize Positive Subobject APIs Through Existing Nonneg Abstractions Do: Define shared nonneg subobject constructors and lemmas in canonical nonneg or subobject files first, th…

## 863a98cbb2f2e9a07c — Add simp-friendly membership and predicate characterization lemmas For new predicates and set-like constructions, provide canonical lemmas of the form `x ∈ S ↔ P x` or `foo x ↔ ...`, and mark them `[simp]` when they are the standard way to…

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `b751db8333748d18` Add simp-friendly membership and predicate characterization lemmas For new predicates and set-like constructions, provide canonical lemmas of the form `x ∈ S ↔ P x` or `foo x ↔ ..…

## ebd76a329504e2bb81 — Add Owning-Namespace Wrappers When They Remove Repeated Type Ascriptions Some wrapper declarations are worthwhile when they restore notation ergonomics and reduce repeated explicit coercion or type-ascription noise.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6d873b4d1777416f` Add Owning-Namespace Wrappers When They Remove Repeated Type Ascriptions Some wrapper declarations are worthwhile when they restore notation ergonomics and reduce repeated explici…

## a210d133f6ad8096ae — A pure, source-faithful recall ...

- Severity: `may`
- Scope: `bridge`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Negative examples:
  - `395ea0195fc2da06` A pure, source-faithful recall ... / #check ... main entry is acceptable as the completed outcome for any numbered item when it fully captures the source semantics; do not require…

