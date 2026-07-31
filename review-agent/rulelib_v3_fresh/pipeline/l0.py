from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from .common import (
    SOURCE_ROOT,
    ensure_dir,
    line_start_offsets,
    offset_to_line,
    relative_posix,
    strip_markdown,
    stable_hash,
    tokenize,
    text_slice_for_lines,
    write_json,
    write_jsonl,
)
from .constants import (
    INGESTION_VERSION,
    SHORT_BULLET_GROUP_LEADIN_MAX_TOKENS,
    SHORT_BULLET_GROUP_MAX_TOKENS,
    SHORT_BULLET_GROUP_MIN_ITEMS,
    SHORT_BULLET_GROUP_SOURCES,
    SOURCE_FILES,
)
from .manifest import write_manifest

HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*$")
BULLET_RE = re.compile(r"^(\s*)([-*+]|\d+\.)\s+")
CHECKLIST_RE = re.compile(r"^(\s*)([-*+])\s+\[( |x|X)\]\s+")
FENCE_RE = re.compile(r"^\s*```")


def make_atom(
    *,
    source_family: str,
    source_path: str,
    text: str,
    offsets: list[int],
    start_line: int,
    end_line: int,
    native_kind: str,
    native_context: dict[str, Any],
    original_text_override: str | None = None,
) -> dict[str, Any]:
    original_text = original_text_override or text_slice_for_lines(text, offsets, start_line, end_line)
    atom_id = stable_hash(
        [
            source_path,
            f"{start_line}:{end_line}",
            original_text,
        ]
    )
    return {
        "atom_id": atom_id,
        "source_family": source_family,
        "source_path": source_path,
        "start_line": start_line,
        "end_line": end_line,
        "original_text": original_text,
        "native_kind": native_kind,
        "native_context": native_context,
        "ingestion_version": INGESTION_VERSION,
    }


def trimmed_line(raw_line: str) -> str:
    return raw_line.rstrip("\r\n")


def collect_bullet_block(lines: list[str], start_index: int) -> int:
    start_indent = len(BULLET_RE.match(trimmed_line(lines[start_index])).group(1))
    in_fence = False
    saw_blank = False
    index = start_index
    while index < len(lines):
        current = trimmed_line(lines[index])
        if index != start_index and not in_fence and HEADING_RE.match(current):
            break
        if FENCE_RE.match(current):
            in_fence = not in_fence
            saw_blank = False
            index += 1
            continue
        if in_fence:
            index += 1
            continue
        bullet_match = BULLET_RE.match(current)
        if index != start_index and bullet_match:
            indent = len(bullet_match.group(1))
            if indent <= start_indent:
                break
        if current.strip() == "":
            saw_blank = True
            index += 1
            continue
        if saw_blank:
            indent = len(current) - len(current.lstrip(" "))
            if indent <= start_indent and not current.startswith("|"):
                break
        saw_blank = False
        index += 1
    return index - 1


def short_bullet_group_enabled(source_path: str) -> bool:
    return source_path in SHORT_BULLET_GROUP_SOURCES


def token_count_for_line_block(lines: list[str], start_index: int, end_index: int) -> int:
    plain = strip_markdown("".join(lines[start_index : end_index + 1]))
    return len(tokenize(plain))


def collect_short_bullet_group(lines: list[str], start_index: int) -> list[tuple[int, int]]:
    first_match = BULLET_RE.match(trimmed_line(lines[start_index]))
    if first_match is None:
        return []
    base_indent = len(first_match.group(1))
    cursor = start_index
    blocks: list[tuple[int, int]] = []
    while cursor < len(lines):
        line = trimmed_line(lines[cursor])
        bullet_match = BULLET_RE.match(line)
        if bullet_match is None or len(bullet_match.group(1)) != base_indent:
            break
        block_end = collect_bullet_block(lines, cursor)
        if token_count_for_line_block(lines, cursor, block_end) > SHORT_BULLET_GROUP_MAX_TOKENS:
            break
        blocks.append((cursor, block_end))
        cursor = block_end + 1
        while cursor < len(lines) and trimmed_line(lines[cursor]).strip() == "":
            cursor += 1
        if cursor < len(lines) and HEADING_RE.match(trimmed_line(lines[cursor])):
            break
    if len(blocks) < SHORT_BULLET_GROUP_MIN_ITEMS:
        return []
    return blocks


def parse_markdownish(source_family: str, source_path: str, text: str) -> list[dict[str, Any]]:
    lines = text.splitlines(keepends=True)
    offsets = line_start_offsets(text)
    atoms: list[dict[str, Any]] = []
    headings: list[tuple[int, str]] = []
    current_start: int | None = None
    current_end: int | None = None
    current_kind = "prose_paragraph"
    current_context: dict[str, Any] = {"headings": []}
    in_fence = False
    merge_short_bullets = short_bullet_group_enabled(source_path)

    def flush_current() -> None:
        nonlocal current_start, current_end, current_kind, current_context
        if current_start is None or current_end is None:
            return
        atom_text = text_slice_for_lines(text, offsets, current_start, current_end)
        if current_context.get("heading_level") is not None:
            heading_line, _, remainder = atom_text.partition("\n")
            if HEADING_RE.match(trimmed_line(heading_line)) and not remainder.strip():
                current_start = None
                current_end = None
                current_kind = "prose_paragraph"
                current_context = {"headings": [title for _, title in headings]}
                return
        if atom_text.strip():
            atoms.append(
                make_atom(
                    source_family=source_family,
                    source_path=source_path,
                    text=text,
                    offsets=offsets,
                    start_line=current_start,
                    end_line=current_end,
                    native_kind=current_kind,
                    native_context=current_context,
                )
            )
        current_start = None
        current_end = None
        current_kind = "prose_paragraph"
        current_context = {"headings": [title for _, title in headings]}

    index = 0
    while index < len(lines):
        line_number = index + 1
        raw_line = lines[index]
        line = trimmed_line(raw_line)
        if FENCE_RE.match(line):
            if current_start is None:
                current_start = line_number
                current_end = line_number
                current_context = {"headings": [title for _, title in headings]}
                current_kind = "markdown_rule_unit" if headings else "prose_paragraph"
            else:
                current_end = line_number
            in_fence = not in_fence
            index += 1
            continue
        if in_fence:
            if current_start is None:
                current_start = line_number
                current_context = {"headings": [title for _, title in headings]}
            current_end = line_number
            index += 1
            continue
        heading_match = HEADING_RE.match(line)
        if heading_match:
            flush_current()
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            while headings and headings[-1][0] >= level:
                headings.pop()
            headings.append((level, title))
            current_start = line_number
            current_end = line_number
            current_kind = "markdown_rule_unit"
            current_context = {
                "headings": [item for _, item in headings],
                "heading_level": level,
            }
            index += 1
            continue
        if BULLET_RE.match(line):
            grouped_blocks = collect_short_bullet_group(lines, index) if merge_short_bullets else []
            if grouped_blocks:
                start_line_number = line_number
                if current_start is not None and current_end is not None:
                    lead_text = text_slice_for_lines(text, offsets, current_start, current_end)
                    lead_plain = strip_markdown(lead_text)
                    if lead_plain.endswith(":") and len(tokenize(lead_plain)) <= SHORT_BULLET_GROUP_LEADIN_MAX_TOKENS:
                        start_line_number = current_start
                        current_start = None
                        current_end = None
                        current_kind = "prose_paragraph"
                        current_context = {"headings": [title for _, title in headings]}
                    else:
                        flush_current()
                else:
                    flush_current()
                end_line = grouped_blocks[-1][1] + 1
                atoms.append(
                    make_atom(
                        source_family=source_family,
                        source_path=source_path,
                        text=text,
                        offsets=offsets,
                        start_line=start_line_number,
                        end_line=end_line,
                        native_kind="markdown_bullet_group",
                        native_context={
                            "headings": [item for _, item in headings],
                            "grouped_bullet_count": len(grouped_blocks),
                            "bullet_marker": BULLET_RE.match(line).group(2),
                        },
                    )
                )
                index = end_line
                continue
            flush_current()
            end_line = collect_bullet_block(lines, index) + 1
            atoms.append(
                make_atom(
                    source_family=source_family,
                    source_path=source_path,
                    text=text,
                    offsets=offsets,
                    start_line=line_number,
                    end_line=end_line,
                    native_kind="checklist_bullet" if CHECKLIST_RE.match(line) else "markdown_rule_unit",
                    native_context={
                        "headings": [item for _, item in headings],
                        "bullet_marker": BULLET_RE.match(line).group(2),
                    },
                )
            )
            index = end_line
            continue
        if current_start is None:
            current_start = line_number
            current_end = line_number
            current_kind = "markdown_rule_unit" if headings else "prose_paragraph"
            current_context = {"headings": [item for _, item in headings]}
        else:
            current_end = line_number
        index += 1
    flush_current()
    return atoms


def parse_json_records(source_family: str, source_path: str, text: str) -> list[dict[str, Any]]:
    decoder = json.JSONDecoder()
    offsets = line_start_offsets(text)
    atoms: list[dict[str, Any]] = []
    cursor = 0
    while cursor < len(text) and text[cursor].isspace():
        cursor += 1
    if cursor >= len(text) or text[cursor] != "[":
        raise ValueError(f"{source_path} is expected to be a top-level JSON array.")
    cursor += 1
    index = 0
    while cursor < len(text):
        while cursor < len(text) and text[cursor].isspace():
            cursor += 1
        if cursor < len(text) and text[cursor] == ",":
            cursor += 1
            continue
        while cursor < len(text) and text[cursor].isspace():
            cursor += 1
        if cursor < len(text) and text[cursor] == "]":
            break
        start_offset = cursor
        value, end_offset = decoder.raw_decode(text, cursor)
        start_line = offset_to_line(offsets, start_offset)
        end_probe = max(start_offset, end_offset - 1)
        end_line = offset_to_line(offsets, end_probe)
        atoms.append(
            make_atom(
                source_family=source_family,
                source_path=source_path,
                text=text,
                offsets=offsets,
                start_line=start_line,
                end_line=end_line,
                native_kind="json_record",
                native_context={
                    "json_path": f"$[{index}]",
                    "top_level_index": index,
                    "record_type": type(value).__name__,
                },
                original_text_override=text[start_offset:end_offset],
            )
        )
        index += 1
        cursor = end_offset
    return atoms


def parse_source(entry: dict[str, Any]) -> list[dict[str, Any]]:
    source_path = entry["source_path"]
    source_family = entry["source_family"]
    text = (SOURCE_ROOT / source_path).read_text(encoding="utf-8")
    parser_kind = entry["parser"]
    if parser_kind == "json":
        return parse_json_records(source_family, source_path, text)
    return parse_markdownish(source_family, source_path, text)


def per_source_output_path(entry: dict[str, Any]) -> Path:
    stem = Path(entry["source_path"]).with_suffix(".jsonl")
    family_root = Path("L0_archive/per_source") / entry["source_family"]
    return family_root / stem


def build_l0(dataset_root: Path) -> dict[str, Any]:
    archive_root = dataset_root / "L0_archive"
    ensure_dir(archive_root / "per_source")

    all_atoms: list[dict[str, Any]] = []
    per_source_summary: list[dict[str, Any]] = []
    for entry in SOURCE_FILES:
        atoms = parse_source(entry)
        all_atoms.extend(atoms)
        output_path = dataset_root / per_source_output_path(entry)
        write_jsonl(output_path, atoms)
        per_source_summary.append(
            {
                "source_family": entry["source_family"],
                "source_path": entry["source_path"],
                "parser": entry["parser"],
                "atom_count": len(atoms),
                "output_path": relative_posix(output_path, dataset_root),
            }
        )

    atoms_path = archive_root / "atoms.jsonl"
    write_jsonl(atoms_path, all_atoms)
    write_manifest(archive_root / "parser_manifest.yaml")
    write_json(archive_root / "build_summary.json", {"atom_count": len(all_atoms), "sources": per_source_summary})
    return {"atom_count": len(all_atoms), "source_count": len(SOURCE_FILES)}
