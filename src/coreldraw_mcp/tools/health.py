from coreldraw_mcp.logger import get_logger

logger = get_logger(__name__)


def register(mcp) -> None:
    @mcp.tool()
    def ping() -> str:
        """Check whether the server is alive."""
        logger.info("Ping requested")
        return "Pong!"

    @mcp.tool()
    def server_info() -> dict:
        """Return basic server information."""
        logger.info("Server information requested")
        return {
            "name": "CorelDRAW MCP",
            "version": "0.1.0",
            "backend": "mock",
            "status": "running"
        }