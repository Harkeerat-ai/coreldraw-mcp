import pytest

from coreldraw_mcp.tools.app import register
from mcp.server import MCPServer


@pytest.fixture()
def tools(fake_app):
    mcp = MCPServer("test")
    register(mcp)
    return {t.name: t.fn for t in mcp._tool_manager.list_tools()}


def test_get_app_info_reports_active_document(tools, fake_app):
    info = tools["get_app_info"]()
    assert info["version"] == "25.0"
    assert info["document_count"] == 1
    assert info["active_document"] == fake_app.ActiveDocument.Name


def test_list_open_documents(tools, fake_app):
    fake_app.Documents.Add()
    docs = tools["list_open_documents"]()
    assert len(docs) == 2
    assert docs[0]["page_count"] == 1
