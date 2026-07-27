from dataclasses import dataclass

from coreldraw_mcp.domain.shape import Shape
from coreldraw_mcp.domain.shape_type import ShapeType


@dataclass(kw_only=True)
class Rectangle(Shape):
    width: float
    height: float
    corner_radius: float = 0

    def __post_init__(self) -> None:
        self.type = ShapeType.RECTANGLE

    @property
    def bounds(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, self.width, self.height)