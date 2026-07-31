# 15-Angle Spec

This file is the frozen classification contract for L1 and the downstream reviewer runtime.

## L1 Meta Exclusions

- Atoms classified as `_meta` are non-rule metadata and are excluded from L2.
- Current exclusion classes: pure resource links, example-only labels, and bare symbol lists that do not state a rule.

## Angle 01 — Naming And Identifiers

**Slug:** `naming_and_identifiers`

**Definition:** Choose declaration names, tokens, and identifier spellings that reveal theorem shape, domain, and discoverability.

**Typical Positives**

- Use `_iff` suffix for equivalence lemmas.
- Reserve the base name for the general statement and suffix the specialization.
- Include statement-facing tokens such as `encard` or `Nat.cast` in public names.

**Typical Negatives**

- Import ordering or module headers belong to Module Structure And Imports, not naming.
- Docstring wording belongs to Documentation And Exposition, not naming.

**Boundary Rules**

- If the rule is about visible lemma/type names, capitalization, or identifier tokens, keep it here.
- If the rule is about namespaces, notation declarations, or qualification strategy, move it to Notation And Namespace Surface.

## Angle 02 — Module Structure And Imports

**Slug:** `module_structure_and_imports`

**Definition:** Keep file-level layout predictable: headers, module boundaries, imports, and top-level structure should follow a stable house pattern.

**Typical Positives**

- Put the copyright header at the top of the file.
- Group `public import`s before ordinary `import`s and keep them alphabetical.
- Keep declarations flush-left and avoid indenting whole namespaces.

**Typical Negatives**

- Rules about theorem statement strength belong to Statement Shape And Generality.
- Rules about line wrapping or indentation style belong to Formatting And Readability.

**Boundary Rules**

- If the rule changes file skeleton, import placement, or module-level ordering, keep it here.
- If the rule only affects prose docs inside the file, move it to Documentation And Exposition.

## Angle 03 — Documentation And Exposition

**Slug:** `documentation_and_exposition`

**Definition:** Explain declarations and modules with accurate, synchronized, mathematically meaningful prose and cross-references.

**Typical Positives**

- Every new public definition should have a docstring before merge.
- Module docstrings should start with a `# Header` line.
- Docstrings should describe the actual definition, not a stale draft intent.

**Typical Negatives**

- Rules about line breaks and spacing belong to Formatting And Readability.
- Rules about PR workflow belong to Review Process And Compatibility.

**Boundary Rules**

- If the rule is about prose, references, or comments, keep it here.
- If the rule is about declaration names or theorem headers, move it to Naming or Statement Shape.

## Angle 04 — Statement Shape And Generality

**Slug:** `statement_shape_and_generality`

**Definition:** State results with the weakest honest assumptions and the most reusable theorem shape that downstream APIs can consume directly.

**Typical Positives**

- Remove unused assumptions and stronger-than-needed typeclasses.
- Prefer canonical normal forms in hypotheses and conclusions.
- Put hypotheses to the left of the colon when the proof starts by introducing them.

**Typical Negatives**

- Rules about proof tactics belong to Automation And Tactic Choice.
- Rules about canonical owner abstractions belong to Abstraction And API Ownership.

**Boundary Rules**

- If the rule changes theorem hypotheses, quantifier order, or conclusion form, keep it here.
- If the rule changes whether an object should be wrapped or owned by a canonical structure, move it to Abstraction or Constructive Design.
- Implicit/explicit parameter rules belong here when they change binder visibility, argument explicitness, or theorem signature shape, even if the examples are presented as style advice.

## Angle 05 — Abstraction And API Ownership

**Slug:** `abstraction_and_api_ownership`

**Definition:** Place declarations under the right owner abstraction and keep the public surface centered on the intrinsic mathematical object, not a local wrapper.

**Typical Positives**

- Start from the best existing owner abstraction in mathlib or the project.
- Keep the public API with one obvious entry point.
- Remove wrapper aliases that add no new mathematical content.

**Typical Negatives**

- Rules about recursive or constructive definition style belong to Definitions And Constructive Design.
- Rules about sibling lemmas and `toXxx` coverage belong to Bridges And API Completeness.

**Boundary Rules**

- If the rule asks who should own the declaration or what the public root object is, keep it here.
- If the rule asks how to connect adjacent abstractions after ownership is settled, move it to Bridges And API Completeness.

## Angle 06 — Bridges And API Completeness

**Slug:** `bridges_and_api_completeness`

**Definition:** Land the natural companion family around a result or abstraction: bridges, duals, variants, and adjacent specializations should be easy to recover.

**Typical Positives**

- Provide canonical `toXxx` bridges when a general source notion maps to a more specific owner.
- Add both `pow` and `zpow` variants when the pair is obviously needed.
- Treat missing bridge lemmas as API holes instead of optional cleanup.

**Typical Negatives**

- Rules about selecting the owner abstraction belong to Abstraction And API Ownership.
- Rules about naming individual declarations belong to Naming And Identifiers.

**Boundary Rules**

- If the rule is about coverage of adjacent declarations or conversion routes, keep it here.
- If the rule is about the core statement shape itself, move it to Statement Shape And Generality.

## Angle 07 — Definitions And Constructive Design

**Slug:** `definitions_and_constructive_design`

**Definition:** Define source mathematics faithfully and constructively, without hiding objects behind unnecessary packages, choices, or defeq tricks.

**Typical Positives**

- Avoid `Classical.choose`-based public canonical embeddings.
- Keep recursive source-defined objects visible in the public API.
- Use natural isomorphisms instead of non-definitional functor equalities.

**Typical Negatives**

- Rules about proof readability belong to Proof Structure And Helper Lemmas.
- Rules about instance naming belong to Instances And Typeclass Design.

**Boundary Rules**

- If the rule is about how an object is defined or represented, keep it here.
- If the rule is about which abstraction should own that object after it exists, move it to Abstraction And API Ownership.

## Angle 08 — Instances And Typeclass Design

**Slug:** `instances_and_typeclass_design`

**Definition:** Use the typeclass hierarchy and instance surface deliberately so inference is predictable, minimal, and reusable.

**Typical Positives**

- Prefer `deriving` over manual instance boilerplate when it suffices.
- Use `FunLike` over `CoeFun` in new typeclass design.
- Introduce local instances with `letI` or `haveI` instead of polluting theorem statements.

**Typical Negatives**

- Rules about instance names as identifiers belong to Naming And Identifiers.
- Rules about theorem assumptions belong to Statement Shape And Generality.

**Boundary Rules**

- If the rule is about classes, coercions, deriving, or inference paths, keep it here.
- If the rule is purely about the declaration name of an instance, move it to Naming And Identifiers.

## Angle 09 — Notation And Namespace Surface

**Slug:** `notation_and_namespace_surface`

**Definition:** Expose readable syntax through coherent namespaces, notation choices, and qualification strategy without creating a second local dialect.

**Typical Positives**

- Use the shortest unambiguous qualified name after opening the right namespace.
- Prefer established notation commands and document custom notation.
- Keep related declarations aligned in namespace placement and bridge naming.

**Typical Negatives**

- Rules about line wrapping or indentation belong to Formatting And Readability.
- Rules about declaration names and suffixes belong to Naming And Identifiers.

**Boundary Rules**

- If the rule changes how users spell or qualify a declaration at call sites, keep it here.
- If the rule changes the theorem statement or owner abstraction, move it elsewhere.

## Angle 10 — Proof Structure And Helper Lemmas

**Slug:** `proof_structure_and_helper_lemmas`

**Definition:** Make the proof shape reveal the mathematical idea: use helper lemmas, case splits, and explicit intermediate goals only when they improve clarity or reuse.

**Typical Positives**

- Factor repeated reasoning into helper lemmas.
- Use `suffices` to expose the key intermediate goal.
- Inline tiny one-use helpers instead of creating noise.

**Typical Negatives**

- Rules about `simp`/`rw` orientation belong to Rewriting And Normal Forms.
- Rules about tactic choice like `omega` or `ring` belong to Automation And Tactic Choice.

**Boundary Rules**

- If the rule is about the overall proof shape or helper-lemma extraction, keep it here.
- If the rule is only about one tactic or one rewrite tool, move it to Rewriting or Automation.

## Angle 11 — Rewriting And Normal Forms

**Slug:** `rewriting_and_normal_forms`

**Definition:** Push expressions into canonical shapes with stable rewrites and simplification lemmas, rather than relying on broad unfolding or brittle coercion tricks.

**Typical Positives**

- Prefer targeted rewriting and canonical normal forms.
- Use rewriting lemmas instead of broad `unfold`.
- Orient `simp` rules toward terminal canonical simplifications.

**Typical Negatives**

- Rules about which tactic to pick first belong to Automation And Tactic Choice.
- Rules about proof readability or helper lemmas belong to Proof Structure And Helper Lemmas.

**Boundary Rules**

- If the rule is about `rw`, `simp`, `dsimp`, `change`, `convert`, or rewrite orientation, keep it here.
- If the rule is about the bigger proof script structure, move it to Proof Structure.

## Angle 12 — Automation And Tactic Choice

**Slug:** `automation_and_tactic_choice`

**Definition:** Use the simplest tactic or domain automation that matches the mathematics, and fix missing API before stacking more automation.

**Typical Positives**

- Reach for `omega`, `linarith`, `ring`, or `norm_num` when they are the direct fit.
- Use `exact?`, `apply?`, and `rw?` to search for existing lemmas before reproving facts.
- Add focused regression tests when changing tactics or elaboration behavior.

**Typical Negatives**

- Rules about theorem statement strength belong to Statement Shape And Generality.
- Rules about rewrite orientation belong to Rewriting And Normal Forms.

**Boundary Rules**

- If the rule is about tactic selection or automation boundaries, keep it here.
- If the rule is about search tooling outside Lean code, move it to Tooling, Search, And Diagnostics.

## Angle 13 — Formatting And Readability

**Slug:** `formatting_and_readability`

**Definition:** Make code visually predictable: line length, indentation, spacing, and layout choices should reduce scanning cost without changing semantics.

**Typical Positives**

- Keep lines within 100 characters.
- Put `by` at the end of the preceding line, not on a line by itself.
- Align `calc` chains and indent continuation lines consistently.

**Typical Negatives**

- Rules about documentation prose belong to Documentation And Exposition.
- Rules about file skeleton and import blocks belong to Module Structure And Imports.

**Boundary Rules**

- If the rule is about visual layout or indentation, keep it here.
- If the rule changes names, abstractions, or theorem content, move it elsewhere.
- Implicit/explicit parameter guidance does not belong here unless the point is purely visual formatting rather than binder semantics.

## Angle 14 — Tooling, Search, And Diagnostics

**Slug:** `tooling_search_and_diagnostics`

**Definition:** Use search tools, imports, checks, and diagnostics deliberately so developers can find existing APIs and localize failures quickly.

**Typical Positives**

- Search before proving something mathlib likely already has.
- Use `#check` to confirm a candidate lemma’s real type.
- Name the exact local failure and expected correction in diagnostics.

**Typical Negatives**

- Rules about reviewer workflow belong to Review Process And Compatibility.
- Rules about in-file import order belong to Module Structure And Imports.

**Boundary Rules**

- If the rule is about grep, loogle, imports for tools, or error localization, keep it here.
- If the rule is about PR process or reviewer expectations, move it to Review Process And Compatibility.
- Pure resource links, bibliography pointers, or URL-only reference atoms are metadata and should be excluded as `_meta` rather than forced into a technical angle.

## Angle 15 — Review Process And Compatibility

**Slug:** `review_process_and_compatibility`

**Definition:** Capture PR workflow, reviewer checklists, deprecation policy, commit hygiene, and compatibility metadata needed to land and maintain changes cleanly.

**Typical Positives**

- Add deprecated aliases with `since` dates when renaming declarations.
- Keep `#align` and porting notes synchronized until the migration story truly changes.
- Review outcomes should audit semantics, owner abstractions, and compile status, not just local typechecking.

**Typical Negatives**

- Rules about user-facing documentation prose belong to Documentation And Exposition.
- Rules about search tooling belong to Tooling, Search, And Diagnostics.

**Boundary Rules**

- If the rule is about PR review workflow, compatibility shims, commit conventions, or reviewer checklists, keep it here.
- If the rule is only about code semantics or theorem shape, classify it under the corresponding technical angle instead.
- Checklist-style reminders default here when they function as review workflow prompts; only move them to a technical angle if the item itself states the substantive rule.

