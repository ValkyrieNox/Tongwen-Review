from __future__ import annotations

import argparse
import asyncio
import json
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.parse import urlparse

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client


SERVER = Path(__file__).resolve().parent / 'server.py'
SAMPLE_DIFF = """diff --git a/Foo.lean b/Foo.lean
index 1111111..2222222 100644
--- a/Foo.lean
+++ b/Foo.lean
@@ -1,2 +1,3 @@
+def foo : Nat := 1
+#align foo foo
"""
SAMPLE_LEAN = """import Mathlib.Tactic

theorem foo : 1 + 1 = 2 := by
  norm_num
"""


def validate_tool_names(tool_names: list[str]) -> None:
    expected = {'review_diff', 'review_lean'}
    missing = sorted(expected - set(tool_names))
    if missing:
        raise RuntimeError(f'Missing expected tools: {missing}')


def validate_payload(payload: dict, expected_target: str) -> None:
    metadata = payload.get('metadata') or {}
    comments = payload.get('comments')
    if metadata.get('target') != expected_target:
        raise RuntimeError(f'Unexpected target: {metadata.get("target")} != {expected_target}')
    if not isinstance(comments, list):
        raise RuntimeError('Expected comments to be a list')


def wait_for_http_server(url: str, timeout: float = 30.0) -> None:
    parsed = urlparse(url)
    host = parsed.hostname or '127.0.0.1'
    port = parsed.port or (443 if parsed.scheme == 'https' else 80)
    deadline = time.time() + timeout
    last_error: Exception | None = None
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=1):
                return
        except OSError as exc:
            last_error = exc
            time.sleep(0.25)
    raise RuntimeError(f'HTTP server did not become ready at {url}: {last_error}')


async def list_stdio_tools() -> list[str]:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)], cwd=str(SERVER.parent))
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.list_tools()
            return sorted(tool.name for tool in result.tools)


async def call_stdio() -> dict:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)], cwd=str(SERVER.parent))
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool('review_diff', {'diff_text': SAMPLE_DIFF, 'output_format': 'json', 'target_label': 'stdio-smoke'})
            return result.structuredContent


async def call_stdio_lean() -> dict:
    with tempfile.TemporaryDirectory() as tmpdir:
        lean_path = Path(tmpdir) / 'Foo.lean'
        lean_path.write_text(SAMPLE_LEAN, encoding='utf-8')
        params = StdioServerParameters(command=sys.executable, args=[str(SERVER)], cwd=str(SERVER.parent))
        async with stdio_client(params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                result = await session.call_tool(
                    'review_lean',
                    {'file_path': str(lean_path), 'output_format': 'json'},
                )
                return result.structuredContent


async def list_http_tools(url: str) -> list[str]:
    async with streamable_http_client(url, terminate_on_close=False) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.list_tools()
            return sorted(tool.name for tool in result.tools)


async def call_http(url: str) -> dict:
    async with streamable_http_client(url, terminate_on_close=False) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool('review_diff', {'diff_text': SAMPLE_DIFF, 'output_format': 'json', 'target_label': 'http-smoke'})
            return result.structuredContent


async def call_http_lean(url: str) -> dict:
    with tempfile.TemporaryDirectory() as tmpdir:
        lean_path = Path(tmpdir) / 'Foo.lean'
        lean_path.write_text(SAMPLE_LEAN, encoding='utf-8')
        async with streamable_http_client(url, terminate_on_close=False) as (read_stream, write_stream, _):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                result = await session.call_tool(
                    'review_lean',
                    {'file_path': str(lean_path), 'output_format': 'json'},
                )
                return result.structuredContent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--transport', choices=['stdio', 'streamable-http'], default='stdio')
    parser.add_argument('--port', type=int, default=8001)
    parser.add_argument('--url', default='')
    args = parser.parse_args()
    url = args.url or f'http://127.0.0.1:{args.port}/mcp'
    if args.transport == 'stdio':
        tool_names = asyncio.run(list_stdio_tools())
        diff_payload = asyncio.run(call_stdio())
        lean_payload = asyncio.run(call_stdio_lean())
        validate_tool_names(tool_names)
        validate_payload(diff_payload, 'stdio-smoke')
        validate_payload(lean_payload, 'Foo.lean')
        print(json.dumps({
            'ok': True,
            'transport': 'stdio',
            'tools': tool_names,
            'diff_comment_count': len(diff_payload.get('comments', [])),
            'lean_comment_count': len(lean_payload.get('comments', [])),
        }, indent=2))
        return
    proc = subprocess.Popen([sys.executable, str(SERVER), '--transport', 'streamable-http', '--host', '127.0.0.1', '--port', str(args.port)])
    try:
        wait_for_http_server(url)
        tool_names = asyncio.run(asyncio.wait_for(list_http_tools(url), timeout=180))
        diff_payload = asyncio.run(asyncio.wait_for(call_http(url), timeout=180))
        lean_payload = asyncio.run(asyncio.wait_for(call_http_lean(url), timeout=180))
        validate_tool_names(tool_names)
        validate_payload(diff_payload, 'http-smoke')
        validate_payload(lean_payload, 'Foo.lean')
        print(json.dumps({
            'ok': True,
            'transport': 'streamable-http',
            'tools': tool_names,
            'diff_comment_count': len(diff_payload.get('comments', [])),
            'lean_comment_count': len(lean_payload.get('comments', [])),
        }, indent=2))
    finally:
        proc.terminate()
        proc.wait(timeout=10)


if __name__ == '__main__':
    main()
