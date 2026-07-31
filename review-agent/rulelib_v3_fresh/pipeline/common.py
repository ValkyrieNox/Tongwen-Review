from __future__ import annotations

import hashlib
import json
import re
from bisect import bisect_right
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence


DATASET_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = DATASET_ROOT.parent
SOURCE_ROOT = PROJECT_ROOT / "source-families"

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_]*|[↔≤≥=<>]+")
STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "if",
    "in",
    "into",
    "is",
    "it",
    "of",
    "on",
    "or",
    "that",
    "the",
    "their",
    "then",
    "this",
    "to",
    "use",
    "when",
    "with",
}


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, text: str) -> None:
    ensure_dir(path.parent)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, data: Any) -> None:
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def write_jsonl(path: Path, records: Iterable[dict[str, Any]]) -> None:
    ensure_dir(path.parent)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    if not path.exists():
        return records
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def stable_hash(parts: Sequence[str], length: int = 16) -> str:
    joined = "||".join(parts)
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()[:length]


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_markdown(text: str) -> str:
    lines: list[str] = []
    in_fence = False
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = re.sub(r"^\s{0,3}#{1,6}\s*", "", line)
        line = re.sub(r"^\s{0,3}>\s?", "", line)
        line = re.sub(r"^\s*([-*+]|\d+\.)\s+", "", line)
        line = line.replace("**", "").replace("__", "").replace("`", "")
        if line.strip():
            lines.append(line)
    return normalize_space(" ".join(lines))


def truncate(text: str, limit: int = 220) -> str:
    compact = normalize_space(text)
    if len(compact) <= limit:
        return compact
    return compact[: limit - 1].rstrip() + "…"


def slugify(text: str) -> str:
    value = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").lower()
    return value or "untitled"


def tokenize(text: str) -> list[str]:
    tokens = [match.group(0).lower() for match in TOKEN_RE.finditer(text)]
    normalized = [normalize_token(token) for token in tokens]
    return [token for token in normalized if token and token not in STOPWORDS]


def normalize_token(token: str) -> str:
    token = token.lower()
    if token.endswith("ies") and len(token) > 4:
        return token[:-3] + "y"
    if token.endswith("es") and len(token) > 4:
        return token[:-2]
    if token.endswith("s") and len(token) > 3 and not token.endswith("ss"):
        return token[:-1]
    return token


def line_start_offsets(text: str) -> list[int]:
    offsets = [0]
    for index, char in enumerate(text):
        if char == "\n":
            offsets.append(index + 1)
    return offsets


def offset_to_line(offsets: Sequence[int], offset: int) -> int:
    return bisect_right(offsets, offset)  # 1-indexed line number


def text_slice_for_lines(text: str, offsets: Sequence[int], start_line: int, end_line: int) -> str:
    start_offset = offsets[start_line - 1]
    end_offset = offsets[end_line] if end_line < len(offsets) else len(text)
    return text[start_offset:end_offset]


def relative_posix(path: Path, base: Path | None = None) -> str:
    anchor = base or PROJECT_ROOT
    return path.relative_to(anchor).as_posix()


def sentence_candidates(text: str) -> Iterator[str]:
    for piece in re.split(r"(?<=[.!?])\s+", normalize_space(text)):
        if piece:
            yield piece
