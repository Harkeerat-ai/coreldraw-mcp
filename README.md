# CorelDRAW MCP

A Model Context Protocol (MCP) server that lets AI assistants such as Claude
Desktop automate CorelDRAW through its COM Automation API.

## Status

🚧 Under development. The tool set below runs against real CorelDRAW COM
calls but has been developed and unit tested outside Windows (this
environment has no CorelDRAW to exercise the COM layer against). Before
relying on it, verify each tool once against your installed CorelDRAW
version — the automation object model has drifted slightly across releases
(X7 vs. 2018+ vs. Graphics Suite). The VBA/VSTA object browser bundled with
CorelDRAW is the fastest way to confirm exact method signatures.

## Requirements

- Windows, with CorelDRAW installed (tested target: CorelDRAW Graphics
  Suite, but most tools should work on any COM-automatable version)
- Python 3.10+
- [`pywin32`](https://pypi.org/project/pywin32/) (installed automatically on
  Windows via the dependency below)

## Installation

```bash
pip install -e .
```

## Running the server

```bash
coreldraw-mcp
```

or

```bash
python -m coreldraw_mcp
```

The server communicates over stdio, so it's meant to be launched by an MCP
client rather than run interactively.

### Claude Desktop configuration

Add an entry to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "coreldraw": {
      "command": "coreldraw-mcp"
    }
  }
}
```

CorelDRAW should already be running (or installed and launchable) on the
same machine — the server connects to a live `CorelDRAW.Application` COM
object, launching CorelDRAW if it isn't already open.

## Tools

**Application**
- `get_app_info` — CorelDRAW version, visibility, and active document name
- `list_open_documents` — name, path, and page count of every open document

**Documents**
- `create_document(width, height, unit)` — create a new document with a
  given page size (defaults to 8.5×11 in)
- `open_document(path)` — open an existing file
- `save_document(path=None)` — save in place or as a new file
- `close_document(save=False)` — close the active document
- `export_document(path, dpi=300)` — export the active document; format is
  inferred from the file extension (`.png`, `.jpg`, `.pdf`, `.svg`, `.ai`,
  `.eps`, `.tif`)

**Shapes** (operate on the active page)
- `add_rectangle(x, y, width, height, unit)`
- `add_ellipse(x, y, width, height, unit)`
- `add_text(x, y, text, unit, font=None, size=None)`
- `list_shapes()` — name, type, position, and size of every shape
- `delete_shape(name)`
- `set_shape_fill(name, red, green, blue)`

All coordinate/size parameters accept a `unit` of `pt`, `in`, `mm`, `cm`, or
`px`, converted internally to the points CorelDRAW's COM API expects.

## Development

```bash
pip install -e ".[dev]"
pytest
```

The test suite mocks the COM `Application` object (see `tests/conftest.py`)
so the tool logic — unit conversion, argument plumbing, error handling —
can run on any platform. It does not exercise real CorelDRAW COM calls.

## Goals

- Automate CorelDRAW
- Provide reusable MCP tools
- Support Claude Desktop
- Support future extensions
