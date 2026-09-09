"""MCP server exposing CorelDRAW automation as tools."""

from __future__ import annotations

from mcp.server import MCPServer

from .tools import app as app_tools
from .tools import documents as document_tools
from .tools import shapes as shape_tools

mcp = MCPServer(
    "coreldraw-mcp",
    instructions=(
        "Tools for automating CorelDRAW through its COM interface. "
        "Requires Windows with CorelDRAW installed and running."
    ),
)

app_tools.register(mcp)
document_tools.register(mcp)
shape_tools.register(mcp)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
