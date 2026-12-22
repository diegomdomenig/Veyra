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
from pathlib import Path
from typing import BinaryIO

import httpx

from veyra import config

log = logging.getLogger(__name__)

DATA_URL = "https://data.sec.gov"
MAX_RPS = 8.0
RETRY_STATUS = {429, 500, 502, 503, 504}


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

    def _request(self, method: str, url: str) -> httpx.Response:
        """A 200 answer to ``method`` on ``url``, through the rate gate, retrying transport
        errors, 429 and 5xx with backoff; ``NotFound`` on 404, ``SecError`` otherwise."""
        attempt = 0
        while True:
            self._gate()
            try:
                resp = self._http.request(method, url)
            except httpx.TransportError as e:  # timeouts included
                if attempt >= self.max_retries:
                    raise
                self._sleep(attempt, type(e).__name__, url)
                attempt += 1
                continue
            if resp.status_code == 200:
                return resp
            if resp.status_code == 404:
                raise NotFound(404, url)
            if resp.status_code in RETRY_STATUS and attempt < self.max_retries:
                self._sleep(attempt, f"HTTP {resp.status_code}", url)
                attempt += 1
                continue
            raise SecError(resp.status_code, url)

    def get_bytes(self, url: str) -> bytes:
        return self._request("GET", url).content

    def head(self, url: str) -> httpx.Headers:
        """The response headers of a HEAD request (same gate and retries as ``get_bytes``)."""
        return self._request("HEAD", url).headers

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
