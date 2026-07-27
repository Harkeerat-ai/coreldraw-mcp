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

**Returns:** Document object.

### `list_documents`

List all open documents.

**Returns:** Array of document objects.

### `get_active_document`

Get the currently active document.

**Returns:** Document object or `null`.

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

**Returns:** `{"success": true, "document_id": "..."}`

## Shape Tools

### `draw_rectangle`

Create a rectangle shape on the active document.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `x` | `float` | — | Left edge position |
| `y` | `float` | — | Top edge position |
| `width` | `float` | — | Rectangle width |
| `height` | `float` | — | Rectangle height |
| `corner_radius` | `float` | `0` | Corner roundness |

**Returns:** Shape object:

```json
{
    "id": "shape-89e52d2b7bce",
    "name": "Rectangle",
    "type": "rectangle",
    "x": 10,
    "y": 20,
    "rotation": 0,
    "visible": true,
    "locked": false,
    "bounds": [10, 20, 100, 50],
    "width": 100,
    "height": 50,
    "corner_radius": 5,
    "success": true
}
```

### `draw_circle`

Create a circle shape on the active document.

**Parameters:**

| Name | Type | Description |
|------|------|-------------|
| `x` | `float` | Center X position |
| `y` | `float` | Center Y position |
| `radius` | `float` | Circle radius |

**Returns:** Shape object with `type: "circle"` and `radius` field.

### `list_shapes`

List all shapes on the active document's first page.

**Returns:** Array of shape objects (in draw order).

### `get_shape`

Get a shape by its ID.

**Parameters:**

| Name | Type | Description |
|------|------|-------------|
| `shape_id` | `str` | Shape UUID |

**Returns:** Shape object.

### `delete_shape`

Delete a shape by its ID.

**Parameters:**

| Name | Type | Description |
|------|------|-------------|
| `shape_id` | `str` | Shape UUID to remove |

**Returns:** `{"success": true, "shape_id": "..."}`

## Drawing Tools

### `draw_rectangle`

(Legacy — see Shape Tools above)

## Server

The server runs on **stdio transport** and is compatible with any MCP client (Claude Desktop, MCP Inspector, etc.).

```bash
python -m coreldraw_mcp
```

For development:

```bash
uv run mcp dev src/coreldraw_mcp/server.py
```