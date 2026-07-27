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