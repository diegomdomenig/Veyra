"""The holdout seal: one guard for every date research reads.

In-sample research uses 2012 to the end of 2023 (``"is"``, ``panel.IS_START`` to
``panel.IS_END``). The holdout, from ``panel.HOLDOUT_START`` (2024), is sealed: nothing dated
on or after ``HARD_STOP`` may be read or computed, by any window. With ``VEYRA_HOLDOUT=open``
(its own data root, ``config.HOLDOUT_OPEN``) ``HARD_STOP`` moves past the holdout end and the
window ``"ho"`` exists for logged strategy test runs. (The 2020-2021 pseudo-holdout ``"ph"`` of
the top-1000 work is retired: it is in-sample now; git tag u1000-final keeps its runner.)

- ``window(name)`` / ``years(name)``: the window's bounds (the same dict as
  ``panel.WINDOWS``);
- ``guard(x)``: ``PermissionError`` if a date, year, array, series or frame reaches
  ``HARD_STOP``;
- ``clip(x, name)``: a date range or a (lazy) frame cut to the window;
- ``require(name, allow)``: any window other than ``"is"`` needs an explicit ``allow=True``;
- ``root()`` / ``path(...)`` / ``cache_root(base, name)``: out-of-sample artefacts of the
  intraday modules live under ``data/research/intraday/ph/`` and never mix with in-sample
  caches;
- ``commit()``: the code version of a logged run.
"""

from __future__ import annotations

import contextlib
import hashlib
import subprocess
from collections.abc import Mapping
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P

IS_START = P.IS_START  # 2012-01-03, first in-sample session
IS_END = P.IS_END  # 2023-12-31
PH_START = P.PH_START  # retired pseudo-holdout bounds, still named by intraday modules
PH_END = P.PH_END
# Nothing on or after HARD_STOP is ever read: 2024-01-01, or after the holdout end when the
# holdout is open (config.HOLDOUT_OPEN, its own data root).
HARD_STOP = date(P.DEV_END.year + 1, 1, 1)
NY = ZoneInfo("America/New_York")

assert P.SEALED_END < P.HOLDOUT_START and (config.HOLDOUT_OPEN or HARD_STOP <= P.HOLDOUT_START)


# --------------------------------------------------------------------------- windows


def window(name: str) -> tuple[date, date]:
    """(first, last) date of the window ``"is"`` (or ``"ho"`` when the holdout is open).
    Raises for anything else, or for a window that reaches ``HARD_STOP``."""
    if name not in P.WINDOWS:
        raise ValueError(f"window must be one of {list(P.WINDOWS)}, not {name!r}")
    a, z = P.WINDOWS[name]
    guard(z, f"window {name!r}")
    return a, z


def years(name: str) -> list[int]:
    """Calendar years of the window (replaces ``range(2012, 2020)``-style constants)."""
    a, z = window(name)
    return list(range(a.year, z.year + 1))


def require(name: str, allow: bool = False) -> tuple[date, date]:
    """Validate the window; anything but ``"is"`` needs ``allow=True``. Returns its
    bounds."""
    bounds = window(name)
    if name != "is" and allow is not True:
        raise PermissionError(f"window {name!r} is opened only for logged test runs (allow=True)")
    return bounds


# --------------------------------------------------------------------------- guard


def _stop(what: str, got) -> PermissionError:
    return PermissionError(
        f"{what or 'value'} reaches {got}: data on or after {HARD_STOP} is sealed"
    )


def as_date(x) -> date:
    """A date from a date, datetime (tz-aware: its New York date), ``np.datetime64`` or ISO
    string."""
    if isinstance(x, datetime):
        return (x.astimezone(NY) if x.tzinfo else x).date()
    if isinstance(x, date):
        return x
    if isinstance(x, np.datetime64):
        return x.astype("datetime64[D]").astype(object)
    if isinstance(x, str):
        return date.fromisoformat(x[:10])
    raise TypeError(f"not a date: {x!r}")


def _series_max_date(s: pl.Series) -> date | int | None:
    if s.dtype == pl.Date:
        return s.max()
    if isinstance(s.dtype, pl.Datetime):
        if s.dtype.time_zone:
            s = s.dt.convert_time_zone(NY.key)
        return s.dt.date().max()
    if s.dtype.is_integer():
        return s.max()  # years
    raise TypeError(f"cannot guard a series of {s.dtype}")


def guard(x, what: str = ""):
    """Return ``x`` unchanged if nothing in it is on or after ``HARD_STOP``; else raise
    ``PermissionError``. Accepts a date, datetime (tz-aware ones are judged by their New
    York date), ``np.datetime64``, ISO string, year (int), numpy array (datetime64 or
    integer years), ``pl.Series`` (date, datetime or integer years), ``pl.DataFrame`` (every
    date and datetime column), or a list/tuple of those. ``None`` passes."""
    if x is None:
        return x
    if isinstance(x, bool):
        raise TypeError("guard() got a bool")
    if isinstance(x, (int, np.integer)):
        if int(x) >= HARD_STOP.year:
            raise _stop(what or "year", int(x))
        return x
    if isinstance(x, (date, np.datetime64, str)):
        d = as_date(x)
        if d >= HARD_STOP:
            raise _stop(what or "date", d)
        return x
    if isinstance(x, np.ndarray):
        if x.size == 0:
            return x
        if np.issubdtype(x.dtype, np.datetime64):
            m = np.max(x.astype("datetime64[D]"))
            if not np.isnat(m) and m >= np.datetime64(HARD_STOP, "D"):
                raise _stop(what or "array", m)
            return x
        if np.issubdtype(x.dtype, np.integer):
            if int(x.max()) >= HARD_STOP.year:
                raise _stop(what or "years", int(x.max()))
            return x
        raise TypeError(f"cannot guard an array of {x.dtype}")
    if isinstance(x, pl.Series):
        m = _series_max_date(x)
        if m is not None:
            guard(m, what or x.name)
        return x
    if isinstance(x, pl.DataFrame):
        for c, dt in x.schema.items():
            if dt == pl.Date or isinstance(dt, pl.Datetime):
                guard(x[c], what or c)
        return x
    if isinstance(x, (list, tuple)):
        for v in x:
            guard(v, what)
        return x
    raise TypeError(f"cannot guard {type(x).__name__}")


# --------------------------------------------------------------------------- clip


def _date_expr(col: str, dtype) -> pl.Expr:
    if dtype == pl.Date:
        return pl.col(col)
    if isinstance(dtype, pl.Datetime):
        e = pl.col(col)
        if dtype.time_zone:
            e = e.dt.convert_time_zone(NY.key)
        return e.dt.date()
    raise TypeError(f"column {col!r} is {dtype}, not a date or datetime")


def clip(x, name: str = "is", col: str = "date", start: date | None = None):
    """``x`` restricted to the window ``name``, from ``start`` (default: the window's first
    date; pass an earlier one for look-back history) to the window's last date.

    - a ``(first, last)`` range: the overlap with the window. Asking for anything on or
      after ``HARD_STOP`` raises instead of being silently cut.
    - a ``pl.DataFrame`` / ``pl.LazyFrame``: rows whose ``col`` (date, or datetime judged by
      its New York date) is in range; a lazy frame stays lazy, so the filter is pushed into
      the scan and later rows are never read.
    """
    a, z = window(name)
    lo = a if start is None else as_date(start)
    if isinstance(x, (pl.DataFrame, pl.LazyFrame)):
        schema = x.collect_schema() if isinstance(x, pl.LazyFrame) else x.schema
        e = _date_expr(col, schema[col])
        return x.filter(e.is_between(lo, z))
    if isinstance(x, tuple) and len(x) == 2:
        d0, d1 = (as_date(v) for v in x)
        guard(d1, "range end")
        return max(d0, lo), min(d1, z)
    raise TypeError(f"cannot clip {type(x).__name__}")


# --------------------------------------------------------------------------- paths


def root() -> Path:
    """Root of every out-of-sample intraday artefact: ``data/research/intraday/ph``."""
    return config.DATA_DIR / "research" / "intraday" / "ph"


def path(*parts: str | Path, mkdir: bool = False) -> Path:
    """A path under ``root()`` (``path("auction", "v2")``); ``mkdir`` creates its parent."""
    out = root().joinpath(*map(str, parts))
    if mkdir:
        out.parent.mkdir(parents=True, exist_ok=True)
    return out


def cache_root(base: Path, name: str) -> Path:
    """The cache directory to use for the window: ``"is"`` -> ``base`` unchanged; any other
    -> ``<root()>/<base relative to data/research>`` (``base.name`` if it is elsewhere)."""
    window(name)
    if name == "is":
        return base
    research = config.DATA_DIR / "research"
    try:
        rel = Path(base).resolve().relative_to(research.resolve())
    except ValueError:
        rel = Path(Path(base).name)
    if rel.parts[:2] == ("intraday", "ph"):
        return Path(base)
    if rel.parts[:1] == ("intraday",):
        rel = Path(*rel.parts[1:])
    return root() / rel


def tag(params: Mapping | None, name: str) -> dict:
    """``params`` with the window added, for run logs."""
    window(name)
    return {**(params or {}), "window": name}


# --------------------------------------------------------------------------- runs


def commit() -> str:
    """Short hash of HEAD, with ``+dirty:<hash>`` when files under ``src`` differ from HEAD
    or are untracked; the hash covers the diff and the untracked files' contents, so the
    exact code of a run can be identified."""

    def git(*args: str) -> str:
        try:
            return subprocess.run(
                ["git", *args], capture_output=True, text=True, cwd=config.PROJECT_ROOT,
                timeout=20, encoding="utf-8", errors="replace",
            ).stdout  # fmt: skip
        except Exception:
            return ""

    head = git("rev-parse", "--short", "HEAD").strip() or "unknown"
    diff = git("diff", "HEAD", "--", "src")
    untracked = git("ls-files", "--others", "--exclude-standard", "--", "src")
    if diff or untracked:
        # untracked files count by name and content, so different versions hash apart
        h = hashlib.sha1(diff.encode())
        for name in sorted(untracked.split()):
            h.update(name.encode())
            with contextlib.suppress(OSError):
                h.update((config.PROJECT_ROOT / name).read_bytes())
        h = h.hexdigest()[:8]
        return f"{head}+dirty:{h}"
    return head
