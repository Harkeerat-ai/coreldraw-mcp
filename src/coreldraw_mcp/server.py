from mcp.server import FastMCP

mcp = FastMCP("CorelDRAW MCP")


@mcp.tool()
def ping() -> str:
    """Verify the server is running and responsive."""
    return "pong"


if __name__ == "__main__":
    mcp.run(transport="stdio")