"""Disk cache for derived panels: style exposures, factor returns, betas, the cost model,
liquidity ranks, the evaluator's forward-return rank indexes and the momentum and reversal
factor returns (``mrfactors``).

These are pure functions of the panel, the point-in-time fundamentals and the code that
computes them, and they take about 20 s to build. Without this cache every ``veyra alpha
eval`` process rebuilt them.

**Storage.** Arrays are saved uncompressed as ``derived/<signature>/<key>.npy`` under the
universe's ``panel.research_dir()``.

**Loading.** Arrays are memory-mapped read-only. Parallel evaluation processes therefore
share one copy through the operating system's page cache instead of holding one each, and
code that tried to modify a cached array in place would fail loudly.

**Signature.** It hashes:
- the panel's contents;
- the fundamentals cache files (names, sizes, modification times; the temporary files of a
  fundamentals build running at the same time are skipped);
- the context's start row;
- the source of the modules that compute the arrays (``CODE_MODULES``).

Any change gives a new directory, so a stale array is never read. Only the
``KEEP_SIGNATURES`` most recent directories are kept.

Only a ``Ctx`` created with ``persist=True`` uses this cache (``library._setup`` does);
everything else, tests included, computes in memory as before.
"""

from __future__ import annotations

import hashlib
import logging
import os
import shutil
from collections.abc import Callable
from pathlib import Path

import numpy as np

from veyra.research import sources
from veyra.research.panel import research_dir

log = logging.getLogger(__name__)

DERIVED_VERSION = 1  # bump to invalidate every cached array
ROOT = research_dir() / "derived"
KEEP_SIGNATURES = 2
# Ctx cache keys stored on disk: expensive and shared by every alpha (``fwdrank_``: the
# evaluator's forward-return rank indexes, built by ``ops.forward_rank_index``)
PERSIST_PREFIXES = ("style_", "factor_returns", "beta", "log_mcap", "cost_", "fwdrank_",
                    "liq_rank", "mrfactor_")  # fmt: skip
CODE_MODULES = (
    "veyra.research.ops",
    "veyra.research.fast_ops",  # the compiled loops ``ops`` runs
    "veyra.research.risk",
    "veyra.research.alphas.base",
    "veyra.research.panel",
    "veyra.research.fund",
    "veyra.research.costs",
    "veyra.research.mrfactors",
    "veyra.research.evaluate",  # builds the ``fwdrank_*`` arrays (``_forward_ranked``)
)
_PANEL_FIELDS = (
    "dates", "ret", "dv", "member", "primary", "sic2", "suspect", "close", "div", "split",
)  # fmt: skip


def persistent(key: str) -> bool:
    return key.startswith(PERSIST_PREFIXES)


def signature(ctx) -> str:
    """Hex digest identifying everything the cached arrays depend on."""
    h = hashlib.blake2b(digest_size=12)
    h.update(f"v{DERIVED_VERSION}|start{ctx.start_row}".encode())
    p = ctx.p
    for name in _PANEL_FIELDS:
        a = getattr(p, name, None)
        if a is None:
            continue
        a = np.ascontiguousarray(a)
        h.update(f"{name}{a.dtype}{a.shape}".encode())
        h.update(memoryview(a.view(np.uint8)).cast("B"))
    h.update("|".join(p.ids).encode())
    from veyra.research import fund

    d = fund._dir(p)
    h.update(d.name.encode())  # (it may not be there yet: its name tells the rules of the caps)
    if d.exists():
        for f in sorted(d.glob("*.npy")):
            if f.name.endswith(".tmp.npy"):  # a build writing now: not part of the cache
                continue
            try:
                st = f.stat()
            except OSError:  # renamed or removed by that build meanwhile
                continue
            h.update(f"{f.name}{st.st_size}{st.st_mtime_ns}".encode())
    for m in CODE_MODULES:
        h.update(sources.module_file(m).read_text(encoding="utf-8").encode())
    return h.hexdigest()


def _dir(ctx) -> Path:
    sig = getattr(ctx, "_derived_sig", None)
    if sig is None:
        sig = ctx._derived_sig = signature(ctx)
        _prune(sig)
    return ROOT / sig


def _prune(current: str) -> None:
    """Remove all but the most recent signature directories (best effort: a directory a
    running process still maps is left for later)."""
    if not ROOT.exists():
        return
    dirs = sorted((d for d in ROOT.iterdir() if d.is_dir() and d.name != current),
                  key=lambda d: d.stat().st_mtime, reverse=True)  # fmt: skip
    for d in dirs[KEEP_SIGNATURES - 1 :]:
        shutil.rmtree(d, ignore_errors=True)


def load_or_build(ctx, key: str, fn: Callable[[], object]) -> object:
    """The array ``fn()`` for ``key``, read from disk when it was built before."""
    path = _dir(ctx) / f"{key}.npy"
    if path.exists():
        return _map(path)
    value = fn()
    if not isinstance(value, np.ndarray) or value.dtype == object:
        return value
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{key}.{os.getpid()}.tmp.npy")
    np.save(tmp, value)
    try:
        os.replace(tmp, path)
    except OSError:  # another process wrote it first (and may be mapping it)
        tmp.unlink(missing_ok=True)
    log.debug("derived: cached %s", key)
    return _map(path)


def _map(path: Path) -> np.ndarray:
    """The array memory-mapped read-only, as a plain ndarray view (indexing an ``np.memmap``
    runs Python code on every access: slow in per-row loops)."""
    return np.asarray(np.load(path, mmap_mode="r"))
