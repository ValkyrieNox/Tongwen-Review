# Reviewer MCP Usage

## 当前形态

`reviewer_mcp_server` 现在是一个独立的 `FastMCP` server，不再只是本地 CLI。

它对外提供两个核心工具：

- `review_diff(diff_text, output_format="json", target_label="<inline diff>", api_key="", base_url="", model="")`
- `review_lean(file_path="", lean_code="", file_name="", output_format="json", api_key="", base_url="", model="")`

这个 reviewer MCP server 自己不直接存规则库；它在内部继续通过本机 `stdio` 调用现有的 rules MCP server：

`reviewer_mcp_server` -> `mcp_server/server.py` -> `rules.sqlite`

所以当前是“两层 MCP”结构：

1. `L3_runtime/mcp_server/server.py`
   规则数据库 MCP，提供 `search_rules/get_rule/...`
2. `L3_runtime/reviewer_mcp_server/server.py`
   reviewer MCP，提供 `review_diff`

## 适用场景

### 1. 本机使用

如果 reviewer 和规则库都在同一台机器上，直接跑 reviewer MCP server 即可。

本地 stdio：

```bash
OPENAI_API_KEY=... \
OPENAI_BASE_URL=https://api.openai.com/v1 \
python /absolute/path/to/L3_runtime/reviewer_mcp_server/server.py --transport stdio
```

本地 HTTP bridge：

```bash
OPENAI_API_KEY=... \
OPENAI_BASE_URL=https://api.openai.com/v1 \
python /absolute/path/to/L3_runtime/reviewer_mcp_server/server.py \
  --transport streamable-http --host 127.0.0.1 --port 8001
```

开发时热重载：

```bash
python -m reviewer_mcp_server.server --transport streamable-http --host 127.0.0.1 --port 8001 --reload
```

MCP endpoint:

```text
http://127.0.0.1:8001/mcp
```

### 2. 给不在你机器上的人用

推荐方式是把 reviewer MCP 以 `streamable-http` 部署到一台公网或内网可访问的服务器上。

服务端启动：

```bash
OPENAI_API_KEY=... \
OPENAI_BASE_URL=https://api.openai.com/v1 \
python /absolute/path/to/L3_runtime/reviewer_mcp_server/server.py \
  --transport streamable-http --host 0.0.0.0 --port 8001
```

再用反向代理把公网地址转到：

```text
http://127.0.0.1:8001/mcp
```

例如最终对外暴露：

```text
https://your-host.example.com/mcp
```

远程用户只需要配置这个 MCP endpoint，不需要在自己的机器上放 `rules.sqlite`，也不需要本地跑 rules MCP。

## 远程用户怎么配

### Codex / 类似 MCP 客户端

```toml
[mcp_servers.mathlib_reviewer]
url = "https://your-host.example.com/mcp"
transport = "streamable-http"
```

### Claude Desktop 风格

```json
{
  "mcpServers": {
    "mathlib-reviewer": {
      "url": "https://your-host.example.com/mcp",
      "transport": "streamable-http"
    }
  }
}
```

## 调用方式

输入是完整的 unified diff / patch 文本。

最核心的 tool 调用形态：

```json
{
  "diff_text": "diff --git ...",
  "output_format": "json",
  "target_label": "PR-1234",
  "api_key": "sk-xxx",
  "base_url": "https://api.openai.com/v1",
  "model": "gpt-5.4"
}
```

Standalone Lean 文件可直接调用。本机共机场景推荐传 `file_path`：

```json
{
  "file_path": "/absolute/path/to/Foo.lean",
  "output_format": "json"
}
```

如果是远程调用，通常更推荐直接传源码文本，因为 `file_path` 会被解释为服务端机器上的路径：

```json
{
  "lean_code": "import Mathlib.Tactic\n\ntheorem foo : 1 + 1 = 2 := by norm_num\n",
  "file_name": "Foo.lean",
  "output_format": "json"
}
```

返回内容包含：

- `metadata`
- `comments`

每条 `comment` 都带：

- `rule_id`
- `angle`
- `severity`
- `statement`
- `why_it_applies`
- `diff_evidence`
- `source_atom_id`
- `source_path`
- `source_excerpt`

## 部署时要满足的条件

服务端机器上必须同时具备：

- 这套仓库代码
- `L3_runtime/mcp_server/data/rules.sqlite`
- Python 运行环境
- `mcp` 依赖
- 可用的 `OPENAI_API_KEY`
- `OPENAI_BASE_URL`

最重要的一点是：

`reviewer_mcp_server` 目前默认假设 rules MCP server 也在同一台机器上，并通过本地脚本路径调用它。

## 当前限制

- reviewer tool 不直接接 GitHub PR URL
- reviewer 的一次调用会真实跑 LLM + MCP 检索，延迟不是毫秒级
- 如果要给公网用户长期使用，建议加反向代理、日志和访问控制

## 本地验证

stdio 冒烟：

```bash
python /absolute/path/to/L3_runtime/reviewer_mcp_server/test_reviewer_mcp.py --transport stdio
```

HTTP 冒烟：

```bash
python /absolute/path/to/L3_runtime/reviewer_mcp_server/test_reviewer_mcp.py --transport streamable-http
```
