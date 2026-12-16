"""The pseudo-holdout (PH): one frozen run of pre-selected finalists on 2020-2021.

In-sample research uses 2012-2019 (``"is"``). The owner picks finalists on in-sample
evidence only; each is then run **once** on the pseudo-holdout (``"ph"``, 2020-2021) with
its definition, parameters, cost model and variants frozen. 2022 onwards is sealed: nothing
dated on or after ``HARD_STOP`` may be read or computed, by any window.

Every module that can run on the PH goes through this one guard:

- ``window(name)`` / ``years(name)``: the window's bounds (the same dict as
  ``panel.WINDOWS``);
- ``guard(x)``: ``PermissionError`` if a date, year, array, series or frame reaches
  ``HARD_STOP``;
- ``clip(x, name)``: a date range or a (lazy) frame cut to the window, never past 2021;
- ``require(name, allow_ph)`` / ``require_ph(allow_ph)``: a PH run needs an explicit
  ``allow_ph=True``;
- ``root()`` / ``path(...)`` / ``cache_root(base, name)``: PH artefacts live under
  ``data/research/intraday/ph/`` and never mix with in-sample caches;
- ``check_not_run(name)`` before a PH run and ``log_ph_run(...)`` after it: one line per run
  in ``reports/pseudo_holdout_log.md``; a second PH run of the same name is refused unless
  ``rerun_reason=`` says why (the reason is logged).
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import math
import re
import subprocess
from collections.abc import Iterable, Mapping
from datetime import UTC, date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P

IS_START = P.IS_START  # 2012-01-03, first in-sample session
IS_END = P.IS_END  # 2023-12-31
PH_START = P.PH_START  # 2020-01-02, first PH session (2020-01-01 is a holiday)
PH_END = P.PH_END  # 2021-12-31
SEALED_STOP = date(P.SEALED_END.year + 1, 1, 1)
# Nothing on or after HARD_STOP is ever read: 2024-01-01, or after the holdout end when the
# holdout is open (config.HOLDOUT_OPEN, its own data root).
HARD_STOP = date(P.DEV_END.year + 1, 1, 1) if config.HOLDOUT_OPEN else SEALED_STOP
PH_YEARS = (2020, 2021)
NY = ZoneInfo("America/New_York")

assert P.DEV_END < HARD_STOP and PH_END < HARD_STOP

LOG_TITLE = "# Pseudo-holdout log (2020-2021)"
LOG_COLUMNS = (
    "when (UTC)", "name", "family", "commit", "gross", "net", "2020", "2021",
    "frozen parameters", "variants", "note",
)  # fmt: skip


class AlreadyRun(PermissionError):
    """A second PH run of a name that is already in the log, without ``rerun_reason``."""


# --------------------------------------------------------------------------- windows


def window(name: str) -> tuple[date, date]:
    """(first, last) date of the window ``"is"`` or ``"ph"``. Raises for anything else, or
    for a window that reaches ``HARD_STOP``."""
    if name not in P.WINDOWS:
        raise ValueError(f"window must be one of {list(P.WINDOWS)}, not {name!r}")
    a, z = P.WINDOWS[name]
    guard(z, f"window {name!r}")
    return a, z


def years(name: str) -> list[int]:
    """Calendar years of the window (replaces ``range(2012, 2020)``-style constants)."""
    a, z = window(name)
    return list(range(a.year, z.year + 1))


def require_ph(allow_ph: bool) -> None:
    """A PH run needs an explicit ``allow_ph=True``."""
    if allow_ph is not True:
        raise PermissionError(
            "the pseudo-holdout is opened only for finalists, once (allow_ph=True)"
        )


def require(name: str, allow_ph: bool = False) -> tuple[date, date]:
    """Validate the window; ``"ph"`` needs ``allow_ph=True``. Returns its bounds."""
    bounds = window(name)
    if name in ("ph", "ho"):
        require_ph(allow_ph)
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
    """Root of every PH artefact: ``data/research/intraday/ph``."""
    return config.DATA_DIR / "research" / "intraday" / "ph"


def path(*parts: str | Path, mkdir: bool = False) -> Path:
    """A path under the PH root (``path("auction", "v2")``); ``mkdir`` creates its parent."""
    out = root().joinpath(*map(str, parts))
    if mkdir:
        out.parent.mkdir(parents=True, exist_ok=True)
    return out


def cache_root(base: Path, name: str) -> Path:
    """The cache directory to use for the window: ``"is"`` -> ``base`` unchanged; ``"ph"``
    -> ``<PH root>/<base relative to data/research>`` (``base.name`` if it is elsewhere)."""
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


def reports_dir() -> Path:
    """Where PH reports go (``reports/pseudo_holdout``), never over in-sample reports."""
    return config.REPORTS_DIR / "pseudo_holdout"


def tag(params: Mapping | None, name: str) -> dict:
    """``params`` with the window added, for run logs."""
    window(name)
    return {**(params or {}), "window": name}


# --------------------------------------------------------------------------- log


def log_path() -> Path:
    return config.REPORTS_DIR / "pseudo_holdout_log.md"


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


def _row_cells(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def logged_runs(log: Path | None = None) -> list[dict]:
    """The log's rows as dicts (column -> cell text)."""
    log = log or log_path()
    if not log.exists():
        return []
    out = []
    for line in log.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith("| when"):
            continue
        cells = _row_cells(line)
        if len(cells) == len(LOG_COLUMNS):
            out.append(dict(zip(LOG_COLUMNS, cells, strict=True)))
    return out


def already_run(name: str, log: Path | None = None) -> bool:
    return any(r["name"] == _cell(name) for r in logged_runs(log))


def check_not_run(name: str, rerun_reason: str | None = None, log: Path | None = None) -> None:
    """Call before a PH run: ``AlreadyRun`` if ``name`` is in the log and no
    ``rerun_reason`` is given."""
    if already_run(name, log) and not (rerun_reason and rerun_reason.strip()):
        raise AlreadyRun(
            f"{name!r} already has a pseudo-holdout run in {log or log_path()}; a second run "
            "needs rerun_reason= (it is logged)"
        )


def _num(v) -> str:
    if isinstance(v, (bool, np.bool_)):
        return str(bool(v))
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        v = float(v)
        return "n/a" if not math.isfinite(v) else f"{v:.4g}" if abs(v) < 1e-2 and v else f"{v:.2f}"
    return str(v)


def _kv(d: Mapping | None) -> str:
    return "; ".join(f"{k} {_num(v)}" for k, v in (d or {}).items()) or "-"


def _cell(s: str) -> str:
    return re.sub(r"\s+", " ", str(s)).replace("|", "\\|").strip()


def _ordered(m: Mapping, first: str) -> dict:
    return {k: m[k] for k in m if first in k} | {k: m[k] for k in m if first not in k}


def log_ph_run(
    name: str,
    *,
    gross: Mapping,
    net: Mapping,
    by_year: Mapping[int, Mapping],
    frozen: Mapping | None = None,
    variants: Iterable[str] | Mapping | None = None,
    family: str = "",
    note: str = "",
    rerun_reason: str | None = None,
    log: Path | None = None,
) -> str:
    """Append one line for a finished PH run to ``reports/pseudo_holdout_log.md`` and return
    it. ``gross`` / ``net``: headline metrics (e.g. ``{"sharpe": .., "bps": ..}``);
    ``by_year``: metrics for 2020 and 2021 separately (both required; gross keys are
    written first); ``frozen``: every parameter the run used, as frozen in-sample;
    ``variants``: the variants run alongside. Refuses a second run of ``name`` unless
    ``rerun_reason`` is given, which is then written in the note."""
    log = log or log_path()
    check_not_run(name, rerun_reason, log)
    if not gross or not net:
        raise ValueError("log_ph_run needs both gross and net metrics")
    yrs = {int(y) for y in by_year}
    guard(sorted(yrs), "by_year")
    if not set(PH_YEARS) <= yrs:
        raise ValueError(f"by_year must give 2020 and 2021 separately, got {sorted(yrs)}")
    if isinstance(variants, Mapping):
        var = _kv(variants)
    else:
        var = ", ".join(map(str, variants or [])) or "-"
    notes = [note] if note else []
    if rerun_reason:
        notes.append(f"RERUN: {rerun_reason}")
    frozen_txt = json.dumps(dict(frozen or {}), default=str, sort_keys=False)
    cells = [
        f"{datetime.now(UTC):%Y-%m-%d %H:%M}", name, family or "-", commit(),
        _kv(gross), _kv(net),
        *(_kv(_ordered(by_year[y], "gross")) for y in PH_YEARS),
        frozen_txt, var, "; ".join(notes) or "-",
    ]  # fmt: skip
    line = "| " + " | ".join(_cell(c) for c in cells) + " |"
    new = not log.exists()
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as f:
        if new:
            f.write(
                f"{LOG_TITLE}\n\n"
                "One line per pseudo-holdout run (`veyra.research.ph.log_ph_run`). Each "
                "finalist is run once, frozen at the logged commit (`+dirty:<hash>` marks "
                "uncommitted changes under `src`); a second run of a name is refused unless a "
                "reason is given, and the reason is logged. Gross comes first. 2022 onwards "
                "is sealed.\n\n"
            )
            f.write("| " + " | ".join(LOG_COLUMNS) + " |\n")
            f.write("|" + "---|" * len(LOG_COLUMNS) + "\n")
        f.write(line + "\n")
    return line
