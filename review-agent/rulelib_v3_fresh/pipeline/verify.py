from __future__ import annotations

import sqlite3
from collections import Counter
from pathlib import Path
from typing import Any

from .common import load_json, load_jsonl, write_json, write_text
from .constants import ANGLE_SPECS, META_PRIMARY_ANGLE, SOURCE_FILES


def verify(dataset_root: Path) -> dict[str, Any]:
    issues: list[str] = []

    l0_atoms = load_jsonl(dataset_root / "L0_archive/atoms.jsonl")
    l1_atoms = load_jsonl(dataset_root / "L1_classified/classified_atoms.jsonl")
    l2_rules = load_jsonl(dataset_root / "L2_consolidated/rules.jsonl")
    reviewer_pack = load_json(dataset_root / "L3_runtime/reviewer_pack_v1/reviewer_pack.json")
    modifier_pack = load_json(dataset_root / "L3_runtime/modifier_pack_v1/modifier_pack.json")
    parser_manifest = (dataset_root / "L0_archive/parser_manifest.yaml").read_text(encoding="utf-8")
    shared_root = dataset_root / "L3_runtime/shared_artifacts"
    mcp_root = dataset_root / "L3_runtime/mcp_server"
    codex_root = dataset_root / "L3_runtime/codex_adapter"
    claude_root = dataset_root / "L3_runtime/claude_skill"

    atom_ids = {atom["atom_id"] for atom in l0_atoms}
    if len(atom_ids) != len(l0_atoms):
        issues.append("L0 atom_id is not unique.")
    if len(SOURCE_FILES) != 42:
        issues.append("Frozen source file count is not 42.")
    if "included_source_file_count: 42" not in parser_manifest:
        issues.append("Parser manifest does not report 42 source files.")

    l1_atom_ids = {item["atom_id"] for item in l1_atoms}
    missing_l1 = sorted(l1_atom_ids - atom_ids)
    if missing_l1:
        issues.append(f"L1 references missing L0 atoms: {missing_l1[:5]}")

    l1_by_atom = {item["atom_id"]: item for item in l1_atoms}
    for spec in ANGLE_SPECS:
        index_path = dataset_root / "L1_classified/angle_indexes" / f"angle_{spec.angle_id:02d}_{spec.slug}.jsonl"
        index_records = load_jsonl(index_path)
        for record in index_records:
            if record["primary_angle"] != spec.slug:
                issues.append(f"Angle index mismatch in {index_path.name} for atom {record['atom_id']}.")
                break

    l2_rule_ids = {rule["rule_id"] for rule in l2_rules}
    for rule in l2_rules:
        missing_provenance = sorted(set(rule["provenance"]) - atom_ids)
        if missing_provenance:
            issues.append(f"Rule {rule['rule_id']} has missing provenance atoms.")
        for atom_id in rule["provenance"]:
            classified = l1_by_atom.get(atom_id)
            if classified and classified["primary_angle"] not in {rule["angle"], META_PRIMARY_ANGLE}:
                issues.append(
                    f"Rule {rule['rule_id']} mixes angle {rule['angle']} with L1 atom {atom_id}:{classified['primary_angle']}."
                )
                break
        for conflict_id in rule["conflicts_with"]:
            if conflict_id not in l2_rule_ids:
                issues.append(f"Rule {rule['rule_id']} references unknown conflict {conflict_id}.")

    reviewer_rule_ids = {
        rule["rule_id"]
        for angle in reviewer_pack["angles"]
        for severity in ("must", "should", "may")
        for rule in angle[severity]
    }
    if not reviewer_rule_ids.issubset(l2_rule_ids):
        issues.append("Reviewer pack references unknown L2 rule ids.")

    modifier_rule_ids = {
        rule["rule_id"]
        for rules in modifier_pack["rules_by_scope"].values()
        for rule in rules
    }
    if not modifier_rule_ids.issubset(l2_rule_ids):
        issues.append("Modifier pack references unknown L2 rule ids.")

    angle_spec_copy = shared_root / "angle_spec.md"
    if not angle_spec_copy.exists():
        issues.append("Shared artifacts is missing angle_spec.md.")

    shared_rulebooks = sorted((shared_root / "rulebooks").glob("angle_*.md"))
    if len(shared_rulebooks) != len(ANGLE_SPECS):
        issues.append("Shared artifacts rulebook count does not match the frozen angle count.")

    db_path = mcp_root / "data" / "rules.sqlite"
    sqlite_rule_count = 0
    sqlite_atom_count = 0
    sqlite_angle_count = 0
    if not db_path.exists():
        issues.append("MCP sqlite database is missing.")
    else:
        connection = sqlite3.connect(db_path)
        try:
            sqlite_rule_count = connection.execute("SELECT COUNT(*) FROM rules").fetchone()[0]
            sqlite_atom_count = connection.execute("SELECT COUNT(*) FROM atoms").fetchone()[0]
            sqlite_angle_count = connection.execute("SELECT COUNT(*) FROM angles").fetchone()[0]
        finally:
            connection.close()
        if sqlite_rule_count != len(l2_rules):
            issues.append("MCP sqlite rule count does not match L2.")
        if sqlite_atom_count != len(l0_atoms):
            issues.append("MCP sqlite atom count does not match L0.")
        if sqlite_angle_count != len(ANGLE_SPECS):
            issues.append("MCP sqlite angle count does not match the frozen angle count.")

    for path in [
        mcp_root / "server.py",
        mcp_root / "tools.json",
        mcp_root / "README.md",
        mcp_root / "pyproject.toml",
        mcp_root / "test_mcp.py",
        codex_root / "AGENTS.md",
        codex_root / "config_snippet.toml",
        codex_root / "prompts" / "review.md",
        codex_root / "prompts" / "modify.md",
        claude_root / "SKILL.md",
    ]:
        if not path.exists():
            issues.append(f"Missing L3 runtime artifact: {path.relative_to(dataset_root)}")

    references_path = claude_root / "references"
    if not references_path.exists():
        issues.append("Claude skill references path is missing.")
    elif not references_path.is_symlink():
        issues.append("Claude skill references path is not a symlink.")

    summary = {
        "ok": not issues,
        "issues": issues,
        "l0_atom_count": len(l0_atoms),
        "l1_atom_count": len(l1_atoms),
        "l1_meta_atom_count": sum(1 for item in l1_atoms if item["primary_angle"] == META_PRIMARY_ANGLE),
        "l2_rule_count": len(l2_rules),
        "l2_rules_by_angle": Counter(rule["angle"] for rule in l2_rules),
        "reviewer_pack_rule_count": len(reviewer_rule_ids),
        "modifier_pack_rule_count": len(modifier_rule_ids),
        "sqlite_rule_count": sqlite_rule_count,
        "sqlite_atom_count": sqlite_atom_count,
        "sqlite_angle_count": sqlite_angle_count,
    }

    write_json(dataset_root / "verification_report.json", summary)
    markdown_lines = [
        "# Verification Report",
        "",
        f"- Status: {'PASS' if summary['ok'] else 'FAIL'}",
        f"- L0 atoms: {summary['l0_atom_count']}",
        f"- L1 atoms: {summary['l1_atom_count']}",
        f"- L2 rules: {summary['l2_rule_count']}",
        f"- SQLite rules: {summary['sqlite_rule_count']}",
        "",
    ]
    if issues:
        markdown_lines.append("## Issues")
        markdown_lines.append("")
        for issue in issues:
            markdown_lines.append(f"- {issue}")
    else:
        markdown_lines.append("No consistency issues were detected.")
    markdown_lines.append("")
    write_text(dataset_root / "verification_report.md", "\n".join(markdown_lines))
    return summary
