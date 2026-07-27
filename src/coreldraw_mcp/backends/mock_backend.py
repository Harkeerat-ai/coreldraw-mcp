from typing import Any

from coreldraw_mcp.api.backend import Backend
from coreldraw_mcp.domain.circle import Circle
from coreldraw_mcp.domain.rectangle import Rectangle
from coreldraw_mcp.logger import get_logger
from coreldraw_mcp.services.document_manager import DocumentManager
from coreldraw_mcp.services.shape_manager import ShapeManager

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


def _shape_to_dict(shape: Any) -> dict[str, Any]:
    d: dict[str, Any] = {
        "id": shape.id,
        "name": shape.name,
        "type": shape.type.value,
        "x": shape.x,
        "y": shape.y,
        "rotation": shape.rotation,
        "visible": shape.visible,
        "locked": shape.locked,
        "bounds": list(shape.bounds),
    }
    if isinstance(shape, Rectangle):
        d["width"] = shape.width
        d["height"] = shape.height
        d["corner_radius"] = shape.corner_radius
    elif isinstance(shape, Circle):
        d["radius"] = shape.radius
    return d


class MockBackend(Backend):
    def __init__(self) -> None:
        self._doc_mgr = DocumentManager()
        self._shape_mgr = ShapeManager(self._doc_mgr)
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
        self, x: float, y: float, width: float, height: float, corner_radius: float = 0
    ) -> dict[str, Any]:
        shape = self._shape_mgr.create_rectangle(x, y, width, height, corner_radius)
        result = _shape_to_dict(shape)
        result["success"] = True
        return result

    def draw_circle(self, x: float, y: float, radius: float) -> dict[str, Any]:
        shape = self._shape_mgr.create_circle(x, y, radius)
        result = _shape_to_dict(shape)
        result["success"] = True
        return result

    def list_shapes(self) -> list[dict[str, Any]]:
        shapes = self._shape_mgr.list_shapes()
        return [_shape_to_dict(s) for s in shapes]

    def get_shape(self, shape_id: str) -> dict[str, Any]:
        shape = self._shape_mgr.get_shape(shape_id)
        result = _shape_to_dict(shape)
        result["success"] = True
        return result

    def delete_shape(self, shape_id: str) -> dict[str, Any]:
        self._shape_mgr.delete_shape(shape_id)
        return {"success": True, "shape_id": shape_id}

    def add_text(
        self, x: float, y: float, text: str, font_size: float = 12
    ) -> dict[str, Any]:
        logger.info("Mock add_text at (%.1f, %.1f): %s", x, y, text)
        return {"success": True, "x": x, "y": y, "text": text, "font_size": font_size}

    def export_pdf(self, path: str) -> dict[str, Any]:
        logger.info("Mock export_pdf: %s", path)
        return {"success": True, "path": path}