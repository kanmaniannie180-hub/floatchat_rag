# FloatChat MCP server

An [MCP](https://modelcontextprotocol.io) server that lets an MCP client (Claude Desktop, Claude Code
and others) ask FloatChat questions. It runs over **stdio** and is a thin client of the FloatChat HTTP
API: it does not load the database, the index or any model itself, and it holds no Gemini key.

| Tool | Calls | Returns |
|---|---|---|
| `ask_floatchat(question)` | `POST /answer` | `status`, `answer`, `sentences` (each with its citations), `citations` (the cited evidence), `data` (value, unit, number of profiles), `problems`, `declines`, `route`, `llm`, `cached` |
| `floatchat_health()` | `GET /health` | `status` of the database (`ok` or `unavailable`) and `llm` mode (`mock`, `live`, `not configured`) |

Both tools are read-only. Every result is JSON with `"ok": true`, or `"ok": false` and
`"error": {"code", "message"}`, which is also marked as a tool error. A declined answer is
`"ok": true` with `"status": "declined"`: the API answered, and declining is the answer. Error codes:
`no_token` (nothing was sent), `api_unavailable`, `api_timeout`, `bad_api_url`, `invalid_question`, and
whatever the API reports (`unauthorized`, `rate_limited`, `database_unavailable`, ...).

## Install

From the repository root, into the project's environment (it only adds packages):

```powershell
.venv\Scripts\python -m pip install -r mcp_server/requirements.txt
```

(macOS/Linux: `.venv/bin/python`.) The server itself needs only `mcp` and the standard library, so any
Python 3.11+ environment with that one file installed also works.

## Run

1. Start the FloatChat API with a token (see the main README):

   ```powershell
   $env:FLOATCHAT_API_TOKEN = "<choose a long random token>"
   python -m uvicorn api.app:app --port 8100 --no-proxy-headers
   ```

2. Run the server with the same token. It waits for an MCP client on stdin and stdout, so you would
   normally let the client start it (below) instead:

   ```powershell
   $env:FLOATCHAT_API_TOKEN = "<the same token>"
   .venv\Scripts\python -m mcp_server.server
   ```

Settings, from the environment:

- `FLOATCHAT_API_URL`: the API address, default `http://127.0.0.1:8100`.
- `FLOATCHAT_API_TOKEN`: the API's bearer token. Without it `ask_floatchat` sends nothing and returns
  `no_token`. `floatchat_health` does not need it and does not send it.

The token is sent only to `FLOATCHAT_API_URL` (redirects and proxies are refused). It is never put
in a tool result or a log line; a copy of it in a reply from the API is replaced with `[redacted]`.
Log lines go to stderr; stdout carries the MCP protocol.

Answers are as good as the API's. With the API in its default mock mode the answer text is a
placeholder while data values are real; see the main README's known limitations.

## Add it to an MCP client

Claude Desktop (`claude_desktop_config.json`) and other clients that use the `mcpServers` format. Use
absolute paths; `cwd` must be the repository root so that `mcp_server` can be imported:

```json
{
  "mcpServers": {
    "floatchat": {
      "command": "C:\\path\\to\\floatchat_rag\\.venv\\Scripts\\python.exe",
      "args": ["-m", "mcp_server.server"],
      "cwd": "C:\\path\\to\\floatchat_rag",
      "env": {
        "FLOATCHAT_API_URL": "http://127.0.0.1:8100",
        "FLOATCHAT_API_TOKEN": "<the API's token>"
      }
    }
  }
}
```

If your client does not support `cwd`, add `"PYTHONPATH": "C:\\path\\to\\floatchat_rag"` to `env`.

Claude Code, from the repository root:

```powershell
claude mcp add floatchat --env FLOATCHAT_API_TOKEN=<the API's token> -- .venv\Scripts\python.exe -m mcp_server.server
```

The config file holds the token in plain text: keep it out of version control. This is the API's own
shared token over plain HTTP, so keep the API on the local machine.

## Tests

```powershell
.venv\Scripts\python -m unittest tests.test_mcp_server -v
```

They run against a fake API on loopback: success, a declined answer, a missing token, the API down,
API errors, and that the token never appears in results, stdout, stderr or logs, including over the
real stdio transport. Without the `mcp` package, the tool and stdio tests are skipped and the client
tests still run.
