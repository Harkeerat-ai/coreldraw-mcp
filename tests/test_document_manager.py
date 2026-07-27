import pytest

from coreldraw_mcp.domain.exceptions import DocumentNotFoundError
from coreldraw_mcp.services.document_manager import DocumentManager


@pytest.fixture
def mgr() -> DocumentManager:
    return DocumentManager()


class TestCreateDocument:
    def test_creates_document_with_given_fields(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document("My Doc", 100, 200, "px")
        assert doc.name == "My Doc"
        assert doc.width == 100
        assert doc.height == 200
        assert doc.units == "px"

    def test_assigns_unique_id(self, mgr: DocumentManager) -> None:
        doc1 = mgr.create_document()
        doc2 = mgr.create_document()
        assert doc1.id != doc2.id
        assert doc1.id.startswith("doc-")
        assert doc2.id.startswith("doc-")

    def test_sets_defaults_when_no_args(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        assert doc.name == "Untitled"
        assert doc.width == 210
        assert doc.height == 297
        assert doc.units == "mm"

    def test_contains_one_page(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        assert len(doc.pages) == 1
        assert doc.pages[0].width == 210
        assert doc.pages[0].height == 297

    def test_sets_created_and_modified_timestamps(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        assert doc.created_at is not None
        assert doc.modified_at is not None

    def test_metadata_defaults_to_empty_dict(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        assert doc.metadata == {}

    def test_duplicate_names_allowed(self, mgr: DocumentManager) -> None:
        doc1 = mgr.create_document("Same")
        doc2 = mgr.create_document("Same")
        assert doc1.id != doc2.id
        assert doc1.name == doc2.name


class TestListDocuments:
    def test_returns_empty_list_initially(self, mgr: DocumentManager) -> None:
        assert mgr.list_documents() == []

    def test_returns_all_created_documents(self, mgr: DocumentManager) -> None:
        mgr.create_document("A")
        mgr.create_document("B")
        mgr.create_document("C")
        assert len(mgr.list_documents()) == 3

    def test_excludes_closed_documents(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        mgr.close_document(doc.id)
        assert mgr.list_documents() == []


class TestActiveDocument:
    def test_none_initially(self, mgr: DocumentManager) -> None:
        assert mgr.get_active_document() is None
        assert mgr.has_active_document() is False

    def test_set_to_newly_created_document(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        active = mgr.get_active_document()
        assert active is not None
        assert active.id == doc.id
        assert mgr.has_active_document() is True

    def test_switch_active_document(self, mgr: DocumentManager) -> None:
        doc1 = mgr.create_document("First")
        doc2 = mgr.create_document("Second")
        mgr.set_active_document(doc1.id)
        active = mgr.get_active_document()
        assert active is not None
        assert active.id == doc1.id

    def test_set_active_document_returns_document(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        result = mgr.set_active_document(doc.id)
        assert result.id == doc.id


class TestCloseDocument:
    def test_removes_document(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        mgr.close_document(doc.id)
        assert mgr.list_documents() == []

    def test_clears_active_when_closing_active(self, mgr: DocumentManager) -> None:
        doc = mgr.create_document()
        mgr.close_document(doc.id)
        assert mgr.has_active_document() is False

    def test_does_not_affect_active_when_closing_inactive(
        self, mgr: DocumentManager
    ) -> None:
        doc1 = mgr.create_document("First")
        doc2 = mgr.create_document("Second")
        mgr.set_active_document(doc1.id)
        mgr.close_document(doc2.id)
        active = mgr.get_active_document()
        assert active is not None
        assert active.id == doc1.id

    def test_raises_for_invalid_id(self, mgr: DocumentManager) -> None:
        with pytest.raises(DocumentNotFoundError):
            mgr.close_document("doc-nonexistent")


class TestGetDocument:
    def test_returns_document_by_id(self, mgr: DocumentManager) -> None:
        created = mgr.create_document("Test")
        fetched = mgr.get_document(created.id)
        assert fetched.id == created.id
        assert fetched.name == "Test"

    def test_raises_for_invalid_id(self, mgr: DocumentManager) -> None:
        with pytest.raises(DocumentNotFoundError):
            mgr.get_document("doc-invalid")