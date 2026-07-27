from typing import Any

from coreldraw_mcp.domain.circle import Circle
from coreldraw_mcp.domain.exceptions import NoActiveDocumentError
from coreldraw_mcp.domain.rectangle import Rectangle
from coreldraw_mcp.domain.shape import Shape
from coreldraw_mcp.logger import get_logger
from coreldraw_mcp.services.document_manager import DocumentManager
from coreldraw_mcp.services.id_generator import generate_shape_id

logger = get_logger(__name__)


class ShapeManager:
    def __init__(self, doc_mgr: DocumentManager) -> None:
        self._doc_mgr = doc_mgr
        self._shapes: dict[str, Shape] = {}

    def _get_active_page(self) -> Any:
        doc = self._doc_mgr.get_active_document()
        if doc is None:
            raise NoActiveDocumentError
        return doc.pages[0]

    def create_rectangle(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        corner_radius: float = 0,
        name: str = "Rectangle",
    ) -> Rectangle:
        shape = Rectangle(
            id=generate_shape_id(),
            name=name,
            x=x,
            y=y,
            width=width,
            height=height,
            corner_radius=corner_radius,
        )
        self._add_shape(shape)
        logger.info("Created rectangle %s at (%.1f, %.1f) size %.1f x %.1f", shape.id, x, y, width, height)
        return shape

    def create_circle(
        self,
        x: float,
        y: float,
        radius: float,
        name: str = "Circle",
    ) -> Circle:
        shape = Circle(
            id=generate_shape_id(),
            name=name,
            x=x,
            y=y,
            radius=radius,
        )
        self._add_shape(shape)
        logger.info("Created circle %s at (%.1f, %.1f) radius %.1f", shape.id, x, y, radius)
        return shape

    def _add_shape(self, shape: Shape) -> None:
        page = self._get_active_page()
        page.shapes.append(shape)
        self._shapes[shape.id] = shape

    def get_shape(self, shape_id: str) -> Shape:
        shape = self._shapes.get(shape_id)
        if shape is None:
            msg = f"Shape not found: {shape_id}"
            raise ValueError(msg)
        return shape

    def list_shapes(self) -> list[Shape]:
        page = self._get_active_page()
        return list(page.shapes)

    def delete_shape(self, shape_id: str) -> None:
        shape = self.get_shape(shape_id)
        page = self._get_active_page()
        page.shapes.remove(shape)
        del self._shapes[shape_id]
        logger.info("Deleted shape: %s", shape_id)