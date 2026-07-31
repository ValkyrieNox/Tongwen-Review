from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER_PATH = Path(__file__).resolve().parent / "server.py"


def _structured(result) -> dict:
    if getattr(result, "structuredContent", None) is not None:
        return result.structuredContent
    parts = []
    for item in getattr(result, "content", []) or []:
        text = getattr(item, "text", None)
        if isinstance(text, str):
            parts.append(text)
    joined = "".join(parts).strip()
    return json.loads(joined) if joined else {}


async def main() -> None:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER_PATH)], cwd=str(SERVER_PATH.parent))
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            angles_result = await session.call_tool("list_angles")
            angles = _structured(angles_result)["angles"]
            assert len(angles) == 15, f"expected 15 angles, got {len(angles)}"

            search_result = await session.call_tool(
                "search_rules",
                {"angle": "naming_and_identifiers", "query": "suffix", "limit": 5},
            )
            rules = _structured(search_result)["rules"]
            assert rules, "search_rules returned no naming/suffix results"

            first_rule = rules[0]
            rule_result = await session.call_tool("get_rule", {"rule_id": first_rule["rule_id"]})
            rule = _structured(rule_result)
            assert rule["rule_id"] == first_rule["rule_id"], "get_rule returned the wrong rule"
            assert rule["provenance"], "rule is missing provenance"
            assert "group_id" in rule, "rule payload is missing group_id"

            atom_id = rule["provenance"][0]
            source_result = await session.call_tool("get_source_excerpt", {"atom_id": atom_id})
            source = _structured(source_result)
            assert source["atom_id"] == atom_id, "get_source_excerpt returned the wrong atom"
            assert source["original_text"].strip(), "source excerpt was empty"

            rulebook_result = await session.call_tool(
                "get_angle_rulebook",
                {"angle": "formatting_and_readability"},
            )
            rulebook = _structured(rulebook_result)
            assert "# Angle 13 Rulebook" in rulebook["markdown"], "rulebook markdown looked wrong"

            print(
                json.dumps(
                    {
                        "ok": True,
                        "angle_count": len(angles),
                        "sample_rule_id": rule["rule_id"],
                        "sample_atom_id": atom_id,
                        "rulebook_angle": rulebook["angle"],
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )


if __name__ == "__main__":
    asyncio.run(main())
