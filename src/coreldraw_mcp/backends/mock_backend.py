from typing import Any

from coreldraw_mcp.backend import (
    ActionRecord,
    Backend,
    DocumentInfo,
    RectangleInfo,
)
from coreldraw_mcp.logger import get_logger

logger = get_logger(__name__)

_doc_counter = 0


class MockBackend(Backend):
    def __init__(self) -> None:
        self.actions: list[ActionRecord] = []
        self._connected = False

    def connect(self) -> bool:
        self._connected = True
        logger.info("MockBackend connected")
        return True

    def disconnect(self) -> bool:
        self._connected = False
        logger.info("MockBackend disconnected")
        return True

    def new_document(
        self, name: str, width: float, height: float, units: str
    ) -> dict[str, Any]:
        global _doc_counter
        _doc_counter += 1
        doc_id = f"doc-{_doc_counter:03d}"
        doc = DocumentInfo(
            document_id=doc_id,
            name=name or "Untitled",
            width=width,
            height=height,
            units=units,
        )
        self.actions.append(ActionRecord("new_document", {
            "name": name, "width": width, "height": height, "units": units
        }, doc))
        logger.info("Created document: %s (%s)", doc_id, name)
        return {
            "success": True,
            "document_id": doc_id,
            "name": doc.name,
            "width": doc.width,
            "height": doc.height,
            "units": doc.units,
        }

    def open_document(self, path: str) -> dict[str, Any]:
        self.actions.append(ActionRecord("open_document", {"path": path}))
        logger.info("Opened document: %s", path)
        return {"success": True, "path": path}

    def save_document(self, path: str | None = None) -> dict[str, Any]:
        self.actions.append(ActionRecord("save_document", {"path": path}))
        logger.info("Saved document: %s", path or "current")
        return {"success": True, "path": path or "current"}

    def draw_rectangle(
        self, x: float, y: float, width: float, height: float
    ) -> dict[str, Any]:
        rect = RectangleInfo(x=x, y=y, width=width, height=height)
        self.actions.append(ActionRecord("draw_rectangle", {
            "x": x, "y": y, "width": width, "height": height
        }, rect))
        logger.info("Drew rectangle at (%.1f, %.1f) size %.1f x %.1f", x, y, width, height)
        return {
            "success": True,
            "x": x,
            "y": y,
            "width": width,
            "height": height,
        }

    def draw_circle(
        self, x: float, y: float, radius: float
    ) -> dict[str, Any]:
        self.actions.append(ActionRecord("draw_circle", {
            "x": x, "y": y, "radius": radius
        }))
        logger.info("Drew circle at (%.1f, %.1f) radius %.1f", x, y, radius)
        return {"success": True, "x": x, "y": y, "radius": radius}

    def add_text(
        self, x: float, y: float, text: str, font_size: float = 12
    ) -> dict[str, Any]:
        self.actions.append(ActionRecord("add_text", {
            "x": x, "y": y, "text": text, "font_size": font_size
        }))
        logger.info("Added text at (%.1f, %.1f): %s", x, y, text)
        return {"success": True, "x": x, "y": y, "text": text, "font_size": font_size}

    def export_pdf(self, path: str) -> dict[str, Any]:
        self.actions.append(ActionRecord("export_pdf", {"path": path}))
        logger.info("Exported PDF: %s", path)
        return {"success": True, "path": path}