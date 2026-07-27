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
        corner_radius: float = 0,
    ) -> dict:
        """Draw a rectangle on the active document."""
        logger.info("Drawing rectangle at (%.1f, %.1f) size %.1f x %.1f", x, y, width, height)
        return backend.draw_rectangle(x, y, width, height, corner_radius)

    @mcp.tool()
    def draw_circle(
        x: float,
        y: float,
        radius: float,
    ) -> dict:
        """Draw a circle on the active document."""
        logger.info("Drawing circle at (%.1f, %.1f) radius %.1f", x, y, radius)
        return backend.draw_circle(x, y, radius)

    @mcp.tool()
    def list_shapes() -> list[dict]:
        """List all shapes on the active document."""
        logger.info("Listing shapes")
        return backend.list_shapes()

    @mcp.tool()
    def get_shape(shape_id: str) -> dict:
        """Get a shape by its ID."""
        logger.info("Getting shape: %s", shape_id)
        return backend.get_shape(shape_id)

    @mcp.tool()
    def delete_shape(shape_id: str) -> dict:
        """Delete a shape by its ID."""
        logger.info("Deleting shape: %s", shape_id)
        return backend.delete_shape(shape_id)