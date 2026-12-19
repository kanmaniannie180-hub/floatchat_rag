"""MCP server for FloatChat, over stdio.

    python -m mcp_server.server

Two tools, both thin calls to the FloatChat HTTP API (mcp_server/client.py), which must be
running: ask_floatchat(question) -> POST /answer, floatchat_health() -> GET /health.
Settings: FLOATCHAT_API_URL and FLOATCHAT_API_TOKEN in the environment. See mcp_server/README.md.

stdout carries the MCP protocol; log lines go to stderr and never contain the token.
"""
import json
import logging
import sys

from mcp.server.mcpserver import MCPServer
from mcp.types import CallToolResult, TextContent, ToolAnnotations

from mcp_server import client

server = MCPServer(
    "floatchat",
    instructions="FloatChat answers questions about Argo float profiles in the Indian Ocean from its "
                 "database and document index. Answers cite their sources; it declines what it cannot "
                 "support. Check the status field: answered, partial, declined, rejected or error.",
)


def as_result(body):
    """The dict as structured content and as JSON text, an error when ok is False."""
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(body, ensure_ascii=False))],
                          structured_content=body, is_error=not body.get("ok"))


@server.tool(annotations=ToolAnnotations(title="Ask FloatChat", read_only_hint=True,
                                         destructive_hint=False, idempotent_hint=True,
                                         open_world_hint=False))
def ask_floatchat(question: str) -> CallToolResult:
    """Ask FloatChat a question about Argo float data (profiles, floats, temperature, salinity,
    regions, dates) or Argo documentation. Returns status, answer, cited sentences, the cited
    evidence and the data result (value, unit, number of profiles). Up to 1000 characters."""
    return as_result(client.ask(question))


@server.tool(annotations=ToolAnnotations(title="FloatChat health", read_only_hint=True,
                                         destructive_hint=False, idempotent_hint=True,
                                         open_world_hint=False))
def floatchat_health() -> CallToolResult:
    """Check that the FloatChat API is up: its database status ("ok" or "unavailable") and
    its language model mode ("mock", "live" or "not configured")."""
    return as_result(client.health())


def main():
    logging.basicConfig(stream=sys.stderr, level=logging.WARNING,
                        format="%(asctime)s %(name)s %(levelname)s %(message)s")
    server.run("stdio")


if __name__ == "__main__":
    main()
