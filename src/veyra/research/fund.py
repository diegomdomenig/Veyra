"""Point-in-time fundamentals on the research panel.

Each item of ``veyra.sec.fundamentals`` laid on the panel's (T, N) grid: at each session the
value of the latest period whose filing was available by then (see that module), on every
CIK the security has filed under. ``mcap`` is the company's market capitalisation.

Arrays are cached as
``fund_v<V>_<first date>_<last date>_<N>_<ids hash>_<price hash>_<code hash>/<item>.npy``
(float32) under the universe's ``panel.research_dir()`` and rebuilt when the SEC tables they
come from, or the cached panel file whose close, split and dollar volume ``mcap`` is computed
from (``panel.cache_path()``), are newer, so worker processes load them instead of
recomputing.

The price hash (``price_tag``: the panel's close, split, dollar volume, returns and CIKs, what
``mcap`` is computed from) keeps panels with the same sessions and securities apart: the
15:30 panel of ``exec1530`` (prices taken at 15:30) never reads or writes the close panel's
files. ``exec1530.Ctx1530`` reads the close panel's fundamentals and moves ``mcap`` to 15:30
itself.

The code hash (``sources.CAPS``: the rules of the market caps and the laying of the items) gives
a repaired rule a new folder; the old one is no longer read.
"""

from __future__ import annotations

import contextlib
import hashlib
import logging
import os
import weakref
from pathlib import Path

import numpy as np

from veyra.research import sources
from veyra.research.panel import research_dir

log = logging.getLogger(__name__)

# 3 (2026-12-17, decision 12): the panel's first session in the name (the panel starts 4 years
# before the first evaluated session), arrays read in the panel's float type
# 4 (2026-12-17, review): the panel's price hash in the name (``price_tag``)
# 5 (2026-12-19): CIK bounds point in time (``sec.ciks.for_ids``), company per session
# (``Panel.company``) in ``mcap`` and in ``price_tag``
CACHE_VERSION = 5  # bump when the way items are laid on the panel changes

# flows are trailing twelve months unless named _q; stocks are the latest balance sheet
ITEMS = (
    "mcap",
    "equity", "assets", "liabilities", "lt_debt", "cash", "current_assets",
    "current_liabilities", "inventory", "receivables", "ppe",
    "revenue_ttm", "cogs_ttm", "gross_profit_ttm", "op_income_ttm", "net_income_ttm",
    "cfo_ttm", "capex_ttm", "rnd_ttm", "sga_ttm", "dividends_paid_ttm",
    "revenue_q", "net_income_q", "eps_q", "eps_sue", "revenue_sue", "earnings_ann",
)  # fmt: skip


# what ``fundamentals.market_cap`` (and ``fsds.class_market_cap``) read of the panel
_PRICE_FIELDS = ("close", "split", "dv", "ret")
_PRICE_TAGS: dict[int, tuple[weakref.ref, str]] = {}


def price_tag(p) -> str:
    """Short hash of the panel fields ``mcap`` is computed from (``_PRICE_FIELDS``, the
    CIKs and the companies). Memoised per panel object (about half a second on the top-2000 panel)."""
    hit = _PRICE_TAGS.get(id(p))
    if hit is not None and hit[0]() is p:
        return hit[1]
    h = hashlib.blake2b(digest_size=4)
    for name in _PRICE_FIELDS:
        a = getattr(p, name, None)
        if a is None:
            h.update(f"{name}:none|".encode())
            continue
        a = np.ascontiguousarray(a)
        h.update(f"{name}{a.dtype}{a.shape}|".encode())
        h.update(a.view(np.uint8))
    ciks = getattr(p, "cik", None)
    ciks = () if ciks is None else ciks
    h.update("|".join("" if c is None else str(c) for c in ciks).encode())
    co = getattr(p, "company", None)
    if co is not None:
        h.update(np.ascontiguousarray(co).view(np.uint8))
    tag = h.hexdigest()
    with contextlib.suppress(TypeError):  # no weak references (a test stand-in): not memoised
        _PRICE_TAGS[id(p)] = (weakref.ref(p), tag)
    return tag


def _dir(p) -> Path:
    ids = hashlib.blake2b("|".join(p.ids).encode(), digest_size=4).hexdigest()
    first, last = (np.datetime_as_string(p.dates[i], unit="D") for i in (0, -1))
    tag = f"{first}_{last}_{len(p.ids)}_{ids}_{price_tag(p)}"
    return research_dir() / f"fund_v{CACHE_VERSION}_{tag}_{sources.own_code(sources.CAPS)}"


def _panel_file() -> Path | None:
    """The cached panel file (``panel.cache_path()``), None when it cannot be named."""
    from veyra.research import panel

    try:
        return panel.cache_path()
    except Exception:  # noqa: BLE001 - a panel module that cannot name its cache
        return None


def _sources() -> list[Path]:
    """Files the cached arrays are built from: the SEC tables and the cached panel (its
    close, split and dollar volume give ``mcap``)."""
    from veyra.sec import ciks, fsds, fundamentals

    out = [fundamentals.FUND_PATH, ciks.PATH, fsds.CLASS_SHARES_PATH, fsds.CLASS_MAP_PATH]
    pf = _panel_file()
    return out if pf is None else [*out, pf]


def _stamp(files: list[Path] | None = None) -> str:
    """Name, size and time of every source (``_sources()``)."""
    out = []
    for f in _sources() if files is None else files:
        try:
            st = f.stat()
            out.append(f"{f.name}|{st.st_size}|{st.st_mtime_ns}")
        except OSError:
            out.append(f"{f.name}|missing")
    return "\n".join(out)


def _made_from(path: Path) -> Path:
    """Beside a cached array: the ``_stamp`` it was made from."""
    return path.with_suffix(".from")


def _fresh(path: Path, stamp: str | None = None) -> bool:
    """The cached array exists and was made from the sources as they are now (``stamp``, default
    ``_stamp()``: pass it when checking many items, since naming the panel file stats every
    clean-bar part). Compared for equality: a table exchanged by renaming can be older than
    the array."""
    try:
        made = _made_from(path).read_text(encoding="utf-8")
    except OSError:
        return False
    return path.exists() and made == (_stamp() if stamp is None else stamp)


def write_text(path: Path, text: str) -> None:
    """``text`` as the file ``path``, whole or not at all."""
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def ensure(p, items: list[str] | tuple[str, ...]) -> None:
    """Write the cached arrays of ``items`` that are missing or made from other sources, without
    loading the others."""
    d = _dir(p)
    now = _stamp()  # once: ``panel.cache_path()`` stats every clean-bar part
    todo = [it for it in items if not _fresh(d / f"{it}.npy", now)]
    if todo:
        from veyra.sec import fundamentals

        log.info("fundamentals: laying %d items on the panel", len(todo))
        arrs = fundamentals.panel_arrays(p, todo)
        d.mkdir(parents=True, exist_ok=True)
        for it, a in arrs.items():
            tmp = d / f"{it}.{os.getpid()}.tmp.npy"  # two processes building never share one
            np.save(tmp, a.astype(np.float32))
            path = d / f"{it}.npy"
            _made_from(path).unlink(missing_ok=True)  # (stopped here: made again)
            try:
                os.replace(tmp, path)
            except PermissionError:  # another process has it open
                tmp.unlink(missing_ok=True)
                if not _fresh(path, now):
                    raise
            write_text(_made_from(path), now)


def load(p, items: list[str] | tuple[str, ...]) -> dict[str, np.ndarray]:
    """(T, N) arrays of ``items`` for panel ``p`` in its float type (``Panel.float_dtype``:
    float32 by default, as stored), NaN where unknown."""
    ensure(p, items)
    d = _dir(p)
    dt = p.ret.dtype if p.ret.dtype.kind == "f" else np.dtype(np.float64)
    return {it: np.load(d / f"{it}.npy").astype(dt, copy=False) for it in items}


def build(p) -> None:
    """Lay every item on the panel (``veyra sec build`` and ``alpha eval`` call this); items
    already cached and fresh are not read."""
    ensure(p, ITEMS)
