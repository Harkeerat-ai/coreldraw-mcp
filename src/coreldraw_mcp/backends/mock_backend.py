from typing import Any

from coreldraw_mcp.api.backend import Backend
from coreldraw_mcp.logger import get_logger
from coreldraw_mcp.services.document_manager import DocumentManager

logger = get_logger(__name__)


def _doc_to_dict(doc: Any) -> dict[str, Any]:
    return {
        "document_id": doc.id,
        "name": doc.name,
        "width": doc.width,
        "height": doc.height,
        "units": doc.units,
        "pages": len(doc.pages),
        "created_at": doc.created_at.isoformat(),
        "modified_at": doc.modified_at.isoformat(),
    }


class MockBackend(Backend):
    def __init__(self) -> None:
        self._doc_mgr = DocumentManager()
        self._connected = False

    def connect(self) -> bool:
        self._connected = True
        logger.info("MockBackend connected")
        return True

    def disconnect(self) -> bool:
        self._connected = False
        logger.info("MockBackend disconnected")
        return True

    def create_document(
        self, name: str, width: float, height: float, units: str
    ) -> dict[str, Any]:
        doc = self._doc_mgr.create_document(name, width, height, units)
        result = _doc_to_dict(doc)
        result["success"] = True
        return result

    def list_documents(self) -> list[dict[str, Any]]:
        docs = self._doc_mgr.list_documents()
        return [_doc_to_dict(d) for d in docs]

    def get_active_document(self) -> dict[str, Any] | None:
        doc = self._doc_mgr.get_active_document()
        if doc is None:
            return None
        result = _doc_to_dict(doc)
        result["success"] = True
        return result

    def set_active_document(self, doc_id: str) -> dict[str, Any]:
        doc = self._doc_mgr.set_active_document(doc_id)
        result = _doc_to_dict(doc)
        result["success"] = True
        return result

    def close_document(self, doc_id: str) -> dict[str, Any]:
        self._doc_mgr.close_document(doc_id)
        return {"success": True, "document_id": doc_id}

    def open_document(self, path: str) -> dict[str, Any]:
        logger.info("Open from disk not yet implemented: %s", path)
        return {"success": True, "path": path}

    def save_document(self, path: str | None = None) -> dict[str, Any]:
        logger.info("Save to disk not yet implemented: %s", path or "current")
        return {"success": True, "path": path or "current"}

    def draw_rectangle(
        self, x: float, y: float, width: float, height: float
    ) -> dict[str, Any]:
        logger.info("Mock draw_rectangle at (%.1f, %.1f) size %.1f x %.1f", x, y, width, height)
        return {"success": True, "x": x, "y": y, "width": width, "height": height}

    def draw_circle(self, x: float, y: float, radius: float) -> dict[str, Any]:
        logger.info("Mock draw_circle at (%.1f, %.1f) radius %.1f", x, y, radius)
        return {"success": True, "x": x, "y": y, "radius": radius}

    def add_text(
        self, x: float, y: float, text: str, font_size: float = 12
    ) -> dict[str, Any]:
        logger.info("Mock add_text at (%.1f, %.1f): %s", x, y, text)
        return {"success": True, "x": x, "y": y, "text": text, "font_size": font_size}

    def export_pdf(self, path: str) -> dict[str, Any]:
        logger.info("Mock export_pdf: %s", path)
        return {"success": True, "path": path}