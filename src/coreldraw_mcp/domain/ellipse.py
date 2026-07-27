from dataclasses import dataclass

from coreldraw_mcp.domain.shape import Shape
from coreldraw_mcp.domain.shape_type import ShapeType


@dataclass(kw_only=True)
class Ellipse(Shape):
    radius_x: float
    radius_y: float

    def __post_init__(self) -> None:
        self.type = ShapeType.ELLIPSE

    @property
    def bounds(self) -> tuple[float, float, float, float]:
        return (self.x - self.radius_x, self.y - self.radius_y, self.radius_x * 2, self.radius_y * 2)