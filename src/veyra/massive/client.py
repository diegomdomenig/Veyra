"""Thin, thread-safe client for the Massive.com REST API.

- Auth via ``Authorization: Bearer`` header (so ``next_url`` cursors work without re-adding a key).
- Retries with exponential backoff + jitter on 429, 5xx and network errors.
- ``paginate`` follows ``next_url`` until exhausted.
"""

from __future__ import annotations

import contextlib
import logging
import random
import time
from collections.abc import Iterator
from typing import Any

import httpx

from veyra import config

log = logging.getLogger(__name__)

RETRY_STATUS = {429, 500, 502, 503, 504}


class MassiveError(RuntimeError):
    def __init__(self, status: int, url: str, body: str):
        super().__init__(f"HTTP {status} for {url}: {body[:300]}")
        self.status = status
        self.url = url
        self.body = body


class NotFound(MassiveError):
    pass


class MassiveClient:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = config.MASSIVE_BASE_URL,
        timeout: float = 60.0,
        max_retries: int = 6,
        max_connections: int = 32,
        transport: httpx.BaseTransport | None = None,
    ):
        key = api_key or config.api_key()
        self.max_retries = max_retries
        self._http = httpx.Client(
            base_url=base_url,
            headers={"Authorization": f"Bearer {key}", "Accept-Encoding": "gzip"},
            timeout=timeout,
            limits=httpx.Limits(
                max_connections=max_connections, max_keepalive_connections=max_connections
            ),
            transport=transport,
        )
        # Never let the key leak into error messages.
        self._key = key

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> MassiveClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _redact(self, s: str) -> str:
        return s.replace(self._key, "<KEY>") if self._key else s

    def get(self, path_or_url: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """GET a JSON document. ``path_or_url`` may be a path or an absolute ``next_url``."""
        params = {k: v for k, v in (params or {}).items() if v is not None}
        attempt = 0
        while True:
            try:
                resp = self._http.get(path_or_url, params=params or None)
            except (httpx.TransportError, httpx.TimeoutException) as e:
                if attempt >= self.max_retries:
                    raise
                self._sleep(attempt, f"network error {type(e).__name__}", path_or_url)
                attempt += 1
                continue

            if resp.status_code == 200:
                return resp.json()
            url = self._redact(str(resp.request.url))
            body = self._redact(resp.text)
            if resp.status_code == 404:
                raise NotFound(404, url, body)
            if resp.status_code in RETRY_STATUS and attempt < self.max_retries:
                retry_after = resp.headers.get("Retry-After")
                self._sleep(attempt, f"HTTP {resp.status_code}", url, retry_after)
                attempt += 1
                continue
            raise MassiveError(resp.status_code, url, body)

    def paginate(
        self, path: str, params: dict[str, Any] | None = None, max_pages: int | None = None
    ) -> Iterator[list[dict[str, Any]]]:
        """Yield the ``results`` list of each page, following ``next_url``."""
        doc = self.get(path, params)
        pages = 0
        while True:
            results = doc.get("results") or []
            if isinstance(results, dict):
                results = [results]
            yield results
            pages += 1
            next_url = doc.get("next_url")
            if not next_url or (max_pages is not None and pages >= max_pages):
                return
            doc = self.get(next_url)

    def fetch_all(self, path: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        for page in self.paginate(path, params):
            rows.extend(page)
        return rows

    @staticmethod
    def _sleep(attempt: int, why: str, url: str, retry_after: str | None = None) -> None:
        delay = min(60.0, 2.0**attempt) * (0.5 + random.random())
        if retry_after:
            with contextlib.suppress(ValueError):
                delay = max(delay, float(retry_after))
        log.warning("retrying in %.1fs (%s): %s", delay, why, url)
        time.sleep(delay)
