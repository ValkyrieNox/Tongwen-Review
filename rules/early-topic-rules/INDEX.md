# Skill Tree — Index

> Last updated: 2026-03-26

## Quick Access

| File | Contents |
|------|----------|
| `SKILL.md` | **Complete condensed reference** (8 sections, refined from subdirectory files) |
| `PROJECT.md` | Batch workflow documentation |
| `09-official/` | Official Lean Community rules (verified source) |
| `01-naming/` through `08-pr-process/` | Detailed experience rules (source files — preserved) |

---

## Directory Structure

```
mathlib-taste/
│
├── SKILL.md                      # Condensed skill (8 sections only)
├── INDEX.md                      # This file
├── PROJECT.md                    # Batch workflow
│
├── 01-naming/                   # Naming conventions (source files)
│   ├── identifiers.md            # Case rules, tokens, variable naming
│   ├── imports.md                # Import conventions
│   └── lemmas.md                 # Lemma naming patterns
│
├── 02-proofs/                   # Proof tactics and style
│   ├── calc-blocks.md            # calc formatting
│   ├── constructors.md           # constructor / exact usage
│   ├── tactic-selection.md       # when to use which tactic
│   └── use-for-iffs.md           # simp / refl for iff
│
├── 03-generalization/           # Generalization principles
│   ├── constructive-definitions.md
│   ├── hypothesis-minimization.md
│   └── type-classes.md
│
├── 04-api-design/               # API design patterns
│   ├── computability.md          # noncomputable, abbrev, reducible
│   ├── defeq-abuse.md
│   ├── instance-style.md
│   ├── namespaces.md
│   ├── notation-vs-definition.md
│   └── struct-transition.md
│
├── 05-documentation/             # Documentation standards
│   ├── docstrings.md
│   ├── line-breaking.md
│   ├── long-proofs.md
│   ├── setoptions.md
│   └── standards.md
│
├── 06-deprecation-and-notes/     # Deprecation + meta + porting notes
│   ├── meta-code.md              # Meta-level Lean conventions
│   ├── porting-notes.md          # Lean 3→4 porting notes
│   └── rapid-rename.md           # Deprecation strategy
│
├── 07-common-patterns/          # Common code patterns
│   ├── dual-involutive.md
│   ├── instance-composition.md
│   ├── measurable-set-of.md
│   ├── ofnat-lemmas.md
│   └── reuse-core-apis.md
│
├── 08-pr-process/               # PR and review process
│   └── review-hygiene.md
│
└── 09-official/                 # Official Lean Community rules (verified)
    ├── naming-conventions.md     # ✅ official
    ├── code-style.md             # ✅ official
    ├── documentation-style.md    # ✅ official
    ├── commit-conventions.md     # ✅ official
    └── OFFICIAL_SKILL.md        # integration guide
```

---

## SKILL.md Section Map

| Section | Topic | Official? |
|---------|-------|-----------|
| 1 | Naming | ✅ Mix of official + verified experience |
| 2 | Proofs | ✅ Mix |
| 3 | Generalization | 🔶 Mix |
| 4 | API Design | 🔶 Mix |
| 5 | Documentation | ✅ Mix |
| 6 | Deprecation / Meta / Porting | ✅ Mix |
| 7 | Common Patterns | 🔶 Experience |
| 8 | PR and Review Process | 🔶 Experience |

---

## Rule Status Markers

| Marker | Meaning |
|--------|---------|
| *(none)* | Official Lean Community rule — verified against source |
| ⚠️ | Experience rule with known nuance — verify before relying on it |
| 🔶 | Experience rule — limited applicability, domain-specific前提条件 |

**Official rules** are sourced directly from the Lean Community pages (naming-conventions.md, code-style.md, documentation-style.md).

---

## How to Use

**Start with `SKILL.md`** — it contains all condensed rules organized into 8 major sections.

**For detailed examples and edge cases**, consult the corresponding subdirectory file.

**For official rules**, see `09-official/` directory.

---

## eval/ Note

The `eval/` directory is untouched and contains evaluation material — do not modify.
