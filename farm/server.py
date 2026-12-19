"""Loopback-only HTTP transport for the local game."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from . import api

STATIC = Path(__file__).resolve().parent.parent / "static"
ASSETS = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"),
          "/farm.js": ("farm.js", "text/javascript"), "/factory-ui.js": ("factory-ui.js", "text/javascript"), "/style.css": ("style.css", "text/css"),
          "/cultivation-ui.js": ("cultivation-ui.js", "text/javascript"), "/challenges-ui.js": ("challenges-ui.js", "text/javascript"), "/recycling-ui.js": ("recycling-ui.js", "text/javascript"), "/favicon.svg": ("favicon.svg", "image/svg+xml")}
ASSETS.update({f'/{name}.js': (f'{name}.js', 'text/javascript') for name in ('layout-rules', 'layout-ui', 'conveyor-rules', 'conveyor-ui', 'transport')})


class GameHandler(BaseHTTPRequestHandler):
    server_version = "Sprout/1.0"

    def setup(self):
        super().setup()
        self.connection.settimeout(10)

    def trusted_request(self):
        port = self.server.server_port
        allowed = {f"127.0.0.1:{port}", f"localhost:{port}"}
        host = self.headers.get("Host", "")
        origin = self.headers.get("Origin")
        if host not in allowed or (origin is not None and origin != f"http://{host}"):
            self.respond(403, {"error": "Use this game from its local browser address."})
            return False
        return True

    def respond(self, status, data, content_type="application/json"):
        body = json.dumps(data, allow_nan=False).encode() if content_type == "application/json" else data
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self.trusted_request():
            return
        path = urlsplit(self.path).path
        if path == "/api/bootstrap":
            return self.respond(200, api.bootstrap())
        if path in ASSETS:
            filename, mime = ASSETS[path]
            return self.respond(200, (STATIC / filename).read_bytes(), mime)
        self.respond(404, {"error": "Not found."})

    def do_POST(self):
        if not self.trusted_request():
            return
        if self.headers.get_content_type() != "application/json":
            return self.respond(415, {"error": "Expected application/json."})
        path = urlsplit(self.path).path
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError as exc:
            return self.respond(400, {"error": str(exc)[:300]})
        size_error = api.body_size_error(path, length)
        if size_error:
            return self.respond(413, size_error)
        self.respond(*api.post(path, self.rfile.read(length)))


def create_server(port=8000):
    return ThreadingHTTPServer(("127.0.0.1", port), GameHandler)
