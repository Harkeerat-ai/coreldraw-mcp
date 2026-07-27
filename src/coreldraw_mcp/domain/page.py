from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from coreldraw_mcp.domain.shape import Shape


@dataclass
class Page:
    id: str
    width: float
    height: float
    shapes: list["Shape"] = field(default_factory=list)