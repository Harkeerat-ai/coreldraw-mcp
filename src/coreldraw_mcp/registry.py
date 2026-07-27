from mcp.server.fastmcp import FastMCP

from coreldraw_mcp.api.backend import Backend
from coreldraw_mcp.logger import get_logger

logger = get_logger(__name__)


def register_all(mcp: FastMCP, backend: Backend) -> None:
    from coreldraw_mcp.tools import documents, drawing, export, health, layers, text

    health.register(mcp, backend)
    documents.register(mcp, backend)
    drawing.register(mcp, backend)
    text.register(mcp, backend)
    layers.register(mcp, backend)
    export.register(mcp, backend)
    logger.info("All tools registered")