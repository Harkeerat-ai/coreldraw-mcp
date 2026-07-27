from typing import TYPE_CHECKING

from coreldraw_mcp.logger import get_logger

if TYPE_CHECKING:
    from mcp.server.fastmcp import FastMCP

    from coreldraw_mcp.api.backend import Backend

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
        return backend.create_document(name, width, height, units)

    @mcp.tool()
    def list_documents() -> list[dict]:
        """List all open documents."""
        logger.info("Listing documents")
        return backend.list_documents()

    @mcp.tool()
    def get_active_document() -> dict | None:
        """Get the currently active document."""
        logger.info("Getting active document")
        return backend.get_active_document()

    @mcp.tool()
    def set_active_document(doc_id: str) -> dict:
        """Set the active document by ID."""
        logger.info("Setting active document: %s", doc_id)
        return backend.set_active_document(doc_id)

    @mcp.tool()
    def close_document(doc_id: str) -> dict:
        """Close a document by ID."""
        logger.info("Closing document: %s", doc_id)
        return backend.close_document(doc_id)