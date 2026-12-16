"""A small local web server for the research dashboard (``veyra dashboard``).

Binds to 127.0.0.1 only. ``GET /`` serves the page, ``GET /api/snapshot`` the last snapshot
(built on first use), ``GET /api/alpha-map`` the alpha map (also built on first use), and
``POST /api/refresh`` rebuilds both from what is on disk.
"""

from __future__ import annotations

import json
import logging
import threading
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from veyra.dashboard import alpha_map, build

log = logging.getLogger(__name__)

STATIC = Path(__file__).parent / "static"
TYPES = {
    ".html": "text/html",
    ".css": "text/css",
    ".js": "text/javascript",
    ".svg": "image/svg+xml",
}
_lock = threading.Lock()  # one rebuild at a time


class Handler(BaseHTTPRequestHandler):
    def _send(self, body: bytes, ctype: str, status: int = HTTPStatus.OK) -> None:
        self.send_response(status)
        self.send_header("Content-Type", f"{ctype}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, status: int = HTTPStatus.OK) -> None:
        self._send(json.dumps(obj, separators=(",", ":")).encode(), "application/json", status)

    def do_GET(self) -> None:  # noqa: N802 - http.server API
        path = self.path.split("?", 1)[0]
        if path == "/api/snapshot":
            with _lock:
                self._json(build.load())
            return
        if path == "/api/alpha-map":
            with _lock:
                self._json(alpha_map.load())
            return
        name = "index.html" if path in ("/", "") else path.lstrip("/")
        f = (STATIC / name).resolve()
        if STATIC.resolve() not in f.parents or not f.is_file() or f.suffix not in TYPES:
            self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)
            return
        self._send(f.read_bytes(), TYPES[f.suffix])

    def do_POST(self) -> None:  # noqa: N802 - http.server API
        if self.path != "/api/refresh":
            self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)
            return
        try:
            with _lock:
                snap = build.build()
                alpha_map.build()
        except Exception as e:  # noqa: BLE001 - report the failure to the page
            log.exception("dashboard refresh failed")
            self._json({"error": repr(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)
            return
        self._json(snap)

    def log_message(self, fmt: str, *args) -> None:
        log.debug("dashboard: " + fmt, *args)


def serve(port: int = 8765, open_browser: bool = True) -> None:
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = f"http://127.0.0.1:{port}/"
    print(f"Veyra dashboard at {url}  (Ctrl+C to stop)")
    if open_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
