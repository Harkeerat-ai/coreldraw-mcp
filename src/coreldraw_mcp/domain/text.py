from dataclasses import dataclass

from coreldraw_mcp.domain.shape import Shape
from coreldraw_mcp.domain.shape_type import ShapeType


@dataclass(kw_only=True)
class TextShape(Shape):
    text: str = ""
    font: str = "Arial"
    font_size: float = 12

    def __post_init__(self) -> None:
        self.type = ShapeType.TEXT