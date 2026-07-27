from typing import TYPE_CHECKING

from coreldraw_mcp.logger import get_logger

if TYPE_CHECKING:
    from mcp.server.fastmcp import FastMCP

    from coreldraw_mcp.backend import Backend

logger = get_logger(__name__)


def register(mcp: "FastMCP", backend: "Backend") -> None:
    """Register export tools."""
