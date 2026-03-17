from flask import Blueprint, request, jsonify
from app.books import BOOKS
from config import Config

books_bp = Blueprint("books", __name__)


def paginate(items, page, page_size):
    total_items = len(items)
    total_pages = max(1, -(-total_items // page_size))  # ceiling division

    start = (page - 1) * page_size
    end = start + page_size

    return {
        "data": items[start:end],
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total_items": total_items,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1,
            "next_page": page + 1 if page < total_pages else None,
            "prev_page": page - 1 if page > 1 else None,
        },
    }


@books_bp.route("/books", methods=["GET"])
def list_books():
    try:
        page = int(request.args.get("page", Config.DEFAULT_PAGE))
        page_size = int(request.args.get("page_size", Config.DEFAULT_PAGE_SIZE))
    except ValueError:
        return jsonify({"error": "Bad Request", "code": 400, "message": "page and page_size must be integers"}), 400

    if page_size < 1:
        return jsonify({"error": "Bad Request", "code": 400, "message": "page_size must be at least 1"}), 400
    page_size = min(page_size, Config.MAX_PAGE_SIZE)

    genre_filter = request.args.get("genre", "").strip().lower()
    author_filter = request.args.get("author", "").strip().lower()

    books = BOOKS
    if genre_filter:
        books = [b for b in books if b["genre"].lower() == genre_filter]
    if author_filter:
        books = [b for b in books if author_filter in b["author"].lower()]

    total_pages = max(1, -(-len(books) // page_size))
    if page < 1 or page > total_pages:
        return jsonify({
            "error": "Bad Request",
            "code": 400,
            "message": f"page must be between 1 and {total_pages}"
        }), 400

    return jsonify(paginate(books, page, page_size)), 200


@books_bp.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = next((b for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        return jsonify({
            "error": "Not Found",
            "code": 404,
            "message": f"Book with id {book_id} not found."
        }), 404
    return jsonify(book), 200
