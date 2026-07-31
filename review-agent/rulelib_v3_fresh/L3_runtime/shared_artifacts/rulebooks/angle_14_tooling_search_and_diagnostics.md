# Angle 14 Rulebook — Tooling, Search, And Diagnostics

Frozen output from `l2_consolidator_v2`.

## 65c3d1d55dd7d1c49e — If the main entry is recall-only or #check-only, it must use a plain block comment /- ...

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `d8d05bf246fd407a` If the main entry is recall-only or #check-only, it must use a plain block comment /- ... -/, not a declaration docstring /-- ... -/.

## 78d0d1b1b5e1861c8c — Strategy 2: Type-Based Search by type signature: Use pattern matching:

- Severity: `should`
- Scope: `tooling`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_guide, mathlib_taste_loop_abstract.
- Positive examples:
  - `c3e3d952b1ad016c` Strategy 2: Type-Based Search by type signature: Use pattern matching:
  - `76e1b447d542746a` Tip 1: Use OR Patterns
  - `e8a58780b1c060f0` Examples that work well: Important caveat - Simple name searches often fail: Why simple names fail: Loogle searches by *type structure*, not text matching. For text/name searches,…

## 764b4ed9046293f1ed — Tip 5: Use #check After Finding

- Severity: `should`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `44fa6a0a83f589eb` Tip 5: Use #check After Finding
  - `979e652764064e4c` Quick Checks
  - `a18a1802d9676d22` Tip 4: Check Related Files

## 5b65be7633df07d333 — _ - Wildcard for any term

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `1230e84568341067` _ - Wildcard for any term
  - `7aa70619fb030beb` ?a, ?b, ?c - Type variables (can match any type)

## 15b53379f132794f9a — Use `#synth` to check instance availability, and add only genuinely missing instances When deciding whether a new instance is needed, test with `#synth` rather than `#check`.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_guide.
- Positive examples:
  - `e2d8858c3cf572eb` Use `#synth` to check instance availability, and add only genuinely missing instances When deciding whether a new instance is needed, test with `#synth` rather than `#check`. If i…
  - `90cf856b37d3b2db` If truly missing:

## dc282ac0465158f1a9 — Tip 2: Limit Results

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `c215c9a4c93ee0fc` Tip 2: Limit Results
  - `2e668b1d284ee1c0` Tip 3: Combine Strategies

## 990f77b17b53275c97 — Prefer Specific Imports

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `42854183016e23d3` Prefer Specific Imports
  - `b4023c6de63c0d66` Import Order

## 0232a8a80c4c4428e8 — Philosophy: Search Before Prove DON'T: Spend hours proving something mathlib already has DO: Invest time in thorough searching first Mathlib contains over 100,000 theorems.

- Severity: `should`
- Scope: `tooling`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_guide, mathlib_taste.
- Positive examples:
  - `7aff944af3629c20` 引用 theorem 用粗体：Use @[mul_left_inv].
- Negative examples:
  - `c9603a8c6364598b` Philosophy: Search Before Prove DON'T: Spend hours proving something mathlib already has DO: Invest time in thorough searching first Mathlib contains over 100,000 theorems. The pr…

## 9c5bae55c53611e402 — Mathlib Integration Guide This reference provides comprehensive guidance for finding, importing, and using mathlib lemmas effectively.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_guide, mathlib_taste.
- Positive examples:
  - `21ae0ffc3ccdb51d` Mathlib Integration Guide This reference provides comprehensive guidance for finding, importing, and using mathlib lemmas effectively.
  - `eab859f1dd56a72f` Lemma 命名：描述结论而非证明方法；包含关键变量名

## 95743fe7aa6616d62d — Look for building blocks Mathlib might have pieces you can combine Example: No direct condExp_indicator but has condExp_const + condExp_mul

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_guide, mathlib_taste.
- Positive examples:
  - `9267efb9061f7e92` Look for building blocks Mathlib might have pieces you can combine Example: No direct condExp_indicator but has condExp_const + condExp_mul
  - `e6c06d72422d8c37` have / let：by 与 have 同行，不关长度

## 1d6d59caba6e6c14c3 — Imports and module placement are part of the design: keep dependencies as light and local as the mathematics allows.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `2deef3b79eff7334` Imports and module placement are part of the design: keep dependencies as light and local as the mathematics allows. Dependencies, Tooling, And Performance
  - `a85385dc56b76ab9` After moving, generalizing, or deleting code, re-audit imports, module boundaries, and compatibility aliases in the same change. Dependencies, Tooling, And Performance

## 7a5d46101cfac421e7 — Command-Line Search (For AI Assistants and Power Users) Basic file search: Example workflow:

- Severity: `should`
- Scope: `tooling`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `ffa73b6b9fc70a4f` Command-Line Search (For AI Assistants and Power Users) Basic file search: Example workflow:
  - `c475685acfe64f2b` Quick Reference Workflow This search workflow saves hours compared to reproving existing lemmas!

## 87259f97ed7d7c80a1 — 规则分层说明 | 层 | 定义 | 处理方式 | |----|------|---------| | 官方规则 | 直接来自官方来源页面 | 直接使用，以官方为准 | | 经验规则 | 从 57 批 PR review 中提炼 | 需对照官方，标注适用范围 | | 实现细节 | 与库贡献 taste 无关的内部实现 | 删除或移出 skill |

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0361c44e71323736` 规则分层说明 | 层 | 定义 | 处理方式 | |----|------|---------| | 官方规则 | 直接来自官方来源页面 | 直接使用，以官方为准 | | 经验规则 | 从 57 批 PR review 中提炼 | 需对照官方，标注适用范围 | | 实现细节 | 与库贡献 taste 无关的内部实现 | 删除或移出 skill | ---

## 6c16445c3323ab5908 — 数学术语正确大小写：subgroup 而非 SubGroup

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5eb5a34100474e9c` 数学术语正确大小写：subgroup 而非 SubGroup

## d2af1504e61dd118bf — 完整句以句号结尾；祈使描述不结尾

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f881d1ad9c3be447` 完整句以句号结尾；祈使描述不结尾

## f7ccd81f03f1bcaea5 — 变量命名：G/H=群，R=环，K/𝕜=域，E/V=向量空间，μ/ν=测度

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9dcea98b058faed7` 变量命名：G/H=群，R=环，K/𝕜=域，E/V=向量空间，μ/ν=测度

## 9db7217ac6325ab44c — 匿名函数：用 · 而非 λ；用 fun 而非 λ

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ebdcc8533f963b2e` 匿名函数：用 · 而非 λ；用 fun 而非 λ

## 7c5e0eb0004ba2bc5f — |- - Turnstile (for conclusions)

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `2a66eefb8bac9d8e` |- - Turnstile (for conclusions)

## 70cc33e8daff07b74a — Verify No Custom Axioms Should show only standard mathlib axioms: Classical.choice propext Quot.sound

- Severity: `should`
- Scope: `definition`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_style.
- Positive examples:
  - `9d2484e508982c1c` Verify No Custom Axioms Should show only standard mathlib axioms: Classical.choice propext Quot.sound

## b708c87435729e863c — Try alternative phrasings "continuous preimage compact" → "compact preimage continuous" "integral sum" → "sum integral"

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `868699f2c7b65cf0` Try alternative phrasings "continuous preimage compact" → "compact preimage continuous" "integral sum" → "sum integral"

## b453ed580bd086388e — Transparency：def = semireducible；abbrev = reducible（需性能证据）

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c515eaf1487507cc` Transparency：def = semireducible；abbrev = reducible（需性能证据）

## c8417ce020bf09df9d — Testing in isolation Note: the goal name is schematic here; replace it with the actual proposition you are testing.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `c63bc53c5253293b` Testing in isolation Note: the goal name is schematic here; replace it with the actual proposition you are testing.

## bf6f761041cc8435d5 — Teach tooling about autogenerated declarations, formatting contracts, and expected syntactic forms instead of piling on manual exceptions.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `4536d1022090f7ab` Teach tooling about autogenerated declarations, formatting contracts, and expected syntactic forms instead of piling on manual exceptions. Dependencies, Tooling, And Performance

## 2304c193ae0e551c37 — Strategy 5: File Organization-Based Mathlib is organized hierarchically: Navigate by topic:

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `06ce028106ab7287` Strategy 5: File Organization-Based Mathlib is organized hierarchically: Navigate by topic:

## ee09d5c6cc60f38113 — Strategy 4: Name Convention-Based (For Grep Search) Mathlib follows consistent naming conventions - useful for grep, not loogle: Implications: conclusion_of_hypothesis Equivalences: property_iff_characterization Properties: structure_prope…

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `37128fc1a175889a` Strategy 4: Name Convention-Based (For Grep Search) Mathlib follows consistent naming conventions - useful for grep, not loogle: Implications: conclusion_of_hypothesis Equivalence…

## dca32bcd20d679de5e — Strategy 3: Type Signature-Based (Loogle's Killer Feature) When to use: You know what types should go in and out, but do not know the exact name.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Negative examples:
  - `03bab213efaaa15b` Strategy 3: Type Signature-Based (Loogle's Killer Feature) When to use: You know what types should go in and out, but don't know the exact name. Key insight: Loogle's type pattern…

## 5b7fd2b340874e2f8e — Strategy 1: Keyword-Based Use domain keywords: Include alternative spellings:

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `66494a0f74051425` Strategy 1: Keyword-Based Use domain keywords: Include alternative spellings:

## f9b744bb143e0105c1 — Simp：非终局 simp 不要 squeeze；终局 simp 可 squeeze

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `278964296bef7229` simp：非终局 simp 不要 squeeze；终局 simp 可 squeeze

## b22482e87dba10d62c — Search for existing API before adding anything new Before introducing a definition, lemma, instance, or helper, search Mathlib first (`exact?`, `apply?`, `library_search`, `#find`, `Loogle`, grep, `#synth`).

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `90e971e4f6ee7c3d` Search for existing API before adding anything new Before introducing a definition, lemma, instance, or helper, search Mathlib first (`exact?`, `apply?`, `library_search`, `#find`…

## 2d05dca03182882f8a — Remove linter suppressions, temporary imports, and workaround flags only after verifying that the underlying issue is gone in the active toolchain.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `91812fd00364fd30` Remove linter suppressions, temporary imports, and workaround flags only after verifying that the underlying issue is gone in the active toolchain. Dependencies, Tooling, And Perf…

## be22e77d5dbfde9d1f — Prefer reusable pure utilities and shared helpers over duplicated script-local logic, shell-fragile glue, or ad hoc IO wrappers.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `52d0d97d26ec1c92` Prefer reusable pure utilities and shared helpers over duplicated script-local logic, shell-fragile glue, or ad hoc IO wrappers. Dependencies, Tooling, And Performance

## 6e92329981dcf403c9 — Normal forms：s.Nonempty 而非 ∃ x, x ∈ s

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `bf3c50bbd1af6d36` Normal forms：s.Nonempty 而非 ∃ x, x ∈ s

## c98c600080f46c5c18 — Naming Your Own Lemmas (Mathlib Style) Follow conventions for future mathlib contributions:

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `5d4b93f5005c5947` Naming Your Own Lemmas (Mathlib Style) Follow conventions for future mathlib contributions:

## 5f18faed958b807538 — Missing Tactic Imports When you see "unknown identifier 'ring'":

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `baae982993e1c1d9` Missing Tactic Imports When you see "unknown identifier 'ring'":

## 0e383a1c9ed0273a57 — Meta code and tooling should preserve goal state, context, and typed structure explicitly instead of relying on stringly conventions.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `6f17fee545cb8d45` Meta code and tooling should preserve goal state, context, and typed structure explicitly instead of relying on stringly conventions. Dependencies, Tooling, And Performance

## 5ef488d7c00de533e1 — Make diagnostics precise and allow justified suppressions Linter messages, review diagnostics, and automated checks should describe the actual problem directly, not a misleading proxy.

- Severity: `should`
- Scope: `tooling`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5451ffef192f90f9` Make diagnostics precise and allow justified suppressions Linter messages, review diagnostics, and automated checks should describe the actual problem directly, not a misleading p…

## ad87132c4d1fdd0a17 — Lean 标识符用反引号： foo

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e56b1ebe9af88c66` Lean 标识符用反引号： foo

## 68b5f1969ebb96906a — Keep debug tracing in trace infrastructure and reserve user-facing errors for actual semantic failures.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `1da2266c032b3813` Keep debug tracing in trace infrastructure and reserve user-facing errors for actual semantic failures. Dependencies, Tooling, And Performance

## 33cc9422f5c72c5035 — In-Editor Search (For Human Users) VS Code with Lean extension: Note: This is for human users working in VS Code, not available to AI assistants.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `5b96e1df46c21cd9` In-Editor Search (For Human Users) VS Code with Lean extension: Note: This is for human users working in VS Code, not available to AI assistants. Tactic-based search: Note: goal b…

## 2717d847d3793769a1 — Fix performance by removing wasted work, elaboration friction, and duplicated computation before raising budgets, timeouts, or heartbeats.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `807220f7ea724489` Fix performance by removing wasted work, elaboration friction, and duplicated computation before raising budgets, timeouts, or heartbeats. Dependencies, Tooling, And Performance

## a40defce6706bd58e3 — Diagnostics should name the exact local failure and expected correction, not merely echo a parser or elaborator symptom.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `bb07cf6dbd7c7560` Diagnostics should name the exact local failure and expected correction, not merely echo a parser or elaborator symptom. Documentation, Diagnostics, And Compatibility

## ccf1f08f358fc2970c — Common Imports by Domain Analysis: Measure Theory: Probability: Algebra: Topology:

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `6edbd15385b96d5a` Common Imports by Domain Analysis: Measure Theory: Probability: Algebra: Topology:

## c62dd9ed987a6db553 — Calc：左对齐，· 不缩进

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5b95da58c414d524` calc：左对齐，· 不缩进

## 8b272edf1298847b49 — Appendix B: Rule Quality Guide | Status | Meaning | |--------|---------| | *(no marker)* | Official Lean Community rule, verified against source | | ⚠️ | Experience rule with known nuance — verify before applying | | 🔶 | Experience rule wi…

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `027b66a7cfcb6070` Appendix B: Rule Quality Guide | Status | Meaning | |--------|---------| | *(no marker)* | Official Lean Community rule, verified against source | | ⚠️ | Experience rule with know…

## d3e2d2fe3601fb4702 — > - Function arrow

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `04d2dcfa7a627274` -> - Function arrow

## d05f75ae55737d15be — 10-official/ — 官方 Lean Community 规则 ✅ 本目录内容已从官方来源页面提取完成。 上次更新：2026-03-26

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a71ef5cbc5e5b35c` 10-official/ — 官方 Lean Community 规则 ✅ 本目录内容已从官方来源页面提取完成。 上次更新：2026-03-26

## 4e291803fe6c75a391 — Pp.unicode Settings Affect CI Test Behavior When submitting meta-level PRs (especially those changing printer behavior), be aware that CI may run with non-default pp.unicode settings.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cb0a392881cf0026` pp.unicode Settings Affect CI Test Behavior When submitting meta-level PRs (especially those changing printer behavior), be aware that CI may run with non-default pp.unicode setti…

## 93ca10f31b0583f846 — Inspect generated terms and exact errors when debugging When debugging elaboration, coercions, or proof-state issues, inspect what Lean actually produced instead of guessing.

- Severity: `may`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `cef770c9b448a27c` Inspect generated terms and exact errors when debugging When debugging elaboration, coercions, or proof-state issues, inspect what Lean actually produced instead of guessing. Use…

## a90238aac665001466 — Check if it's a special case Maybe mathlib has more general version Check class hierarchy: Continuous vs ContinuousOn

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_guide.
- Positive examples:
  - `a08e5afb10be75b3` Check if it's a special case Maybe mathlib has more general version Check class hierarchy: Continuous vs ContinuousOn

## 50f468f28cf094678b — #guard_msgs in for Tactic Test Assertions When testing that a command or tactic produces expected output (error messages, suggestions), #guard_msgs in gives clean, direct assertions without complex MetaM wrappers.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `506afb818ea7a790` #guard_msgs in for Tactic Test Assertions When testing that a command or tactic produces expected output (error messages, suggestions), #guard_msgs in gives clean, direct assertio…

