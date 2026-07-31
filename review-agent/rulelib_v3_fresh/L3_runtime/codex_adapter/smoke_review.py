from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import urllib.request
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SCRIPT_ROOT = Path(__file__).resolve().parent
SERVER_PATH = SCRIPT_ROOT.parent / "mcp_server" / "server.py"
DEFAULT_OUTPUT = SCRIPT_ROOT / "smoke_review_report.md"

DETECTORS = [
    {
        "label": "sorry_in_diff",
        "pattern": re.compile(r"^\+.*\bsorry\b", re.MULTILINE),
        "angle": "review_process_and_compatibility",
        "query": "sorry merge pr",
        "why": "The diff introduces `sorry`, which should not survive review into a merged PR.",
    },
    {
        "label": "deprecated_rename",
        "pattern": re.compile(r"^\+.*@\[\s*deprecated", re.MULTILINE),
        "angle": "review_process_and_compatibility",
        "query": "deprecated alias rename compatibility",
        "why": "The diff changes compatibility surface via deprecation metadata and should be checked against rename/compatibility rules.",
    },
    {
        "label": "align_metadata",
        "pattern": re.compile(r"^\+.*#align", re.MULTILINE),
        "angle": "review_process_and_compatibility",
        "query": "#align cleanup metadata",
        "why": "The diff updates alignment metadata, which has explicit review-process rules.",
    },
]


def _structured(result) -> dict:
    if getattr(result, "structuredContent", None) is not None:
        return result.structuredContent
    parts = []
    for item in getattr(result, "content", []) or []:
        text = getattr(item, "text", None)
        if isinstance(text, str):
            parts.append(text)
    return json.loads("".join(parts)) if parts else {}


def _fetch_text(target: str) -> str:
    if target.startswith("http://") or target.startswith("https://"):
        request = urllib.request.Request(target, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8", "replace")
    return Path(target).read_text(encoding="utf-8")


async def _run_review(diff_text: str) -> tuple[list[dict], list[dict]]:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER_PATH)], cwd=str(SERVER_PATH.parent))
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            angles = _structured(await session.call_tool("list_angles"))["angles"]
            findings: list[dict] = []
            for detector in DETECTORS:
                match = detector["pattern"].search(diff_text)
                if not match:
                    continue
                search_result = await session.call_tool(
                    "search_rules",
                    {
                        "angle": detector["angle"],
                        "query": detector["query"],
                        "limit": 3,
                    },
                )
                rules = _structured(search_result)["rules"]
                if not rules:
                    continue
                chosen_rule = rules[0]
                full_rule = _structured(await session.call_tool("get_rule", {"rule_id": chosen_rule["rule_id"]}))
                source = _structured(
                    await session.call_tool("get_source_excerpt", {"atom_id": full_rule["provenance"][0]})
                )
                findings.append(
                    {
                        "detector": detector["label"],
                        "rule_id": full_rule["rule_id"],
                        "angle": full_rule["angle"],
                        "severity": full_rule["severity"],
                        "statement": full_rule["statement"],
                        "why_it_applies": detector["why"],
                        "diff_evidence": match.group(0),
                        "source_excerpt": source["original_text"].strip(),
                        "source_atom_id": source["atom_id"],
                        "source_path": source["source_path"],
                    }
                )
            return angles, findings


def _render_report(target: str, angles: list[dict], findings: list[dict]) -> str:
    lines = [
        "# Smoke Review Report",
        "",
        f"- Diff source: {target}",
        f"- Angle count available: {len(angles)}",
        f"- Findings: {len(findings)}",
        "",
    ]
    if not findings:
        lines.append("No rule-grounded findings were emitted by the smoke reviewer.")
        lines.append("")
        return "\n".join(lines)
    for finding in findings:
        lines.append(f"## {finding['rule_id']} — {finding['statement']}")
        lines.append("")
        lines.append(f"- Angle: `{finding['angle']}`")
        lines.append(f"- Severity: `{finding['severity']}`")
        lines.append(f"- Why it applies: {finding['why_it_applies']}")
        lines.append(f"- Diff evidence: `{finding['diff_evidence']}`")
        lines.append(f"- Source excerpt (`{finding['source_atom_id']}` from `{finding['source_path']}`):")
        lines.append("")
        lines.append("```text")
        lines.append(finding["source_excerpt"])
        lines.append("```")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a lightweight end-to-end smoke review via the mathlib MCP server.")
    parser.add_argument("target", help="Local diff path or HTTP(S) URL.")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT), help="Markdown report output path.")
    args = parser.parse_args()

    diff_text = _fetch_text(args.target)
    angles, findings = asyncio.run(_run_review(diff_text))
    report = _render_report(args.target, angles, findings)
    output_path = Path(args.output)
    output_path.write_text(report + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "ok": True,
                "target": args.target,
                "finding_count": len(findings),
                "output": str(output_path),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
