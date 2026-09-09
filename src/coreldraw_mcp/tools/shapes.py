"""Tools for creating and inspecting shapes on the active CorelDRAW page."""

from __future__ import annotations

from mcp.server import MCPServer

from ..connection import connection
from ..units import to_points


def _active_page():
    return connection.app.ActiveDocument.ActivePage


def _find_shape(page, name: str):
    for shape in page.Shapes:
        if shape.Name == name:
            return shape
    raise ValueError(f"No shape named '{name}' found on the active page.")


def register(mcp: MCPServer) -> None:
    @mcp.tool()
    def add_rectangle(x: float, y: float, width: float, height: float, unit: str = "pt") -> dict:
        """Add a rectangle to the active page. (x, y) is one corner; width/height extend from it."""
        page = _active_page()
        x1, y1 = to_points(x, unit), to_points(y, unit)
        x2, y2 = x1 + to_points(width, unit), y1 + to_points(height, unit)
        shape = page.Shapes.AddRectangle(x1, y1, x2, y2)
        return {"name": shape.Name, "type": "rectangle"}

    @mcp.tool()
    def add_ellipse(x: float, y: float, width: float, height: float, unit: str = "pt") -> dict:
        """Add an ellipse to the active page, bounded by (x, y) and (x+width, y+height)."""
        page = _active_page()
        x1, y1 = to_points(x, unit), to_points(y, unit)
        x2, y2 = x1 + to_points(width, unit), y1 + to_points(height, unit)
        shape = page.Shapes.AddEllipse(x1, y1, x2, y2)
        return {"name": shape.Name, "type": "ellipse"}

    @mcp.tool()
    def add_text(
        x: float,
        y: float,
        text: str,
        unit: str = "pt",
        font: str | None = None,
        size: float | None = None,
    ) -> dict:
        """Add artistic text to the active page at (x, y)."""
        page = _active_page()
        shape = page.Shapes.AddArtisticText(to_points(x, unit), to_points(y, unit), text)
        if font:
            shape.Text.Story.Font = font
        if size:
            shape.Text.Story.Size = size
        return {"name": shape.Name, "type": "text"}

    @mcp.tool()
    def list_shapes() -> list[dict]:
        """List shapes on the active page with their position and size, in points."""
        page = _active_page()
        return [
            {
                "name": shape.Name,
                "type": str(shape.Type),
                "position_x": shape.PositionX,
                "position_y": shape.PositionY,
                "width": shape.SizeWidth,
                "height": shape.SizeHeight,
            }
            for shape in page.Shapes
        ]

    @mcp.tool()
    def delete_shape(name: str) -> dict:
        """Delete a shape on the active page by name."""
        page = _active_page()
        _find_shape(page, name).Delete()
        return {"deleted": name}

    @mcp.tool()
    def set_shape_fill(name: str, red: int, green: int, blue: int) -> dict:
        """Set a shape's fill to a solid RGB color (0-255 per channel)."""
        page = _active_page()
        shape = _find_shape(page, name)
        color = connection.app.CreateRGBColor(red, green, blue)
        shape.Fill.ApplyUniformFill(color)
        return {"name": name, "fill": [red, green, blue]}
