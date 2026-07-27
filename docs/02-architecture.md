# Architecture

## Overview

CorelDRAW MCP is a [Model Context Protocol](https://modelcontextprotocol.io) server that exposes CorelDRAW automation capabilities as MCP tools consumable by AI assistants like Claude.

## Architecture Diagram

```
       Claude
          │
          ▼
   FastMCP Server
          │
          ▼
   Tool Registry
          │
          ▼
┌──────┬──────┬──────┬──────┬──────┐
│Health│ Docs │Drawing│ Text │Layers│
└──────┴──────┴──────┴──────┴──────┘
          │
          ▼
  Backend Interface (api/backend.py)
          │
          ├── MockBackend → DocumentManager → Document Model
          └── COMBackend  → CorelDRAW (future)
```

## Layering Rules

```
┌────────────────────────────────────────────┐
│  api/        Backend interface + factory    │
├────────────────────────────────────────────┤
│  tools/      MCP tool definitions (thin)    │
├────────────────────────────────────────────┤
│  backends/   Concrete backend impls         │
├────────────────────────────────────────────┤
│  services/   Business logic (managers)      │
├────────────────────────────────────────────┤
│  domain/     Pure data objects + exceptions │
└────────────────────────────────────────────┘
```

- **Domain** — knows nothing about MCP or CorelDRAW
- **Services** — manipulate domain objects
- **Backends** — translate between services and external systems
- **Tools** — expose backend functionality to MCP

## Project Structure

```
src/coreldraw_mcp/
├── api/
│   ├── __init__.py        # Re-exports Backend
│   ├── backend.py         # Backend ABC interface
│   └── factory.py         # create_backend(kind)
├── backends/
│   ├── __init__.py
│   ├── mock_backend.py    # Delegates to DocumentManager
│   └── com_backend.py     # CorelDRAW COM (future)
├── domain/
│   ├── __init__.py
│   ├── document.py        # Document dataclass
│   ├── page.py            # Page dataclass
│   └── exceptions.py      # Custom exceptions
├── services/
│   ├── __init__.py
│   ├── document_manager.py
│   └── id_generator.py
├── tools/
│   ├── health.py          # ping, server_info
│   ├── documents.py       # create_document, list, get/set active, close
│   ├── drawing.py         # draw_rectangle
│   ├── text.py            # (placeholder)
│   ├── layers.py          # (placeholder)
│   └── export.py          # (placeholder)
├── server.py              # FastMCP creation + main()
├── registry.py            # Collects and registers tools
├── config.py              # Configuration (future)
└── logger.py              # Logging utilities
```

## Tool Registration Pattern

Each tool module under `tools/` exposes a `register(mcp, backend)` function:

```python
def register(mcp: "FastMCP", backend: "Backend") -> None:
    @mcp.tool()
    def my_tool(param: str) -> dict:
        """Tool description."""
        return backend.some_method(param)
```

The `registry.py` module collects all tool modules and calls their register functions.

## Server Lifecycle

1. `server.py` creates a `FastMCP` instance
2. `_register_tools()` creates the backend via `create_backend("mock")`
3. `registry.register_all(mcp, backend)` imports each tool module and calls `register()`
4. Each tool module registers its tools via `@mcp.tool()` decorators
5. `mcp.run(transport="stdio")` starts listening for MCP clients