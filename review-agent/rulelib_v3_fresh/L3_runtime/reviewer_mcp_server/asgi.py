"""ASGI entry point for uvicorn --reload."""

from __future__ import annotations

from reviewer_mcp_server.server import build_streamable_http_asgi_app


app = build_streamable_http_asgi_app()
