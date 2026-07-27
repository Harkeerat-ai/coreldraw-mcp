from dataclasses import dataclass

from coreldraw_mcp.domain.shape import Shape
from coreldraw_mcp.domain.shape_type import ShapeType


@dataclass(kw_only=True)
class Circle(Shape):
    radius: float

    def __post_init__(self) -> None:
        self.type = ShapeType.CIRCLE

    @property
    def bounds(self) -> tuple[float, float, float, float]:
        return (self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)