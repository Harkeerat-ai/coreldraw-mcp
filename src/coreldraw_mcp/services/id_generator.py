import uuid


def generate_document_id() -> str:
    return f"doc-{uuid.uuid4().hex[:12]}"


def generate_page_id() -> str:
    return f"page-{uuid.uuid4().hex[:12]}"


def generate_shape_id() -> str:
    return f"shape-{uuid.uuid4().hex[:12]}"