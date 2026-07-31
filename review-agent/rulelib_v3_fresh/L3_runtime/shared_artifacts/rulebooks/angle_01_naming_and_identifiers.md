# Angle 01 Rulebook — Naming And Identifiers

Frozen output from `l2_consolidator_v2`.

## 0d4683ea1b39260d3f — Use `comp` consistently for composition lemmas If a statement is about composition, include `comp` in the name and place it to reflect the composition order in the statement.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 9
- Conflicts: `a14a8596529693cbc3`
- Rationale: Merged 9 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `4b201e4f11623ac0` Use `comp` consistently for composition lemmas If a statement is about composition, include `comp` in the name and place it to reflect the composition order in the statement. Do n…
  - `28df9d26dec5b050` Name monotonicity lemmas consistently Use `Monotone`, `Antitone`, `StrictMono`, and `StrictAnti` for properties, and theorem-name patterns like `_mono`, `_monotone`, or `.mono` ac…
  - `0a07b7ad3921ada9` Mention only essential hypotheses in theorem names Include assumptions in the name only when they distinguish the lemma from nearby variants, such as `_of_isUnit`, `_of_surjective…
- Negative examples:
  - `94146f63946334b8` Use Surface Operators in Public Lemma Statements Do: Prefer statement forms like (m ^ n : ℕ) in public lemmas about exponentiation. Don't: Expose workaround-only operator internal…
  - `cdc7216dc20b7cff` Reflect Inequality Direction in Names Lemmas about < equivalences should include lt in the name, not ne. Do: forall_lt_iff_eq_bot Don't: forall_ne_iff_eq_bot

## 2bb720016e7d99770d — Explicit Universe Name u Over Type* When a universe must be explicit, use the named form u rather than Type*.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 9
- Conflicts: none
- Rationale: Merged 9 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `61ebbc3e89fb9ca0` .{v, v'} for Explicit Universe Parameters When a definition needs multiple universe levels explicitly written, prefer the .{v, v'} shorthand over the verbose Type u form. Do: .{v,…
  - `abb756d0ca4c7ca6` Type* over Type _ Prefer Type* (explicit universe) over Type _ (implicit). Reference (PR 10000):
  - `bf90039d6950439d` Use Explicit Named Universe Parameters Over Type _ / Type* Named explicit universe parameters are preferred over anonymous Type _ or implicit Type* annotations. Do: variable (R :…
- Negative examples:
  - `5adf4ac8784c79d4` Explicit Universe Name u Over Type* When a universe must be explicit, use the named form u rather than Type*. Do: variable {u : UniverseLevel} or explicit u in signatures Don't: T…

## 935ff2c7fcdcf6ba40 — Of_lt Suffix for Strict Inequality Variants Strict inequality variants of lemmas should use the of_lt suffix, following the established le_of_lt / of_lt naming symmetry.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d028232da00b2ccb` of_lt Suffix for Strict Inequality Variants Strict inequality variants of lemmas should use the of_lt suffix, following the established le_of_lt / of_lt naming symmetry. Do: posit…
  - `93833a5ddb5c2135` _inj Suffix for Operation Injectivity Lemmas When a lemma states that an operation (e.g., transpose, conjTranspose) is injective, use the _inj suffix following the established pat…
  - `831c7abd9785bdfe` _surjective Suffix for Surjective Variants Surjective variants of constructions should use the _surjective suffix. Do: of_surjective — follows the established suffix convention Do…

## 12f23834e190b7b0ec — Use words like `zero`, `one`, `top`, and `bot` in names Prefer identifier words over numerals or symbols in declaration names, such as `map_zero`, `pow_two`, and `eq_top_iff`.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `e78c213e3c1a8a4b` Use words like `zero`, `one`, `top`, and `bot` in names Prefer identifier words over numerals or symbols in declaration names, such as `map_zero`, `pow_two`, and `eq_top_iff`. Avo…
  - `726080764a9231c8` Prefer American English and usually ASCII in identifiers Use American spellings in declaration names, and prefer ASCII unless a non-ASCII form is already established. For example,…
  - `b10248608d05baad` Numeric Literals: one/two_inv over 1/2 in Names Prefer word-based names like one, two_inv over numeric literals 1, 2 in lemma names. Reference (PR 9734, kim-em+dupuisf): "half by…
- Negative examples:
  - `b30faae30ca8007d` Keep Sequence Accessor Family Tokens Consistent Do: Keep theorem names and parameter names in one accessor family such as get? or nth within the same declaration. Don't: Mix get?…

## a14a8596529693cbc3 — Use `_iff` only for actual `↔` lemmas If the statement is an equivalence, use an `_iff` name; if it is not, do not.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: `0d4683ea1b39260d3f`
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `a5a5a7ce8a6aa995` Include Statement Variable Names When a lemma's statement uses a distinctive variable name (e.g., encard), that name must appear in the lemma identifier for searchability. Do: enc…
  - `75d92e67f843bcae` Name Lemmas by Actual Operation, Not Surface Coercion Reference (PR 10252):
- Negative examples:
  - `7362ff32070b183e` Use `_iff` only for actual `↔` lemmas If the statement is an equivalence, use an `_iff` name; if it is not, do not. When useful, follow the `lhs_iff_rhs` pattern. naming COVERED b…
  - `d2922c0171338641` Avoid Embedding Hypothesis Variable Names as Semantic Tokens When a lemma's statement uses distinctive hypothesis names, the lemma name should capture the *semantic property*, not…
  - `e515943f9b03af72` Avoid .symm Attribute Names When No Such Attribute Exists When a lemma states commutativity without invoking a .symm attribute, name it after the actual property rather than using…

## 032e83b27abf59c8fe — Match cast_eq_zero Naming with cast Prefix for New Lemmas When adding a new lemma about casting a natural number to a ring, use the cast prefix to match cast_eq_zero.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `27522c5b8d2e5080` Match cast_eq_zero Naming with cast Prefix for New Lemmas When adding a new lemma about casting a natural number to a ring, use the cast prefix to match cast_eq_zero. Do: theorem…
  - `ed8144893c465a0a` coe_ Prefix for Coercion Projection Lemmas Use coe_ prefix for coercion projection lemmas. Reference (PR 10016):
  - `b73e55a197ba3f44` num_eq_zero Follows cast_eq_zero Pattern for ℚ Lemmas When adding a lemma about the numerator of a rational number equaling zero, use the num_eq_zero name to parallel the cast_eq_…

## 22fe58518a921d6b80 — Use established category names and abbreviations For bundled categories, use the standard short name if one already exists (`Grp`, `Ring`, `Top`, ...); otherwise use the structure name with `Cat`.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `bd040fa765e11e0d` Use established category names and abbreviations For bundled categories, use the standard short name if one already exists (`Grp`, `Ring`, `Top`, ...); otherwise use the structure…
  - `def676426fe54bda` Brevity in Naming: Prefer Shorter Names When Equally Clear When a short name and a long name describe the same concept equally well, prefer the shorter name. Do: CoversTop — conci…
  - `3cfabcedec53b3b9` Category Wrapper Names Must Disambiguate from Structure Names When a bundled category wraps an existing structure, make the category name visibly distinct. Do: Use a suffix such a…
- Negative examples:
  - `af288c633a67a6e0` Category Names Use Cat Suffix Bundled category wrappers use Cat suffix. Do: ModuleCat, AlgebraCat, SemiRingCat Don't: Module, Algebra (when referring to the category, not the unde…
  - `12094961383bf5c3` Avoid Abbreviations Unless Widespread Do not introduce new abbreviations. Use full words. Do: LocalDecl, sublist Don't: LDecl, subList (unless already established)

## 8662295da836657ee5 — Capitalization | Category | Convention | Example | |----------|------------|---------| | Props (predicates, Type*) | snake_case | Set.Subsingleton | | Types / Sort | UpperCamelCase | Set.Union, QuotientGroup | | Functions returning Props |…

- Severity: `must`
- Scope: `general`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `70d99b17fe3aa049` Capitalization | Category | Convention | Example | |----------|------------|---------| | Props (predicates, Type*) | snake_case | Set.Subsingleton | | Types / Sort | UpperCamelCas…
  - `9eac6555b0bc793a` 大小写分类型： Props / predicates / 返回 Prop 的函数 → snake_case Types / Sort / 返回 Type 的函数 → UpperCamelCase 例外：数学符号 ∃ ⊓ ∘ ₓ ⊤ ⊥ ↥ 等可用于 lemma names
  - `532f3027d5acab2e` 与官方冲突的 SKILL.md 规则（需修正） 以下 SKILL.md 规则与官方规则矛盾，已在 SKILL.md 中修正： | SKILL.md 规则 | 官方规定 | 冲突说明 | |-------------|---------|---------| | "Multi-word identifiers: snake_case for ALL" | T…

## f1c417daaac9647462 — Recursor Hypothesis Names Must Match Constructor Semantics When refactoring custom recursors and induction helpers, use branch names that match the actual constructor behavior.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0312802e3872672b` Recursor Hypothesis Names Must Match Constructor Semantics When refactoring custom recursors and induction helpers, use branch names that match the actual constructor behavior. Do…
  - `848d08ba050c44ea` Name Rewrite Lemmas by the Intended Normal Form Direction Do: Choose lemma names that match the preferred simplification direction, for example foo_eq_bar when rewriting goals tow…
- Negative examples:
  - `4bbae0e5293a2d37` a * b⁻¹ vs a / b in Names: Match the Algebraic Context Use a * b⁻¹ in lemma names for groups; use a / b for fields. Do not mix contexts. Do: Group lemma uses * and ⁻¹; field lemma…

## d591e20704aa678a9f — Use Backticks for Lean Identifiers in Docstrings When referencing a Lean identifier in a docstring, wrap it in backticks so it renders as code and links correctly in generated docs.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: `27c5ee6f14e0ef8857`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0cb2965de47dbc5f` Use Backticks for Lean Identifiers in Docstrings When referencing a Lean identifier in a docstring, wrap it in backticks so it renders as code and links correctly in generated doc…
  - `06b8da2d8c56a368` Docstring Spelling Must Match the Lean Identifier It Documents When a docstring refers to a Lean identifier or notation, the spelling in the docstring must exactly match the ident…

## 13127acb3479ab5028 — No .carrier; Use Coercion to Set Instead Never use .carrier to access the underlying set of a structure — use the coercion to Set instead.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0482417716f42056` Structure Fields: PascalCase for Prop and Type Fields When defining structures whose fields include Prop or Type values (such as carrier sets or underlying types), name those fiel…
- Negative examples:
  - `f7e97891435bb02e` No .carrier; Use Coercion to Set Instead Never use .carrier to access the underlying set of a structure — use the coercion to Set instead. Reference (PR 9718, eric-wieser): "you s…

## c2fef78a020f8305ac — Name explicit instances with the `inst` prefix If an instance needs an explicit name, start it with `inst...`, and do not use `inst` for non-instances.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: `60229c9062dcc58236`
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `61122eb3f412c348` Name explicit instances with the `inst` prefix If an instance needs an explicit name, start it with `inst...`, and do not use `inst` for non-instances. If the instance will never…
  - `0bf3d6d5cc41aa67` Add protected to Instance Names to Avoid Name Clashes Instance names that might conflict with other instances should be marked protected. Do: protected def instInfiniteProdComm :…

## bced7f8bfb6385e3f1 — Do Not Expose Mathport Artifact Suffixes in New Names Names like _x / ₓ are migration artifacts.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `30113f34be6492d3` Do Not Expose Mathport Artifact Suffixes in New Names Names like _x / ₓ are migration artifacts. Do not introduce them as new declaration names. Do: Rename to idiomatic Lean names…
  - `e368835807bd40e5` Theorem Names Must Be Discoverable Theorem names should be discoverable — avoid internal variable names like bounded as lemma names. Reference (PR 9943, alexjbest):

## 4b71abdc5db6775cb7 — Centralize Shared Utility Imports Move commonly-used utility imports (e.g., Mathport.Rename, Tactic.SimpTrace) into a single low-level file (e.g., Logic.Basic) to keep leaf files clean.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a35c7cddb7ece1ca` Centralize Shared Utility Imports Move commonly-used utility imports (e.g., Mathport.Rename, Tactic.SimpTrace) into a single low-level file (e.g., Logic.Basic) to keep leaf files…
  - `543d0050a1422054` Every New Import Needs Concrete Usage Justification Each added import must correspond to declarations used in the file. Do: Keep a new import only when specific required identifie…

## 0a3f51240fe64f63e4 — Audit Mechanical Renames for Semantic Drift Bulk rename passes must be followed by statement-level checks.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e8aef0e037d1e543` Audit Mechanical Renames for Semantic Drift Bulk rename passes must be followed by statement-level checks. Do: Verify renamed declarations still express the intended theorem and n…
  - `cfa303035903f6d7` Rename Tokens Only When the Statement Uses That API Token-level rename passes must track the lemma statement, not just nearby implementation details. Do: Rename to ...intCast... o…

## 4ba649efd6885f23d6 — Universe Polymorphism for Typeclass-Directed Definitions When a definition is directed by a typeclass (e.g., Arity), universe polymorphism may be needed for it to work as a drop-in replacement.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `059f592e85a3896a` Universe Polymorphism for Typeclass-Directed Definitions When a definition is directed by a typeclass (e.g., Arity), universe polymorphism may be needed for it to work as a drop-i…

## b3f63559d2dab2a662 — Type Variable Letters Must Match Actual Structure Binder letters should reflect the structure available on that type, not a nearby naming habit.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `76e6394ca2e7607d` Type Variable Letters Must Match Actual Structure Binder letters should reflect the structure available on that type, not a nearby naming habit. Do: reserve space-style letters li…

## d7296f1e38e67d3d65 — Terminology Must Be Technically Correct Names must not imply a concept stronger than what the code actually implements.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b82918850c8ca2a5` Terminology Must Be Technically Correct Names must not imply a concept stronger than what the code actually implements. Do: Telescope only for actual telescope sequences of binder…

## 4634abbb0697124062 — Protect Function.Commute to Avoid Ambiguous Overloads When Function.Commute is opened alongside a local Commute instance, name clashes arise.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `a84c77b3fff6b426` Protect Function.Commute to Avoid Ambiguous Overloads When Function.Commute is opened alongside a local Commute instance, name clashes arise. Consider protecting Function.Commute…

## d95fa80072c63047fa — Names Must Match Behavior A command's name must accurately reflect its operational semantics.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8dc8e9aa6040b000` Names Must Match Behavior A command's name must accurately reflect its operational semantics. Misleading names must be renamed or documented. Do: move_to_front if it moves the nth…

## fb2d067f9853d2cc46 — End Foo Matches namespace Foo When closing a namespace, the end must match the namespace name.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `233e05e74e1e86fd` end Foo Matches namespace Foo When closing a namespace, the end must match the namespace name. Do: namespace Locale ... end Locale Don't: namespace Locale ... end CategoryTheory.L…

## c6f03c7c51b34eb3bf — Disambiguate Near-Duplicate Names Declarations with the same purpose but different types/arity must use a disambiguating suffix (e.g., prime or type token).

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dfc43de274987965` Disambiguate Near-Duplicate Names Declarations with the same purpose but different types/arity must use a disambiguating suffix (e.g., prime or type token). Do: f', f₃, zipWith₁,…

## 00d3478ea08a1ecd7a — ' Suffix on Lemmas: Document the Semantic Relationship When a lemma name ends with ' (prime), the docstring must explain how the primed lemma relates to the unprimed version.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `43c15c21745cfb35` ' Suffix on Lemmas: Document the Semantic Relationship When a lemma name ends with ' (prime), the docstring must explain how the primed lemma relates to the unprimed version. Do:…

## 2b7a387a138c91499f — Match local naming conventions Choose declaration names that follow the patterns already used nearby and in the target namespace.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 12
- Conflicts: none
- Rationale: Merged 12 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `198db969f434a935` Use ediv and emod Tokens for Integer Division Names Integer division/modulo lemma names should track the Std Euclidean naming convention. Do: Use ediv and emod tokens in new Int l…
  - `6257d1d9b44dca2c` Keep Temporary Workaround Labels Out of Stable Names Implementation status belongs in docs and TODOs, not in long-lived declaration names. Do: Use neutral declaration names and do…
  - `480caaef68e8f4d5` Keep Theorem Orientation Consistent with Existing Name Families When both foo_image and image_foo orientations are plausible, follow the orientation used by nearby family lemmas.…
- Negative examples:
  - `7398527663a643ed` Match local naming conventions Choose declaration names that follow the patterns already used nearby and in the target namespace. Avoid ad hoc names that clash with established Ma…
  - `7d2658b8f185f6a6` Remove Redundant Namespace Suffixes If a name is already in a namespace, don't repeat the namespace concept in the suffix. Reference (PR 9712): isVonNBounded_basis_iff → isVonNBou…
  - `2a311b8c3f670127` Section Labels Do Not Rename Established API Families Section headers are organizational and do not define namespace or casing policy for declaration names. Do: Keep established f…

## 44beb06ad6cedf2f0a — When UpperCamelCase appears in snake_case names, use lowerCamelCase: Prop-valued classes: If the class is a noun: IsProbabilityMeasure, IsNormal If it's an adjective: Normal (no Is prefix needed)

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 9
- Conflicts: `8f0517c6224c74ee27`, `e2f0be566b3276fc39`
- Rationale: Merged 9 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_style, mathlib_taste.
- Positive examples:
  - `b206e42e2e209cd4` When UpperCamelCase appears in snake_case names, use lowerCamelCase: Prop-valued classes: If the class is a noun: IsProbabilityMeasure, IsNormal If it's an adjective: Normal (no I…
  - `a4d56e97549620e8` Naming Conventions Case conventions: snake_case: Theorems, lemmas, proofs (anything returning Prop) UpperCamelCase: Types, structures, classes, inductive types lowerCamelCase: Fun…
  - `36e66234e129fac4` Follow Mathlib casing conventions Use `lowerCamelCase` for term-level definitions, projections, and bundled maps; `UpperCamelCase` for types, structures, classes, namespaces, and…
- Negative examples:
  - `e559e5a748d1d7ab` Cast Type Classes Use Lean 4 Noun Form For cast-related type classes, use Lean 4 class names without a Has prefix. Do: RatCast, NatCast, IntCast Don't: Introduce or keep new HasRa…
  - `7b173d4f8b709734` Keep Has Prefix for Non-Typeclass Predicate APIs Use Has prefixes for Prop-valued predicate definitions that are not typeclasses. Do: HasOrthogonalRows, HasOrthogonalCols Don't: D…

## 4d60e26b6692ae6c57 — Use coprodᵢ Tokens for Filter Coproduct APIs Filter coproduct lemmas should use Lean 4 token forms in names.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 9
- Conflicts: none
- Rationale: Merged 9 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dd08bc76140e3f12` Use coprodᵢ Tokens for Filter Coproduct APIs Filter coproduct lemmas should use Lean 4 token forms in names. Do: Use coprodᵢ tokens in new names such as mem_coprodᵢ_iff and coprod…
  - `ecdee811729cb57e` Structure Projection Names Use lowerCamel Projection names that are part of public APIs should follow Lean lowerCamel casing. Do: Use lowerCamel projection names such as set, set_…
  - `4244fecba97df9f5` Use uIcc and uIoc Tokens for Unordered Interval APIs Unordered-interval declarations should use the uIcc and uIoc tokens in names. Do: Use names such as ordConnected_iff_uIcc_subs…
- Negative examples:
  - `6707d7e045c8de54` Use Lean 4 CamelCase Tokens for Cast and Composition Lemma Names Do: Use Lean 4 tokens such as ofReal and compOfReal in new lemma names and alignment targets. Don't: Keep legacy L…

## 4185d71b6363462bde — Counter-example from PR 6051: A lemma named rank_mul_isUnit_eq_rank was corrected to rank_mul_eq_right_of_isUnit_det because the IsUnit hypothesis belongs after _of_.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 8
- Conflicts: none
- Rationale: Merged 8 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2979994396a20dfc` Counter-example from PR 6051: A lemma named rank_mul_isUnit_eq_rank was corrected to rank_mul_eq_right_of_isUnit_det because the IsUnit hypothesis belongs after _of_.
  - `376e30a818409e26` Hypothesis-as-Conclusion Naming: C_of_H Pattern When a lemma's conclusion is the main predicate and the hypothesis provides a property, put the hypothesis type after _of_ in the n…
  - `db512852970a9d21` Conclusion-First Naming: .of_ Pattern for Hypothesis-as-Conclusion When a lemma's conclusion is the main predicate and the hypothesis is the enabling property, use the .of_ patter…

## d8b0e200962585a905 — SymmDiff Token for Symmetric Difference of Sets When naming theorems about the symmetric difference of sets, use the symmDiff token.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `169d9e439f14ea7e` symmDiff Token for Symmetric Difference of Sets When naming theorems about the symmetric difference of sets, use the symmDiff token. Do: beattySeq_symmDiff_beattySeq_pos — the sym…
  - `867f36c2bab990bb` Put det Before Matrix Identifier in Determinant Theorem Names When naming theorems about matrix determinants, put det before the matrix type/operation identifier. Do: det_vandermo…
  - `f7f1045d0b8c3b90` _naturality Suffix for Natural Transformation Theorems Use _naturality suffix for theorems about natural transformation behavior. Reference (PR 9638, jcommelin):

## d7703da91c0ec195d7 — Use `₀` only for established zero-variant families Reserve subscript `₀` for standard Mathlib families such as `MonoidWithZero` variants.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `1831c3742fc6b09a` Use standard mathematical terminology and Mathlib naming Prefer established mathematical terminology and existing Mathlib conventions over ad hoc wording or obscure abbreviations.…
  - `e7d943359ac09f7c` Use standard theorem-name patterns Follow established templates such as `_iff`, `_of_`, `_inj`, `_injective`, `_surjective`, `_bijective`, `_mono`, `_antitone`, `_eq_`, `_left`, a…
  - `ba0a3ddee9bc7616` Distinguish variants with descriptive suffixes, not primes When there are several similar lemmas, use explicit qualifiers such as `_univ`, `_singleton`, `_zero`, `_within`, `_id`,…
- Negative examples:
  - `ac18399c90f3bb4e` Use `₀` only for established zero-variant families Reserve subscript `₀` for standard Mathlib families such as `MonoidWithZero` variants. Do not introduce ad hoc `₀` names. naming…

## 7d0c80f0dd2b4ea2a4 — Prop Definitions: Explicit Type Annotation and PascalCase Name When defining a Prop-valued def (not a theorem), use an explicit : Prop return type annotation and a PascalCase name.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bd8b1532868ad602` Prop Definitions: Explicit Type Annotation and PascalCase Name When defining a Prop-valued def (not a theorem), use an explicit : Prop return type annotation and a PascalCase name…
  - `bf44d9f93a0cdc66` basisFun Naming for Function-Based Basis Definitions Basis definitions constructed from a function or index type should use basisFun as the canonical name. Do: EuclideanSpace.basi…
  - `6904764e7bf17806` Use {pred,succ}_add_self / self_add_{pred,succ} Naming for Commutative Nat Ops Universe parameters should generally be inferred; explicit Type _ annotations are only needed when t…

## 1c6083ae03155f2d6a — For generic types a, b, c, ...

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 6
- Conflicts: none
- Rationale: Merged 6 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `24e57904feb5a201` u, v, w, ... for universes α, β, γ, ... for generic types a, b, c, ... for propositions x, y, z, ... for elements of a generic type h, h₁, ... for assumptions p, q, r, ... for pre…
  - `1658ac1a490c129f` Logic For bundled relation types: name the relation directly, e.g., LE.le, LT.lt, GE.ge
  - `a89021f88265d2d3` Variable Conventions | Symbol | Meaning | |--------|---------| | u, v, w | Universe levels | | α, β, γ | Generic types | | a, b, c | Elements / propositions | | x, y, z | Elements…

## 034aa1a5ee8c086963 — Use theorem-name segmentation that preserves existing API chunks Theorem names should be `snake_case`, but if they contain an existing CamelCase declaration name, lowercase only its initial capital and keep the chunk intact.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: `e2f0be566b3276fc39`
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `4ae024d8dded690f` Use theorem-name segmentation that preserves existing API chunks Theorem names should be `snake_case`, but if they contain an existing CamelCase declaration name, lowercase only i…
  - `b1e1f8cf6b2aab04` Mixed Tokens in snake_case Use lowerCamel Structure Fragments When a snake_case name includes a CamelCase structure token, write that token in lowerCamel form. Do: modEq_zero_iff_…
  - `e84d21b98a573e37` Theorem Names About FooBar x: Lowercase First Token When a theorem is about FooBar x (a binary relation or operation applied to an argument), the theorem name should use lowercase…
- Negative examples:
  - `6a531541584167cd` Capital I for Imaginary Unit Constant Names of constants like the imaginary unit should use capital I, not lowercase i. Do: I, Complex.I Don't: i, Complex.i Reason: The imaginary…

## 4c71f970fb40af4108 — Use Dot Notation for Namespaced Projection-Style Names When a declaration is inside a namespace and has a projection-style name, use explicit dot notation for readability.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e384d9b6d39dd839` Use Dot Notation for Namespaced Projection-Style Names When a declaration is inside a namespace and has a projection-style name, use explicit dot notation for readability. Do: CFG…
  - `f6e4227abbd61ace` Use dot notation for names under a namespace: Group.mul_assoc
  - `fc8bb287cfd680d1` Namespace Organization Over Indexed Names When a definition or lemma has a natural namespace, place it there rather than adding numeric indices to the name. Do: ProbabilityTheory.…

## fb4a39bb23760c4f7e — No unicode math symbols in lemma names (λ, ∀, →, ×, etc.)

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `34f34779faf2a02d` No unicode math symbols in lemma names (λ, ∀, →, ×, etc.)
  - `c86fb5f342aec3e1` Lemma names describe conclusions, not proof methods. Include key variable names from the statement. _iff suffix for equivalence lemmas (↔). Exception: eq_comm. Variable convention…
  - `c73f7947d831b043` Mathematical symbols accepted: ∃, ⊓, ∘, ₓ, ⊤, ⊥, ↥, etc.

## 8ff683ddedf87ee41e — Keep Instance-Name Token Families Consistent in Mechanical Renames When renaming a core naming family (for example FunLike → DFunLike), keep instance-name token style consistent across the sweep.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7536ac526a37a8fd` Keep Instance-Name Token Families Consistent in Mechanical Renames When renaming a core naming family (for example FunLike → DFunLike), keep instance-name token style consistent a…
  - `62a2cedb6e0a6c0a` Keep New Induction Principle Names Aligned with Existing Families Do: Name new finite-index induction principles as extensions of existing families, for example induction_on_finty…
  - `fd7baedca3c3b7ff` Similar Over Similarity for Predicate Names When naming a predicate on families of points (analogous to Congruent), prefer Similar over Similarity. Do: def Similar as the predicat…

## 94666245911a7a79e9 — Established Algebra Names Are Preferred Use canonical distributivity names over directional variants.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4e01b71055a0cc04` Prefer Canonical le/lt Direction Tokens Over ge/gt Variants For inequality-family lemma names, prefer canonical le/lt orientation tokens even when the natural-language statement i…
  - `14454fba5bd84e32` Use General Method Names (get) Over Domain-Specific Names (nth) When Both Apply When a method is conceptually the same as a standard container method, use the standard name rather…
  - `1feeb95fc34a5c8d` No Primed Names for Canonical Definitions Only use primed names (def map') for non-canonical variants. Canonical definitions should not be primed. Reference (PR 9718, eric-wieser)…
- Negative examples:
  - `2d980d3c1b96ac3d` Established Algebra Names Are Preferred Use canonical distributivity names over directional variants. Do: mul_add, add_mul Don't: left_distrib, right_distrib
  - `05e9d24e3d1e8604` Prefer One Canonical _iff Theorem Per Predicate Pair Do: Keep one canonical _iff theorem and derive directional corollaries only when downstream usage requires them. Do not: Keep…

## 832b5e40292af0f2b0 — _eq vs _iff Naming: Equality vs Biconditional Lemmas that state an equality should use _eq (or _eq_iff for the bidirectional form).

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a3618a05c1b42b46` _eq vs _iff Naming: Equality vs Biconditional Lemmas that state an equality should use _eq (or _eq_iff for the bidirectional form). The _iff suffix is reserved for propositional b…
  - `abea515b2f995658` foo_iff Naming: Map on Left for Simp For Iff lemmas, put the map on the left and use *_iff suffix — this also makes it a good simp lemma. Reference (PR 9718, eric-wieser): "foo_if…
  - `73421797a500a9d6` Add Both Directions When Adding a simp Lemma When introducing a simp lemma for an equality or equivalence, consider whether the symmetric form is equally useful and add it in the…
- Negative examples:
  - `54ad9accda22c1b4` Use ↔ Instead of Proposition Equality for Equivalence Lemmas Do: State proposition-equivalence lemmas as P ↔ Q and keep _iff naming. Don't: State ordinary equivalence lemmas as P…

## 4eeefed38492782ec8 — Use public, stable API rather than internal implementation details Prefer exported user-facing lemmas and constructors over private declarations, tactic-only helpers, autogenerated instance names, or implementation lemmas.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `4147c9e52da77f6a` Use public, stable API rather than internal implementation details Prefer exported user-facing lemmas and constructors over private declarations, tactic-only helpers, autogenerate…
  - `361f82ec051540e7` camelCase for Definition Names; No Underscores in User-Facing Def Names Definition names should use camelCase without underscores when they are user-facing public API names. Do: f…
  - `454a76b8690de030` Theorem Names Describe the Conclusion, Not Internal Data Lemma names should describe the conclusion of the lemma, not internal data or implementation details used in the proof. Do…

## 773cb45bbe96a2bb68 — Use namespace Over open When Defining Notation When creating notation within a module, prefer namespace ...

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b75cc4c2d4de624e` Use namespace Over open When Defining Notation When creating notation within a module, prefer namespace ... end blocks over open statements for defining local notation. Do: namesp…
  - `204184bada66bd00` Use protected alias for Protected Constructor Aliases When creating an alias for a constructor or lemma that needs a protected namespace, use protected alias. Do: protected alias…
  - `01b41448dac382a5` Dot-Notation Namespace over _root_ Lemmas Prefer dot-notation namespace access over _root_ lemma references. Reference (PR 10268, sgouezel):

## 89e407b65cb1c6a922 — Use ker_eq_bot Over ker_eq_zero for Kernel Equality Lemmas When a lemma states that a kernel is trivial, prefer ker_eq_bot (consistent with SetLike-based structure APIs) over ker_eq_zero.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `20004b28fa99abed` Use ker_eq_bot Over ker_eq_zero for Kernel Equality Lemmas When a lemma states that a kernel is trivial, prefer ker_eq_bot (consistent with SetLike-based structure APIs) over ker_…
  - `d278fbe54f3bd641` Use Projection-Style Dot Accessors for Lemma Names on Typeclass Properties When a lemma states a property of a term-level projection from a typeclass (e.g., IsRegular X.pow n), na…
  - `1ee32fc97f4e903f` Equality Lemmas

## 2197c7b1a86afbed19 — Proof Identifiers: lowercase; Proposition Names: Capitalized Proof helper names (functions used in proofs) are lowercase.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ec5dc347adb0257a` Proof Identifiers: lowercase; Proposition Names: Capitalized Proof helper names (functions used in proofs) are lowercase. Proposition/theorem names follow capitalization conventio…
  - `f13f4211a76f4050` pairMap Over T: Rename Internal Map defs with Type-Based Names Internal map defs used in proofs should have type-based names, not single-letter symbols. Do: pairMap for a map on F…
  - `2352bd730e46da5a` Theorem Names Describe the Statement, Not the Proof Ingredient Theorem names should describe what the theorem states, not the proof infrastructure or internal data structure used…

## 98a92385cc5f1380c3 — Preserve Established All-Caps Acronym Families When a namespace or type family is established with an all-caps acronym token, keep that token unchanged.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9727bac2c36a5cb2` Preserve Established All-Caps Acronym Families When a namespace or type family is established with an all-caps acronym token, keep that token unchanged. Do: Keep acronym families…
  - `0a034a2a5cdc1841` Keep Single-Letter Prefix + Acronym Tokens All-Caps When an identifier combines a one-letter prefix with an acronym family token, preserve the all-caps token. Do: Use names such a…
  - `e4a7f687ab7e3a78` Uppercase Type-Level Predicates Type-level predicates like IsPWO, toBCF use all-caps acronyms, not camelCase. Reference (PR 9581): Acronym capitalization: toBcf → toBCF
- Negative examples:
  - `6d92d69ad5717c4b` Preserve Type-Like Namespace Token Casing Do: Keep namespace tokens type-cased when declarations live in a type-like namespace, such as WeakDual.CharacterSpace.*. Don't: Downcase…

## 3f5aee8f57be021828 — Name lemmas from outermost to innermost structure When naming lemmas after expressions, follow the application structure from outermost to innermost, typically left-to-right.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `7061264ca6a99824` Name lemmas from outermost to innermost structure When naming lemmas after expressions, follow the application structure from outermost to innermost, typically left-to-right. Keep…
  - `5ce624b694dbeac8` Use Named Accessor Over Numeric Projection in Lemma Names When a structure has a field with a meaningful name, use that name (.field) in lemma names rather than a numeric projecti…
  - `2021f6ca2204a5ef` mem_of_eqOnSource' Naming Pattern Structure field membership lemmas should use mem_of_* pattern rather than eq_on_source'. Reference (PR 9800, YaelDillies): "Should we rename eq_o…
- Negative examples:
  - `75a2e5dad428ac40` Use _assoc Naming for Reassociation Lemmas Do: Put [reassoc] on the base lemma and use the generated _assoc lemma name for composition-on-the-right variants. Don't: Introduce manu…

## 6bc2e8b6ab456d44db — Variable Names Use distinct variable names for distinct variables: → mem_map not mem_map_of_mem

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4103a6f3104077ab` Variable Names Use distinct variable names for distinct variables: → mem_map not mem_map_of_mem
  - `22d9984d04562014` Order of Variables Put the most important variable first. For a lemma ∀ i, ∃ j, P i j: → exists_j_of_forall_i not forall_i_exists_j
  - `2fc07edf9dd5b997` ₗ Subscript for Linear Map Variable Names Variable names with ₗ subscript indicate linear (as opposed to semilinear) maps. Use ₗ suffix only for special cases that need fewer assu…

## dd496327d227fa8137 — Use ∀ Over (i : I) → in Theorem Statements In theorem statements, prefer ∀ notation over the dependent function arrow (i : I) → for non-dependent cases.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `152b19ce72ab6dd6` Use ∀ Over (i : I) → in Theorem Statements In theorem statements, prefer ∀ notation over the dependent function arrow (i : I) → for non-dependent cases. ∀ is more mathematical and…
  - `1c900f420e99504a` nnnorm Over ‖·‖ₙ for Non-Negative Norm Notation For notation representing a non-negative norm, prefer the nnnorm token over Unicode dot-over-bar notation. Do: ‖x‖ₙ (with nnnorm as…
  - `60b56a1379105653` Dependent Function Patterns for Sum Types: forall_sum_pi / exists_sum_pi For lemmas about dependent functions on Sum α β types, follow the forall_sum_pi / exists_sum_pi naming pat…

## 61e951472845c865f2 — Use the same variable ordering as the statement

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d86f184f8b24e9ba` Use the same variable ordering as the statement
  - `ee521a3c86976cb3` Token ordering: put the most important variable first. For ∀ i, ∃ j, P i j → exists_j_of_forall_i Unicode in lemma names: ✅ Official允许：∃ ⊓ ∘ ₓ ⊤ ⊥ ↥ ｜ ❌ Official禁止：λ ∀ → × Distinc…
  - `78d92ae5047ac35b` Include key variable names from the statement

## 887f9219721f94086e — Use `to...` only for genuine projections or conversions Reserve `toX` names for canonical projections, forgetful maps, or explicit conversions.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `96956eceb4b2db31` Make conversion names show direction and structure For conversions and induced maps, make the direction obvious with names like `toX`, `ofX`, or `fromX`, and include the relevant…
  - `a73aa393c2e4eeea` ker_fst / ker_snd as Canonical Names for Kernel Projections For kernel projection lemmas on product types, use ker_fst and ker_snd as the canonical names, with SetLike.ext fun _ =…
- Negative examples:
  - `8b2db7d0f3f8c50e` Use `to...` only for genuine projections or conversions Reserve `toX` names for canonical projections, forgetful maps, or explicit conversions. Do not use `to...` for arbitrary co…

## 634127734c38679678 — Types with a mathematical content are expressed with the usual mathematical notation, often with an upper case letter (G for a group, R for a ring, K or 𝕜 for a field, E for a vector space, ...).

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `7d409e9809d6cdd9` Types with a mathematical content are expressed with the usual mathematical notation, often with an upper case letter (G for a group, R for a ring, K or 𝕜 for a field, E for a vec…
  - `5eed828413650eb7` Algebra Group/ring/field: use standard notation (mul, add, neg, inv)
  - `90e2f199c17243dc` G, H = Groups，R = Rings，K, 𝕜 = Fields，E, V = Vector spaces

## ade1f5876e7f23eae3 — Preserve upstream and core names unless there is a compelling reason not to Do not rename Lean core or upstream identifiers just to match Mathlib style.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Negative examples:
  - `f6f6c5e623efc564` Preserve upstream and core names unless there is a compelling reason not to Do not rename Lean core or upstream identifiers just to match Mathlib style. If a better Mathlib-facing…
  - `93c57d0b31cb7fb6` Avoid unnecessary churn in widely used names, modules, and style Do not rename or relocate foundational concepts, core modules, or heavily used identifiers without strong justific…
  - `cc000c4893fc965a` Prefer mul_right over rmul Do: Use mul_right naming for right-multiplication variants (e.g., isMulLeftInvariant_map_mul_right) Don't: Use rmul — it is non-standard and not idiomat…

## bcad0e44cc434c02b9 — Nat.cast over Int.ofNat in Names Use Nat.cast in lemma names (the surface API) even when Int.ofNat appears internally.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `262c627f502ed6c6` Nat.cast over Int.ofNat in Names Use Nat.cast in lemma names (the surface API) even when Int.ofNat appears internally. If findability is a concern, add @[deprecated] aliases rathe…
  - `d9ebcf9c5768cb7c` Prefer Semantic Names Over Symbol-Reading Names Lemma names should describe the semantic meaning of the statement, not the symbol or notation used internally. Do: CoversTop — sema…
  - `b4a8f80f328a9c16` 🔶 Experience Rules (Limited Scope) _of_ pattern: hypothesis-as-conclusion, e.g., rank_mul_eq_right_of_isUnit_det Nat.cast over Int.ofNat in the surface API deriving preferred over…

## b7a3c5379bf7416776 — Name `Tendsto` lemmas with `tendsto_...` when that is the main content For lemmas whose main content is a `Tendsto` statement, prefer a `tendsto_...` prefix unless an established namespace method is better.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `55067f40bb8b798f` Name `Tendsto` lemmas with `tendsto_...` when that is the main content For lemmas whose main content is a `Tendsto` statement, prefer a `tendsto_...` prefix unless an established…
  - `5379a9e24fe304d9` Capitalize Tokens Only for Types and Namespaces In theorem and lemma names, keep concept tokens lowercase unless the token is a type or namespace name.
  - `3e47d9d44ee7e57a` map_* Prefix for Lemmas Whose Statement Leads with a Map When a lemma's statement leads with a map operation (e.g., map _ (addHaar b) = _), name it with map_ as prefix. Do: map_ad…

## 34ee1d8ce1c714e144 — Keep tactic, elaborator, syntax, and command names descriptive and non-conflicting Name tactics and elaborators by behavior and scope, mirroring analogous existing tools.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `5409582776f5ac17` Keep tactic, elaborator, syntax, and command names descriptive and non-conflicting Name tactics and elaborators by behavior and scope, mirroring analogous existing tools. Give cus…
  - `4758fdc98e13cb61` Numeral-Based Theorem Names: Use Descriptive Names Without mul When naming theorems about specific finite cases (e.g., Fin 2 matrices), use descriptive names like fin_two_* withou…
  - `1ecd1172c18543fe` Tactic Names: snake_case; Helper Definitions: camelCase Tactic and command surface syntax uses snake_case. Definitions and helper functions use camelCase. Do: simp_all, clear_, wi…

## 617e418ee584859dcf — Keep Cardinality Lemma Families on One API Surface Use Nat.card names with [Finite α] for new generalized cardinality lemmas, and keep Fintype.card names for explicitly fintype-level lemmas.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `854b0177d2f08281` Keep Cardinality Lemma Families on One API Surface Do: Use Nat.card names with [Finite α] for new generalized cardinality lemmas, and keep Fintype.card names for explicitly fintyp…
  - `8913dd155ba9762c` Nat.card Alongside Fintype.card for Generalized Cardinality When adding cardinality lemmas, provide both Nat.card versions (generalized) and Fintype.card versions (fintype-specifi…
  - `865597cd9ba77197` Use Nat.card Cardinality Version When Fintype Instance Is Unavailable When adding a cardinality lemma, if the Fintype instance is not available or requires extra assumptions, prov…

## 95789492bb7e367787 — Drop Implicits in Names Don't include implicit variables (α, β, γ) in lemma names.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0189cdb8c5d81aea` Naming Variables Names should describe what the lemma states, not how it is proved.
- Negative examples:
  - `b17016a44b1a27d9` Drop Implicits in Names Don't include implicit variables (α, β, γ) in lemma names.
  - `edf1c76efb642729` Avoid Free Variables in Lemma Names Do not bake local proof variables into exported theorem names. Do: Use stable semantic names that describe the statement family. Don't: Name le…

## 9a2ece69d45eb1bb4a — Distinguish `_inj` from `_injective`, and similarly for surjectivity Use `foo_inj` for lemmas of the form `foo a = foo b ↔ a = b`, and `foo_injective` for lemmas concluding `Function.Injective foo`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `dee35279b6eabd1c` Distinguish `_inj` from `_injective`, and similarly for surjectivity Use `foo_inj` for lemmas of the form `foo a = foo b ↔ a = b`, and `foo_injective` for lemmas concluding `Funct…
  - `eeb5983969d2a896` _inj Suffix for Function.Injective Lemmas Lemmas proving Function.Injective should use the _inj suffix. Reference (PR 10314, sgouezel):
  - `bcd2a982dfb98e19` _neg_mem over _symmetric for Negation Lemmas Use _neg_mem over _symmetric for lemmas of form (-x ∈ S) ↔ (x ∈ S). Reference (PR 10024):

## 982cd6ef4f572535a0 — Acronym Token Normalization When a compound identifier starts with an acronym, lowercase the acronym as a single token.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `14b2aee3d584ebd8` Group-Lowercase for Abbreviation-Function Names When a name starts with an abbreviation that includes a lowercase component followed by a capitalized mathematical term, lowercase…
- Negative examples:
  - `fba7f6c5613bc901` Acronym Token Normalization When a compound identifier starts with an acronym, lowercase the acronym as a single token. Do: enatCard Don't: ENatCard, ENat_card
  - `1230d62a5b708ccd` "One Operation = One Atom" Naming Single-function compound operations should be one token, not underscore-split. Pragmatic position: don't block PRs on naming inconsistency mathli…

## 2569a5e52682e30045 — _pos Suffix for Positive-Integer Theorem Versions When a theorem has both a full-integer version and a positive-only version, the positive-integer variant should use the _pos suffix.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a94246b1f9bd9db7` _pos Suffix for Positive-Integer Theorem Versions When a theorem has both a full-integer version and a positive-only version, the positive-integer variant should use the _pos suff…
  - `b9bbcf67e957cd3f` Reserve Base Names for General Statements When both a specialized and a generalized theorem exist, keep the base name for the generalized statement and suffix the specialized theo…

## 75255f320217a3ffd2 — When extending structures: Foo.bar, Foo.baz

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ffe6583f37ce174a` When extending structures: Foo.bar, Foo.baz
  - `30c315c45eea12f4` Lattices For order structures: le, lt, ge, gt

## 7d15ab98d32ee00394 — Use ₑ Subscript to Mark Equivariant In notation types for equivariant maps, use ₑ (subscript e) to denote "equivariant with respect to φ".

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `657693235b865974` Use ₑ Subscript to Mark Equivariant In notation types for equivariant maps, use ₑ (subscript e) to denote "equivariant with respect to φ". Do: X →ₑ[φ] Y for the type of maps equiv…
  - `9aa09aa0c3b1f892` ℓ Subscript Specifically Denotes Linearity (Not Semilinearity) The ℓ subscript in notation names specifically indicates linear (not semilinear) maps. Use it to distinguish linear…

## 49cea12b332359a812 — Use trans and @[trans] for Transitive Derivation Lemmas When a derivation lemma expresses transitivity, name it trans and tag with @[trans].

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f161223d6d527f8a` Use trans and @[trans] for Transitive Derivation Lemmas When a derivation lemma expresses transitivity, name it trans and tag with @[trans]. Do: Derives.trans : Translates A B → T…
  - `77263fcd6af41075` Rename star_trivial to star_eq_self The lemma star_trivial expresses that the star operation equals the identity on a certain type; the name should reflect this. Do: star_eq_self…

## d3444373ae987b7393 — Use singular names for predicates and plurals for collections A predicate on elements should usually be singular or adjectival, while plural names are for bundled collections or sets.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `d6b384b44b14e1a2` Use singular names for predicates and plurals for collections A predicate on elements should usually be singular or adjectival, while plural names are for bundled collections or s…
  - `224308759b686216` Proposition Tokens Stay Lowercase in Theorem Names When naming lemmas about proposition-valued predicates, use lowercase predicate tokens in free theorem names. Do: Use names like…

## d3af80bbe1b1ce8770 — Use Named Arguments ((α := αᵒᵈ)) When Applying Order Dual Lemmas When applying a lemma with orderDual, use named argument syntax rather than changing implicit variable bindings.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4d24d4cd9c0fe6a2` Use Named Arguments ((α := αᵒᵈ)) When Applying Order Dual Lemmas When applying a lemma with orderDual, use named argument syntax rather than changing implicit variable bindings. D…
  - `7d28538c2311a94a` Use orderDual (αᵒᵈ) for Dual Lemmas Instead of Separate minimum/maximum Pairs When proving a lemma about minimum, consider whether the same lemma with maximum follows via orderDua…

## 66cf26aec85f90bfb1 — Use Equiv Suffix for Equivalence Constructions When a construction produces an Equiv (bijection), name it with the Equiv suffix to signal its type.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `83ce91f0fc886286` Use Equiv Suffix for Equivalence Constructions When a construction produces an Equiv (bijection), name it with the Equiv suffix to signal its type. Do: antidiagonalEquivFin — the…
  - `ad9c67fe89b6b341` of_finite Suffix Convention of_finite is the standard suffix for finite-type constructions. Reference (PR 9963):

## 173dfbdaa686eea0a2 — Underscore-internal-cap Naming for Internal Structures Internal structures with underscores use capitalized segments: Comon_EquivMon_OpOp.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0e75dde7759a7e99` underscore-internal-cap Naming for Internal Structures Internal structures with underscores use capitalized segments: Comon_EquivMon_OpOp. Reference (PR 10088, joelriou):
  - `cdf6031e01cbbb34` Use Noun Form (Shatter) for Structure Names, Verb Form (Shatters) for Relations When naming structures or relations, distinguish between the noun form (for the structure/object) a…

## 64c6ddef6ae1fbbeb6 — Structural Lemmas

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e276a24ed8dc08cf` Structural Lemmas
  - `4777d9c92b452cd8` Canonical Structural Identity Lemmas Should Carry @[simp] Canonical lemmas that state definitional identities for operations (e.g., X * divX p + C (p.coeff 0) = p) should be marke…

## a54a628c392210fb53 — Rename Prod to × is Prod, Not Mul in Product Contexts When referring to the product type's constructor in docstrings or comments, use Prod (capitalized), not Mul.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0a4b83f886a72912` Rename Prod to × is Prod, Not Mul in Product Contexts When referring to the product type's constructor in docstrings or comments, use Prod (capitalized), not Mul. × is the notatio…
  - `17a9597d99bad866` × Is Prod Not Mul in Names The product type × is named Prod in Lean. Lemma names involving product types should use Prod (or the unicode × for infix), not Mul. Do: Prod.mk_inj, pr…

## 2ab461f7fe5715314c — Protected alias for Theorem Aliases with Projection Names When creating aliases for theorems that share a name with a structure projection, use protected alias to prevent shadowing.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `40a493ef80acf94c` protected alias for Theorem Aliases with Projection Names When creating aliases for theorems that share a name with a structure projection, use protected alias to prevent shadowin…
  - `57fd48b9c3947aa9` coe in Theorem Names Only When Genuinely Distinguishing When a theorem lemma involves a coercion, only add coe to the name when it genuinely distinguishes it from a related lemma.…

## c73b69a28a573c7fd5 — Prefer standard mathematical and Mathlib terminology Choose names from standard mathematical usage and existing Mathlib vocabulary.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0dc0f651cb4c2859` Follow existing Mathlib naming, namespace, and statement-shape conventions Choose names, suffixes, namespaces, and theorem shapes that match nearby APIs, such as `_apply`, `_iff`,…
- Negative examples:
  - `c6d6b199314f5e63` Prefer standard mathematical and Mathlib terminology Choose names from standard mathematical usage and existing Mathlib vocabulary. Do not invent ad hoc synonyms, and avoid names…

## 62e6a0d9053bbb0a5c — Normal_X Naming over is_normal_X Use normal_X naming convention for normal-subgroup theorems, not is_normal_X.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2a0ee4d37a455c5c` normal_X Naming over is_normal_X Use normal_X naming convention for normal-subgroup theorems, not is_normal_X. Reference (PR 10024):
  - `3db935d036acfc2d` Theorem Names Should Match the Definition Name Pattern When a theorem is the canonical statement associated with a definition, its name should follow the same naming convention as…

## 3ca6d618fea0fdd095 — No_index Around OfNat.ofNat — Standard Comment and Workaround When a lemma's LHS uses OfNat.ofNat with no_index to prevent universal matching, add a standard comment block and a TODO explaining why @[simp] is withheld.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ce6609350acdd352` no_index Around OfNat.ofNat — Standard Comment and Workaround When a lemma's LHS uses OfNat.ofNat with no_index to prevent universal matching, add a standard comment block and a T…
  - `a9368965b537b850` Explicit Reference to Library Notes for no_index Cases When a lemma uses no_index and a library note exists explaining the convention, reference it explicitly in the PR or comment…

## 60229c9062dcc58236 — Named Instances: inst Prefix for Manually Named Instances When naming an instance manually (not auto-generated), use inst prefix.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: `c2fef78a020f8305ac`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8fab37f387356a1e` Manually Shorten Verbose Auto-Generated Instance Names Auto-generated instance names can become unreadable when type names repeat. Do: Rename repetitive auto-generated instance na…
- Negative examples:
  - `d11f1cdedb4e75c0` Named Instances: inst Prefix for Manually Named Instances When naming an instance manually (not auto-generated), use inst prefix. Do: instManifold, instGroupWithZero Don't: Manifo…

## 1bc478cb528c224eef — Name Lemmas After the Conclusion, Not the Hypothesis When a lemma's conclusion mentions a concept X and its hypothesis mentions an intermediate projection Y, name the lemma X_of_Y, not Y_X.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `245b889265dc73e9` Name Lemmas After the Conclusion, Not the Hypothesis When a lemma's conclusion mentions a concept X and its hypothesis mentions an intermediate projection Y, name the lemma X_of_Y…
  - `bf468208711f0670` Name Lemmas After the Main Conclusion, Not an Intermediate Projection When a lemma's conclusion mentions a concept X, name the lemma X_*, not *_ofIntermediateProjection if the int…

## 8af80b7d5533643ed9 — MulEquiv/ofMulEquiv for Group Representation Maps When defining the canonical isomorphism between a group and a presented group, prefer mulEquiv and ofMulEquiv over repr/ofRepr.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b300541ab812be92` mulEquiv/ofMulEquiv for Group Representation Maps When defining the canonical isomorphism between a group and a presented group, prefer mulEquiv and ofMulEquiv over repr/ofRepr. D…
  - `b1b29b35e0012ddc` prodPrimeFactors for Arithmetic Functions Involving Prime Factor Products When defining an arithmetic function that computes a product over prime factors, use prodPrimeFactors as…

## d6d586e71a0e7f5c0b — Measure_{norm_,}{ge,gt}_lt_top Distinction for Norm vs Raw Value When the same measure-of-level-set relation holds for both raw values and norm values, use measure_norm_{ge,gt}_lt_top for the norm version to distinguish from the raw measur…

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2c3ff1d1f3f1402d` measure_{norm_,}{ge,gt}_lt_top Distinction for Norm vs Raw Value When the same measure-of-level-set relation holds for both raw values and norm values, use measure_norm_{ge,gt}_lt…
  - `1ff46f44df010613` Relation Lemmas

## 7c9767357ae76683f7 — Mathlib Style Guide for Lean 4 Quick reference for mathlib style conventions when writing Lean 4 proofs.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_style, mathlib_taste.
- Positive examples:
  - `2cea18cd41621287` Mathlib Style Guide for Lean 4 Quick reference for mathlib style conventions when writing Lean 4 proofs. Official documentation: [Library Style Guidelines](https://leanprover-comm…
- Negative examples:
  - `50302726d0cb49b0` fun Preferred Over λ in Theorem Bodies Lean 4 style prefers fun over λ in theorem statement and proof bodies. Do: fun x ↦ f x Don't: λ x => f x Reference: PR 4591 — "fun is prefer…

## d4119994b7c6a14b5e — Lean 4 Monad Operation Names Use pure When porting Lean 3 code, use Lean 4 monad-operation terminology.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `21233d57511bccf8` Lean 4 Monad Operation Names Use pure When porting Lean 3 code, use Lean 4 monad-operation terminology. Do: Rename monad-operation uses to pure in new declarations and docs. Don't…
  - `8f146d2ac574bb21` Monadic Analogue Names Use M Suffix For monadic analogues of existing operations, use an M suffix (Lean 4 style), not an m prefix. Do: mapM, zipWithM, joinM Don't: mmap, mzip_with…

## bbcec6e74022a2d173 — Keep generated names sensible When using `@[simps]`, `@[ext]`, `@[mk_iff]`, `@[to_additive]`, instance generation, or similar automation, choose source names so the generated declarations are conventional and informative.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `9f3f8f464a70fb74` Keep generated names sensible When using `@[simps]`, `@[ext]`, `@[mk_iff]`, `@[to_additive]`, instance generation, or similar automation, choose source names so the generated decl…
  - `a72e5924038f25e2` Auto-generated names from @[ext] use dots

## 48654a760620f22123 — Keep Established Mixed-Case API Tokens Inside snake_case Names When an API family already uses mixed-case tokens, preserve those tokens in new declarations.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: `8f0517c6224c74ee27`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `80f2d21955837aaa` Keep Established Mixed-Case API Tokens Inside snake_case Names When an API family already uses mixed-case tokens, preserve those tokens in new declarations. Do: insertNth_apply_sa…
  - `c1f24b1c8aa6aa21` Extend Existing Constructor Lemma Families When a constructor-based lemma family already exists, new lemmas should follow that family naming pattern. Do: Reuse established constru…

## 3558f727769636e8c4 — Include Domain Tokens in Broad Lemma Families When a name shape could plausibly belong to many domains, include the owning domain token for discoverability.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `57bf87450f8bb8f7` Include Domain Tokens in Broad Lemma Families When a name shape could plausibly belong to many domains, include the owning domain token for discoverability. Do: Use names such as…
  - `bb3cd2d716f9b9ef` Name Lemmas After the Most General Applicable Structure When a lemma could plausibly apply to multiple structure types (e.g., both Submodule and Subalgebra), name it after the mos…

## 7566fe69660710a20f — Greek Letters as Type Parameters Can Mislead When Types Carry Additional Structure When a type variable appears in a context where the type has additional structure (e.g., topological spaces, measurable spaces), prefer named variables like…

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `099b370dc905e051` Greek Letters as Type Parameters Can Mislead When Types Carry Additional Structure When a type variable appears in a context where the type has additional structure (e.g., topolog…
- Negative examples:
  - `51e9d58bcf6b3595` Type* in Variable Declarations Over Type _ When declaring universe-polymorphic variables, prefer Type* over Type _ in the declaration body. Do: variable {α β ι M N : Type*} Don't:…

## 08e5c0663f389fe080 — Explicit (s : Set α) Annotation in Proof Terms When declaring proof terms with set variables, use explicit type annotations for clarity.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `10e80275e66587f6` Explicit (s : Set α) Annotation in Proof Terms When declaring proof terms with set variables, use explicit type annotations for clarity. Do: ∀ (s : Set α) — explicit annotation he…
- Negative examples:
  - `38e75f9a56c82186` Universe Annotations: Type* over Type _ Use Type* instead of Type _ for explicit universe level annotations in variables and declarations. Do: variable {R : Type*} Don't: variable…

## 811bd19debac101a07 — Docstrings for Non-Obvious Lemma Statements Lemmas with non-obvious or unusual statements should have docstrings explaining their meaning.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d2d57d933b21b8a0` Docstrings for Non-Obvious Lemma Statements Lemmas with non-obvious or unusual statements should have docstrings explaining their meaning. Do: Add docstring to haarMeasure_eq expl…
  - `793ab0c1391ac3e2` Batch 92 Signals: Unusual Assumptions Need Name+Doc Support Lemmas with non-obvious strong assumptions need stronger naming/doc support than namespace context alone. Do: Add clari…

## 945dafd0e406bc59da — ⊆ vs ≤ Distinction (Set vs Submodule) Use ⊆ for sets, ≤ for submodules — they are not interchangeable.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `19362e2a81f76e75` ⊆ vs ≤ Distinction (Set vs Submodule) Use ⊆ for sets, ≤ for submodules — they are not interchangeable. Reference (PR 10017):

## 01be08bff739c62ac2 — ∃ a, y = f a Orientation Preference Prefer ∃ a, y = f a over ∃ a, f a = y — result on the left.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cd47c014adbb27a5` ∃ a, y = f a Orientation Preference Prefer ∃ a, y = f a over ∃ a, f a = y — result on the left. Reference (PR 9962):

## a638152b160775962d — {pred,succ}_add_self / self_add_{pred,succ} Naming for Commutative Nat Ops For binary operations on ℕ with a natural symmetry via add_comm, prefer {pred,succ}_add_self (commutative form first) over self_add_{pred,succ} (commutative form se…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f4e1526c66f48f74` {pred,succ}_add_self / self_add_{pred,succ} Naming for Commutative Nat Ops For binary operations on ℕ with a natural symmetry via add_comm, prefer {pred,succ}_add_self (commutativ…

## 252c2f48c292f51810 — Val_eq_zero.not Over Adding a val_ne_zero Lemma For ZMod n, when val_eq_zero exists, a.val ≠ 0 ↔ a ≠ 0 follows by .not.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `85bafdf7388cd88d` val_eq_zero.not Over Adding a val_ne_zero Lemma For ZMod n, when val_eq_zero exists, a.val ≠ 0 ↔ a ≠ 0 follows by .not. Avoid adding a separate val_ne_zero lemma when the negating…

## 134e072f19d7a54e2c — Use variable (x) in Blocks for Local Explicit Parameters When a parameter should be explicit in a group of lemmas but implicit elsewhere, use a variable (x) in block to set it explicitly for a local scope.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9fe4dcaefc7f2451` Use variable (x) in Blocks for Local Explicit Parameters When a parameter should be explicit in a group of lemmas but implicit elsewhere, use a variable (x) in block to set it exp…

## a9e7f6d89ec4913102 — Use theorem for Primary Declarations; lemma for Auxiliary Mathlib4 convention prefers theorem for primary/important declarations and lemma for auxiliary or subordinate results.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9e7ff6afa5a998de` Use theorem for Primary Declarations; lemma for Auxiliary Mathlib4 convention prefers theorem for primary/important declarations and lemma for auxiliary or subordinate results. Wh…

## 7499e8fa427582cc60 — Use standard projection and sum-side names Use `fst`/`snd` for product projections and `inl`/`inr` for coproduct sides.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `8147d63520c3806a` Use standard projection and sum-side names Use `fst`/`snd` for product projections and `inl`/`inr` for coproduct sides. Do not replace these with `left`/`right` where Mathlib alre…

## 73048ad3df8bb55485 — Use standard PR and commit title format Write PR and commit titles in the project’s conventional format, such as `feat: ...`, `fix: ...`, `refactor: ...`, or `chore: ...`.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e048da2509b368a2` Use standard PR and commit title format Write PR and commit titles in the project’s conventional format, such as `feat: ...`, `fix: ...`, `refactor: ...`, or `chore: ...`. Make th…

## f42f28e06c94fc7a72 — Use liftOn/recOn Constructor Documentation for New Inductive Structures When introducing a new inductive structure with liftOn/recOn constructors, document what the constructor does in the docstring.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cf485f844d06a8cc` Use liftOn/recOn Constructor Documentation for New Inductive Structures When introducing a new inductive structure with liftOn/recOn constructors, document what the constructor do…

## b4c1a873cdf7e7cc7d — Use conventional names for induction principles and recursors Follow established names such as `induction_on` rather than `inductionOn` for theorem-style induction principles.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `8a73667d9c3bd293` Use conventional names for induction principles and recursors Follow established names such as `induction_on` rather than `inductionOn` for theorem-style induction principles. Nam…

## c9b1a15b41d1a4f425 — Use `_eq_` or `_eq` only when equality is genuinely the point Use `_eq_` when the key content is an equality between two named notions, and use a trailing `_eq` only when it actually disambiguates.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `dc9c2a15522c7483` Use `_eq_` or `_eq` only when equality is genuinely the point Use `_eq_` when the key content is an equality between two named notions, and use a trailing `_eq` only when it actua…

## 5bed7559f61d667482 — Use Snake_Case for All Lemma Names; Avoid CamelCase Residues max_power_factor, symm_apply Do not max_powerFactor, symmApply CamelCase in lemma identifiers is a mathlib3 residual.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `ececb7cd8ba30cb7` Use Snake_Case for All Lemma Names; Avoid CamelCase Residues Do: max_power_factor, symm_apply Don't: max_powerFactor, symmApply CamelCase in lemma identifiers is a mathlib3 residu…

## 1e08739e0fdb0fdd97 — Use Set.compl and Disjoint for Complement and Disjointness When stating results about set complement or disjointness, prefer the standard mathlib idioms Set.compl and Disjoint over ad hoc rewrites.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6b8980419d7db9aa` Use Set.compl and Disjoint for Complement and Disjointness When stating results about set complement or disjointness, prefer the standard mathlib idioms Set.compl and Disjoint ove…

## b822d5e03d182fba9a — Use Descriptive Verbs Prefer action verbs: exists, forall, map, lift, induce

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5a41a22a90a4d422` Use Descriptive Verbs Prefer action verbs: exists, forall, map, lift, induce

## 1989501f102d698547 — Use <| Over $ for Function Application Pipes In pipe chains and function application, use the back-pipe <| rather than $.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `60a2b5c21e853abd` Use <| Over $ for Function Application Pipes In pipe chains and function application, use the back-pipe <| rather than $. Do: have zero_lt_B : 0 < B := B_ineq.trans_lt' $ cast_pos…

## 33d6525e1c16ede65d — UpperCamelCase: AlgebraicGeometry/Scheme.lean

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5990b5d5c5dbe5da` UpperCamelCase: AlgebraicGeometry/Scheme.lean

## 059d1c6ee7c9b895ad — Unused Arguments: Use _ or Descriptive _name for Unreferenced Binders Unused arguments use _ or _name when the name is referenced in hypotheses.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `64756a74231d897f` Unused Arguments: Use _ or Descriptive _name for Unreferenced Binders Unused arguments use _ or _name when the name is referenced in hypotheses. Do: ∀ _ {x : α} (_x : x ≠ 0) — whe…

## 92b7f869baccb5a3b8 — Token 顺序：exists_j_of_forall_i 而非 forall_i_exists_j

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ef9a8ba9e129d610` Token 顺序：exists_j_of_forall_i 而非 forall_i_exists_j

## be35ae9cffed2e3053 — TODO Comments Should Record the Full Desired Statement TODO comments for unimplemented features should record the complete desired result, not a vague note.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e9917ec1efb98486` TODO Comments Should Record the Full Desired Statement TODO comments for unimplemented features should record the complete desired result, not a vague note. Do: -- TODO: add the f…

## a9674d6749fe1457aa — Symmetric Lemmas Use consistent patterns for symmetric lemmas: → iff_and, and_comm, and_assoc

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `22fe71312bded00d` Symmetric Lemmas Use consistent patterns for symmetric lemmas: → iff_and, and_comm, and_assoc

## f32bff6fca50d0d0f4 — Structure Fields: Docstring Capitalization Convention Definition docstrings start with uppercase.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a6fc43e09ccc3e59` Structure Fields: Docstring Capitalization Convention Definition docstrings start with uppercase. Structure field docstrings may start with lowercase. Do: Definition docstrings: "…

## 0b64cb425c36d35037 — Structure Field Casing Follows Field Kind Case structure fields according to what they represent, not by a single mechanical rule.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `80e93445a45ef411` Structure Field Casing Follows Field Kind Case structure fields according to what they represent, not by a single mechanical rule. Do: Use theorem-style naming for proposition-val…

## c03786c2c35ad1e55a — Split _iff APIs When Directions Need Different Hypotheses State each direction as a separate theorem when one direction needs weaker assumptions, then derive the _iff theorem from them.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ac9abf4e96b0b90b` Split _iff APIs When Directions Need Different Hypotheses Do: State each direction as a separate theorem when one direction needs weaker assumptions, then derive the _iff theorem…

## bc20ebe49743d176c7 — Set For image/preimage: image, preimage, range, restrict

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6d6b173947911a43` Set For image/preimage: image, preimage, range, restrict

## 9cdf323932a86a02bd — Reserve `ext` for genuine extensionality lemmas Use `ext` only for lemmas characterizing equality of arbitrary objects by their fields or evaluations.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f002ec5541928adf` Reserve `ext` for genuine extensionality lemmas Use `ext` only for lemmas characterizing equality of arbitrary objects by their fields or evaluations. Put such lemmas in the relev…

## e657d135dea351e3a1 — Rename tensorHom to tensor_hom in Category Theory When porting or writing category theory code, rename tensorHom to tensor_hom (snake_case).

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d493cf8a9cdbebe6` Rename tensorHom to tensor_hom in Category Theory When porting or writing category theory code, rename tensorHom to tensor_hom (snake_case). tensorHom is a Lean 3 remnant; Lean 4…

## bc0208a9e3e5c3bfb6 — Remove Legacy restate_axiom Prime Field Scaffolding Lean 4 ports should use canonical unprimed structure-field names without duplicated compatibility scaffolding.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3f57b437ddf01bc9` Remove Legacy restate_axiom Prime Field Scaffolding Lean 4 ports should use canonical unprimed structure-field names without duplicated compatibility scaffolding. Do: Rename struc…

## 5acae4c6b9bfd187de — Remove Genuine Syntactic Tautology Lemmas Delete tautology lemmas only after confirming the statement is not malformed by coercion placement.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `78277ac7ddb97e7d` Remove Genuine Syntactic Tautology Lemmas Delete tautology lemmas only after confirming the statement is not malformed by coercion placement. Do: Fix coercion annotations and coer…

## d3c603025b63e97406 — Rare exceptions permitted

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ee8a677a511d217b` Rare exceptions permitted

## aadc990c82322a76b6 — Put the More Complicated Side on the Left in _iff Lemmas When one side of an equivalence is syntactically more complicated or less canonical, put that side on the left and normalize toward the simpler side.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `69fb1819e970495b` Put the More Complicated Side on the Left in _iff Lemmas When one side of an equivalence is syntactically more complicated or less canonical, put that side on the left and normali…

## bb53e4a52751858799 — Preserve Role-Based Binder Tokens in Refactors Binder names encode role conventions in mathlib and should stay stable across refactors.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e868f8a5f873a7fa` Preserve Role-Based Binder Tokens in Refactors Binder names encode role conventions in mathlib and should stay stable across refactors. Do: Keep conventional role tokens such as M…

## be861c57e374629b45 — Prefer Pow / GPow Typeclass over HasPow R ℕ Prefer bundled Pow typeclass over unbundled HasPow with explicit exponent type.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4fd203da81a9582f` Prefer Pow / GPow Typeclass over HasPow R ℕ Prefer bundled Pow typeclass over unbundled HasPow with explicit exponent type. Reference (PR 10406, 奝):

## 99c994430c81ebd980 — Pow vs iterate Naming — Check for Existing Lemmas First Confusing naming hides existing lemmas.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6ee11747cf1be17c` pow vs iterate Naming — Check for Existing Lemmas First Confusing naming hides existing lemmas. Reference (PR 10158):

## 72fc0586fcd4925fd1 — Part with Existence Hypothesis Over Arbitrary Representative Selection When a Finpartition chooses a part containing a given element, prefer a definition that takes the existence hypothesis explicitly over one that picks an arbitrary eleme…

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `545a4de079e84729` part with Existence Hypothesis Over Arbitrary Representative Selection When a Finpartition chooses a part containing a given element, prefer a definition that takes the existence…

## d1bb787247d4676c61 — Numbered Suffixes t₁, t₂ over Primed t, t' In topology and mathematical contexts, t₁, t₂ (subscript) preferred over t, t'.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8889ff2b6147bef7` Numbered Suffixes t₁, t₂ over Primed t, t' In topology and mathematical contexts, t₁, t₂ (subscript) preferred over t, t'. Reference (PRs 9671, 9673, YaelDillies+sgouezel): "I pre…

## d99f0b53516cb3b379 — Nr Prefix for Number-Of Counting Constants When defining a constant that counts objects of a given type, use Nr (number of) as a prefix.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4bccc81bcce87e81` Nr Prefix for Number-Of Counting Constants When defining a constant that counts objects of a given type, use Nr (number of) as a prefix. Do: NrComplexPlaces, NrRealPlaces, NrRe₊ D…

## 0fece3b77fbec82a4b — NeZero n over n+1 When defining bounded order on Fin, prefer [NeZero n] constraint over forcing n+1.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c2615008b033bd18` NeZero n over n+1 When defining bounded order on Fin, prefer [NeZero n] constraint over forcing n+1. Reference (PR 9809):

## aa4c3b548f4b3d775a — Name the General Form with Base Name; Specialized Versions Get Suffixes When multiple versions of a lemma exist (e.g., sum_subgroup_pow_eq_zero for general and specific fields), keep the base name for the most general form and suffix the s…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `043bb9f402c11bea` Name the General Form with Base Name; Specialized Versions Get Suffixes When multiple versions of a lemma exist (e.g., sum_subgroup_pow_eq_zero for general and specific fields), k…

## a82415ac10b702c307 — Name and State Coercion Lemmas on Coercions, Not Projections Public lemmas about hom-like objects should be phrased in terms of coercions/application, not internal projections like .toFun.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8840342dc8860272` Name and State Coercion Lemmas on Coercions, Not Projections Public lemmas about hom-like objects should be phrased in terms of coercions/application, not internal projections lik…

## 94f81c53898097d69e — N+1 over n.succ for Consistency Prefer n+1 over n.succ for consistency with surrounding code.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a3cc4cd3df733b59` n+1 over n.succ for Consistency Prefer n+1 over n.succ for consistency with surrounding code. Reference (PR 10318, Ruben-VandeVelde):

## 097200fee409711979 — Mark protected on Single-Letter and Subscripted Names Single-letter theorem/definition names (especially those using Greek letters) and names with subscripts should be marked protected to avoid naming conflicts when the same letter is used…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1f79d2e4c4636776` Mark protected on Single-Letter and Subscripted Names Single-letter theorem/definition names (especially those using Greek letters) and names with subscripts should be marked prot…

## be0c9a48e52eb41b66 — LeftInverse over RightInverse for Injectivity LeftInverse is more idiomatic than RightInverse for proving injectivity — RightInverse.injective is a wrapper.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dffd1ae036194bdb` LeftInverse over RightInverse for Injectivity LeftInverse is more idiomatic than RightInverse for proving injectivity — RightInverse.injective is a wrapper. Reference (PR 9718, er…

## a29faf20e615b35dd8 — Keep Potentially Ambiguous Names Qualified When unqualifying names would make semantics depend on local open context, keep explicit qualification.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `43a10fcc4ea47a88` Keep Potentially Ambiguous Names Qualified When unqualifying names would make semantics depend on local open context, keep explicit qualification. Do: Keep forms such as Set.univ,…

## 9a8b0fee317d00cd53 — Keep Coercion Lemma Families Complete Add the basic companion lemmas (coe_one, coe_mul, coe_pow, coe_zpow, and direct-coercion compatibility lemmas) together when introducing a new coercion path.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a74e44930f575d11` Keep Coercion Lemma Families Complete Do: Add the basic companion lemmas (coe_one, coe_mul, coe_pow, coe_zpow, and direct-coercion compatibility lemmas) together when introducing…

## a9c2f85ac6e438dac5 — Keep Backward-Compatible Aliases When Compressing Long Names Rename cleanups that shorten unwieldy names should preserve migration paths when old names are still useful and not dangerously ambiguous.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f261a7f4cf08caf0` Keep Backward-Compatible Aliases When Compressing Long Names Rename cleanups that shorten unwieldy names should preserve migration paths when old names are still useful and not da…

## 8f0517c6224c74ee27 — Keep Abbreviation Tokens Lowercase in snake_case Names aemeasurable_withDensity_ennreal_iff, ae_withDensity_iff_ae_restrict Do not aEMeasurable_withDensity_eNNReal_iff or mixed-case abbreviation tokens inside snake_case names

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: `44beb06ad6cedf2f0a`, `48654a760620f22123`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `dc848b47fc72cd18` Keep Abbreviation Tokens Lowercase in snake_case Names Do: aemeasurable_withDensity_ennreal_iff, ae_withDensity_iff_ae_restrict Don't: aEMeasurable_withDensity_eNNReal_iff or mixe…

## 8007f470dec9b15c71 — Inequality naming: Use le/lt (not ge/gt) for first occurrence of ≤/< Use ge/gt to indicate arguments are swapped

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_style.
- Positive examples:
  - `fc062498f65e4802` Inequality naming: Use le/lt (not ge/gt) for first occurrence of ≤/< Use ge/gt to indicate arguments are swapped

## 98dea86d8a3706a69d — Inclusion for Subalgebra/Submodule Embeddings When defining the embedding map from a subalgebra (or submodule) to its parent, use the name inclusion (not ofLe).

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e4cdff6d1f01c218` inclusion for Subalgebra/Submodule Embeddings When defining the embedding map from a subalgebra (or submodule) to its parent, use the name inclusion (not ofLe). Canonical examples…

## 458d48b9efd24ecda2 — Filenames Start with Capital Letter File names follow Lean convention of starting with a capital letter.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c8c7d5c279b6a3cf` Filenames Start with Capital Letter File names follow Lean convention of starting with a capital letter. Do: ExtractGoal.lean Don't: extractGoal.lean Reference: PR 4595 — "I would…

## 32e9fc730bac5f63a3 — Dots for Namespaces Use dots to indicate namespace hierarchy: → Group.inverse_injective not inverse_injective_group

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7f6a5a45714199a4` Dots for Namespaces Use dots to indicate namespace hierarchy: → Group.inverse_injective not inverse_injective_group

## 0b5b3ab01b45ee2e76 — Don't Use "volume" When No Volume Measure Is Involved

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `a03b41d7a041c0ab` Don't Use "volume" When No Volume Measure Is Involved Reference (PR 10141):

## e2f0be566b3276fc39 — Do not use underscores in definition names Name definitions in `lowerCamelCase`, not `snake_case`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: `034aa1a5ee8c086963`, `44beb06ad6cedf2f0a`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d4ce5d24dac1f0bf` Do not use underscores in definition names Name definitions in `lowerCamelCase`, not `snake_case`. For example, write `shortComplexObj`, not `shortComplex_obj`. naming COVERED both

## 7b0f429ffcccd20387 — Do not repeat the namespace inside the identifier Inside `namespace Foo`, write `bar`, not `fooBar` or `FooBar`, unless extra disambiguation is genuinely necessary.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `b060287edd2eaf39` Do not repeat the namespace inside the identifier Inside `namespace Foo`, write `bar`, not `fooBar` or `FooBar`, unless extra disambiguation is genuinely necessary. naming EXTENDS…

## cd61eb2598bbd239e1 — Do not distinguish public names only by case or a trailing underscore Avoid identifiers whose only difference is capitalization, and do not use trailing `_` in public names.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `5829f2c0ba5797e6` Do not distinguish public names only by case or a trailing underscore Avoid identifiers whose only difference is capitalization, and do not use trailing `_` in public names. Choos…

## c710f9d8c2accbb050 — Distinguish equivalences from categorical isomorphisms Use `equiv` for equivalences (`α ≃ β`) and `iso` for categorical isomorphisms (`X ≅ Y`).

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `78a2e09c54054b65` Distinguish equivalences from categorical isomorphisms Use `equiv` for equivalences (`α ≃ β`) and `iso` for categorical isomorphisms (`X ≅ Y`). Name conversions between related no…

## 15f6253c9088bae358 — Distinct Names for Distinct Commands If two commands differ by only one character, rename one to avoid user confusion.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `917563f32076f0ac` Distinct Names for Distinct Commands If two commands differ by only one character, rename one to avoid user confusion. Do: on_goal and on_goals (only if both genuinely exist with…

## ef03d8bd183124345e — Constructor Naming: Of Preferred over From For constructor-style definitions that build a structure from data, prefer of_* naming over from_*.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `165152c0e2952b6f` Constructor Naming: Of Preferred over From For constructor-style definitions that build a structure from data, prefer of_* naming over from_*. Do: LaurentSeries.ofForallLtEqZero D…

## a30383ce0f5085d305 — CommMul / AddCommMul for Commutative Multiplicative/Additive Structures For commutative multiplicative and additive structures, prefer CommMul and AddCommMul as the canonical names.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a8155b14c2837cf9` CommMul / AddCommMul for Commutative Multiplicative/Additive Structures For commutative multiplicative and additive structures, prefer CommMul and AddCommMul as the canonical name…

## 26069aeee8314a26d4 — Bif for Bool-Result Conditionals; if for Propositions Use bif when the result type is Bool; use if for propositions.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `50ec940dbf4b1141` bif for Bool-Result Conditionals; if for Propositions Use bif when the result type is Bool; use if for propositions. Do: bif h then x else y when result is Bool-valued Don't: if h…

## 27c5ee6f14e0ef8857 — Avoid Using Backtick Code Blocks for Non-Lean Content Use backtick code blocks only for Lean code.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: `d591e20704aa678a9f`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f1a3386df45ec464` Avoid Using Backtick Code Blocks for Non-Lean Content Use backtick code blocks only for Lean code. For mathematical expressions or prose, use $...$ LaTeX or plain text. Do: Write…

## 58849143812f6ea7c8 — Avoid Unnecessary Lambdas in Theorem Statements Intended for Rewriting Do not include unnecessary fun lambdas in theorem statements that are meant to serve as rewrite rules.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `6d089157e18ba803` Avoid Unnecessary Lambdas in Theorem Statements Intended for Rewriting Do not include unnecessary fun lambdas in theorem statements that are meant to serve as rewrite rules. Every…

## 0f17a037a13dfd1b7b — Avoid .1/.2 Projection Notation — Use Full Field Names

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `239e2471207e1969` Avoid .1/.2 Projection Notation — Use Full Field Names Reference (PR 10147):

## f35a165edd71c18229 — Alias ⟨_, Name⟩ for Forward Direction of _iff Lemmas When attaching a canonical name to the forward direction of an _iff lemma, use alias ⟨_, Name⟩ := iff_lemma.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0a7169ae6cb62eac` alias ⟨_, Name⟩ for Forward Direction of _iff Lemmas When attaching a canonical name to the forward direction of an _iff lemma, use alias ⟨_, Name⟩ := iff_lemma. Use: alias ⟨_, ar…

## c85b53fc4f5fa27364 — Abbrev Over structure for Thin Wrapper Types When a definition is just a thin wrapper around another type (especially for category theory IsKan over Limits.IsInitial), prefer abbrev to avoid forcing structure nesting on users.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1dfb47b66535770b` abbrev Over structure for Thin Wrapper Types When a definition is just a thin wrapper around another type (especially for category theory IsKan over Limits.IsInitial), prefer abbr…

## 18a799386c4de01b6b — A ≠ 1 over 1 < a for Composable Inequality Use a ≠ 1 over 1 < a for composable inequality (use .ne' accessor).

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9026da1ac343a053` a ≠ 1 over 1 < a for Composable Inequality Use a ≠ 1 over 1 < a for composable inequality (use .ne' accessor). Reference (PR 9901, dupuisf): "a.natAbs ≠ 1 and a ≠ 1" over 1 < a

## 8c2ac9ee4530238091 — (α := αᵒᵈ) Dual View Trick When a structure needs a dual view without a separate definition, use the (α := αᵒᵈ) syntax to get the dual type without additional definitions.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6e33fde983892f63` (α := αᵒᵈ) Dual View Trick When a structure needs a dual view without a separate definition, use the (α := αᵒᵈ) syntax to get the dual type without additional definitions. Do: Use…

## a34de50c0301cabb06 — Use nonZeroDivisorsLeft / nonZeroDivisorsRight as Submonoid Types For one-sided zero-divisor predicates, define nonZeroDivisorsLeft and nonZeroDivisorsRight as Submonoid types (not bare predicates), enabling use of Submonoid.pow_mem and re…

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `55600de3b80226cf` Use nonZeroDivisorsLeft / nonZeroDivisorsRight as Submonoid Types For one-sided zero-divisor predicates, define nonZeroDivisorsLeft and nonZeroDivisorsRight as Submonoid types (no…

## 2c5c07f7c27d3439a2 — Type-Valued Fields with Acronyms Follow mathlib Conventions When a structure has a type-valued field whose name is an acronym (e.g., NT for "nonterminal"), follow existing mathlib conventions for that acronym's casing.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `239940f2e7cb401b` Type-Valued Fields with Acronyms Follow mathlib Conventions When a structure has a type-valued field whose name is an acronym (e.g., NT for "nonterminal"), follow existing mathlib…

## 91f60d69bf526275fa — To_additive on Doc Comment Annotations to_additive can be applied to doc comment annotations.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `40a61bd539f9dfd6` to_additive on Doc Comment Annotations to_additive can be applied to doc comment annotations. Reference (PR 9490, Vierkantor):

## 2836095342888a0481 — Map_smul Reserved for True Preserving Case; Use map_smul' for Semilinear/Equivariant When defining a morphism class that involves scalar multiplication, reserve map_smul for the "true" case where the scalar action is preserved identically.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `da1e207283a12faa` map_smul Reserved for True Preserving Case; Use map_smul' for Semilinear/Equivariant When defining a morphism class that involves scalar multiplication, reserve map_smul for the "…

## d9586684f28882542e — Make Arguments Implicit When Inferable from Other Hypotheses When a hypothesis already mentions an argument (e.g., hA : IsUnit A.det), that argument can be made implicit using {}.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6874975b4f807c13` Make Arguments Implicit When Inferable from Other Hypotheses When a hypothesis already mentions an argument (e.g., hA : IsUnit A.det), that argument can be made implicit using {}.…

## 728f8c4d07a96910e9 — HasFiniteFibers: Use a Structure, Not a Typeclass, Unless Inference Is Reliable When defining a property like HasFiniteFibers, do not automatically make it a typeclass.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b0ec6398720ab3c1` HasFiniteFibers: Use a Structure, Not a Typeclass, Unless Inference Is Reliable When defining a property like HasFiniteFibers, do not automatically make it a typeclass. Only use a…

## 8539a57780329de521 — Do Not Expand Mathematical Abbreviations in Definitions When defining a concept with a standard abbreviation (e.g., primitiveCharacter for "primitive Dirichlet character"), do not expand the abbreviation in the definition name.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8806086d3a72fcab` Do Not Expand Mathematical Abbreviations in Definitions When defining a concept with a standard abbreviation (e.g., primitiveCharacter for "primitive Dirichlet character"), do not…

## 1ce96c980e89714c53 — Delaborator/Notation Options Documented in Docstrings When a tactic responds to options like pp.all, document this.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0b6109f575a2a7e9` Delaborator/Notation Options Documented in Docstrings When a tactic responds to options like pp.all, document this. Do: "The tactic responds to pretty printing options. For exampl…

## af9d2646d663c04148 — Copyright: Single Author Name File copyright headers list one primary author.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `eb4fefaf109ee27b` Copyright: Single Author Name File copyright headers list one primary author. Do: Copyright (c) 2023 Sam v. Gool Don't: Multiple authors unless both contributed significantly Refe…

## 3a8b40bcf5d7788d92 — American English only

- Severity: `may`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a746d4da3a511e01` American English only

