from mcp.server.fastmcp import FastMCP

from coreldraw_mcp.logger import get_logger

logger = get_logger(__name__)


def register_all(mcp: FastMCP) -> None:
    from coreldraw_mcp.tools import health
    health.register(mcp)
    logger.info("All tools registered")