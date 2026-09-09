"""Tools that report on the CorelDRAW application itself."""

from __future__ import annotations

from mcp.server import MCPServer

from ..connection import connection


def register(mcp: MCPServer) -> None:
    @mcp.tool()
    def get_app_info() -> dict:
        """Return the CorelDRAW version and a summary of the active document."""
        app = connection.app
        info = {
            "version": app.Version,
            "visible": bool(app.Visible),
            "document_count": app.Documents.Count,
            "active_document": None,
        }
        try:
            info["active_document"] = app.ActiveDocument.Name
        except Exception:
            pass
        return info

    @mcp.tool()
    def list_open_documents() -> list[dict]:
        """List every document currently open in CorelDRAW."""
        app = connection.app
        return [
            {
                "name": doc.Name,
                "path": doc.FilePath or None,
                "page_count": doc.Pages.Count,
            }
            for doc in app.Documents
        ]
