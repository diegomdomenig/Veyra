"""Minimal EDGAR HTTP client.

SEC's fair-access policy: identify yourself with a User-Agent holding a contact email
(``config.sec_user_agent``) and stay under 10 requests a second across all threads. The
client enforces ``MAX_RPS`` with a shared token gate and retries 429 and 5xx answers with
backoff. 404 means EDGAR has no such document (for company facts: no XBRL filings).
"""

from __future__ import annotations

import logging
import random
import threading
import time
import zipfile
from collections.abc import Callable
from pathlib import Path
from typing import BinaryIO, TypeVar

import httpx

from veyra import config
from veyra.ingest.storage import _replace

log = logging.getLogger(__name__)

DATA_URL = "https://data.sec.gov"
MAX_RPS = 8.0
RETRY_STATUS = {429, 500, 502, 503, 504}
T = TypeVar("T")


class SecError(RuntimeError):
    def __init__(self, status: int, url: str):
        super().__init__(f"HTTP {status} for {url}")
        self.status = status


class NotFound(SecError):
    pass


class SecClient:
    def __init__(
        self,
        user_agent: str | None = None,
        max_rps: float = MAX_RPS,
        timeout: float = 60.0,
        max_retries: int = 6,
        transport: httpx.BaseTransport | None = None,
    ):
        self._http = httpx.Client(
            headers={
                "User-Agent": user_agent or config.sec_user_agent(),
                "Accept-Encoding": "gzip, deflate",
            },
            timeout=timeout,
            limits=httpx.Limits(max_connections=16, max_keepalive_connections=16),
            transport=transport,
            follow_redirects=True,
        )
        self.max_retries = max_retries
        self._interval = 1.0 / max_rps
        self._lock = threading.Lock()
        self._next = 0.0

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> SecClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _gate(self) -> None:
        with self._lock:
            now = time.monotonic()
            wait = self._next - now
            self._next = max(now, self._next) + self._interval
        if wait > 0:
            time.sleep(wait)

    def _request(self, method: str, url: str, read: Callable[[httpx.Response], T]) -> T:
        """``read`` of the open 200 answer to ``method`` on ``url``, through the rate gate,
        retrying transport errors (also while reading), a corrupt zip, 429 and 5xx with
        backoff; ``NotFound`` on 404, ``SecError`` otherwise."""
        attempt = 0
        while True:
            self._gate()
            try:
                with self._http.stream(method, url) as resp:
                    status = resp.status_code
                    if status == 200:
                        return read(resp)
            except (httpx.TransportError, zipfile.BadZipFile) as e:  # timeouts included
                if attempt >= self.max_retries:
                    raise
                why = type(e).__name__
            else:
                if status == 404:
                    raise NotFound(404, url)
                if status not in RETRY_STATUS or attempt >= self.max_retries:
                    raise SecError(status, url)
                why = f"HTTP {status}"
            self._sleep(attempt, why, url)
            attempt += 1

    def get_bytes(self, url: str, max_bytes: int | None = None) -> bytes:
        """The document, or its first ``max_bytes``: the download is then cut there (EDGAR
        ignores HTTP Range on the archives and would send the whole submission)."""

        def read(resp: httpx.Response) -> bytes:
            if max_bytes is None:
                return resp.read()
            buf = bytearray()
            for chunk in resp.iter_bytes():
                buf += chunk
                if len(buf) >= max_bytes:
                    break
            return bytes(buf[:max_bytes])

        return self._request("GET", url, read)

    def stream_zip(self, url: str, path: Path) -> int:
        """Save a zip as ``path`` without holding it in memory (some have 0.9 GB): written to
        a temporary file, every member's CRC checked, then renamed. Returns its size."""
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".part")

        def read(resp: httpx.Response) -> None:
            with open(tmp, "wb") as fh:
                for chunk in resp.iter_bytes(1 << 20):
                    fh.write(chunk)
            check_zip(tmp, url)  # a bad file under ``path`` would never be fetched again

        try:
            self._request("GET", url, read)
            _replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)
        return path.stat().st_size

    def head(self, url: str) -> httpx.Headers:
        """The response headers of a HEAD request (same gate and retries as ``get_bytes``)."""
        return self._request("HEAD", url, lambda resp: resp.headers)

    @staticmethod
    def _sleep(attempt: int, why: str, url: str) -> None:
        delay = min(60.0, 2.0 ** (attempt + 1)) * (0.5 + random.random())
        log.warning("retrying in %.1fs (%s): %s", delay, why, url)
        time.sleep(delay)


def check_zip(file: Path | BinaryIO, what: str) -> None:
    """Raise ``zipfile.BadZipFile`` when a downloaded zip is cut short or a member fails its
    CRC (``ZipFile.testzip`` only returns the bad member's name)."""
    with zipfile.ZipFile(file) as z:
        bad = z.testzip()
    if bad is not None:
        raise zipfile.BadZipFile(f"CRC error in {what}: {bad}")


def companyfacts_url(cik: str | int) -> str:
    return f"{DATA_URL}/api/xbrl/companyfacts/CIK{int(cik):010d}.json"
