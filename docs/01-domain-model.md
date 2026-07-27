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

The `Document` is the top-level container. It holds page geometry, timestamps, and an extensible metadata dictionary.

## Page

```
Page
├── id: str              # UUID (e.g. "page-a3f7cd2e")
├── width: float
├── height: float
└── shapes: list[Shape]
```

Each document starts with one default page. Pages maintain a list of `Shape` objects in draw order and a `dict` for O(1) shape lookup via `ShapeManager`.

## Shape Hierarchy

```
Shape (base)
├── Rectangle
├── Circle
├── Ellipse
├── Line
└── TextShape
```

### Shape (base)

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `id` | `str` | required | UUID (`shape-...`) |
| `name` | `str` | required | Display name |
| `type` | `ShapeType` | set by subclass | Enum value |
| `x` | `float` | required | X position |
| `y` | `float` | required | Y position |
| `rotation` | `float` | `0` | Rotation in degrees |
| `visible` | `bool` | `True` | Visibility toggle |
| `locked` | `bool` | `False` | Locked state |
| `created_at` | `datetime` | now | Creation timestamp |
| `modified_at` | `datetime` | now | Last modified timestamp |

### Rectangle

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `width` | `float` | required | Rectangle width |
| `height` | `float` | required | Rectangle height |
| `corner_radius` | `float` | `0` | Rounded corners |

**Bounds:** `(x, y, width, height)`

### Circle

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `radius` | `float` | required | Circle radius |

**Bounds:** `(x - r, y - r, 2r, 2r)`

### Ellipse

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `radius_x` | `float` | required | Horizontal radius |
| `radius_y` | `float` | required | Vertical radius |

**Bounds:** `(x - rx, y - ry, 2rx, 2ry)`

### Line

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `start_x` | `float` | required | Start X |
| `start_y` | `float` | required | Start Y |
| `end_x` | `float` | required | End X |
| `end_y` | `float` | required | End Y |

**Bounds:** computed from endpoints

### TextShape

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `text` | `str` | `""` | Text content |
| `font` | `str` | `"Arial"` | Font family |
| `font_size` | `float` | `12` | Font size |

## ShapeType Enum

| Value | Description |
|-------|-------------|
| `RECTANGLE` | Rectangle shape |
| `ELLIPSE` | Ellipse shape |
| `CIRCLE` | Circle shape |
| `LINE` | Line shape |
| `TEXT` | Text shape |
| `POLYGON` | Polygon (future) |
| `CURVE` | Bezier curve (future) |

## Selection

```
Selection
└── selected_shape_ids: set[str]
```

Prepared for future selection/transform tools. Not yet exposed via MCP.

## Exceptions

| Exception | Raised When |
|-----------|-------------|
| `DocumentNotFoundError` | Referencing a non-existent document ID |
| `NoActiveDocumentError` | An operation requires an active document but none is set |
| `BackendNotConnectedError` | A backend operation is attempted before `connect()` |