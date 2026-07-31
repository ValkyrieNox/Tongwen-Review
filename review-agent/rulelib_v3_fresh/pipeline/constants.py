from __future__ import annotations

from dataclasses import dataclass


INGESTION_VERSION = "l0_parser_v1"
CLASSIFIER_VERSION = "l1_rule_classifier_v2"
CONSOLIDATION_VERSION = "l2_consolidator_v2"
RUNTIME_VERSION = "l3_projection_v1"
META_PRIMARY_ANGLE = "_meta"
L1_LOW_CONFIDENCE_RECHECK_THRESHOLD = 0.75
SHORT_BULLET_GROUP_MAX_TOKENS = 15
SHORT_BULLET_GROUP_MIN_ITEMS = 2
SHORT_BULLET_GROUP_LEADIN_MAX_TOKENS = 18
L2_STAGE_A_THRESHOLD = 0.18
L2_STAGE_B_PROPOSAL_LOW = 0.35
L2_STAGE_B_PROPOSAL_HIGH = 0.55
L2_PILOT_ANGLES = (
    "formatting_and_readability",
    "review_process_and_compatibility",
)
L2_PILOT_THRESHOLD_GRID = (0.16, 0.18, 0.20, 0.22, 0.24, 0.26)
SHORT_BULLET_GROUP_SOURCES = {
    "mathlib-style.md",
    "mathlib-official-style.md",
}


@dataclass(frozen=True)
class AngleSpec:
    angle_id: int
    slug: str
    title: str
    definition: str
    positive_examples: tuple[str, ...]
    negative_examples: tuple[str, ...]
    boundary_rules: tuple[str, ...]
    keywords: tuple[str, ...]
    path_hints: tuple[str, ...] = ()


SOURCE_PRIORITY = {
    "mathlib_official_style": 100,
    "mathlib_style": 90,
    "mathlib_conventions": 85,
    "mathlib_guide": 80,
    "mathlib_taste": 70,
    "mathlib_taste_loop_abstract": 65,
    "agent_b_prompt.core": 60,
}


MATHLIB_TASTE_SOURCE_FILES = [
    "mathlib-taste/SKILL.md",
    "mathlib-taste/01-naming/identifiers.md",
    "mathlib-taste/01-naming/imports.md",
    "mathlib-taste/01-naming/lemmas.md",
    "mathlib-taste/02-proofs/calc-blocks.md",
    "mathlib-taste/02-proofs/constructors.md",
    "mathlib-taste/02-proofs/tactic-selection.md",
    "mathlib-taste/02-proofs/use-for-iffs.md",
    "mathlib-taste/03-generalization/constructive-definitions.md",
    "mathlib-taste/03-generalization/hypothesis-minimization.md",
    "mathlib-taste/03-generalization/type-classes.md",
    "mathlib-taste/04-api-design/computability.md",
    "mathlib-taste/04-api-design/defeq-abuse.md",
    "mathlib-taste/04-api-design/instance-style.md",
    "mathlib-taste/04-api-design/namespaces.md",
    "mathlib-taste/04-api-design/notation-vs-definition.md",
    "mathlib-taste/04-api-design/struct-transition.md",
    "mathlib-taste/05-documentation/docstrings.md",
    "mathlib-taste/05-documentation/line-breaking.md",
    "mathlib-taste/05-documentation/long-proofs.md",
    "mathlib-taste/05-documentation/setoptions.md",
    "mathlib-taste/05-documentation/standards.md",
    "mathlib-taste/06-deprecation-and-notes/meta-code.md",
    "mathlib-taste/06-deprecation-and-notes/porting-notes.md",
    "mathlib-taste/06-deprecation-and-notes/rapid-rename.md",
    "mathlib-taste/07-common-patterns/dual-involutive.md",
    "mathlib-taste/07-common-patterns/instance-composition.md",
    "mathlib-taste/07-common-patterns/measurable-set-of.md",
    "mathlib-taste/07-common-patterns/ofnat-lemmas.md",
    "mathlib-taste/07-common-patterns/reuse-core-apis.md",
    "mathlib-taste/08-pr-process/review-hygiene.md",
    "mathlib-taste/09-official/OFFICIAL_SKILL.md",
    "mathlib-taste/09-official/code-style.md",
    "mathlib-taste/09-official/commit-conventions.md",
    "mathlib-taste/09-official/documentation-style.md",
    "mathlib-taste/09-official/naming-conventions.md",
]


SOURCE_FILES = [
    {
        "source_family": "mathlib_official_style",
        "source_path": "mathlib-official-style.md",
        "parser": "markdown",
        "reason": "Official style guideline source text.",
    },
    {
        "source_family": "mathlib_style",
        "source_path": "mathlib-style.md",
        "parser": "markdown",
        "reason": "Condensed mathlib style guide.",
    },
    {
        "source_family": "mathlib_conventions",
        "source_path": "mathlib-conventions.json",
        "parser": "json",
        "reason": "Convention records curated as JSON objects.",
    },
    {
        "source_family": "mathlib_guide",
        "source_path": "mathlib-guide.md",
        "parser": "markdown",
        "reason": "Search and import workflow guidance.",
    },
    {
        "source_family": "agent_b_prompt.core",
        "source_path": "agent_b_prompt.core.txt",
        "parser": "markdown",
        "reason": "Reviewer prompt and checklist text.",
    },
    {
        "source_family": "mathlib_taste_loop_abstract",
        "source_path": "mathlib_taste_loop_abstract.json",
        "parser": "json",
        "reason": "Abstracted taste-loop rules stored as JSON records.",
    },
] + [
    {
        "source_family": "mathlib_taste",
        "source_path": path,
        "parser": "markdown",
        "reason": "Curated mathlib-taste source file. Metadata-only INDEX/PROJECT and eval/show artifacts are intentionally excluded.",
    }
    for path in MATHLIB_TASTE_SOURCE_FILES
]

assert len(SOURCE_FILES) == 42


ANGLE_SPECS = [
    AngleSpec(
        angle_id=1,
        slug="naming_and_identifiers",
        title="Naming And Identifiers",
        definition="Choose declaration names, tokens, and identifier spellings that reveal theorem shape, domain, and discoverability.",
        positive_examples=(
            "Use `_iff` suffix for equivalence lemmas.",
            "Reserve the base name for the general statement and suffix the specialization.",
            "Include statement-facing tokens such as `encard` or `Nat.cast` in public names.",
        ),
        negative_examples=(
            "Import ordering or module headers belong to Module Structure And Imports, not naming.",
            "Docstring wording belongs to Documentation And Exposition, not naming.",
        ),
        boundary_rules=(
            "If the rule is about visible lemma/type names, capitalization, or identifier tokens, keep it here.",
            "If the rule is about namespaces, notation declarations, or qualification strategy, move it to Notation And Namespace Surface.",
        ),
        keywords=(
            "name",
            "naming",
            "identifier",
            "token",
            "snake_case",
            "camelcase",
            "uppercase",
            "lowercase",
            "_iff",
            "suffix",
            "prefix",
            "lemma names",
            "variable conventions",
            "instance names",
            "protected alias",
            "discoverability",
        ),
        path_hints=("01-naming", "naming-conventions", "identifiers", "lemmas"),
    ),
    AngleSpec(
        angle_id=2,
        slug="module_structure_and_imports",
        title="Module Structure And Imports",
        definition="Keep file-level layout predictable: headers, module boundaries, imports, and top-level structure should follow a stable house pattern.",
        positive_examples=(
            "Put the copyright header at the top of the file.",
            "Group `public import`s before ordinary `import`s and keep them alphabetical.",
            "Keep declarations flush-left and avoid indenting whole namespaces.",
        ),
        negative_examples=(
            "Rules about theorem statement strength belong to Statement Shape And Generality.",
            "Rules about line wrapping or indentation style belong to Formatting And Readability.",
        ),
        boundary_rules=(
            "If the rule changes file skeleton, import placement, or module-level ordering, keep it here.",
            "If the rule only affects prose docs inside the file, move it to Documentation And Exposition.",
        ),
        keywords=(
            "header",
            "authors",
            "module",
            "import",
            "public import",
            "file header",
            "imports",
            "alphabetical",
            "top-level",
            "namespace",
            "section",
            "file names",
            "structure",
        ),
        path_hints=("imports", "code-style", "mathlib-official-style"),
    ),
    AngleSpec(
        angle_id=3,
        slug="documentation_and_exposition",
        title="Documentation And Exposition",
        definition="Explain declarations and modules with accurate, synchronized, mathematically meaningful prose and cross-references.",
        positive_examples=(
            "Every new public definition should have a docstring before merge.",
            "Module docstrings should start with a `# Header` line.",
            "Docstrings should describe the actual definition, not a stale draft intent.",
        ),
        negative_examples=(
            "Rules about line breaks and spacing belong to Formatting And Readability.",
            "Rules about PR workflow belong to Review Process And Compatibility.",
        ),
        boundary_rules=(
            "If the rule is about prose, references, or comments, keep it here.",
            "If the rule is about declaration names or theorem headers, move it to Naming or Statement Shape.",
        ),
        keywords=(
            "docstring",
            "documentation",
            "comment",
            "module docstring",
            "references",
            "see also",
            "cross-reference",
            "header",
            "description",
            "doc comment",
            "hover",
            "documentation debt",
        ),
        path_hints=("05-documentation", "documentation-style", "docstrings"),
    ),
    AngleSpec(
        angle_id=4,
        slug="statement_shape_and_generality",
        title="Statement Shape And Generality",
        definition="State results with the weakest honest assumptions and the most reusable theorem shape that downstream APIs can consume directly.",
        positive_examples=(
            "Remove unused assumptions and stronger-than-needed typeclasses.",
            "Prefer canonical normal forms in hypotheses and conclusions.",
            "Put hypotheses to the left of the colon when the proof starts by introducing them.",
        ),
        negative_examples=(
            "Rules about proof tactics belong to Automation And Tactic Choice.",
            "Rules about canonical owner abstractions belong to Abstraction And API Ownership.",
        ),
        boundary_rules=(
            "If the rule changes theorem hypotheses, quantifier order, or conclusion form, keep it here.",
            "If the rule changes whether an object should be wrapped or owned by a canonical structure, move it to Abstraction or Constructive Design.",
            "Implicit/explicit parameter rules belong here when they change binder visibility, argument explicitness, or theorem signature shape, even if the examples are presented as style advice.",
        ),
        keywords=(
            "hypothesis",
            "assumption",
            "general",
            "generality",
            "weaker",
            "stronger",
            "reusable",
            "statement",
            "conclusion",
            "normal form",
            "canonical form",
            "left of the colon",
            "binder",
            "quantifier",
            "implicit parameter",
            "explicit parameter",
            "return type",
            "binder type",
            "primary data arguments",
        ),
        path_hints=("03-generalization", "hypothesis-minimization"),
    ),
    AngleSpec(
        angle_id=5,
        slug="abstraction_and_api_ownership",
        title="Abstraction And API Ownership",
        definition="Place declarations under the right owner abstraction and keep the public surface centered on the intrinsic mathematical object, not a local wrapper.",
        positive_examples=(
            "Start from the best existing owner abstraction in mathlib or the project.",
            "Keep the public API with one obvious entry point.",
            "Remove wrapper aliases that add no new mathematical content.",
        ),
        negative_examples=(
            "Rules about recursive or constructive definition style belong to Definitions And Constructive Design.",
            "Rules about sibling lemmas and `toXxx` coverage belong to Bridges And API Completeness.",
        ),
        boundary_rules=(
            "If the rule asks who should own the declaration or what the public root object is, keep it here.",
            "If the rule asks how to connect adjacent abstractions after ownership is settled, move it to Bridges And API Completeness.",
        ),
        keywords=(
            "owner abstraction",
            "owner",
            "public api",
            "public surface",
            "canonical",
            "root object",
            "wrapper",
            "shadow api",
            "namespace placement",
            "natural owner",
            "source-facing",
            "core/canonical",
            "bridge/view",
            "public root",
        ),
        path_hints=("struct-transition", "reuse-core-apis", "agent_b_prompt"),
    ),
    AngleSpec(
        angle_id=6,
        slug="bridges_and_api_completeness",
        title="Bridges And API Completeness",
        definition="Land the natural companion family around a result or abstraction: bridges, duals, variants, and adjacent specializations should be easy to recover.",
        positive_examples=(
            "Provide canonical `toXxx` bridges when a general source notion maps to a more specific owner.",
            "Add both `pow` and `zpow` variants when the pair is obviously needed.",
            "Treat missing bridge lemmas as API holes instead of optional cleanup.",
        ),
        negative_examples=(
            "Rules about selecting the owner abstraction belong to Abstraction And API Ownership.",
            "Rules about naming individual declarations belong to Naming And Identifiers.",
        ),
        boundary_rules=(
            "If the rule is about coverage of adjacent declarations or conversion routes, keep it here.",
            "If the rule is about the core statement shape itself, move it to Statement Shape And Generality.",
        ),
        keywords=(
            "bridge",
            "toxxx",
            "family",
            "dual",
            "converse",
            "variant",
            "counterpart",
            "cross-reference",
            "additive",
            "multiplicative",
            "bundled",
            "unbundled",
            "zpow",
            "sibling",
            "see also",
            "complete family",
        ),
        path_hints=("07-common-patterns", "review-hygiene"),
    ),
    AngleSpec(
        angle_id=7,
        slug="definitions_and_constructive_design",
        title="Definitions And Constructive Design",
        definition="Define source mathematics faithfully and constructively, without hiding objects behind unnecessary packages, choices, or defeq tricks.",
        positive_examples=(
            "Avoid `Classical.choose`-based public canonical embeddings.",
            "Keep recursive source-defined objects visible in the public API.",
            "Use natural isomorphisms instead of non-definitional functor equalities.",
        ),
        negative_examples=(
            "Rules about proof readability belong to Proof Structure And Helper Lemmas.",
            "Rules about instance naming belong to Instances And Typeclass Design.",
        ),
        boundary_rules=(
            "If the rule is about how an object is defined or represented, keep it here.",
            "If the rule is about which abstraction should own that object after it exists, move it to Abstraction And API Ownership.",
        ),
        keywords=(
            "constructive",
            "recursive",
            "inductive",
            "noncomputable",
            "abbrev",
            "defeq abuse",
            "Classical.choose",
            "axiom",
            "wrapper",
            "package",
            "presentation",
            "data",
            "filtration",
            "definitional equality",
            "rfl",
            "natural isomorphism",
        ),
        path_hints=("constructive-definitions", "computability", "defeq-abuse"),
    ),
    AngleSpec(
        angle_id=8,
        slug="instances_and_typeclass_design",
        title="Instances And Typeclass Design",
        definition="Use the typeclass hierarchy and instance surface deliberately so inference is predictable, minimal, and reusable.",
        positive_examples=(
            "Prefer `deriving` over manual instance boilerplate when it suffices.",
            "Use `FunLike` over `CoeFun` in new typeclass design.",
            "Introduce local instances with `letI` or `haveI` instead of polluting theorem statements.",
        ),
        negative_examples=(
            "Rules about instance names as identifiers belong to Naming And Identifiers.",
            "Rules about theorem assumptions belong to Statement Shape And Generality.",
        ),
        boundary_rules=(
            "If the rule is about classes, coercions, deriving, or inference paths, keep it here.",
            "If the rule is purely about the declaration name of an instance, move it to Naming And Identifiers.",
        ),
        keywords=(
            "instance",
            "instances",
            "typeclass",
            "typeclasses",
            "deriving",
            "coercion",
            "coercions",
            "Functor",
            "FunLike",
            "CoeFun",
            "infer_instance",
            "letI",
            "haveI",
            "Mono",
            "Epi",
        ),
        path_hints=("type-classes", "instance-style"),
    ),
    AngleSpec(
        angle_id=9,
        slug="notation_and_namespace_surface",
        title="Notation And Namespace Surface",
        definition="Expose readable syntax through coherent namespaces, notation choices, and qualification strategy without creating a second local dialect.",
        positive_examples=(
            "Use the shortest unambiguous qualified name after opening the right namespace.",
            "Prefer established notation commands and document custom notation.",
            "Keep related declarations aligned in namespace placement and bridge naming.",
        ),
        negative_examples=(
            "Rules about line wrapping or indentation belong to Formatting And Readability.",
            "Rules about declaration names and suffixes belong to Naming And Identifiers.",
        ),
        boundary_rules=(
            "If the rule changes how users spell or qualify a declaration at call sites, keep it here.",
            "If the rule changes the theorem statement or owner abstraction, move it elsewhere.",
        ),
        keywords=(
            "notation",
            "namespace",
            "open",
            "qualified",
            "qualification",
            "shortest unambiguous",
            "dot notation",
            "local notation",
            "protected",
            "symbol",
            "syntax",
            "surface api",
        ),
        path_hints=("namespaces", "notation-vs-definition"),
    ),
    AngleSpec(
        angle_id=10,
        slug="proof_structure_and_helper_lemmas",
        title="Proof Structure And Helper Lemmas",
        definition="Make the proof shape reveal the mathematical idea: use helper lemmas, case splits, and explicit intermediate goals only when they improve clarity or reuse.",
        positive_examples=(
            "Factor repeated reasoning into helper lemmas.",
            "Use `suffices` to expose the key intermediate goal.",
            "Inline tiny one-use helpers instead of creating noise.",
        ),
        negative_examples=(
            "Rules about `simp`/`rw` orientation belong to Rewriting And Normal Forms.",
            "Rules about tactic choice like `omega` or `ring` belong to Automation And Tactic Choice.",
        ),
        boundary_rules=(
            "If the rule is about the overall proof shape or helper-lemma extraction, keep it here.",
            "If the rule is only about one tactic or one rewrite tool, move it to Rewriting or Automation.",
        ),
        keywords=(
            "proof",
            "helper lemma",
            "helper lemmas",
            "subproof",
            "reuse existing lemmas",
            "clear proof structure",
            "golfing",
            "suffices",
            "have",
            "let",
            "by_cases",
            "case-split",
            "element-chasing",
            "extensionality",
        ),
        path_hints=("02-proofs", "long-proofs"),
    ),
    AngleSpec(
        angle_id=11,
        slug="rewriting_and_normal_forms",
        title="Rewriting And Normal Forms",
        definition="Push expressions into canonical shapes with stable rewrites and simplification lemmas, rather than relying on broad unfolding or brittle coercion tricks.",
        positive_examples=(
            "Prefer targeted rewriting and canonical normal forms.",
            "Use rewriting lemmas instead of broad `unfold`.",
            "Orient `simp` rules toward terminal canonical simplifications.",
        ),
        negative_examples=(
            "Rules about which tactic to pick first belong to Automation And Tactic Choice.",
            "Rules about proof readability or helper lemmas belong to Proof Structure And Helper Lemmas.",
        ),
        boundary_rules=(
            "If the rule is about `rw`, `simp`, `dsimp`, `change`, `convert`, or rewrite orientation, keep it here.",
            "If the rule is about the bigger proof script structure, move it to Proof Structure.",
        ),
        keywords=(
            "rewrite",
            "rewriting",
            "rw",
            "simp",
            "simp only",
            "simpa",
            "unfold",
            "dsimp",
            "change",
            "convert",
            "normal form",
            "canonical form",
            "norm_cast",
            "iff",
            "refl",
        ),
        path_hints=("use-for-iffs", "defeq-abuse"),
    ),
    AngleSpec(
        angle_id=12,
        slug="automation_and_tactic_choice",
        title="Automation And Tactic Choice",
        definition="Use the simplest tactic or domain automation that matches the mathematics, and fix missing API before stacking more automation.",
        positive_examples=(
            "Reach for `omega`, `linarith`, `ring`, or `norm_num` when they are the direct fit.",
            "Use `exact?`, `apply?`, and `rw?` to search for existing lemmas before reproving facts.",
            "Add focused regression tests when changing tactics or elaboration behavior.",
        ),
        negative_examples=(
            "Rules about theorem statement strength belong to Statement Shape And Generality.",
            "Rules about rewrite orientation belong to Rewriting And Normal Forms.",
        ),
        boundary_rules=(
            "If the rule is about tactic selection or automation boundaries, keep it here.",
            "If the rule is about search tooling outside Lean code, move it to Tooling, Search, And Diagnostics.",
        ),
        keywords=(
            "tactic",
            "automation",
            "exact?",
            "apply?",
            "rw?",
            "omega",
            "linarith",
            "ring",
            "norm_num",
            "field_simp",
            "positivity",
            "measurability",
            "simp?",
            "infer_instance",
            "regression tests",
        ),
        path_hints=("tactic-selection", "meta-code"),
    ),
    AngleSpec(
        angle_id=13,
        slug="formatting_and_readability",
        title="Formatting And Readability",
        definition="Make code visually predictable: line length, indentation, spacing, and layout choices should reduce scanning cost without changing semantics.",
        positive_examples=(
            "Keep lines within 100 characters.",
            "Put `by` at the end of the preceding line, not on a line by itself.",
            "Align `calc` chains and indent continuation lines consistently.",
        ),
        negative_examples=(
            "Rules about documentation prose belong to Documentation And Exposition.",
            "Rules about file skeleton and import blocks belong to Module Structure And Imports.",
        ),
        boundary_rules=(
            "If the rule is about visual layout or indentation, keep it here.",
            "If the rule changes names, abstractions, or theorem content, move it elsewhere.",
            "Implicit/explicit parameter guidance does not belong here unless the point is purely visual formatting rather than binder semantics.",
        ),
        keywords=(
            "line length",
            "100 characters",
            "indent",
            "indentation",
            "spacing",
            "flush-left",
            "line break",
            "line breaking",
            "aligned",
            "calc",
            "placed on the line prior",
            "readability",
            "single tactic per line",
            "align relation symbols",
            "blank line",
        ),
        path_hints=("line-breaking", "calc-blocks", "code-style"),
    ),
    AngleSpec(
        angle_id=14,
        slug="tooling_search_and_diagnostics",
        title="Tooling, Search, And Diagnostics",
        definition="Use search tools, imports, checks, and diagnostics deliberately so developers can find existing APIs and localize failures quickly.",
        positive_examples=(
            "Search before proving something mathlib likely already has.",
            "Use `#check` to confirm a candidate lemma’s real type.",
            "Name the exact local failure and expected correction in diagnostics.",
        ),
        negative_examples=(
            "Rules about reviewer workflow belong to Review Process And Compatibility.",
            "Rules about in-file import order belong to Module Structure And Imports.",
        ),
        boundary_rules=(
            "If the rule is about grep, loogle, imports for tools, or error localization, keep it here.",
            "If the rule is about PR process or reviewer expectations, move it to Review Process And Compatibility.",
            "Pure resource links, bibliography pointers, or URL-only reference atoms are metadata and should be excluded as `_meta` rather than forced into a technical angle.",
        ),
        keywords=(
            "search",
            "grep",
            "find",
            "loogle",
            "leansearch",
            "#check",
            "imports",
            "diagnostic",
            "diagnostics",
            "error",
            "check line lengths",
            "#print axioms",
            "tooling",
            "verify",
        ),
        path_hints=("mathlib-guide", "OFFICIAL_SKILL", "setoptions"),
    ),
    AngleSpec(
        angle_id=15,
        slug="review_process_and_compatibility",
        title="Review Process And Compatibility",
        definition="Capture PR workflow, reviewer checklists, deprecation policy, commit hygiene, and compatibility metadata needed to land and maintain changes cleanly.",
        positive_examples=(
            "Add deprecated aliases with `since` dates when renaming declarations.",
            "Keep `#align` and porting notes synchronized until the migration story truly changes.",
            "Review outcomes should audit semantics, owner abstractions, and compile status, not just local typechecking.",
        ),
        negative_examples=(
            "Rules about user-facing documentation prose belong to Documentation And Exposition.",
            "Rules about search tooling belong to Tooling, Search, And Diagnostics.",
        ),
        boundary_rules=(
            "If the rule is about PR review workflow, compatibility shims, commit conventions, or reviewer checklists, keep it here.",
            "If the rule is only about code semantics or theorem shape, classify it under the corresponding technical angle instead.",
            "Checklist-style reminders default here when they function as review workflow prompts; only move them to a technical angle if the item itself states the substantive rule.",
        ),
        keywords=(
            "review",
            "reviewer",
            "pr",
            "pull request",
            "workflow",
            "batch",
            "commit",
            "deprecated",
            "deprecation",
            "since",
            "#align",
            "porting",
            "compatibility",
            "merge blocker",
            "checklist",
            "before committing",
            "quick checklist",
            "wip",
        ),
        path_hints=("08-pr-process", "commit-conventions", "rapid-rename", "porting-notes"),
    ),
]


ANGLE_BY_SLUG = {spec.slug: spec for spec in ANGLE_SPECS}


PARSER_SPEC = {
    "markdown": [
        "A heading plus the narrative blocks that immediately follow it form one atom until the next heading or explicit bullet/numbered item.",
        "Each explicit bullet or numbered item forms its own atom; nested bullets and fenced code under that item stay attached to the parent item.",
        "For mathlib-style.md and mathlib-official-style.md only, contiguous short bullets under the same heading are merged into one markdown_bullet_group atom when each bullet stays below the frozen token threshold.",
        "Standalone prose outside headings is preserved as a prose atom.",
    ],
    "json": [
        "Each top-level JSON array element is one atom.",
        "The atom keeps the exact source substring for that record.",
    ],
    "checklist": [
        "Checkbox-style bullets would be emitted as checklist_bullet atoms.",
        "This dataset currently uses ordinary bullets more often than checkbox bullets.",
    ],
    "exclusions": [
        "mathlib-taste/INDEX.md and mathlib-taste/PROJECT.md are metadata manifests, not normative source files.",
        "mathlib-taste/eval/, mathlib-taste/show/, and __pycache__ artifacts are excluded because the frozen scheme says the family/file list should follow the parser manifest rather than incidental byproducts.",
    ],
}
