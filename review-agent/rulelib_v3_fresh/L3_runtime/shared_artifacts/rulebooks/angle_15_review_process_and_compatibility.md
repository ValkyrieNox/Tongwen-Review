# Angle 15 Rulebook — Review Process And Compatibility

Frozen output from `l2_consolidator_v2`.

## 50548ba63a0f297e86 — When forward-porting from mathlib3, keep commits one-to-one with the original mathlib3 commits, and when updating forward-port SHA metadata, always use the newest available mathlib3 SHA rather than moving backward to an older SHA.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 18
- Conflicts: `52dfd10b9d03e001fa`
- Rationale: Merged 18 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1e2016ae4992d4d5` Keep #align_import Baselines Updated During Forward Ports Do: Update #align_import commit hashes when rebasing onto newer mathlib3 baselines or when source-range provenance change…
  - `47fee4984e0a8479` Use #align_import in Forward Ports to Preserve History When forward-porting from a mathlib3 SHA that is not HEAD, use #align_import to record the source commit and preserve the al…
  - `f93f6945162ca4af` Port New Files as Ports, Not Forward-Ports When porting a file that has no mathlib3 equivalent, use start_port.sh rather than treating it as a forward-port. Do: Review port qualit…
- Negative examples:
  - `7b7f3a8c65c2d3a1` Forward-Ports: One Commit per Mathlib3 PR When forward-porting, keep commits one-to-one with mathlib3 commits. Do: One commit per mathlib3 PR Don't: Combine multiple mathlib3 PRs…
  - `ae9860b0bdca4f76` Golfing Directly in Mathlib4 Is Preferred Proof golfing should be done directly in Mathlib4, not via mathlib3→forward-port. Do: Submit golf PR directly targeting Mathlib4 Don't: G…
  - `877752ee6f8bcba7` Don't Move SHA Labels Backward When updating forward-port SHA metadata, use the newest available mathlib3 SHA — never move backward to an older SHA. Do: Use the latest mathlib3 SH…

## 62ccec53aaea46d85b — Don't Merge Before CI Finishes

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 9
- Conflicts: none
- Rationale: Merged 9 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e3cd2f442fa6d7ba` Split Infra Path Moves from Feature PRs Large path moves that affect CI, scripts, or cache locations should land first as dedicated setup work. Do: Land repository path moves and…
  - `cda299fb6dcc3888` Prefer Syntax-Aware Enforcement for "No # Commands in Library Files" Text-only CI checks can misclassify comments/doc code blocks as commands. Do: enforce the policy with parser/l…
  - `a1d5a0274e04b9ce` Open Port PRs from Repository Branches With CI Access Port workflow depends on full CI and cache integration. Do: Open port PRs from repository branches that run the full project…
- Negative examples:
  - `c54e0ad04c7a3174` Don't Merge Before CI Finishes Reference (PR 10147):
  - `e312c60ca6c9d417` CI Must Fail on Unexpected Stdout Noise Do: Add CI checks that fail when build logs contain unexpected stdout marker lines. Don't: Allow stdout-noise regressions to pass CI silent…

## 298b662e1c20611d9c — Keep Scope Tight Unrelated files and features must be split into separate PRs.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 7
- Conflicts: `50683e8c30a5341fba`, `50c02ef04f0aae23ec`, `b4cc21eb56789a846e`
- Rationale: Merged 7 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d7a97966cd20c435` Keep Scope Tight Unrelated files and features must be split into separate PRs.
  - `c58226fb28aad4df` Keep Feature PRs Free of Unrelated Cosmetic Churn Feature PRs should not include broad style cleanups unrelated to the feature itself. Do: Keep cosmetic rewrites ($/<|, parenthese…
  - `b42e3a3c5c803ea9` Splitting Files Is Reversible; Merging Is Not — Prefer Splitting When Uncertain When uncertain about whether to split a new file or add to an existing one, prefer splitting. Mergi…

## 7f1278617fd9d3fd2e — Preserve compatibility when renaming declarations or modules When renaming or moving declarations, provide `@[deprecated]` aliases; when moving files, leave a deprecated shim module at the old path when appropriate.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 5
- Conflicts: `1cc8462edc72b5171c`
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `b1fefca0d4981a29` Preserve compatibility when renaming declarations or modules When renaming or moving declarations, provide `@[deprecated]` aliases; when moving files, leave a deprecated shim modu…
  - `92a7773f9faa8636` Provide compatibility shims for moved modules when needed If a module is moved, split, or replaced, leave a thin file at the old path that imports the new location or uses the sta…
  - `069581a180ba203e` Keep Port-Compatibility Lemmas as Deprecated Bridges Ports should preserve compatibility surfaces while downstream rewrites migrate. Do: Keep compatibility lemmas and mark them @[…

## 57171bae1a7fba9e89 — New Linter Suppressions Must Be Local and Justified For new temporary lint suppressions, prefer explicit local @[nolint ...] with a reason and upstream tracking link.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `987e8ef6f0b4a205` New Linter Suppressions Must Be Local and Justified For new temporary lint suppressions, prefer explicit local @[nolint ...] with a reason and upstream tracking link. Do: Add loca…
  - `04f1607d720cf6f1` Porting Notes for Lint Suppressions Must Name the Lint and Sit Adjacent When a lint suppression is intentionally kept, the nearby breadcrumb must be grep-friendly and local. Do: P…
  - `a497040d9554b1bc` Mark Temporary to_additive Drift With Local Porting Notes When additive names or alignments are temporarily out of sync with upstream during a forward port, make that drift explic…

## 169f0720d645615ac6 — Missing Conditions in Docstrings Should Be Added When a docstring is missing a necessary condition, add it.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `11fe6606d60c58ae` Add Docstrings to Notation Declarations So #print Is Useful Notation declarations should have docstrings so that #print gives useful output. Do: Add a docstring above notation dec…
  - `e23e7a2a6e8e5449` Formula-Heavy Feature PRs Need Source-Provenance Notes When code includes large generated formulas, reviewers expect provenance notes either in docstrings or nearby comments. Do:…
  - `d2def6640f7dc929` Meta Code Conventions unsafe functions need docstrings explaining the precondition the caller must guarantee. to_additive existing when the additive counterpart already exists — a…
- Negative examples:
  - `31caa001c37cf0d8` Missing Conditions in Docstrings Should Be Added When a docstring is missing a necessary condition, add it. Do: docstring: ... requires P x * Q z ^ 2 = Q x * P z ^ 2 Don't: Leave…

## 8cfcf546889e655c36 — Keep Existing #align Entries During Cleanup Cleanup PRs should preserve valid alignment metadata.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 5
- Conflicts: `55554098862d00708e`, `c2f4b62447fad29a08`
- Rationale: Merged 5 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `ceee5c904f1a5f9c` Keep Existing #align Entries During Cleanup Cleanup PRs should preserve valid alignment metadata. Do: Keep working #align entries when removing duplicate declarations or refactori…
  - `e5c170fc4d920090` Renames and #aligns Should Land Together When renaming during a port, add the #align in the same pass. Delaying #aligns until later is error-prone and makes review harder.
  - `639151066becb4af` #align Cleanup PRs Must Stay #align-Only When a PR is opened to repair broken or phantom alignments, keep the scope on alignment metadata. Do: Fix incorrect or missing #align entr…

## 8dbdabbc6211874dbd — #align Targets Must Already Exist Only add #align entries when the target mathlib4 declaration is present.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 5
- Conflicts: `3158417392265c8751`
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `65be1f99c6baf284` #align Targets Must Already Exist Only add #align entries when the target mathlib4 declaration is present. Do: Coordinate merge order across paired PRs so target declarations exis…
  - `b3506d0900c39062` Keep #align Attached with No Spacer Lines #align entries should be visually and semantically attached to their declaration. Do: Place each #align immediately after the declaration…
  - `35361722a1066f2d` #align Location: Companion File First, Init.Align as Last Resort If the Lean 3 companion file already exists in mathlib4, put the #align there. Use Mathlib.Init.Align only for unp…

## aac457f2fac7066e4a — Official Lean Convention @[deprecated] on rename — always add deprecated alias with since date.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e23c564946865c2e` Official Lean Convention @[deprecated] on rename — always add deprecated alias with since date. noncomputable does not propagate upward. abbrev over def when transparency is neede…
  - `72630df6094e9920` [@deprecated] Alias Mandatory on Renames When renaming theorems, always add [@deprecated] alias for the old name. Reference (PR 9800, YaelDillies): "Could you please add the [@dep…
  - `7824d0a6be1de1eb` @[deprecated] Is Mandatory on All Renames @[deprecated] is not optional — it must be added on all renames to detect downstream uses of old names. Reference (PRs 10076, 10077, j-lo…
- Negative examples:
  - `1577181f07810912` Rapid Rename Windows — Only Alias Original to Final When renames happen in quick succession, only create a deprecation alias from the original name to the final name. Do not creat…

## 810a9430a271472033 — Keep #align Out of Tactic-Internal Declarations Keep #align coverage on stable user-facing declarations.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `82bae61470c71d55` Prefer Deprecate-or-Generalize Transitions Over Silent Deletion When old lemmas are still user-facing and replacements are not one-line obvious, reviewers prefer migration-friendl…
  - `83b2dfcb80895ca3` CLI Changes Must Cover Missing-Input Behavior User-facing command changes must specify and test behavior for unmatched paths and unavailable artifacts. Do: Add examples and tests…
- Negative examples:
  - `ec54461eda3d2df6` Keep #align Out of Tactic-Internal Declarations Do: Keep #align coverage on stable user-facing declarations. Don't: Add #align entries for tactic-internal helper declarations.
  - `e423cf502887203c` Keep Refactors API-Nonregressive Do: Preserve existing user-facing declarations during refactors, or land explicit compatibility replacements in the same PR. Don't: Merge refactor…

## c88bc662c7a3ccd870 — Set_option maxHeartbeats May Be Avoidable with deriveNat or letI Before adding set_option maxHeartbeats, check whether deriveNat or letI short-cut instances can avoid the timeout.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c1342fef75268d8e` @[coe] Required on Coercion Definitions When a coercion definition doesn't work with FunLike, check whether @[coe] attribute is missing. Do: Add @[coe] to the coercion definition…
- Negative examples:
  - `6f5f4dc50426533b` set_option maxHeartbeats May Be Avoidable with deriveNat or letI Before adding set_option maxHeartbeats, check whether deriveNat or letI short-cut instances can avoid the timeout.…
  - `e9a345466c5675c8` Use Classical! Not Classical to Avoid Unwanted Instances classical pulls in TC instances that classical! avoids. Do: Replace classical with classical! when unwanted DecidableEq or…

## 887a32e209a9d4b3fe — Separate renames from semantic changes A pure rename should not also change statement shape, argument order, or behavior.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `81323008b89b81f4` Separate renames from semantic changes A pure rename should not also change statement shape, argument order, or behavior. If semantics change, introduce a new declaration under a…
  - `3a89d818a34c3bc6` Split Rename-Only Work from Semantic Changes Large rename passes should land separately from behavior or theorem-content changes. Do: Send rename/casing churn in a dedicated PR wh…
  - `fb9cd23e766a3b5b` Rename-Only PRs Must Preserve Declaration Kind and Formatting Scope Pure rename PRs should stay token-focused. Do: Keep declaration kinds (theorem/lemma) unchanged unless there is…

## a0a44fe805c4a979a6 — Porting Notes Must Explain the Local Diff Porting breadcrumbs should be readable against nearby code without reopening the full PR thread.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `14ac84d3e520bdef` Porting Notes Must Explain the Local Diff Porting breadcrumbs should be readable against nearby code without reopening the full PR thread. Do: Write each Porting note: so reviewer…
  - `75d4bbf04df5d639` Porting Notes Must Name Their Target Porting breadcrumbs must be unambiguous when multiple nearby declarations exist. Do: State explicitly which declaration or proof a Porting not…
  - `26ebf7c7758016a2` Porting Notes Must Sit Immediately Above the Affected Code Porting breadcrumbs are only useful when they are local to the code they explain. Do: Place each Porting note: directly…

## 2888ae0b465e5ff2da — New Tactic Modules Need Dedicated Test Files Add a focused test/*.lean file that exercises each new tactic or elaborator module, including at least one edge-case or mixed-typing example.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `e726c7ad07c99f7b` New Tactic Modules Need Dedicated Test Files Do: Add a focused test/*.lean file that exercises each new tactic or elaborator module, including at least one edge-case or mixed-typi…
  - `94a6ba36f5953079` norm_cast Linter: LHS Must Contain at Least One coe norm_cast linting fails when the LHS of a lemma doesn't contain a coercion. Do: Ensure LHS has a coercion before tagging with n…
  - `cd6010971a533066` A bug fix is not finished without a regression test that exercises the broken path, and user-visible output changes deserve message-level tests. Review Scope And Change Hygiene

## 27551fa7491591ce66 — Keep Mathport Baseline-to-Head Diff Reviewable Port review blocks when reviewers cannot isolate manual edits from generated baseline.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e82451a997763ca5` Refresh from Latest Port Baseline Before SHA-Only Sync SHA-sync work should stay diffable against the latest generated baseline. Do: Merge or replay the latest start_port.sh outpu…
  - `3cbcddb5831f4296` Rebuild Hard-To-Trace Port Files from Fresh Baseline When diff provenance is unclear, reset to a known generated baseline first. Do: Replace the file with fresh mathport output an…
- Negative examples:
  - `209b72619638b13e` Keep Mathport Baseline-to-Head Diff Reviewable Port review blocks when reviewers cannot isolate manual edits from generated baseline. Do: Rebase or regenerate the branch so review…

## d48f8c6f7f912fccbd — Document positivity Exceptions with Porting Notes When a proof must avoid positivity (because it causes whnf timeouts), add a porting note documenting this.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c661c4263b03c9ac` Document Every nolint with a Porting Note Every nolint directive needs an explanation in a porting note, even when the nolint seems self-explanatory. Do: Add -- Porting note: why…
- Negative examples:
  - `ada4753c3756659c` Document positivity Exceptions with Porting Notes When a proof must avoid positivity (because it causes whnf timeouts), add a porting note documenting this. Do: Add a porting note…
  - `cf4e266a2d000e31` Use Explicit Type Ascriptions for Quotient Elaboration When porting quotient types, adding explicit type ascriptions significantly speeds up elaboration and avoids whnf timeouts.…

## 86792e52b90f4734a0 — Deprecated Token Families Must Migrate to Canonical Replacements When a token family is deprecated, move new declarations to the canonical replacement family and keep compatibility via deprecations.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_taste, mathlib_taste_loop_abstract.
- Positive examples:
  - `dfa7e343cdad3514` Deprecated Token Families Must Migrate to Canonical Replacements When a token family is deprecated, move new declarations to the canonical replacement family and keep compatibilit…
  - `58b7d391bac138df` Deprecation：6 个月后可删除 deprecated declarations
  - `e4e78e65346c1f0f` When a workaround, deprecation, or compatibility shim remains, explain the stable reason it still exists. Documentation, Diagnostics, And Compatibility

## 3158417392265c8751 — Align to the Nearest Useful Generalized Statement #align targets do not need strict syntactic identity.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: `8dbdabbc6211874dbd`
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d2caf15067d3d6bc` Align to the Nearest Useful Generalized Statement #align targets do not need strict syntactic identity. When Lean 4 generalizes a Lean 3 theorem, align to the nearest user-useful…
  - `e078258848d60c22` Fix Underlying Lemma Names Instead of Editing #align Targets When #align causes norm_cast complaints or duplicate alignment issues, fix the lemma name — don't rewrite the #align t…
  - `d995abf8f1c93e16` Almost Never Edit #align Targets When #align causes issues (duplicate alignment, norm_cast complaints), fix the underlying lemma name — don't edit the #align line itself. Do: Fix…

## 1e1e3541054ee5b51c — Use `alias` for pure renamings and standard deprecation attributes If a declaration is only another name for an existing theorem, use `alias` rather than restating or reproving it.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `a6ba428ce2de142a` Use `alias` for pure renamings and standard deprecation attributes If a declaration is only another name for an existing theorem, use `alias` rather than restating or reproving it…
  - `104a2420d95960a2` Use standard deprecation mechanisms with explicit replacements When deprecating a declaration, use `@[deprecated newName]` or the appropriate deprecation form so users see the rep…

## a40fffe8aec450b115 — Update Mathlib.lean for New Files New modules must be added to Mathlib.lean in the root directory.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fc5060263de2320f` Update Mathlib.lean for New Files New modules must be added to Mathlib.lean in the root directory.
  - `e69e022d5e64c30d` Port Bootstrap Commits Must Stage Mathlib.lean Bootstrap commit generation must include module-registration changes when a new file is added. Do: Stage both the target ported file…

## be30fa310f9bb46890 — Porting Workarounds Must Be Documented In Source Porting workarounds and known elaboration issues must be documented next to the affected code.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `45603f7eb8240529` Porting Workarounds Must Be Documented In Source Porting workarounds and known elaboration issues must be documented next to the affected code. Do: Add a Porting note: comment bes…
  - `a72a5cc458dc0485` Referencing Issues

## 6e2f447287d772e22a — Porting PRs: Pure Porting Only Porting PRs must not include orthogonal refactors.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `46aa837dedbe26bf` CoeHead Migration: Dedicated Follow-Up PR Type-abstraction migrations should be split into dedicated PRs rather than mixed with local refactors. Reference (PR 10238):
- Negative examples:
  - `c0d551cafa48927b` Porting PRs: Pure Porting Only Porting PRs must not include orthogonal refactors. Port to mathlib4-port, not mathlib directly. If temporary ad-hoc declarations are still needed, m…

## 6ffdd941e51600693c — Porting Notes Must Record Exact Error Kinds Porting breadcrumbs should preserve the real failure category for future debugging.

- Severity: `must`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a45604e4b800fb0c` Porting Notes Must Record Exact Error Kinds Porting breadcrumbs should preserve the real failure category for future debugging. Do: Record the exact compiler error kind and repres…
  - `746a4672eb9b4edd` Porting Notes for Proof Rewrites Must Record Before and After Proof-level breadcrumbs should preserve tactical intent for follow-up cleanup. Do: Record the replaced proof step and…

## d8e7be65328f0fd876 — Porting Bootstrap Scripts Must Avoid Unintended Working-Tree Mutation Port-start helpers should fail safely and isolate generated commits from the user current branch state.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `31026a5d42ef9b97` Porting Bootstrap Scripts Must Avoid Unintended Working-Tree Mutation Port-start helpers should fail safely and isolate generated commits from the user current branch state. Do: B…
  - `115c3f9b49ce44a9` Resolve Obsolete Review Threads Promptly Review state should reflect current code state. Do: Resolve conversations after requested changes are applied and verified. Don't: Leave o…

## 8ccc23bc68f9d4d6d4 — Port SHA Metadata Is Opt-In Porting SHAs in PR descriptions are not default-required metadata.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1b58a432b4d30c7b` Port SHA Metadata Is Opt-In Porting SHAs in PR descriptions are not default-required metadata. Do: Include SHA metadata only when the current workflow explicitly requires it. Don'…
- Negative examples:
  - `4c63f7f05a48a2eb` needs-mathlib-SHA Must Match the Actually Ported Base When filling porting SHA metadata, report the latest mathlib commit actually incorporated into the ported file. Do not claim…

## eb7ba7fe1f457cca93 — PR Titles Must Match Landed Scope Keep the PR title aligned with declarations and files that actually land.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b6b50930e722a2b2` PR Titles Must Match Landed Scope Do: Keep the PR title aligned with declarations and files that actually land. Don't: Claim unported features or future follow-up work in the PR t…
  - `17f4efd941dfdb1c` Delay Merge While Parallel PRs Duplicate the Same Declaration Do: Hold merge, rebase after the dependency lands, and confirm duplicate declarations are removed. Don't: Merge while…

## 11451d1e7987f2f7b5 — Keep documentation cleanup out of pure porting PRs; porting PRs should focus on semantic parity and staying easy to review.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `35598e6c0ba315ad` Keep Documentation Cleanup Out of Pure Port PRs Pure ports should focus on semantic parity and unblock review quickly. Do: Keep essential doc fixes that are required for correctne…
- Negative examples:
  - `70a3dd3616ae63f1` Do Not Mix Documentation Improvements with Porting PRs Porting PRs should focus on porting. Do not add documentation or improve docstrings during a port. Do: Port first, improve d…

## a0cfb06d3634f1fbae — Keep Whitespace-Only Cleanup Out of Semantic Ports Formatting-only churn should be reviewed independently from semantic changes.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8929d0245e39d6f1` Keep Whitespace-Only Cleanup Out of Semantic Ports Formatting-only churn should be reviewed independently from semantic changes. Do: Submit whitespace-only reflow or editor-format…
  - `3922156523a0a1e1` Re-Port PRs Must Prove Non-No-Op Value When a file appears synced, a re-port PR must show concrete deltas beyond formatting churn. Do: Include explicit semantic or dependency diff…

## 2642c638ebc9da8825 — Keep #align Statements on One Line #align entries are easier to grep and audit when each entry is one physical line.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `941ab2d3d6253759` Keep #align Statements on One Line #align entries are easier to grep and audit when each entry is one physical line. Do: Keep each #align entry on a single line even when the name…
  - `357b44af57d59f6b` to_additive Requires Manual #align Audit Generated additive declarations still need explicit alignment bookkeeping. Do: Use to_additive? to inspect generated names and add missing…

## a5f57035daab67c12a — Justify Parallel API Additions in PR Description When a PR introduces a second API for the same concept, reviewers need concrete motivation.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `edf4d6da6e411f40` Justify Parallel API Additions in PR Description When a PR introduces a second API for the same concept, reviewers need concrete motivation. Do: Explain why existing APIs are insu…
  - `aec90a18af2102df` Refactor PR Descriptions Must Quantify Dependency Wins Refactors marketed as dependency cleanup need concrete motivation and measurable outcomes in the PR description. Do: state t…

## 9f2d1c3e727c826277 — Integration Tests Are Required New files and commands must include integration tests before merge.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e3d8eef79ede694b` Integration Tests Are Required New files and commands must include integration tests before merge.
- Negative examples:
  - `86cbf6abe56d638e` Module Relocations Must Move and Rewire Tests in the Same PR Do: Move or rename related test/*.lean files and update their imports when relocating tactic or command modules. Don't…

## 16a9c059cbbf3a0ae2 — Deprecation Deleting, renaming, or changing declarations can cause downstreams projects that rely on these definitions to fail to compile.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `beafa705fb71734f` Deprecation Deleting, renaming, or changing declarations can cause downstreams projects that rely on these definitions to fail to compile. Any publicly exposed theorems and defini…
  - `853bdba56f80839b` #align State Wrapped in Thunk for Lazy Evaluation The environment state for #align is wrapped in Thunk because downstream projects rarely query it. Only when new #align statements…

## 24ea1406da716346df — Apply_congr Behavior Changed in Lean 4 apply_congr may not work as well in Lean 4 as in Lean 3.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8a2138fb7b271fb5` Behavior Claims Must Have Committed Examples Claims like works now or matches Lean 3 behavior need runnable examples in the PR diff. Do: Add committed tests or examples for new ta…
- Negative examples:
  - `98d25701536e5c9e` apply_congr Behavior Changed in Lean 4 apply_congr may not work as well in Lean 4 as in Lean 3. Do: Decide whether to avoid apply_congr or fix it in a separate PR Don't: Assume ap…

## 3b79011fbb896896b1 — #align Names Must Be Fully Qualified Use fully qualified names on both sides of #align.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e255459e6dbeb43e` Keep docs/100.yaml Fully Qualified and Synchronized with Archive Namespaces Archive PRs that move declarations under namespaces must update docs/100.yaml names accordingly and ver…
- Negative examples:
  - `d79f5302e280762e` #align Names Must Be Fully Qualified Use fully qualified names on both sides of #align. Do: #align reflexive.set_pairwise_iff Reflexive.set_pairwise_iff Don't: Use _root_ prefixes…

## e758336d5675d73bd4 — Utility Scripts Need Purpose Headers Automation scripts should state rewrite intent at the top of the file.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ca798cc1dc35c1d6` Utility Scripts Need Purpose Headers Automation scripts should state rewrite intent at the top of the file. Do: Add a short header comment describing what the script changes. Don'…

## ebeb169f1601c2e1d6 — Use scripts/add_deprecations.sh — Not Hand-Written Aliases Always use the automated script.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `0a77ae285be5eb76` Use scripts/add_deprecations.sh — Not Hand-Written Aliases Always use the automated script. Do not write deprecation aliases by hand.

## 2008d2b887fea6f973 — Title/Commit Must Reflect Removals

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c4e9797c14caf60a` Title/Commit Must Reflect Removals Reference (PR 10256):

## 87c2ac3a6fde49bdc1 — Timeout Porting Notes Must Enumerate Added Binders Timeout workarounds are reviewable only when structural edits are explicit.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f52e7afb653c3220` Timeout Porting Notes Must Enumerate Added Binders Timeout workarounds are reviewable only when structural edits are explicit. Do: List each added local helper such as new let bin…

## 5eabd027c83cff45ce — Time-Critical Infra Patches Need Explicit Follow-Up Ownership Emergency CI/cache patches can merge quickly, but they should carry explicit follow-up ownership for cleanup or partial revert if regressions appear.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `def542b543c990ba` Time-Critical Infra Patches Need Explicit Follow-Up Ownership Emergency CI/cache patches can merge quickly, but they should carry explicit follow-up ownership for cleanup or parti…

## d6e8706b47761773f9 — Test Files Belong in Test Directory Tests must be placed in the appropriate test directory, not alongside implementation.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d0e9665dffd3d662` Test Files Belong in Test Directory Tests must be placed in the appropriate test directory, not alongside implementation.

## 6180888150886242f3 — Tactic Bugfix PRs Must Include Reporter Reproduction Cases When a tactic fix is motivated by real failing examples, those examples should become tests.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `26dd72521797b863` Tactic Bugfix PRs Must Include Reporter Reproduction Cases When a tactic fix is motivated by real failing examples, those examples should become tests. Do: Add regression tests fr…

## 20402ea04b2f6e4613 — Superseding PRs Must Summarize Delta from Prior Attempts When replacing an earlier PR with a new branch, reviewers need an explicit delta summary.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5827cba6dfd0be8c` Superseding PRs Must Summarize Delta from Prior Attempts When replacing an earlier PR with a new branch, reviewers need an explicit delta summary. Do: Add a concise changed-since-…

## bb1f84da3f9cca25be — Stale Linter Comments Must Be Paired with Actual Attributes Comments about lower instance priority must be paired with explicit priority attribute.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1a3068c519d88696` Stale Linter Comments Must Be Paired with Actual Attributes Comments about lower instance priority must be paired with explicit priority attribute. Reference (PR 9746): "There is…

## f50785241b2f688520 — Revert Unintended File Edits Before Merge Incidental file changes outside the stated scope must not ride along.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `61586b8b286990ff` Revert Unintended File Edits Before Merge Incidental file changes outside the stated scope must not ride along. Do: Revert accidental edits in unrelated files and keep the diff al…

## eee2eb180793cb1729 — Reset Temporary Git Environment Before Repository Queries Temporary git environment overrides must not leak into follow-up repository checks.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `9cc702b027280388` Reset Temporary Git Environment Before Repository Queries Temporary git environment overrides must not leak into follow-up repository checks. Do: Unset GIT_WORK_TREE and GIT_INDEX…

## 14fbb7ce6e4c65a6dd — Rename-Heavy PRs Must Enumerate Renamed Theorems in Commit Messages Large rename passes are easier to review when reviewers can quickly audit the rename surface from commit text.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6c99a68e18c07248` Rename-Heavy PRs Must Enumerate Renamed Theorems in Commit Messages Large rename passes are easier to review when reviewers can quickly audit the rename surface from commit text.…

## 8c0257087e43822471 — Refresh Long-Lived Branches Against master Long-running PR branches must stay conflict-manageable for reviewers.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4f962fbf9756f931` Refresh Long-Lived Branches Against master Long-running PR branches must stay conflict-manageable for reviewers. Do: Rebase or merge master regularly and keep conflict status visi…

## cf1e4f12bc8266f870 — Push Back on private Lemmas Reviewers question private on lemmas that might be needed downstream.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `16efd7b6a0cdcac7` Push Back on private Lemmas Reviewers question private on lemmas that might be needed downstream. Do: Have a concrete reason to believe a lemma will never be needed externally Don…

## 23cd3191ebe195ad2e — Proof Golf Required Before Adding Lemmas Before adding new lemmas, golf the proof first — reviewers expect proof-level quality before new API is added.

- Severity: `must`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7411ed1717fe11b8` Proof Golf Required Before Adding Lemmas Before adding new lemmas, golf the proof first — reviewers expect proof-level quality before new API is added. Reference (PR 9613, riccard…

## fb64b731ff53e45da5 — Port-Status Updates Must Include SHA and PR Link Port-status bookkeeping must preserve traceability in both directions.

- Severity: `must`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `36a9fcf9db027ddc` Port-Status Updates Must Include SHA and PR Link Port-status bookkeeping must preserve traceability in both directions. Do: Record both the mathlib3 SHA and the matching mathlib4#…

## e93c6a0931c0006c88 — Port-Status Tooling Must Include Every Sync-Header File Port-status automation should treat sync headers as authoritative, independent of directory.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4b6f92b8eb84a5c8` Port-Status Tooling Must Include Every Sync-Header File Port-status automation should treat sync headers as authoritative, independent of directory. Do: Include any file that carr…

## 3ec95d25b14802d146 — Pair Automation Changes with Test Refresh Changes to automation priorities or rule sets must come with matching regression coverage.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `893c968c2d76273c` Pair Automation Changes with Test Refresh Changes to automation priorities or rule sets must come with matching regression coverage. Do: Add or update tests in the relevant test/…

## b1fcabc0ba4c10f81c — PR Titles Must Be Informative Titles should summarize the actual mathematical or technical change, not just tracking metadata.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `34b91d785288a5e4` PR Titles Must Be Informative Titles should summarize the actual mathematical or technical change, not just tracking metadata. Do: Include a concise claim and optionally append so…

## 243c730234e307340e — Open scoped Classical Only Around Definitions Needing It Never open Classical globally; scope it narrowly around definitions that need it in their statement.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `fbc74427659cac29` open scoped Classical Only Around Definitions Needing It Never open Classical globally; scope it narrowly around definitions that need it in their statement. Reference (PR 10436,…

## 76607c7bdb5a001bc8 — No-Match Behavior Must Be Explicit for Search Tactics Tactic refactors must specify no-match semantics for each mode.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ff8e5beaa3504e96` No-Match Behavior Must Be Explicit for Search Tactics Tactic refactors must specify no-match semantics for each mode. Do: Define and test no-match behavior for recursive and non-r…

## 1ce76d7f9f736f25fb — Move-Only PRs Must Stay Move-Only When a PR only relocates declarations or files, keep names unchanged in that PR.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `397954295348a21e` Move-Only PRs Must Stay Move-Only When a PR only relocates declarations or files, keep names unchanged in that PR. Do: Preserve declaration names in move-only changes. Don't: Add…

## c42c0cbc66dc682919 — Merge Only on Green CI Final merge commands should run only after required checks pass.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `ff82996248d3313b` Merge Only on Green CI Final merge commands should run only after required checks pass. Do: Wait for successful build and lint checks before final merge approval. Don't: Merge whi…

## 12401fa132ce902a68 — Link Deferred Blockers to a Tracking Issue When a PR leaves a known technical blocker unresolved, the blocker must be linked to a concrete tracker.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6e2cd6fbee1ccebc` Link Deferred Blockers to a Tracking Issue When a PR leaves a known technical blocker unresolved, the blocker must be linked to a concrete tracker. Do: Link an existing issue or o…

## a52e8245e7673dc063 — Lean Version Changes Can Make Porting Notes Obsolete New Lean versions may eliminate the need for workarounds that were required in earlier versions.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3d8d32b9bbf5eb95` Lean Version Changes Can Make Porting Notes Obsolete New Lean versions may eliminate the need for workarounds that were required in earlier versions. Do: Check if a workaround is…

## b4cc21eb56789a846e — Keep Stacked Port PRs Independently Mergeable Ports should be reviewable and mergeable without unrelated blockers whenever possible.

- Severity: `must`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: `298b662e1c20611d9c`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `ecb5eb57d9c49791` Keep Stacked Port PRs Independently Mergeable Ports should be reviewable and mergeable without unrelated blockers whenever possible. Do: Keep port PRs independent, and explicitly…

## c5c440f4b9a26daa86 — Keep Review-Queue Labels Current PRs should not sit unlabeled during active development/review.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2e8d86ff6baed99b` Keep Review-Queue Labels Current PRs should not sit unlabeled during active development/review. Do: Use labels like awaiting-review, awaiting-author, or WIP to reflect current sta…

## 11a3b4955bc2df8bd8 — Keep Post-Review Updates as Incremental Commits Reviewers need a stable commit-to-comment mapping after review starts.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ea7806495208e217` Keep Post-Review Updates as Incremental Commits Reviewers need a stable commit-to-comment mapping after review starts. Do: Add follow-up commits for review feedback and reserve fo…

## 75810561f34df1b818 — Keep Parallel API Family Files in Sync When one member of a synchronized file family changes, sibling files should be reviewed together.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `80148aaaa4df50ce` Keep Parallel API Family Files in Sync When one member of a synchronized file family changes, sibling files should be reviewed together. Do: Update related parallel files together…

## dea90e085cfa04eac5 — Keep Critical @[simp] Interfaces Stable During Porting When dropping a @[simp] attribute would break established downstream rewriting, keep the attribute and document the exception locally.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `75d91c2206d97556` Keep Critical @[simp] Interfaces Stable During Porting When dropping a @[simp] attribute would break established downstream rewriting, keep the attribute and document the exceptio…

## 16e179383ab2861590 — Justify maxHeartbeats Increases Locally Heartbeat bumps are temporary performance workarounds and must be tracked for removal.

- Severity: `must`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `64cc9814540a98f2` Justify maxHeartbeats Increases Locally Heartbeat bumps are temporary performance workarounds and must be tracked for removal. Do: Add a nearby Porting note: that states why maxHe…

## 4fc78e5a050347be37 — Justify Why a Large Refactor Cannot Be Split Reviewers accept large PRs more readily when the author explains concrete coupling constraints.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1017b1c29a189e81` Justify Why a Large Refactor Cannot Be Split Reviewers accept large PRs more readily when the author explains concrete coupling constraints. Do: state exactly why replacement piec…

## 95401517b9dce87786 — EtaExperiment Notes Must Name the Upstream Blocker Eta-experiment workarounds should stay searchable and removable.

- Severity: `must`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1a7f59eea1e9e851` etaExperiment Notes Must Name the Upstream Blocker Eta-experiment workarounds should stay searchable and removable. Do: Include the upstream issue id in the nearby Porting note: f…

## 93e7662029e3e2bc8e — Disabled Tests Must Carry Explicit Capability Limits Temporarily disabled tests require visible rationale.

- Severity: `must`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `88ae8d105245d314` Disabled Tests Must Carry Explicit Capability Limits Temporarily disabled tests require visible rationale. Do: Annotate each disabled test with the missing backend capability and…

## f32f459d2dc0b7ea96 — Delaborator/Unexpander Demos Must Land as Tests Delaborator and unexpander behavior examples should be preserved as tests, not left as temporary reviewer scaffolding in source files.

- Severity: `must`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b80b555021167fe9` Delaborator/Unexpander Demos Must Land as Tests Delaborator and unexpander behavior examples should be preserved as tests, not left as temporary reviewer scaffolding in source fil…

## 02f16e4cc6868044f6 — Defer Specialized Side Modules to Focused Follow-Up PRs If a module is only future-useful and not required for the current payload, reviewers prefer splitting it out.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `83e44b82f5e96773` Defer Specialized Side Modules to Focused Follow-Up PRs If a module is only future-useful and not required for the current payload, reviewers prefer splitting it out. Do: keep the…

## 868e2e52a67476f9e7 — Commit Message Must Reflect All Changes Commit messages should list all significant changes in the PR, not just the main feature.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `59a448400d28c295` Commit Message Must Reflect All Changes Commit messages should list all significant changes in the PR, not just the main feature. Reference (PR 9718, eric-wieser): "Please mention…

## cd10e035614bbd77b6 — Cache and CI Behavior Changes Need Reproducibility Checks Infrastructure patches that change cache upload/download behavior must show what happens on repeated runs, not only a single green run.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `646bfca90d26ae5b` Cache and CI Behavior Changes Need Reproducibility Checks Infrastructure patches that change cache upload/download behavior must show what happens on repeated runs, not only a sin…

## 8d1d1749eb74e44fbe — Use #noalign for Intentional Non-Correspondence When a Lean 3 declaration no longer has a direct Lean 4 counterpart, mark that explicitly.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 7
- Conflicts: none
- Rationale: Merged 7 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c9684acfbd6d80d1` Use #noalign for Intentional Non-Correspondence When a Lean 3 declaration no longer has a direct Lean 4 counterpart, mark that explicitly. Do: Use #noalign with a nearby Porting n…
  - `cacc2a607717f678` Mark Generalization Refactors as No-Align or After-Port Do: Use #noalign or explicit after-port labeling when a refactor generalizes a ported declaration beyond direct Lean 3 corr…
  - `e673db25acba0498` Add -- Porting note: new for Newly Added Declarations in Ports When a declaration is added during porting that doesn't correspond to a mathlib3 declaration, mark it explicitly. Do…

## c27982030fcf1749c9 — Porting Note for Deleted @[simp] Lemmas When removing a @[simp] lemma that was in mathlib3, add a porting note explaining why.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 7
- Conflicts: `49504c27dd8b4594ef`
- Rationale: Merged 7 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `76c313dc4278c4d9` Porting Note for Deleted @[simp] Lemmas When removing a @[simp] lemma that was in mathlib3, add a porting note explaining why. Do: Add porting note: "Removed @[simp]; superseded b…
  - `b30590bd7d3d30d8` Document Removed @[simp] in Ports When @[simp] is removed during porting, add a porting note explaining why the LHS became unusable. Do: -- Porting note: removed @[simp] because h…
  - `c8d9b604928c1116` Linter Root-Cause Diagnosis Fix the upstream simp attribute causing linter issues, not per-lemma suppressions. Reference (PR 9994, ocfnash): "The linter is flagging this because o…

## 0c2fb9a1a10f5d6b79 — Rebase Branches Without Follow-Up Merge Commits After rebasing a port branch, keep history linear.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f41aab860983e08b` Use start_port.sh for New Port Branches Canonical bootstrap history keeps port review and dependency replay predictable. Do: Initialize new port branches with start_port.sh so bas…
  - `c093176248fb3837` Recover Reviewer Context After Accidental Branch Rewrites When branch history is rewritten mid-review and prior suggestions disappear, the author should explicitly restore reviewe…
  - `2523b4f4674f940f` Remove Foreign Commits Before Merge Port branches should contain only commits intended for that PR. Do: Interactive-rebase away commits that belong to other authors or other PRs b…
- Negative examples:
  - `12df59a0e6057788` Rebase Branches Without Follow-Up Merge Commits After rebasing a port branch, keep history linear. Do: Push the rebased branch with git push --force-with-lease. Don't: Merge maste…
  - `214ee5a615c3f15d` Use git revert for Reviewed Rollbacks Do: Use git revert to undo reviewed commits while preserving branch history. Don't: Rewrite history to erase reviewed commits during active r…

## 321088a5d149e2161b — Use ` documentation COVERED pr_reviews_only

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ee4569787e05d0f5` Use ` documentation COVERED pr_reviews_only
  - `1845d8bbf58a2ec2` Implementation notes`. documentation COVERED pr_reviews_only
  - `9e0f903b739c2ebe` Implementation notes`, ` documentation EXTENDS pr_reviews_only

## e61705578735abe3e7 — Relax Assumptions as Part of Generalization-Focused Review When reviewing generalization PRs, actively ask whether assumptions can be weakened.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b0fe2e2bc1470364` Relax Assumptions as Part of Generalization-Focused Review When reviewing generalization PRs, actively ask whether assumptions can be weakened. Do: Request assumption relaxation w…
  - `85d740a0bdd5bf56` Ask About Explicit Types on def Declarations When reviewing def declarations, ask whether explicit types are placed on definitions — propositions should be theorem, not def. Do: V…
  - `9449841b2ab8a813` Ask About Universe Polymorphism Feasibility When reviewing a declaration with explicit universe parameters, ask whether universe polymorphism is feasible and would improve general…

## 2953d2168b5eeea5df — Lean 4 No Longer Flags Unnecessary noncomputable Markers Lean 4's simp no longer flags unnecessary noncomputable markers.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e8005e0090277e9f` Lean 4 No Longer Flags Unnecessary noncomputable Markers Lean 4's simp no longer flags unnecessary noncomputable markers. When noncomputable is kept for porting reasons, add a por…
  - `b62e346821cdbb30` FunLike: Normal Form Is FunLike.coe, Not toFun_eq When porting from CoeFun to FunLike, the simp normal form is FunLike.coe. Do: Add porting note when moving from CoeFun to FunLike…
  - `999a71ac98f65568` noncomputable Markers Need Porting Notes Lean 4's simp no longer flags unnecessary noncomputable markers the way Lean 3 did. When noncomputable is kept for porting reasons, docume…

## c30312d77180abf580 — Use standardized `Porting note:` comments for intentional port divergences When a Lean 4 port intentionally differs from the source in a non-mechanical way, add a nearby comment beginning exactly with `Porting note:` and explain what chang…

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `9bc49254c8bc0c2f` Use standardized `Porting note:` comments for intentional port divergences When a Lean 4 port intentionally differs from the source in a non-mechanical way, add a nearby comment b…
  - `eee23baddd2b92fb` Explain why, not just what
- Negative examples:
  - `ee999efea2085f78` Porting Notes Should Be Precise: Explain What Was Added vs. Preserved Generic porting notes don't help future reviewers. Be specific about what changed and why. Do: "Added because…

## 00ff42dec63972e298 — Use Temporary Example Comment-Outs with Restoration Notes When only examples are blocked by a known porting gap, keep theorem/API work moving with explicit local breadcrumbs.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `993599745c21515b` Use Temporary Example Comment-Outs with Restoration Notes When only examples are blocked by a known porting gap, keep theorem/API work moving with explicit local breadcrumbs. Do:…
  - `e586da978ddd6be4` Moved Supporting Declarations Need Porting Breadcrumbs When attributes/helpers are moved to another file during a port, leave a local breadcrumb. Do: Add a Porting note: in the or…
  - `e662010492c6e741` Pull Request Title Format Examples:

## f3ad0f69a1ed20de12 — Split Large PRs Large PRs should be split into smaller pieces.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c118936b51edccf1` Split Large PRs Large PRs should be split into smaller pieces. Reference (PR 10377, loefflerd):
  - `dbd2a66bd54d3b31` Split Large Multi-File PRs for Faster Review Large multi-file PRs should be split into smaller focused PRs to speed up review. Do: For a PR with multiple files, consider cutting a…
  - `016d6fb25f2860cb` Split Cross-File Prerequisites Out of Main Theorem PRs Large theorem PRs are reviewed faster when reusable or relocatable preliminaries are split first. Do: move broadly reusable…

## 3e73adc5f20b343552 — Revert Temporary Workarounds After Upstream Fixes Land Temporary proof or elaboration workarounds should not outlive their blocker.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6bf67ec6783c49e2` Revert Temporary Workarounds After Upstream Fixes Land Temporary proof or elaboration workarounds should not outlive their blocker. Do: Remove workaround-only edits once the upstr…
  - `ae02c0a52b5f07dd` Remove Resolved Workaround Notes with the Workaround Porting notes and temporary comments should not outlive the code they describe. Do: Delete associated workaround comments and…
- Negative examples:
  - `59afe9e5f33b2ec8` Remove Obsolete TODOs Before Merge Temporary TODO markers are useful only while a blocker is active. Do: Delete or rewrite TODOs once the issue is resolved. Don't: Leave stale TOD…

## 42e845b0ff89615a8c — Porting Note for Classical Instance Workarounds When a missing instance needs a shortcut instance, add a porting note.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6299bd5bec7b0204` Porting Note for Classical Instance Workarounds When a missing instance needs a shortcut instance, add a porting note. Do: "There is one instance that isn't found automatically. I…
  - `3f3967d160c8fc03` Slow Declarations Need Porting Notes Explaining Why When a declaration is too slow without explicit workarounds, add a porting note. Do: -- Porting note: too slow without this lem…
  - `33021d57aa1c73fb` Reference Issue Numbers in Porting Notes for Discoverability When using etaExperiment or similar workarounds, reference the related issue number in the porting note. Do: -- Portin…

## deee1b61c240ffc32f — Mono_ac Naming Convention Use mono_ac as naming convention for monotonicity with algebraic manipulations.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2dfbfaf79732266a` mono_ac Naming Convention Use mono_ac as naming convention for monotonicity with algebraic manipulations. Reference (PR 19408, urkud):
  - `2071bc215a4bcd64` 来源页面 | 页面 | URL | 状态 | |------|-----|------| | Library Style Guidelines | https://leanprover-community.github.io/contribute/style.html | ✅ 已填充 → code-style.md | | Naming Conventio…
- Negative examples:
  - `da4ff7ec2ada532a` Mathlib3 Names vs Mathlib4 Names Mathlib4 uses different naming conventions than Mathlib3. Do: Update Mathlib3 names to Mathlib4 conventions during port Don't: Keep Mathlib3 names…

## 91431017254ee4e8df — Label Protocol When addressed review feedback: remove awaiting-author, add awaiting-review.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `debaa6db8b5a2a99` Label Protocol When addressed review feedback: remove awaiting-author, add awaiting-review.
  - `47cf851af743f46f` Keep Review-State Labels Accurate on Long-Running PRs Long-running PRs should keep awaiting-author and awaiting-review labels synchronized with actual readiness. Do: flip labels a…
  - `483ce7fbc2f81442` Co-Authors

## 9a4772d687c5c0e621 — Keep Transitional Aliases for User-Facing Command Renames Command renames should preserve user workflows for one migration window.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5c10cd247207f2cd` Keep Transitional Aliases for User-Facing Command Renames Command renames should preserve user workflows for one migration window. Do: Keep deprecated compatibility aliases with c…
  - `6f1952450dab37e4` @[deprecated] alias for API Compatibility During Renames When renaming lemmas, add @[deprecated] alias oldName := newName to maintain back-compatibility. Reference (PR 9551):
- Negative examples:
  - `bd5b58ebb63c5d51` Keep One-Off Migration Scripts Temporary Do: Add a short purpose header and planned removal window to one-off migration scripts, then remove them after the migration lands. Don't:…

## fbc1fd6e6be41aabed — Justify New Imports During Review Each newly added import should have a concrete declaration-level reason.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `68cbf40a92b5060c` Justify New Imports During Review Each newly added import should have a concrete declaration-level reason. Do: Explain which declarations require the import when reviewers ask. Do…
  - `c2817233e123fa65` Import Ordering Follows Mathlib.lean Imports for newly added files should follow the same order as in Mathlib.lean. Reference (PR 9825):
  - `1a2931f33d2aca82` Re-Sync Port Branches Before Final Merge Approval Before final approval on a port PR, verify that upstream mathlib3 changes and newly added files are reflected. Do: Rebase or merg…

## b2d24a0c75b779906e — Do Not Add library_note for Temporary Removal Hypotheses When a library is in flux and hypotheses are being removed/added frequently, avoid adding library_note comments for temporary changes.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4b670468fc457984` Delete Obsolete Temporary Code Instead of Commenting It Out Temporary compatibility code that is no longer needed should be removed outright. Do: Delete obsolete lemmas, tests, an…
  - `f295f2ad61e560b9` Delete Obsolete Temporary Code Instead of Commenting It Out Temporary compatibility code that is no longer needed should be removed outright. Do: Delete obsolete lemmas, tests, an…
- Negative examples:
  - `98daf9f02ec18d06` Do Not Add library_note for Temporary Removal Hypotheses When a library is in flux and hypotheses are being removed/added frequently, avoid adding library_note comments for tempor…

## 776cbbfd7fcb1ac18c — Bors r- for Explicit Review Hold Maintainers use bors r- to explicitly hold review time on large structural PRs.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f31784bc49421a32` bors r- for Explicit Review Hold Maintainers use bors r- to explicitly hold review time on large structural PRs. Reference (PR 10329, kmill):
  - `b35b1181759be4f2` Honor Explicit Review Holds Before Re-Queueing When a reviewer posts bors r- (or equivalent) to request time for structural review, keep the PR off the queue until that review loo…
  - `51e23ee3386af7ce` Machine-Generated Refactors Need ≥2 Maintainer Sign-off Large scripted changes (shake/noshake) require at least two maintainers to explicitly agree before merging. Reference (PR 9…

## 6ce227487dfb489534 — Avoid Force Pushes on Shared Review Branches History rewrites during active review break reviewer local state and blur resolved discussion context.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ff665a0c53ae1c4c` Recover Reviewer Context After Accidental Branch Rewrites When branch history is rewritten (force-push, reset) during active review, acknowledge lost context and restore review ba…
- Negative examples:
  - `4805f6b0f73126fa` Avoid Force Pushes on Shared Review Branches History rewrites during active review break reviewer local state and blur resolved discussion context. Do: Push incremental fix commit…
  - `421e5ab037491bc6` Avoid File Renames in Active Dashboard-Tracked Port Ranges Renames during active port tracking reduce dashboard traceability and complicate dependency mapping. Do: Keep file paths…

## df06b3a81936760998 — [ ] Copyright header at top [ ] Imports immediately after copyright (no blank line) [ ] Module docstring with /-!

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_style, mathlib_taste.
- Positive examples:
  - `8d1cae8bbb62ff87` [ ] Copyright header at top [ ] Imports immediately after copyright (no blank line) [ ] Module docstring with /-! delimiter [ ] Naming: snake_case theorems, UpperCamelCase types,…
  - `ecfd4042c4452681` Use Full Module Paths in Docstrings for Linking When referring to other mathlib declarations in docstrings, use full module paths so doc-gen can link them. Do: the lemma is in \Ma…

## 2f2a577fcc8c523231 — Verify Revert PRs Don't Revert Content That Should Stay When a PR reverts an earlier change, verify that the content being reverted should actually be removed — not content that was corrected and needs to remain.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0559839af03e2fa2` When Reverting a Change, Remove the Associated Porting Note If a ported change is reverted, the porting note should also be removed. Do: Include porting note removal in the same c…
- Negative examples:
  - `6edde0af89362834` Verify Revert PRs Don't Revert Content That Should Stay When a PR reverts an earlier change, verify that the content being reverted should actually be removed — not content that w…

## f74ba8c3f8c854d42c — Use imperative present tense

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `da9f756ed500be79` Use imperative present tense
  - `df1bd7258e75549c` Use imperative present tense: "add", "fix", "remove"

## a8e63559c2a4982816 — Use `abbrev` for lightweight aliases If a definition is just a convenient synonym and does not need its own reducibility or API story, prefer `abbrev` over a new `def`.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `0abc127b9d40baaf` Use `abbrev` for lightweight aliases If a definition is just a convenient synonym and does not need its own reducibility or API story, prefer `abbrev` over a new `def`. This keeps…
  - `eceda01cfaef315c` Keep Specialized APIs Lightweight Before Cross-Domain Integration When a specialized function is useful on its own but a full conceptual integration would pull large imports, revi…

## abd0e084b384cc41f2 — Use Exact Queue Command Spelling Expected by Bots Queue command variants that look equivalent to humans can be ignored by automation.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `172f6be64804fda5` Use Exact Queue Command Spelling Expected by Bots Queue command variants that look equivalent to humans can be ignored by automation. Do: use the exact merge command syntax expect…
  - `9d38f8e8471415ab` Large Mechanical Rename Sweeps Need Scripted Coverage Checks Repository-wide rename PRs should include automation or explicit grep-style checks for naming variants that human scan…

## ac3e9b85773e9ba9b8 — Suggestions from review as Commit Message Common commit message for incorporating reviewer suggestions.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c905e840d8cc18cd` suggestions from review as Commit Message Common commit message for incorporating reviewer suggestions. Reference (PR 10080):
  - `1e62a10c27450590` Commit Message Format (Full)

## e297eece0e274b2001 — Split Subparts to Match Reviewer Competence When a PR mixes domain-heavy and domain-light files, reviewers may ask for a split so available reviewers can unblock the parts they can assess.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `12db81d69d6532ee` Split Subparts to Match Reviewer Competence When a PR mixes domain-heavy and domain-light files, reviewers may ask for a split so available reviewers can unblock the parts they ca…
  - `345d8db8af5fc347` Split Performance Refactors into Benchmarkable Phases When a refactor mixes instance-construction rewrites with notation or structural cleanup, reviewers repeatedly ask for phase…

## 60cd311565b89a7f18 — Split Fix PRs from Porting PRs Bug fixes should be separate from porting PRs.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b35ecc606711255e` Re-Enable Temporary Locale and Namespace Workarounds Before Merge Temporary disables used to bypass upstream bugs should be removed once upstream fixes are available. Do: Merge la…
- Negative examples:
  - `9a102daf69b042fa` Split Fix PRs from Porting PRs Bug fixes should be separate from porting PRs. Do: Submit fix PR targeting mathlib4 master, port PR separately Don't: Mix fix and port in one PR Ref…

## 49504c27dd8b4594ef — Source-Divergent Helper Lemmas Need Explicit Porting Context Add a local Porting note: when introducing helper lemmas that do not exist in the source file, including why they are needed.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 2
- Conflicts: `c27982030fcf1749c9`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9fd44225d3bb2cce` Porting Notes Should Explain WHY, Not Just WHAT When a porting note is needed, explain the reason for the change, not just the fact of it. Do: "simpNF linter complains because the…
- Negative examples:
  - `d1594afe447403cc` Source-Divergent Helper Lemmas Need Explicit Porting Context Do: Add a local Porting note: when introducing helper lemmas that do not exist in the source file, including why they…

## e8e9d0ddbc1906be35 — Separate Mechanical Codemods from Tooling Incubation PRs Repository-wide mechanical rewrites and the script/tool under development should be reviewed as separate artifacts.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `95901e07a3fb4ffb` Separate Mechanical Codemods from Tooling Incubation PRs Repository-wide mechanical rewrites and the script/tool under development should be reviewed as separate artifacts. Do: la…
  - `f8a7c542f7c855ca` Split Bootstrap Script Edits from Semantic Ports Port bootstrap and workflow scripts should be reviewed as infra changes. Do: Land start_port.sh or workflow-script edits in a dedi…

## f2610290a4a86125b9 — Reviewers Proactively Flag Outdated Doc Comments

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `51cf60870b16bf70` Reviewers Proactively Flag Outdated Doc Comments Reference (PR 10218, Ruben-VandeVelde):
  - `65269d113c9f0393` to_additive Description Multiline Formatting to_additive doc comments handle unindented newlines correctly. Reference (PR 9490, Vierkantor):

## 2d03dee2a62ffb32c8 — Require Independent Final Approval When Reviewer Wrote Major Patch Content If a reviewer authored substantial code in review suggestions or direct pushes, final merge approval should come from another maintainer/reviewer.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f9e5e6b7fe87565a` Require Independent Final Approval When Reviewer Wrote Major Patch Content If a reviewer authored substantial code in review suggestions or direct pushes, final merge approval sho…
  - `d169c9ed45355929` Credit Borrowed PR Code Explicitly When a PR reuses substantial code from another contributor branch, preserve attribution in the merge commit text. Do: Add Co-authored-by: lines…

## 5e40cc93e92d47bd6f — Require Consensus Before Sweeping Naming Renames Convention-level rename campaigns should be agreed before code churn starts.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ff9c1f4f9cca6163` Require Consensus Before Sweeping Naming Renames Convention-level rename campaigns should be agreed before code churn starts. Do: Reach naming consensus on Zulip and link it in th…
  - `6c4512f08d6fd9cd` Split File-Rename Churn from Semantic Refactors File renames and path moves can dominate diffs and should usually be isolated. Do: Land file-rename-only changes in a separate PR (…

## fffa0a8d48fbffb2fd — Preserve Canonical Port Header Text Keep the standard port header block intact and update only source module and upstream commit id fields.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e60d9fc1eaf51bab` Keep Placeholder Port Headers and No-Align Inventory in Sync Do: Update placeholder-file port header commit ids together with the current #noalign inventory when syncing upstream…
- Negative examples:
  - `0b0c277856a428ee` Preserve Canonical Port Header Text Do: Keep the standard port header block intact and update only source module and upstream commit id fields. Don't: Edit, reorder, or delete can…

## bc92d9ccbca07d79f6 — PR Title Convention Use canonical prefixes: feat:, refactor:, chore:, fix:.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `fa34748ab9ab7c2d` Type Tags | Tag | Use for | |-----|---------| | feat | New features | | fix | Bug fixes | | docs | Documentation changes | | style | Formatting, missing semicolons, whitespace | |…
- Negative examples:
  - `82d053c19e840198` PR Title Convention Use canonical prefixes: feat:, refactor:, chore:, fix:. No file paths in titles. Do: feat: add smooth functions namespace Don't: feat (Data/Function/Smooth): a…

## 8e8969bd8f91d72556 — Maintain Import Ordering from mathlib3 Import order can affect elaboration in subtle ways.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4b0cb68213c8a9b5` Maintain Import Ordering from mathlib3 Import order can affect elaboration in subtle ways. Keep the same import order as mathlib3. Do: Keep the mathlib3 import sequence during por…
  - `bada23a58c1ad162` Maintain Import Ordering from mathlib3 Import ordering can affect elaboration in subtle ways. Keep the same import order as mathlib3. Do: Keep the mathlib3 import sequence during…

## f85e9eb14e86709353 — Large Refactor PRs Need Motivation and Review Map Early When posting a deliberately scary multi-file refactor diff, include motivation and review map before final polishing.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ba552f5a8fb0efa0` Large Refactor PRs Need Motivation and Review Map Early When posting a deliberately scary multi-file refactor diff, include motivation and review map before final polishing. Do: s…
  - `7dc6c691b4ab32b5` Remove Local Artifact Files Before Review PR diffs should not include editor backups or workstation-specific helper files. Do: Remove accidental files such as .orig backups and lo…

## 7171295769cc5123c0 — Large Feature PRs Can Merge Without Exhaustive Follow-Up Lemmas For deep feature PRs with heavy thread traffic, reviewers may approve a coherent core and explicitly defer extra lemmas to follow-ups.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `544a0eccec626a7f` Batch 92 Signals: Large Feature PRs Can Merge Without Exhaustive Follow-Up Lemmas For deep feature PRs with heavy thread traffic, reviewers may approve a coherent core and explici…
- Negative examples:
  - `ca7cdb3ddc31aa71` Defer Dependency-Blocked Suggestions Cleanly Do: Revert or defer reviewer suggestions that are blocked by missing dependencies, and record the follow-up target explicitly. Don't:…

## 50683e8c30a5341fba — Keep PR scope focused Do not mix unrelated refactors, infrastructure changes, renames, and new theorems in a single PR.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: `298b662e1c20611d9c`
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `25643e7de4632b21` Unrelated Lemmas in PR: Mention in Commit Message Reviewers accept scope creep if the unrelated additions are mentioned in the commit message. Reference (PR 9534): "It's okay now…
- Negative examples:
  - `8bf40e2428ceb424` Keep PR scope focused Do not mix unrelated refactors, infrastructure changes, renames, and new theorems in a single PR. Large generalizations, file moves, or compatibility changes…

## 56940ccec7d0e4e94c — Keep High-Discussion Notation PRs Merge-Ready with Explicit Resolution Notes Notation-heavy PRs can accumulate long discussion threads; maintainers expect explicit closure signals before queueing (maintainer merge/bors) to show unresolved…

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c0294bcb1b604f3b` Keep High-Discussion Notation PRs Merge-Ready with Explicit Resolution Notes Notation-heavy PRs can accumulate long discussion threads; maintainers expect explicit closure signals…
  - `378406ba2fd76b91` Author Resolves Conflicts Proactively Maintainers expect author to merge master and fix errors before approval — not the maintainer's job. Reference (PRs 9843/9846/9848, grunweg+s…

## c4b919081c9b405fc7 — Keep Diff Reviewable: Rebase on Mathport, Don't Force Push When submitting a port, rebase on the latest mathport output rather than force-pushing.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `5106b5c46f6248f0` Keep Diff Reviewable: Rebase on Mathport, Don't Force Push When submitting a port, rebase on the latest mathport output rather than force-pushing. Do: Rebase cleanly; use git reve…
  - `286b26d1e2423546` Prefer Imminent Mathport Output Over Manual Interim Ports When mathport output for the same file is expected soon, avoid landing a manual stopgap port that will be discarded immed…

## 5ae3af74c8212329ea — Keep Commit-Relevant Description Text Above the Separator For bors-style workflows, only the top PR description content is preserved into merge history.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `75def8d5ac34b7c0` Keep Commit-Relevant Description Text Above the Separator For bors-style workflows, only the top PR description content is preserved into merge history. Do: Put final summary and…
- Negative examples:
  - `f98e901a5c71745b` Keep the Top PR Message Merge-Ready For bors-style merges, the top PR message becomes commit text. Do: Keep the top PR message concise, accurate, and updated before merge. Don't:…

## cbd34852a2bdad40ae — Keep Commit History Reviewable Dependency updates and review rewrites should preserve a readable commit graph.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7375434cd84e6259` Keep Commit History Reviewable Dependency updates and review rewrites should preserve a readable commit graph. Do: Rebase, squash, or rewrite dependency tangles so commits tell a…
  - `f39f221269731760` Close Blocked Refactors with Explicit Dependency Context When a PR is blocked by parent dependencies or conflict drift, closure comments should preserve restart context for future…

## 898034bedef2863f33 — Keep Autoport Baselines in a Separate Commit Reviewers need a clean diff between machine translation and manual edits.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b5f04ece4ba85aa4` Keep Autoport Baselines in a Separate Commit Reviewers need a clean diff between machine translation and manual edits. Do: Commit the raw autoported file first, then commit manual…
  - `0ac8d6d954b5687c` Remove Trailing Whitespace Keep PR surface clean. Run whitespace checks before submitting.

## dd58789d123ab55d0d — Emergency Infra Patches Need Explicit Follow-Up Ownership Treat urgent queue merges with known cleanup as pending follow-up, not final.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7fb080eb8402d4c2` Emergency Infra Patches Need Explicit Follow-Up Ownership Treat urgent queue merges with known cleanup as pending follow-up, not final. Do: Carry explicit follow-up ownership for…
  - `e1faf158affb8fca` "File Getting Huge, Split in Another PR" When a Basic.lean file exceeds reasonable length, treat it as a module-splitting signal — defer cleanup to a follow-up PR rather than bloc…

## 52dfd10b9d03e001fa — Don't Change Formatting Style During Forward-Port Don't change formatting (spaces around ;, line breaks, etc.) during forward-porting — it adds noise to the diff.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 2
- Conflicts: `50548ba63a0f297e86`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `e1d09a9d9e423fda` Don't Change Formatting Style During Forward-Port Don't change formatting (spaces around ;, line breaks, etc.) during forward-porting — it adds noise to the diff. Do: Keep the for…
  - `30425e697d61b513` Don't Mix Cleanup into Forward-Port PRs Forward-port PRs should stay close to the source shape. Golf-only or cleanup-only changes in the same PR obscure the actual forward-port de…

## 2eb58add8afec2cd5d — Do Not Stack Multiple PRs on Outdated Mathport When a PR depends on another Mathlib4 port that hasn't landed yet, do not port multiple stacked PRs on an old mathport binary.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 2
- Conflicts: `480dabc62c8b071a47`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d8a03fa8076bd1ac` Use PR-Template depends on: #... Metadata for Stacked PRs When a PR depends on another open PR, record the dependency explicitly in the template dependency checklist. Do: Add depe…
- Negative examples:
  - `595affc198218bea` Do Not Stack Multiple PRs on Outdated Mathport When a PR depends on another Mathlib4 port that hasn't landed yet, do not port multiple stacked PRs on an old mathport binary. Do: W…

## 5bc8edd77c97ca9c16 — Do Not Combine Contradictory Readiness Labels Review-state labels should encode one clear state at a time.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 2
- Conflicts: `f45047fde3cf5a2dac`
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6db5a20ce392e5f5` Mark awaiting-review Only When the Diff Is Review-Ready Review labels should reflect actual review readiness, not intermediate cleanup state. Do: Set awaiting-review only after re…
- Negative examples:
  - `332f9db615319681` Do Not Combine Contradictory Readiness Labels Review-state labels should encode one clear state at a time. Do: keep labels mutually consistent (for example WIP while drafting, awa…

## a24cbb8c3f75b7cd6c — Do Not Change Case in Quoted Lean 3 Code in Comments Lean 3 quoted code in comments should preserve original casing.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `33734340908d12ab` Preserve Original Library Note in Comment Block When adding a porting note that references a library decision, preserve the original library note in a comment block. Do: Include t…
- Negative examples:
  - `441c3ffec8d6fc3c` Do Not Change Case in Quoted Lean 3 Code in Comments Lean 3 quoted code in comments should preserve original casing. Do: Leave quoted Lean 3 code as-is in comments Don't: Change c…

## 9ef7f2dd98c04129e5 — Deprecation over Deletion Prefer deprecating old names over deleting them.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `623b738428b70c16` Deprecation over Deletion Prefer deprecating old names over deleting them. Reference (PR 10280, sgouezel):
  - `08122bfb9c467fd3` Instance Removal Preference over Retention Prefer removing unnecessary instances over keeping them. Reference (PR 9990, dagurtomas):

## 314fa7b9311881cb34 — Count sorries (should decrease over time): 5.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_style, mathlib_taste.
- Positive examples:
  - `2a18483cd8507ec2` Before Committing 1. Check copyright headers: 2. Check line lengths: 3. Check naming violations: 4. Count sorries (should decrease over time): 5. Check for disallowed syntax:
  - `c611cb0bd9cc4b21` No Sorry in Merged PRs Reference (PR 10379, eric-wieser):

## ac9106265de58ac01c — Check Existing Open PRs Before Starting a Forward Port Port-status checks are necessary but not sufficient for avoiding duplicate work.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e889ef033673c9ea` Porting Metadata: Update After Merge After merging a port, update the port-status wiki to prevent duplicate work.
- Negative examples:
  - `93ba1a53c95f6c8f` Check Existing Open PRs Before Starting a Forward Port Port-status checks are necessary but not sufficient for avoiding duplicate work. Do: Confirm there is no active mathlib4 PR…

## a6798024eb18f4c850 — Add Porting Note Tag When Commenting on Changes If you add a comment that describes the change you made, add a porting note tag.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b9c3ccec84c77649` Add Porting Note Tag When Commenting on Changes If you add a comment that describes the change you made, add a porting note tag. Do: Add -- Porting note: prefix to any comment des…
  - `63380e5de542f73c` Remove Porting Notes from Statements When Fix Is Applied When a porting note describes a fix to a theorem statement, remove the porting note from the statement once the fix is app…

## 480dabc62c8b071a47 — Wait for Upstream Mathlib3 PR to Land Before Porting When a Mathlib4 file depends on a Mathlib3 change, wait for the Mathlib3 change to go through mathport first.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: `2eb58add8afec2cd5d`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `20b14122136cf0ef` Wait for Upstream Mathlib3 PR to Land Before Porting When a Mathlib4 file depends on a Mathlib3 change, wait for the Mathlib3 change to go through mathport first. Do: Wait for ups…

## 25315e3b308f8dc056 — Wait for Mathport Baseline After mathlib3 Merge Sync-sensitive ports should not be merged by timing coordination alone.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `438a1fb81dda90af` Wait for Mathport Baseline After mathlib3 Merge Sync-sensitive ports should not be merged by timing coordination alone. Do: Wait for the mathlib3 PR merge, wait for fresh mathport…

## d69916c247cf703a22 — Validate Linter Findings Before Refactoring for Them Some lint diagnostics are false positives in porting contexts.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4a56e48d1d87cf80` Validate Linter Findings Before Refactoring for Them Some lint diagnostics are false positives in porting contexts. Do: Confirm the lint finding is semantically valid; if not, kee…

## e60d41ab5d54c01d7a — Use runLinter --update for Nolints When bulk ports change lint outputs, use runLinter --update to update the nolints file — do not edit manually.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `3fc8b647ce715a40` Use runLinter --update for Nolints When bulk ports change lint outputs, use runLinter --update to update the nolints file — do not edit manually.

## 22e1fdc3330e2d0a90 — Use reviewdog for Automated Style and Import Checks reviewdog provides automated lint-style and import checks on PR diffs.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `04846d5b7c74562c` Use reviewdog for Automated Style and Import Checks reviewdog provides automated lint-style and import checks on PR diffs. Do: Address reviewdog-reported lint-style issues (redund…

## fc86a8bb0aca12479d — Use protected def for Structure Projection Names in Helper Namespaces When defining a helper def inside a namespace that coincides with a structure projection name, make it protected def so #print doesn't show it by default.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `000c9159d6ae1f02` Use protected def for Structure Projection Names in Helper Namespaces When defining a helper def inside a namespace that coincides with a structure projection name, make it protec…

## 28a7df9984a6531342 — Use let Over have for Simple Value Extraction When extracting a simple value from an exists-witness or destructuring, prefer let over have for data values.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `087dd5ec23e03477` Use let Over have for Simple Value Extraction When extracting a simple value from an exists-witness or destructuring, prefer let over have for data values. Do: let ⟨z, h⟩ := exist…

## 631e7c122c991ded5f — Use a New PR for Post-Merge Fixups Once a PR is merged, follow-up corrections should be tracked in a fresh PR.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `eb3ba32786eca67c` Use a New PR for Post-Merge Fixups Once a PR is merged, follow-up corrections should be tracked in a fresh PR. Do: Open a new PR for post-merge fixes and keep review context linea…

## daf8cf499c3d870f90 — Use `Π` for type-valued dependent function types Prefer `Π` when the quantified expression is type-valued rather than proposition-valued.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `dc868c45e128f6b5` Use `Π` for type-valued dependent function types Prefer `Π` when the quantified expression is type-valued rather than proposition-valued. Reserve `∀` for propositions. ```lean the…

## 60172ef0ded6c79c11 — Use `nontriviality` for `Nontrivial` assumptions When a proof needs `[Nontrivial α]`, use `nontriviality α` early rather than manually constructing the instance.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5ef23c26061e368e` Use `nontriviality` for `Nontrivial` assumptions When a proof needs `[Nontrivial α]`, use `nontriviality α` early rather than manually constructing the instance. Tag supporting le…

## d5e141b25ec00c0228 — Use `map_...` for homomorphism-preservation lemmas For lemmas stating that a homomorphism preserves an operation or constant, use the standard `map_*` pattern, such as `map_add`, `map_mul`, or `map_zero`.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e7f029989d97986a` Use `map_...` for homomorphism-preservation lemmas For lemmas stating that a homomorphism preserves an operation or constant, use the standard `map_*` pattern, such as `map_add`,…

## f9f90ac3a89e427a70 — Treat File-Length Linter Hits as Scope Signals When a file-size linter triggers, reviewers treat that as a cue to plan a structural split, not as a reason to add more exceptions.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f7d391c9877b0dab` Treat File-Length Linter Hits as Scope Signals When a file-size linter triggers, reviewers treat that as a cue to plan a structural split, not as a reason to add more exceptions.…

## ca98370266db5b318a — Trans Instance for Custom Relations Add Trans instance for custom relations to enable trans syntax.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `dab8853245e1e0e7` Trans Instance for Custom Relations Add Trans instance for custom relations to enable trans syntax. Reference (PR 10494):

## 41d437f80a0b734dce — Theorem Strengthening Obligation Reviewers won't let weaker theorems merge when stronger forms are provable — author has obligation to strengthen before merge.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9c05640ae5000ee2` Theorem Strengthening Obligation Reviewers won't let weaker theorems merge when stronger forms are provable — author has obligation to strengthen before merge. Reference (PR 9697,…

## c3cd249fdaa7aaddb2 — Theorem Over lemma for Top-Level Declarations Prefer theorem over lemma for declarations visible at the top level of a theory file.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4f74e4c1ce43226e` Theorem Over lemma for Top-Level Declarations Prefer theorem over lemma for declarations visible at the top level of a theory file. Reference (PR 9814):

## f2f3e47e3494d9a12b — Termination_by Explicit Param Prefer termination_by x => x over termination_by _ => x — explicit naming is expected style.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d4c89919d11c0fd9` termination_by Explicit Param Prefer termination_by x => x over termination_by _ => x — explicit naming is expected style. Reference (PRs 9648, 9640): Reviewers consistently prefe…

## fa2ccba419576a584b — Submodule.Pcomap: Add Complementary Lemma When Adding Submodule.map When adding a lemma involving Submodule.map, consider whether the complementary Submodule.pcomap lemma should also be added or documented.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `de28c7d2cee8b27b` Submodule.Pcomap: Add Complementary Lemma When Adding Submodule.map When adding a lemma involving Submodule.map, consider whether the complementary Submodule.pcomap lemma should a…

## e6db8b168249645bf7 — Stage Large Refactors in Reviewable Passes For big API refactors, sequence work into mechanical and semantic phases.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e99c1e6abb0055a5` Stage Large Refactors in Reviewable Passes For big API refactors, sequence work into mechanical and semantic phases. Do: Prefer sequence: rename+deprecate, then add new lemmas, th…

## e70d5fea47ad940273 — Split Orthogonal Style Churn from Semantic Refactors When a PR changes hierarchy/semantics, orthogonal style normalization should be split out.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `78d448d4e4ad6e29` Split Orthogonal Style Churn from Semantic Refactors When a PR changes hierarchy/semantics, orthogonal style normalization should be split out. Do: move broad style rewrites (for…

## cc20fdcdc1683816e8 — Split Large PRs by Quick-Reviewable Chunks First When review load is super-linear in PR size, isolate easy components into smaller PRs.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4cdcb27df433b641` Split Large PRs by Quick-Reviewable Chunks First When review load is super-linear in PR size, isolate easy components into smaller PRs. Do: split off independent low-risk chunks t…

## 3b18a76e754b9f24e2 — Skip Ports That Are Intentionally Deferred Upstream Some Lean 3 modules are intentionally deferred because Lean 4 replacements are in flight.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `419d601b74847eee` Skip Ports That Are Intentionally Deferred Upstream Some Lean 3 modules are intentionally deferred because Lean 4 replacements are in flight. Do: Defer such ports, keep tracking m…

## bf9730e18d165710ee — Simps (config := { rhsMd := semireducible }) Replaced by simps!

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6459c38bcd1a41b1` simps (config := { rhsMd := semireducible }) Replaced by simps! In Mathlib4 ports, simps (config := { rhsMd := semireducible }) is replaced by simps!. Do: Replace with simps! and…

## fec1b06d1010c20c45 — Silent Approval by Silent Merge Reviewers sometimes do thorough review without commenting and silently merge.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3ec1c4374c87533e` Silent Approval by Silent Merge Reviewers sometimes do thorough review without commenting and silently merge. Reference (PR 10312, kmill):

## b4728ff435d996425b — Set_option synthInstance.eta as Temporary Workaround When instance synthesis causes problems, set_option synthInstance.eta false (or true) can be a temporary workaround.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `20d6c71355e341fc` set_option synthInstance.eta as Temporary Workaround When instance synthesis causes problems, set_option synthInstance.eta false (or true) can be a temporary workaround. Document…

## ab96b99986c84a571d — Set Explicit Priorities on ext Lemmas That Need to Fire First When the wrong extensionality lemma fires and manual ext calls are needed, add a local priority attribute instead.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cfdccc99136bead6` Set Explicit Priorities on ext Lemmas That Need to Fire First When the wrong extensionality lemma fires and manual ext calls are needed, add a local priority attribute instead. Do…

## c7356570b0f3df4c00 — Scope linter.uppercaseLean3 Exceptions to One Site Uppercase Lean 3 naming compatibility should be a narrow local exception.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a4e9714d58542dc2` Scope linter.uppercaseLean3 Exceptions to One Site Uppercase Lean 3 naming compatibility should be a narrow local exception. Do: Use set_option linter.uppercaseLean3 false in at t…

## 7f72e50c9e589a76d1 — Run lake exe shake --fix Before Merging Lie Algebra PRs

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `06c7a7c5b23d42b6` Run lake exe shake --fix Before Merging Lie Algebra PRs Reference (PR 10158):

## 705d8aaa651c6ef579 — Review the refined Lean file {{TARGET_FILE}}.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: agent_b_prompt.core.
- Positive examples:
  - `6c28f8905a0ddf52` Review the refined Lean file {{TARGET_FILE}}. Review checklist:

## 18a2b6e1170b193e63 — Restart Stale Ports from a Fresh Baseline When a port branch drifts far behind upstream changes, reset the porting baseline.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f83799683775b69f` Restart Stale Ports from a Fresh Baseline When a port branch drifts far behind upstream changes, reset the porting baseline. Do: Restart from the latest mathport output and replay…

## 260385807369ae5d15 — Resolve Review Threads with Ownership Discipline Thread resolution should reflect whether the topic is a mechanical fix or an open discussion.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `02977437dcfa182c` Resolve Review Threads with Ownership Discipline Thread resolution should reflect whether the topic is a mechanical fix or an open discussion. Do: Authors resolve straightforward…

## 7daf0ab794d5184221 — Remove stale comments, resolved TODOs, obsolete porting notes, and dead suppressions promptly once they stop being true.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `4b0e4b9efff9b5f2` Remove stale comments, resolved TODOs, obsolete porting notes, and dead suppressions promptly once they stop being true. Documentation, Diagnostics, And Compatibility

## d9dc60b86c234392ed — Remove Temporary Attempt Markers from Titles Before Merge Final PR titles should be stable and release-quality.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a2f04a8a1037e236` Remove Temporary Attempt Markers from Titles Before Merge Final PR titles should be stable and release-quality. Do: Remove retry counters and scratch markers before merge approval…

## d4c0404e01ba1ab041 — Remove Stale Porting Notes Once Blockers Are Gone Porting breadcrumbs are temporary and should be cleaned when they stop describing a live issue.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5fed6ad46452d631` Remove Stale Porting Notes Once Blockers Are Gone Porting breadcrumbs are temporary and should be cleaned when they stop describing a live issue. Do: Delete or rewrite Porting not…

## 89c0ad2ded8431150c — Re-Queue Only After Latest Green Build For delegated/queue-driven PRs, merge commands should target the latest post-fix head, not an older successful run.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `57cddc3cf8698143` Batch 93 Signals: Re-Queue Only After Latest Green Build For delegated/queue-driven PRs, merge commands should target the latest post-fix head, not an older successful run. Do: af…

## 96f0de4c61f3c0b2ca — Put Pure File Moves in an Isolated First Commit Make the first commit move files without semantic edits, then stack semantic commits.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b11ff3826272388d` Put Pure File Moves in an Isolated First Commit Do: Make the first commit move files without semantic edits, then stack semantic commits. Don't: Mix path moves and semantic refact…

## 3a23e8fe7bec48924b — Publish Cumulative Benchmark Narratives for Linter/Perf PRs Long-running linter or performance PRs tend to run many benchmark permutations; reviewers need one cumulative summary before merge decisions.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `01e35a55d5dd71eb` Publish Cumulative Benchmark Narratives for Linter/Perf PRs Long-running linter or performance PRs tend to run many benchmark permutations; reviewers need one cumulative summary b…

## c6860c976007d5a479 — Proof_wanted for Unproven Theorems Use proof_wanted instead of sorry for theorems that should be proven but aren't yet.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `95d7e4a3df86d3a2` proof_wanted for Unproven Theorems Use proof_wanted instead of sorry for theorems that should be proven but aren't yet. Reference (PR 10026):

## b5dadd7d1040e232f4 — Prime Notation (') for Variants vs Explicit Names for Different Functions Adding ' to a name indicates a variant of the same function, not a completely different function.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `497739ee29871f5a` Prime Notation (') for Variants vs Explicit Names for Different Functions Adding ' to a name indicates a variant of the same function, not a completely different function. Do: neg…

## 1cc8462edc72b5171c — Preserve compatibility with likely upstream `Std` conventions when relevant If a feature plausibly belongs in `Std`, avoid Mathlib-specific design choices that would block future upstreaming.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: `7f1278617fd9d3fd2e`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `3098a11b0ebe8a53` Preserve compatibility with likely upstream `Std` conventions when relevant If a feature plausibly belongs in `Std`, avoid Mathlib-specific design choices that would block future…

## baf90c66c312b0db03 — Preserve Declaration Kind During Mechanical Ports Mechanical ports should preserve declaration categories unless a design change is intentional and documented.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6e97f32b03b9ee63` Preserve Declaration Kind During Mechanical Ports Mechanical ports should preserve declaration categories unless a design change is intentional and documented. Do: Keep def, lemma…

## dc466c0d7f0b406c94 — Prefer explicit type signatures on new public declarations Give new public definitions and lemmas clear type signatures rather than relying on inference.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `6797b07e1bfa4669` Prefer explicit type signatures on new public declarations Give new public definitions and lemmas clear type signatures rather than relying on inference. This makes declarations e…

## 3882a2b52dccca8374 — Prefer Tiny New Files Over Changing Imports in Basic Files Reference (PR 10390, dagurtomas): "I prefer creating tiny new files rather than modifying import chains in basic files"

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `aff04fcecb3a7229` Prefer Tiny New Files Over Changing Imports in Basic Files Reference (PR 10390, dagurtomas): "I prefer creating tiny new files rather than modifying import chains in basic files"

## 1d95f037ccd1f3fa1e — Prefer Structured Variables over Ad-hoc Names Prefer structured variables like c₁ : Cofan f₁ over X₁, g₁ etc.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6d32841defc7fd11` Prefer Structured Variables over Ad-hoc Names Prefer structured variables like c₁ : Cofan f₁ over X₁, g₁ etc. Reference (PR 10419, joelriou):

## d69ed93964479a4a04 — Post-Review Extras Belong in Follow-Up PRs After substantive review has started, keep new changes narrowly tied to existing review feedback.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `21923c40a9bfe6ad` Post-Review Extras Belong in Follow-Up PRs After substantive review has started, keep new changes narrowly tied to existing review feedback. Do: Open a follow-up PR for additional…

## f2496e9216fc14ead4 — Porting Notes Should Be Precise: State What Was Added vs.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `46cb4c8b8761960d` Porting Notes Should Be Precise: State What Was Added vs. Preserved Generic "Porting note:" comments don't help future readers. Be specific about what was added and what was prese…

## bb826b902c699eda58 — Porting Notes Should Be Cleaned Up Porting notes like clear x y, have : Nonempty := ...

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `edce77497fd69ea8` Porting Notes Should Be Cleaned Up Porting notes like clear x y, have : Nonempty := ... should be cleaned up after porting. Reference (PR 9908):

## e31632326b51324ce6 — Port First, Upstream Fixes Separately When a port exposes suspicious legacy behavior, keep the port faithful and track fixes upstream.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `41c70d1838b4aeb4` Port First, Upstream Fixes Separately When a port exposes suspicious legacy behavior, keep the port faithful and track fixes upstream. Do: Open a follow-up upstream/core issue or…

## dc693cb79eaaae0d1c — Performance Regressions Need Source-Level Porting Notes When a port compiles with significant elaboration slowdown, leave an explicit in-source breadcrumb.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `11460c137f8d6d13` Performance Regressions Need Source-Level Porting Notes When a port compiles with significant elaboration slowdown, leave an explicit in-source breadcrumb. Do: Add a Porting note:…

## da06a41fd1eeebe3a3 — Performance Patches: Leave Headroom on maxHeartbeats When reducing maxHeartbeats to fix a slow proof, leave some margin rather than cutting to exactly the observed minimum.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `9a670d7110126ca9` Performance Patches: Leave Headroom on maxHeartbeats When reducing maxHeartbeats to fix a slow proof, leave some margin rather than cutting to exactly the observed minimum. Do: Se…

## 061a8b9f124d5d4576 — PRs Doing Too Many Things → Split

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `29d4dab47e1ccbf9` PRs Doing Too Many Things → Split Reference (PR 10256):

## cd2d89bfedd87831bf — PR Description: Curated Summary, Not Porting Dump PR descriptions should stay concise and decision-focused.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b56d213a89883908` PR Description: Curated Summary, Not Porting Dump PR descriptions should stay concise and decision-focused. Do: Keep the PR description focused on summary, dependency links, and a…

## 893c5fec068f643274 — PR Description Conventions Same format as commit messages applies to PR descriptions.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e008165a294f6388` PR Description Conventions Same format as commit messages applies to PR descriptions.

## bef2bec6c3e8c9f76a — One Source File Per Port PR by Default Port review quality is higher when each PR tracks one source file against mathport baseline.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2e9989f075edb7a3` One Source File Per Port PR by Default Port review quality is higher when each PR tracks one source file against mathport baseline. Do: Split independent source-file ports into se…

## a43901c56b82741823 — Official Lean Convention Deprecation format: Use ISO date format YYYY-MM-DD.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4234a4c050ea4899` Official Lean Convention Deprecation format: Use ISO date format YYYY-MM-DD. 6-month deprecation window — deprecated declarations can be deleted 6 months after deprecation date. A…

## 3d70692ea5ac079241 — Notation/Precedence PRs Need Docstring + Parsing Notes Before Merge Notation rollouts that change precedence should ship with explicit parsing guidance in module/operator docs.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2b6d6e559c0b158a` Notation/Precedence PRs Need Docstring + Parsing Notes Before Merge Notation rollouts that change precedence should ship with explicit parsing guidance in module/operator docs. Do…

## 71259549b935e7d2f5 — No Whitespace-Only Changes in Unrelated Files in Large PRs In large PRs with many changed files, avoid making whitespace or formatting changes to files that are not otherwise modified.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f302fb0b8cbd157b` No Whitespace-Only Changes in Unrelated Files in Large PRs In large PRs with many changed files, avoid making whitespace or formatting changes to files that are not otherwise modi…

## 7d228bf4b7a988b693 — No Lemmas "Just in Case"; Wait for Downstream Demand Don't add lemmas speculatively — wait for actual downstream use before adding.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b7f25e7c5c9c126e` No Lemmas "Just in Case"; Wait for Downstream Demand Don't add lemmas speculatively — wait for actual downstream use before adding. Reference (PR 9734, YaelDillies): "I indeed dou…

## 6ae8c0686ba35ba497 — No Code-Style Changes in Doc-Only PRs Doc PRs should not contain code-style changes like set_option autoImplicit — keep them separate.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d4bb341b2096ebc0` No Code-Style Changes in Doc-Only PRs Doc PRs should not contain code-style changes like set_option autoImplicit — keep them separate. Reference (PR 9766, j-loreaux): "please remo…

## a5821f2a8f6a5f43eb — New Theory Directions Need Explicit Reviewer/Maintainer Coverage Large PRs that open new theory areas should confirm technical-review and maintenance ownership before extended review cycles.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `715817c13064bcae` New Theory Directions Need Explicit Reviewer/Maintainer Coverage Large PRs that open new theory areas should confirm technical-review and maintenance ownership before extended rev…

## 1324ca40d4149131d1 — New @[csimp] Rewrites Need Runtime Witness Tests @[csimp] changes are performance-sensitive and need executable evidence.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `6ea7674df0fd8c8e` New @[csimp] Rewrites Need Runtime Witness Tests @[csimp] changes are performance-sensitive and need executable evidence. Do: Add a focused test under test/ that evaluates a repre…

## ea73b6d1fcdd7306a1 — Namespace Moves — Only First Alias Needed During namespace moves, use the script output to determine which aliases are actually needed.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8f57a5de27c5a9fb` Namespace Moves — Only First Alias Needed During namespace moves, use the script output to determine which aliases are actually needed. A full mesh alias between overlapping renam…

## 1c21549d1c944f0501 — Merge-Queue Discipline for Ongoing Review Even after bors interaction starts, reviewers expect active maintenance of description quality and quick conflict/build follow-up.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `526b4b4018090b94` Batch 92 Signals: Merge-Queue Discipline for Ongoing Review Even after bors interaction starts, reviewers expect active maintenance of description quality and quick conflict/build…

## 52b077b3a5373b3a8a — Mechanical Sweeps Need Selective Rollback When Needed Large mechanical style sweeps should prioritize reviewability over total churn completion.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `653d963dc8987c54` Batch 92 Signals: Mechanical Sweeps Need Selective Rollback When Needed Large mechanical style sweeps should prioritize reviewability over total churn completion. Do: Revert conte…

## 79b3e0077950fac7d0 — Mechanical Style Sweeps Need Manual Exception Passes After bulk style rewrites, run a manual pass for misleading indentation and argument-layout exceptions before merge.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `37762f67eb8a2f36` Mechanical Style Sweeps Need Manual Exception Passes Do: After bulk style rewrites, run a manual pass for misleading indentation and argument-layout exceptions before merge. Don't…

## 0f0a7a1c918ec14547 — Mathlib Taste — Skill Reference Condensed from Official Lean Community Guidelines + 57 batches of PR review analysis Last updated: 2026-03-26

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c03d9826dd56adfb` Mathlib Taste — Skill Reference Condensed from Official Lean Community Guidelines + 57 batches of PR review analysis Last updated: 2026-03-26 ---

## 7bf229767159adf6c5 — Match File Placement to Existing Module Conventions When adding to a module family, follow existing file organization patterns.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `44fdc690f451c638` Match File Placement to Existing Module Conventions When adding to a module family, follow existing file organization patterns. Do: Place PiTensorProduct additions in RingTheory.P…

## e6733b327759ca2c2b — Maintainer Self-Merge via bors d+ Delegation Delegated maintainer merges use bors d+ (delegated approval), not the maintainer's own bors r+.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8b161b8c8739b78f` Maintainer Self-Merge via bors d+ Delegation Delegated maintainer merges use bors d+ (delegated approval), not the maintainer's own bors r+. Reference (PR 9550, 9551):

## 26531a76bfa61b513e — Link prior discussion and keep follow-up in the relevant thread If a PR continues an earlier design discussion, link the relevant Zulip thread or prior discussion in the PR.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9eb2cca3ff822ecc` Link prior discussion and keep follow-up in the relevant thread If a PR continues an earlier design discussion, link the relevant Zulip thread or prior discussion in the PR. Conti…

## 2c1b2c726e297c59bb — Leave TODO When Dot-Notation Refactor Is Deferred When a suggested improvement is declined, leave an explicit TODO.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d887e7efe2083802` Leave TODO When Dot-Notation Refactor Is Deferred When a suggested improvement is declined, leave an explicit TODO. Reference (PR 10135, YaelDillies):

## d40dace2bd23bc4627 — Large Refactor/Deletion PRs Need Motivation and Review Map Upfront Large PRs without motivation prose block reviewer velocity.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a395e77ff67ed999` Large Refactor/Deletion PRs Need Motivation and Review Map Upfront Large PRs without motivation prose block reviewer velocity. Do: Include motivation prose and review map (which f…

## 28b80098af6e97f4d4 — Large Files Need Style Exception, Compression, or Split Files exceeding ~1500 lines need either style-exception, compression (group lemmas tightly), or split.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d54b8a15d4a824bc` Large Files Need Style Exception, Compression, or Split Files exceeding ~1500 lines need either style-exception, compression (group lemmas tightly), or split. Do: Add to style-exc…

## 8efbca45a008a18346 — Land Core Result First, Queue API Expansion Follow-Up When a theorem PR becomes dense with secondary refactors and generalizations, keep the central result mergeable and move optional expansions to follow-up PRs.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e1aa245a0c5bfd44` Land Core Result First, Queue API Expansion Follow-Up When a theorem PR becomes dense with secondary refactors and generalizations, keep the central result mergeable and move opti…

## 757bbea54264ae3fd4 — Keep Reusable Subproofs When Justified When authoring bijectivity proofs, keeping explicit injective/surjective sublemmas is justified if they'll be used in future proofs, even if reviewer suggests inlining.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0f644ddc561c18d8` Keep Reusable Subproofs When Justified When authoring bijectivity proofs, keeping explicit injective/surjective sublemmas is justified if they'll be used in future proofs, even if…

## 4446875485949732fd — Keep Porting Notes for Active Blockers Only Porting notes should track unresolved blockers, not routine translation cleanup.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `50f75ff8260848ff` Keep Porting Notes for Active Blockers Only Porting notes should track unresolved blockers, not routine translation cleanup. Do: Keep Porting note: comments for active regressions…

## 5643f633ccdfd34405 — Keep Porting Diffs Merge-Ready Committed diffs should not contain commented-out placeholders, parked declarations, or unresolved sorry.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `75c440dfade47858` Keep Porting Diffs Merge-Ready Committed diffs should not contain commented-out placeholders, parked declarations, or unresolved sorry. Do: Keep failing code visible and fix it be…

## 089c4a3318de072910 — Keep PR metadata synchronized with the actual change If the scope of a PR changes, update the title, commit message, and summary to match what the PR now does.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `c75398e72437f7b6` Keep PR metadata synchronized with the actual change If the scope of a PR changes, update the title, commit message, and summary to match what the PR now does. In particular, if u…

## 497f3d5249016e0b57 — Keep PR Summary Aligned with the Actual Final Diff After review-driven direction changes (split/revert/rebundle), the PR description should be refreshed to match the current patch.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `41f2d29ec5293432` Keep PR Summary Aligned with the Actual Final Diff After review-driven direction changes (split/revert/rebundle), the PR description should be refreshed to match the current patch…

## b4b1535744f22ff651 — Keep Legacy Syntax During Migration If Immediate Removal Breaks Teaching Material Syntax modernization should include a transition window when current users depend on old syntax.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `163c8760c9fce372` Keep Legacy Syntax During Migration If Immediate Removal Breaks Teaching Material Syntax modernization should include a transition window when current users depend on old syntax.…

## 1c401c5b99d5ce2075 — Keep Large Mechanical Syntax Sweeps Script-Generated and Isolated Put broad syntax-only or punctuation-only rewrites in a dedicated PR and document the script or command that generated the edits.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c8f9f135264506c8` Keep Large Mechanical Syntax Sweeps Script-Generated and Isolated Do: Put broad syntax-only or punctuation-only rewrites in a dedicated PR and document the script or command that…

## f7fe5892a6cd2ec776 — Keep Generated Manifest Churn Out of Port PRs Port PRs should not carry incidental dependency-manifest edits.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e9f6c4965d866de3` Keep Generated Manifest Churn Out of Port PRs Port PRs should not carry incidental dependency-manifest edits. Do: Revert accidental lake-manifest.json changes to the current maste…

## 2a4b2756297c676fef — Keep File-Split and Move PR Histories Commit-Reviewable When a PR mostly moves declarations across files, reviewers often read it commit-by-commit and need a clean history to track motion versus edits.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7908751faaca4872` Keep File-Split and Move PR Histories Commit-Reviewable When a PR mostly moves declarations across files, reviewers often read it commit-by-commit and need a clean history to trac…

## bc3f0888f75de07bca — Keep Additive Alignments Instead of Convenience #noalign Expected additive counterparts should remain aligned.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f2b8b83a747f9c69` Keep Additive Alignments Instead of Convenience #noalign Expected additive counterparts should remain aligned. Do: Keep additive #align mappings when additive declarations exist.…

## 2e98da26db1304389d — Include Motivation for Non-Obvious Utility APIs Explain concrete downstream use cases in the PR description when introducing a new utility API whose value is not immediately obvious.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1868d3b320a5761d` Include Motivation for Non-Obvious Utility APIs Do: Explain concrete downstream use cases in the PR description when introducing a new utility API whose value is not immediately o…

## e5d3e930802a07e72f — Import Cycle Prevention with assert_not_exists Use assert_not_exists Field pattern to prevent import cycles.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e162f68d89a2a0ec` Import Cycle Prevention with assert_not_exists Use assert_not_exists Field pattern to prevent import cycles. Reference (PR 10392):

## 0afab33ad816924b7b — Handle New Lemmas Introduced by Merged Code When a merge introduces new lemmas that require statement updates, the author who triggered the merge is responsible for handling those updates.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `80f2d1f6d7070523` Handle New Lemmas Introduced by Merged Code When a merge introduces new lemmas that require statement updates, the author who triggered the merge is responsible for handling those…

## cd1d1a74211e07264a — Generalize to Weakest Assumptions Before Merging Proactively generalize theorem families to weakest assumptions when reviewers confirm viability.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5429d5246967a8c4` Generalize to Weakest Assumptions Before Merging Proactively generalize theorem families to weakest assumptions when reviewers confirm viability. Reference (PR 9613, 9624, already…

## a2b96f7ed47eaa5399 — Generalize Lemmas to Be Independently Useful When golfing or refactoring, generalize lemmas so they're independently useful.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ddc3abfa60c43fd4` Generalize Lemmas to Be Independently Useful When golfing or refactoring, generalize lemmas so they're independently useful. Reference (PR 10377, loefflerd):

## 102cd14080bde50120 — FunextN / funext1 MetaM Helpers New MetaM helpers for applying funext N times or once, respectively, introduced for the mk_eq attribute.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `229dcfabe772e663` funextN / funext1 MetaM Helpers New MetaM helpers for applying funext N times or once, respectively, introduced for the mk_eq attribute. Reference (PR 9659): mvarId.funextN for mu…

## b7fc58bd5444b73644 — Forward-Port PR Descriptions Should Include Port-Status Range Links Review speed improves when port scope is directly traceable to source ranges.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e941b5f95f38a465` Forward-Port PR Descriptions Should Include Port-Status Range Links Review speed improves when port scope is directly traceable to source ranges. Do: Add direct port-status range…

## d5324e0e2e95b50123 — Follow porting layout and alignment conventions During ports, first mirror the Lean 3 / Mathlib3 file layout and keep the Lean 4 file close to the source in order and structure.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e74cfdd091f90a03` Follow porting layout and alignment conventions During ports, first mirror the Lean 3 / Mathlib3 file layout and keep the Lean 4 file close to the source in order and structure. P…

## c691b6cb0d26e34ff1 — Follow Dashboard Coordination Requests Before Porting Ping listed owners or blockers before porting a file when the dashboard requests coordination.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `9edcfc2333cac2d8` Follow Dashboard Coordination Requests Before Porting Do: Ping listed owners or blockers before porting a file when the dashboard requests coordination. Don't: Start parallel work…

## 26f9efe67bb00bd2fd — Fewer Imports Preferable to More Accept explicit type annotations over adding transitive imports.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `059445f2cd36a851` Fewer Imports Preferable to More Accept explicit type annotations over adding transitive imports. Reference (PR 9825):

## ce1bf7ee4c7fb31366 — Extend Existing Linked Sync PRs Instead of Opening Parallel Ones When the upstream commit history already points to an existing sync PR, continue on that PR.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3b277ecd10e541e1` Extend Existing Linked Sync PRs Instead of Opening Parallel Ones When the upstream commit history already points to an existing sync PR, continue on that PR. Do: Push follow-up sy…

## 0018001edba19a175c — Explain why the change improves the codebase, not only what text was edited.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `cbb887721f0a1e1e` Explain why the change improves the codebase, not only what text was edited. Review Scope And Change Hygiene

## fa3b110301b4167dfe — Explain motivation and contrast with previous behavior

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `aa9c2ce1eab04020` Explain motivation and contrast with previous behavior

## 7720474aefb633c383 — Explain Performance Improvement Methodology in PR Description When a PR makes performance improvements (especially to structure instances), explain how the changes were discovered and whether they are expected to be comprehensive.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `86b1825323c54f39` Explain Performance Improvement Methodology in PR Description When a PR makes performance improvements (especially to structure instances), explain how the changes were discovered…

## aa6506128a9c13abad — Enforce recurring structural rules with linters and CI If a style or hygiene issue recurs, prefer a linter or CI check over reviewer memory.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `ad2f91983d25117b` Enforce recurring structural rules with linters and CI If a style or hygiene issue recurs, prefer a linter or CI check over reviewer memory. Integrate checks into standard Mathlib…

## 55554098862d00708e — Don't Remove #align Lines When Moving Files When relocating files, preserve all valid #align lines — removing them during move-only PRs is extra churn that serves no purpose.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: `8cfcf546889e655c36`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `44a933cc8f7b3b88` Don't Remove #align Lines When Moving Files When relocating files, preserve all valid #align lines — removing them during move-only PRs is extra churn that serves no purpose. Do:…

## a863ee20acd754fd33 — Document Instance Strengthening Relationships on Weaker Instance When removing a weaker instance for a stronger one, add a doc note on the weaker location explaining the relationship.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c73bb0c63266db8c` Document Instance Strengthening Relationships on Weaker Instance When removing a weaker instance for a stronger one, add a doc note on the weaker location explaining the relations…

## fb5f29f0a4c1d4e0fe — Do not end with a period

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `7193861d21688550` Do not end with a period

## e91787eb3f3b31dc97 — Do not capitalize first letter

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c398f456891bbf05` Do not capitalize first letter

## 50c02ef04f0aae23ec — Do not bury semantic changes inside large cosmetic rewrites or unrelated modernization.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: `298b662e1c20611d9c`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Negative examples:
  - `82c4768bf1ca6221` Do not bury semantic changes inside large cosmetic rewrites or unrelated modernization. Review Scope And Change Hygiene

## 3334a82f136d41c103 — Do Not Commit .olean Files in Feature PRs Compiled .olean files should not be checked into the repository in feature or refactor PRs.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `5d9c3450791497b8` Do Not Commit .olean Files in Feature PRs Compiled .olean files should not be checked into the repository in feature or refactor PRs. Do: Ensure the PR only contains source code c…

## 95f62d7ee0e64fa01c — Do Not #align Private Declarations #align metadata is for cross-file name mapping.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `36d3e4c2b63e1c28` Do Not #align Private Declarations #align metadata is for cross-file name mapping. Do: Add #align entries for non-private declarations that need cross-file mapping. Don't: Add #al…

## 5dc23e11911d7bb4cb — Disambiguate Overloaded Terms in Merge-Bound Titles Terms like lift, map, or equiv are too vague on their own once they become commit text.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `44c8ba4a6cf77d23` Disambiguate Overloaded Terms in Merge-Bound Titles Terms like lift, map, or equiv are too vague on their own once they become commit text. Do: Name the concrete object in the tit…

## 3ff51ae115a06e3d8a — Direct Rename Over Deprecation for Pre-Merge Naming Corrections Pre-merge naming nits caught in review should be corrected directly, without creating deprecation aliases.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cd0698de8aaa46f8` Direct Rename Over Deprecation for Pre-Merge Naming Corrections Pre-merge naming nits caught in review should be corrected directly, without creating deprecation aliases. Do: Appl…

## 3e5cfe0d69f4b1a59b — Dependency-Cleanup PRs Need Explicit Import-Delta Reporting PRs marketed as import cleanup should state exactly whether imports became weaker, stronger, or unchanged.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `316fec4276fe626c` Dependency-Cleanup PRs Need Explicit Import-Delta Reporting PRs marketed as import cleanup should state exactly whether imports became weaker, stronger, or unchanged. Do: report c…

## c027312ddfa3125a8b — Dependency Ordering Awareness When splitting PRs, be aware of merge order across related PRs — coordinate which PR should merge first.

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `11402081df6b156b` Dependency Ordering Awareness When splitting PRs, be aware of merge order across related PRs — coordinate which PR should merge first. Reference (PR 9854, riccardobrasca): "should…

## 227e4d3ad1b19ca148 — Dependencies If PR depends on others, list in footer:

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `8dc2423b7e4dea93` Dependencies If PR depends on others, list in footer:

## d47ae03486b5a3d65e — Defer Naming Decisions to Mathlib-Wide Consensus When a naming question affects multiple files, defer rather than making unilateral choices.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2aa55ae63f98acc1` Defer Naming Decisions to Mathlib-Wide Consensus When a naming question affects multiple files, defer rather than making unilateral choices. Reference (PR 10214, YaelDillies):

## bce78105e7438a89af — Coordinated PR Conflict Hygiene When multiple related PRs have merge conflicts, explicit comments about resolution before requeue.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d3b2f8b65e58ca7a` Coordinated PR Conflict Hygiene When multiple related PRs have merge conflicts, explicit comments about resolution before requeue. Reference (PR 9777/9778/9779):

## 8a60d8c3196b34f4d0 — Coordinate with Dependent/Overlapping PRs

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `64fb51512bfa7466` Coordinate with Dependent/Overlapping PRs Reference (PR 10140, 10141):

## 2166234a15c60fee46 — Coordinate Before Pushing to Another Author Branch Cross-author branch edits require explicit owner coordination before pushing changes.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `073683d1919c2e30` Coordinate Before Pushing to Another Author Branch Cross-author branch edits require explicit owner coordination before pushing changes. Do: Ask and receive branch-owner confirmat…

## 49adb1bc3341dfe7e7 — Confirm with Prior Authors Before Deprecating Their User-Facing Lemmas Deprecation of recently introduced lemmas should include explicit coordination with the original contributor when feasible.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b065377c19322779` Confirm with Prior Authors Before Deprecating Their User-Facing Lemmas Deprecation of recently introduced lemmas should include explicit coordination with the original contributor…

## 4e53e51806563e01b4 — Code Structure: Bindings Inside Match Arms Local bindings that are only used within a match arm should be placed inside that arm.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f09078c0404e4499` Code Structure: Bindings Inside Match Arms Local bindings that are only used within a match arm should be placed inside that arm. Do: Place let bindings inside the match arm where…

## 65145771a6be530be5 — Co-Authored "Whoops" Commits = Pair-Programming Style Maintainers directly edit contributor PRs for minor fixes via co-authored "whoops" commits rather than leaving review comments.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5a2412f38f3fbd86` Co-Authored "Whoops" Commits = Pair-Programming Style Maintainers directly edit contributor PRs for minor fixes via co-authored "whoops" commits rather than leaving review comment…

## 1561c19b1147a2fda1 — Close Superseded PRs Explicitly Add closes #...

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `5fe65e7aa66301e2` Close Superseded PRs Explicitly Do: Add closes #... in replacement PR descriptions when superseding earlier PRs. Don't: Leave superseded PR chains open without explicit closure li…

## c4e41f4fa8e21fc196 — Check Port-Status Claims Before Opening a Port PR Before starting a file port, verify claim/ownership in the port-status tracker to avoid duplicate PRs.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c6dbc1afd63450f2` Check Port-Status Claims Before Opening a Port PR Before starting a file port, verify claim/ownership in the port-status tracker to avoid duplicate PRs.

## 3780cad8835c0ff814 — CI Script Changes Need Fresh-Environment Validation Plan When changing installation scripts or environment bootstrap logic, reviewers expect a plan for reproducible testing on a clean machine.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `833c4ad01a82cc99` CI Script Changes Need Fresh-Environment Validation Plan When changing installation scripts or environment bootstrap logic, reviewers expect a plan for reproducible testing on a c…

## c6ab5c569b4a99fcf4 — CI Knob Changes Should Link Design Discussion in Commit Text Small CI config changes (for example bors.toml tuning) still need provenance for why the chosen value is justified.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2ce2eb065cb89490` CI Knob Changes Should Link Design Discussion in Commit Text Small CI config changes (for example bors.toml tuning) still need provenance for why the chosen value is justified. Do…

## 957227620f3445fd29 — Breaking Changes

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b83114c24e9e0aea` Breaking Changes

## 0d97a2a45d04885f70 — Bench Verification for Instance-Removal PRs Even small instance removals warrant !bench checks.

- Severity: `should`
- Scope: `instance`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `41e00c1cadada2c6` Bench Verification for Instance-Removal PRs Even small instance removals warrant !bench checks. Reference (PR 10116, kbuzzard):

## 262d686b6eea651861 — Bad Variable Names for Specific Structures Some variable names are poor conventions for specific mathematical structures.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `989bef409c9ed114` Bad Variable Names for Specific Structures Some variable names are poor conventions for specific mathematical structures. Do: Use W' for Weierstrass curve over a ring, W for field…

## 52b79cbf8a3e1e5c57 — Avoid Numeric-Only Branch Names Numeric branch names can be confused with commit hashes in git workflows.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1203e6fb37a02757` Avoid Numeric-Only Branch Names Numeric branch names can be confused with commit hashes in git workflows. Do: Use descriptive branch names with non-numeric prefixes. Don't: Open o…

## b7869f5d5ada3cc9da — Avoid No-Op Pushes While a PR Is Already Queued When a PR is in the bors queue, pushing a no-op merge commit can cancel a healthy run and delay the whole batch.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `4e6c7ed8adf7277e` Avoid No-Op Pushes While a PR Is Already Queued When a PR is in the bors queue, pushing a no-op merge commit can cancel a healthy run and delay the whole batch. Do: push only afte…

## dba76253720d30967c — Avoid Introducing Unnecessary Explicit Type Variables When porting, do not introduce explicit type variables that weren't in mathlib3.

- Severity: `should`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `d0a4c3981b311959` Avoid Introducing Unnecessary Explicit Type Variables When porting, don't introduce explicit type variables that weren't in mathlib3. Do: Match mathlib4 output; avoid {α β : Type…

## 253ae23b88efb1207c — Avoid Heavy Tactics for Trivial Goals

- Severity: `should`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8f8ac68c79885c28` Avoid Heavy Tactics for Trivial Goals Reference (PR 10377, loefflerd):

## 355c0fe76e9f52f4b1 — Archive Files Should Reflect Current Best Practices Archive/ entries should demonstrate the best way to do things with *current* mathlib, not just historical solutions.

- Severity: `should`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `409a103b776f8614` Archive Files Should Reflect Current Best Practices Archive/ entries should demonstrate the best way to do things with *current* mathlib, not just historical solutions. Do: Replac…

## f45047fde3cf5a2dac — Apply PR labels only when they communicate actionable workflow state Use labels sparingly and only when they indicate a concrete status or next action.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: `5bc8edd77c97ca9c16`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `af3f31a8af4436c2` Apply PR labels only when they communicate actionable workflow state Use labels sparingly and only when they indicate a concrete status or next action. For example, use `WIP` only…

## 529e3d4918b07465fd — Appendix A: Systematic Bias Warning Reviewers are experienced formalizers — foundational taste issues (e.g., simple have usage) are not captured.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5b2ebe340b74d04e` Appendix A: Systematic Bias Warning Reviewers are experienced formalizers — foundational taste issues (e.g., simple have usage) are not captured. Rules skew toward advanced/specia…

## ae9011153f22c6942a — After Failed Bors Runs, Explicitly Reset PR State Before Re-Queue When a queue run fails and the patch is rebased or renamed, reviewers expect an explicit “fixed + rebased” state reset before re-queueing.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d146aab0d9cd0da8` After Failed Bors Runs, Explicitly Reset PR State Before Re-Queue When a queue run fails and the patch is rebased or renamed, reviewers expect an explicit “fixed + rebased” state…

## 3a847a65fd796171f2 — Additive Counterparts Need Their Own #align When a change introduces additive counterparts, align each counterpart explicitly.

- Severity: `should`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0a7d87ed3e5c97ae` Additive Counterparts Need Their Own #align When a change introduces additive counterparts, align each counterpart explicitly. Do: Add explicit #align entries for additive and mul…

## 2c56fac964961a6781 — #align Placement: Immediately After the Declaration Place each #align right after the corresponding declaration, not in a distant block.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `f89cadbc2663cef9` #align Placement: Immediately After the Declaration Place each #align right after the corresponding declaration, not in a distant block.

## a31612d3f73536eddd — #align Duplication Check Should Stay in CI The #align duplication check should not be removed entirely — it catches mistakes such as blindly copying align statements or accidental find-and-replace that touches the LHS of an align.

- Severity: `should`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `e84ceaa3c7b88017` #align Duplication Check Should Stay in CI The #align duplication check should not be removed entirely — it catches mistakes such as blindly copying align statements or accidental…

## c2f4b62447fad29a08 — #align ...ₓ Needs a Short Reason Comment If an ₓ alignment marker is unavoidable, add a short inline reason (reordered implicits, mismatching universes, etc.).

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: `8cfcf546889e655c36`
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `31f54762c862df3d` #align ...ₓ Needs a Short Reason Comment If an ₓ alignment marker is unavoidable, add a short inline reason (reordered implicits, mismatching universes, etc.). Do: Leave a concise…

## 2018d9fdff4bc7cd73 — "When in Doubt, Create a New File" Heuristic for file organization: when declarations are too general for their current location, create a new file.

- Severity: `should`
- Scope: `statement`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2ec7101e47d36755` "When in Doubt, Create a New File" Heuristic for file organization: when declarations are too general for their current location, create a new file. Reference (PR 10419, jcommelin…

## b47245818865c456cc — Variable Scoping Inside Sections Can Be Subtle When a variable is updated inside a section, it doesn't affect the outer variable binding.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `29c1e1587aaaec8c` Variable Scoping Inside Sections Can Be Subtle When a variable is updated inside a section, it doesn't affect the outer variable binding. Do: Be careful about variable scoping whe…

## b459f9337599fba597 — Use pp.all for Debugging and Record the Result Deep elaboration mismatches are easier to diagnose with fully explicit pretty-printing.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `a7afdc9a09d57d2f` Use pp.all for Debugging and Record the Result Deep elaboration mismatches are easier to diagnose with fully explicit pretty-printing. Do: Temporarily enable set_option pp.all tru…

## 0d2e4eb4c4b0524803 — Use assert_not_exists as Import Regression Guard When a chore PR removes an import dependency (e.g., ensuring Ring/Defs doesn't depend on Group/Basic), add an assert_not_exists declaration as a regression guard.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `619a39cafcbabcc7` Use assert_not_exists as Import Regression Guard When a chore PR removes an import dependency (e.g., ensuring Ring/Defs doesn't depend on Group/Basic), add an assert_not_exists de…

## 74870001226c202c2c — To_additive Cannot Handle Semiring-Related Transformations to_additive does not handle CommSemiring.toCommMonoid → AddCommMonoid or similar Semiring-classified structures.

- Severity: `may`
- Scope: `tactic`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `8bf51477a369e085` to_additive Cannot Handle Semiring-Related Transformations to_additive does not handle CommSemiring.toCommMonoid → AddCommMonoid or similar Semiring-classified structures. Do: Wri…

## cea5d55b4f233641fa — Split Prerequisites into Preliminary PRs and Declare Dependencies When a main theorem PR needs preparatory lemmas or definitions, separate them.

- Severity: `may`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `465953f74d757f5d` Split Prerequisites into Preliminary PRs and Declare Dependencies When a main theorem PR needs preparatory lemmas or definitions, separate them. Do: Open prerequisite PRs first an…

## 1ab6f90216efccae80 — Split Foundational Prerequisites from Feature Payload Large foundational PRs review faster when low-level prerequisites land first and feature files follow separately.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cdb65abfcc524782` Split Foundational Prerequisites from Feature Payload Large foundational PRs review faster when low-level prerequisites land first and feature files follow separately. Do: split p…

## 2273a689218847bec9 — Scope optional-scope is the module or directory name.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `4ecaaeaae05f5734` Scope optional-scope is the module or directory name. Omit Mathlib/ prefix. Good scopes: Data/Nat/Basic, Algebra/Group/Defs, Topology/Constructions

## b815ab2d8c85c43fad — Rebase or Merge Master to Shrink Artificial Diffs Before Final Review Cherry-picks and stale branches can inflate diffs with already-merged changes.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `72e51d64a1a8dc4d` Rebase or Merge Master to Shrink Artificial Diffs Before Final Review Cherry-picks and stale branches can inflate diffs with already-merged changes. Do: Rebase or merge origin/mas…

## 4efb998cb5ac152a4e — Re-Run Mechanical Scripts After Rebasing Onto master Script-generated cleanup PRs can go stale quickly after upstream changes.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2a88ec27532439a3` Re-Run Mechanical Scripts After Rebasing Onto master Script-generated cleanup PRs can go stale quickly after upstream changes. Do: merge/rebase onto latest master, rerun the mecha…

## 404713c65628a122cc — Re-Benchmark Performance Patches When Lean Core Updates When a performance-related patch may depend on Lean core internals, bench the patch again after bumping Lean to a new version.

- Severity: `may`
- Scope: `rewrite`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `64cb7ad14909a193` Re-Benchmark Performance Patches When Lean Core Updates When a performance-related patch may depend on Lean core internals, bench the patch again after bumping Lean to a new versi…

## 1c679c60a391b35c91 — Parser and Metadata Migrations Need Targeted Regression Tests Small parser or metadata cleanups can have non-obvious tooling fallout.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `2bb01bc2f473eb77` Parser and Metadata Migrations Need Targeted Regression Tests Small parser or metadata cleanups can have non-obvious tooling fallout. Do: Add focused tests for parser fixes and me…

## 8c893ef7ff459fb7ae — Open Port PRs from the start_port.sh Link Port bootstrap tooling emits the canonical PR creation link and metadata context.

- Severity: `may`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cc4882b291322100` Open Port PRs from the start_port.sh Link Port bootstrap tooling emits the canonical PR creation link and metadata context. Do: Use the PR link printed by start_port.sh when openi…

## b4d741ca1dc48eb634 — Non-Commutative Generalizations Need Separate PRs with Zulip Discussion When a PR proposes to remove commutativity assumptions (e.g., generalizing from CommRing to Ring), this is a significant API change that requires careful review.

- Severity: `may`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `172e5c9c5a1aa465` Non-Commutative Generalizations Need Separate PRs with Zulip Discussion When a PR proposes to remove commutativity assumptions (e.g., generalizing from CommRing to Ring), this is…

## 4eb01291a44898405e — Mathport Output May Need Header/SHA Updates Mathport output may miss header comments, SHA, and import changes.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `363845bc46fa596c` Mathport Output May Need Header/SHA Updates Mathport output may miss header comments, SHA, and import changes. Do: Check that the file header matches other Mathlib4 files; add mis…

## 47caa18a8d3a948c58 — Maintainer merge Is Final-Review Intent, Not Immediate Queue Lock maintainer merge indicates maintainer intent to perform the final merge step; it does not mean no more review edits are allowed on the PR.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b2bd50b3311de4fc` maintainer merge Is Final-Review Intent, Not Immediate Queue Lock maintainer merge indicates maintainer intent to perform the final merge step; it does not mean no more review edi…

## 4a4fb8e85b8c941f70 — Heavy Optional Dependencies: Opt-In Do not make heavy dependencies download-and-build by default.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `3bd53d7a9fd23e38` Heavy Optional Dependencies: Opt-In Do not make heavy dependencies download-and-build by default. Make them opt-in.

## 8ce7d46d1e68855b98 — Force Explicit to_additive Targets on Name Collisions Automatic additive-name inference can point at unrelated declarations.

- Severity: `may`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `34977bd3f4d515da` Force Explicit to_additive Targets on Name Collisions Automatic additive-name inference can point at unrelated declarations. Do: Provide an explicit additive target when automatic…

## 10fc03a14e5ee1b5fe — Do not run bare `lake update` Do not run `lake update` without the intended package arguments.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `aa6373a3ff79ab7f` Do not run bare `lake update` Do not run `lake update` without the intended package arguments. A bare `lake update` can update dependencies broadly and cause unrelated breakage. o…

## 9f6b1fd27e67663b40 — DRY Across Coordinate Files When Introducing Shorthand Notations When introducing a shorthand for a complex expression, use it consistently across dblX, dblY, etc.

- Severity: `may`
- Scope: `notation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `5f4da5103582e510` DRY Across Coordinate Files When Introducing Shorthand Notations When introducing a shorthand for a complex expression, use it consistently across dblX, dblY, etc. Do: Use shortha…

## 7ff1ca7aa7fdde6ea1 — Continuity Attributes May Be Needed in Lean 4 Where Lean 3 Didn't Need Them Lean 4 aesop may need explicit [ continuity] attributes where Lean 3 elaborated differently.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3f9abf4e01a7327c` Continuity Attributes May Be Needed in Lean 4 Where Lean 3 Didn't Need Them Lean 4 aesop may need explicit [ continuity] attributes where Lean 3 elaborated differently. Do: Add […

## 44894265ea88da7933 — Clean Lake Cache Before Fetching on Persistent CI Runners Persistent runner disks can retain stale cache state across jobs.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0c17a50777fc9348` Clean Lake Cache Before Fetching on Persistent CI Runners Persistent runner disks can retain stale cache state across jobs. Do: Run lake exe cache clean before lake exe cache get…

## 4f7eaecd7147c3724b — Bounded ∃ Quantifier Elaboration Differs in Lean 4 Lean 3 ∃ x ∈ s, p x elaborates differently than Lean 4 ∃ x ∈ s, p x.

- Severity: `may`
- Scope: `definition`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `cae7671c917db9a5` Bounded ∃ Quantifier Elaboration Differs in Lean 4 Lean 3 ∃ x ∈ s, p x elaborates differently than Lean 4 ∃ x ∈ s, p x. Lean 3: elaboration produces a binder over x ∈ s directly L…

## a63e37ae905b481eaf — After Edited/Deleted Status Comments, Post an Explicit Readiness Reset When review-state comments are edited or deleted (especially after notification emails were already sent), reviewers can get conflicting readiness signals.

- Severity: `may`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `551db71456947fbf` After Edited/Deleted Status Comments, Post an Explicit Readiness Reset When review-state comments are edited or deleted (especially after notification emails were already sent), r…

## c09e0c1142f9780903 — Aesop_cat Automation as PR Deliverable When asked whether aesop_cat can handle proofs, adding or improving aesop_cat rules is an acceptable PR deliverable.

- Severity: `may`
- Scope: `proof`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `00d8f54fb1c69842` aesop_cat Automation as PR Deliverable When asked whether aesop_cat can handle proofs, adding or improving aesop_cat rules is an acceptable PR deliverable. Reference (PRs 9629, 96…

