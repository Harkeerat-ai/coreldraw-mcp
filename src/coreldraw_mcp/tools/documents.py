"""Tools for creating, opening, saving, and exporting CorelDRAW documents."""

from __future__ import annotations

from pathlib import Path

from mcp.server import MCPServer

from ..connection import connection
from ..units import to_points

# Maps a target file extension to the name of the corresponding cdrFilter
# enum member exposed by CorelDRAW's type library (via win32com constants).
_EXPORT_FILTERS = {
    ".png": "cdrPNG",
    ".jpg": "cdrJPG",
    ".jpeg": "cdrJPG",
    ".pdf": "cdrPDF",
    ".svg": "cdrSVG",
    ".ai": "cdrAI",
    ".eps": "cdrEPS",
    ".tif": "cdrTIF",
    ".tiff": "cdrTIF",
}


def register(mcp: MCPServer) -> None:
    @mcp.tool()
    def create_document(width: float = 8.5, height: float = 11.0, unit: str = "in") -> dict:
        """Create a new CorelDRAW document with the given page size."""
        app = connection.app
        doc = app.Documents.Add()
        doc.ActivePage.SetSize(to_points(width, unit), to_points(height, unit))
        return {"name": doc.Name, "page_count": doc.Pages.Count}

    @mcp.tool()
    def open_document(path: str) -> dict:
        """Open an existing CorelDRAW-compatible file."""
        app = connection.app
        resolved = str(Path(path).expanduser().resolve())
        doc = app.Documents.Open(resolved)
        return {"name": doc.Name, "path": resolved}

    @mcp.tool()
    def save_document(path: str | None = None) -> dict:
        """Save the active document, optionally as a new file."""
        doc = connection.app.ActiveDocument
        if path:
            resolved = str(Path(path).expanduser().resolve())
            doc.SaveAs(resolved)
        else:
            doc.Save()
        return {"name": doc.Name, "path": doc.FilePath or None}

    @mcp.tool()
    def close_document(save: bool = False) -> dict:
        """Close the active document, optionally saving it first."""
        doc = connection.app.ActiveDocument
        name = doc.Name
        if save:
            doc.Save()
        doc.Close()
        return {"closed": name}

    @mcp.tool()
    def export_document(path: str, dpi: int = 300) -> dict:
        """Export the active document. The target format is inferred from the file extension."""
        resolved = Path(path).expanduser().resolve()
        suffix = resolved.suffix.lower()
        filter_name = _EXPORT_FILTERS.get(suffix)
        if filter_name is None:
            raise ValueError(
                f"Unsupported export extension '{suffix}'. "
                f"Supported: {', '.join(sorted(_EXPORT_FILTERS))}"
            )

        from win32com.client import constants

        doc = connection.app.ActiveDocument
        filter_value = getattr(constants, filter_name)
        export_options = doc.ExportEx(
            str(resolved),
            filter_value,
            constants.cdrCurrentPage,
            constants.cdrAllContent,
        )
        export_options.Resolution = dpi
        export_options.Finish()
        return {"exported": str(resolved)}
