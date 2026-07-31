from __future__ import annotations

from typing import Any

from .common import PROJECT_ROOT, SOURCE_ROOT, write_text
from .constants import INGESTION_VERSION, PARSER_SPEC, SOURCE_FILES


def manifest_dict() -> dict[str, Any]:
    return {
        "ingestion_version": INGESTION_VERSION,
        "source_root": SOURCE_ROOT.relative_to(PROJECT_ROOT).as_posix(),
        "included_source_file_count": len(SOURCE_FILES),
        "source_families": sorted({entry["source_family"] for entry in SOURCE_FILES}),
        "parser_spec": PARSER_SPEC,
        "source_files": SOURCE_FILES,
    }


def _yaml_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    if "\n" in text:
        raise ValueError("Multiline scalars should be handled by _yaml_lines.")
    if text == "" or any(char in text for char in ':#[]{},"\''):
        escaped = text.replace('"', '\\"')
        return f'"{escaped}"'
    return text


def _yaml_lines(value: Any, indent: int = 0) -> list[str]:
    prefix = " " * indent
    if isinstance(value, dict):
        lines: list[str] = []
        for key, item in value.items():
            if isinstance(item, (dict, list)):
                lines.append(f"{prefix}{key}:")
                lines.extend(_yaml_lines(item, indent + 2))
            elif isinstance(item, str) and "\n" in item:
                lines.append(f"{prefix}{key}: |-")
                for line in item.splitlines():
                    lines.append(f"{prefix}  {line}")
            else:
                lines.append(f"{prefix}{key}: {_yaml_scalar(item)}")
        return lines
    if isinstance(value, list):
        lines = []
        for item in value:
            if isinstance(item, (dict, list)):
                lines.append(f"{prefix}-")
                nested = _yaml_lines(item, indent + 2)
                if nested:
                    first = nested[0]
                    lines[-1] = f"{prefix}- {first.strip()}"
                    lines.extend(nested[1:])
            elif isinstance(item, str) and "\n" in item:
                lines.append(f"{prefix}- |-")
                for line in item.splitlines():
                    lines.append(f"{prefix}  {line}")
            else:
                lines.append(f"{prefix}- {_yaml_scalar(item)}")
        return lines
    return [f"{prefix}{_yaml_scalar(value)}"]


def write_manifest(path) -> None:
    yaml_text = "\n".join(_yaml_lines(manifest_dict())) + "\n"
    write_text(path, yaml_text)
