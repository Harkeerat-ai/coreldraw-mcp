# API Reference

## Tools

### `ping`

Check whether the server is alive.

**Returns:** `"Pong!"`

### `server_info`

Return basic server information.

**Returns:**

```json
{
    "name": "CorelDRAW MCP",
    "version": "0.1.0",
    "backend": "mock",
    "status": "running"
}
```

### `create_document`

Create a new document with the specified dimensions.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `name` | `str` | `"Untitled"` | Document name |
| `width` | `float` | `210` | Page width |
| `height` | `float` | `297` | Page height |
| `units` | `str` | `"mm"` | Unit of measurement |

**Returns:**

```json
{
    "success": true,
    "document_id": "doc-001",
    "name": "Untitled",
    "width": 210,
    "height": 297,
    "units": "mm"
}
```

### `draw_rectangle`

Draw a rectangle at the specified position and size.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `x` | `float` | — | Left edge position |
| `y` | `float` | — | Top edge position |
| `width` | `float` | — | Rectangle width |
| `height` | `float` | — | Rectangle height |

**Returns:**

```json
{
    "success": true,
    "x": 10,
    "y": 20,
    "width": 50,
    "height": 25
}
```

## Server

The server runs on **stdio transport** and is compatible with any MCP client (Claude Desktop, MCP Inspector, etc.).

### Running

```bash
python -m coreldraw_mcp
```

### Development

```bash
uv run mcp dev src/coreldraw_mcp/server.py
```