# 如何调用这个 MCP 服务

## 1. 这个服务暴露了什么工具

对外工具是：

```text
review_diff(diff_text, output_format="json", target_label="<inline diff>", api_key="", base_url="", model="")
review_lean(file_path="", lean_code="", file_name="", output_format="json", api_key="", base_url="", model="")
```

- `review_diff` 调用参数：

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

- `review_lean` 有两种输入方式。

如果调用方和服务跑在同一台机器上，可以直接传服务端可读的本地路径：

```json
{
  "file_path": "/absolute/path/to/Foo.lean",
  "output_format": "json",
  "api_key": "sk-xxx",
  "base_url": "https://api.openai.com/v1"
}
```

如果是远程 HTTP 调用，通常更适合直接传源码文本，因为 `file_path` 会被解释成服务端机器上的路径。

`review_lean` 的文本模式示例：

```json
{
  "lean_code": "import Mathlib.Tactic\n\ntheorem foo : 1 + 1 = 2 := by norm_num\n",
  "file_name": "Foo.lean",
  "output_format": "json",
  "api_key": "sk-xxx",
  "base_url": "https://api.openai.com/v1",
}
```

`output_format` 支持：

- `json`
- `markdown`
- `both`

`api_key` / `base_url` / `model` 都是可选的：

- 传入时优先使用调用者提供的配置
- 不传时回退到服务端环境变量

## 2. 用 curl 做底层调试

这个服务使用的是带 session 的 Streamable HTTP，所以调用顺序必须正确：

1. 先发 `initialize`
2. 从响应头拿到 `mcp-session-id`
3. 再发 `notifications/initialized`
4. 然后才能调 `tools/list` 或 `tools/call`

### 第一步：初始化

```bash
curl -i 'https://your-host.example.com/mcp' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Content-Type: application/json' \
  --data-raw '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl-test","version":"0.1"}}}'
```

响应头里应该能看到：

```text
mcp-session-id: <some-session-id>
```

### 第二步：标记初始化完成

把下面的 `YOUR_SESSION_ID` 替换成上一步拿到的值：

```bash
curl -i 'https://your-host.example.com/mcp' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Content-Type: application/json' \
  -H 'mcp-session-id: YOUR_SESSION_ID' \
  --data-raw '{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}'
```

### 第三步：列出工具

```bash
curl -i 'https://your-host.example.com/mcp' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Content-Type: application/json' \
  -H 'mcp-session-id: YOUR_SESSION_ID' \
  --data-raw '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
```

如果正常，你会在返回结果里看到 `review_diff` 和 `review_lean`。

### 第四步：调用 `review_diff`

如果服务端没有预先配置默认 LLM 凭据，那么这里需要在 `arguments` 里显式传入 `api_key`。
`base_url` 和 `model` 仍然是可选的。

```bash
curl -i 'https://your-host.example.com/mcp' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Content-Type: application/json' \
  -H 'mcp-session-id: YOUR_SESSION_ID' \
  --data-raw '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"review_diff","arguments":{"diff_text":"diff --git a/Foo.lean b/Foo.lean\nindex 1111111..2222222 100644\n--- a/Foo.lean\n+++ b/Foo.lean\n@@ -1,2 +1,3 @@\n+def foo : Nat := 1\n+#align foo foo\n","output_format":"json","target_label":"curl-smoke","api_key":"sk-xxx","base_url":"https://api.openai.com/v1"}}}'
```

### 第五步：调用 `review_lean`

同样地，如果服务端没有默认 key，这里也应该显式传入 `api_key`。

如果是远程 HTTP 调用，更推荐传 `lean_code`：

```bash
curl -i 'https://your-host.example.com/mcp' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Content-Type: application/json' \
  -H 'mcp-session-id: YOUR_SESSION_ID' \
  --data-raw '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"review_lean","arguments":{"lean_code":"import Mathlib.Tactic\n\ntheorem foo : 1 + 1 = 2 := by norm_num\n","file_name":"Foo.lean","output_format":"json","api_key":"sk-xxx","base_url":"https://api.openai.com/v1"}}}'
```

如果你和服务在同一台机器上，可以直接传 `file_path`：

```bash
curl -i 'https://your-host.example.com/mcp' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Content-Type: application/json' \
  -H 'mcp-session-id: YOUR_SESSION_ID' \
  --data-raw '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"review_lean","arguments":{"file_path":"/absolute/path/to/Foo.lean","output_format":"json","api_key":"sk-xxx","base_url":"https://api.openai.com/v1"}}}'
```


## 3. 直接配置 MCP 客户端

### Codex

在 `~/.codex/config.toml` 里加入：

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

配置成功后，客户端应该能发现工具：

- `review_diff`
- `review_lean`
