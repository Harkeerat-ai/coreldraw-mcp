class DocumentNotFoundError(Exception):
    def __init__(self, doc_id: str) -> None:
        self.doc_id = doc_id
        super().__init__(f"Document not found: {doc_id}")


class NoActiveDocumentError(Exception):
    def __init__(self) -> None:
        super().__init__("No active document")


class BackendNotConnectedError(Exception):
    def __init__(self) -> None:
        super().__init__("Backend is not connected")


class InvalidDimensionsError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)


class ShapeNotFoundError(Exception):
    def __init__(self, shape_id: str) -> None:
        self.shape_id = shape_id
        super().__init__(f"Shape not found: {shape_id}")