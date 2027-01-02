"""The log of confirmation-window views (decision 9).

Agents explore on ``ex`` (2012-2021) and look at 2022-2023 (``cf``) only for a few logged
checks. Any result that covers a 2022 or 2023 session is such a view, whatever window
produced it: a ``cf`` evaluation, but also an ``is`` (2012-2023) evaluation, whose ``by_year``
shows 2022 and 2023, a relations screen, an intraday run, or the library report of ``is``. Each appends one record to ``PATH``
(``registry/cf_views.jsonl`` under the universe's research directory): one JSON object per
line, append-only, never rewritten. ``load()`` reads it back; ``summary_cf.parquet`` stays the
record of the ``cf`` evaluations themselves.

A record: ``created`` (UTC), ``source`` (``evaluate``, ``relations.screen``,
``intraday.r3``, ``intraday.log_run``, ``library.report``, ``trades.retail_check``), ``name`` (alpha,
configuration or report),
``window``, ``start`` and ``end`` of the result, ``cf_years`` (the 2022-2023 years it covers),
``git``, ``pid``, ``cmd`` (the command line), and any extra fields of the caller.
"""

from __future__ import annotations

import functools
import json
import logging
import os
import subprocess
import sys
from datetime import UTC, date, datetime

import polars as pl

from veyra import config
from veyra.research import panel as P

log = logging.getLogger(__name__)

PATH = P.research_dir() / "registry" / "cf_views.jsonl"
CF_FIRST = P.CF_START  # 2022-01-03
CF_LAST = P.IS_END  # 2023-12-31


def _as_date(x) -> date | None:
    if x is None:
        return None
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    if hasattr(x, "astype"):  # np.datetime64
        return x.astype("datetime64[D]").astype(object)
    return date.fromisoformat(str(x)[:10])


def cf_years(start, end) -> list[int]:
    """Calendar years of the confirmation window (2022, 2023) that ``start``..``end`` (dates,
    ISO strings or ``np.datetime64``) reaches; empty when it ends before 2022 or starts after
    2023."""
    a, z = _as_date(start), _as_date(end)
    lo, hi = max(a, CF_FIRST), min(z, CF_LAST)
    return list(range(lo.year, hi.year + 1)) if lo <= hi else []


def window_cf_years(window: str) -> list[int]:
    """``cf_years`` of a named window (``panel.WINDOWS``); empty for an unknown window."""
    if window not in P.WINDOWS:
        return []
    return cf_years(*P.WINDOWS[window])


@functools.cache
def _git() -> str:
    try:
        return subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
            cwd=config.PROJECT_ROOT, timeout=5,
        ).stdout.strip()  # fmt: skip
    except Exception:  # noqa: BLE001 - the log must not fail for want of git
        return ""


# Off in the alpha lab, whose window is 2012-2023 and whose own database records every test
recording = True


def log_view(source: str, name: str, window: str, start=None, end=None, **extra) -> bool:
    """Append a view record when the result covers 2022-2023 (``start``..``end``, default the
    bounds of ``window``); return whether one was written. Safe from several processes at
    once (its own lock file, so it can be called while the registry lock is held)."""
    if start is None or end is None:
        years = window_cf_years(window)
        if window in P.WINDOWS:
            start, end = P.WINDOWS[window]
    else:
        years = cf_years(start, end)
    if not years or not recording:
        return False
    rec = {
        "created": datetime.now(UTC).isoformat(timespec="seconds"),
        "source": source,
        "name": name,
        "window": window,
        "start": str(_as_date(start)) if start is not None else None,
        "end": str(_as_date(end)) if end is not None else None,
        "cf_years": years,
        "git": _git(),
        "pid": os.getpid(),
        "cmd": " ".join(sys.argv)[:300],
        **extra,
    }
    line = json.dumps(rec, default=str)
    from veyra.research import slots

    PATH.parent.mkdir(parents=True, exist_ok=True)
    with slots.registry_lock(name="views"), open(PATH, "a+b") as fh:
        # a writer killed mid-line leaves no newline: start on a fresh line
        if fh.seek(0, os.SEEK_END) > 0:
            fh.seek(-1, os.SEEK_END)
            if fh.read(1) != b"\n":
                fh.write(b"\n")
        fh.write(line.encode("utf-8") + b"\n")
        fh.flush()
        os.fsync(fh.fileno())
    return True


def load() -> pl.DataFrame:
    """Every view record, oldest first (a line cut short by a killed writer is skipped); an
    empty frame when there is none."""
    if not PATH.exists():
        return pl.DataFrame()
    rows = []
    for raw in PATH.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        try:
            rows.append(json.loads(raw))
        except json.JSONDecodeError:
            log.warning("cf view log: skipped a damaged line")
    return pl.DataFrame(rows, infer_schema_length=None) if rows else pl.DataFrame()
