import pytest

from coreldraw_mcp.tools.shapes import register
from mcp.server import MCPServer


@pytest.fixture()
def tools(fake_app):
    mcp = MCPServer("test")
    register(mcp)
    return {t.name: t.fn for t in mcp._tool_manager.list_tools()}


def test_add_rectangle_converts_units_to_points(tools, fake_app):
    result = tools["add_rectangle"](x=1, y=1, width=1, height=2, unit="in")
    assert result["type"] == "rectangle"
    shape = fake_app.ActiveDocument.ActivePage.Shapes[-1]
    assert shape.PositionX == 72
    assert shape.PositionY == 72
    assert shape.SizeWidth == 72
    assert shape.SizeHeight == 144


def test_add_ellipse(tools, fake_app):
    result = tools["add_ellipse"](x=0, y=0, width=10, height=20)
    assert result["type"] == "ellipse"
    shape = fake_app.ActiveDocument.ActivePage.Shapes[-1]
    assert shape.SizeWidth == 10
    assert shape.SizeHeight == 20


def test_add_text_sets_font_and_size(tools, fake_app):
    result = tools["add_text"](x=0, y=0, text="Hello", font="Arial", size=24)
    assert result["type"] == "text"
    shape = fake_app.ActiveDocument.ActivePage.Shapes[-1]
    assert shape.Text.Story.Font == "Arial"
    assert shape.Text.Story.Size == 24


def test_list_shapes_returns_all_shapes(tools, fake_app):
    tools["add_rectangle"](x=0, y=0, width=1, height=1)
    tools["add_ellipse"](x=0, y=0, width=1, height=1)
    shapes = tools["list_shapes"]()
    assert [s["type"] for s in shapes] == ["rectangle", "ellipse"]


def test_delete_shape_removes_it(tools, fake_app):
    tools["add_rectangle"](x=0, y=0, width=1, height=1)
    shape = fake_app.ActiveDocument.ActivePage.Shapes[-1]
    result = tools["delete_shape"](shape.Name)
    assert result["deleted"] == shape.Name
    assert shape.deleted is True


def test_delete_shape_raises_for_unknown_name(tools, fake_app):
    with pytest.raises(ValueError, match="No shape named"):
        tools["delete_shape"]("does-not-exist")


def test_set_shape_fill_applies_rgb_color(tools, fake_app):
    tools["add_rectangle"](x=0, y=0, width=1, height=1)
    shape = fake_app.ActiveDocument.ActivePage.Shapes[-1]
    shape.Fill = type("Fill", (), {"ApplyUniformFill": lambda self, color: setattr(shape, "fill", color)})()
    result = tools["set_shape_fill"](shape.Name, 10, 20, 30)
    assert result["fill"] == [10, 20, 30]
    assert shape.fill == (10, 20, 30)
