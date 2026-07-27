from typing import TYPE_CHECKING

from coreldraw_mcp.logger import get_logger

if TYPE_CHECKING:
    from mcp.server.fastmcp import FastMCP

    from coreldraw_mcp.backend import Backend

logger = get_logger(__name__)


def register(mcp: "FastMCP", backend: "Backend") -> None:
    @mcp.tool()
    def create_document(
        name: str = "Untitled",
        width: float = 210,
        height: float = 297,
        units: str = "mm",
    ) -> dict:
        """Create a new document with the specified dimensions."""
        logger.info("Creating document: %s (%.1f x %.1f %s)", name, width, height, units)
        return backend.new_document(name, width, height, units)