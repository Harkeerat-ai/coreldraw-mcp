from dataclasses import dataclass, field


@dataclass
class Page:
    id: str
    width: float
    height: float
    shapes: list = field(default_factory=list)