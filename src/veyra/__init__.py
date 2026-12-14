"""Veyra: statistical arbitrage research on Massive.com data."""

import contextlib
import sys


def _utf8_stdio() -> None:
    """Windows consoles default to cp1252, which cannot print polars' table borders: switch
    stdout / stderr to UTF-8 (errors replaced) for every CLI, ``python -m veyra...`` and
    script that imports veyra. Streams already in UTF-8 (pytest's capture) are left alone."""
    if sys.platform != "win32":
        return
    for stream in (sys.stdout, sys.stderr):
        enc = (getattr(stream, "encoding", None) or "").lower().replace("-", "")
        if enc != "utf8" and hasattr(stream, "reconfigure"):
            with contextlib.suppress(ValueError, OSError):  # a stream that cannot switch
                stream.reconfigure(encoding="utf-8", errors="replace")


_utf8_stdio()
