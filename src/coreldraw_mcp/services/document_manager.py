from datetime import UTC, datetime

from coreldraw_mcp.domain.document import Document
from coreldraw_mcp.domain.exceptions import DocumentNotFoundError
from coreldraw_mcp.domain.page import Page
from coreldraw_mcp.logger import get_logger
from coreldraw_mcp.services.id_generator import generate_document_id, generate_page_id

logger = get_logger(__name__)


class DocumentManager:
    def __init__(self) -> None:
        self._documents: dict[str, Document] = {}
        self._active_document_id: str | None = None

    def create_document(
        self,
        name: str = "Untitled",
        width: float = 210,
        height: float = 297,
        units: str = "mm",
    ) -> Document:
        doc_id = generate_document_id()
        page_id = generate_page_id()
        page = Page(id=page_id, width=width, height=height)
        now = datetime.now(UTC)
        doc = Document(
            id=doc_id,
            name=name,
            width=width,
            height=height,
            units=units,
            pages=[page],
            created_at=now,
            modified_at=now,
        )
        self._documents[doc_id] = doc
        self._active_document_id = doc_id
        logger.info("Created document: %s (%s)", doc_id, name)
        return doc

    def get_document(self, doc_id: str) -> Document:
        doc = self._documents.get(doc_id)
        if doc is None:
            raise DocumentNotFoundError(doc_id)
        return doc

    def list_documents(self) -> list[Document]:
        return list(self._documents.values())

    def close_document(self, doc_id: str) -> None:
        if doc_id not in self._documents:
            raise DocumentNotFoundError(doc_id)
        del self._documents[doc_id]
        if self._active_document_id == doc_id:
            self._active_document_id = None
        logger.info("Closed document: %s", doc_id)

    def set_active_document(self, doc_id: str) -> Document:
        doc = self.get_document(doc_id)
        self._active_document_id = doc_id
        logger.info("Active document changed to: %s", doc_id)
        return doc

    def get_active_document(self) -> Document | None:
        if self._active_document_id is None:
            return None
        return self._documents.get(self._active_document_id)

    def has_active_document(self) -> bool:
        return (
            self._active_document_id is not None
            and self._active_document_id in self._documents
        )