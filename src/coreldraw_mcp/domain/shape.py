from dataclasses import dataclass, field
from datetime import UTC, datetime

from coreldraw_mcp.domain.shape_type import ShapeType


@dataclass
class Shape:
    id: str
    name: str
    x: float
    y: float
    rotation: float = 0
    visible: bool = True
    locked: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    modified_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    type: ShapeType = field(init=False, default=ShapeType.RECTANGLE)