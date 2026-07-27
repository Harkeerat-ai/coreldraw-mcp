from typing import TYPE_CHECKING

from coreldraw_mcp.logger import get_logger

if TYPE_CHECKING:
    from mcp.server.fastmcp import FastMCP

    from coreldraw_mcp.api.backend import Backend

logger = get_logger(__name__)


def register(mcp: "FastMCP", backend: "Backend") -> None:
    @mcp.tool()
    def draw_rectangle(
        x: float,
        y: float,
        width: float,
        height: float,
    ) -> dict:
        """Draw a rectangle at the specified position and size."""
        logger.info("Drawing rectangle at (%.1f, %.1f) size %.1f x %.1f", x, y, width, height)
        return backend.draw_rectangle(x, y, width, height)