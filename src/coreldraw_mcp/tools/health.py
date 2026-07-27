from typing import TYPE_CHECKING, Any

from coreldraw_mcp.api.backend import Backend
from coreldraw_mcp.logger import get_logger

if TYPE_CHECKING:
    from mcp.server.fastmcp import FastMCP

logger = get_logger(__name__)


def register(mcp: "FastMCP", backend: Backend) -> None:
    @mcp.tool()
    def ping() -> str:
        """Check whether the server is alive."""
        logger.info("Ping requested")
        return "Pong!"

    @mcp.tool()
    def server_info() -> dict[str, Any]:
        """Return basic server information."""
        logger.info("Server information requested")
        return {
            "name": "CorelDRAW MCP",
            "version": "0.1.0",
            "backend": "mock",
            "status": "running",
        }