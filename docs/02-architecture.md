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
  Backend Interface (ABC)
          │
          ├── MockBackend (dev/test)
          └── COMBackend  (CorelDRAW)
```

## Key Design Principles

- **Backend Abstraction** — Tools never talk directly to CorelDRAW. They talk to a `Backend` interface. Swapping `MockBackend` for `COMBackend` requires zero tool changes.
- **Plugin Registration** — Each tool module exposes a `register(mcp, backend)` function. The registry collects all modules and passes them the shared `FastMCP` instance and backend.
- **Thin Tools** — MCP tools validate input, call a backend method, and return the result. No business logic lives in tools.

## Project Structure

```
src/coreldraw_mcp/
├── __init__.py          # Exports the FastMCP instance
├── __main__.py          # Entry point for `python -m coreldraw_mcp`
├── server.py            # FastMCP creation, backend init, main()
├── registry.py          # Collects and registers all tool modules
├── backend.py           # Backend ABC + factory + data models
├── config.py            # Configuration (future use)
├── logger.py            # Logging utilities
├── tools/               # Tool modules
│   ├── __init__.py
│   ├── health.py        # ping, server_info
│   ├── documents.py     # create_document
│   ├── drawing.py       # draw_rectangle
│   ├── text.py          # (placeholder)
│   ├── layers.py        # (placeholder)
│   └── export.py        # (placeholder)
├── backends/            # Backend implementations
│   ├── __init__.py
│   ├── mock_backend.py  # In-memory mock for dev/test
│   └── com_backend.py   # CorelDRAW COM automation (future)
├── models/              # Data models (future)
└── utils/               # Shared utilities (future)
```

## Backend Interface

`backend.py` defines `Backend` (ABC), `create_backend(kind)` factory, and shared data models (`DocumentInfo`, `RectangleInfo`, `ActionRecord`).

| Method | Parameters | Returns |
|--------|-----------|---------|
| `connect()` | — | `bool` |
| `disconnect()` | — | `bool` |
| `new_document()` | name, width, height, units | `dict` |
| `open_document()` | path | `dict` |
| `save_document()` | path (optional) | `dict` |
| `draw_rectangle()` | x, y, width, height | `dict` |
| `draw_circle()` | x, y, radius | `dict` |
| `add_text()` | x, y, text, font_size | `dict` |
| `export_pdf()` | path | `dict` |

## Server Lifecycle

1. `server.py` creates a `FastMCP` instance
2. `_register_tools()` creates the backend via `create_backend("mock")`
3. `registry.register_all(mcp, backend)` imports each tool module and calls `register(mcp, backend)`
4. Each tool module registers its tools via `@mcp.tool()` decorators
5. `mcp.run(transport="stdio")` starts listening for MCP clients