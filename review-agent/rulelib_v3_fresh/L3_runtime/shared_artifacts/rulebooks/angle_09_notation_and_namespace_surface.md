# Angle 09 Rulebook — Notation And Namespace Surface

Frozen output from `l2_consolidator_v2`.

## 067a939d04ebc9b1d4 — Open namespaces and scopes sparingly Keep `open`, `open scoped`, and local notation as narrow as practical.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 9
- Conflicts: none
- Rationale: Merged 9 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `d2dbae3dca73e276` Open namespaces and notation only at the narrowest useful scope Prefer `open X in`, local `open`, `open scoped`, or `open Classical in` over file-wide `open`, unless the whole fil…
  - `2c26886d4823d196` Notation` section and mention any required `open scoped`. Also document the notation on the relevant declaration when that helps users understand what it expands to. documentation…
  - `4da5fcad91bfcf01` namespace Over open for Defining Local Notation When defining local notation within a module, prefer namespace ... end blocks over open statements for scoping. namespace provides…
- Negative examples:
  - `a1f6c22313d99d49` Open namespaces and scopes sparingly Keep `open`, `open scoped`, and local notation as narrow as practical. Prefer qualified names or `open ... in` when that avoids file-wide name…
  - `90493fa510fdef9d` Namespace Scoping Controls Instance Firing Scoped instances fire only when their namespace is open. Do: Move instance into scoped namespace to control firing Don't: Leave global i…

## 24bdf5b28dcc6c6365 — Use canonical names, namespaces, notation, and modern Lean 4 API Use the actual Mathlib identifier, spelling, casing, namespace, and notation rather than inventing aliases or preserving obsolete Lean 3 names.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `5af63a627b0006d0` Use canonical names, namespaces, notation, and modern Lean 4 API Use the actual Mathlib identifier, spelling, casing, namespace, and notation rather than inventing aliases or pres…
  - `7e76907458d710b1` Modules Must Have Capitalized Names Module names use capitalized identifiers (e.g., Mathlib.Lean.CoreM).
  - `3e970fd89ee1fe64` Namespace Must Match the Canonical Owner When APIs are about an existing canonical type, keep declarations in that type's namespace. Do: Put DList APIs for Std.DList under namespa…

## 560a11758983194fd5 — Avoid nonrec The nonrec keyword tells Lean to assume that apparently recursive calls in the declaration body are not actually recursive, and instead look for declarations in other namespaces with the same name.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Negative examples:
  - `390e03ac14b10897` Avoid nonrec The nonrec keyword tells Lean to assume that apparently recursive calls in the declaration body are not actually recursive, and instead look for declarations in other…
  - `5fb642a7995d58a0` Avoid Namespace-in-Section with Same Name Wrapping a namespace inside a section with the same name is confusing — don't do it. Reference (PR 9633, j-loreaux): "wrapping a namespac…
  - `c432581db2029faa` Avoid Same-Name Top-Level Utilities with Different Types Helpers with the same name but different types must be disambiguated with a suffix. Do: f', f₁, f₂ Don't: Two functions na…

## 46080699f71718b379 — Use := Not where for Structure Fields in Lean 4 Lean 4 structure definitions prefer := syntax with explicit field declarations over where syntax.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `59e733dfb17c8cde` Use := Not where for Structure Fields in Lean 4 Lean 4 structure definitions prefer := syntax with explicit field declarations over where syntax. Parentheses around fields are req…
  - `486e68aee1bb7cf3` No defs Against Morphism-Class Elements Structure fields should not reference elements of morphism classes directly. Reference (PR 10075, j-loreaux): "Per discussions on the morph…

## 176fbed9a76202d536 — Never use λ — use fun

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dbd323998c66c3f4` Use fun x => x * x for named arguments
- Negative examples:
  - `d1424fac8bdff9ea` Never use λ — use fun

## ee7bf26f684b41d4ce — Hide Representation Details Across Namespace Boundaries If users work with abstract objects, the API surface must not expose indexing or storage internals.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `95b0eff84a4339df` Hide Representation Details Across Namespace Boundaries If users work with abstract objects, the API surface must not expose indexing or storage internals. Do: Expose abstract int…
  - `0fa3af20819684ad` Avoid Heavy Imports in Thin API Files When a file is a thin wrapper or API surface, avoid adding imports that pull in large subtrees (like SetTheory or large algebra hierarchies).…

## d078b59adc2f4d6e3c — Preserve Implicit-Argument Contracts During Signature Refactors Refactoring proof arguments must not accidentally change how non-proof arguments are inferred.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `568637c1dc57c4c4` Preserve Implicit-Argument Contracts During Signature Refactors Refactoring proof arguments must not accidentally change how non-proof arguments are inferred. Do: Keep data-argume…

## 75924d572e7645dcb6 — Pair Parser-Boundary Changes with Regression Tests Add parser tests that cover trailing-tactic and indentation edge cases whenever notation or tactic syntax boundaries change.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f386956c6364b902` Pair Parser-Boundary Changes with Regression Tests Do: Add parser tests that cover trailing-tactic and indentation edge cases whenever notation or tactic syntax boundaries change.…

## e0daef08ee1635ffc9 — Non-Tactic Helpers Belong Outside Tactic/ Implementation details that are not tactic-specific must not live in Tactic/ namespaces.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `41588f35646213da` Non-Tactic Helpers Belong Outside Tactic/ Implementation details that are not tactic-specific must not live in Tactic/ namespaces. Exception: Add a justifying comment if a non-tac…

## 80622319092941c5fa — Mathlib has a linter which checks all characters against an [allow-list](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Tactic/Linter/TextBased/UnicodeLinter.lean), to which new characters may be added as required.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `359c520b005787d7` Mathlib has a linter which checks all characters against an [allow-list](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Tactic/Linter/TextBased/UnicodeLinter…

## 436390f1b114efdd63 — Keep imports minimal but sufficient Add all required imports, remove redundant ones when practical, and avoid broad imports just to obtain a few names or notations.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `fab94b45475d318f` Keep imports minimal but sufficient Add all required imports, remove redundant ones when practical, and avoid broad imports just to obtain a few names or notations. code_style EXT…

## 6dff71bc2b391641fd — File Path Must Reflect Mathematical Content Module path should reflect mathematical content, not generic names like "Order/Lattice" — prefer MeasureTheory/Group/Lattice over MeasureTheory/Order/Lattice.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b9c090b695755cfb` File Path Must Reflect Mathematical Content Module path should reflect mathematical content, not generic names like "Order/Lattice" — prefer MeasureTheory/Group/Lattice over Measu…

## 1d8fef7049b75ce91a — Documentation and Parser Must Agree If documentation shows notation with delimiters, enforce them in the parser — or explicitly document the looser behavior.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `29d4624f0e98c43b` Documentation and Parser Must Agree If documentation shows notation with delimiters, enforce them in the parser — or explicitly document the looser behavior.

## f147df174ebccd080c — Document Reproducible Regressions Before Global Notation Disambiguation Global notation disambiguation changes must be tied to concrete failures.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7a7e390baf30d152` Document Reproducible Regressions Before Global Notation Disambiguation Global notation disambiguation changes must be tied to concrete failures. Do: Record a reproducible timeout…

## 615794b1a4c3abe733 — Use dot notation when it improves readability Prefer forms like `h.symm`, `x.foo`, or `f.comp g` when they make code shorter and clearer.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 9
- Conflicts: none
- Rationale: Merged 9 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `084372f757a5aca2` Prefer standard Unicode notation and identifiers Use established Mathlib Unicode forms such as `↦`, `≤`, `∅`, `𝓝`, `𝕜`, and subscripts like `h₂` instead of ad hoc ASCII alternativ…
  - `50738377c1e5ef77` Scope custom notation narrowly Introduce custom notation only when it materially improves readability and is likely to be reused. Prefer `local notation`, `scoped notation`, or sc…
  - `7f35435ce7827e53` alias Declarations for Dot Notation Forward Direction Use alias to enable forward direction dot notation on theorems. Reference (PR 9499):
- Negative examples:
  - `271bac90637fc8f7` Use dot notation when it improves readability Prefer forms like `h.symm`, `x.foo`, or `f.comp g` when they make code shorter and clearer. Avoid dot notation when name resolution b…

## 9bca3919fb5085dccb — Place declarations to support natural dot notation Put lemmas in the namespace of their primary receiver and order arguments so expressions like `h.foo` or `f.map_bar` work naturally.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 8
- Conflicts: none
- Rationale: Merged 8 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `7822d67d8113c60f` Place declarations to support natural dot notation Put lemmas in the namespace of their primary receiver and order arguments so expressions like `h.foo` or `f.map_bar` work natura…
  - `9878664f7cb0d150` Support dot notation with namespace and argument order If a theorem or definition is naturally used as a method on a structure or hypothesis, put it in the corresponding namespace…
  - `55bb682a48cfa376` Put the Dot-Notation Argument as First Explicit Argument When a lemma has multiple arguments and dot notation should apply, the argument used in the dot notation call should be th…
- Negative examples:
  - `9329ed4b4dc8d014` Put declarations in the most relevant namespace Place lemmas and definitions in the namespace where users will look for them and where dot notation reads naturally. Avoid root-lev…

## 333fcddff8a7c6573d — Use `namespace` for naming scope and `section` for variable scope Use `namespace` when you want qualified names and dot-notation; use `section` when you want local parameters or assumptions.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `c828c69eeb04e6f4` Use `namespace` for naming scope and `section` for variable scope Use `namespace` when you want qualified names and dot-notation; use `section` when you want local parameters or a…
  - `6db8b824bf9b0da6` Reuse surrounding section variables and shared setup Reuse variables and assumptions already in scope instead of restating them in every theorem. Put shared `variable`, `open`, an…
  - `0333fbff6fa114a5` _root_.abs Namespace Disambiguation Use _root_.abs when multiple abs-like notations are in scope. Reference (PR 9551): _root_.abs for disambiguation when conflicting notations are…

## 6dce9c84ebc1d57bcd — Placeholder in Instance Proofs When writing a structure instance proof, use dot notation (.) for fields when the expected type is clear from context, avoiding the need to name variables explicitly.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `83743b8db22c1574` gcongr for Inequality Chains gcongr with dot notation replaces explicit monotonicity scaffolding (mul_le_mul, add_le_add) in inequality proofs. Do: Use gcongr with · dot notation…
  - `28b88538e86efe7f` Document Dot Notation Workarounds with Porting Notes When dot notation stops working due to structure changes, document the workaround. Do: -- Porting note: Added, since dot notat…
  - `066f8e0226348ade` Explicit Named Universe Parameters Over Type* When a declaration involves multiple universes, name them explicitly rather than using Type*. Do: {u v : Level} or variable {α : Type…
- Negative examples:
  - `46827e5dd7089290` Use . Placeholder in Instance Proofs When writing a structure instance proof, use dot notation (.) for fields when the expected type is clear from context, avoiding the need to na…
  - `51c61ce468f6ae72` Anonymous Dot Notation as Underused Proof Pattern Anonymous dot notation can simplify proofs but is underused. Do: Use · exact h or · simp [h] in proof blocks Don't: Overuse when…

## 27679b6112833c9fd9 — Keep notation lightweight, standard, and scoped Define notation as thin syntax over existing semantics, not as a new semantic layer.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `24f53aae2339eeb3` Keep notation and syntax in low-import, appropriately scoped files Place broadly used notation or syntax declarations in lightweight files so they are available early without drag…
  - `3d49735af0513f40` Prefer where Syntax Over local attribute [reducible] For local notation or abbreviation declarations, prefer where syntax over local attribute [reducible]. Do: Use where syntax fo…
- Negative examples:
  - `c9c34e35b2f9e5e3` Keep notation lightweight, standard, and scoped Define notation as thin syntax over existing semantics, not as a new semantic layer. Introduce notation sparingly, avoid conflicts…
  - `4991d91c2f63d361` Scope notation, syntax, and specialized instances Prefer `scoped` notation, scoped instances, and scoped parser or macro declarations over global ones. Do not introduce broad glob…
  - `53395334ed840e5c` Use Scoped syntax Plus macro_rules for Delimiter-Sensitive Notation Do: Use scoped syntax and macro_rules for delimiter-sensitive notation forms. Don't: Keep fragile plain notatio…

## 8a4e30988b022ac3c5 — Use protected on Namespace Method Theorems When a theorem inside a namespace is primarily accessed via dot notation and shares its name with a potential projection, mark it protected so it doesn't appear as a bare projection in #print.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `88aef0b777f24208` Use protected on Namespace Method Theorems When a theorem inside a namespace is primarily accessed via dot notation and shares its name with a potential projection, mark it protec…
  - `c33266b82c8c4f1a` Use Dot Notation for Namespaced Projections in Public Lemmas When a declaration is inside a namespace and has a projection-style name, use dot notation for clarity. Do: CFG.Derive…
  - `481fb4cae016ee55` Protect Dot-Notation Methods with protected When a def inside a namespace shares the name with a structure projection, make it protected so it doesn't shadow the projection in #pr…
- Negative examples:
  - `9ba38dd09350f227` Use protected for Namespace Method Theorems Do: Declare method-style theorems as protected when they are part of a namespace method surface. Don't: Leave method-style theorems unp…

## b31f2555711fff823a — Use `namespace` blocks instead of manual name prefixes When several declarations share a prefix, open a `namespace X ...

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: `3efc28213824f26550`
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `8d1847b880d28b50` Use `namespace` blocks instead of manual name prefixes When several declarations share a prefix, open a `namespace X ... end X` block rather than naming everything `X.foo`, `X.bar…
  - `23d5156394854e54` Qualify names when ambiguity is plausible If an unqualified name could resolve to the wrong declaration or a local definition, write the namespace explicitly. For example, prefer…
  - `e40f38aaf2ca4a66` Use namespace Blocks for Derived Definitions, Not Just where When a structure or typeclass has axioms and also derived definitions built on those axioms, use namespace blocks to g…

## 9e380feeef6f42f256 — Keep Computational Defs and Proof Lemmas Split Keep computational definitions in Defs modules and move theorem-heavy API to adjacent Lemmas modules.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b85a77387f8033fd` When Import Weight Spikes, Split New Results into a Lemmas File If adding theorems to a foundational Basic file triggers major import fan-out, move the new results into an adjacen…
  - `e2e0aadd24a92a63` Split-Only PRs Should Not Contain Proof/Style Changes File-split PRs should only move code — no proof or style changes. Reference (PR 10272, Ruben-VandeVelde):
  - `2fb398989e0d0ebe` Place Lemmas by Mathematical Ingredients, Not Name Similarity Alone Lemma placement should follow proof ingredients (e.g., gcd/number-theory dependencies), not only surface simila…
- Negative examples:
  - `64de2f2b08e3aaa6` Keep Computational Defs and Proof Lemmas Split Do: Keep computational definitions in Defs modules and move theorem-heavy API to adjacent Lemmas modules. Don't: Grow Defs files wit…

## a3a59c48f5a05d487d — Basic.lean Not Main.lean Main module files are named Basic.lean, not Main.lean.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1acb6362bdba34c5` Basic.lean Not Main.lean Main module files are named Basic.lean, not Main.lean.
  - `cc695f80ee79fc5d` Basic.lean Naming for Main Definition Files Files with primary definitions should follow Module/Basic.lean naming convention. Reference (PR 10207, sgouezel):
  - `f5673cd179e98cbf` Move Related Results to Their Home Module Related lemmas should live in their corresponding module file (e.g., TrivSqZeroExt results → TrivSqZeroExt.lean). Reference (PR 9718, eri…

## db5a0a4338dbc94267 — Add examples to tactic, command, syntax, and notation docs For tactics, commands, macros, syntax extensions, and unusual notation, include at least one concrete example of typical usage.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `33d516d9978201a9` Add examples to tactic, command, syntax, and notation docs For tactics, commands, macros, syntax extensions, and unusual notation, include at least one concrete example of typical…
  - `27f2470f0ca8d5ee` Import syntax, notation, and attribute providers before use If a file uses custom notation, syntax extensions, parser commands, or custom attributes, import the module that define…
  - `6e82dea3c75d865e` Reuse existing metaprogramming, elaboration, and notation infrastructure When writing tactics, macros, simprocs, delaborators, or notation, build on existing Lean/Mathlib utilitie…

## 9e64d056b53992714f — Abbrev over notation for RW-Compatible Aliases When creating aliases for rw compatibility, prefer abbrev over notation.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `12732e8340e67882` Use namespace Over open When Defining Notation When creating notation within a module, prefer namespace blocks over open statements for defining local notation. Do: namespace CFG…
  - `67f855875c39d3f3` abbrev over def When No Theorems Attached For transparent definitions with no separate theorems, prefer abbrev over def — it becomes definitionally equal and more transparent. Ref…
- Negative examples:
  - `ef5a36af460ced6e` abbrev over notation for RW-Compatible Aliases When creating aliases for rw compatibility, prefer abbrev over notation. Do: abbrev foo := bar — works with rw Don't: notation ... :…
  - `2dc3c32ae3a63646` abbrev over notation for RW-Compatible Aliases When creating aliases, abbrev works with rw while notation does not. Do: abbrev foo := bar — rw-compatible Don't: notation ... := ..…

## f9a1a5134a944ad48f — Abbrev for Category Theory Notation Abbreviations Use abbrev (not def) for notation abbreviation helpers in category theory.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `df290ab8012c9ec3` abbrev for Category Theory Notation Abbreviations Use abbrev (not def) for notation abbreviation helpers in category theory. This signals that the definition is transparent and pu…
  - `35e7c168be0bbb14` Group Related Instance Declarations in namespace Hom When adding multiple related instances (e.g., Add, Sub, Neg, Zero, AddCommGroup) for a morphism type in category theory, group…
  - `2ff0dacb6cd407aa` abbrev classOf Use abbrev for lightweight notation rather than def. Reference (PR 10343):

## 3c0b8cf986e00a525a — Use notation only for common, well-established mathematical meanings. Do not reuse established symbols for non-equivalent objects; if the semantics differ, prefer an explicit definition or a clearly disambiguated notation.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2ed06d5ba70f79c7` Prefer Definitions Over Notation Notations are for common, well-established mathematical notation only. When a concept might need elaboration, pattern matching, or access to under…
  - `b092977736878a66` Match Established Precedence and Shape for Analogous Notation New notation that mirrors an existing family should copy the established parser shape and precedence. Do: Reuse prove…
- Negative examples:
  - `3dc1306d9a4b533d` Do Not Reuse Established Symbols for Non-Equivalent Objects Do: Pick notation that matches established mathematical semantics for the object being defined and use a disambiguating…

## d8995f2c5ce5af88df — Use Macro-Based Notation When Pretty Printing Fails Some notation declarations cannot round-trip through the pretty printer when dot notation or binder variables are involved.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `384cf0127678dffa` Rename Commands to Match Their Behavior When a command's behavior changes (e.g., a notation declaration becomes more expressive), rename the command to match the new behavior rath…
- Negative examples:
  - `fe1142c2a0b92554` Use Macro-Based Notation When Pretty Printing Fails Some notation declarations cannot round-trip through the pretty printer when dot notation or binder variables are involved. Do:…
  - `328c67a76fe78c0f` Use Namespace-Qualified Forms When Dot Notation Cannot Apply Dot notation is preferred when available, but some declarations cannot be called by dot notation due argument shape. D…

## 4f046348892eae1b01 — Mathlib.Lean — core-like internals

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f5e3caee9eab7949` Mathlib.Lean — core-like internals
  - `ac66c6d1b92514c7` Mathlib.Tactic.Core — shared tactic infrastructure
  - `cc35c0b6aeff181e` Mathlib.Lean vs Mathlib.Util vs Mathlib.Tactic.Core Place declarations by intended audience:

## bfd6eba15a782abc0d — Keep naming, notation, and namespace behavior conservative and predictable Follow existing Mathlib naming conventions and avoid introducing competing naming styles.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0e1136005c1f8de6` Follow the surrounding file’s conventions Match the local file’s established naming, notation, formatting, binder style, and proof style unless there is a clear reason not to. Do…
- Negative examples:
  - `03d703422d473943` Keep naming, notation, and namespace behavior conservative and predictable Follow existing Mathlib naming conventions and avoid introducing competing naming styles. Add notation o…
  - `1bf076c10480d58c` Use scoped or otherwise disambiguated notation When introducing notation that could clash with existing notation or concepts, avoid global ambiguous notation. Prefer `scoped notat…

## 2694551e35c1649439 — Document notation and syntax by meaning, not just parsing User-facing notation and syntax should explain what they mean mathematically, not only how they parse.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `9297fc52ddd72d34` Document notation and syntax by meaning, not just parsing User-facing notation and syntax should explain what they mean mathematically, not only how they parse. For unusual binder…
  - `899e4e3ae983ae01` Document notation in module docs and relevant declaration docs If a file introduces important notation or scoped notation, document it in a ` documentation NEW both
  - `824c0bd2c4594def` Notation Syntax Declarations Need Docstrings on the syntax When declaring notation syntax, the docstring should be on the syntax declaration itself since that's what users see on…

## 2cd678e9031c1ce1d1 — Do not rely on transitive imports Import modules directly for declarations, notation, attributes, tactics, or instances your file uses.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `3ac563e0d2cc68df` Minimize imports aggressively Import only the modules actually needed for the file’s declarations, notation, tactics, and instances. Remove unused or “just in case” imports, and p…
- Negative examples:
  - `a71b26c6243e0fdc` Do not rely on transitive imports Import modules directly for declarations, notation, attributes, tactics, or instances your file uses. This keeps the file robust when the depende…
  - `ffebd901fa07dba1` Keep foundational files dependency-light Do not add heavy imports or unrelated theory to early files such as `Defs`, `Basic`, notation, or utility modules. If a result needs stron…

## 0bf648b102448f214b — Anonymous functions Lean has several nice syntax options for declaring anonymous functions.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `d70b623716f0eac3` Anonymous functions Lean has several nice syntax options for declaring anonymous functions. For very simple functions, one can use the centered dot as the function argument, as in…
  - `c410f8ffdd2c7fb7` fun _ ↦ Over λx, ... for Constant Anonymous Functions Lean 4 style prefers fun _ ↦ ... over λx, ... for anonymous constant functions in both code and docstrings. Do: fun _ ↦ 1, fu…
  - `c688f49a677a46e0` Use · for simple anonymous functions: (· ^ 2)

## ee041877f36739eee6 — ∀ Reserved for Propositions; Π for Dependent Types In type signatures, ∀ should be reserved for propositions and Π for dependent function types.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2ee24d905de492a8` ∀ Reserved for Propositions; Π for Dependent Types In type signatures, ∀ should be reserved for propositions and Π for dependent function types. Do: Π i, s i or (i : ι) → s i for…
  - `c14cbcd0255c6d28` ∀ Reserved for Propositions; Π for Dependent Types In type signatures, ∀ should be reserved for propositions, Π (or explicit function type (i : ι) → s i) for dependent types. Do:…

## af9f4df3de6d41e82b — Variable {x} in Anonymous Implicit Block Use variable {x} in anonymous implicit blocks rather than top-level variable (x : M).

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ea460d72118d6995` variable {x} in Anonymous Implicit Block Use variable {x} in anonymous implicit blocks rather than top-level variable (x : M). Reference (PR 10080):
  - `cceb61709872de00` let goal ← getMainGoal in MetaM, Not let goal := ← getMainGoal In MetaM blocks, use let goal ← getMainGoal (with ←) rather than let goal := ← getMainGoal (with :=). The latter for…

## 003183fe989b3eb979 — Use Mathlib interval notation, not informal bracket notation Write intervals as `Ioo a b`, `Ioc a b`, `Ici a`, and so on, not `(a, b)` or `[a, ∞)`.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `b925d6d0f6609f93` Use Interval Notation (Iic, Iio, Icc) Over Explicit Set Builders In measure theory and analysis, prefer interval notation over explicit set comprehensions. Do: ∫⁻ x in Iic y, f x,…
- Negative examples:
  - `dc41e58cd2e79c1c` Use Mathlib interval notation, not informal bracket notation Write intervals as `Ioo a b`, `Ioc a b`, `Ici a`, and so on, not `(a, b)` or `[a, ∞)`. This avoids ambiguity and match…

## 6bf29caa4b5b28ad1c — Universe Variable Ordering for Ergonomic Explicit Instantiation Order universe variables to allow clean .{variable} syntax when explicitly instantiating.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `de32afe9f3d43449` Universe Variable Ordering for Ergonomic Explicit Instantiation Order universe variables to allow clean .{variable} syntax when explicitly instantiating. Reference (PR 10418, joel…
  - `a73fec28bde3a0b5` Universe Variable Hoisting for Adjacent Args When multiple universe variables appear in adjacent arguments, hoisting them to a single [u] can simplify signatures. Reference (PR 94…

## bbae15f9928168990a — Structure Update Notation When Possible When constructing or updating structures, use ..

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f6a4f876c956905d` Prefer .. Structure Update Notation When Possible When constructing or updating structures, use .. to fill remaining fields from an existing structure. Do: { toFun := f, .. toLine…
  - `73474932510b3e3e` Anonymous ⟨⟩ Constructor for Canonical Structures When constructing a canonical structure (like IntermediateField, Subalgebra) where all fields are inferable from the given data,…

## 515278255ae06e8201 — Section Grouping for Related New API Group related new API results in a named section block.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a71bb2ac3d8978cc` section Grouping for Related New API Group related new API results in a named section block. Reference (PR 9718, eric-wieser): "I think it would be reasonable to add section map a…
  - `e630e1abfd5f17a6` variable Block for Shared Theorem Arguments When a group of theorems share the same arguments, use a variable block in the section to deduplicate. Reference (PRs 9635, 9628, ocfna…

## acda1b0c1c78dcf051 — Prefer direct syntax over verbose encodings Use direct lambdas instead of `Function.const` when clearer, and use ordinary notation rather than low-level constants like `Nat.sub` or `Zero.zero` unless you specifically need them.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ad596385d2b299d7` Prefer direct syntax over verbose encodings Use direct lambdas instead of `Function.const` when clearer, and use ordinary notation rather than low-level constants like `Nat.sub` o…
  - `2065956331541f3f` Use standard binder notation Prefer ordinary binder notation such as `∀ x, P x` and `Π x, A x` over awkward arrow encodings like `(x : α) -> ...` when binders are clearer. code_st…

## ff8a76051bab2d1a7d — Pp_with_univ for Universe Lift Operations When defining a universe lift operation (like Cardinal.lift, Ordinal.lift), add the pp_with_univ attribute so that universe parameters are displayed explicitly in error messages and docs.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `663d2d926c1c21bb` pp_with_univ for Universe Lift Operations When defining a universe lift operation (like Cardinal.lift, Ordinal.lift), add the pp_with_univ attribute so that universe parameters ar…
- Negative examples:
  - `f000f96fe4cd6c2b` Explicit Universe Level Notation in Comments When a lemma involves universe lift operations, annotate the comment with explicit universe syntax to help readers. Do: Don't: Verbose…

## de520f05bfa0f50bf5 — Obtain with · Dot Notation for Multi-Case Robustness When destructing a hypothesis into multiple cases, use obtain with · bullets rather than chaining cases' or rintro without dot notation.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5f8cde13fa1f41ac` obtain with · Dot Notation for Multi-Case Robustness When destructing a hypothesis into multiple cases, use obtain with · bullets rather than chaining cases' or rintro without dot…
  - `94d1b5c18ec11802` Use Structured Syntax with · for induction and cases When using induction or cases tactics in new code, prefer the structured syntax with · (dot) rather than angle brackets or man…

## 906ee436fa43876d39 — Namespace-Accurate Placement Definitions about a concept belong in its namespace, not in a related utility namespace.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0b272d454b42b1cf` Namespace-Accurate Placement Definitions about a concept belong in its namespace, not in a related utility namespace. Reference (PR 9879, joelriou): "FintypeCat namespace (not Pre…
  - `9b61decf68c3d5b0` Real-Valued Functions Belong in Real Namespace Real-valued functions belong in Real namespace; NNReal-valued variants go in NNReal namespace. Reference (PR 9734, YaelDillies): "we…

## cf67894c4caf0a0069 — IterateFrobenius Complete API Complete iterateFrobenius API requires add/mul/1/0 each as a separate simp lemma.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4fb259f62890d660` iterateFrobenius Complete API Complete iterateFrobenius API requires add/mul/1/0 each as a separate simp lemma. Reference (PR 10016):
  - `c3ed088e4f5c5f84` Define Equivalence-Flavored Iso First for Better Simp Lemmas When creating isomorphisms, define the Equivalence-flavored iso first for better simp lemma generation. Reference (PR…

## ec7a827c0141173980 — If #find_home Is Inconclusive, Defer Specialized New Modules Sometimes placement exploration does not identify a clear canonical owner for a highly specialized helper family.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e108f07cb22cd0e6` If #find_home Is Inconclusive, Defer Specialized New Modules Sometimes placement exploration does not identify a clear canonical owner for a highly specialized helper family. Do:…
  - `d8f0e2d8170c037e` Use #find_home! for Lemma Placement Reference (PR 10146):

## 2e3973149936dedb98 — Fun_prop Collector File Placement fun_prop lemmas should be placed in collector files, not in the definition files.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9b789035e279886a` fun_prop Collector File Placement fun_prop lemmas should be placed in collector files, not in the definition files. Reference (PR 10364, urkud):
  - `006ae25f8e86b6d4` @[fun_prop] at Definition Sites @[fun_prop] attributes should be placed at definition sites (ContinuousAt/ContinuousOn definitions), not just at operation theorems. Reference (PR…

## 5f74e6d16f558cbe43 — Coordinate Placement for Related APIs When multiple PRs add related functions, coordinate to place them in the same file or adjacent files.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2af2bb16c990e673` Coordinate Placement for Related APIs When multiple PRs add related functions, coordinate to place them in the same file or adjacent files.
  - `f5d817f0d0a3b0ec` Use #find_home for Utility Placement Do: Run #find_home or equivalent import-graph checks before adding reusable declarations and place them in the highest canonical owning module…

## 3368283215f52164cf — Avoid Unnecessary @[inline] Attributes Most @[inline] annotations are unnecessary.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Negative examples:
  - `af1dabd387cab4ff` Avoid Unnecessary @[inline] Attributes Most @[inline] annotations are unnecessary. Use @[specialize] on key entry points instead. Do: @[specialize] on heapSort Don't: Blanket @[in…
  - `d2985dd090f7f4ed` Prefer the shortest unambiguous form that still reads idiomatically; avoid unnecessary qualification and elaboration scaffolding once the code is stable. Naming, Syntax, And Reada…

## 75bbd06d24611502b1 — A * b⁻¹ vs a / b in Names: Match the Algebraic Context Use a * b⁻¹ in lemma names and notation for groups; use a / b for fields.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5b22229c0c7ba249` a * b⁻¹ vs a / b in Names: Match the Algebraic Context Use a * b⁻¹ in lemma names and notation for groups; use a / b for fields. The notation choice should match the algebraic con…
  - `254d129912842e23` Dot Notation Name Inference Name lemmas to match what Lean 4 dot notation would infer. For example, MeromorphicOn.id works with dot notation. Reference (PR 9621, sgouezel): "With…

## e24f3c623bf3e2eadf — ↑ = Cast, Not coe The up-arrow means cast, not coe.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9f883a1c9eae263f` ↑ = Cast, Not coe The up-arrow means cast, not coe. Removing a @[coe] attribute leaves orphaned @[norm_cast]. Reference (PR 9834):

## d8e2de588a748941ba — _At Suffix for Pointwise Versions Use _At suffix for pointwise versions of properties.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e8874e037367c70a` _At Suffix for Pointwise Versions Use _At suffix for pointwise versions of properties. Reference (PR 10019):

## 08a5d9c797f88f345b — Write code in the local dialect mathlib expects, not a custom dialect that forces readers to decode each file anew.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `c7c0aced2fb2ce7f` Write code in the local dialect mathlib expects, not a custom dialect that forces readers to decode each file anew. Naming, Syntax, And Readability

## bd37bf0ec04e5fd93c — Whitespace and delimiters Lean is whitespace-sensitive, and in general we opt for a style which avoids delimiting code.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Negative examples:
  - `9b3fdded5fcd1915` Whitespace and delimiters Lean is whitespace-sensitive, and in general we opt for a style which avoids delimiting code. For instance, when writing tactics, it is possible to write…

## f54f9c4e6f1e8d5f10 — When Bundling/Unbundling, Explain Data Independence When choosing between bundled and unbundled structures, explain why the bundled version was chosen.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `79b54f3c834c88c5` When Bundling/Unbundling, Explain Data Independence When choosing between bundled and unbundled structures, explain why the bundled version was chosen. Do: "this way it's clear th…

## 6734b714f2989ee291 — Use ↦ (inserted as \mapsto) over λ in source code

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `828731e9f66f201b` Use ↦ (inserted as \mapsto) over λ in source code

## e0d5301321f0c7dbf8 — Use notation3 with Multiple scoped Declarations The notation3 command now supports multiple scoped declarations.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `881ffba6e415a8c3` Use notation3 with Multiple scoped Declarations The notation3 command now supports multiple scoped declarations. Use this for more expressive notation that opens multiple scopes.…

## 87f54534c0f3875a26 — Use `Type*` by default and keep universe polymorphism clean Prefer `Type*` or omitted universe annotations in ordinary developments.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `198d651714b0be87` Use `Type*` by default and keep universe polymorphism clean Prefer `Type*` or omitted universe annotations in ordinary developments. Introduce explicit universe parameters only wh…

## 7cd90668af1285fd5b — Use \sup Notation for Semilattice Union; Protect Named Aliases When a type has a natural semilattice structure, consider making it a Sup (or Inf) instance with \sup notation.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a1c42c2cf79cd788` Use \sup Notation for Semilattice Union; Protect Named Aliases When a type has a natural semilattice structure, consider making it a Sup (or Inf) instance with \sup notation. If k…

## 74a554ecc261cd5fb5 — Use Set.range Matrix.scalar for Scalar Matrix Membership When expressing that a matrix is a scalar matrix (a multiple of the identity), use Set.range Matrix.scalar to express the set of all scalar matrices.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fe18d0f5166fdf40` Use Set.range Matrix.scalar for Scalar Matrix Membership When expressing that a matrix is a scalar matrix (a multiple of the identity), use Set.range Matrix.scalar to express the…

## 50b782a4ea31a9b95a — Use LinearIndependent Notation ![x, y] in Proofs When stating linear independence of a pair of vectors, the ![x, y] notation is preferred for readability.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bdd2327a0a65f3a7` Use LinearIndependent Notation ![x, y] in Proofs When stating linear independence of a pair of vectors, the ![x, y] notation is preferred for readability. Do: LinearIndependent 𝕜…

## 8a0a0819aaba5857f2 — Uniform Asymptotics Docstring Template Uniform-on-set lemmas should follow the standard mathlib docstring template for uniform asymptotics.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dc488cf74600fea0` Uniform Asymptotics Docstring Template Uniform-on-set lemmas should follow the standard mathlib docstring template for uniform asymptotics. Reference (PR 10345):

## 89d2151d6eb168c67c — Unicode usage Use special Unicode characters, especially [mathematical symbols](https://en.wikipedia.org/wiki/Mathematical_operators_and_symbols_in_Unicode) where they help develop good notation and improve readability.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `2228ce8c1ace0c13` Unicode usage Use special Unicode characters, especially [mathematical symbols](https://en.wikipedia.org/wiki/Mathematical_operators_and_symbols_in_Unicode) where they help develo…

## d7cbcdd77483d77006 — Treat surface syntax choices as review-worthy only when they affect semantics, maintainability, or house style.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `280a6b4c3bcaf142` Treat surface syntax choices as review-worthy only when they affect semantics, maintainability, or house style. Naming, Syntax, And Readability

## 99a50565bfd08b207f — Structured Objects Get Their Own Namespace Mathematical structures (e.g., CNF, Polynomial) get a namespace.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fb36cac2e1ef2f82` Structured Objects Get Their Own Namespace Mathematical structures (e.g., CNF, Polynomial) get a namespace. Accessors become dot-notation methods. This modularizes the library. Do…

## 0a7c9ff854058a1de9 — SpecificGroups Is for Concrete Constructions, Not General Theory SpecificGroups and similar "specific" directories are for concrete named group constructions (e.g., DihedralGroup, QuaternionGroup), not for general algebraic constructions.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9aa4d3a15fce9ce5` SpecificGroups Is for Concrete Constructions, Not General Theory SpecificGroups and similar "specific" directories are for concrete named group constructions (e.g., DihedralGroup,…

## fd6ab8fec24e392c76 — Scope Unavoidable Overloaded Constructor Notation If historical compatibility requires overloaded constructor-like notation, keep it scoped.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b44ffefba55f9eb4` Scope Unavoidable Overloaded Constructor Notation If historical compatibility requires overloaded constructor-like notation, keep it scoped. Do: Put overloaded constructor notatio…

## 2e37a666ed8e0d4c54 — Preserve Symmetry Across Parallel API Families When one side of a paired API family is refactored, keep the sibling family aligned.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d986ade52b423c4f` Preserve Symmetry Across Parallel API Families When one side of a paired API family is refactored, keep the sibling family aligned. Do: Refactor both parallel families in the same…

## 51ecb0bac4b3365467 — Prefer Typeclass-Dispatched Overloads Over Forked Symbol Families When one notation should work across multiple container families, dispatch through typeclasses.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8eda989822721b4e` Prefer Typeclass-Dispatched Overloads Over Forked Symbol Families When one notation should work across multiple container families, dispatch through typeclasses. Do: Use one overl…

## d21fcf7870b84ba706 — Prefer Set-Structured Domain Parameters When a theorem domain is naturally a subset with closure properties, represent it as a Set plus membership hypotheses.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7c462ff75c4cb2f6` Prefer Set-Structured Domain Parameters When a theorem domain is naturally a subset with closure properties, represent it as a Set plus membership hypotheses. Do: Use a parameter…

## d61df3679b5f698653 — Prefer Dot-Notation Functor Mapping APIs Functor mapping calls should use the canonical object-oriented call shape once available.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c76abd072b33290f` Prefer Dot-Notation Functor Mapping APIs Functor mapping calls should use the canonical object-oriented call shape once available. Do: Use forms like F.mapCone c and F.mapCocone c…

## 54f099c7aa87781dde — Over Classical to Avoid Unwanted DecidableEq Use classical!

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `7993a0942214f494` Classical! Over Classical to Avoid Unwanted DecidableEq Use classical! instead of classical when the goal doesn't need DecidableEq instances. Rationale: classical pulls in all Dec…

## 8cc630e88ec5c8df80 — Operator-Like Syntax Uses Operator Declarations When syntax is a true unary or binary operator, declare it with prefix or infix forms.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1b967308f512ba55` Operator-Like Syntax Uses Operator Declarations When syntax is a true unary or binary operator, declare it with prefix or infix forms. Do: Use prefix:max / infix declarations for…

## ccb24e59ef329db8c3 — No Thin Wrapper Definitions A definition that is just a simple composition of existing APIs is not automatically worth adding.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f92350e46e7beea0` No Thin Wrapper Definitions A definition that is just a simple composition of existing APIs is not automatically worth adding. Do: Inline f.mergeWith (fun _ => (.+.)) g at use sit…

## c1284514c568673180 — More General Versions Preferred When Available

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3d64cc1a70f8ca24` More General Versions Preferred When Available Reference (PR 10146):

## f7680d9f3b6ee9faf6 — Mathlib.Util — general metaprogramming helpers

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bb7dbd1ea7ad4919` Mathlib.Util — general metaprogramming helpers

## 8196e709364dc1bb59 — Match Lemma Wording Between Mathlib3 and Mathlib4 When the same lemma is ported, keep the wording consistent.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `00ef460422a4846a` Match Lemma Wording Between Mathlib3 and Mathlib4 When the same lemma is ported, keep the wording consistent. Do: "A continuous injective map" vs "An injective continuous map" — m…

## 6475d246d6b7f82dbf — Map_rel_iff' Inside OrderIso Definition OrderIso-valued definitions should carry the map_rel lemma as a struct field rather than a separate theorem.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f309189a6b87935c` map_rel_iff' Inside OrderIso Definition OrderIso-valued definitions should carry the map_rel lemma as a struct field rather than a separate theorem. Reference (PR 9860, YaelDillie…

## 3f102255570a94a0bf — Keep proofs maintainable and robust Prefer direct, modular proofs over brittle cleverness or dependence on accidental elaboration behavior.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `02c63193a25a30f9` Keep proofs maintainable and robust Prefer direct, modular proofs over brittle cleverness or dependence on accidental elaboration behavior. Add explicit type annotations when need…

## da33e56a06a24ee7c6 — Keep Porting Shorthand Notation Local and Hygiene-Safe Use local notation3 inside the exact section that needs temporary shorthand notation, and write parenthesized forms such as (F).map when dot parsing is ambiguous.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `466a63c00ee0ab01` Keep Porting Shorthand Notation Local and Hygiene-Safe Do: Use local notation3 inside the exact section that needs temporary shorthand notation, and write parenthesized forms such…

## 59614554e2d9522573 — Keep Optional Pretty-Printer Notation Behind Explicit Scope Alternative notation styles should be opt-in.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `0dc60167bc27a3e0` Keep Optional Pretty-Printer Notation Behind Explicit Scope Alternative notation styles should be opt-in. Do: Expose optional pretty-printing forms behind open scoped .... Don't:…

## 80e4c2d2e5008c41bc — Keep Notation Tokens Layout-Neutral Notation tokens should describe syntax, not visual padding.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `aabd23ab798607a3` Keep Notation Tokens Layout-Neutral Notation tokens should describe syntax, not visual padding. Do: Keep notation token strings delimiter-focused and let formatter and pretty-prin…

## 926ad52f80c4c1dee0 — Keep Backend Notation Out of User-Facing Surface Expose the standard surface form, not the internal macro backend.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e72f18e6fd7cec2a` Keep Backend Notation Out of User-Facing Surface Expose the standard surface form, not the internal macro backend. Do: Use ∀ᵉ syntax only as a backend for other macros, expose ∀ t…

## cb7ee25359c67d8a92 — Interpret type-directed rewrite notation from the expected type For notation such as `↧`, determine its meaning from the expected type.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d45859859f1aebb9` Interpret type-directed rewrite notation from the expected type For notation such as `↧`, determine its meaning from the expected type. Inspect the target, identify the relevant c…

## 0325f5bc4cd4762284 — Iff.rfl over Alpha-Rewriting For membership lemmas in order structures, x ∈ S.op ↔ x.unop ∈ S := Iff.rfl is preferred over explicit rewrite.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8ad7ce719fe14c5f` Iff.rfl over Alpha-Rewriting For membership lemmas in order structures, x ∈ S.op ↔ x.unop ∈ S := Iff.rfl is preferred over explicit rewrite. Reference (PR 9860, YaelDillies):

## b6edc4855fd128a52a — Icc 0 1 Without Explicit Type Annotation Icc 0 1 (Lean infers ℝ) preferred over Icc (0 : ℝ) 1.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `38b5edab0362a3d7` Icc 0 1 Without Explicit Type Annotation Icc 0 1 (Lean infers ℝ) preferred over Icc (0 : ℝ) 1. Reference (PR 9873, Parcly-Taxel):

## e56619c5852a224300 — Give ENat Quantities Named Finite/Infinite Predicates For ENat-valued invariants, raw checks like x ≠ ⊤ and x < ⊤ are easy to mix up and reduce readability.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `74e1a2956f2767cc` Give ENat Quantities Named Finite/Infinite Predicates For ENat-valued invariants, raw checks like x ≠ ⊤ and x < ⊤ are easy to mix up and reduce readability. Do: Introduce named pr…

## c3eb112defe88c19c2 — Follow the surrounding mathlib or project naming family before inventing a new local scheme.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `71d13eb0181f7e68` Follow the surrounding mathlib or project naming family before inventing a new local scheme. Naming, Syntax, And Readability

## 2e373bdc717a54e301 — Flat Over Nested Folder Structure Prefer Topology.MetricSpace.Thickening over Topology.MetricSpace.HausdorffDistance.Thickening.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f87297ed3c3be933` Flat Over Nested Folder Structure Prefer Topology.MetricSpace.Thickening over Topology.MetricSpace.HausdorffDistance.Thickening. Reference (PRs 9806, 9811, YaelDillies):

## b606d380c85562bbf5 — Fix Shared Notation Infrastructure Before Per-Notation Workarounds Fix shared notation command behavior when many notations depend on it.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1bdba2a9b285921f` Fix Shared Notation Infrastructure Before Per-Notation Workarounds Do: Fix shared notation command behavior when many notations depend on it. Don't: Replace each notation with ver…

## 426d2026f33d2870cc — Finset ι Is More General Than Fintype ι When Finiteness Is Already Known When a result assumes a set/index type is finite, prefer Finset ι (which gives direct API access) over Set.Finite ι (which requires going through Set.Finite interface…

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b99466b70fa79ba7` Finset ι Is More General Than Fintype ι When Finiteness Is Already Known When a result assumes a set/index type is finite, prefer Finset ι (which gives direct API access) over Set…

## 114c006b4f95a097bc — File-with-Single-Import = Wrong Module Boundary A file with only one import signals wrong module boundaries — consider merging rather than further splitting.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `70b659fec79b70af` File-with-Single-Import = Wrong Module Boundary A file with only one import signals wrong module boundaries — consider merging rather than further splitting. Reference (PR 9815, Y…

## 10f798435dc7809f0a — Export Main Results Outside Implementation Namespaces Keep proof-engineering helpers inside local implementation namespaces and place externally reused theorems and instances in the canonical public namespace.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `99c046e8853a4c9d` Export Main Results Outside Implementation Namespaces Do: Keep proof-engineering helpers inside local implementation namespaces and place externally reused theorems and instances…

## ec1528b8a7334e0891 — Explicit Universes for Structures to Avoid Bad Universe Levels When structures involve quotients or nested types, explicit universe annotations may be needed.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `26cc4e45b31d174b` Explicit Universes for Structures to Avoid Bad Universe Levels When structures involve quotients or nested types, explicit universe annotations may be needed. Do: Make universe va…

## ecd35fcec8c495fa25 — ENNReal ⊤ → ∞ Unicode Normalization Mathlib4 systematically uses ∞ (U+221E) instead of ⊤ (U+22A5) for the ENNReal top element.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `220df75e3ffe0c80` ENNReal ⊤ → ∞ Unicode Normalization Mathlib4 systematically uses ∞ (U+221E) instead of ⊤ (U+22A5) for the ENNReal top element. Reference (PRs 9511, 9541):

## a3fab4c9ada54913fe — Drop redundant namespace qualifiers If a namespace is already open or you are already inside it, omit unnecessary qualification.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `320c32dbb13ca317` Drop redundant namespace qualifiers If a namespace is already open or you are already inside it, omit unnecessary qualification. Keep qualification only when it helps disambiguate…

## b00be970df27ace9df — Don't Stack Porting PRs on Outdated Mathport When porting files that depend on mathlib4 changes, rebase on the latest mathport output.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `4aa7722a31e9ab52` Don't Stack Porting PRs on Outdated Mathport When porting files that depend on mathlib4 changes, rebase on the latest mathport output. Rationale: Stacked PRs on old mathport miss…

## 457b0c6e1362e55916 — Do Not Overload Core Constructor Notation on Unrelated Types Core constructor notation should keep its native pattern-matching behavior.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `633382275303b802` Do Not Overload Core Constructor Notation on Unrelated Types Core constructor notation should keep its native pattern-matching behavior. Do: Use dedicated constructors or notation…

## e2ba54bce06c7b0e0d — Delete Dead Shim Files Dead shim files should be deleted after distributing @[fun_prop], not deprecated.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0a2bcc87aa89f485` Delete Dead Shim Files Dead shim files should be deleted after distributing @[fun_prop], not deprecated. Reference (PR 10488):

## e02c5192ea946658fd — Define Reusable Notation as Scoped Notation in the Owning Module Reusable notation should be defined once at its API owner and imported by scope.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `eada17db97af85c7` Define Reusable Notation as Scoped Notation in the Owning Module Reusable notation should be defined once at its API owner and imported by scope. Do: Define reusable notation as s…

## ab22c36189cbacb672 — Common Patterns Dual/involutive patterns — use @[simps] on Dual definitions.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e680036a1c938e3b` Common Patterns Dual/involutive patterns — use @[simps] on Dual definitions. Instance composition: OfNat lemmas: Use existing APIs rather than rebuilding proofs. psum (power sum)…

## 0ab48688d6c423c629 — Characters which change text direction invisible characters (except spaces and newlines) characters which modify other characters

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `15e8c83529194cf3` characters which change text direction invisible characters (except spaces and newlines) characters which modify other characters

## 19fefbeff574b5fee4 — Avoid Variant Proliferation Without Proven Need Small theorem variants multiply API cost quickly.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `54c0559fae0544c1` Avoid Variant Proliferation Without Proven Need Small theorem variants multiply API cost quickly. Do: Add a new variant only when it removes recurring boilerplate in real downstre…

## b3be223dd876a27cf7 — Avoid Redundant Locale Openings in Lean 4 Namespace openings should not duplicate locale state that Lean 4 already provides.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `550088e3c17cdc65` Avoid Redundant Locale Openings in Lean 4 Namespace openings should not duplicate locale state that Lean 4 already provides. Do: Use namespace openings that already expose the nee…

## 951568d18e69f07ad3 — Avoid Over-Engineering in Refactors When refactoring, do not add complexity that wasn't there.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `a2323f25818f5f28` Avoid Over-Engineering in Refactors When refactoring, don't add complexity that wasn't there. Delete unused code rather than moving it.

## 3efc28213824f26550 — Avoid One-Off Pseudo-Namespaces Do not create namespace-like name prefixes for a single declaration when there is no stable corresponding API namespace.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: `b31f2555711fff823a`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `028b04d0e4409ccf` Avoid One-Off Pseudo-Namespaces Do not create namespace-like name prefixes for a single declaration when there is no stable corresponding API namespace. Do: Use canonical owner na…

## bebc5853106d1dcac2 — Abbrev for Thin Type Aliases with Explicit Parameters When a type alias takes an explicit parameter to make the context clear (like Set.incl s from Subtype.val), use abbrev rather than def.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c4badb6a5aa52f22` abbrev for Thin Type Aliases with Explicit Parameters When a type alias takes an explicit parameter to make the context clear (like Set.incl s from Subtype.val), use abbrev rather…

## 7a10d11d532f514808 — @[pp_dot] Can Create Pretty-Printing Ambiguities The @[pp_dot] attribute can cause pretty-printing ambiguities, especially with Homeomorph.toEquiv.symm.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `16a944396ef54ae3` @[pp_dot] Can Create Pretty-Printing Ambiguities The @[pp_dot] attribute can cause pretty-printing ambiguities, especially with Homeomorph.toEquiv.symm. Do: Test @[pp_dot] for amb…

## 23da16632eace2c0d1 — $ Deprecated; Use <| Instead In new code, use <| (function application operator) rather than $ (legacy forward application).

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `78c9f72899b75094` $ Deprecated; Use <| Instead In new code, use <| (function application operator) rather than $ (legacy forward application). <| has better precedence and is the current mathlib co…

## 2966a3d8785826ce90 — Set_option quotPrecheck false in Notation Workaround When Lean 4's notation parser (quotPrecheck) rejects valid notation due to parser limitations, use set_option quotPrecheck false in as a local workaround.

- Severity: `may`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7b9d46b2872564cc` set_option quotPrecheck false in Notation Workaround When Lean 4's notation parser (quotPrecheck) rejects valid notation due to parser limitations, use set_option quotPrecheck fal…
  - `978017718675f938` set_option quotPrecheck false in — Local Notation Parser Workaround When Lean's notation parser (quotPrecheck) rejects valid notation due to parser limitations, use set_option quo…

## 3ad9cd8d735188c9e7 — Thread Precedence Through Parser and Macro Expansions When notation supports optional precedence, carry that annotation through every syntax and macro branch.

- Severity: `may`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `74b49ef880ab2723` Thread Precedence Through Parser and Macro Expansions When notation supports optional precedence, carry that annotation through every syntax and macro branch. Do: Propagate preced…

## 94858a748dc72cf158 — Normal forms Some statements are equivalent.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `16862b2a468c87f0` Normal forms Some statements are equivalent. For instance, there are several equivalent ways to require that a subset s of a type is nonempty. For another example, given a : α, th…

## afe38b1b3b318fc809 — New Behavior Branches Need Usage Justification If a tactic path adds complexity but may not be used in practice, provide evidence of actual usage before merging it as surface behavior.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1913679f4b6ba951` New Behavior Branches Need Usage Justification If a tactic path adds complexity but may not be used in practice, provide evidence of actual usage before merging it as surface beha…

## eb87a58c6b281cf2c1 — Isolate Niche Extensions from Core Definition Modules Put optional or rarely used extension instances in dedicated adjacent modules and import them through aggregators.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1542ba1d68c7b8a1` Isolate Niche Extensions from Core Definition Modules Do: Put optional or rarely used extension instances in dedicated adjacent modules and import them through aggregators. Don't:…

## 0583e5408c29f512e0 — Document new public declarations when the docstring adds real value Add `/-- ...

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0b5c0b0cfa9cd6b0` Document new public declarations when the docstring adds real value Add `/-- ... -/` docstrings to new public, user-facing declarations: definitions, structures, classes, importan…

## 495f4ddef5fc2ddd5c — Delimit Nested Tactic Syntax Explicitly Use explicit parser delimiters such as colGt tacticSeq or bracketed tactic blocks for tactic combinators that accept a trailing tactic sequence.

- Severity: `may`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9581ac5e6c2e25cf` Delimit Nested Tactic Syntax Explicitly Do: Use explicit parser delimiters such as colGt tacticSeq or bracketed tactic blocks for tactic combinators that accept a trailing tactic…

## 401f25ffabc711e7d3 — Compound Instance Names: Exact Assumption Wording Matters Compound instance names are acceptable but exact assumption wording matters for predictability.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e3bf0b58d49278c0` Compound Instance Names: Exact Assumption Wording Matters Compound instance names are acceptable but exact assumption wording matters for predictability. Reference (PR 10376, sgou…

## 39e0bafcfb3b06e964 — Bridging Lemmas: Module Placement Design Smell When a lemma bridges two modules and neither can import the other, it's a design smell for module organization.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `24f0e3feceedc952` Bridging Lemmas: Module Placement Design Smell When a lemma bridges two modules and neither can import the other, it's a design smell for module organization. Reference (PR 10303):

## b976f317d48bfdaf77 — Abbrev = @[reducible] def + @[inline]; Cannot Be Recursive Technical distinction: abbrev silently adds @[inline] and cannot be recursive; @[reducible] def has neither property.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b84e53ee025a1835` abbrev = @[reducible] def + @[inline]; Cannot Be Recursive Technical distinction: abbrev silently adds @[inline] and cannot be recursive; @[reducible] def has neither property. Re…

