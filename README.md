# API Mock Server

A Flask REST API mock server for testing pagination. Serves a list of 1000 generated books and exposes URL-based status code simulation to test error handling in workflows.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

Server starts at `http://localhost:5001`.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `HOST` | `0.0.0.0` | Bind address |
| `PORT` | `5001` | Port |
| `DEBUG` | `false` | Flask debug mode |
| `DATA_SEED` | `42` | Faker seed — same seed produces identical books on every restart |

## Endpoints

### Health check

```
GET /health
```

Returns server status and a list of available endpoints.

---

### Books list

```
GET /api/books
```

Returns a paginated list of 1000 books.

**Query parameters**

| Parameter | Default | Description |
|---|---|---|
| `page` | `1` | Page number |
| `page_size` | `20` | Items per page (max 100) |
| `genre` | — | Filter by genre (exact match, case-insensitive) |
| `author` | — | Filter by author name (partial match, case-insensitive) |

**Response**

```json
{
  "data": [
    {
      "id": 1,
      "title": "Implemented next-generation methodology",
      "author": "John Smith",
      "isbn": "978-0-13-468599-1",
      "genre": "Fiction",
      "year": 2019,
      "publisher": "Acme Corp",
      "language": "English",
      "pages": 342,
      "rating": 4.2,
      "in_stock": true,
      "price": 14.99,
      "description": "...",
      "created_at": "2023-06-15"
    }
  ],
  "pagination": {
    "page": 1,
    "page_size": 20,
    "total_items": 1000,
    "total_pages": 50,
    "has_next": true,
    "has_prev": false,
    "next_page": 2,
    "prev_page": null
  }
}
```

---

### Book detail

```
GET /api/books/<id>
```

Returns a single book by ID. Returns `404` if not found.

---

### Status code simulation

```
GET /api/books/status/<code>
```

Returns the given HTTP status code. Use these endpoints to test how your n8n workflow handles specific error responses without needing to break the real API.

| URL | Status |
|---|---|
| `/api/books/status/200` | `200 OK` with paginated book data (supports `page`/`page_size` params) |
| `/api/books/status/401` | `401 Unauthorized` |
| `/api/books/status/403` | `403 Forbidden` |
| `/api/books/status/404` | `404 Not Found` |
| `/api/books/status/500` | `500 Internal Server Error` |

All status simulation endpoints are open — no authentication required.

## n8n HTTP node examples

**List books (page 1)**
- Method: `GET`
- URL: `http://localhost:5001/api/books?page=1&page_size=20`

**Paginate through all books**
- Use a loop with `{{ $json.pagination.next_page }}` to advance pages until `has_next` is `false`.

**Test 401 handling**
- Method: `GET`
- URL: `http://localhost:5001/api/books/status/401`

**Test 500 handling**
- Method: `GET`
- URL: `http://localhost:5001/api/books/status/500`

## Available genres

`Fiction`, `Non-Fiction`, `Science Fiction`, `Fantasy`, `Mystery`, `Thriller`, `Romance`, `Horror`, `Biography`, `History`, `Self-Help`, `Science`, `Philosophy`, `Poetry`, `Travel`
