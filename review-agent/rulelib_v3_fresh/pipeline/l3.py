from __future__ import annotations

import json
import os
import shutil
import sqlite3
from collections import defaultdict
from pathlib import Path
from typing import Any

from .common import load_jsonl, write_json, write_text
from .constants import ANGLE_SPECS, RUNTIME_VERSION

TOOLS_SPEC = [
    {
        "name": "search_rules",
        "description": "Search consolidated rules with optional FTS query plus angle/scope/severity filters.",
        "parameters": {
            "angle": "optional angle slug",
            "query": "optional free-text query",
            "scope": "optional scope filter",
            "severity": "optional severity filter",
            "limit": "optional integer, default 10, max 50",
        },
    },
    {
        "name": "get_rule",
        "description": "Fetch one consolidated rule by rule_id, including provenance and examples.",
        "parameters": {"rule_id": "required rule id"},
    },
    {
        "name": "list_angles",
        "description": "List all 15 frozen angles with counts and definitions.",
        "parameters": {},
    },
    {
        "name": "get_angle_rulebook",
        "description": "Read the markdown rulebook for one angle from shared_artifacts/rulebooks.",
        "parameters": {"angle": "required angle slug"},
    },
    {
        "name": "get_source_excerpt",
        "description": "Fetch the original L0 source excerpt for one provenance atom.",
        "parameters": {"atom_id": "required atom id"},
    },
]


def _severity_sort_key(severity: str) -> int:
    return {"must": 0, "should": 1, "may": 2}.get(severity, 9)


def _json_text(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


def _copy_tree_markdown(src_dir: Path, dst_dir: Path) -> int:
    dst_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for source in sorted(src_dir.glob("*.md")):
        shutil.copy2(source, dst_dir / source.name)
        count += 1
    return count


def build_reviewer_pack(rules: list[dict[str, Any]]) -> dict[str, Any]:
    grouped: dict[str, dict[str, list[dict[str, Any]]]] = {}
    for spec in ANGLE_SPECS:
        grouped[spec.slug] = {"must": [], "should": [], "may": []}
    for rule in rules:
        grouped[rule["angle"]][rule["severity"]].append(
            {
                "rule_id": rule["rule_id"],
                "statement": rule["statement"],
                "scope": rule["scope"],
                "rationale": rule["rationale"],
                "conflicts_with": rule["conflicts_with"],
            }
        )
    return {
        "runtime_version": RUNTIME_VERSION,
        "generated_from": "L2_consolidated/rules.jsonl",
        "angles": [
            {
                "angle": spec.slug,
                "title": spec.title,
                "must": grouped[spec.slug]["must"],
                "should": grouped[spec.slug]["should"],
                "may": grouped[spec.slug]["may"],
            }
            for spec in ANGLE_SPECS
        ],
    }


def build_modifier_pack(rules: list[dict[str, Any]]) -> dict[str, Any]:
    by_scope: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rule in rules:
        by_scope[rule["scope"]].append(
            {
                "rule_id": rule["rule_id"],
                "angle": rule["angle"],
                "severity": rule["severity"],
                "statement": rule["statement"],
                "examples_negative": rule["examples_negative"],
            }
        )
    return {
        "runtime_version": RUNTIME_VERSION,
        "generated_from": "L2_consolidated/rules.jsonl",
        "rules_by_scope": dict(sorted(by_scope.items())),
    }


def build_skill_export_markdown(rules: list[dict[str, Any]]) -> str:
    by_angle: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rule in rules:
        by_angle[rule["angle"]].append(rule)
    lines = [
        "# Skill Export",
        "",
        "This runtime export is generated automatically from L2 and should not be edited by hand.",
        "",
    ]
    for spec in ANGLE_SPECS:
        lines.append(f"## Angle {spec.angle_id:02d} — {spec.title}")
        lines.append("")
        angle_rules = sorted(
            by_angle.get(spec.slug, []),
            key=lambda item: (_severity_sort_key(item["severity"]), item["statement"]),
        )
        if not angle_rules:
            lines.append("No rules exported for this angle.")
            lines.append("")
            continue
        for rule in angle_rules:
            lines.append(
                f"- `{rule['severity']}` `{rule['scope']}` `{rule['rule_id']}` — {rule['statement']}"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def build_shared_artifacts(dataset_root: Path) -> dict[str, Any]:
    shared_root = dataset_root / "L3_runtime" / "shared_artifacts"
    shared_root.mkdir(parents=True, exist_ok=True)
    shutil.copy2(dataset_root / "L1_classified" / "angle_spec.md", shared_root / "angle_spec.md")
    rulebook_count = _copy_tree_markdown(dataset_root / "L2_consolidated" / "rulebooks", shared_root / "rulebooks")
    write_text(
        shared_root / "README.md",
        "\n".join(
            [
                "# Shared Artifacts",
                "",
                "Frozen artifacts mirrored from L1/L2 for runtime consumers.",
                "",
                "- `angle_spec.md` is copied from `L1_classified/angle_spec.md`.",
                "- `rulebooks/` is copied from `L2_consolidated/rulebooks/`.",
                "",
            ]
        ),
    )
    return {"shared_rulebook_count": rulebook_count}


def build_mcp_data(dataset_root: Path, rules: list[dict[str, Any]]) -> dict[str, Any]:
    mcp_root = dataset_root / "L3_runtime" / "mcp_server"
    data_root = mcp_root / "data"
    data_root.mkdir(parents=True, exist_ok=True)
    db_path = data_root / "rules.sqlite"
    if db_path.exists():
        db_path.unlink()

    atoms = load_jsonl(dataset_root / "L0_archive" / "atoms.jsonl")
    connection = sqlite3.connect(db_path)
    try:
        cursor = connection.cursor()
        cursor.executescript(
            """
            PRAGMA journal_mode = WAL;
            PRAGMA synchronous = NORMAL;

            CREATE TABLE rules (
              rule_id TEXT PRIMARY KEY,
              angle TEXT NOT NULL,
              statement TEXT NOT NULL,
              rationale TEXT,
              severity TEXT NOT NULL,
              scope TEXT NOT NULL,
              group_id TEXT,
              provenance TEXT,
              conflicts_with TEXT,
              examples_positive TEXT,
              examples_negative TEXT
            );
            CREATE INDEX idx_rules_angle ON rules(angle);
            CREATE INDEX idx_rules_severity ON rules(severity);
            CREATE INDEX idx_rules_scope ON rules(scope);
            CREATE INDEX idx_rules_group_id ON rules(group_id);

            CREATE TABLE atoms (
              atom_id TEXT PRIMARY KEY,
              source_family TEXT NOT NULL,
              source_path TEXT NOT NULL,
              start_line INTEGER,
              end_line INTEGER,
              original_text TEXT NOT NULL
            );

            CREATE TABLE angles (
              slug TEXT PRIMARY KEY,
              angle_id INTEGER NOT NULL,
              title TEXT NOT NULL,
              definition TEXT NOT NULL
            );

            CREATE VIRTUAL TABLE rules_fts USING fts5(
              rule_id UNINDEXED,
              statement,
              rationale,
              tokenize = 'unicode61'
            );
            """
        )
        cursor.executemany(
            """
            INSERT INTO rules (
              rule_id, angle, statement, rationale, severity, scope, group_id,
              provenance, conflicts_with, examples_positive, examples_negative
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    rule["rule_id"],
                    rule["angle"],
                    rule["statement"],
                    rule["rationale"],
                    rule["severity"],
                    rule["scope"],
                    rule.get("group_id"),
                    _json_text(rule["provenance"]),
                    _json_text(rule["conflicts_with"]),
                    _json_text(rule["examples_positive"]),
                    _json_text(rule["examples_negative"]),
                )
                for rule in rules
            ],
        )
        cursor.executemany(
            "INSERT INTO rules_fts (rule_id, statement, rationale) VALUES (?, ?, ?)",
            [(rule["rule_id"], rule["statement"], rule["rationale"]) for rule in rules],
        )
        cursor.executemany(
            """
            INSERT INTO atoms (
              atom_id, source_family, source_path, start_line, end_line, original_text
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    atom["atom_id"],
                    atom["source_family"],
                    atom["source_path"],
                    atom["start_line"],
                    atom["end_line"],
                    atom["original_text"],
                )
                for atom in atoms
            ],
        )
        cursor.executemany(
            "INSERT INTO angles (slug, angle_id, title, definition) VALUES (?, ?, ?, ?)",
            [(spec.slug, spec.angle_id, spec.title, spec.definition) for spec in ANGLE_SPECS],
        )
        connection.commit()
    finally:
        connection.close()

    write_json(
        mcp_root / "tools.json",
        {
            "server_name": "mathlib_rules",
            "transport": "stdio",
            "database": "data/rules.sqlite",
            "tools": TOOLS_SPEC,
        },
    )
    write_text(
        mcp_root / "README.md",
        "\n".join(
            [
                "# MCP Server",
                "",
                "Runtime server for querying frozen mathlib review rules over stdio MCP.",
                "",
                "## Launch",
                "",
                "```bash",
                "python server.py",
                "```",
                "",
                "## Validation",
                "",
                "```bash",
                "python test_mcp.py",
                "```",
                "",
                "The runtime data store lives in `data/rules.sqlite` and is rebuilt by `python build/build_l3.py`.",
                "",
            ]
        ),
    )
    write_text(
        mcp_root / "pyproject.toml",
        "\n".join(
            [
                "[project]",
                'name = "mathlib-review-mcp"',
                'version = "0.1.0"',
                'description = "Frozen MCP runtime for mathlib review rules"',
                'requires-python = ">=3.10"',
                'dependencies = ["mcp>=1.0", "exceptiongroup>=1.0; python_version < \\"3.11\\""]',
                "",
                "[tool.setuptools]",
                "py-modules = []",
                "",
            ]
        ),
    )
    return {"sqlite_rule_count": len(rules), "sqlite_atom_count": len(atoms)}


def _angle_summary_lines() -> list[str]:
    lines: list[str] = []
    for spec in ANGLE_SPECS:
        lines.append(f"- `{spec.slug}`: {spec.definition}")
    return lines


def build_codex_adapter(dataset_root: Path) -> None:
    adapter_root = dataset_root / "L3_runtime" / "codex_adapter"
    prompts_root = adapter_root / "prompts"
    prompts_root.mkdir(parents=True, exist_ok=True)
    server_path = dataset_root / "L3_runtime" / "mcp_server" / "server.py"
    agents_lines = [
        "# Mathlib Rules Adapter",
        "",
        "Use the `mathlib_rules` MCP server as the primary retrieval layer for review decisions.",
        "",
        "Review workflow:",
        "",
        "1. Read the diff and note likely risk areas.",
        "2. Call `list_angles` to orient yourself if needed.",
        "3. Call `search_rules` with targeted angle/query/scope/severity filters.",
        "4. For any rule you cite, call `get_rule` and then `get_source_excerpt` for at least one provenance atom.",
        "5. Write comments that include `rule_id`, rule statement, and a short source-grounded explanation.",
        "",
        "Frozen angle summaries:",
        "",
        *_angle_summary_lines(),
        "",
    ]
    write_text(adapter_root / "AGENTS.md", "\n".join(agents_lines))

    review_prompt = [
        "# Review Prompt",
        "",
        "Goal: review a Lean diff against the frozen mathlib rules MCP server.",
        "",
        "Procedure:",
        "",
        "1. Inspect the diff and identify 2-5 likely relevant angles.",
        "2. For each angle, call `search_rules` with concrete query terms from the diff.",
        "3. For each likely finding, call `get_rule` and then `get_source_excerpt` for supporting provenance.",
        "4. Emit comments only when the diff appears to violate or risk violating a retrieved rule.",
        "",
        "Comment format:",
        "",
        "- `rule_id`: ...",
        "- `severity`: ...",
        "- `statement`: ...",
        "- `why_it_applies`: ...",
        "- `source_excerpt`: ...",
        "",
    ]
    write_text(prompts_root / "review.md", "\n".join(review_prompt))

    modify_prompt = [
        "# Modify Prompt",
        "",
        "Goal: repair code after a rule-grounded review comment.",
        "",
        "Procedure:",
        "",
        "1. Parse the comment and collect every cited `rule_id`.",
        "2. Call `get_rule` for each cited rule.",
        "3. If the fix is unclear, call `get_source_excerpt` on one or more provenance atoms.",
        "4. Make the smallest code change that satisfies the cited rule without introducing unrelated churn.",
        "5. Summarize the fix in terms of the rule statement, not just the code delta.",
        "",
    ]
    write_text(prompts_root / "modify.md", "\n".join(modify_prompt))

    write_text(
        adapter_root / "config_snippet.toml",
        "\n".join(
            [
                "[mcp_servers.mathlib_rules]",
                'command = "python3"',
                f'args = ["{server_path}"]',
                "",
            ]
        ),
    )


def build_claude_skill(dataset_root: Path) -> None:
    skill_root = dataset_root / "L3_runtime" / "claude_skill"
    skill_root.mkdir(parents=True, exist_ok=True)
    references_path = skill_root / "references"
    target = Path("..") / "shared_artifacts" / "rulebooks"
    if references_path.exists() or references_path.is_symlink():
        if references_path.is_dir() and not references_path.is_symlink():
            shutil.rmtree(references_path)
        else:
            references_path.unlink()
    os.symlink(target, references_path)

    skill_lines = [
        "# Mathlib Review Skill",
        "",
        "This skill uses the `mathlib_rules` MCP server and the frozen rulebooks in `references/`.",
        "",
        "Workflow:",
        "",
        "1. Read the diff or review request.",
        "2. Use `list_angles` and `search_rules` to retrieve likely rules.",
        "3. Use `get_rule` and `get_source_excerpt` before citing a rule in feedback.",
        "4. Prefer precise rule-grounded comments over broad style summaries.",
        "",
        "Angles:",
        "",
        *_angle_summary_lines(),
        "",
    ]
    write_text(skill_root / "SKILL.md", "\n".join(skill_lines))


def build_l3(dataset_root: Path) -> dict[str, Any]:
    rules = load_jsonl(dataset_root / "L2_consolidated/rules.jsonl")
    l3_root = dataset_root / "L3_runtime"
    reviewer_pack = build_reviewer_pack(rules)
    modifier_pack = build_modifier_pack(rules)
    write_json(l3_root / "reviewer_pack_v1/reviewer_pack.json", reviewer_pack)
    write_json(l3_root / "modifier_pack_v1/modifier_pack.json", modifier_pack)
    write_text(l3_root / "skill_exports/reviewer_skill_export.md", build_skill_export_markdown(rules))
    write_json(l3_root / "skill_exports/reviewer_skill_export.json", {"rule_count": len(rules)})

    shared_summary = build_shared_artifacts(dataset_root)
    sqlite_summary = build_mcp_data(dataset_root, rules)
    build_codex_adapter(dataset_root)
    build_claude_skill(dataset_root)

    return {
        "runtime_rule_count": len(rules),
        **shared_summary,
        **sqlite_summary,
    }
