# Architecture

## Overview

CorelDRAW MCP is a [Model Context Protocol](https://modelcontextprotocol.io) server that exposes CorelDRAW automation capabilities as MCP tools consumable by AI assistants like Claude.

## Project Structure

```
src/coreldraw_mcp/
├── __init__.py          # Exports the FastMCP instance
├── __main__.py          # Entry point for `python -m coreldraw_mcp`
├── server.py            # FastMCP server creation and main entry point
├── registry.py          # Plugin-style tool registration system
├── config.py            # Configuration (future use)
├── logger.py            # Logging utilities
├── tools/               # Tool modules, each with a register(mcp) function
│   ├── __init__.py
│   ├── health.py        # ping, server_info
│   ├── documents.py     # (future)
│   ├── drawing.py       # (future)
│   ├── layers.py        # (future)
│   ├── export.py        # (future)
│   └── text.py          # (future)
├── backends/            # CorelDRAW COM backend (future)
├── models/              # Data models (future)
└── utils/               # Shared utilities (future)
```

## Tool Registration Pattern

Each tool module under `tools/` exposes a `register(mcp)` function that registers its tools onto the shared FastMCP instance:

```python
def register(mcp):
    @mcp.tool()
    def my_tool(param: str) -> str:
        \"\"\"Tool description.\"\"\"
        return result
```

The `registry.py` module collects all tool modules and calls their register functions. `server.py` calls `registry.register_all(mcp)` before starting the server.

## Server Lifecycle

1. `server.py` creates a `FastMCP` instance
2. `_register_tools()` calls `registry.register_all(mcp)`
3. Each tool module registers its tools via `@mcp.tool()` decorators
4. `mcp.run(transport="stdio")` starts listening for MCP clients