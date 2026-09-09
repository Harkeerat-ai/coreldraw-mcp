import pytest

from coreldraw_mcp.tools.documents import register
from mcp.server import MCPServer


@pytest.fixture()
def tools(fake_app):
    mcp = MCPServer("test")
    register(mcp)
    return {t.name: t.fn for t in mcp._tool_manager.list_tools()}


def test_create_document_sets_page_size_in_points(tools, fake_app):
    result = tools["create_document"](width=1, height=2, unit="in")
    doc = fake_app.Documents[-1]
    assert result["name"] == doc.Name
    assert doc.ActivePage._width == 72
    assert doc.ActivePage._height == 144


def test_open_document_registers_new_document(tools, fake_app):
    result = tools["open_document"]("/tmp/example.cdr")
    assert result["name"] == "example.cdr"
    assert fake_app.Documents[-1].FilePath.endswith("example.cdr")


def test_save_document_as_new_path(tools, fake_app):
    result = tools["save_document"](path="/tmp/out.cdr")
    assert result["path"].endswith("out.cdr")
    assert fake_app.ActiveDocument.saved_path.endswith("out.cdr")


def test_close_document_marks_closed(tools, fake_app):
    doc = fake_app.ActiveDocument
    result = tools["close_document"]()
    assert result["closed"] == doc.Name
    assert doc.closed is True


def test_export_document_rejects_unknown_extension(tools, fake_app):
    with pytest.raises(ValueError, match="Unsupported export extension"):
        tools["export_document"]("/tmp/out.weird")
