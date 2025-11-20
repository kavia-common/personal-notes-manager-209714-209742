# personal-notes-manager-209714-209742

Django REST API backend for a Personal Notes Manager.

## Quick Start

- API root: `/api/`
- Interactive docs: `/docs` (Swagger) and `/redoc`
- Health check: `/api/health/`

## Endpoints

- `GET /api/notes/` — list notes
- `POST /api/notes/` — create note
  - Body: `{ "title": "My title", "content": "Optional text", "is_archived": false }`
- `GET /api/notes/{id}/` — retrieve note
- `PUT /api/notes/{id}/` — update entire note
- `PATCH /api/notes/{id}/` — partial update
- `DELETE /api/notes/{id}/` — delete note

Validation:
- `title` must not be empty after trimming.
- `content` may be empty.

Note: This project uses SQLite by default and DRF with drf-yasg for docs.
