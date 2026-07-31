# Consolidation Report

- Consolidation version: `l2_consolidator_v2`
- Input atoms (L2-eligible): 2871
- Output rules: 1639
- Average provenance atoms per rule: 1.752
- Conflict pairs: 34
- Stage B LLM: applied

## Per-Angle Counts

| Angle | Before | After | Merge Rate | Avg Provenance |
|---|---:|---:|---:|---:|
| `naming_and_identifiers` | 359 | 158 | 56.0% | 2.27 |
| `module_structure_and_imports` | 101 | 63 | 37.6% | 1.60 |
| `documentation_and_exposition` | 149 | 82 | 45.0% | 1.82 |
| `statement_shape_and_generality` | 252 | 150 | 40.5% | 1.68 |
| `abstraction_and_api_ownership` | 216 | 128 | 40.7% | 1.69 |
| `bridges_and_api_completeness` | 48 | 38 | 20.8% | 1.26 |
| `definitions_and_constructive_design` | 53 | 41 | 22.6% | 1.29 |
| `instances_and_typeclass_design` | 206 | 117 | 43.2% | 1.76 |
| `notation_and_namespace_surface` | 214 | 118 | 44.9% | 1.81 |
| `proof_structure_and_helper_lemmas` | 395 | 206 | 47.8% | 1.92 |
| `rewriting_and_normal_forms` | 235 | 114 | 51.5% | 2.06 |
| `automation_and_tactic_choice` | 92 | 68 | 26.1% | 1.35 |
| `formatting_and_readability` | 33 | 23 | 30.3% | 1.43 |
| `tooling_search_and_diagnostics` | 64 | 50 | 21.9% | 1.28 |
| `review_process_and_compatibility` | 454 | 283 | 37.7% | 1.60 |

