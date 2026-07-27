from dataclasses import dataclass, field


@dataclass
class Selection:
    selected_shape_ids: set[str] = field(default_factory=set)