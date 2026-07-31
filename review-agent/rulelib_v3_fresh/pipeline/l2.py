from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from .common import load_jsonl, normalize_space, stable_hash, tokenize, truncate, write_jsonl, write_text
from .constants import (
    ANGLE_BY_SLUG,
    ANGLE_SPECS,
    CONSOLIDATION_VERSION,
    L2_PILOT_ANGLES,
    L2_PILOT_THRESHOLD_GRID,
    L2_STAGE_A_THRESHOLD,
    L2_STAGE_B_PROPOSAL_HIGH,
    L2_STAGE_B_PROPOSAL_LOW,
    META_PRIMARY_ANGLE,
    SOURCE_PRIORITY,
)
from .l1 import atom_plain_text
from .l2_llm import OpenAIL2MergeReviewer

MUST_MARKERS = ("must", "must not", "required", "always", "never", "critical", "forbidden", "hard rule")
SHOULD_MARKERS = ("should", "prefer", "avoid", "recommended", "encouraged", "keep", "generally", "usually")
MAY_MARKERS = ("may", "can", "acceptable", "option", "consider", "welcome")
NEGATIVE_MARKERS = ("do not", "don't", "must not", "avoid", "forbidden", "never", "cannot")
POSITIVE_MARKERS = ("prefer", "use ", "keep ", "add ", "write ", "put ", "provide ", "land ", "enforce ", "group ")
GENERIC_PREFIXES = {
    "rule",
    "rules",
    "key points",
    "pattern",
    "patterns",
    "example",
    "examples",
    "good",
    "bad",
    "official lean convention",
    "official convention",
    "experience rules",
    "quick checklist",
    "essential rules",
    "check for violations",
}
SCOPE_PRIORITY = {
    "general": 0,
    "naming": 3,
    "module": 3,
    "documentation": 3,
    "statement": 4,
    "definition": 4,
    "instance": 4,
    "notation": 4,
    "proof": 4,
    "rewrite": 4,
    "tactic": 4,
    "bridge": 4,
    "tooling": 4,
    "review_process": 3,
    "formatting": 3,
}
SEVERITY_RANK = {"may": 0, "should": 1, "must": 2}
L2_GENERIC_TOKENS = {
    "add",
    "after",
    "always",
    "before",
    "can",
    "chang",
    "change",
    "changes",
    "do",
    "explicit",
    "first",
    "follow",
    "general",
    "generally",
    "keep",
    "may",
    "must",
    "need",
    "never",
    "new",
    "not",
    "only",
    "prefer",
    "recommended",
    "should",
    "than",
    "then",
    "they",
    "usually",
    "was",
}
LOW_SIGNAL_TOKENS = {
    "align",
    "convention",
    "current",
    "declaration",
    "documentation",
    "each",
    "edit",
    "entry",
    "format",
    "lean",
    "line",
    "mapping",
    "mathlib",
    "metadata",
    "name",
    "note",
    "one",
    "standard",
    "statement",
    "style",
    "using",
}
ANGLE_GENERIC_TOKENS = {
    "review_process_and_compatibility": {
        "align",
        "comment",
        "commit",
        "file",
        "fil",
        "lean",
        "merge",
        "note",
        "port",
        "porting",
        "pr",
        "prs",
        "reference",
        "review",
        "reviewer",
        "source",
    },
    "formatting_and_readability": {
        "aligned",
        "block",
        "declaration",
        "lin",
        "line",
        "proof",
        "same",
        "style",
    },
}
ANGLE_CONCEPT_PATTERNS = {
    "formatting_and_readability": (
        ("line_length", (r"line length", r"100 characters?", r"100-char", r"≤\s*100")),
        ("blank_line", (r"blank line", r"empty line", r"empty lines")),
        ("indentation", (r"indent", r"indentation", r"flush[- ]left", r"left[- ]aligned")),
        ("by_block", (r"\bby\b", r"tactic mode")),
        ("calc_block", (r"\bcalc\b",)),
        ("struct_field", (r"struct field", r"anonymous struct", r"⟨\{")),
        ("semicolon_tactic", (r"; in tactic", r"semicolon")),
        ("trailing_colon", (r"trailing :", r"leading :", r"break at :")),
        ("docstring_wrap", (r"docstring wrapping", r"wrap docstring")),
    ),
    "review_process_and_compatibility": (
        ("ci", (r"\bci\b", r"continuous integration")),
        ("porting_note", (r"porting note",)),
        ("align_import", (r"#align_import",)),
        ("align_entry", (r"#align(?!_import)",)),
        ("noalign", (r"#noalign", r"no[- ]align")),
        ("forward_port", (r"forward[- ]port",)),
        ("commit_message", (r"commit message", r"commit messages")),
        ("deprecated_alias", (r"@\[\s*deprecated", r"deprecated alias", r"alias.*deprecated", r"deprecated.*alias")),
        ("rename_only", (r"rename-only", r"pure rename", r"rename-heavy", r"\brename\b", r"\brenames\b")),
        ("scope_control", (r"unrelated", r"orthogonal refactor", r"cosmetic churn", r"scope creep", r"split .*pr")),
        ("compatibility_bridge", (r"compatibility", r"transitional alias", r"deprecated bridge", r"migration window")),
        ("issue_reference", (r"issue number", r"original .*pr number", r"reference the related issue")),
        ("benchmark", (r"benchmark",)),
        ("doc_comment", (r"doc comment", r"documentation", r"docstring")),
        ("review_label", (r"label",)),
        ("workaround", (r"workaround", r"temporary", r"follow-up")),
        ("pure_port", (r"pure port", r"porting prs?: pure porting only", r"porting pr")),
        ("simp_attr", (r"@\[\s*simp", r"\bsimp\b")),
    ),
}
REFERENCE_SUFFIX_RE = re.compile(r"\s+Reference\s*(\([^)]*\))?\s*:?\s*$", re.IGNORECASE)
BATCH_PREFIX_RE = re.compile(r"^Batch\s+\d+\s+Signals:\s*", re.IGNORECASE)


@dataclass
class JoinedRecord:
    atom_id: str
    source_family: str
    source_path: str
    start_line: int
    end_line: int
    original_text: str
    plain_text: str
    headings: list[str]
    primary_angle: str
    secondary_angles: list[str]
    normalized_rule_text: str
    classification_rationale: str
    classifier_version: str
    confidence: float
    severity: str
    scope: str
    statement_full: str
    statement_core: str
    tokens: tuple[str, ...]
    bigrams: tuple[str, ...]


@dataclass
class Cluster:
    cluster_id: str
    angle: str
    representative: JoinedRecord
    items: list[JoinedRecord] = field(default_factory=list)
    merge_reasons: list[str] = field(default_factory=list)
    statement_override: str | None = None
    llm_notes: list[str] = field(default_factory=list)
    conflict_cluster_ids: set[str] = field(default_factory=set)

    def current_statement(self) -> str:
        return self.statement_override or self.representative.statement_full

    def current_core(self) -> str:
        return normalize_for_similarity(self.current_statement())

    def size(self) -> int:
        return len(self.items)


@dataclass
class CandidatePair:
    angle: str
    left_id: str
    right_id: str
    similarity: float


def infer_severity(text: str) -> str:
    lowered = text.lower()
    if any(marker in lowered for marker in MUST_MARKERS):
        return "must"
    if any(marker in lowered for marker in SHOULD_MARKERS):
        return "should"
    if any(marker in lowered for marker in MAY_MARKERS):
        return "may"
    return "should"


def infer_scope(text: str, angle: str | None = None) -> str:
    lowered = text.lower()
    if any(token in lowered for token in ("line length", "blank line", "indent", "spacing", "aligned", "100 characters")):
        return "formatting"
    if any(token in lowered for token in ("import", "module", "header", "file name", "file header", "namespace")):
        return "module"
    if any(token in lowered for token in ("docstring", "documentation", "comment", "references", "module docstring")):
        return "documentation"
    if any(token in lowered for token in ("name", "naming", "identifier", "_iff", "suffix", "prefix", "token")):
        return "naming"
    if any(token in lowered for token in ("instance", "typeclass", "coercion", "deriving", "infer_instance")):
        return "instance"
    if any(token in lowered for token in ("notation", "qualified", "dot notation", "syntax", "open ")):
        return "notation"
    if angle == "proof_structure_and_helper_lemmas" and any(
        token in lowered for token in ("proof", "helper lemma", "suffices", "case split", "calc", "element-chasing", "constructor")
    ):
        return "proof"
    if any(token in lowered for token in ("rewrite", "rw", "simp", "simpa", "unfold", "dsimp", "convert", "change")):
        return "rewrite"
    if any(token in lowered for token in ("tactic", "omega", "linarith", "ring", "norm_num", "positivity")):
        return "tactic"
    if any(token in lowered for token in ("proof", "helper lemma", "suffices", "case split", "calc", "element-chasing", "constructor")):
        return "proof"
    if any(token in lowered for token in ("bridge", "counterpart", "variant", "dual", "toxxx", "cross-reference", "zpow")):
        return "bridge"
    if any(token in lowered for token in ("search", "grep", "loogle", "leansearch", "#check", "diagnostic", "#print axioms")):
        return "tooling"
    if any(token in lowered for token in ("review", "reviewer", "pull request", "deprecated", "porting", "#align", "commit", "ci", "linter", "wip")):
        return "review_process"
    if any(token in lowered for token in ("defeq", "recursive", "inductive", "axiom", "noncomputable", "classical.choose")):
        return "definition"
    if any(token in lowered for token in ("theorem", "lemma", "statement", "hypothesis", "assumption", "general", "parameter", "binder")):
        return "statement"
    return "general"


def polarity(text: str) -> str:
    lowered = text.lower()
    if any(marker in lowered for marker in NEGATIVE_MARKERS):
        return "negative"
    if any(marker in lowered for marker in POSITIVE_MARKERS):
        return "positive"
    return "neutral"


def canonical_statement(record: JoinedRecord) -> str:
    statement = normalize_space(record.normalized_rule_text or record.plain_text)
    statement = BATCH_PREFIX_RE.sub("", statement)
    statement = REFERENCE_SUFFIX_RE.sub("", statement)
    if not statement:
        return "Preserve the source rule text."
    return statement[0].upper() + statement[1:]


def clean_heading(text: str) -> str:
    cleaned = normalize_space(text)
    cleaned = cleaned.lstrip("#").strip()
    cleaned = cleaned.split(".", 1)[-1].strip() if cleaned[:3].strip().isdigit() and "." in cleaned[:4] else cleaned
    return cleaned


def strip_heading_prefixes(text: str, headings: list[str]) -> str:
    lowered = text.lower()
    candidate = text
    for heading in sorted({clean_heading(item) for item in headings}, key=len, reverse=True):
        heading_lower = heading.lower()
        if candidate.lower().startswith(heading_lower):
            candidate = candidate[len(heading) :].lstrip(" :-")
    return candidate or text


def strip_generic_prefixes(text: str) -> str:
    candidate = text
    for _ in range(3):
        prefix, sep, remainder = candidate.partition(":")
        if not sep:
            break
        if normalize_space(prefix).lower() in GENERIC_PREFIXES and remainder.strip():
            candidate = remainder.strip()
            continue
        break
    return candidate


def normalize_for_similarity(text: str) -> str:
    lowered = normalize_space(text).lower()
    replacements = {
        "don't": "do not",
        "docstrings": "docstring",
        "docs": "documentation",
        "proofs": "proof",
        "theorems": "theorem",
        "lemmas": "lemma",
        "imports": "import",
        "reviewers": "reviewer",
        "renames": "rename",
        "declarations": "declaration",
        "declaration-shaped": "declaration",
        "prs": "pr",
    }
    for old, new in replacements.items():
        lowered = lowered.replace(old, new)
    return lowered


def extract_concepts(text: str, angle: str) -> tuple[str, ...]:
    lowered = normalize_for_similarity(text)
    concepts: list[str] = []
    for concept, patterns in ANGLE_CONCEPT_PATTERNS.get(angle, ()):
        if any(re.search(pattern, lowered) for pattern in patterns):
            concepts.append(concept)
    return tuple(concepts)


def record_tokens(text: str, angle: str) -> tuple[str, ...]:
    raw_tokens = []
    angle_specific = ANGLE_GENERIC_TOKENS.get(angle, set())
    for token in tokenize(text):
        if len(token) <= 2:
            continue
        if token in L2_GENERIC_TOKENS or token in angle_specific:
            continue
        raw_tokens.append(token)
    raw_tokens.extend(extract_concepts(text, angle))
    deduped = []
    seen: set[str] = set()
    for token in raw_tokens:
        if token and token not in seen:
            deduped.append(token)
            seen.add(token)
    return tuple(deduped)


def record_bigrams(tokens: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(f"{tokens[index]} {tokens[index + 1]}" for index in range(len(tokens) - 1))


def text_features(text: str, angle: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    tokens = record_tokens(text, angle)
    return tokens, record_bigrams(tokens)


def build_statement_core(statement: str, headings: list[str]) -> str:
    without_heading = strip_heading_prefixes(statement, headings)
    stripped = strip_generic_prefixes(without_heading)
    return normalize_for_similarity(stripped or statement)


def source_rank(record: JoinedRecord) -> tuple[int, int, float, int]:
    imperative_bonus = 1 if polarity(record.statement_full) != "neutral" else 0
    return (
        SOURCE_PRIORITY.get(record.source_family, 0),
        imperative_bonus,
        record.confidence,
        -len(record.statement_full),
    )


def build_angle_term_weights(records: list[JoinedRecord]) -> dict[str, dict[str, float]]:
    by_angle: dict[str, list[JoinedRecord]] = defaultdict(list)
    for record in records:
        by_angle[record.primary_angle].append(record)
    weights: dict[str, dict[str, float]] = {}
    for angle, bucket in by_angle.items():
        df = Counter(term for record in bucket for term in set(record.tokens))
        total = max(1, len(bucket))
        weights[angle] = {
            term: min(4.0, 0.8 + math.log(1 + (total / freq)))
            for term, freq in df.items()
            if freq > 0
        }
    return weights


def lexical_similarity(
    left: JoinedRecord | Cluster,
    right: JoinedRecord | Cluster,
    angle_weights: dict[str, float] | None = None,
) -> float:
    left_tokens_tuple, left_bigrams_tuple = (
        (left.tokens, left.bigrams) if isinstance(left, JoinedRecord) else text_features(left.current_core(), left.angle)
    )
    right_tokens_tuple, right_bigrams_tuple = (
        (right.tokens, right.bigrams) if isinstance(right, JoinedRecord) else text_features(right.current_core(), right.angle)
    )
    left_tokens = set(left_tokens_tuple)
    right_tokens = set(right_tokens_tuple)
    if not left_tokens or not right_tokens:
        return 0.0
    shared_tokens = left_tokens & right_tokens
    if not shared_tokens:
        return 0.0
    weight = angle_weights.get if angle_weights is not None else (lambda token, default=1.0: 1.0)
    inter_weight = sum(weight(token, 1.0) for token in shared_tokens)
    union_weight = sum(weight(token, 1.0) for token in (left_tokens | right_tokens))
    min_side_weight = min(
        sum(weight(token, 1.0) for token in left_tokens),
        sum(weight(token, 1.0) for token in right_tokens),
    )
    inter = len(shared_tokens)
    jaccard = inter_weight / max(union_weight, 1e-6)
    overlap = inter_weight / max(min_side_weight, 1e-6)

    left_bigrams = set(left_bigrams_tuple)
    right_bigrams = set(right_bigrams_tuple)
    if left_bigrams and right_bigrams:
        bi_inter = len(left_bigrams & right_bigrams)
        bigram_score = (2 * bi_inter) / (len(left_bigrams) + len(right_bigrams))
    else:
        bi_inter = 0
        bigram_score = 0.0

    left_text = left.statement_core if isinstance(left, JoinedRecord) else left.current_core()
    right_text = right.statement_core if isinstance(right, JoinedRecord) else right.current_core()
    subset = 1.0 if left_tokens.issubset(right_tokens) or right_tokens.issubset(left_tokens) else 0.0
    containment = 1.0 if left_text in right_text or right_text in left_text else 0.0
    shared_concepts = {token for token in shared_tokens if "_" in token}
    informative_shared = {token for token in shared_tokens if token not in LOW_SIGNAL_TOKENS and token not in shared_concepts}
    if not informative_shared:
        if not shared_concepts:
            return 0.0
        if len(shared_concepts) == 1 and bi_inter == 0 and inter <= 2:
            sequence_probe = SequenceMatcher(None, left_text, right_text).ratio()
            if sequence_probe < 0.58 and containment == 0.0:
                return 0.0
    if overlap < 0.18 and jaccard < 0.10 and bigram_score == 0.0 and containment == 0.0:
        sequence = 0.0
    else:
        sequence = SequenceMatcher(None, left_text, right_text).ratio()
    phrase_bonus = 0.0
    if bi_inter >= 1:
        phrase_bonus += 0.07
    if bi_inter >= 2:
        phrase_bonus += 0.05
    if inter >= 3:
        phrase_bonus += 0.04
    if overlap >= 0.50:
        phrase_bonus += 0.05
    if any(token.endswith("_note") or token in {"align_entry", "align_import", "line_length", "deprecated_alias"} for token in shared_tokens):
        phrase_bonus += 0.08
    return min(
        1.0,
        0.28 * jaccard
        + 0.24 * overlap
        + 0.18 * bigram_score
        + 0.12 * sequence
        + 0.08 * subset
        + 0.06 * containment
        + phrase_bonus,
    )


def record_to_cluster_similarity(
    record: JoinedRecord,
    cluster: Cluster,
    angle_weights: dict[str, float] | None = None,
) -> float:
    score = lexical_similarity(record, cluster.representative, angle_weights=angle_weights)
    record_polarity = polarity(record.statement_full)
    cluster_polarity = polarity(cluster.current_statement())
    if (
        record_polarity != "neutral"
        and cluster_polarity != "neutral"
        and record_polarity != cluster_polarity
    ):
        shared_tokens = set(record.tokens) & set(cluster.representative.tokens)
        shared_concepts = {token for token in shared_tokens if "_" in token}
        if shared_concepts or len(shared_tokens) >= 2:
            return min(score, 0.08)
    if record.headings and cluster.representative.headings and clean_heading(record.headings[-1]) == clean_heading(cluster.representative.headings[-1]):
        score += 0.04
    if record.scope == cluster.representative.scope:
        score += 0.02
    if record.severity == cluster.representative.severity:
        score += 0.01
    return min(1.0, score)


def cluster_similarity(left: Cluster, right: Cluster, angle_weights: dict[str, float] | None = None) -> float:
    score = lexical_similarity(left.representative, right.representative, angle_weights=angle_weights)
    if clean_heading(left.representative.headings[-1]) == clean_heading(right.representative.headings[-1]) if left.representative.headings and right.representative.headings else False:
        score += 0.04
    return min(1.0, score)


def choose_examples(items: list[JoinedRecord], desired_polarity: str) -> list[dict[str, Any]]:
    examples: list[dict[str, Any]] = []
    ordered = sorted(items, key=source_rank, reverse=True)
    for item in ordered:
        excerpt = truncate(item.plain_text, 180)
        if not excerpt:
            continue
        item_polarity = polarity(excerpt)
        if desired_polarity == "positive" and item_polarity not in {"positive", "neutral"}:
            continue
        if desired_polarity == "negative" and item_polarity != "negative":
            continue
        examples.append({"atom_id": item.atom_id, "source_path": item.source_path, "excerpt": excerpt})
        if len(examples) == 3:
            break
    return examples


def build_joined_records(dataset_root: Path) -> list[JoinedRecord]:
    atoms_by_id = {atom["atom_id"]: atom for atom in load_jsonl(dataset_root / "L0_archive/atoms.jsonl")}
    classified = load_jsonl(dataset_root / "L1_classified/classified_atoms.jsonl")
    joined: list[JoinedRecord] = []
    for item in classified:
        if item.get("excluded_from_l2") or item["primary_angle"] == META_PRIMARY_ANGLE:
            continue
        atom = atoms_by_id[item["atom_id"]]
        plain = atom_plain_text(atom)
        headings = [normalize_space(str(h)) for h in atom.get("native_context", {}).get("headings", []) if normalize_space(str(h))]
        statement_full = canonical_statement(
            JoinedRecord(
                atom_id=item["atom_id"],
                source_family=atom["source_family"],
                source_path=atom["source_path"],
                start_line=atom["start_line"],
                end_line=atom["end_line"],
                original_text=atom["original_text"],
                plain_text=plain,
                headings=headings,
                primary_angle=item["primary_angle"],
                secondary_angles=item["secondary_angles"],
                normalized_rule_text=item["normalized_rule_text"],
                classification_rationale=item["classification_rationale"],
                classifier_version=item["classifier_version"],
                confidence=item["confidence"],
                severity=infer_severity(plain),
                scope=infer_scope(plain, item["primary_angle"]),
                statement_full="",
                statement_core="",
                tokens=(),
                bigrams=(),
            )
        )
        statement_core = build_statement_core(statement_full, headings)
        tokens = record_tokens(statement_core, item["primary_angle"])
        joined.append(
            JoinedRecord(
                atom_id=item["atom_id"],
                source_family=atom["source_family"],
                source_path=atom["source_path"],
                start_line=atom["start_line"],
                end_line=atom["end_line"],
                original_text=atom["original_text"],
                plain_text=plain,
                headings=headings,
                primary_angle=item["primary_angle"],
                secondary_angles=item["secondary_angles"],
                normalized_rule_text=item["normalized_rule_text"],
                classification_rationale=item["classification_rationale"],
                classifier_version=item["classifier_version"],
                confidence=item["confidence"],
                severity=infer_severity(plain),
                scope=infer_scope(plain, item["primary_angle"]),
                statement_full=statement_full,
                statement_core=statement_core,
                tokens=tokens,
                bigrams=record_bigrams(tokens),
            )
        )
    return joined


def cluster_records(
    records: list[JoinedRecord],
    stage_a_threshold: float = L2_STAGE_A_THRESHOLD,
    only_angles: set[str] | None = None,
) -> list[Cluster]:
    buckets: dict[str, list[JoinedRecord]] = defaultdict(list)
    for record in records:
        if only_angles is None or record.primary_angle in only_angles:
            buckets[record.primary_angle].append(record)

    clusters: list[Cluster] = []
    for angle, bucket in buckets.items():
        ordered = sorted(bucket, key=source_rank, reverse=True)
        angle_weights = build_angle_term_weights(bucket).get(angle, {})
        angle_clusters: list[Cluster] = []
        token_index: dict[str, set[int]] = defaultdict(set)
        for record in ordered:
            best_cluster: Cluster | None = None
            best_score = 0.0
            candidate_indices: set[int] = set()
            informative_tokens = sorted(
                record.tokens,
                key=lambda token: (angle_weights.get(token, 1.0), len(token), token),
                reverse=True,
            )[:12]
            for token in informative_tokens:
                candidate_indices.update(token_index.get(token, set()))
            for cluster_index in sorted(candidate_indices):
                cluster = angle_clusters[cluster_index]
                score = record_to_cluster_similarity(record, cluster, angle_weights=angle_weights)
                if score > best_score:
                    best_cluster = cluster
                    best_score = score
            if best_cluster is not None and best_score >= stage_a_threshold:
                best_cluster.items.append(record)
                best_cluster.merge_reasons.append(
                    f"stage_a merge atom={record.atom_id} into {best_cluster.cluster_id} similarity={best_score:.3f}"
                )
                if source_rank(record) > source_rank(best_cluster.representative):
                    best_cluster.representative = record
                continue
            cluster_id = f"cluster_{stable_hash([angle, record.atom_id], length=14)}"
            angle_clusters.append(
                Cluster(
                    cluster_id=cluster_id,
                    angle=angle,
                    representative=record,
                    items=[record],
                    merge_reasons=[f"stage_a seed atom={record.atom_id}"],
                )
            )
            new_index = len(angle_clusters) - 1
            for token in informative_tokens:
                token_index[token].add(new_index)
        clusters.extend(angle_clusters)
    return clusters


def representative_sort_key(cluster: Cluster) -> tuple[int, int, float, int]:
    return source_rank(cluster.representative)


def merge_clusters(primary: Cluster, secondary: Cluster, merged_statement: str | None, reason: str) -> Cluster:
    primary.items.extend(secondary.items)
    primary.merge_reasons.extend(secondary.merge_reasons)
    primary.merge_reasons.append(reason)
    primary.llm_notes.extend(secondary.llm_notes)
    if merged_statement:
        primary.statement_override = normalize_space(merged_statement)
    if representative_sort_key(secondary) > representative_sort_key(primary):
        primary.representative = secondary.representative
    primary.conflict_cluster_ids.update(secondary.conflict_cluster_ids)
    primary.conflict_cluster_ids.discard(primary.cluster_id)
    return primary


def collect_stage_b_candidates(clusters: list[Cluster]) -> list[CandidatePair]:
    by_angle: dict[str, list[Cluster]] = defaultdict(list)
    for cluster in clusters:
        by_angle[cluster.angle].append(cluster)
    candidates: list[CandidatePair] = []
    for angle, angle_clusters in by_angle.items():
        angle_weights = build_angle_term_weights([item for cluster in angle_clusters for item in cluster.items]).get(angle, {})
        for index, left in enumerate(angle_clusters):
            for right in angle_clusters[index + 1 :]:
                score = cluster_similarity(left, right, angle_weights=angle_weights)
                if L2_STAGE_B_PROPOSAL_LOW <= score < L2_STAGE_B_PROPOSAL_HIGH:
                    candidates.append(CandidatePair(angle=angle, left_id=left.cluster_id, right_id=right.cluster_id, similarity=score))
    candidates.sort(key=lambda item: (item.angle, -item.similarity, item.left_id, item.right_id))
    return candidates


def run_stage_b_llm(clusters: list[Cluster]) -> tuple[list[Cluster], list[dict[str, Any]], dict[str, Any]]:
    reviewer = OpenAIL2MergeReviewer()
    if not reviewer.available:
        return clusters, [], {"available": False, "status": "skipped_no_api_key", "candidate_count": 0}

    audits: list[dict[str, Any]] = []
    candidates = collect_stage_b_candidates(clusters)
    cluster_map = {cluster.cluster_id: cluster for cluster in clusters}
    absorbed_into: dict[str, str] = {}

    def resolve(cluster_id: str) -> str:
        while cluster_id in absorbed_into:
            cluster_id = absorbed_into[cluster_id]
        return cluster_id

    for candidate in candidates:
        left_id = resolve(candidate.left_id)
        right_id = resolve(candidate.right_id)
        if left_id == right_id:
            continue
        left = cluster_map[left_id]
        right = cluster_map[right_id]
        decision = reviewer.review(candidate.angle, left.current_statement(), right.current_statement())
        if decision is None:
            audits.append(
                {
                    "stage": "stage_b",
                    "angle": candidate.angle,
                    "left_cluster_id": left_id,
                    "right_cluster_id": right_id,
                    "similarity": round(candidate.similarity, 3),
                    "status": "llm_error",
                }
            )
            continue
        audit_entry = {
            "stage": "stage_b",
            "angle": candidate.angle,
            "left_cluster_id": left_id,
            "right_cluster_id": right_id,
            "similarity": round(candidate.similarity, 3),
            "status": "llm_proposed",
            "action": decision.action,
            "reason": decision.reason,
        }
        if decision.action == "merge":
            primary, secondary = (left, right) if representative_sort_key(left) >= representative_sort_key(right) else (right, left)
            merge_clusters(
                primary,
                secondary,
                decision.merged_statement,
                reason=f"stage_b llm merge {secondary.cluster_id} -> {primary.cluster_id}: {decision.reason}",
            )
            absorbed_into[secondary.cluster_id] = primary.cluster_id
            audit_entry["merged_statement"] = decision.merged_statement
        elif decision.action == "conflict":
            left.conflict_cluster_ids.add(right.cluster_id)
            right.conflict_cluster_ids.add(left.cluster_id)
        audits.append(audit_entry)

    final_clusters = []
    for cluster in clusters:
        if cluster.cluster_id in absorbed_into:
            continue
        cluster.conflict_cluster_ids = {resolve(cluster_id) for cluster_id in cluster.conflict_cluster_ids if resolve(cluster_id) != cluster.cluster_id}
        final_clusters.append(cluster)
    return final_clusters, audits, {
        "available": True,
        "status": "applied",
        "candidate_count": len(candidates),
    }


def detect_conflicts(clusters: list[Cluster]) -> int:
    by_angle: dict[str, list[Cluster]] = defaultdict(list)
    for cluster in clusters:
        by_angle[cluster.angle].append(cluster)
    conflict_count = 0
    for angle, angle_clusters in by_angle.items():
        angle_weights = build_angle_term_weights([item for cluster in angle_clusters for item in cluster.items]).get(angle, {})
        prepared = [
            (cluster, set(record_tokens(cluster.current_core(), angle)), polarity(cluster.current_statement()))
            for cluster in angle_clusters
        ]
        for index, (left, left_tokens, left_polarity) in enumerate(prepared):
            if not left_tokens or left_polarity == "neutral":
                continue
            for right, right_tokens, right_polarity in prepared[index + 1 :]:
                if not right_tokens or right_polarity == "neutral" or left_polarity == right_polarity:
                    continue
                shared_tokens = left_tokens & right_tokens
                shared_concepts = {token for token in shared_tokens if "_" in token}
                inter = len(shared_tokens)
                overlap = inter / min(len(left_tokens), len(right_tokens))
                sim = cluster_similarity(left, right, angle_weights=angle_weights)
                if (shared_concepts and sim >= 0.16) or (overlap >= 0.35 and sim >= 0.28):
                    if right.cluster_id not in left.conflict_cluster_ids:
                        left.conflict_cluster_ids.add(right.cluster_id)
                        right.conflict_cluster_ids.add(left.cluster_id)
                        conflict_count += 1
    return conflict_count


def strictest_severity(items: list[JoinedRecord]) -> str:
    return max((item.severity for item in items), key=lambda severity: SEVERITY_RANK.get(severity, -1))


def dominant_scope(cluster: Cluster) -> str:
    counts = Counter(item.scope for item in cluster.items)
    representative_scope = cluster.representative.scope
    return max(
        counts,
        key=lambda scope: (
            counts[scope],
            SCOPE_PRIORITY.get(scope, 0),
            1 if scope == representative_scope else 0,
            scope,
        ),
    )


def infer_group_id(cluster: Cluster) -> str | None:
    if cluster.angle != "review_process_and_compatibility":
        return None
    concept_counts: Counter[str] = Counter()
    for item in cluster.items:
        concept_counts.update(extract_concepts(item.statement_full, cluster.angle))
        concept_counts.update(extract_concepts(item.plain_text, cluster.angle))
    concept_counts.update(extract_concepts(cluster.current_statement(), cluster.angle))
    if not concept_counts:
        return None
    concept = max(concept_counts, key=lambda name: (concept_counts[name], len(name), name))
    return f"{cluster.angle}:{concept}"


def stage_a_statement(cluster: Cluster) -> str:
    statement = cluster.current_statement()
    return statement[0].upper() + statement[1:] if statement else "Preserve the source rule text."


def cluster_to_rule(cluster: Cluster) -> tuple[dict[str, Any], dict[str, Any]]:
    statement = stage_a_statement(cluster)
    severity = strictest_severity(cluster.items)
    scope = dominant_scope(cluster)
    group_id = infer_group_id(cluster)
    provenance = [item.atom_id for item in cluster.items]
    source_families = sorted({item.source_family for item in cluster.items})
    rule_id = stable_hash([cluster.angle, statement, "|".join(sorted(provenance))], length=18)
    rationale = (
        f"Merged {len(provenance)} provenance atoms across {len(source_families)} source family"
        f"{'ies' if len(source_families) != 1 else ''}: {', '.join(source_families)}."
    )
    rule = {
        "rule_id": rule_id,
        "angle": cluster.angle,
        "statement": statement,
        "rationale": rationale,
        "examples_positive": choose_examples(cluster.items, "positive"),
        "examples_negative": choose_examples(cluster.items, "negative"),
        "provenance": provenance,
        "conflicts_with": [],
        "severity": severity,
        "scope": scope,
        "group_id": group_id,
        "consolidation_version": CONSOLIDATION_VERSION,
    }
    audit = {
        "stage": "finalize",
        "cluster_id": cluster.cluster_id,
        "rule_id": rule_id,
        "angle": cluster.angle,
        "statement": statement,
        "severity": severity,
        "scope": scope,
        "group_id": group_id,
        "atom_ids": provenance,
        "source_families": source_families,
        "merge_reasons": cluster.merge_reasons,
        "llm_notes": cluster.llm_notes,
        "status": "finalized",
    }
    return rule, audit


def apply_cluster_conflicts_to_rules(clusters: list[Cluster], rules: list[dict[str, Any]]) -> int:
    rule_id_by_cluster = {cluster.cluster_id: rule["rule_id"] for cluster, rule in zip(clusters, rules)}
    conflict_pairs = 0
    rule_map = {rule["rule_id"]: rule for rule in rules}
    for cluster in clusters:
        left_rule = rule_map[rule_id_by_cluster[cluster.cluster_id]]
        for other_cluster_id in sorted(cluster.conflict_cluster_ids):
            right_rule_id = rule_id_by_cluster.get(other_cluster_id)
            if not right_rule_id or right_rule_id == left_rule["rule_id"]:
                continue
            if right_rule_id not in left_rule["conflicts_with"]:
                left_rule["conflicts_with"].append(right_rule_id)
                conflict_pairs += 1
    for rule in rules:
        rule["conflicts_with"].sort()
    return conflict_pairs // 2


def render_rulebook(angle_slug: str, rules: list[dict[str, Any]]) -> str:
    spec = ANGLE_BY_SLUG[angle_slug]
    lines = [
        f"# Angle {spec.angle_id:02d} Rulebook — {spec.title}",
        "",
        f"Frozen output from `{CONSOLIDATION_VERSION}`.",
        "",
    ]
    ordered = sorted(
        rules,
        key=lambda rule: (
            SEVERITY_RANK.get(rule["severity"], -1),
            len(rule["provenance"]),
            rule["statement"],
        ),
        reverse=True,
    )
    if not ordered:
        lines.append("No rules were consolidated for this angle.")
        lines.append("")
        return "\n".join(lines) + "\n"
    for rule in ordered:
        lines.append(f"## {rule['rule_id']} — {rule['statement']}")
        lines.append("")
        lines.append(f"- Severity: `{rule['severity']}`")
        lines.append(f"- Scope: `{rule['scope']}`")
        lines.append(f"- Provenance atoms: {len(rule['provenance'])}")
        if rule["conflicts_with"]:
            lines.append(f"- Conflicts: {', '.join(f'`{item}`' for item in rule['conflicts_with'])}")
        else:
            lines.append("- Conflicts: none")
        lines.append(f"- Rationale: {rule['rationale']}")
        if rule["examples_positive"]:
            lines.append("- Positive examples:")
            for example in rule["examples_positive"]:
                lines.append(f"  - `{example['atom_id']}` {example['excerpt']}")
        if rule["examples_negative"]:
            lines.append("- Negative examples:")
            for example in rule["examples_negative"]:
                lines.append(f"  - `{example['atom_id']}` {example['excerpt']}")
        lines.append("")
    return "\n".join(lines) + "\n"


def render_consolidation_report(
    before_counts: Counter[str],
    rules: list[dict[str, Any]],
    conflict_pair_count: int,
    llm_summary: dict[str, Any],
) -> str:
    after_counts = Counter(rule["angle"] for rule in rules)
    avg_prov = sum(len(rule["provenance"]) for rule in rules) / max(1, len(rules))
    lines = [
        "# Consolidation Report",
        "",
        f"- Consolidation version: `{CONSOLIDATION_VERSION}`",
        f"- Input atoms (L2-eligible): {sum(before_counts.values())}",
        f"- Output rules: {len(rules)}",
        f"- Average provenance atoms per rule: {avg_prov:.3f}",
        f"- Conflict pairs: {conflict_pair_count}",
        f"- Stage B LLM: {llm_summary['status']}",
        "",
        "## Per-Angle Counts",
        "",
        "| Angle | Before | After | Merge Rate | Avg Provenance |",
        "|---|---:|---:|---:|---:|",
    ]
    for spec in ANGLE_SPECS:
        before = before_counts.get(spec.slug, 0)
        angle_rules = [rule for rule in rules if rule["angle"] == spec.slug]
        after = len(angle_rules)
        merge_rate = 0.0 if before == 0 else 100 * (1 - (after / before))
        angle_avg = 0.0 if after == 0 else sum(len(rule["provenance"]) for rule in angle_rules) / after
        lines.append(f"| `{spec.slug}` | {before} | {after} | {merge_rate:.1f}% | {angle_avg:.2f} |")
    lines.append("")
    return "\n".join(lines) + "\n"


def render_pilot_report(records: list[JoinedRecord], chosen_threshold: float) -> str:
    pilot_angles = set(L2_PILOT_ANGLES)
    pilot_records = [record for record in records if record.primary_angle in pilot_angles]
    before_counts = Counter(record.primary_angle for record in pilot_records)
    lines = [
        "# Pilot Calibration Report",
        "",
        f"- Pilot angles: {', '.join(L2_PILOT_ANGLES)}",
        f"- Chosen Stage A threshold: {chosen_threshold:.2f}",
        "",
        "## Threshold Grid",
        "",
        "| Angle | Threshold | Before | Clusters | Avg Cluster Size |",
        "|---|---:|---:|---:|---:|",
    ]
    for threshold in L2_PILOT_THRESHOLD_GRID:
        clusters = cluster_records(pilot_records, stage_a_threshold=threshold, only_angles=pilot_angles)
        by_angle: dict[str, list[Cluster]] = defaultdict(list)
        for cluster in clusters:
            by_angle[cluster.angle].append(cluster)
        for angle in L2_PILOT_ANGLES:
            angle_clusters = by_angle.get(angle, [])
            cluster_count = len(angle_clusters)
            before = before_counts.get(angle, 0)
            avg_size = 0.0 if cluster_count == 0 else before / cluster_count
            lines.append(f"| `{angle}` | {threshold:.2f} | {before} | {cluster_count} | {avg_size:.2f} |")
    lines.append("")

    chosen_clusters = cluster_records(pilot_records, stage_a_threshold=chosen_threshold, only_angles=pilot_angles)
    by_angle: dict[str, list[Cluster]] = defaultdict(list)
    for cluster in chosen_clusters:
        by_angle[cluster.angle].append(cluster)
    for angle in L2_PILOT_ANGLES:
        lines.append(f"## {angle}")
        lines.append("")
        clusters = sorted(by_angle.get(angle, []), key=lambda cluster: (cluster.size(), cluster.current_statement()), reverse=True)
        lines.append(f"- Before: {before_counts.get(angle, 0)}")
        lines.append(f"- After: {len(clusters)}")
        lines.append("")
        for cluster in clusters[:12]:
            lines.append(
                f"- `{cluster.cluster_id}` size={cluster.size()} rep=`{cluster.representative.atom_id}` "
                f"statement={truncate(cluster.current_statement(), 180)}"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def write_pilot_cluster_dumps(dataset_root: Path, records: list[JoinedRecord], chosen_threshold: float) -> None:
    pilot_angles = set(L2_PILOT_ANGLES)
    pilot_records = [record for record in records if record.primary_angle in pilot_angles]
    clusters = cluster_records(pilot_records, stage_a_threshold=chosen_threshold, only_angles=pilot_angles)
    by_angle: dict[str, list[Cluster]] = defaultdict(list)
    for cluster in clusters:
        by_angle[cluster.angle].append(cluster)
    pilot_root = dataset_root / "L2_consolidated" / "pilot_clusters"
    for angle in L2_PILOT_ANGLES:
        payload = []
        for cluster in sorted(by_angle.get(angle, []), key=lambda item: (item.size(), item.current_statement()), reverse=True):
            payload.append(
                {
                    "cluster_id": cluster.cluster_id,
                    "angle": angle,
                    "size": cluster.size(),
                    "representative_atom_id": cluster.representative.atom_id,
                    "statement": cluster.current_statement(),
                    "severity": strictest_severity(cluster.items),
                    "scope": dominant_scope(cluster),
                    "atom_ids": [item.atom_id for item in cluster.items],
                    "merge_reasons": cluster.merge_reasons,
                }
            )
        write_jsonl(pilot_root / f"{angle}.jsonl", payload)


def build_l2(dataset_root: Path, stage_a_threshold: float = L2_STAGE_A_THRESHOLD) -> dict[str, Any]:
    joined = build_joined_records(dataset_root)
    before_counts = Counter(record.primary_angle for record in joined)

    l2_root = dataset_root / "L2_consolidated"
    write_text(l2_root / "pilot_calibration.md", render_pilot_report(joined, stage_a_threshold))
    write_pilot_cluster_dumps(dataset_root, joined, stage_a_threshold)

    clusters = cluster_records(joined, stage_a_threshold=stage_a_threshold)
    stage_a_audits = [
        {
            "stage": "stage_a",
            "cluster_id": cluster.cluster_id,
            "angle": cluster.angle,
            "representative_atom_id": cluster.representative.atom_id,
            "item_count": len(cluster.items),
            "atom_ids": [item.atom_id for item in cluster.items],
            "merge_reasons": cluster.merge_reasons,
            "status": "stage_a_clustered",
        }
        for cluster in clusters
    ]

    clusters, stage_b_audits, llm_summary = run_stage_b_llm(clusters)
    auto_conflict_pairs = detect_conflicts(clusters)

    rules: list[dict[str, Any]] = []
    final_audits: list[dict[str, Any]] = []
    ordered_clusters = sorted(clusters, key=lambda cluster: (cluster.angle, -cluster.size(), cluster.current_statement()))
    for cluster in ordered_clusters:
        rule, audit = cluster_to_rule(cluster)
        rules.append(rule)
        final_audits.append(audit)
    conflict_pairs = apply_cluster_conflicts_to_rules(ordered_clusters, rules)

    write_jsonl(l2_root / "rules.jsonl", rules)
    write_jsonl(l2_root / "consolidation_audit.jsonl", [*stage_a_audits, *stage_b_audits, *final_audits])
    by_angle: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rule in rules:
        by_angle[rule["angle"]].append(rule)
    for spec in ANGLE_SPECS:
        path = l2_root / "rulebooks" / f"angle_{spec.angle_id:02d}_{spec.slug}.md"
        write_text(path, render_rulebook(spec.slug, by_angle.get(spec.slug, [])))
    write_text(
        l2_root / "consolidation_report.md",
        render_consolidation_report(before_counts, rules, conflict_pairs, llm_summary),
    )
    avg_provenance = sum(len(rule["provenance"]) for rule in rules) / max(1, len(rules))
    return {
        "rule_count": len(rules),
        "cluster_count": len(ordered_clusters),
        "avg_provenance_atoms": round(avg_provenance, 3),
        "auto_conflict_pairs": auto_conflict_pairs,
        "conflict_pairs": conflict_pairs,
        "stage_b_status": llm_summary["status"],
        "stage_a_threshold": stage_a_threshold,
    }
