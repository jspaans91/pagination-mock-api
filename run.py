from app import create_app
from config import Config

app = create_app()

if __name__ == "__main__":
    print(f"\n  n8n API Mock Server")
    print(f"  -------------------")
    print(f"  URL:   http://{Config.HOST}:{Config.PORT}")
    print(f"  Docs:  GET http://localhost:{Config.PORT}/health\n")
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
