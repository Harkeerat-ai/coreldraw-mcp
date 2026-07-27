import pytest

from coreldraw_mcp.domain.exceptions import InvalidDimensionsError, NoActiveDocumentError, ShapeNotFoundError
from coreldraw_mcp.services.document_manager import DocumentManager
from coreldraw_mcp.services.shape_manager import ShapeManager


@pytest.fixture
def doc_mgr() -> DocumentManager:
    return DocumentManager()


@pytest.fixture
def shape_mgr(doc_mgr: DocumentManager) -> ShapeManager:
    doc_mgr.create_document("Test", 210, 297, "mm")
    return ShapeManager(doc_mgr)


class TestCreateRectangle:
    def test_creates_rectangle_with_given_fields(self, shape_mgr: ShapeManager) -> None:
        rect = shape_mgr.create_rectangle(10, 20, 100, 50, 5)
        assert rect.x == 10
        assert rect.y == 20
        assert rect.width == 100
        assert rect.height == 50
        assert rect.corner_radius == 5

    def test_assigns_unique_id(self, shape_mgr: ShapeManager) -> None:
        r1 = shape_mgr.create_rectangle(0, 0, 10, 10)
        r2 = shape_mgr.create_rectangle(0, 0, 10, 10)
        assert r1.id != r2.id
        assert r1.id.startswith("shape-")
        assert r2.id.startswith("shape-")

    def test_sets_shape_type(self, shape_mgr: ShapeManager) -> None:
        rect = shape_mgr.create_rectangle(0, 0, 10, 10)
        assert rect.type.value == "rectangle"

    def test_bounds_matches_dimensions(self, shape_mgr: ShapeManager) -> None:
        rect = shape_mgr.create_rectangle(10, 20, 100, 50)
        assert rect.bounds == (10, 20, 100, 50)

    def test_raises_without_active_document(self) -> None:
        mgr = DocumentManager()
        sm = ShapeManager(mgr)
        with pytest.raises(NoActiveDocumentError):
            sm.create_rectangle(0, 0, 10, 10)

    def test_raises_for_negative_width(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_rectangle(0, 0, -10, 10)

    def test_raises_for_zero_width(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_rectangle(0, 0, 0, 10)

    def test_raises_for_negative_height(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_rectangle(0, 0, 10, -5)

    def test_raises_for_zero_height(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_rectangle(0, 0, 10, 0)

    def test_raises_for_negative_corner_radius(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_rectangle(0, 0, 10, 10, -1)


class TestCreateCircle:
    def test_creates_circle_with_given_fields(self, shape_mgr: ShapeManager) -> None:
        circle = shape_mgr.create_circle(50, 50, 25)
        assert circle.x == 50
        assert circle.y == 50
        assert circle.radius == 25

    def test_sets_shape_type(self, shape_mgr: ShapeManager) -> None:
        circle = shape_mgr.create_circle(0, 0, 10)
        assert circle.type.value == "circle"

    def test_bounds_accounts_for_radius(self, shape_mgr: ShapeManager) -> None:
        circle = shape_mgr.create_circle(50, 50, 25)
        assert circle.bounds == (25, 25, 50, 50)

    def test_raises_for_negative_radius(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_circle(0, 0, -5)

    def test_raises_for_zero_radius(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(InvalidDimensionsError):
            shape_mgr.create_circle(0, 0, 0)


class TestListShapes:
    def test_returns_empty_initially(self, shape_mgr: ShapeManager) -> None:
        assert shape_mgr.list_shapes() == []

    def test_returns_all_shapes(self, shape_mgr: ShapeManager) -> None:
        shape_mgr.create_rectangle(0, 0, 10, 10)
        shape_mgr.create_circle(0, 0, 5)
        shape_mgr.create_rectangle(5, 5, 20, 20)
        assert len(shape_mgr.list_shapes()) == 3

    def test_excludes_deleted_shapes(self, shape_mgr: ShapeManager) -> None:
        r = shape_mgr.create_rectangle(0, 0, 10, 10)
        c = shape_mgr.create_circle(0, 0, 5)
        shape_mgr.delete_shape(r.id)
        assert len(shape_mgr.list_shapes()) == 1
        assert shape_mgr.list_shapes()[0].id == c.id


class TestGetShape:
    def test_returns_shape_by_id(self, shape_mgr: ShapeManager) -> None:
        rect = shape_mgr.create_rectangle(10, 20, 100, 50)
        fetched = shape_mgr.get_shape(rect.id)
        assert fetched.id == rect.id
        assert fetched.x == 10

    def test_raises_for_invalid_id(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(ShapeNotFoundError):
            shape_mgr.get_shape("shape-invalid")


class TestDeleteShape:
    def test_removes_shape(self, shape_mgr: ShapeManager) -> None:
        rect = shape_mgr.create_rectangle(0, 0, 10, 10)
        shape_mgr.delete_shape(rect.id)
        assert len(shape_mgr.list_shapes()) == 0

    def test_raises_for_invalid_id(self, shape_mgr: ShapeManager) -> None:
        with pytest.raises(ShapeNotFoundError):
            shape_mgr.delete_shape("shape-invalid")

    def test_raises_for_already_deleted(self, shape_mgr: ShapeManager) -> None:
        rect = shape_mgr.create_rectangle(0, 0, 10, 10)
        shape_mgr.delete_shape(rect.id)
        with pytest.raises(ShapeNotFoundError):
            shape_mgr.delete_shape(rect.id)


class TestPreservesOrder:
    def test_list_maintains_insertion_order(self, shape_mgr: ShapeManager) -> None:
        r1 = shape_mgr.create_rectangle(0, 0, 10, 10, name="First")
        c = shape_mgr.create_circle(0, 0, 5, name="Middle")
        r2 = shape_mgr.create_rectangle(5, 5, 20, 20, name="Last")
        shapes = shape_mgr.list_shapes()
        assert shapes[0].name == "First"
        assert shapes[1].name == "Middle"
        assert shapes[2].name == "Last"