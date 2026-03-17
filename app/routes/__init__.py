def register_blueprints(app):
    from app.routes.books import books_bp
    from app.routes.status import status_bp

    app.register_blueprint(books_bp, url_prefix="/api")
    app.register_blueprint(status_bp, url_prefix="/api")

    @app.route("/health")
    def health():
        from flask import jsonify
        return jsonify({
            "status": "ok",
            "endpoints": {
                "books": "GET /api/books?page=1&page_size=20",
                "book_detail": "GET /api/books/<id>",
                "simulate_200": "GET /api/books/status/200",
                "simulate_401": "GET /api/books/status/401",
                "simulate_403": "GET /api/books/status/403",
                "simulate_404": "GET /api/books/status/404",
                "simulate_500": "GET /api/books/status/500",
            }
        }), 200
