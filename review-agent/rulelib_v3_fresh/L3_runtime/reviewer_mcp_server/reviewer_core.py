from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SCRIPT_ROOT = Path(__file__).resolve().parent
SERVER_PATH = SCRIPT_ROOT.parent / "mcp_server" / "server.py"
DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-5.4"
DEFAULT_REASONING_EFFORT = "high"
REVIEWER_VERSION = "round11"
BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
)
TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_]{2,}")
COMMON_TOKENS = {
    "mathlib",
    "lean",
    "lemma",
    "theorem",
    "proof",
    "have",
    "show",
    "simp",
    "simpa",
    "rw",
    "rfl",
    "calc",
    "intro",
    "exact",
    "where",
    "import",
    "namespace",
    "section",
    "open",
    "variable",
    "variables",
    "instance",
    "def",
    "let",
    "fun",
    "match",
    "with",
    "fromcolumns",
    "fromrows",
}
SEVERITY_RANK = {"must": 0, "should": 1, "may": 2}
LOW_FREQUENCY_SECONDARY_ANGLES = {
    "bridges_and_api_completeness",
    "definitions_and_constructive_design",
    "notation_and_namespace_surface",
    "tooling_search_and_diagnostics",
}
SECONDARY_SCAN_STOPWORDS = {
    "added",
    "assume",
    "assumes",
    "characteristic",
    "constructor",
    "definition",
    "equation",
    "function",
    "helper",
    "instance",
    "proof",
    "theorem",
    "variable",
}
GENERIC_EVIDENCE_MARKERS = {
    "alignment metadata",
    "deprecated alias",
    "missing docstring",
    "missing documentation",
    "namespace cleanup",
    "rename",
}
PUBLIC_DECL_RE = re.compile(r"^(?:@[A-Za-z0-9_\[\]\s(),.:=-]+\s+)*(?:protected\s+)?(?:abbrev|class|def|instance|lemma|structure|theorem)\b")
TECHNICAL_ANGLES = {
    "naming_and_identifiers",
    "statement_shape_and_generality",
    "abstraction_and_api_ownership",
    "instances_and_typeclass_design",
    "proof_structure_and_helper_lemmas",
    "rewriting_and_normal_forms",
    "automation_and_tactic_choice",
}
ANGLE_HINTS: dict[str, dict[str, Any]] = {
    "naming_and_identifiers": {
        "patterns": ("rename", "renamed", "naming", "_iff", "prefix", "suffix"),
        "query": "naming identifier rename suffix prefix theorem lemma",
    },
    "module_structure_and_imports": {
        "patterns": ("import ", "namespace ", "section ", "end ", "open scoped", "attribute [local instance]"),
        "query": "import module header namespace file structure",
    },
    "documentation_and_exposition": {
        "patterns": ("/--", "docstring", "documentation", "doc comment"),
        "query": "docstring documentation comment exposition",
    },
    "statement_shape_and_generality": {
        "patterns": ("theorem ", "lemma ", "forall", "∀", "variable", "hypothesis", "assumption", "binder"),
        "query": "statement generality assumptions parameters binders theorem lemma",
    },
    "abstraction_and_api_ownership": {
        "patterns": ("private", "public", "api", "helper", "wrapper", "abstraction"),
        "query": "api abstraction ownership reusable helper wrapper",
    },
    "bridges_and_api_completeness": {
        "patterns": ("toadditive", "multiplicative", "additive", "bridge", "counterpart", "variant"),
        "query": "bridge counterpart additive multiplicative api completeness",
    },
    "definitions_and_constructive_design": {
        "patterns": ("noncomputable", "classical", "choose", "inductive", "structure", "def "),
        "query": "definition constructive computable noncomputable inductive structure",
    },
    "instances_and_typeclass_design": {
        "patterns": ("instance", "deriving", "infer_instance", "coe", "coee", "typeclass"),
        "query": "instance typeclass coercion deriving infer_instance",
    },
    "notation_and_namespace_surface": {
        "patterns": ("notation", "syntax", "scoped", "open ", "namespace", "localized"),
        "query": "notation namespace syntax open scoped surface",
    },
    "proof_structure_and_helper_lemmas": {
        "patterns": ("have ", "suffices", "calc", "constructor", "by_cases", "helper lemma", "private lemma"),
        "query": "proof helper lemma local proof structure calc suffices by_cases",
    },
    "rewriting_and_normal_forms": {
        "patterns": (" rw ", " simp", "simpa", "dsimp", "unfold", "norm"),
        "query": "rewrite simp simpa rw normal form unfold dsimp",
    },
    "automation_and_tactic_choice": {
        "patterns": ("linarith", "ring", "omega", "positivity", "aesop", "norm_num", "tactic"),
        "query": "automation tactic linarith ring omega positivity norm_num",
    },
    "formatting_and_readability": {
        "patterns": ("  ", "line length", "blank line", "indent", "aligned"),
        "query": "formatting readability indentation blank line line length",
    },
    "tooling_search_and_diagnostics": {
        "patterns": ("#check", "#print", "loogle", "leansearch", "diagnostic"),
        "query": "tooling search diagnostics #check #print loogle leansearch",
    },
    "review_process_and_compatibility": {
        "patterns": ("#align", "#noalign", "@[deprecated", "deprecated", "porting", "sorry", "nolint"),
        "query": "deprecated alias #align porting compatibility sorry linter",
    },
}


@dataclass
class AnglePlan:
    angle: str
    query: str
    why: str


@dataclass
class Finding:
    rule_id: str
    why_it_applies: str
    diff_evidence: str
    confidence: float
    scan_stage: str = "primary"


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def truncate(text: str, limit: int) -> str:
    compact = normalize_space(text)
    if len(compact) <= limit:
        return compact
    return compact[: limit - 1].rstrip() + "…"


def extract_json_object(text: str) -> dict[str, Any] | None:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```[a-zA-Z0-9_-]*\n?", "", cleaned)
        cleaned = re.sub(r"\n?```$", "", cleaned)
        cleaned = cleaned.strip()
    try:
        data = json.loads(cleaned)
        return data if isinstance(data, dict) else None
    except Exception:
        pass
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return None
    try:
        data = json.loads(cleaned[start : end + 1])
    except Exception:
        return None
    return data if isinstance(data, dict) else None


class CodexCompatLLM:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str | None = None,
    ) -> None:
        self.api_key = (
            api_key
            or os.environ.get("OPENAI_API_KEY")
            or os.environ.get("CODEX_API_KEY")
            or os.environ.get("REVIEWER_AGENT_API_KEY")
        )
        self.base_url = (base_url or os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)).rstrip("/")
        self.model = model or os.environ.get("REVIEWER_AGENT_MODEL", DEFAULT_MODEL)
        self.reasoning_effort = os.environ.get(
            "REVIEWER_AGENT_REASONING_EFFORT",
            DEFAULT_REASONING_EFFORT,
        )
        self.user_agent = os.environ.get("OPENAI_USER_AGENT", BROWSER_UA)

    @property
    def available(self) -> bool:
        return bool(self.api_key)

    def generate_json(self, system_prompt: str, payload: dict[str, Any], max_tokens: int = 1200) -> dict[str, Any] | None:
        if not self.available:
            return None
        request_body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
            "max_tokens": max_tokens,
            "stream": True,
        }
        url = f"{self.base_url}/chat/completions"
        request = urllib.request.Request(
            url,
            data=json.dumps(request_body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "text/event-stream",
                "User-Agent": self.user_agent,
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                text = self._consume_sse(response)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
            return None
        return extract_json_object(text)

    def _consume_sse(self, response) -> str:
        chunks: list[str] = []
        for raw_line in response:
            line = raw_line.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if not payload or payload == "[DONE]":
                continue
            try:
                event = json.loads(payload)
            except Exception:
                continue
            choices = event.get("choices") or []
            if not choices:
                continue
            delta = choices[0].get("delta") or {}
            content = delta.get("content")
            if isinstance(content, str):
                chunks.append(content)
        return "".join(chunks)


class MCPRuleClient:
    def __init__(self, server_path: Path) -> None:
        self._params = StdioServerParameters(
            command=sys.executable,
            args=[str(server_path)],
            cwd=str(server_path.parent),
        )
        self._stdio = None
        self._session = None

    async def __aenter__(self) -> "MCPRuleClient":
        self._stdio = stdio_client(self._params)
        read_stream, write_stream = await self._stdio.__aenter__()
        self._session_cm = ClientSession(read_stream, write_stream)
        self._session = await self._session_cm.__aenter__()
        await self._session.initialize()
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        await self._session_cm.__aexit__(exc_type, exc, tb)
        await self._stdio.__aexit__(exc_type, exc, tb)

    async def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        result = await self._session.call_tool(name, arguments or {})
        if getattr(result, "structuredContent", None) is not None:
            return result.structuredContent
        parts = []
        for item in getattr(result, "content", []) or []:
            text = getattr(item, "text", None)
            if isinstance(text, str):
                parts.append(text)
        return json.loads("".join(parts)) if parts else {}


def load_diff_text(target: str) -> str:
    if target == "-":
        return sys.stdin.read()
    if target.startswith("http://") or target.startswith("https://"):
        request = urllib.request.Request(target, headers={"User-Agent": BROWSER_UA})
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.read().decode("utf-8", "replace")
    return Path(target).read_text(encoding="utf-8")


def lean_to_synthetic_diff(lean_code: str, file_name: str = "Untitled.lean") -> str:
    """Convert standalone Lean source into an all-added unified diff."""
    lines = lean_code.splitlines()
    line_count = len(lines)
    added_lines = "\n".join(f"+{line}" for line in lines)
    diff_lines = [
        f"diff --git a/{file_name} b/{file_name}",
        "new file mode 100644",
        "--- /dev/null",
        f"+++ b/{file_name}",
        f"@@ -0,0 +1,{line_count} @@",
    ]
    if added_lines:
        diff_lines.append(added_lines)
    return "\n".join(diff_lines) + "\n"


def diff_digest(diff_text: str, max_files: int = 15, max_added: int = 50, max_removed: int = 25, max_chars: int = 18000) -> str:
    lines = diff_text.splitlines()
    files: list[str] = []
    added: list[str] = []
    removed: list[str] = []
    for line in lines:
        if line.startswith("diff --git a/") and " b/" in line:
            files.append(line.split(" b/", 1)[1])
        elif line.startswith("+") and not line.startswith("+++"):
            candidate = line[1:].strip()
            if candidate:
                added.append(candidate)
        elif line.startswith("-") and not line.startswith("---"):
            candidate = line[1:].strip()
            if candidate:
                removed.append(candidate)
    sections = [
        "Files changed:",
        *[f"- {path}" for path in files[:max_files]],
        "",
        "Representative added lines:",
        *[f"+ {truncate(line, 220)}" for line in added[:max_added]],
        "",
        "Representative removed lines:",
        *[f"- {truncate(line, 220)}" for line in removed[:max_removed]],
    ]
    return truncate("\n".join(sections), max_chars)


def changed_line_count(diff_text: str) -> int:
    return sum(
        1
        for line in diff_text.splitlines()
        if (line.startswith("+") and not line.startswith("+++")) or (line.startswith("-") and not line.startswith("---"))
    )


def derive_query(diff_text: str, max_terms: int = 6) -> str:
    counts = Counter()
    for token in TOKEN_RE.findall(diff_text):
        lowered = token.lower()
        if lowered in COMMON_TOKENS:
            continue
        counts[lowered] += 1
    return " ".join(term for term, _ in counts.most_common(max_terms))


def normalize_tokens(text: str) -> set[str]:
    return {token.lower() for token in TOKEN_RE.findall(text)}


def retrieval_tokens(text: str) -> set[str]:
    tokens: set[str] = set()
    for token in TOKEN_RE.findall(text):
        lowered = token.lower()
        if lowered in COMMON_TOKENS:
            continue
        if len(lowered) >= 4 or "_" in lowered:
            tokens.add(lowered)
    return tokens


def high_information_tokens(text: str) -> set[str]:
    tokens: set[str] = set()
    for token in TOKEN_RE.findall(text):
        lowered = token.lower()
        if len(lowered) < 6:
            continue
        if lowered in COMMON_TOKENS or lowered in SECONDARY_SCAN_STOPWORDS:
            continue
        tokens.add(lowered)
    return tokens


def added_diff_lines(diff_text: str) -> list[str]:
    return [
        line[1:].strip()
        for line in diff_text.splitlines()
        if line.startswith("+") and not line.startswith("+++") and line[1:].strip()
    ]


def added_high_information_terms(diff_text: str, max_terms: int = 8) -> list[str]:
    counts = Counter()
    for line in added_diff_lines(diff_text):
        for token in high_information_tokens(line):
            counts[token] += 1
    return [term for term, _ in counts.most_common(max_terms)]


def normalize_evidence(text: str) -> str:
    cleaned = text.strip().strip("`")
    if cleaned.startswith("+") or cleaned.startswith("-"):
        cleaned = cleaned[1:].strip()
    return normalize_space(cleaned)


def evidence_in_diff(diff_text: str, evidence: str) -> bool:
    target = normalize_evidence(evidence)
    if len(target) < 12:
        return False
    for raw_line in diff_text.splitlines():
        if raw_line.startswith("+++") or raw_line.startswith("---"):
            continue
        candidate = normalize_evidence(raw_line)
        if not candidate:
            continue
        if target == candidate or target in candidate or (candidate in target and len(candidate) >= 16):
            return True
    return False


def looks_generic_evidence(evidence: str) -> bool:
    normalized = normalize_evidence(evidence).lower()
    if not normalized:
        return True
    if normalized in GENERIC_EVIDENCE_MARKERS:
        return True
    if len(normalized.split()) < 3:
        return True
    return False


def has_added_public_declaration_without_docstring(diff_text: str) -> bool:
    lines = diff_text.splitlines()
    for idx, raw_line in enumerate(lines):
        if not raw_line.startswith("+") or raw_line.startswith("+++"):
            continue
        content = raw_line[1:].strip()
        if not PUBLIC_DECL_RE.match(content):
            continue
        window = []
        j = idx - 1
        while j >= 0 and len(window) < 3:
            previous = lines[j]
            if previous.startswith("@@") or previous.startswith("diff --git"):
                break
            if previous.startswith("+") and not previous.startswith("+++"):
                prev_text = previous[1:].strip()
                if prev_text:
                    window.append(prev_text)
            j -= 1
        if not any(entry.startswith("/--") for entry in window):
            return True
    return False


def rule_text(rule: dict[str, Any]) -> str:
    return f"{rule.get('statement', '')} {rule.get('rationale', '')}".lower()


def rule_mentions(rule: dict[str, Any], *patterns: str) -> bool:
    text = rule_text(rule)
    return any(pattern in text for pattern in patterns)


def passes_finding_filter(finding: Finding, rule: dict[str, Any], diff_text: str) -> bool:
    return finding.confidence >= 0.45


def technical_query_for_angle(angle: str, diff_text: str) -> str:
    return normalize_space(f"{ANGLE_HINTS.get(angle, {}).get('query', '')} {derive_query(diff_text, max_terms=8)}")


def infer_technical_angles_from_diff(diff_text: str) -> list[str]:
    lowered = diff_text.lower()
    scoring_rules = [
        ("statement_shape_and_generality", ("theorem ", "lemma ", "forall", "∀", "binder", "hypothesis", "variable ")),
        ("instances_and_typeclass_design", ("instance", "infer_instance", "deriving", "typeclass", "coe")),
        ("proof_structure_and_helper_lemmas", ("have ", "suffices", "calc", "constructor", "by_cases", "show ")),
        ("rewriting_and_normal_forms", (" rw ", " simp", "simpa", "simp_rw", "dsimp", "unfold", "norm_num")),
        ("automation_and_tactic_choice", ("linarith", "ring", "omega", "aesop", "positivity", "norm_num")),
        ("abstraction_and_api_ownership", ("private", "public", "helper", "wrapper", "abstraction", "api")),
        ("bridges_and_api_completeness", ("toadditive", "multiplicative", "additive", "counterpart", "variant", "bridge")),
        ("naming_and_identifiers", ("rename", "renamed", "_iff", "prefix", "suffix")),
    ]
    scored: list[tuple[int, str]] = []
    for angle, patterns in scoring_rules:
        score = sum(lowered.count(pattern) for pattern in patterns if pattern in lowered)
        if score > 0:
            scored.append((score, angle))
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [angle for _, angle in scored]


def statement_overlap(left: str, right: str) -> float:
    left_tokens = normalize_tokens(left)
    right_tokens = normalize_tokens(right)
    if not left_tokens or not right_tokens:
        return 0.0
    shared = left_tokens & right_tokens
    if not shared:
        return 0.0
    return len(shared) / min(len(left_tokens), len(right_tokens))


def retrieval_overlap_score(query: str, rule: dict[str, Any], rank_index: int) -> float:
    query_tokens = retrieval_tokens(query)
    statement_tokens = retrieval_tokens(rule.get("statement", ""))
    rationale_tokens = retrieval_tokens(rule.get("rationale", ""))
    if not query_tokens:
        return max(0.0, 0.05 - 0.004 * rank_index)
    statement_score = len(query_tokens & statement_tokens) / len(query_tokens) if statement_tokens else 0.0
    rationale_score = len(query_tokens & rationale_tokens) / len(query_tokens) if rationale_tokens else 0.0
    severity_bonus = {"must": 0.04, "should": 0.02}.get(rule.get("severity", "may"), 0.0)
    rank_bonus = max(0.0, 0.05 - 0.004 * rank_index)
    return statement_score + 0.35 * rationale_score + severity_bonus + rank_bonus


def rerank_bucket(query: str, rules: list[dict[str, Any]], select_limit: int = 6) -> list[dict[str, Any]]:
    scored = sorted(
        enumerate(rules),
        key=lambda item: (
            -retrieval_overlap_score(query, item[1], item[0]),
            SEVERITY_RANK.get(item[1].get("severity", "may"), 9),
            item[1]["rule_id"],
        ),
    )
    return [rule for _, rule in scored[:select_limit]]


def best_diff_evidence(diff_text: str, tokens: set[str]) -> str:
    for line in diff_text.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if not (line.startswith("+") or line.startswith("-")):
            continue
        lowered = line.lower()
        for token in sorted(tokens, key=lambda value: (-len(value), value)):
            if token in lowered:
                return line.strip()
    return next(iter(sorted(tokens)), "secondary scan")


def secondary_scan_query(angle: str, diff_text: str) -> str:
    lowered = "\n".join(added_diff_lines(diff_text)).lower()
    high_info_terms = added_high_information_terms(diff_text, max_terms=6)
    matched_patterns: list[str] = []
    for pattern in ANGLE_HINTS.get(angle, {}).get("patterns", ()):
        normalized = pattern.strip().lower()
        if normalized and normalized in lowered:
            matched_patterns.append(normalized.replace(" ", "_"))
    return normalize_space(" ".join([*matched_patterns[:2], *high_info_terms[:4]])).strip()


def secondary_keyword_score(angle: str, diff_text: str, query: str, rule: dict[str, Any]) -> tuple[float, set[str]]:
    added_tokens = set(added_high_information_terms(diff_text, max_terms=12))
    if not added_tokens:
        return 0.0, set()
    rule_tokens = high_information_tokens(f"{rule.get('statement', '')} {rule.get('rationale', '')}")
    shared = added_tokens & rule_tokens
    if len(shared) < 2:
        return 0.0, set()
    denominator = max(2, min(len(added_tokens), len(rule_tokens), 6))
    overlap = len(shared) / denominator
    return min(1.0, overlap), shared


async def secondary_scan_findings(
    mcp_client: MCPRuleClient,
    angles: list[dict[str, Any]],
    diff_text: str,
    existing_rule_ids: set[str],
) -> list[Finding]:
    findings: list[Finding] = []
    seen = set(existing_rule_ids)
    for angle in angles:
        slug = angle["angle"]
        query = secondary_scan_query(slug, diff_text)
        if not query:
            continue
        result = await mcp_client.call_tool(
            "search_rules",
            {"angle": slug, "query": query, "limit": 1},
        )
        for rule in result.get("rules", []):
            if rule["rule_id"] in seen:
                continue
            score, shared = secondary_keyword_score(slug, diff_text, query, rule)
            if score < 0.20:
                continue
            seen.add(rule["rule_id"])
            findings.append(
                Finding(
                    rule_id=rule["rule_id"],
                    why_it_applies=(
                        "Secondary scan matched added-line tokens "
                        + ", ".join(sorted(shared)[:3])
                        + " in an angle that the primary plan left under-covered."
                    ),
                    diff_evidence=best_diff_evidence(diff_text, shared),
                    confidence=max(0.62, min(0.74, 0.44 + score)),
                    scan_stage="secondary_scan",
                )
            )
    return sorted(findings, key=lambda item: (-item.confidence, item.rule_id))


def plan_window(diff_text: str) -> tuple[int, int]:
    changed = changed_line_count(diff_text)
    if changed < 200:
        return 3, 5
    if changed <= 1000:
        return 4, 7
    return 5, 8


def fallback_target_count(diff_text: str) -> int:
    changed = changed_line_count(diff_text)
    if changed < 200:
        return 5
    if changed <= 1000:
        return 6
    return 8


def retrieval_limits(diff_text: str) -> tuple[int, int]:
    changed = changed_line_count(diff_text)
    if changed < 200:
        return 12, 70
    if changed <= 1000:
        return 15, 90
    return 18, 110


def heuristic_angle_plan_pool(angles: list[dict[str, Any]], diff_text: str) -> list[tuple[float, AnglePlan]]:
    lowered = diff_text.lower()
    align_hits = lowered.count("#align") + lowered.count("#noalign")
    generic_query = derive_query(diff_text, max_terms=5)
    pool: list[tuple[float, AnglePlan]] = []
    for angle in angles:
        slug = angle["angle"]
        hint = ANGLE_HINTS.get(slug, {})
        patterns = hint.get("patterns", ())
        matches = [(pattern, lowered.count(pattern)) for pattern in patterns if pattern in lowered]
        score = sum(min(count, 3) for _, count in matches)
        if slug in TECHNICAL_ANGLES and any(
            token in lowered for token in ("theorem", "lemma", "proof", "rw", "simp", "simpa", "calc", "have", "show", "exact")
        ):
            score += 1
        if slug == "review_process_and_compatibility" and align_hits > 10:
            score = min(score, 2)
        if score <= 0:
            continue
        base_query = hint.get("query", "") or generic_query
        query = normalize_space(f"{base_query} {generic_query}".strip())
        why_bits = ", ".join(pattern for pattern, _ in matches[:3]) or "diff-level heuristic"
        pool.append(
            (
                score + (0.25 if slug in TECHNICAL_ANGLES else 0.0),
                AnglePlan(
                    angle=slug,
                    query=query or generic_query,
                    why=f"Fallback heuristic matched {why_bits}.",
                ),
            )
        )
    pool.sort(key=lambda item: (-item[0], item[1].angle))
    return pool


def ensure_technical_coverage(
    planned: list[AnglePlan],
    angles: list[dict[str, Any]],
    diff_text: str,
    minimum: int = 2,
) -> list[AnglePlan]:
    planned_by_angle = {plan.angle: plan for plan in planned}
    technical_count = sum(1 for plan in planned if plan.angle in TECHNICAL_ANGLES)
    if technical_count >= minimum:
        return planned

    for slug in infer_technical_angles_from_diff(diff_text):
        if slug in planned_by_angle or slug not in TECHNICAL_ANGLES:
            continue
        planned.append(
            AnglePlan(
                angle=slug,
                query=technical_query_for_angle(slug, diff_text),
                why="Forced in from diff-driven technical-angle coverage.",
            )
        )
        planned_by_angle[slug] = planned[-1]
        technical_count += 1
        if technical_count >= minimum:
            return planned

    pool = heuristic_angle_plan_pool(angles, diff_text)
    for _, plan in pool:
        if plan.angle not in TECHNICAL_ANGLES or plan.angle in planned_by_angle:
            continue
        plan.query = technical_query_for_angle(plan.angle, diff_text)
        plan.why = normalize_space(f"{plan.why} Added to preserve technical-angle coverage.")
        planned.append(plan)
        planned_by_angle[plan.angle] = plan
        technical_count += 1
        if technical_count >= minimum:
            return planned

    for angle in angles:
        slug = angle["angle"]
        if slug in TECHNICAL_ANGLES and slug not in planned_by_angle:
            planned.append(
                AnglePlan(
                    angle=slug,
                    query=technical_query_for_angle(slug, diff_text),
                    why="Added to preserve minimum technical-angle coverage.",
                )
            )
            planned_by_angle[slug] = planned[-1]
            technical_count += 1
            if technical_count >= minimum:
                break
    return planned


def fallback_angle_plan(angles: list[dict[str, Any]], diff_text: str) -> list[AnglePlan]:
    target = fallback_target_count(diff_text)
    pool = heuristic_angle_plan_pool(angles, diff_text)
    selected: list[AnglePlan] = [plan for _, plan in pool[:target]]
    if len(selected) < target:
        selected_by_angle = {plan.angle for plan in selected}
        defaults = [
            "statement_shape_and_generality",
            "proof_structure_and_helper_lemmas",
            "naming_and_identifiers",
            "module_structure_and_imports",
            "review_process_and_compatibility",
            "automation_and_tactic_choice",
            "instances_and_typeclass_design",
            "documentation_and_exposition",
        ]
        for slug in defaults:
            if slug in selected_by_angle:
                continue
            selected.append(
                AnglePlan(
                    angle=slug,
                    query=normalize_space(f"{ANGLE_HINTS.get(slug, {}).get('query', '')} {derive_query(diff_text)}"),
                    why="Fallback default to keep retrieval coverage broad enough for rule-level review.",
                )
            )
            selected_by_angle.add(slug)
            if len(selected) >= target:
                break
    return ensure_technical_coverage(selected[:target], angles, diff_text, minimum=2)


def heuristic_angle_overrides(diff_text: str) -> list[AnglePlan]:
    lowered = diff_text.lower()
    overrides: list[AnglePlan] = []
    align_hits = lowered.count("#align") + lowered.count("#noalign")
    if "sorry" in lowered:
        overrides.append(
            AnglePlan(
                angle="review_process_and_compatibility",
                query="sorry merge pr review hygiene unfinished code",
                why="Diff contains `sorry`, which is a direct merge-readiness problem.",
            )
        )
    if align_hits:
        query = "#align #noalign metadata compatibility cleanup"
        why = "Diff touches alignment metadata, which has explicit compatibility rules."
        if align_hits > 10:
            query = "#align compatibility representative alignment metadata porting"
            why = "Large porting-style diff with many `#align` entries; keep compatibility checks in scope without letting them dominate."
        overrides.append(
            AnglePlan(
                angle="review_process_and_compatibility",
                query=query,
                why=why,
            )
        )
    if "@[deprecated" in lowered or " alias " in f" {lowered} ":
        overrides.append(
            AnglePlan(
                angle="review_process_and_compatibility",
                query="deprecated alias rename compatibility migration",
                why="Diff changes compatibility surface through deprecations or aliases.",
            )
        )
    if "import " in lowered:
        overrides.append(
            AnglePlan(
                angle="module_structure_and_imports",
                query="import module header file structure",
                why="Diff changes import lines or module structure.",
            )
        )
    if "/--" in diff_text or "docstring" in lowered:
        overrides.append(
            AnglePlan(
                angle="documentation_and_exposition",
                query="docstring documentation comment",
                why="Diff adds or changes documentation blocks.",
            )
        )
    return overrides


def merge_angle_plan(primary: list[AnglePlan], overrides: list[AnglePlan]) -> list[AnglePlan]:
    merged = list(primary)
    merged_by_angle = {item.angle: item for item in merged}
    for item in overrides:
        existing = merged_by_angle.get(item.angle)
        if existing is None:
            merged.append(item)
            merged_by_angle[item.angle] = item
            continue
        existing.query = normalize_space(f"{existing.query} {item.query}")
        existing.why = normalize_space(f"{existing.why} {item.why}")
    return merged


def better_rule_choice(current: tuple[Finding, dict[str, Any]], challenger: tuple[Finding, dict[str, Any]]) -> bool:
    current_finding, current_rule = current
    challenger_finding, challenger_rule = challenger
    current_rank = SEVERITY_RANK.get(current_rule.get("severity", "may"), 9)
    challenger_rank = SEVERITY_RANK.get(challenger_rule.get("severity", "may"), 9)
    return (
        challenger_rank,
        -challenger_finding.confidence,
        challenger_rule.get("rule_id", ""),
    ) < (
        current_rank,
        -current_finding.confidence,
        current_rule.get("rule_id", ""),
    )


def better_comment_choice(current: dict[str, Any], challenger: dict[str, Any]) -> bool:
    current_rank = SEVERITY_RANK.get(current.get("severity", "may"), 9)
    challenger_rank = SEVERITY_RANK.get(challenger.get("severity", "may"), 9)
    return (
        challenger_rank,
        -challenger.get("confidence", 0.0),
        challenger.get("rule_id", ""),
    ) < (
        current_rank,
        -current.get("confidence", 0.0),
        current.get("rule_id", ""),
    )


def why_overlap(left: str, right: str) -> float:
    left_tokens = retrieval_tokens(left)
    right_tokens = retrieval_tokens(right)
    if not left_tokens or not right_tokens:
        return 0.0
    shared = left_tokens & right_tokens
    if not shared:
        return 0.0
    return len(shared) / min(len(left_tokens), len(right_tokens))


def merge_comment_payload(existing: dict[str, Any], challenger: dict[str, Any]) -> dict[str, Any]:
    merged_ids = sorted(set(existing.get("related_rule_ids", [existing["rule_id"]])) | set(challenger.get("related_rule_ids", [challenger["rule_id"]])))
    chosen = challenger if better_comment_choice(existing, challenger) else existing
    preserved_source = chosen if chosen in (existing, challenger) else existing
    merged = dict(chosen)
    merged["related_rule_ids"] = merged_ids
    merged["rule_id"] = chosen["rule_id"]
    merged["source_atom_id"] = preserved_source["source_atom_id"]
    merged["source_path"] = preserved_source["source_path"]
    merged["source_start_line"] = preserved_source["source_start_line"]
    merged["source_end_line"] = preserved_source["source_end_line"]
    merged["source_excerpt"] = preserved_source["source_excerpt"]
    return merged


def dedupe_comments(comments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    ordered = sorted(
        comments,
        key=lambda item: (
            SEVERITY_RANK.get(item.get("severity", "may"), 9),
            -item.get("confidence", 0.0),
            item.get("rule_id", ""),
        ),
    )
    deduped: list[dict[str, Any]] = []
    for comment in ordered:
        candidate = dict(comment)
        candidate.setdefault("related_rule_ids", [candidate["rule_id"]])
        merged = False
        for idx, existing in enumerate(deduped):
            same_evidence = normalize_evidence(existing.get("diff_evidence", "")) == normalize_evidence(candidate.get("diff_evidence", ""))
            same_statement = statement_overlap(existing.get("statement", ""), candidate.get("statement", "")) > 0.85
            same_reason = why_overlap(existing.get("why_it_applies", ""), candidate.get("why_it_applies", "")) > 0.90
            if same_evidence and same_statement:
                deduped[idx] = merge_comment_payload(existing, candidate)
                merged = True
                break
        if not merged:
            deduped.append(candidate)
    deduped.sort(
        key=lambda item: (
            SEVERITY_RANK.get(item.get("severity", "may"), 9),
            -item.get("confidence", 0.0),
            item.get("rule_id", ""),
        )
    )
    return deduped


def collapse_fallback_findings(findings: list[Finding], candidate_rules: list[dict[str, Any]]) -> list[Finding]:
    rules_by_id = {rule["rule_id"]: rule for rule in candidate_rules}
    best_by_rule: dict[str, Finding] = {}
    for finding in findings:
        current = best_by_rule.get(finding.rule_id)
        if current is None or finding.confidence > current.confidence:
            best_by_rule[finding.rule_id] = finding

    best_by_group: dict[str, tuple[Finding, dict[str, Any]]] = {}
    ungrouped: list[tuple[Finding, dict[str, Any]]] = []
    for finding in best_by_rule.values():
        rule = rules_by_id.get(finding.rule_id)
        if not rule:
            continue
        group_id = rule.get("group_id")
        if group_id:
            current = best_by_group.get(group_id)
            if current is None or better_rule_choice(current, (finding, rule)):
                best_by_group[group_id] = (finding, rule)
        else:
            ungrouped.append((finding, rule))

    ordered = list(best_by_group.values()) + ungrouped
    ordered.sort(
        key=lambda item: (
            SEVERITY_RANK.get(item[1].get("severity", "may"), 9),
            -item[0].confidence,
            item[1]["rule_id"],
        )
    )

    selected: list[Finding] = []
    selected_rules: list[dict[str, Any]] = []
    for finding, rule in ordered:
        if any(
            other_rule["angle"] == rule["angle"]
            and statement_overlap(other_rule["statement"], rule["statement"]) > 0.60
            for other_rule in selected_rules
        ):
            continue
        selected.append(finding)
        selected_rules.append(rule)
    return selected


def fallback_findings(diff_text: str, candidate_rules: list[dict[str, Any]]) -> list[Finding]:
    lowered = diff_text.lower()
    patterns = [
        ("sorry", 0.95),
        ("#align", 0.92),
        ("deprecated", 0.90),
        ("docstring", 0.84),
        ("nolint", 0.82),
        ("alias", 0.78),
    ]
    findings: list[Finding] = []
    for rule in candidate_rules:
        rule_text = f"{rule['statement']} {rule['rationale']}".lower()
        best_pattern = None
        best_score = 0.0
        for pattern, score in patterns:
            if pattern in lowered and pattern in rule_text and score > best_score:
                best_pattern = pattern
                best_score = score
        if best_pattern is None:
            continue
        evidence = next(
            (
                line.strip()
                for line in diff_text.splitlines()
                if best_pattern in line.lower() and (line.startswith("+") or line.startswith("-"))
            ),
            best_pattern,
        )
        findings.append(
            Finding(
                rule_id=rule["rule_id"],
                why_it_applies=f"Fallback keyword match on `{best_pattern}` between the diff and the retrieved rule.",
                diff_evidence=evidence,
                confidence=best_score,
            )
        )
    return collapse_fallback_findings(findings, candidate_rules)


async def build_angle_plan(llm: CodexCompatLLM, diff_text: str, angles: list[dict[str, Any]]) -> list[AnglePlan]:
    overrides = heuristic_angle_overrides(diff_text)
    minimum_angles, maximum_angles = plan_window(diff_text)
    if not llm.available:
        return merge_angle_plan(fallback_angle_plan(angles, diff_text), overrides)
    prompt = (
        "You are planning retrieval for a mathlib code review. "
        f"Choose the {minimum_angles}-{maximum_angles} most relevant angle slugs and write a short search query for each. "
        "Focus on angles where the diff has concrete changes, not just tangentially related topics. "
        "For example, if the diff adds a theorem but does not touch naming, do not include naming_and_identifiers. "
        "Use only the provided angle slugs. "
        "At least 2 of your chosen angles must be from this technical group: "
        "naming_and_identifiers, statement_shape_and_generality, abstraction_and_api_ownership, "
        "instances_and_typeclass_design, proof_structure_and_helper_lemmas, rewriting_and_normal_forms, "
        "automation_and_tactic_choice. "
        "Prefer depth over breadth: it is better to retrieve more rules for fewer highly relevant angles "
        "than to spread retrieval thinly across many marginally relevant angles. "
        "Return strict JSON with key angles, where angles is a list of objects with angle, query, why."
    )
    payload = {
        "diff_digest": diff_digest(diff_text),
        "angles": [
            {
                "angle": angle["angle"],
                "title": angle["title"],
                "definition": angle["definition"],
            }
            for angle in angles
        ],
    }
    data = llm.generate_json(prompt, payload, max_tokens=900)
    if not data or not isinstance(data.get("angles"), list):
        return merge_angle_plan(fallback_angle_plan(angles, diff_text), overrides)
    planned: list[AnglePlan] = []
    allowed = {angle["angle"] for angle in angles}
    for item in data["angles"][:maximum_angles]:
        angle = item.get("angle")
        if not isinstance(angle, str) or angle not in allowed:
            continue
        query = normalize_space(str(item.get("query", "")))
        why = normalize_space(str(item.get("why", ""))) or "LLM-selected angle."
        planned.append(AnglePlan(angle=angle, query=query or derive_query(diff_text), why=why))
    if len(planned) < minimum_angles:
        planned = fallback_angle_plan(angles, diff_text)
    planned = ensure_technical_coverage(planned, angles, diff_text, minimum=2)
    return merge_angle_plan(planned, overrides)


async def collect_candidate_rules(
    mcp_client: MCPRuleClient,
    angle_plan: list[AnglePlan],
    diff_text: str,
) -> list[dict[str, Any]]:
    search_limit, total_limit = retrieval_limits(diff_text)
    buckets: list[list[dict[str, Any]]] = []
    seen: set[str] = set()
    for plan in angle_plan:
        result = await mcp_client.call_tool(
            "search_rules",
            {"angle": plan.angle, "query": plan.query, "limit": search_limit},
        )
        reranked = rerank_bucket(plan.query, result.get("rules", []), select_limit=min(search_limit, 10))
        bucket: list[dict[str, Any]] = []
        for rule in reranked:
            if rule["rule_id"] in seen:
                continue
            seen.add(rule["rule_id"])
            bucket.append(rule)
        buckets.append(bucket)

    diversified: list[dict[str, Any]] = []
    while len(diversified) < total_limit and any(bucket for bucket in buckets):
        for bucket in buckets:
            if not bucket or len(diversified) >= total_limit:
                continue
            diversified.append(bucket.pop(0))
    return diversified


async def judge_rules_with_llm(
    llm: CodexCompatLLM,
    diff_text: str,
    candidate_rules: list[dict[str, Any]],
) -> list[Finding]:
    prompt = (
        "You are a mathlib code reviewer. For each candidate rule, judge whether the diff may violate it. "
        "A violation means: (1) the diff introduces code that contradicts the rule statement, or "
        "(2) the diff removes or changes code in a way that breaks the rule requirement, or "
        "(3) the diff misses an opportunity that the rule specifically requires (e.g. missing docstring, wrong naming convention). "
        "Use only the provided candidate rule_ids. "
        "For each violation, provide rule_id, why_it_applies, diff_evidence, confidence. "
        "diff_evidence should reference specific code from the diff digest. "
        "Report all violations you can identify. Do not stay silent when you see a potential issue. "
        "Return strict JSON with key findings."
    )
    rules_by_id = {rule["rule_id"]: rule for rule in candidate_rules}

    def build_payload(rules: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "diff_digest": diff_digest(diff_text),
            "candidate_rules": [
                {
                    "rule_id": rule["rule_id"],
                    "angle": rule["angle"],
                    "severity": rule["severity"],
                    "scope": rule["scope"],
                    "statement": rule["statement"],
                    "rationale": truncate(rule["rationale"], 240),
                }
                for rule in rules
            ],
        }

    def parse_findings(data: dict[str, Any] | None) -> list[Finding] | None:
        if not data or not isinstance(data.get("findings"), list):
            return None
        parsed: list[Finding] = []
        for item in data["findings"]:
            rule_id = item.get("rule_id")
            rule = rules_by_id.get(rule_id)
            if not isinstance(rule_id, str) or rule is None:
                continue
            why = normalize_space(str(item.get("why_it_applies", "")))
            evidence = normalize_space(str(item.get("diff_evidence", "")))
            try:
                confidence = float(item.get("confidence", 0.75))
            except Exception:
                confidence = 0.75
            confidence = max(0.0, min(1.0, confidence))
            finding = Finding(
                rule_id=rule_id,
                why_it_applies=why or "The retrieved rule appears to be violated by the diff.",
                diff_evidence=evidence or "No exact diff evidence was returned.",
                confidence=confidence,
            )
            if not passes_finding_filter(finding, rule, diff_text):
                continue
            parsed.append(finding)
        return parsed

    data = llm.generate_json(prompt, build_payload(candidate_rules), max_tokens=2200)
    parsed = parse_findings(data)
    if parsed is None:
        return fallback_findings(diff_text, candidate_rules)
    findings = list(parsed)

    if len(findings) < 5:
        rescue_angles: list[str] = []
        rescue_pool = list(TECHNICAL_ANGLES) + [
            "bridges_and_api_completeness",
            "documentation_and_exposition",
            "module_structure_and_imports",
            "review_process_and_compatibility",
        ]
        available_angles = {rule["angle"] for rule in candidate_rules}
        for angle in rescue_pool:
            if angle in available_angles and angle not in rescue_angles:
                rescue_angles.append(angle)
            if len(rescue_angles) >= 6:
                break
        for angle in rescue_angles[:6]:
            bucket = [rule for rule in candidate_rules if rule["angle"] == angle][:10]
            if not bucket:
                continue
            rescue_prompt = (
                prompt
                + f" Focus on angle `{angle}`. Report the issues you can identify for this angle, even when confidence is only moderate."
            )
            rescue_data = llm.generate_json(rescue_prompt, build_payload(bucket), max_tokens=1400)
            rescue_findings = parse_findings(rescue_data)
            if rescue_findings is None:
                continue
            findings.extend(rescue_findings)

    if not findings:
        return []
    best_by_rule: dict[str, Finding] = {}
    for finding in findings:
        if finding.rule_id not in best_by_rule or finding.confidence > best_by_rule[finding.rule_id].confidence:
            best_by_rule[finding.rule_id] = finding
    return sorted(best_by_rule.values(), key=lambda item: (-item.confidence, item.rule_id))


async def hydrate_findings(
    mcp_client: MCPRuleClient,
    findings: list[Finding],
) -> list[dict[str, Any]]:
    hydrated: list[tuple[Finding, dict[str, Any]]] = []
    for finding in findings:
        rule = await mcp_client.call_tool("get_rule", {"rule_id": finding.rule_id})
        if not rule.get("provenance"):
            continue
        hydrated.append((finding, rule))

    best_by_group: dict[str, tuple[Finding, dict[str, Any]]] = {}
    ungrouped: list[tuple[Finding, dict[str, Any]]] = []
    for finding, rule in hydrated:
        group_id = rule.get("group_id")
        if group_id:
            current = best_by_group.get(group_id)
            if current is None or better_rule_choice(current, (finding, rule)):
                best_by_group[group_id] = (finding, rule)
        else:
            ungrouped.append((finding, rule))

    candidates = list(best_by_group.values()) + ungrouped
    candidates.sort(
        key=lambda item: (
            -item[0].confidence,
            SEVERITY_RANK.get(item[1].get("severity", "may"), 9),
            item[1]["rule_id"],
        )
    )

    selected: list[tuple[Finding, dict[str, Any]]] = []
    for finding, rule in candidates:
        selected.append((finding, rule))
    comments: list[dict[str, Any]] = []
    for finding, rule in selected:
        source = await mcp_client.call_tool("get_source_excerpt", {"atom_id": rule["provenance"][0]})
        comments.append(
            {
                "rule_id": rule["rule_id"],
                "related_rule_ids": [rule["rule_id"]],
                "angle": rule["angle"],
                "severity": rule["severity"],
                "scope": rule["scope"],
                "group_id": rule.get("group_id"),
                "scan_stage": finding.scan_stage,
                "statement": rule["statement"],
                "why_it_applies": finding.why_it_applies,
                "diff_evidence": finding.diff_evidence,
                "confidence": finding.confidence,
                "source_atom_id": source["atom_id"],
                "source_path": source["source_path"],
                "source_start_line": source["start_line"],
                "source_end_line": source["end_line"],
                "source_excerpt": source["original_text"].strip(),
            }
        )
    return dedupe_comments(comments)


def render_markdown_report(metadata: dict[str, Any], comments: list[dict[str, Any]]) -> str:
    lines = [
        "# Reviewer Report",
        "",
        f"- Target: {metadata['target']}",
        f"- Reviewer version: `{metadata.get('reviewer_version', 'unknown')}`",
        f"- Model available: `{metadata['llm_available']}`",
        f"- Model: `{metadata['model']}`",
        f"- Angle plan count: {len(metadata['angle_plan'])}",
        f"- Candidate rule count: {metadata['candidate_rule_count']}",
        f"- Findings: {len(comments)}",
        "",
    ]
    if metadata["angle_plan"]:
        lines.append("## Angle Plan")
        lines.append("")
        for item in metadata["angle_plan"]:
            lines.append(f"- `{item['angle']}` query=`{item['query']}` — {item['why']}")
        lines.append("")
    if not comments:
        lines.append("No rule-grounded findings were emitted.")
        lines.append("")
        return "\n".join(lines)
    for comment in comments:
        lines.append(f"## {comment['rule_id']} — {comment['statement']}")
        lines.append("")
        lines.append(f"- Angle: `{comment['angle']}`")
        lines.append(f"- Severity: `{comment['severity']}`")
        lines.append(f"- Scope: `{comment['scope']}`")
        lines.append(f"- Scan stage: `{comment.get('scan_stage', 'primary')}`")
        if len(comment.get("related_rule_ids", [])) > 1:
            lines.append(f"- Related rule ids: `{', '.join(comment['related_rule_ids'])}`")
        lines.append(f"- Why it applies: {comment['why_it_applies']}")
        lines.append(f"- Diff evidence: `{comment['diff_evidence']}`")
        lines.append(
            f"- Source excerpt (`{comment['source_atom_id']}` from `{comment['source_path']}` lines {comment['source_start_line']}-{comment['source_end_line']}`):"
        )
        lines.append("")
        lines.append("```text")
        lines.append(comment["source_excerpt"])
        lines.append("```")
        lines.append("")
    return "\n".join(lines)


async def review_diff_text(
    diff_text: str,
    target_label: str = "<inline diff>",
    api_key: str | None = None,
    base_url: str | None = None,
    model: str | None = None,
) -> dict[str, Any]:
    llm = CodexCompatLLM(api_key=api_key, base_url=base_url, model=model)
    async with MCPRuleClient(SERVER_PATH) as mcp_client:
        angles = (await mcp_client.call_tool("list_angles"))["angles"]
        angle_plan = await build_angle_plan(llm, diff_text, angles)
        candidate_rules = await collect_candidate_rules(mcp_client, angle_plan, diff_text)
        primary_findings = await judge_rules_with_llm(llm, diff_text, candidate_rules) if candidate_rules else []
        secondary_findings = await secondary_scan_findings(
            mcp_client,
            angles,
            diff_text,
            {finding.rule_id for finding in primary_findings},
        )
        findings = primary_findings + secondary_findings
        comments = await hydrate_findings(mcp_client, findings)

    metadata = {
        "target": target_label,
        "reviewer_version": REVIEWER_VERSION,
        "llm_available": llm.available,
        "model": llm.model,
        "base_url": llm.base_url,
        "reasoning_effort": llm.reasoning_effort,
        "angle_plan": [item.__dict__ for item in angle_plan],
        "candidate_rule_count": len(candidate_rules),
        "primary_finding_count": len(primary_findings),
        "secondary_finding_count": len(secondary_findings),
        "changed_line_count": changed_line_count(diff_text),
    }
    return {
        "metadata": metadata,
        "comments": comments,
        "markdown": render_markdown_report(metadata, comments),
    }


async def review_lean_code(
    lean_code: str,
    file_name: str = "Untitled.lean",
    api_key: str | None = None,
    base_url: str | None = None,
    model: str | None = None,
) -> dict[str, Any]:
    synthetic_diff = lean_to_synthetic_diff(lean_code, file_name=file_name)
    return await review_diff_text(
        synthetic_diff,
        target_label=file_name,
        api_key=api_key,
        base_url=base_url,
        model=model,
    )


async def review_lean_file(
    file_path: str,
    api_key: str | None = None,
    base_url: str | None = None,
    model: str | None = None,
) -> dict[str, Any]:
    path = Path(file_path)
    lean_code = path.read_text(encoding="utf-8")
    return await review_lean_code(
        lean_code,
        file_name=path.name,
        api_key=api_key,
        base_url=base_url,
        model=model,
    )


async def review_target(target: str) -> dict[str, Any]:
    target_text = load_diff_text(target)
    if target.lower().endswith(".lean"):
        return await review_lean_code(target_text, file_name=Path(target).name)
    return await review_diff_text(target_text, target_label=target)


def write_review_outputs(payload: dict[str, Any], output_prefix: Path) -> dict[str, Any]:
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = output_prefix.with_suffix(".json")
    md_path = output_prefix.with_suffix(".md")
    json_payload = {"metadata": payload["metadata"], "comments": payload["comments"]}
    json_path.write_text(json.dumps(json_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(payload["markdown"] + "\n", encoding="utf-8")
    return {
        "ok": True,
        "target": payload["metadata"]["target"],
        "llm_available": payload["metadata"]["llm_available"],
        "comment_count": len(payload["comments"]),
        "json_output": str(json_path),
        "markdown_output": str(md_path),
    }


async def run_review(target: str, output_prefix: Path) -> dict[str, Any]:
    payload = await review_target(target)
    return write_review_outputs(payload, output_prefix)


def cli_main() -> None:
    parser = argparse.ArgumentParser(description="Run the LLM-driven mathlib reviewer against a diff.")
    parser.add_argument("target", help="Diff file path, HTTP(S) URL, or '-' for stdin.")
    parser.add_argument(
        "--output-prefix",
        default=str(SCRIPT_ROOT.parent / "codex_adapter" / "reviewer_agent_report"),
        help="Output file prefix; .json and .md will be added.",
    )
    args = parser.parse_args()
    result = asyncio.run(run_review(args.target, Path(args.output_prefix)))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    cli_main()
