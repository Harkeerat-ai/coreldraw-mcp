from mcp.server.fastmcp import FastMCP

from coreldraw_mcp.api.factory import create_backend
from coreldraw_mcp.logger import get_logger

logger = get_logger(__name__)

mcp = FastMCP(
    name="CorelDRAW MCP",
    instructions="MCP server for automating CorelDRAW.",
)


def _register_tools() -> None:
    from coreldraw_mcp.registry import register_all

    backend = create_backend("mock")
    register_all(mcp, backend)
    logger.info("Tools registered with server")


def main() -> None:
    _register_tools()
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()