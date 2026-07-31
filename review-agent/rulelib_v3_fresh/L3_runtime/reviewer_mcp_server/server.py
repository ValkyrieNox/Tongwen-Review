from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Any

from mcp.server import FastMCP
from pydantic import Field

if __package__ in {None, ''}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from reviewer_mcp_server import reviewer_core


SERVER_NAME = "mathlib_reviewer"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8001
RELOAD_HOST_ENV = "MATHLIB_REVIEWER_MCP_HOST"
RELOAD_PORT_ENV = "MATHLIB_REVIEWER_MCP_PORT"


def format_review_payload(payload: dict[str, Any], output_format: str) -> dict[str, Any]:
    fmt = output_format.lower().strip()
    if fmt not in {"json", "markdown", "both"}:
        raise ValueError(f"Unsupported output_format: {output_format}")
    if fmt == "markdown":
        return {
            "target": payload["metadata"]["target"],
            "comment_count": len(payload["comments"]),
            "markdown": payload["markdown"],
        }
    if fmt == "both":
        return payload
    return {"metadata": payload["metadata"], "comments": payload["comments"]}


def build_app(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> FastMCP:
    app = FastMCP(
        SERVER_NAME,
        instructions=(
            "Mathlib PR review agent. Provide a diff or patch and receive rule-grounded review comments "
            "that cite consolidated rules and source excerpts."
        ),
        host=host,
        port=port,
    )

    @app.tool(description="Review a mathlib diff or patch and return rule-grounded comments.")
    async def review_diff(
        diff_text: str = Field(description="Unified diff text or PR patch contents."),
        output_format: str = Field(default="json", description="One of: json, markdown, both."),
        target_label: str = Field(default="<inline diff>", description="Logical label used in the review metadata."),
        api_key: str = Field(default="", description="Your LLM API key. If empty, uses the server's default key."),
        base_url: str = Field(default="", description="LLM API base URL. If empty, uses the server's default."),
        model: str = Field(default="", description="LLM model name. If empty, uses the server's default."),
    ) -> dict[str, Any]:
        payload = await reviewer_core.review_diff_text(
            diff_text,
            target_label=target_label,
            api_key=api_key or None,
            base_url=base_url or None,
            model=model or None,
        )
        return format_review_payload(payload, output_format)

    @app.tool(description="Review a standalone Lean source file from either a local file path or inline source text.")
    async def review_lean(
        file_path: str = Field(default="", description="Path to a local .lean file on the server machine."),
        lean_code: str = Field(default="", description="Full content of a .lean source file."),
        file_name: str = Field(default="", description="Display name used when `lean_code` is provided inline."),
        output_format: str = Field(default="json", description="One of: json, markdown, both."),
        api_key: str = Field(default="", description="Your LLM API key. If empty, uses the server's default key."),
        base_url: str = Field(default="", description="LLM API base URL. If empty, uses the server's default."),
        model: str = Field(default="", description="LLM model name. If empty, uses the server's default."),
    ) -> dict[str, Any]:
        has_file_path = bool(file_path.strip())
        has_lean_code = bool(lean_code.strip())
        if has_file_path == has_lean_code:
            raise ValueError("Provide exactly one of `file_path` or `lean_code`.")
        if has_file_path:
            payload = await reviewer_core.review_lean_file(
                file_path.strip(),
                api_key=api_key or None,
                base_url=base_url or None,
                model=model or None,
            )
        else:
            payload = await reviewer_core.review_lean_code(
                lean_code,
                file_name=file_name or "Untitled.lean",
                api_key=api_key or None,
                base_url=base_url or None,
                model=model or None,
            )
        return format_review_payload(payload, output_format)

    return app


def build_streamable_http_asgi_app() -> Any:
    host = os.environ.get(RELOAD_HOST_ENV, DEFAULT_HOST)
    try:
        port = int(os.environ.get(RELOAD_PORT_ENV, str(DEFAULT_PORT)))
    except ValueError:
        port = DEFAULT_PORT
    return build_app(host=host, port=port).streamable_http_app()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the mathlib reviewer MCP server.")
    parser.add_argument("--transport", choices=["stdio", "streamable-http", "sse"], default="stdio")
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--reload", action="store_true", help="Auto-reload on source file changes (streamable-http only).")
    args = parser.parse_args()
    if args.reload and args.transport != "streamable-http":
        raise ValueError("--reload is only supported with streamable-http transport.")
    if args.transport == "streamable-http" and args.reload:
        import uvicorn

        watch_dir = Path(__file__).resolve().parent
        os.environ[RELOAD_HOST_ENV] = args.host
        os.environ[RELOAD_PORT_ENV] = str(args.port)
        uvicorn.run(
            "reviewer_mcp_server.asgi:app",
            host=args.host,
            port=args.port,
            reload=True,
            reload_dirs=[str(watch_dir)],
            app_dir=str(watch_dir.parent),
        )
        return
    build_app(host=args.host, port=args.port).run(transport=args.transport)


if __name__ == "__main__":
    main()
