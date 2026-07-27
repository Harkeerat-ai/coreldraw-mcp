from enum import Enum


class ShapeType(str, Enum):
    RECTANGLE = "rectangle"
    ELLIPSE = "ellipse"
    CIRCLE = "circle"
    LINE = "line"
    TEXT = "text"
    POLYGON = "polygon"
    CURVE = "curve"