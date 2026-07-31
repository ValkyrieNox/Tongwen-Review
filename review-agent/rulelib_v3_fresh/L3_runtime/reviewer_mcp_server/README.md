# Reviewer MCP Server

This package exposes the mathlib reviewer agent itself as an MCP server.

## Tools

- `review_diff(diff_text, output_format="json", target_label="<inline diff>", api_key="", base_url="", model="")`
  Runs the reviewer against unified diff text and returns rule-grounded comments.
- `review_lean(file_path="", lean_code="", file_name="", output_format="json", api_key="", base_url="", model="")`
  Reviews a standalone Lean file from either a local file path or inline source text by converting it into a synthetic diff internally.

If `api_key`, `base_url`, or `model` are omitted, the server falls back to its environment defaults.
When `file_path` is used, the path is resolved on the server machine.

## Local stdio

```bash
python server.py --transport stdio
```

## Local HTTP bridge

```bash
python server.py --transport streamable-http --host 127.0.0.1 --port 8001
```

The MCP endpoint is then available at `http://127.0.0.1:8001/mcp`.

For local development with automatic reload on source changes:

```bash
python server.py --transport streamable-http --host 127.0.0.1 --port 8001 --reload
```

## Claude / Codex config

For a local stdio setup:

```json
{
  "mcpServers": {
    "mathlib-reviewer": {
      "command": "python",
      "args": ["/absolute/path/to/L3_runtime/reviewer_mcp_server/server.py"],
      "env": {
        "OPENAI_API_KEY": "...",
        "OPENAI_BASE_URL": "https://api.openai.com/v1"
      }
    }
  }
}
```

For an HTTP bridge deployment:

```toml
[mcp_servers.mathlib_reviewer]
url = "https://your-host.example.com/mcp"
transport = "streamable-http"
```

## Deployment notes

Recommended deployment mode is `streamable-http` behind a reverse proxy.
Set `OPENAI_API_KEY` and `OPENAI_BASE_URL` in the server environment before launch if you want a server-side default.
Remote users can override the API key, base URL, and model per tool call.

Example long-running server command:

```bash
OPENAI_API_KEY=... OPENAI_BASE_URL=https://api.openai.com/v1 \
python /absolute/path/to/L3_runtime/reviewer_mcp_server/server.py \
  --transport streamable-http --host 0.0.0.0 --port 8001
```

Development command with reload enabled:

```bash
python -m reviewer_mcp_server.server --transport streamable-http --host 0.0.0.0 --port 8001 --reload
```

Recommended reverse-proxy target is `https://your-host.example.com/mcp` forwarding to `http://127.0.0.1:8001/mcp`.
When deploying for remote use, keep the reviewer server and the rules MCP server on the same machine so the reviewer can continue to use the local stdio path to the rule database.
