from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

from mcp.server import FastMCP
from pydantic import BaseModel, Field


SERVER_ROOT = Path(__file__).resolve().parent
RUNTIME_ROOT = SERVER_ROOT.parent
SHARED_ROOT = RUNTIME_ROOT / "shared_artifacts"
RULEBOOK_ROOT = SHARED_ROOT / "rulebooks"
DB_PATH = SERVER_ROOT / "data" / "rules.sqlite"
SERVER_NAME = "mathlib_rules"
QUERY_TOKEN_RE = re.compile(r"[A-Za-z0-9_]+")
SEVERITY_ORDER_SQL = "CASE rules.severity WHEN 'must' THEN 0 WHEN 'should' THEN 1 ELSE 2 END"


class ExampleRecord(BaseModel):
    atom_id: str
    source_path: str
    excerpt: str


class RuleRecord(BaseModel):
    rule_id: str
    angle: str
    statement: str
    rationale: str
    severity: str
    scope: str
    group_id: str | None = None
    provenance: list[str]
    conflicts_with: list[str]
    examples_positive: list[ExampleRecord]
    examples_negative: list[ExampleRecord]


class SearchRulesResult(BaseModel):
    rules: list[RuleRecord]


class AngleSummary(BaseModel):
    angle: str
    angle_id: int
    title: str
    definition: str
    rule_count: int


class ListAnglesResult(BaseModel):
    angles: list[AngleSummary]


class AngleRulebookResult(BaseModel):
    angle: str
    markdown: str


class SourceExcerptResult(BaseModel):
    atom_id: str
    source_family: str
    source_path: str
    start_line: int
    end_line: int
    original_text: str


app = FastMCP(
    SERVER_NAME,
    instructions=(
        "Frozen mathlib review rules. Use search_rules for retrieval, "
        "then get_rule and get_source_excerpt for grounded explanations."
    ),
)


def _connect() -> sqlite3.Connection:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Missing runtime database: {DB_PATH}")
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def _load_json_field(value: str | None) -> list[dict] | list[str]:
    if not value:
        return []
    return json.loads(value)


def _row_to_rule(row: sqlite3.Row) -> RuleRecord:
    return RuleRecord(
        rule_id=row["rule_id"],
        angle=row["angle"],
        statement=row["statement"],
        rationale=row["rationale"] or "",
        severity=row["severity"],
        scope=row["scope"],
        group_id=row["group_id"],
        provenance=list(_load_json_field(row["provenance"])),
        conflicts_with=list(_load_json_field(row["conflicts_with"])),
        examples_positive=[ExampleRecord(**item) for item in _load_json_field(row["examples_positive"])],
        examples_negative=[ExampleRecord(**item) for item in _load_json_field(row["examples_negative"])],
    )


def _rulebook_path(angle: str) -> Path:
    matches = sorted(RULEBOOK_ROOT.glob(f"angle_*_{angle}.md"))
    if not matches:
        raise ValueError(f"Unknown angle or missing rulebook: {angle}")
    return matches[0]


def _fts_query(query: str | None) -> str | None:
    if not query:
        return None
    tokens = [token.lower() for token in QUERY_TOKEN_RE.findall(query)]
    if not tokens:
        return None
    return " OR ".join(f'"{token}"' for token in tokens[:8])


@app.tool(description="Search consolidated rules with optional text query and angle/scope/severity filters.")
def search_rules(
    angle: str | None = Field(default=None, description="Optional angle slug filter."),
    query: str | None = Field(default=None, description="Optional free-text query."),
    scope: str | None = Field(default=None, description="Optional scope filter."),
    severity: str | None = Field(default=None, description="Optional severity filter."),
    limit: int = Field(default=10, description="Maximum rules to return, clamped to 1..50."),
) -> SearchRulesResult:
    limit = max(1, min(limit, 50))
    filters: list[str] = []
    params: list[object] = []
    fts = _fts_query(query)

    from_sql = "FROM rules"
    select_sql = "SELECT rules.*"
    order_sql = f"ORDER BY {SEVERITY_ORDER_SQL}, rules.rule_id"

    if fts:
        from_sql = "FROM rules JOIN rules_fts ON rules_fts.rule_id = rules.rule_id"
        filters.append("rules_fts MATCH ?")
        params.append(fts)
        select_sql = "SELECT rules.*, bm25(rules_fts) AS fts_rank"
        order_sql = f"ORDER BY fts_rank, {SEVERITY_ORDER_SQL}, rules.rule_id"

    if angle:
        filters.append("rules.angle = ?")
        params.append(angle)
    if scope:
        filters.append("rules.scope = ?")
        params.append(scope)
    if severity:
        filters.append("rules.severity = ?")
        params.append(severity)

    sql = f"{select_sql} {from_sql}"
    if filters:
        sql += " WHERE " + " AND ".join(filters)
    sql += f" {order_sql} LIMIT ?"
    params.append(limit)

    with _connect() as connection:
        rows = connection.execute(sql, params).fetchall()
    return SearchRulesResult(rules=[_row_to_rule(row) for row in rows])


@app.tool(description="Fetch one consolidated rule by rule_id.")
def get_rule(rule_id: str = Field(description="Rule id from rules.jsonl or search_rules output.")) -> RuleRecord:
    with _connect() as connection:
        row = connection.execute("SELECT * FROM rules WHERE rule_id = ?", (rule_id,)).fetchone()
    if row is None:
        raise ValueError(f"Unknown rule_id: {rule_id}")
    return _row_to_rule(row)


@app.tool(description="List all frozen angles with definitions and consolidated rule counts.")
def list_angles() -> ListAnglesResult:
    with _connect() as connection:
        rows = connection.execute(
            """
            SELECT angles.slug, angles.angle_id, angles.title, angles.definition, COUNT(rules.rule_id) AS rule_count
            FROM angles
            LEFT JOIN rules ON rules.angle = angles.slug
            GROUP BY angles.slug, angles.angle_id, angles.title, angles.definition
            ORDER BY angles.angle_id
            """
        ).fetchall()
    return ListAnglesResult(
        angles=[
            AngleSummary(
                angle=row["slug"],
                angle_id=row["angle_id"],
                title=row["title"],
                definition=row["definition"],
                rule_count=row["rule_count"],
            )
            for row in rows
        ]
    )


@app.tool(description="Read the markdown rulebook for one angle.")
def get_angle_rulebook(angle: str = Field(description="Angle slug, e.g. naming_and_identifiers.")) -> AngleRulebookResult:
    path = _rulebook_path(angle)
    return AngleRulebookResult(angle=angle, markdown=path.read_text(encoding="utf-8"))


@app.tool(description="Fetch the original L0 source excerpt for one provenance atom.")
def get_source_excerpt(atom_id: str = Field(description="Atom id from rule provenance.")) -> SourceExcerptResult:
    with _connect() as connection:
        row = connection.execute("SELECT * FROM atoms WHERE atom_id = ?", (atom_id,)).fetchone()
    if row is None:
        raise ValueError(f"Unknown atom_id: {atom_id}")
    return SourceExcerptResult(
        atom_id=row["atom_id"],
        source_family=row["source_family"],
        source_path=row["source_path"],
        start_line=row["start_line"],
        end_line=row["end_line"],
        original_text=row["original_text"],
    )


def main() -> None:
    app.run(transport="stdio")


if __name__ == "__main__":
    main()
