from typing import Any

from coreldraw_mcp.api.backend import Backend
from coreldraw_mcp.logger import get_logger

logger = get_logger(__name__)


class COMBackend(Backend):
    def connect(self) -> bool:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def disconnect(self) -> bool:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def create_document(
        self, name: str, width: float, height: float, units: str
    ) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def list_documents(self) -> list[dict[str, Any]]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def get_active_document(self) -> dict[str, Any] | None:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def set_active_document(self, doc_id: str) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def close_document(self, doc_id: str) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def open_document(self, path: str) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def save_document(self, path: str | None = None) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def draw_rectangle(
        self, x: float, y: float, width: float, height: float, corner_radius: float = 0
    ) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def draw_circle(self, x: float, y: float, radius: float) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def list_shapes(self) -> list[dict[str, Any]]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def get_shape(self, shape_id: str) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def delete_shape(self, shape_id: str) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def add_text(
        self, x: float, y: float, text: str, font_size: float = 12
    ) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)

    def export_pdf(self, path: str) -> dict[str, Any]:
        msg = "COMBackend not yet implemented"
        raise NotImplementedError(msg)