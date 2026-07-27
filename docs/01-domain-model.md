# Domain Model

This document describes the domain objects used throughout the CorelDRAW MCP server.

## Document

```
Document
├── id: str              # UUID (e.g. "doc-8f1fcb51")
├── name: str
├── width: float
├── height: float
├── units: str
├── pages: list[Page]
├── created_at: datetime
├── modified_at: datetime
└── metadata: dict
```

The `Document` is the top-level container. It holds page geometry, timestamps, and an extensible metadata dictionary for future fields (author, template, color profile, etc.).

## Page

```
Page
├── id: str              # UUID (e.g. "page-a3f7cd2e")
├── width: float
├── height: float
└── shapes: list         # Shape objects (implemented in Milestone 6)
```

Each document starts with one default page. Pages track their own dimensions and will later hold shape collections, layers, guides, and bleed settings.

## Shape (placeholder)

```
Shape              (future)
├── id
├── type            # rectangle, circle, text, line
├── x, y
├── width, height
├── properties      # dict
└── page_id
```

Shapes will be introduced in Milestone 6, when we build the in-memory drawing model.

## Exceptions

| Exception | Raised When |
|-----------|-------------|
| `DocumentNotFoundError` | Referencing a non-existent document ID |
| `NoActiveDocumentError` | An operation requires an active document but none is set |
| `BackendNotConnectedError` | A backend operation is attempted before `connect()` |