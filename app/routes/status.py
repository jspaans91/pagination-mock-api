from flask import Blueprint, jsonify

status_bp = Blueprint("status", __name__)

SUPPORTED_CODES = [200, 401, 403, 404, 500]


@status_bp.route("/books/status/<int:code>", methods=["GET"])
def simulate_status(code):
    if code not in SUPPORTED_CODES:
        return jsonify({
            "error": "Not Found",
            "code": 404,
            "message": f"Status code {code} is not supported for simulation.",
            "supported_codes": SUPPORTED_CODES,
        }), 404

    if code == 200:
        from app.routes.books import list_books
        return list_books()

    if code == 401:
        return jsonify({
            "error": "Unauthorized",
            "code": 401,
            "message": "Authentication credentials were not provided or are invalid.",
            "hint": "Include header: Authorization: Bearer <your-token>",
        }), 401

    if code == 403:
        return jsonify({
            "error": "Forbidden",
            "code": 403,
            "message": "You do not have permission to access this resource.",
        }), 403

    if code == 404:
        return jsonify({
            "error": "Not Found",
            "code": 404,
            "message": "The requested resource could not be found.",
        }), 404

    if code == 500:
        return jsonify({
            "error": "Internal Server Error",
            "code": 500,
            "message": "An unexpected error occurred on the server.",
        }), 500

    return jsonify({"error": "Not Implemented", "code": 501}), 501
