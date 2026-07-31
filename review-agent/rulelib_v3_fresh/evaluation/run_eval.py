from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


EVAL_ROOT = Path(__file__).resolve().parent
CASES_ROOT = EVAL_ROOT / "cases"
REPORTS_ROOT = EVAL_ROOT / "reports"
REVIEWER_AGENT = EVAL_ROOT.parent / "L3_runtime" / "codex_adapter" / "reviewer_agent.py"
MATCH_THRESHOLD = 0.25
TOKEN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

META_KEYWORDS = {
    "bors",
    "build succeeded",
    "check all files imported",
    "lgtm",
    "looks good",
    "merged, thanks",
    "pull request successfully merged",
    "thanks",
    "thank you",
}
RULE_LEVEL_PATTERNS = (
    "#align",
    "#noalign",
    "alias",
    "convention",
    "deprecated",
    "doc comment",
    "docstring",
    "documentation",
    "lint",
    "linter",
    "mathlib rule",
    "module doc",
    "module header",
    "naming",
    "namespace",
    "notation",
    "porting",
    "style guide",
    "style",
)
CODE_LEVEL_PATTERNS = (
    "```suggestion",
    "duplicate",
    "duplicated",
    "exact duplicate",
    "inline",
    "redundant",
    "remove",
    "replace",
    "simpler",
    "simplify",
    "suggestion",
    "too specific",
    "unnecessary",
    "useless",
)
DETECTABLE_RULE_PATTERNS = (
    "#align",
    "#noalign",
    "deprecated",
    "alias",
    "doc comment",
    "docstring",
    "documentation",
    "import",
    "linter",
    "module doc",
    "module header",
    "naming",
    "namespace",
    "notation",
    "nolint",
    "porting",
    "style guide",
    "style",
)
HARD_RULE_PATTERNS = (
    "another pr",
    "follow-up",
    "scope",
    "separate pr",
    "split this pr",
    "too big",
    "too broad",
)
OUT_OF_SCOPE_RULE_PATTERNS = (
    "aesop",
    "duplicate",
    "exact duplicate",
    "linarith",
    "omega",
    "proof could",
    "remove one",
    "replace it with",
    "ring",
    "simplify proof",
    "useless",
)
PRESERVED_TOKENS = {
    "abstraction",
    "additive",
    "align",
    "alias",
    "bridges",
    "compatibility",
    "convention",
    "deprecated",
    "docstring",
    "documentation",
    "import",
    "instance",
    "linter",
    "module",
    "namespace",
    "naming",
    "noalign",
    "nolint",
    "notation",
    "porting",
    "private",
    "public",
    "rewrite",
    "scope",
    "style",
    "typeclass",
}
HIGH_SIGNAL_TOKENS = {
    "align",
    "alias",
    "convention",
    "deprecated",
    "docstring",
    "documentation",
    "import",
    "linter",
    "namespace",
    "naming",
    "noalign",
    "nolint",
    "notation",
    "porting",
    "style",
}
STOPWORDS = {
    "about",
    "again",
    "agent",
    "apply",
    "because",
    "being",
    "better",
    "between",
    "check",
    "comment",
    "could",
    "diff",
    "does",
    "doing",
    "file",
    "finding",
    "follow",
    "function",
    "human",
    "issue",
    "just",
    "lemma",
    "line",
    "lines",
    "mathlib",
    "maybe",
    "must",
    "need",
    "proof",
    "review",
    "rule",
    "should",
    "something",
    "statement",
    "suggestion",
    "theorem",
    "there",
    "these",
    "this",
    "those",
    "very",
    "with",
    "would",
}


@dataclass
class ClassifiedHumanComment:
    body: str
    path: str
    diff_hunk: str
    level: str
    detectability: str | None = None


@dataclass
class CaseMetrics:
    pr_number: int
    agent_comments: int
    human_comments: int
    human_rule_comments: int
    human_code_comments: int
    human_meta_comments: int
    human_detectable_comments: int
    human_hard_comments: int
    human_out_of_scope_comments: int
    matched_agent: int
    matched_human: int
    matched_rule_human: int
    matched_code_human: int
    matched_detectable_human: int
    grounded_comments: int
    hallucinated_comments: int
    grounding_rate: float
    hallucination_rate: float
    review_process_comments: int
    max_same_angle_comments: int
    agent_angle_counts: dict[str, int]

    @property
    def precision(self) -> float:
        return 0.0 if self.agent_comments == 0 else self.matched_agent / self.agent_comments

    @property
    def recall(self) -> float:
        return self.rule_level_recall

    @property
    def rule_level_recall(self) -> float:
        return 0.0 if self.human_rule_comments == 0 else self.matched_rule_human / self.human_rule_comments

    @property
    def detectable_recall(self) -> float:
        return 0.0 if self.human_detectable_comments == 0 else self.matched_detectable_human / self.human_detectable_comments

    @property
    def code_level_recall(self) -> float:
        return 0.0 if self.human_code_comments == 0 else self.matched_code_human / self.human_code_comments

    @property
    def review_process_share(self) -> float:
        return 0.0 if self.agent_comments == 0 else self.review_process_comments / self.agent_comments


def normalize_indicator_text(text: str) -> str:
    normalized = text
    replacements = {
        "#align": " align ",
        "#noalign": " noalign ",
        "/--": " docstring ",
        "@[deprecated": " deprecated ",
        "nolint": " nolint ",
    }
    for source, target in replacements.items():
        normalized = normalized.replace(source, target)
    return normalized.lower()


def informative_tokens(text: str) -> set[str]:
    tokens: set[str] = set()
    normalized = normalize_indicator_text(text)
    for raw in TOKEN_RE.findall(normalized):
        token = raw.lower()
        if token in STOPWORDS:
            continue
        if token in PRESERVED_TOKENS or len(token) >= 6 or "_" in token or raw.isupper():
            tokens.add(token)
    return tokens


def contains_pattern(text: str, pattern: str) -> bool:
    lowered = pattern.lower()
    if all(ch.isalnum() or ch in {" ", "_", "-"} for ch in lowered):
        escaped = re.escape(lowered).replace(r"\ ", r"\s+")
        return re.search(rf"(?<![a-z0-9_]){escaped}(?![a-z0-9_])", text) is not None
    return lowered in text


def classify_human_comment(item: dict[str, Any]) -> ClassifiedHumanComment:
    body = (item.get("body") or "").strip()
    path = (item.get("path") or "").strip()
    diff_hunk = (item.get("diff_hunk") or "").strip()
    compact_body = " ".join(body.split())
    text = normalize_indicator_text(body)

    if not compact_body:
        level = "meta"
    elif compact_body.lower() in META_KEYWORDS or any(contains_pattern(text, keyword) for keyword in META_KEYWORDS):
        level = "meta"
    elif any(contains_pattern(text, pattern) for pattern in RULE_LEVEL_PATTERNS):
        level = "rule_level"
    elif any(contains_pattern(text, pattern) for pattern in CODE_LEVEL_PATTERNS) or "```suggestion" in body:
        level = "code_level"
    elif len(compact_body) < 50:
        level = "meta"
    else:
        level = "code_level"

    detectability: str | None = None
    if level == "rule_level":
        if any(contains_pattern(text, pattern) for pattern in HARD_RULE_PATTERNS):
            detectability = "hard"
        elif any(contains_pattern(text, pattern) for pattern in OUT_OF_SCOPE_RULE_PATTERNS):
            detectability = "out_of_scope"
        elif any(contains_pattern(text, pattern) for pattern in DETECTABLE_RULE_PATTERNS):
            detectability = "detectable"
        elif diff_hunk or len(informative_tokens(body)) >= 2:
            detectability = "hard"
        else:
            detectability = "out_of_scope"

    return ClassifiedHumanComment(
        body=body,
        path=path,
        diff_hunk=diff_hunk,
        level=level,
        detectability=detectability,
    )


def token_weight(token: str) -> float:
    return 3.0 if token in HIGH_SIGNAL_TOKENS else 1.0


def similarity_score(agent_comment: dict[str, Any], human_comment: ClassifiedHumanComment) -> float:
    agent_text = " ".join(
        [
            agent_comment.get("statement", ""),
            agent_comment.get("why_it_applies", ""),
        ]
    )
    human_text = human_comment.body
    agent_tokens = informative_tokens(agent_text)
    human_tokens = informative_tokens(human_text)
    if not agent_tokens or not human_tokens:
        return 0.0
    shared = agent_tokens & human_tokens
    if not shared:
        return 0.0
    shared_weight = sum(token_weight(token) for token in shared)
    agent_weight = sum(token_weight(token) for token in agent_tokens)
    human_weight = sum(token_weight(token) for token in human_tokens)
    return shared_weight / min(agent_weight, human_weight)


def run_reviewer(case_root: Path, reports_root: Path, force_rerun: bool) -> dict[str, Any]:
    reports_root.mkdir(parents=True, exist_ok=True)
    output_prefix = reports_root / case_root.name
    existing_json = output_prefix.with_suffix(".json")
    if existing_json.exists() and not force_rerun:
        return json.loads(existing_json.read_text(encoding="utf-8"))
    subprocess.run(
        [
            sys.executable,
            str(REVIEWER_AGENT),
            str(case_root / "diff.patch"),
            "--output-prefix",
            str(output_prefix),
        ],
        check=True,
    )
    return json.loads(output_prefix.with_suffix(".json").read_text(encoding="utf-8"))


def evaluate_case(case_root: Path, reports_root: Path, force_rerun: bool) -> CaseMetrics:
    agent_payload = run_reviewer(case_root, reports_root, force_rerun)
    human_payload = json.loads((case_root / "human_comments.json").read_text(encoding="utf-8"))
    agent_comments = agent_payload.get("comments", [])
    classified_humans = [classify_human_comment(item) for item in human_payload.get("all_comments", [])]
    actionable_humans = [item for item in classified_humans if item.level != "meta"]

    matched_agent = 0
    matched_human_indices: set[int] = set()
    matched_rule_human_indices: set[int] = set()
    matched_code_human_indices: set[int] = set()
    matched_detectable_indices: set[int] = set()
    for agent_comment in agent_comments:
        best_index = None
        best_score = 0.0
        for index, human_comment in enumerate(actionable_humans):
            score = similarity_score(agent_comment, human_comment)
            if score > best_score:
                best_index = index
                best_score = score
        if best_index is None or best_score < MATCH_THRESHOLD:
            continue
        matched_agent += 1
        matched_human_indices.add(best_index)
        matched_comment = actionable_humans[best_index]
        if matched_comment.level == "rule_level":
            matched_rule_human_indices.add(best_index)
            if matched_comment.detectability == "detectable":
                matched_detectable_indices.add(best_index)
        elif matched_comment.level == "code_level":
            matched_code_human_indices.add(best_index)

    grounded = sum(
        1
        for comment in agent_comments
        if comment.get("rule_id") and comment.get("source_excerpt") and comment.get("source_atom_id")
    )
    hallucinated = sum(
        1
        for comment in agent_comments
        if not comment.get("rule_id") or not comment.get("source_excerpt") or not comment.get("source_atom_id")
    )
    angle_counts = Counter(comment.get("angle") or "unknown" for comment in agent_comments)

    return CaseMetrics(
        pr_number=int(case_root.name.split("_", 1)[1]),
        agent_comments=len(agent_comments),
        human_comments=len(actionable_humans),
        human_rule_comments=sum(1 for item in actionable_humans if item.level == "rule_level"),
        human_code_comments=sum(1 for item in actionable_humans if item.level == "code_level"),
        human_meta_comments=sum(1 for item in classified_humans if item.level == "meta"),
        human_detectable_comments=sum(1 for item in actionable_humans if item.detectability == "detectable"),
        human_hard_comments=sum(1 for item in actionable_humans if item.detectability == "hard"),
        human_out_of_scope_comments=sum(1 for item in actionable_humans if item.detectability == "out_of_scope"),
        matched_agent=matched_agent,
        matched_human=len(matched_human_indices),
        matched_rule_human=len(matched_rule_human_indices),
        matched_code_human=len(matched_code_human_indices),
        matched_detectable_human=len(matched_detectable_indices),
        grounded_comments=grounded,
        hallucinated_comments=hallucinated,
        grounding_rate=0.0 if not agent_comments else grounded / len(agent_comments),
        hallucination_rate=0.0 if not agent_comments else hallucinated / len(agent_comments),
        review_process_comments=angle_counts.get("review_process_and_compatibility", 0),
        max_same_angle_comments=max(angle_counts.values(), default=0),
        agent_angle_counts=dict(sorted(angle_counts.items())),
    )


def render_report(metrics: list[CaseMetrics]) -> str:
    aggregate_agent = sum(item.agent_comments for item in metrics)
    aggregate_human_rule = sum(item.human_rule_comments for item in metrics)
    aggregate_human_code = sum(item.human_code_comments for item in metrics)
    aggregate_human_detectable = sum(item.human_detectable_comments for item in metrics)
    aggregate_human_hard = sum(item.human_hard_comments for item in metrics)
    aggregate_human_out_of_scope = sum(item.human_out_of_scope_comments for item in metrics)
    aggregate_matched_agent = sum(item.matched_agent for item in metrics)
    aggregate_matched_rule = sum(item.matched_rule_human for item in metrics)
    aggregate_matched_code = sum(item.matched_code_human for item in metrics)
    aggregate_matched_detectable = sum(item.matched_detectable_human for item in metrics)
    aggregate_grounded = sum(item.grounded_comments for item in metrics)
    aggregate_hallucinated = sum(item.hallucinated_comments for item in metrics)
    aggregate_review_process = sum(item.review_process_comments for item in metrics)
    angle_counts = Counter()
    for item in metrics:
        angle_counts.update(item.agent_angle_counts)

    precision = 0.0 if aggregate_agent == 0 else aggregate_matched_agent / aggregate_agent
    recall = 0.0 if aggregate_human_rule == 0 else aggregate_matched_rule / aggregate_human_rule
    detectable_recall = 0.0 if aggregate_human_detectable == 0 else aggregate_matched_detectable / aggregate_human_detectable
    code_level_recall = 0.0 if aggregate_human_code == 0 else aggregate_matched_code / aggregate_human_code
    grounding = 0.0 if aggregate_agent == 0 else aggregate_grounded / aggregate_agent
    hallucination = 0.0 if aggregate_agent == 0 else aggregate_hallucinated / aggregate_agent
    review_process_share = 0.0 if aggregate_agent == 0 else aggregate_review_process / aggregate_agent
    max_same_angle_comments = max((item.max_same_angle_comments for item in metrics), default=0)
    average_agent_comments = 0.0 if not metrics else aggregate_agent / len(metrics)

    lines = [
        "# Evaluation Report",
        "",
        f"- Cases: {len(metrics)}",
        f"- Match threshold: {MATCH_THRESHOLD:.2f}",
        f"- Precision: {precision:.3f}",
        f"- Rule-level recall: {recall:.3f}",
        f"- Detectable recall: {detectable_recall:.3f}",
        f"- Diagnostic code-level recall: {code_level_recall:.3f}",
        f"- Agent comments per PR: {average_agent_comments:.2f}",
        f"- Human rule-level comments: {aggregate_human_rule}",
        f"- Human detectable comments: {aggregate_human_detectable}",
        f"- Human hard comments: {aggregate_human_hard}",
        f"- Human out-of-scope comments: {aggregate_human_out_of_scope}",
        f"- Rule grounding rate: {grounding:.3f}",
        f"- Hallucination rate: {hallucination:.3f}",
        f"- `review_process_and_compatibility` share: {review_process_share:.3f}",
        f"- Max same-angle comments in one PR: {max_same_angle_comments}",
        "",
        "## Agent Angle Distribution",
        "",
        "| Angle | Comment Count | Share |",
        "|---|---:|---:|",
    ]
    for angle, count in sorted(angle_counts.items(), key=lambda item: (-item[1], item[0])):
        share = 0.0 if aggregate_agent == 0 else count / aggregate_agent
        lines.append(f"| `{angle}` | {count} | {share:.3f} |")

    lines.extend(
        [
            "",
            "## Per-Case Metrics",
            "",
            "| PR | Agent | Human | Rule | Detectable | Hard | OutOfScope | Code | Meta | Precision | Rule Recall | Detectable Recall | Review Process Share | Max Same Angle |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for item in metrics:
        lines.append(
            f"| `{item.pr_number}` | {item.agent_comments} | {item.human_comments} | "
            f"{item.human_rule_comments} | {item.human_detectable_comments} | {item.human_hard_comments} | "
            f"{item.human_out_of_scope_comments} | {item.human_code_comments} | {item.human_meta_comments} | "
            f"{item.precision:.3f} | {item.rule_level_recall:.3f} | {item.detectable_recall:.3f} | "
            f"{item.review_process_share:.3f} | {item.max_same_angle_comments} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run reviewer-agent evaluation over fetched PR cases.")
    parser.add_argument("--cases-root", default=str(CASES_ROOT))
    parser.add_argument("--reports-root", default=str(REPORTS_ROOT))
    parser.add_argument("--limit", type=int, default=None, help="Optional case count cap.")
    parser.add_argument("--workers", type=int, default=1, help="Number of cases to evaluate in parallel.")
    parser.add_argument("--force-rerun", action="store_true", help="Ignore cached reviewer outputs and rerun all cases.")
    args = parser.parse_args()

    case_roots = sorted(Path(args.cases_root).glob("pr_*"))
    if args.limit is not None:
        case_roots = case_roots[: args.limit]
    reports_root = Path(args.reports_root)
    if args.workers <= 1:
        metrics = [evaluate_case(case_root, reports_root, args.force_rerun) for case_root in case_roots]
    else:
        futures = {}
        metrics = []
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            for case_root in case_roots:
                futures[executor.submit(evaluate_case, case_root, reports_root, args.force_rerun)] = case_root
            for future in as_completed(futures):
                metrics.append(future.result())
        metrics.sort(key=lambda item: item.pr_number)
    report = render_report(metrics)

    aggregate_agent = sum(item.agent_comments for item in metrics)
    aggregate_human = sum(item.human_comments for item in metrics)
    aggregate_human_rule = sum(item.human_rule_comments for item in metrics)
    aggregate_human_code = sum(item.human_code_comments for item in metrics)
    aggregate_human_detectable = sum(item.human_detectable_comments for item in metrics)
    aggregate_human_hard = sum(item.human_hard_comments for item in metrics)
    aggregate_human_out_of_scope = sum(item.human_out_of_scope_comments for item in metrics)
    aggregate_matched_agent = sum(item.matched_agent for item in metrics)
    aggregate_matched_human = sum(item.matched_human for item in metrics)
    aggregate_matched_rule = sum(item.matched_rule_human for item in metrics)
    aggregate_matched_code = sum(item.matched_code_human for item in metrics)
    aggregate_matched_detectable = sum(item.matched_detectable_human for item in metrics)
    aggregate_grounded = sum(item.grounded_comments for item in metrics)
    aggregate_hallucinated = sum(item.hallucinated_comments for item in metrics)
    aggregate_review_process = sum(item.review_process_comments for item in metrics)

    angle_counts = Counter()
    for item in metrics:
        angle_counts.update(item.agent_angle_counts)

    aggregate = {
        "case_count": len(metrics),
        "match_threshold": MATCH_THRESHOLD,
        "precision": 0.0 if aggregate_agent == 0 else aggregate_matched_agent / aggregate_agent,
        "recall": 0.0 if aggregate_human_rule == 0 else aggregate_matched_rule / aggregate_human_rule,
        "rule_level_recall": 0.0 if aggregate_human_rule == 0 else aggregate_matched_rule / aggregate_human_rule,
        "detectable_recall": 0.0 if aggregate_human_detectable == 0 else aggregate_matched_detectable / aggregate_human_detectable,
        "code_level_recall": 0.0 if aggregate_human_code == 0 else aggregate_matched_code / aggregate_human_code,
        "average_agent_comments": 0.0 if not metrics else aggregate_agent / len(metrics),
        "human_actionable_comments": aggregate_human,
        "human_rule_comments": aggregate_human_rule,
        "human_code_comments": aggregate_human_code,
        "human_detectable_comments": aggregate_human_detectable,
        "human_hard_comments": aggregate_human_hard,
        "human_out_of_scope_comments": aggregate_human_out_of_scope,
        "matched_human_comments": aggregate_matched_human,
        "matched_rule_comments": aggregate_matched_rule,
        "matched_detectable_comments": aggregate_matched_detectable,
        "grounding_rate": 0.0 if aggregate_agent == 0 else aggregate_grounded / aggregate_agent,
        "hallucination_rate": 0.0 if aggregate_agent == 0 else aggregate_hallucinated / aggregate_agent,
        "review_process_share": 0.0 if aggregate_agent == 0 else aggregate_review_process / aggregate_agent,
        "max_same_angle_comments": max((item.max_same_angle_comments for item in metrics), default=0),
        "agent_angle_counts": dict(sorted(angle_counts.items())),
    }

    (EVAL_ROOT / "eval_report.md").write_text(report + "\n", encoding="utf-8")
    (EVAL_ROOT / "eval_report.json").write_text(
        json.dumps(
            {
                "aggregate": aggregate,
                "metrics": [asdict(item) for item in metrics],
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "ok": True,
                "case_count": len(metrics),
                "report": str(EVAL_ROOT / "eval_report.md"),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
