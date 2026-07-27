from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class DocumentInfo:
    document_id: str
    name: str
    width: float
    height: float
    units: str


@dataclass
class RectangleInfo:
    x: float
    y: float
    width: float
    height: float


@dataclass
class ActionRecord:
    action: str
    params: dict[str, Any] = field(default_factory=dict)
    result: Any = None


class Backend(ABC):
    @abstractmethod
    def connect(self) -> bool: ...

    @abstractmethod
    def disconnect(self) -> bool: ...

    @abstractmethod
    def new_document(
        self, name: str, width: float, height: float, units: str
    ) -> dict[str, Any]: ...

    @abstractmethod
    def open_document(self, path: str) -> dict[str, Any]: ...

    @abstractmethod
    def save_document(self, path: str | None = None) -> dict[str, Any]: ...

    @abstractmethod
    def draw_rectangle(
        self, x: float, y: float, width: float, height: float
    ) -> dict[str, Any]: ...

    @abstractmethod
    def draw_circle(
        self, x: float, y: float, radius: float
    ) -> dict[str, Any]: ...

    @abstractmethod
    def add_text(
        self, x: float, y: float, text: str, font_size: float = 12
    ) -> dict[str, Any]: ...

    @abstractmethod
    def export_pdf(self, path: str) -> dict[str, Any]: ...


def create_backend(kind: str = "mock") -> Backend:
    if kind == "mock":
        from coreldraw_mcp.backends.mock_backend import MockBackend
        return MockBackend()
    if kind == "com":
        from coreldraw_mcp.backends.com_backend import COMBackend
        return COMBackend()
    msg = f"Unknown backend kind: {kind}"
    raise ValueError(msg)