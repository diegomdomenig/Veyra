"""A small local web server for the research dashboard (``veyra dashboard``).

Binds to 127.0.0.1 only. ``GET /`` serves the page and

- ``GET /api/snapshot``: the Data tab (``veyra.dashboard.build``), built on first use; ``POST /api/refresh`` measures it again from what is on disk;
- ``GET /api/daily``: the list of daily alphas (``veyra.dashboard.daily``); ``GET /api/daily/alpha?id=<test>``: one page;
- ``GET /api/intraday``: the lists of alphas and strategies (``veyra.dashboard.intraday``);
- ``GET /api/intraday/alpha?name=<alpha>`` and ``GET /api/intraday/strategy?key=<strategy>``: one page each.

The daily and intraday payloads follow their files: a request after a file has changed reads it again.
"""

from __future__ import annotations

import json
import logging
import threading
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from veyra.dashboard import build, daily, intraday

log = logging.getLogger(__name__)

STATIC = Path(__file__).parent / "static"
TYPES = {
    ".html": "text/html",
    ".css": "text/css",
    ".js": "text/javascript",
    ".svg": "image/svg+xml",
}
_data, _pages = threading.Lock(), threading.Lock()  # one rebuild at a time for the Data tab, one for the alphas' pages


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

    def _answer(self, make, lock: threading.Lock) -> None:
        """What ``make`` returns, as JSON; nothing is a 404, a failure is told to the page."""
        try:
            with lock:
                out = make()
        except (KeyboardInterrupt, SystemExit):
            raise
        except BaseException as e:  # noqa: BLE001 - told to the page; polars' panics (a file cut short) are no ``Exception``
            log.exception("dashboard request %s failed", self.path)
            self._json({"error": str(e) or repr(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)
            return
        if out is None:
            self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)
        else:
            self._json(out)

    def do_GET(self) -> None:  # noqa: N802 - http.server API
        url = urlsplit(self.path)
        path, query = url.path, parse_qs(url.query)
        api = {
            "/api/snapshot": build.load,
            "/api/daily": daily.overview,
            "/api/daily/alpha": lambda: daily.alpha_page(query.get("id", [""])[0]),
            "/api/intraday": intraday.overview,
            "/api/intraday/alpha": lambda: intraday.alpha_page(query.get("name", [""])[0]),
            "/api/intraday/strategy": lambda: intraday.strategy_page(query.get("key", [""])[0]),
        }
        if path in api:
            self._answer(api[path], _data if path == "/api/snapshot" else _pages)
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
        self._answer(build.build, _data)

    def log_message(self, fmt: str, *args) -> None:
        log.debug("dashboard: " + fmt, *args)


def serve(port: int = 8765, open_browser: bool = True) -> None:
    httpd = type("Server", (ThreadingHTTPServer,), {"request_queue_size": 64})(("127.0.0.1", port), Handler)  # 5 refuses a page's files at times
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
