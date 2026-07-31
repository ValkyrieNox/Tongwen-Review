# Mathlib Rules Adapter

Use the `mathlib_rules` MCP server as the primary retrieval layer for review decisions.

Review workflow:

1. Read the diff and note likely risk areas.
2. Call `list_angles` to orient yourself if needed.
3. Call `search_rules` with targeted angle/query/scope/severity filters.
4. For any rule you cite, call `get_rule` and then `get_source_excerpt` for at least one provenance atom.
5. Write comments that include `rule_id`, rule statement, and a short source-grounded explanation.

Frozen angle summaries:

- `naming_and_identifiers`: Choose declaration names, tokens, and identifier spellings that reveal theorem shape, domain, and discoverability.
- `module_structure_and_imports`: Keep file-level layout predictable: headers, module boundaries, imports, and top-level structure should follow a stable house pattern.
- `documentation_and_exposition`: Explain declarations and modules with accurate, synchronized, mathematically meaningful prose and cross-references.
- `statement_shape_and_generality`: State results with the weakest honest assumptions and the most reusable theorem shape that downstream APIs can consume directly.
- `abstraction_and_api_ownership`: Place declarations under the right owner abstraction and keep the public surface centered on the intrinsic mathematical object, not a local wrapper.
- `bridges_and_api_completeness`: Land the natural companion family around a result or abstraction: bridges, duals, variants, and adjacent specializations should be easy to recover.
- `definitions_and_constructive_design`: Define source mathematics faithfully and constructively, without hiding objects behind unnecessary packages, choices, or defeq tricks.
- `instances_and_typeclass_design`: Use the typeclass hierarchy and instance surface deliberately so inference is predictable, minimal, and reusable.
- `notation_and_namespace_surface`: Expose readable syntax through coherent namespaces, notation choices, and qualification strategy without creating a second local dialect.
- `proof_structure_and_helper_lemmas`: Make the proof shape reveal the mathematical idea: use helper lemmas, case splits, and explicit intermediate goals only when they improve clarity or reuse.
- `rewriting_and_normal_forms`: Push expressions into canonical shapes with stable rewrites and simplification lemmas, rather than relying on broad unfolding or brittle coercion tricks.
- `automation_and_tactic_choice`: Use the simplest tactic or domain automation that matches the mathematics, and fix missing API before stacking more automation.
- `formatting_and_readability`: Make code visually predictable: line length, indentation, spacing, and layout choices should reduce scanning cost without changing semantics.
- `tooling_search_and_diagnostics`: Use search tools, imports, checks, and diagnostics deliberately so developers can find existing APIs and localize failures quickly.
- `review_process_and_compatibility`: Capture PR workflow, reviewer checklists, deprecation policy, commit hygiene, and compatibility metadata needed to land and maintain changes cleanly.
