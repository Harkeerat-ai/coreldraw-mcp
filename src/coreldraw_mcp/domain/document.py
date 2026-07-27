from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Document:
    id: str
    name: str
    width: float
    height: float
    units: str
    created_at: datetime = field(default_factory=datetime.now)
    modified_at: datetime = field(default_factory=datetime.now)
    pages: list = field(default_factory=list)
    metadata: dict = field(default_factory=dict)