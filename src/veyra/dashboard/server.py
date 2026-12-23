"""A small local web server for the research dashboard (``veyra dashboard``).

Binds to 127.0.0.1 only. ``GET /`` serves the page, ``GET /api/snapshot`` the last snapshot
(built on first use), ``GET /api/alpha-map`` the alpha map (also built on first use), and
``POST /api/refresh`` rebuilds both from what is on disk.

Round 2 (``veyra.dashboard.r2``): ``GET /api/r2/snapshot`` (built on first use),
``GET /api/r2/pnl?name=<alpha>`` (one alpha's weekly cumulative P&L and its most and least
correlated alphas), ``GET /api/r2/report?id=<thesis>`` (the thesis report, as text) and
``POST /api/r2/refresh``.

Strategy 1 (``veyra.dashboard.s1``): ``GET /api/s1/snapshot`` (the frozen strategies' daily
performance and trade profile, rebuilt when its files change).

Intraday strategy (``veyra.dashboard.ib``): ``GET /api/ib/snapshot`` (its trades in one book, likewise).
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

from veyra.dashboard import alpha_map, build, ib, r2, s1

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
        url = urlsplit(self.path)
        path, query = url.path, parse_qs(url.query)
        if path.startswith("/api/r2/"):
            self._r2(path, query)
            return
        if path in ("/api/s1/snapshot", "/api/ib/snapshot"):
            try:
                with _lock:
                    self._json((s1 if "/s1/" in path else ib).load())
            except Exception as e:  # noqa: BLE001 - report the failure to the page
                log.exception("dashboard %s request failed", path)
                self._json({"error": repr(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)
            return
        if path in ("/api/snapshot", "/api/alpha-map"):
            try:
                with _lock:
                    self._json((build if path == "/api/snapshot" else alpha_map).load())
            except Exception as e:  # noqa: BLE001 - report the failure to the page
                log.exception("dashboard %s request failed", path)
                self._json({"error": repr(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)
            return
        name = "index.html" if path in ("/", "") else path.lstrip("/")
        f = (STATIC / name).resolve()
        if STATIC.resolve() not in f.parents or not f.is_file() or f.suffix not in TYPES:
            self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)
            return
        self._send(f.read_bytes(), TYPES[f.suffix])

    def _r2(self, path: str, query: dict) -> None:
        arg = (query.get("name") or query.get("id") or [""])[0]
        try:
            if path == "/api/r2/snapshot":
                with _lock:
                    body = r2.raw_snapshot()
                self._send(body, "application/json")
                return
            if path == "/api/r2/pnl":
                with _lock:
                    out = r2.pnl_payload(arg)
                if out is None:
                    self._json({"error": f"unknown alpha {arg[:80]!r}"}, HTTPStatus.NOT_FOUND)
                else:
                    self._json(out)
                return
            if path == "/api/r2/report":
                with _lock:
                    text = r2.report_text(arg)
                if text is None:
                    self._send(b"no report", "text/plain", HTTPStatus.NOT_FOUND)
                else:
                    self._send(text.encode("utf-8"), "text/plain")
                return
        except Exception as e:  # noqa: BLE001 - report the failure to the page
            log.exception("dashboard r2 request failed")
            self._json({"error": repr(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)
            return
        self._send(b"not found", "text/plain", HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:  # noqa: N802 - http.server API
        if self.path == "/api/r2/refresh":
            try:
                with _lock:
                    r2.build()
                    body = r2.raw_snapshot()
            except Exception as e:  # noqa: BLE001 - report the failure to the page
                log.exception("dashboard r2 refresh failed")
                self._json({"error": repr(e)}, HTTPStatus.INTERNAL_SERVER_ERROR)
                return
            self._send(body, "application/json")
            return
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
