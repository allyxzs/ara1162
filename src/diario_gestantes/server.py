"""Local HTTP server (127.0.0.1 only) with a pure, testable router."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analyze, demo
from .web import PAGE

PORT = 11620


def route(method, path, body=b""):
    route_path = path.split("?")[0]
    if method == "GET" and route_path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode()
    if method == "GET" and route_path == "/api/health":
        return 200, "application/json", json.dumps(
            {"ok": True, "agente": "ara1162", "porta": PORT}).encode()
    if method == "GET" and route_path == "/api/demo":
        return 200, "application/json", json.dumps(demo()).encode()
    if method == "POST" and route_path == "/api/analyze":
        try:
            parsed = json.loads(body or b"{}")
            entries = parsed.get("entries") if isinstance(parsed, dict) else parsed
            return 200, "application/json", json.dumps(analyze(entries)).encode()
        except (ValueError, TypeError) as exc:
            return 400, "application/json", json.dumps({"error": str(exc)}).encode()
    return 404, "application/json", b'{"error":"not found"}'


def serve():
    class Handler(BaseHTTPRequestHandler):
        def _handle(self, method):
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length) if length else b""
            status, ctype, out = route(method, self.path, body)
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(out)))
            self.end_headers()
            self.wfile.write(out)

        def do_GET(self):
            self._handle("GET")

        def do_POST(self):
            self._handle("POST")

        def log_message(self, *args):
            pass

    print(f"ARA 1162 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
