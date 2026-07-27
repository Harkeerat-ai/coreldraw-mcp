from abc import ABC, abstractmethod
from typing import Any


class Backend(ABC):
    @abstractmethod
    def connect(self) -> bool: ...

    @abstractmethod
    def disconnect(self) -> bool: ...

    @abstractmethod
    def create_document(
        self, name: str, width: float, height: float, units: str
    ) -> dict[str, Any]: ...

    @abstractmethod
    def list_documents(self) -> list[dict[str, Any]]: ...

    @abstractmethod
    def get_active_document(self) -> dict[str, Any] | None: ...

    @abstractmethod
    def set_active_document(self, doc_id: str) -> dict[str, Any]: ...

    @abstractmethod
    def close_document(self, doc_id: str) -> dict[str, Any]: ...

    @abstractmethod
    def open_document(self, path: str) -> dict[str, Any]: ...

    @abstractmethod
    def save_document(self, path: str | None = None) -> dict[str, Any]: ...

    @abstractmethod
    def draw_rectangle(
        self, x: float, y: float, width: float, height: float, corner_radius: float = 0
    ) -> dict[str, Any]: ...

    @abstractmethod
    def draw_circle(
        self, x: float, y: float, radius: float
    ) -> dict[str, Any]: ...

    @abstractmethod
    def list_shapes(self) -> list[dict[str, Any]]: ...

    @abstractmethod
    def get_shape(self, shape_id: str) -> dict[str, Any]: ...

    @abstractmethod
    def delete_shape(self, shape_id: str) -> dict[str, Any]: ...

    @abstractmethod
    def add_text(
        self, x: float, y: float, text: str, font_size: float = 12
    ) -> dict[str, Any]: ...

    @abstractmethod
    def export_pdf(self, path: str) -> dict[str, Any]: ...