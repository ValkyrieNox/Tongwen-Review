# Angle 02 Rulebook — Module Structure And Imports

Frozen output from `l2_consolidator_v2`.

## e9b847c5b411f0d5d1 — New Modules Must Register in Mathlib.lean When adding a new module, add its import to Mathlib.lean in the root directory.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 5
- Conflicts: none
- Rationale: Merged 5 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0ad79ffd5d1abd5d` New Modules Must Register in Mathlib.lean When adding a new module, add its import to Mathlib.lean in the root directory. Missing registration blocks the build. Do: Regenerate Mat…
  - `efaf70e2df920ab4` Module Path Moves Must Update All Import Surfaces Do: Rewrite downstream imports and update Mathlib.lean, Mathlib/Tactic.lean, and Mathlib/Mathport/Syntax.lean when moving tactic…
  - `8e9d70b1ae9eacf9` Register New Modules in the Correct Root Aggregator Do: Add new Mathlib/* modules to Mathlib.lean, Archive/* modules to Archive.lean, and Counterexamples/* modules to Counterexamp…
- Negative examples:
  - `33db16e90b8be558` Register New Tactic Modules in Both Aggregators Do: Add each new Mathlib/Tactic/* module to both Mathlib.lean and Mathlib/Tactic.lean. Don't: Register a new tactic module in only…
  - `dff03c098b02b2b9` Use LC_ALL=C Ordering for Mathlib.lean Regenerate Mathlib.lean imports with ASCII ordering. Do: Run import-list regeneration with LC_ALL=C sort. Don't: Hand-sort with locale-depen…

## b70b2ba164daecfaaf — Minimize imports and keep dependency direction clean Import the smallest set of modules needed for the file, and avoid adding heavy or transitive-only imports to foundational files.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `7740219e990ec94e` Ensure new modules are compiled and indexed After adding new files, make sure they are reachable from the project’s import structure so CI and users actually compile them. In Math…
  - `7f36665a980bac4e` Minimize Import Fan-Out When Relocating Lemmas Moving declarations to earlier/foundational files is good only if dependency boundaries remain clean. Do: if relocation introduces a…
- Negative examples:
  - `b80af2d34b9c9f7e` Minimize imports and keep dependency direction clean Import the smallest set of modules needed for the file, and avoid adding heavy or transitive-only imports to foundational file…
  - `fc6c16939288fba7` Avoid explicit `Init` imports unless genuinely needed Do not add explicit `Init.*` imports for things Lean already provides by default. Import a specific `Init` module only when i…

## fe71176cc7eb197494 — Inline and surrounded by backticks (e.g., m!"{foo} must have type {bar}"), or on their own line and indented (via e.g.

- Severity: `must`
- Scope: `formatting`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `a95419620c1dc4f6` inline and surrounded by backticks (e.g., m!"{foo} must have type {bar}"), or on their own line and indented (via e.g. indentD)
  - `05f9df875c5c938c` Use <| (not $) for piping: foo a |>.bar b
  - `04d76e6a5d744c31` Module keyword on its own line after header

## 7f178bd65fd81fc10b — Forward-Port Imports Must Match Live Source Baseline Forward ports should not keep imports that do not exist in the active mathlib3 or fresh mathport baseline.

- Severity: `must`
- Scope: `rewrite`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `7ea96f0f589986f3` Verify Mathlib.lean Registration Before Merge Large forward-port PRs often touch multiple files, so missed registrations are easy to miss in review. Do: Re-run registration genera…
  - `2c7aa7ca20f0bb07` Preserve Source Import Order During Forward Ports Import order can affect elaboration and should remain source-aligned during semantic forward ports. Do: Keep import order aligned…
- Negative examples:
  - `f8f64b74333702b9` Forward-Port Imports Must Match Live Source Baseline Forward ports should not keep imports that do not exist in the active mathlib3 or fresh mathport baseline. Do: Re-run mathport…

## b68c563e82dd817f8d — Copyright Headers (CRITICAL) Every .lean file must start with a copyright header: Key points: Goes at the very top (first line) No blank line between copyright and imports Authors line has no period at the end Use Authors: even for single…

- Severity: `must`
- Scope: `general`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_style, mathlib_taste.
- Positive examples:
  - `33c1c734526bc82e` Copyright Headers (CRITICAL) Every .lean file must start with a copyright header: Key points: Goes at the very top (first line) No blank line between copyright and imports Authors…
  - `df1a6c2d447edb33` Authors: (not Author:), no period at end, comma-space separated
  - `47f56fb57df0920b` Short Declarations Can go on single line:

## 8ce6f8871acd890d72 — Prelude Is Reserved for Init-Mirror Ports Keep normal mathlib files on explicit imports.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `3fae1a777c60efac` prelude Is Reserved for Init-Mirror Ports Keep normal mathlib files on explicit imports. Use prelude only in files that intentionally mirror Lean Init modules. Do: Use explicit im…
  - `78632d7980d71dd8` Keep Mathlib.Mathport.Syntax as a Compatibility Entrypoint Implementation files should import concrete Lean and mathlib modules directly. Do: Define syntax in owning tactic files…

## 58746a13e0f609deec — Use `assert_not_exists` to protect lightweight files In foundational files where heavy dependencies must not appear, add `assert_not_exists` checks using the most specific forbidden name that captures the architectural constraint.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `72a1a59a2d21e28b` Use `assert_not_exists` to protect lightweight files In foundational files where heavy dependencies must not appear, add `assert_not_exists` checks using the most specific forbidd…

## 8e32a42aa58082c8c9 — Regenerate Aggregator Import Files with CI Ordering Aggregator import files must be generated by the same pipeline used in CI.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `d4758be373b12bdb` Regenerate Aggregator Import Files with CI Ordering Aggregator import files must be generated by the same pipeline used in CI. Do: Regenerate files such as Mathlib.lean, MathlibEx…

## 2fb5aafcc1c9581cb1 — Re-Audit Temporary Forward-Port Imports After Dependency Ports Land Temporary imports added to unblock a port should be removed once prerequisite ports are merged.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `de2f46b0f55147ce` Re-Audit Temporary Forward-Port Imports After Dependency Ports Land Temporary imports added to unblock a port should be removed once prerequisite ports are merged. Do: Re-test wit…

## 5973279b9ff7990c49 — Profiling for performance When contributing to mathlib, authors should be aware of the performance impacts of their contributions.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `4db3143f843d001b` Profiling for performance When contributing to mathlib, authors should be aware of the performance impacts of their contributions. The Lean FRO maintains benchmarking infrastructu…

## 31efd68811ea24b6b6 — Keep variable and section scopes minimal Declare only the variables and instances actually needed, and close sections as soon as their assumptions are no longer required.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `d566aad1966c3492` Keep variable and section scopes minimal Declare only the variables and instances actually needed, and close sections as soon as their assumptions are no longer required. Avoid ca…

## 5b1a4c9ffdef623f59 — Keep Import-Coverage CI as a Required Merge Check Keep the import-coverage job in required merge statuses so missing aggregator registrations block merge.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `f4e6ddc0bdce9c44` Keep Import-Coverage CI as a Required Merge Check Do: Keep the import-coverage job in required merge statuses so missing aggregator registrations block merge. Don't: Allow merge q…

## 1909041784c907d261 — Avoid import-time computation and side effects Importing a module should not perform expensive computation or fragile initialization.

- Severity: `must`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `87efda07bfa3cb06` Avoid import-time computation and side effects Importing a module should not perform expensive computation or fragile initialization. Keep generated or cached artifacts out of the…

## 3fdecced2d8f82fd2c — Keep declarations in the appropriate namespace Define declarations in the namespace of the main structure or concept they concern.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `bf4b261049a71b4a` Keep declarations in the appropriate namespace Define declarations in the namespace of the main structure or concept they concern. Use `_root_` only for genuinely root-level decla…
  - `a26a7fe5e576bfd4` Put declarations in the file and module where users will look for them Place broadly useful lemmas in the namespace and file of the concept they belong to, not in a problem-specif…
  - `06db085e5465b41d` Keep new declarations out of `_root_` Place new definitions, lemmas, and instances in the namespace of the main mathematical object or theory, not in `_root_`, unless they are tru…

## 867eaaacdccc3a2cda — Header and imports The file header should contain copyright information, a list of all the authors who have made significant contributions to the file, and a description of the contents.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 4
- Conflicts: none
- Rationale: Merged 4 provenance atoms across 3 source familyies: mathlib_conventions, mathlib_official_style, mathlib_taste.
- Positive examples:
  - `4f61967031ee2423` Header and imports The file header should contain copyright information, a list of all the authors who have made significant contributions to the file, and a description of the co…
  - `83c523da83d8545b` Keep author and copyright metadata minimal, standard, and accurate Use the project’s standard header format for new files. Only add authors for substantial file-level contribution…
  - `3930b6b1c2d584ee` Copyright Attribution: Use Real Author Name In copyright headers, use the actual author's name, not a generic pseudonym or another contributor's name. Do: Copyright (c) 2023 Jz Pa…

## 70700d49d58f7a0d3b — Use section headers and comments to reflect real structure In long files, organize material with meaningful comment headers and section names that match the mathematical grouping.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `682c704cff1ca57f` Use section headers and comments to reflect real structure In long files, organize material with meaningful comment headers and section names that match the mathematical grouping.…
  - `5486a8efc2f1f936` Name sections after the assumptions they introduce Give sections meaningful names reflecting the extra assumptions in scope, such as `section CommRing`, rather than vague topic la…
  - `c916691f8bc12e34` Comments | Delimiter | Use | |----------|-----| | /-! -/ | Module section headers (auto-generated docs) | | /- -/ | Technical comments, TODOs, proof notes | | -- | Short inline co…

## 8e501137b26697746d — Use `public import` or `export` only for intentional re-exports Prefer ordinary `import` unless downstream users should automatically receive the imported module through the current file.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `f20207a456cd1404` Use `public import` or `export` only for intentional re-exports Prefer ordinary `import` unless downstream users should automatically receive the imported module through the curre…
  - `a39dfb3c6cc71700` Use `public import` only for intentional re-exports Default to ordinary `import`. Use `public import` only when downstream users should receive that API by importing the current f…
  - `5bbe50eed3dfaddb` Public imports first, skip a line, then other imports

## 761aee32ef47b07d13 — Precise Imports Only Use precise, specific imports.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c24d4790c1bd6a1c` Header and Imports
- Negative examples:
  - `7c0b61f16788fdbd` Precise Imports Only Use precise, specific imports. Avoid umbrella imports like import Std or import Mathlib.
  - `7d11c6e4625eb409` Keep Heavy Imports in the Narrowest Owning File Do: Move specialized imports to the specific leaf file that uses them. Don't: Keep broad upstream imports that pull heavy dependenc…

## bcf5e1970d0bbb98fe — Keep module structure coherent and well-scoped A file should read as a coherent Lean module, not an ad hoc script with repeated top-level namespace hopping.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `d30e505d1dd88431` Keep module structure coherent and well-scoped A file should read as a coherent Lean module, not an ad hoc script with repeated top-level namespace hopping. Ensure `namespace` and…
  - `3a11990520a49656` Keep files focused and place declarations in the right module Each file should have a coherent mathematical theme. Put declarations in the file whose topic and dependency level be…
  - `e6c14de5a4383da1` Separate declarations cleanly and use headings for major structure Leave a blank line between top-level declarations. In larger files, organize major parts with section headings s…

## 3cf144e2f5386d0c0a — A squeezed simp call refers to many lemmas by name, meaning that it will break when one such lemma gets renamed.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 3
- Conflicts: none
- Rationale: Merged 3 provenance atoms across 2 source familyies: mathlib_official_style, mathlib_taste.
- Positive examples:
  - `c64ce482057e9f42` A squeezed simp call refers to many lemmas by name, meaning that it will break when one such lemma gets renamed. Lemma renamings happen often enough for this to matter on a mainte…
  - `667e91123c5a92ba` A squeezed simp call might be several lines longer than the corresponding unsqueezed one, and therefore drown the useful information of what key lemmas were added to the unsqueeze…
  - `d589fed3fb4fc756` Renamed lemmas break squeezed calls

## d596ee67cad062e0be — Register new or renamed files with project tooling When adding, removing, renaming, or splitting files, update generated umbrella imports and build registration using the project tooling, for example `lake exe mk_all`, rather than manual e…

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `e1e7afa70fae4676` Register new or renamed files with project tooling When adding, removing, renaming, or splitting files, update generated umbrella imports and build registration using the project…
  - `be4f1abe20294678` For New Modules, Run #minimize_imports and Regenerate Aggregator Files New-file onboarding should use repository tooling rather than manual import guessing. Do: run #minimize_impo…

## cb22f6de8995cc0f39 — Order imports consistently Sort imports alphabetically when possible, but preserve any semantically necessary order for syntax, notation, attributes, or instances.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `4e0ff870aa129a86` Order imports consistently Sort imports alphabetically when possible, but preserve any semantically necessary order for syntax, notation, attributes, or instances. Keep `public im…
  - `decd5b58c2796b00` Alphabetical Order Keep imports alphabetically ordered within a file. Non-alphabetical imports require strong justification.

## 873b866a7409d43648 — Keep root and widely imported modules conservative Do not add broad imports to `Mathlib.Init` or other root files without strong justification.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_taste.
- Positive examples:
  - `c89f0ec0cb0031bc` Import Init Before Stdlib When both Init modules and standard library modules are needed, import Init modules first. Reference (PR 9559): "Init modules now imported before standar…
- Negative examples:
  - `cc75ff5d4c4cd859` Keep root and widely imported modules conservative Do not add broad imports to `Mathlib.Init` or other root files without strong justification. Changes there affect the whole libr…

## 94680930219a4fd6b3 — Keep `Defs` files lightweight In `Defs` files, include only core definitions, essential instances, and very basic `rfl`-style lemmas.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `5bb6199576f32761` Keep `Defs` files lightweight In `Defs` files, include only core definitions, essential instances, and very basic `rfl`-style lemmas. Move theorem-heavy API and advanced results t…
  - `e767fa7aa5786d8b` Split modules by dependency weight Separate lightweight definitions and core instances from proof-heavy, tactic-heavy, or specialized developments. Use stable splits such as `X.De…

## 277b39c9a86d55ca13 — Import the module that provides the needed API, but keep dependencies minimal If a theorem or instance exists but is unavailable, add the appropriate import rather than duplicating the result locally.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `812099a2662b81b1` Import the module that provides the needed API, but keep dependencies minimal If a theorem or instance exists but is unavailable, add the appropriate import rather than duplicatin…
  - `c4069b456be98b30` Reuse existing theorems, definitions, constructors, and instances If Mathlib already has the needed result or object, use it rather than reproving it or rebuilding it locally. Pre…

## ec62ae6d150e754d9e — File Names Rule: Use UpperCamelCase.lean for all files Exception: Very rare cases like lp.lean for ℓ^p spaces (not typical)

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 2 source familyies: mathlib_conventions, mathlib_style.
- Positive examples:
  - `acb6abcb191b0e49` File Names Rule: Use UpperCamelCase.lean for all files Exception: Very rare cases like lp.lean for ℓ^p spaces (not typical)
  - `eba56aaddae3d188` Keep file names, module paths, and directories conventional Use descriptive `UpperCamelCase` file names and place files in the directory hierarchy matching their mathematical doma…

## 852ba52c4c9939dd82 — Alphabetical within each block

- Severity: `should`
- Scope: `module`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `231642624f4dbff6` Alphabetical within each block
  - `21165426772919fc` Tactic Imports at the End When imports are sorted, tactic-related imports come after non-tactic imports within their alphabetical position.

## dba8fa0674ed63d1d3 — (a : Option α) over Some a

- Severity: `should`
- Scope: `general`
- Provenance atoms: 2
- Conflicts: none
- Rationale: Merged 2 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `893da639309dd79f` (a : Option α) over Some a
  - `d8f48d635db5a97c` s.Nonempty over ∃ x, x ∈ s

## f6e4a2164c8def1aa4 — Verify All Imports Are Necessary Reviewers check whether all imports in a port are actually used.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `b179e8d74e431c2b` Verify All Imports Are Necessary Reviewers check whether all imports in a port are actually used. Do: Remove unnecessary imports from port PRs Don't: Add imports without verifying…

## 13939d8975218ec304 — Use import-minimization tools during development Use tools such as `#min_imports`, `#minimize_imports`, or `lake exe shake` to check that the import list is minimal.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `0ad788ece3c44435` Use import-minimization tools during development Use tools such as `#min_imports`, `#minimize_imports`, or `lake exe shake` to check that the import list is minimal. Keep the fina…

## 0d61f1bcf75404dee9 — Use existing constructors and builders instead of assembling structures by hand When Mathlib provides a constructor or helper, use it rather than filling fields manually.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `e64cb6d7c1b75f9c` Use existing constructors and builders instead of assembling structures by hand When Mathlib provides a constructor or helper, use it rather than filling fields manually. Examples…

## 2a9a93516f2ba7a420 — Use environment extensions for persistent tooling state For registries, caches, “already processed” markers, or other persistent metaprogramming state, use environment extensions rather than ad hoc global state.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `792e258af29edd6b` Use environment extensions for persistent tooling state For registries, caches, “already processed” markers, or other persistent metaprogramming state, use environment extensions…

## 5094b7a11bf1b53ccb — Use `protected` for method-like lemmas when it avoids collisions Mark lemmas `protected` when they are naturally part of a structure’s API and should be accessed as `X.lemma`, especially to avoid clashes with generic names.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `997308a3f65f45f1` Use `protected` for method-like lemmas when it avoids collisions Mark lemmas `protected` when they are naturally part of a structure’s API and should be accessed as `X.lemma`, esp…

## c24c9cdf5e6db68dc7 — Use Shared Basic Modules to Fix Counterintuitive Import Direction When review reveals that a specialized file imports a more advanced file, extract shared prerequisites into a Basic layer consumed by both.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `ab26e3a82cca4700` Use Shared Basic Modules to Fix Counterintuitive Import Direction When review reveals that a specialized file imports a more advanced file, extract shared prerequisites into a Bas…

## d67e9f2e8c3172cd0c — Use Blank Lines Between Logical Import Groups When multiple import groups exist in a file, separate them with blank lines to improve readability and signal logical structure.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `07d3c3c465f0ae89` Use Blank Lines Between Logical Import Groups When multiple import groups exist in a file, separate them with blank lines to improve readability and signal logical structure. Do:…

## e7be6a19b11aedb65f — Squeezed calls are longer and drown useful info

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `19127314eb6a06be` Squeezed calls are longer and drown useful info

## 33267ec07fc272cddc — Split large or mixed-purpose files along conceptual boundaries If a file becomes large or mixes foundational material with heavier theory, split it into smaller modules along conceptual and dependency boundaries.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `7daf848bf46aaafd` Split large or mixed-purpose files along conceptual boundaries If a file becomes large or mixes foundational material with heavier theory, split it into smaller modules along conc…

## 8158742e380943eed1 — Run #find_home and Import Exploration in Scratch Files Exploratory import discovery often needs broad imports, but production files should stay lean.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `c06d31c379dcdebb` Run #find_home and Import Exploration in Scratch Files Exploratory import discovery often needs broad imports, but production files should stay lean. Do: run #find_home and simila…

## 04b99591eec8a5de87 — Restrict `meta` to the smallest necessary scope Do not mark an entire file or large section as `meta` if only a few declarations need it.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `c3eca124294c5bed` Restrict `meta` to the smallest necessary scope Do not mark an entire file or large section as `meta` if only a few declarations need it. Scope `meta` as narrowly as possible, esp…

## 7a9a66bcc1557d07ca — Refactor shared material to avoid bad dependency edges If placement would create an import cycle or require an earlier file to import a later one, split out the common low-level material into a separate earlier file.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `19cdc07b5f49b07b` Refactor shared material to avoid bad dependency edges If placement would create an import cycle or require an earlier file to import a later one, split out the common low-level m…

## a54568a2990f459627 — Quantify Incremental Import Cost in Review Import discussions should state the concrete dependency delta, not only that an import compiles.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `14292a87eec77df5` Quantify Incremental Import Cost in Review Import discussions should state the concrete dependency delta, not only that an import compiles. Do: Report exactly which additional mod…

## b8428fa882b81a4733 — Prioritize Non-Foundational Import Removal in Refactoring When removing imports from a module (especially as part of a refactoring PR), prioritize removing non-foundational imports (like Algebra.Order) before foundational ones (like Algebr…

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0d9d21d63d01e8af` Prioritize Non-Foundational Import Removal in Refactoring When removing imports from a module (especially as part of a refactoring PR), prioritize removing non-foundational import…

## 68ea3e9baeb92028d2 — Prefer specific imports over umbrella imports Inside Mathlib, import the module that actually provides the declarations you need rather than broad entrypoints like `Mathlib`, `Std`, or `Batteries`, except in intentional umbrella files.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `6d5c354365828fd0` Prefer specific imports over umbrella imports Inside Mathlib, import the module that actually provides the declarations you need rather than broad entrypoints like `Mathlib`, `Std…

## df339783372cbd6c93 — Prefer Source Headers Over Filename Heuristics in Port Tooling Port-tracking automation should use declared module metadata, not guessed path transforms.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `b51e76469f8e2a1d` Prefer Source Headers Over Filename Heuristics in Port Tooling Port-tracking automation should use declared module metadata, not guessed path transforms. Do: Parse module identity…

## c322861e291a23c665 — Prefer Canonical Module Family Names Use established module family names such as Basic and Limits for new infrastructure files in an existing hierarchy.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `c15fb3c5e19e3b42` Prefer Canonical Module Family Names Do: Use established module family names such as Basic and Limits for new infrastructure files in an existing hierarchy. Don't: Introduce one-o…

## c7b1093399dc38cb00 — Place tactic and metaprogramming code in the proper hierarchy Put user-facing tactics under `Mathlib/Tactic` and keep metaprogramming utilities separate from mathematical theory.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `64707416ce039148` Place tactic and metaprogramming code in the proper hierarchy Put user-facing tactics under `Mathlib/Tactic` and keep metaprogramming utilities separate from mathematical theory.…

## 9238500ac6ccb9294e — Performance Comment !bench on a PR to trigger benchmarking.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `1c4b0396da6a4fb7` Performance Comment !bench on a PR to trigger benchmarking. Authors should benchmark significant changes: new classes, instances, simp lemmas, imports, or definitions.

## b55f371ba8ae8e5675 — Order declarations from foundational to derived Introduce basic definitions and supporting lemmas before higher-level constructions and main theorems that depend on them.

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `f9d253f7e3a76b81` Order declarations from foundational to derived Introduce basic definitions and supporting lemmas before higher-level constructions and main theorems that depend on them. Keep the…

## 4faa91bc1529344367 — No space before (, no space after opening (

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `aaa4230cb5bb47cd` No space before (, no space after opening (

## bb64b8c9c85c05afcc — No Redundant Imports Remove imports that are transitively included by other imports already present in the same file.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `598400d7b5ccd26c` No Redundant Imports Remove imports that are transitively included by other imports already present in the same file.

## 7388de0445e804f73a — Library Style Guidelines In addition to the [naming conventions](naming.html), files in the Lean library generally adhere to the following guidelines and conventions.

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `703bcfd2ebe58a46` Library Style Guidelines In addition to the [naming conventions](naming.html), files in the Lean library generally adhere to the following guidelines and conventions. Having a uni…

## 831ae15fb8e8ccc227 — Keep tests lightweight and close to what they validate Use dedicated test files or Lake components with minimal imports and stable runtime.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `9b85f3af01ccae3a` Keep tests lightweight and close to what they validate Use dedicated test files or Lake components with minimal imports and stable runtime. Put regression tests near the relevant…

## ee49e9f81f3c237603 — Keep Port Tooling Root-Aware Keep port bootstrap and port-status scripts aware of Mathlib, Archive, and Counterexamples roots.

- Severity: `should`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `1fdac17baa3ecb12` Keep Port Tooling Root-Aware Do: Keep port bootstrap and port-status scripts aware of Mathlib, Archive, and Counterexamples roots. Don't: Hardcode tool filters that silently skip…

## 237e34bd2acb46ee42 — Keep PRs small, focused, and reviewable Each PR should have one coherent purpose.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Positive examples:
  - `aa8bd21e0f29036d` Keep PRs small, focused, and reviewable Each PR should have one coherent purpose. Separate mechanical refactors, file moves, import cleanup, and renames from substantive API or ma…

## 7c00abf56c97e3126f — Keep Mathlib.Util Independent from Mathlib.Tactic In Mathlib/Util/*, depend on Mathlib.Lean.* or Std.Tactic.* when tactic primitives are needed.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Negative examples:
  - `4907fbcd57a0f047` Keep Mathlib.Util Independent from Mathlib.Tactic Do: In Mathlib/Util/*, depend on Mathlib.Lean.* or Std.Tactic.* when tactic primitives are needed. Don't: Import Mathlib.Tactic.*…

## 313a1d76040348e3e0 — Expressions in error or trace messages Inside all printed messages (such as, in linters, custom elaborators or other metaprogrammes), names and interpolated data should either be

- Severity: `should`
- Scope: `naming`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `8ab40264e2ad980e` Expressions in error or trace messages Inside all printed messages (such as, in linters, custom elaborators or other metaprogrammes), names and interpolated data should either be

## bf30451879d31d467a — Empty lines inside declarations Empty lines inside declarations are discouraged and there is a linter that enforces that they are not present.

- Severity: `should`
- Scope: `documentation`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `1686028695dc1587` Empty lines inside declarations Empty lines inside declarations are discouraged and there is a linter that enforces that they are not present. This helps maintaining a uniform cod…

## f6cdef8b4490b03c78 — Communicate module deprecations explicitly If a module is removed or renamed, leave a deprecation mechanism in the old location telling users what to import instead.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_conventions.
- Negative examples:
  - `36814f7a810362de` Communicate module deprecations explicitly If a module is removed or renamed, leave a deprecation mechanism in the old location telling users what to import instead. Do not make d…

## b6e00cb61cf073813b — Comments Use module doc delimiters /-!

- Severity: `should`
- Scope: `formatting`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `f430334e9d82a827` Comments Use module doc delimiters /-! -/ to provide section headers and separators since these get incorporated into the auto-generated docs, and use /- -/ for more technical com…

## 08ffcb2d4645f966d6 — A change is not complete until obvious downstream call sites, docs, imports, and compatibility surfaces have been revisited.

- Severity: `should`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste_loop_abstract.
- Positive examples:
  - `6c4f13fbe3dddd20` A change is not complete until obvious downstream call sites, docs, imports, and compatibility surfaces have been revisited. Review Scope And Change Hygiene

## 46dee19b0bc0993dcc — The second style produces output like the following Not all of mathlib may comply with this rule yet; that is a bug (and PRs fixing this are welcome).

- Severity: `may`
- Scope: `general`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_official_style.
- Positive examples:
  - `a3eab2cf602108d0` The second style produces output like the following Not all of mathlib may comply with this rule yet; that is a bug (and PRs fixing this are welcome).

## 4c1ecb58a962cdb6fb — Mathport Import Blocks Are a Draft, Not Canon Treat mathport-generated import lists as a starting point only.

- Severity: `may`
- Scope: `module`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `25993532b35aa8ec` Mathport Import Blocks Are a Draft, Not Canon Treat mathport-generated import lists as a starting point only. Audit and adjust imports to match mathlib4's actual module graph.

## 3ea8b3419394dcadb4 — Deprecation 6 months: deprecated declarations can be deleted after 6 months.

- Severity: `may`
- Scope: `review_process`
- Provenance atoms: 1
- Conflicts: none
- Rationale: Merged 1 provenance atoms across 1 source family: mathlib_taste.
- Positive examples:
  - `0d8a19d0b6963c71` Deprecation 6 months: deprecated declarations can be deleted after 6 months. to_additive deprecations: tag both additive and multiplicative versions:

