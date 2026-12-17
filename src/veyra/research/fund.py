"""Point-in-time fundamentals on the research panel.

Each item of ``veyra.sec.fundamentals`` laid on the panel's (T, N) grid: at each session the
value of the latest period whose filing was available by then (see that module), on every
CIK the security has filed under. ``mcap`` is the company's market capitalisation.

Arrays are cached as ``fund_v<V>_<first date>_<last date>_<N>_<ids hash>/<item>.npy`` (float32) under the universe's
``panel.research_dir()`` and rebuilt when the SEC tables they come from, or the cached panel
file whose close, split and dollar volume ``mcap`` is computed from
(``panel.cache_path()``), are newer, so worker processes load them instead of recomputing.
"""

from __future__ import annotations

import hashlib
import logging
import os
from pathlib import Path

import numpy as np

from veyra.research.panel import research_dir

log = logging.getLogger(__name__)

# 3 (2026-12-17, decision 12): the panel's first session in the name (the panel starts 4 years
# before the first evaluated session), arrays read in the panel's float type
CACHE_VERSION = 3  # bump when the way items are laid on the panel changes

# flows are trailing twelve months unless named _q; stocks are the latest balance sheet
ITEMS = (
    "mcap",
    "equity", "assets", "liabilities", "lt_debt", "cash", "current_assets",
    "current_liabilities", "inventory", "receivables", "ppe",
    "revenue_ttm", "cogs_ttm", "gross_profit_ttm", "op_income_ttm", "net_income_ttm",
    "cfo_ttm", "capex_ttm", "rnd_ttm", "sga_ttm", "dividends_paid_ttm",
    "revenue_q", "net_income_q", "eps_q", "eps_sue", "revenue_sue", "earnings_ann",
)  # fmt: skip


def _dir(p) -> Path:
    ids = hashlib.blake2b("|".join(p.ids).encode(), digest_size=4).hexdigest()
    first, last = (np.datetime_as_string(p.dates[i], unit="D") for i in (0, -1))
    tag = f"{first}_{last}_{len(p.ids)}_{ids}"
    return research_dir() / f"fund_v{CACHE_VERSION}_{tag}"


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


def _fresh(path: Path, sources: list[Path] | None = None) -> bool:
    """The cached array exists and is newer than every source (``sources``, default
    ``_sources()``: pass it when checking many items, since naming the panel file stats every
    clean-bar part)."""
    if not path.exists():
        return False
    t = path.stat().st_mtime
    srcs = _sources() if sources is None else sources
    return all(not s.exists() or s.stat().st_mtime <= t for s in srcs)


def ensure(p, items: list[str] | tuple[str, ...]) -> None:
    """Write the cached arrays of ``items`` that are missing or older than their sources,
    without loading the others."""
    d = _dir(p)
    srcs = _sources()  # once: ``panel.cache_path()`` stats every clean-bar part
    todo = [it for it in items if not _fresh(d / f"{it}.npy", srcs)]
    if todo:
        from veyra.sec import fundamentals

        log.info("fundamentals: laying %d items on the panel", len(todo))
        arrs = fundamentals.panel_arrays(p, todo)
        d.mkdir(parents=True, exist_ok=True)
        for it, a in arrs.items():
            tmp = d / f"{it}.{os.getpid()}.tmp.npy"  # two processes building never share one
            np.save(tmp, a.astype(np.float32))
            tmp.replace(d / f"{it}.npy")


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
