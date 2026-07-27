from dataclasses import dataclass

from coreldraw_mcp.domain.shape import Shape
from coreldraw_mcp.domain.shape_type import ShapeType


@dataclass(kw_only=True)
class Line(Shape):
    start_x: float
    start_y: float
    end_x: float
    end_y: float

    def __post_init__(self) -> None:
        self.type = ShapeType.LINE

    @property
    def bounds(self) -> tuple[float, float, float, float]:
        left = min(self.start_x, self.end_x)
        top = min(self.start_y, self.end_y)
        w = abs(self.end_x - self.start_x)
        h = abs(self.end_y - self.start_y)
        return (left, top, w, h)