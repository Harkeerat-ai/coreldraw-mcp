# API Reference

## Health Tools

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

## Document Tools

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
    "document_id": "doc-8f1fcb51",
    "name": "Untitled",
    "width": 210,
    "height": 297,
    "units": "mm",
    "pages": 1,
    "created_at": "2026-07-27T16:00:00",
    "modified_at": "2026-07-27T16:00:00"
}
```

### `list_documents`

List all open documents.

**Returns:**

```json
[
    {
        "document_id": "doc-8f1fcb51",
        "name": "Untitled",
        "width": 210,
        "height": 297,
        "units": "mm",
        "pages": 1,
        "created_at": "...",
        "modified_at": "..."
    }
]
```

### `get_active_document`

Get the currently active document.

**Returns:** Document object or `null` if no active document.

### `set_active_document`

Set the active document by ID.

**Parameters:**

| Name | Type | Description |
|------|------|-------------|
| `doc_id` | `str` | Document UUID to activate |

**Returns:** The activated document object.

### `close_document`

Close a document by ID.

**Parameters:**

| Name | Type | Description |
|------|------|-------------|
| `doc_id` | `str` | Document UUID to close |

**Returns:**

```json
{
    "success": true,
    "document_id": "doc-8f1fcb51"
}
```

## Drawing Tools

### `draw_rectangle`

Draw a rectangle at the specified position and size.

**Parameters:**

| Name | Type | Description |
|------|------|-------------|
| `x` | `float` | Left edge position |
| `y` | `float` | Top edge position |
| `width` | `float` | Rectangle width |
| `height` | `float` | Rectangle height |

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

```bash
python -m coreldraw_mcp
```

For development:

```bash
uv run mcp dev src/coreldraw_mcp/server.py
```