from __future__ import annotations

import sys
import types
from typing import Any

import pytest

from coreldraw_mcp.connection import connection


class FakeShape:
    def __init__(self, name: str, type_: str = "rectangle") -> None:
        self.Name = name
        self.Type = type_
        self.PositionX = 0.0
        self.PositionY = 0.0
        self.SizeWidth = 0.0
        self.SizeHeight = 0.0
        self.deleted = False
        self.fill: Any = None

    def Delete(self) -> None:
        self.deleted = True


class FakeShapes(list):
    def AddRectangle(self, x1, y1, x2, y2, *args):
        shape = FakeShape("Rectangle1", "rectangle")
        shape.PositionX, shape.PositionY = x1, y1
        shape.SizeWidth, shape.SizeHeight = x2 - x1, y2 - y1
        self.append(shape)
        return shape

    def AddEllipse(self, x1, y1, x2, y2):
        shape = FakeShape("Ellipse1", "ellipse")
        shape.PositionX, shape.PositionY = x1, y1
        shape.SizeWidth, shape.SizeHeight = x2 - x1, y2 - y1
        self.append(shape)
        return shape

    def AddArtisticText(self, x, y, text):
        shape = FakeShape("Text1", "text")
        shape.PositionX, shape.PositionY = x, y
        shape.text_content = text
        shape.Text = types.SimpleNamespace(Story=types.SimpleNamespace(Font=None, Size=None))
        self.append(shape)
        return shape


class FakePage:
    def __init__(self) -> None:
        self.Shapes = FakeShapes()
        self._width = 0.0
        self._height = 0.0

    def SetSize(self, width: float, height: float) -> None:
        self._width, self._height = width, height


class FakePages(list):
    @property
    def Count(self) -> int:
        return len(self)


class FakeDocument:
    def __init__(self, name: str = "Untitled-1") -> None:
        self.Name = name
        self.FilePath = ""
        self.ActivePage = FakePage()
        self.Pages = FakePages([self.ActivePage])
        self.saved_path: str | None = None
        self.closed = False

    def Save(self) -> None:
        pass

    def SaveAs(self, path: str) -> None:
        self.saved_path = path
        self.FilePath = path

    def Close(self) -> None:
        self.closed = True


class FakeDocuments(list):
    @property
    def Count(self) -> int:
        return len(self)

    def Add(self) -> FakeDocument:
        doc = FakeDocument(f"Untitled-{len(self) + 1}")
        self.append(doc)
        return doc

    def Open(self, path: str) -> FakeDocument:
        doc = FakeDocument(name=path.rsplit("/", 1)[-1])
        doc.FilePath = path
        self.append(doc)
        return doc


class FakeApplication:
    def __init__(self) -> None:
        self.Version = "25.0"
        self.Visible = True
        self.Documents = FakeDocuments()
        self._active_document: FakeDocument | None = None

    @property
    def ActiveDocument(self) -> FakeDocument:
        if self._active_document is None:
            raise RuntimeError("no active document")
        return self._active_document

    def CreateRGBColor(self, red: int, green: int, blue: int):
        return (red, green, blue)


@pytest.fixture()
def fake_app(monkeypatch: pytest.MonkeyPatch) -> FakeApplication:
    app = FakeApplication()
    doc = app.Documents.Add()
    app._active_document = doc
    monkeypatch.setattr(connection, "_app", app)
    return app
