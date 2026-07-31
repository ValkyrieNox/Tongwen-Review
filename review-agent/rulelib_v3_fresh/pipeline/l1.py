from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .common import (
    load_jsonl,
    normalize_space,
    sentence_candidates,
    stable_hash,
    strip_markdown,
    tokenize,
    truncate,
    write_jsonl,
    write_text,
)
from .constants import (
    ANGLE_SPECS,
    CLASSIFIER_VERSION,
    L1_LOW_CONFIDENCE_RECHECK_THRESHOLD,
    META_PRIMARY_ANGLE,
)
from .l1_llm import OpenAIL1Reviewer


REFERENCE_HEADINGS = {
    "official documentation",
    "resources",
    "related references",
    "quick access",
}

HEADING_HINTS: dict[str, dict[str, float]] = {
    "variable conventions": {"naming_and_identifiers": 8.0},
    "unicode usage": {"notation_and_namespace_surface": 7.0, "naming_and_identifiers": 2.0},
    "line length": {"formatting_and_readability": 9.0},
    "header and imports": {"module_structure_and_imports": 10.0},
    "module docstrings": {"documentation_and_exposition": 10.0},
    "structuring definitions and theorems": {
        "statement_shape_and_generality": 8.0,
        "formatting_and_readability": 2.0,
    },
    "instances": {"instances_and_typeclass_design": 9.0},
    "hypotheses left of colon": {"statement_shape_and_generality": 10.0},
    "binders": {"statement_shape_and_generality": 9.0},
    "anonymous functions": {"notation_and_namespace_surface": 9.0},
    "calculations": {
        "formatting_and_readability": 7.0,
        "proof_structure_and_helper_lemmas": 4.0,
    },
    "tactic mode": {
        "proof_structure_and_helper_lemmas": 8.0,
        "formatting_and_readability": 3.0,
    },
    "copyright headers": {"module_structure_and_imports": 10.0},
    "naming conventions": {"naming_and_identifiers": 10.0},
    "file names": {"module_structure_and_imports": 7.0, "naming_and_identifiers": 4.0},
    "tactic mode formatting": {
        "formatting_and_readability": 6.0,
        "proof_structure_and_helper_lemmas": 6.0,
    },
    "calculation proofs": {
        "proof_structure_and_helper_lemmas": 5.0,
        "formatting_and_readability": 5.0,
    },
    "implicit parameters": {"statement_shape_and_generality": 12.0},
    "documentation content guidelines": {"documentation_and_exposition": 9.0},
    "avoid development history references": {"documentation_and_exposition": 10.0},
    "avoid discussing lean axiom declarations": {
        "documentation_and_exposition": 7.0,
        "definitions_and_constructive_design": 3.0,
    },
    "code quality checks": {
        "tooling_search_and_diagnostics": 8.0,
        "review_process_and_compatibility": 5.0,
    },
    "verify no custom axioms": {
        "tooling_search_and_diagnostics": 9.0,
        "definitions_and_constructive_design": 6.0,
    },
    "quick checklist for new files": {"review_process_and_compatibility": 10.0},
    "common formatting examples": {"formatting_and_readability": 8.0},
    "philosophy: search before prove": {"tooling_search_and_diagnostics": 11.0},
    "finding existing lemmas": {"tooling_search_and_diagnostics": 10.0},
    "search strategies": {"tooling_search_and_diagnostics": 10.0},
    "importing correctly": {
        "tooling_search_and_diagnostics": 7.0,
        "module_structure_and_imports": 4.0,
    },
    "missing tactic imports": {"tooling_search_and_diagnostics": 8.0},
    "verifying lemmas work": {"tooling_search_and_diagnostics": 9.0},
    "when mathlib doesn't have it": {"tooling_search_and_diagnostics": 9.0},
    "naming your own lemmas": {"naming_and_identifiers": 10.0},
    "review checklist": {"review_process_and_compatibility": 10.0},
    "source/core/bridge triage": {"abstraction_and_api_ownership": 9.0},
    "recursive definitions override packaging": {
        "definitions_and_constructive_design": 10.0,
        "abstraction_and_api_ownership": 2.0,
    },
    "general-to-specific bridge rule": {"bridges_and_api_completeness": 10.0},
    "no gratuitous packaging of source-defined objects": {
        "definitions_and_constructive_design": 9.0,
        "abstraction_and_api_ownership": 3.0,
    },
}

PHRASE_HINTS: dict[str, dict[str, float]] = {
    "implicit parameter": {"statement_shape_and_generality": 7.0},
    "explicit parameter": {"statement_shape_and_generality": 7.0},
    "{param : type}": {"statement_shape_and_generality": 7.0},
    "(param : type)": {"statement_shape_and_generality": 7.0},
    "left of the colon": {"statement_shape_and_generality": 6.0},
    "return type": {"statement_shape_and_generality": 5.0},
    "primary data arguments": {"statement_shape_and_generality": 5.0},
    "copyright header": {"module_structure_and_imports": 8.0},
    "public import": {"module_structure_and_imports": 6.0},
    "module docstring": {"documentation_and_exposition": 8.0},
    "docstring": {"documentation_and_exposition": 4.0},
    "line length": {"formatting_and_readability": 8.0},
    "100 characters": {"formatting_and_readability": 8.0},
    "single tactic": {"formatting_and_readability": 5.0},
    "align relation symbols": {"formatting_and_readability": 6.0},
    "simpa": {"rewriting_and_normal_forms": 4.0},
    "simp only": {"rewriting_and_normal_forms": 5.0},
    "rw ": {"rewriting_and_normal_forms": 4.0},
    "unfold": {"rewriting_and_normal_forms": 4.0},
    "dsimp": {"rewriting_and_normal_forms": 4.0},
    "omega": {"automation_and_tactic_choice": 5.0},
    "linarith": {"automation_and_tactic_choice": 5.0},
    "norm_num": {"automation_and_tactic_choice": 5.0},
    "exact?": {"automation_and_tactic_choice": 4.0},
    "apply?": {"automation_and_tactic_choice": 4.0},
    "rw?": {"automation_and_tactic_choice": 4.0},
    "helper lemma": {"proof_structure_and_helper_lemmas": 6.0},
    "suffices": {"proof_structure_and_helper_lemmas": 5.0},
    "calc": {
        "proof_structure_and_helper_lemmas": 3.0,
        "formatting_and_readability": 2.0,
    },
    "typeclass": {"instances_and_typeclass_design": 6.0},
    "coercion": {"instances_and_typeclass_design": 5.0},
    "deriving": {"instances_and_typeclass_design": 5.0},
    "notation": {"notation_and_namespace_surface": 5.0},
    "dot notation": {"notation_and_namespace_surface": 5.0},
    "open ": {"notation_and_namespace_surface": 3.0},
    "owner abstraction": {"abstraction_and_api_ownership": 7.0},
    "public api": {"abstraction_and_api_ownership": 7.0},
    "wrapper": {"abstraction_and_api_ownership": 4.0, "definitions_and_constructive_design": 2.0},
    "shadow api": {"abstraction_and_api_ownership": 5.0},
    "toxxx": {"bridges_and_api_completeness": 5.0},
    "counterpart": {"bridges_and_api_completeness": 5.0},
    "zpow": {"bridges_and_api_completeness": 6.0},
    "cross-reference": {"bridges_and_api_completeness": 4.0, "documentation_and_exposition": 2.0},
    "classical.choose": {"definitions_and_constructive_design": 8.0},
    "axiom": {"definitions_and_constructive_design": 6.0},
    "defeq": {"definitions_and_constructive_design": 7.0},
    "noncomputable": {"definitions_and_constructive_design": 5.0},
    "#check": {"tooling_search_and_diagnostics": 7.0},
    "#print axioms": {"tooling_search_and_diagnostics": 7.0},
    "grep": {"tooling_search_and_diagnostics": 6.0},
    "loogle": {"tooling_search_and_diagnostics": 7.0},
    "leansearch": {"tooling_search_and_diagnostics": 7.0},
    "before committing": {"review_process_and_compatibility": 8.0},
    "quick checklist": {"review_process_and_compatibility": 8.0},
    "@[deprecated]": {"review_process_and_compatibility": 6.0},
    "#align": {"review_process_and_compatibility": 6.0},
    "porting note": {"review_process_and_compatibility": 6.0},
    "wip": {"review_process_and_compatibility": 5.0},
}

JSON_CATEGORY_HINTS: dict[str, dict[str, float]] = {
    "proof_style": {
        "proof_structure_and_helper_lemmas": 5.0,
        "rewriting_and_normal_forms": 2.0,
        "automation_and_tactic_choice": 1.0,
    },
    "mathematical semantics and abstraction": {
        "abstraction_and_api_ownership": 6.0,
        "definitions_and_constructive_design": 3.0,
    },
    "api ownership and public surface": {"abstraction_and_api_ownership": 7.0},
    "statement design and generality": {"statement_shape_and_generality": 7.0},
    "families, completeness, and bridges": {"bridges_and_api_completeness": 8.0},
    "proof architecture and reuse": {"proof_structure_and_helper_lemmas": 7.0},
    "simplification, rewriting, and automation": {
        "rewriting_and_normal_forms": 5.0,
        "automation_and_tactic_choice": 4.0,
    },
    "naming, syntax, and readability": {
        "naming_and_identifiers": 5.0,
        "notation_and_namespace_surface": 4.0,
        "formatting_and_readability": 3.0,
    },
    "documentation, diagnostics, and compatibility": {
        "documentation_and_exposition": 4.0,
        "tooling_search_and_diagnostics": 4.0,
        "review_process_and_compatibility": 4.0,
    },
    "dependencies, tooling, and performance": {
        "tooling_search_and_diagnostics": 5.0,
        "module_structure_and_imports": 2.0,
    },
}

BARE_SYMBOL_RE = re.compile(r"^[A-Za-z0-9_.#@[\]()`/:+-]+$")
URL_RE = re.compile(r"https?://\S+")

ANGLE_PROTO_TOKENS = {
    spec.slug: set(
        tokenize(
            normalize_space(
                " ".join(
                    [spec.definition, *spec.positive_examples, *spec.negative_examples, *spec.boundary_rules, *spec.keywords]
                )
            )
        )
    )
    for spec in ANGLE_SPECS
}


@dataclass
class ReviewDecision:
    primary_angle: str
    secondary_angles: list[str]
    confidence: float
    rationale: str
    review_stage: str
    excluded_from_l2: bool = False
    meta_kind: str | None = None


def json_payload(atom: dict[str, Any]) -> dict[str, Any]:
    if atom["native_kind"] != "json_record":
        return {}
    try:
        return json.loads(atom["original_text"])
    except json.JSONDecodeError:
        return {}


def atom_plain_text(atom: dict[str, Any]) -> str:
    payload = json_payload(atom)
    if payload:
        fragments = []
        for key in ("title", "body", "rule", "category", "doc_status", "source"):
            value = payload.get(key)
            if value:
                fragments.append(str(value))
        if fragments:
            return normalize_space(" ".join(fragments))
    return strip_markdown(atom["original_text"])


def heading_chain(atom: dict[str, Any]) -> list[str]:
    context = atom.get("native_context", {})
    return [normalize_space(str(item)) for item in context.get("headings", []) if normalize_space(str(item))]


def heading_text(atom: dict[str, Any]) -> str:
    return normalize_space(" ".join(heading_chain(atom)))


def normalize_label(text: str) -> str:
    return normalize_space(text).lower()


def atom_scoring_text(atom: dict[str, Any]) -> str:
    fragments = [
        atom_plain_text(atom),
        atom["source_family"],
        atom["source_path"],
        heading_text(atom),
    ]
    return normalize_space(" ".join(fragment for fragment in fragments if fragment))


def is_reference_like(plain: str, atom: dict[str, Any]) -> bool:
    normalized = normalize_label(plain)
    headings = {normalize_label(item) for item in heading_chain(atom)}
    if headings & REFERENCE_HEADINGS:
        return True
    if URL_RE.search(atom["original_text"]) and len(tokenize(plain)) <= 18:
        return True
    if normalized.startswith(("official style guide:", "naming conventions:", "how to contribute:", "mathlib zulip:")):
        return True
    if normalized.startswith("see [") or normalized.startswith("related references"):
        return True
    if re.fullmatch(r"\[[^\]]+\]\([^)]+\)(\s*-\s*.+)?", atom["original_text"].strip()):
        return True
    return False


def is_example_only_atom(plain: str, atom: dict[str, Any]) -> bool:
    headings = [normalize_label(item) for item in heading_chain(atom)]
    if any("example" in heading for heading in headings):
        stripped = atom["original_text"].strip()
        if stripped.startswith("```") or len(tokenize(plain)) <= 4:
            return True
    if normalize_label(plain) in {"example:", "key points:", "official documentation:"}:
        return True
    return False


def is_bare_symbol_atom(plain: str, atom: dict[str, Any]) -> bool:
    normalized = normalize_space(plain)
    if len(tokenize(normalized)) > 2:
        return False
    if not BARE_SYMBOL_RE.fullmatch(normalized):
        return False
    headings = [normalize_label(item) for item in heading_chain(atom)]
    return any(
        phrase in headings
        for phrase in {
            "verify no custom axioms",
            "resources",
            "related references",
        }
    )


def detect_meta_atom(atom: dict[str, Any], plain: str) -> str | None:
    if not plain:
        return "empty"
    if is_reference_like(plain, atom):
        return "reference"
    if is_example_only_atom(plain, atom):
        return "example_label"
    if is_bare_symbol_atom(plain, atom):
        return "symbol_list"
    return None


def normalized_rule_text(atom: dict[str, Any]) -> str:
    plain = atom_plain_text(atom)
    if not plain:
        return ""
    plain = plain.replace("Don't:", "Do not ").replace("don't", "do not")
    plain = plain.replace("Do:", "").replace("Do :", "")
    candidates = [candidate for candidate in sentence_candidates(plain) if len(tokenize(candidate)) >= 4]
    chosen = candidates[0] if candidates else plain
    chosen = chosen.strip(" -")
    if not chosen:
        chosen = plain
    return truncate(chosen, 240)


def score_angle(atom: dict[str, Any], spec) -> tuple[float, list[str]]:
    haystack = atom_scoring_text(atom).lower()
    source_path = atom["source_path"].lower()
    headings = [normalize_label(item) for item in heading_chain(atom)]
    payload = json_payload(atom)
    score = 0.0
    hits: list[str] = []

    for hint in spec.path_hints:
        if hint.lower() in source_path:
            score += 4.5
            hits.append(f"path:{hint}")

    for heading in headings:
        for phrase, mapping in HEADING_HINTS.items():
            if phrase in heading and spec.slug in mapping:
                score += mapping[spec.slug]
                hits.append(f"heading:{phrase}")

    for phrase, mapping in PHRASE_HINTS.items():
        if phrase in haystack and spec.slug in mapping:
            score += mapping[spec.slug]
            hits.append(f"phrase:{phrase}")

    for keyword in spec.keywords:
        needle = keyword.lower()
        if needle in haystack:
            weight = 3.0 if (" " in needle or "_" in needle or "#" in needle or "`" in needle) else 1.4
            score += weight
            hits.append(keyword)

    category = normalize_label(str(payload.get("category", "")))
    if category in JSON_CATEGORY_HINTS and spec.slug in JSON_CATEGORY_HINTS[category]:
        score += JSON_CATEGORY_HINTS[category][spec.slug]
        hits.append(f"category:{category}")

    family = atom["source_family"]
    if family == "mathlib_guide" and spec.slug == "tooling_search_and_diagnostics":
        score += 8.0
        hits.append("family:mathlib_guide")
    if family == "agent_b_prompt.core" and spec.slug == "review_process_and_compatibility":
        score += 5.0
        hits.append("family:agent_b_prompt.core")
    if family == "agent_b_prompt.core" and spec.slug == "abstraction_and_api_ownership":
        score += 5.0
        hits.append("family:agent_b_prompt.core")
    if family == "agent_b_prompt.core" and spec.slug == "definitions_and_constructive_design":
        score += 5.0
        hits.append("family:agent_b_prompt.core")
    if family == "mathlib_conventions" and spec.slug in {
        "proof_structure_and_helper_lemmas",
        "statement_shape_and_generality",
        "abstraction_and_api_ownership",
        "rewriting_and_normal_forms",
    }:
        score += 2.5
        hits.append("family:mathlib_conventions")
    if atom["native_kind"] == "checklist_bullet" and spec.slug == "review_process_and_compatibility":
        score += 5.0
        hits.append("native:checklist")
    return score, hits


def confidence_from_scores(top_score: float, second_score: float) -> float:
    gap = top_score - second_score
    if top_score <= 0:
        return 0.35
    if top_score >= 16 and gap >= 6:
        return 0.98
    if top_score >= 12 and gap >= 4:
        return 0.94
    if top_score >= 9 and gap >= 3:
        return 0.89
    if top_score >= 7 and gap >= 2:
        return 0.83
    if top_score >= 5 and gap >= 1.25:
        return 0.77
    if top_score >= 4 and gap >= 0.75:
        return 0.70
    return 0.62


def choose_secondary_angles(scored: list[tuple[float, Any, list[str]]], primary_angle: str) -> list[str]:
    top_score = scored[0][0]
    threshold = max(5.0, top_score - 2.5)
    secondary = []
    for score, spec, _ in scored[1:]:
        if spec.slug == primary_angle:
            continue
        if score >= threshold and score > 0:
            secondary.append(spec.slug)
    return secondary


def preclassify_rule_based(atom: dict[str, Any]) -> tuple[ReviewDecision, dict[str, float], list[str]]:
    plain = atom_plain_text(atom)
    meta_kind = detect_meta_atom(atom, plain)
    if meta_kind is not None:
        decision = ReviewDecision(
            primary_angle=META_PRIMARY_ANGLE,
            secondary_angles=[],
            confidence=1.0,
            rationale=f"excluded as meta:{meta_kind}",
            review_stage="meta_excluded",
            excluded_from_l2=True,
            meta_kind=meta_kind,
        )
        return decision, {META_PRIMARY_ANGLE: 1.0}, []

    scored: list[tuple[float, Any, list[str]]] = []
    for spec in ANGLE_SPECS:
        score, hits = score_angle(atom, spec)
        scored.append((score, spec, hits))
    scored.sort(key=lambda item: (item[0], -item[1].angle_id), reverse=True)
    top_score, top_spec, top_hits = scored[0]
    second_score = scored[1][0] if len(scored) > 1 else 0.0
    confidence = confidence_from_scores(top_score, second_score)
    secondary = choose_secondary_angles(scored, top_spec.slug)
    score_map = {spec.slug: score for score, spec, _ in scored}
    competing = [f"{spec.slug}={score:.1f}" for score, spec, _ in scored[1:4] if score > 0]
    rationale_bits = [
        f"matched {', '.join(top_hits[:8])}" if top_hits else "fallback by score prior",
        f"top={top_score:.1f}",
    ]
    if competing:
        rationale_bits.append(f"competing {', '.join(competing)}")
    decision = ReviewDecision(
        primary_angle=top_spec.slug,
        secondary_angles=secondary,
        confidence=round(confidence, 3),
        rationale="; ".join(rationale_bits),
        review_stage="rule_preclassify",
    )
    return decision, score_map, top_hits


def semantic_score_map(atom: dict[str, Any], score_map: dict[str, float]) -> dict[str, float]:
    atom_tokens = set(tokenize(atom_scoring_text(atom)))
    semantic_scores: dict[str, float] = {}
    for spec in ANGLE_SPECS:
        proto_tokens = ANGLE_PROTO_TOKENS[spec.slug]
        if not atom_tokens or not proto_tokens:
            overlap = 0.0
        else:
            overlap = len(atom_tokens & proto_tokens) / min(len(atom_tokens), max(1, len(proto_tokens)))
        semantic_scores[spec.slug] = overlap * 18.0 + score_map.get(spec.slug, 0.0) * 0.45
    return semantic_scores


def semantic_reclassify(atom: dict[str, Any], pre_decision: ReviewDecision, score_map: dict[str, float]) -> ReviewDecision:
    semantic_scores = semantic_score_map(atom, score_map)
    ranked = sorted(semantic_scores.items(), key=lambda pair: pair[1], reverse=True)
    top_angle, top_score = ranked[0]
    second_score = ranked[1][1] if len(ranked) > 1 else 0.0
    reviewed_confidence = confidence_from_scores(top_score, second_score)
    secondary = [slug for slug, score in ranked[1:4] if score >= max(5.0, top_score - 2.5)]
    if top_angle != pre_decision.primary_angle and top_score >= second_score + 1.5:
        return ReviewDecision(
            primary_angle=top_angle,
            secondary_angles=secondary,
            confidence=round(max(reviewed_confidence, 0.78), 3),
            rationale=f"semantic fallback override from {pre_decision.primary_angle}; top={top_score:.1f} second={second_score:.1f}",
            review_stage="semantic_fallback_override",
        )
    confirmed_confidence = max(pre_decision.confidence, reviewed_confidence)
    return ReviewDecision(
        primary_angle=pre_decision.primary_angle,
        secondary_angles=pre_decision.secondary_angles or secondary,
        confidence=round(min(0.96, confirmed_confidence), 3),
        rationale=f"semantic fallback confirmed {pre_decision.primary_angle}; top={top_score:.1f} second={second_score:.1f}",
        review_stage="semantic_fallback_confirm",
    )


def llm_reclassify(
    atoms: list[dict[str, Any]],
    preclassified: dict[str, ReviewDecision],
    score_maps: dict[str, dict[str, float]],
) -> dict[str, ReviewDecision]:
    reviewer = OpenAIL1Reviewer()
    reviewed: dict[str, ReviewDecision] = {}
    for atom in atoms:
        atom_id = atom["atom_id"]
        pre_decision = preclassified[atom_id]
        if pre_decision.primary_angle == META_PRIMARY_ANGLE or pre_decision.confidence >= L1_LOW_CONFIDENCE_RECHECK_THRESHOLD:
            continue
        candidate_angles = [slug for slug, _ in sorted(score_maps[atom_id].items(), key=lambda pair: pair[1], reverse=True)[:5]]
        llm_decision = reviewer.review(atom, ANGLE_SPECS, candidate_angles)
        if llm_decision is None:
            reviewed[atom_id] = semantic_reclassify(atom, pre_decision, score_maps[atom_id])
            continue
        if llm_decision.primary_angle == pre_decision.primary_angle:
            reviewed[atom_id] = ReviewDecision(
                primary_angle=llm_decision.primary_angle,
                secondary_angles=llm_decision.secondary_angles or pre_decision.secondary_angles,
                confidence=round(max(pre_decision.confidence, llm_decision.confidence), 3),
                rationale=f"llm confirmed {pre_decision.primary_angle}; {llm_decision.rationale}",
                review_stage="llm_confirm",
                excluded_from_l2=llm_decision.excluded_from_l2,
                meta_kind=llm_decision.meta_kind,
            )
        else:
            reviewed[atom_id] = ReviewDecision(
                primary_angle=llm_decision.primary_angle,
                secondary_angles=llm_decision.secondary_angles,
                confidence=round(max(llm_decision.confidence, 0.78), 3),
                rationale=f"overridden by LLM from {pre_decision.primary_angle}; {llm_decision.rationale}",
                review_stage="llm_override",
                excluded_from_l2=llm_decision.excluded_from_l2,
                meta_kind=llm_decision.meta_kind,
            )
    return reviewed


def render_angle_spec_markdown() -> str:
    lines = [
        "# 15-Angle Spec",
        "",
        "This file is the frozen classification contract for L1 and the downstream reviewer runtime.",
        "",
        "## L1 Meta Exclusions",
        "",
        f"- Atoms classified as `{META_PRIMARY_ANGLE}` are non-rule metadata and are excluded from L2.",
        "- Current exclusion classes: pure resource links, example-only labels, and bare symbol lists that do not state a rule.",
        "",
    ]
    for spec in ANGLE_SPECS:
        lines.append(f"## Angle {spec.angle_id:02d} — {spec.title}")
        lines.append("")
        lines.append(f"**Slug:** `{spec.slug}`")
        lines.append("")
        lines.append(f"**Definition:** {spec.definition}")
        lines.append("")
        lines.append("**Typical Positives**")
        lines.append("")
        for item in spec.positive_examples:
            lines.append(f"- {item}")
        lines.append("")
        lines.append("**Typical Negatives**")
        lines.append("")
        for item in spec.negative_examples:
            lines.append(f"- {item}")
        lines.append("")
        lines.append("**Boundary Rules**")
        lines.append("")
        for item in spec.boundary_rules:
            lines.append(f"- {item}")
        lines.append("")
    return "\n".join(lines) + "\n"


def record_from_decision(atom: dict[str, Any], decision: ReviewDecision) -> dict[str, Any]:
    return {
        "atom_id": atom["atom_id"],
        "primary_angle": decision.primary_angle,
        "secondary_angles": decision.secondary_angles,
        "normalized_rule_text": normalized_rule_text(atom),
        "classification_rationale": decision.rationale,
        "classifier_version": CLASSIFIER_VERSION,
        "confidence": round(decision.confidence, 3),
        "review_stage": decision.review_stage,
        "excluded_from_l2": decision.excluded_from_l2,
        "meta_kind": decision.meta_kind,
    }


def build_classification_report(
    classified: list[dict[str, Any]],
    atoms_by_id: dict[str, dict[str, Any]],
    score_maps: dict[str, dict[str, float]],
) -> str:
    non_meta = [item for item in classified if item["primary_angle"] != META_PRIMARY_ANGLE]
    meta = [item for item in classified if item["primary_angle"] == META_PRIMARY_ANGLE]
    counts = Counter(item["primary_angle"] for item in non_meta)
    stage_counts = Counter(item["review_stage"] for item in classified)
    confidence_bins = {
        ">= 0.90": 0,
        "0.75 - 0.899": 0,
        "0.60 - 0.749": 0,
        "< 0.60": 0,
    }
    for item in non_meta:
        confidence = item["confidence"]
        if confidence >= 0.90:
            confidence_bins[">= 0.90"] += 1
        elif confidence >= 0.75:
            confidence_bins["0.75 - 0.899"] += 1
        elif confidence >= 0.60:
            confidence_bins["0.60 - 0.749"] += 1
        else:
            confidence_bins["< 0.60"] += 1

    low_confidence = sorted(
        [item for item in non_meta if item["confidence"] < 0.60],
        key=lambda item: item["confidence"],
    )[:80]
    low_conf_by_family = Counter(atoms_by_id[item["atom_id"]]["source_family"] for item in non_meta if item["confidence"] < 0.60)
    target_low = (confidence_bins["< 0.60"] / max(1, len(non_meta))) * 100
    target_high = ((confidence_bins[">= 0.90"] + confidence_bins["0.75 - 0.899"]) / max(1, len(non_meta))) * 100

    lines = [
        "# Classification Report",
        "",
        f"- Classified atoms: {len(classified)}",
        f"- L2-eligible atoms: {len(non_meta)}",
        f"- Meta-excluded atoms: {len(meta)}",
        f"- Classifier version: `{CLASSIFIER_VERSION}`",
        "",
        "## Review Stage Counts",
        "",
        "| Stage | Count |",
        "|---|---:|",
    ]
    for stage, count in sorted(stage_counts.items()):
        lines.append(f"| `{stage}` | {count} |")

    lines.extend(
        [
            "",
            "## Primary Angle Counts",
            "",
            "| Angle | Count |",
            "|---|---:|",
        ]
    )
    for spec in ANGLE_SPECS:
        lines.append(f"| `{spec.slug}` | {counts.get(spec.slug, 0)} |")

    lines.extend(
        [
            "",
            "## Confidence Distribution",
            "",
            "| Bucket | Count |",
            "|---|---:|",
        ]
    )
    for label, count in confidence_bins.items():
        lines.append(f"| {label} | {count} |")

    lines.extend(
        [
            "",
            "## Target Check",
            "",
            f"- `< 0.60` share: {target_low:.2f}%",
            f"- `>= 0.75` share: {target_high:.2f}%",
            "",
            "## Low-Confidence Samples",
            "",
        ]
    )
    if not low_confidence:
        lines.append("No non-meta atom fell below the low-confidence threshold.")
    else:
        for item in low_confidence:
            atom = atoms_by_id[item["atom_id"]]
            score_map = score_maps[item["atom_id"]]
            top_competitors = sorted(score_map.items(), key=lambda pair: pair[1], reverse=True)[:4]
            competitor_text = ", ".join(f"{slug}={score:.1f}" for slug, score in top_competitors if score > 0)
            lines.append(
                f"- `{item['atom_id']}` `{item['primary_angle']}` conf={item['confidence']:.3f} "
                f"[{atom['source_family']}:{atom['source_path']}:{atom['start_line']}]"
            )
            lines.append(f"  stage: {item['review_stage']}")
            lines.append(f"  excerpt: {truncate(atom_plain_text(atom), 200)}")
            lines.append(f"  scores: {competitor_text or 'no strong matches'}")

    lines.extend(
        [
            "",
            "## Low-Confidence By Source Family",
            "",
            "| Source Family | Count |",
            "|---|---:|",
        ]
    )
    for family, count in low_conf_by_family.most_common():
        lines.append(f"| `{family}` | {count} |")
    lines.append("")
    return "\n".join(lines) + "\n"


def build_audit_samples(
    classified: list[dict[str, Any]],
    atoms_by_id: dict[str, dict[str, Any]],
    l1_root: Path,
) -> None:
    audit_root = l1_root / "audit_samples"
    summary_lines = [
        "# Manual Audit Samples",
        "",
        "Each file contains up to 30 deterministic sample atoms for a single angle.",
        "",
    ]
    by_angle: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in classified:
        if record["primary_angle"] == META_PRIMARY_ANGLE:
            continue
        by_angle[record["primary_angle"]].append(record)

    for spec in ANGLE_SPECS:
        records = sorted(
            by_angle.get(spec.slug, []),
            key=lambda item: (item["confidence"], stable_hash([item["atom_id"], spec.slug])),
        )
        if len(records) <= 30:
            chosen = records
        else:
            low = records[:15]
            tail = records[15:]
            step = max(1, len(tail) // 15)
            chosen = low + [tail[index] for index in range(0, len(tail), step)][:15]
        sample_records = []
        for record in chosen:
            atom = atoms_by_id[record["atom_id"]]
            sample_records.append(
                {
                    "atom_id": record["atom_id"],
                    "primary_angle": record["primary_angle"],
                    "confidence": record["confidence"],
                    "review_stage": record["review_stage"],
                    "source_family": atom["source_family"],
                    "source_path": atom["source_path"],
                    "start_line": atom["start_line"],
                    "excerpt": truncate(atom_plain_text(atom), 220),
                }
            )
        filename = f"angle_{spec.angle_id:02d}_{spec.slug}.jsonl"
        write_jsonl(audit_root / filename, sample_records)
        summary_lines.append(f"- `{filename}`: {len(sample_records)} samples")
    summary_lines.append("")
    write_text(audit_root / "README.md", "\n".join(summary_lines))


def build_l1(dataset_root: Path) -> dict[str, Any]:
    l0_atoms = load_jsonl(dataset_root / "L0_archive/atoms.jsonl")
    atoms_by_id = {atom["atom_id"]: atom for atom in l0_atoms}

    preclassified: dict[str, ReviewDecision] = {}
    score_maps: dict[str, dict[str, float]] = {}
    classified: list[dict[str, Any]] = []

    for atom in l0_atoms:
        decision, score_map, _ = preclassify_rule_based(atom)
        preclassified[atom["atom_id"]] = decision
        score_maps[atom["atom_id"]] = score_map

    reviewed = llm_reclassify(l0_atoms, preclassified, score_maps)

    indexes: dict[str, list[dict[str, Any]]] = defaultdict(list)
    meta_records: list[dict[str, Any]] = []
    for atom in l0_atoms:
        atom_id = atom["atom_id"]
        decision = reviewed.get(atom_id, preclassified[atom_id])
        record = record_from_decision(atom, decision)
        classified.append(record)
        enriched = {
            **record,
            "source_family": atom["source_family"],
            "source_path": atom["source_path"],
            "start_line": atom["start_line"],
            "end_line": atom["end_line"],
            "native_kind": atom["native_kind"],
            "original_text": atom["original_text"],
        }
        if record["primary_angle"] == META_PRIMARY_ANGLE:
            meta_records.append(enriched)
        else:
            indexes[record["primary_angle"]].append(enriched)

    l1_root = dataset_root / "L1_classified"
    write_text(l1_root / "angle_spec.md", render_angle_spec_markdown())
    write_jsonl(l1_root / "classified_atoms.jsonl", classified)
    write_jsonl(l1_root / "meta_excluded_atoms.jsonl", meta_records)
    for spec in ANGLE_SPECS:
        path = l1_root / "angle_indexes" / f"angle_{spec.angle_id:02d}_{spec.slug}.jsonl"
        write_jsonl(path, indexes.get(spec.slug, []))
    build_audit_samples(classified, atoms_by_id, l1_root)
    write_text(
        l1_root / "classification_report.md",
        build_classification_report(classified, atoms_by_id, score_maps),
    )
    return {
        "classified_atom_count": len(classified),
        "l2_eligible_atom_count": sum(1 for item in classified if item["primary_angle"] != META_PRIMARY_ANGLE),
        "meta_atom_count": len(meta_records),
        "angle_count": len(ANGLE_SPECS),
    }
