"""Keys of the dx groups' disk caches (``dx_fn``, ``dx_ev``, ``dx_ev2``, ``dx_fl``, ``dx_px``
under the universe's research directory).

A group's arrays live in ``<ROOT>/<key>/``, and the key hashes:

- the group and its ``VERSION``;
- the panel (``sources.panel_tag``: sessions, securities, prices, dollar volume and
  membership), so the 15:30 panel and a rebuilt panel never read another panel's arrays;
- the tables the builders read (``sources.research_inputs``: fundamentals, filings, insider,
  13F, Benzinga, FINRA, FTD, macro, the universe and identity tables ...);
- the code of the group's modules and of what they import (``sources.code``), which covers
  the builders written inline in the alpha modules.

So a rebuilt table, identity re-cut or builder change starts a new folder and the arrays are
built again on first use. Old folders are not deleted (nor read). Names that already carry a
version tag (``_v1``) still work; the tag is no longer needed for code changes.

Tables that do not depend on the panel (the FB6 filing measures, 10b5-1 plan dates, L1
broker edges, the 13F option table, F9 offerings) carry :func:`stamp` or :func:`tag` in
their file names instead.
"""

from __future__ import annotations

import hashlib
from functools import cache

from veyra.research import sources

PKG = "veyra.research.alphas.dx"
# Module-name prefixes of each group (the EV group's cache also holds tx_llm's arrays)
GROUPS = {
    "fn": ("_fn_", "fn_"),
    "ev": ("_ev_", "ev_", "tx_"),
    "ev2": ("_ev2_", "ev2_"),
    "fl": ("_fl_", "fl_"),
    "px": ("_px_", "px_"),
}


def modules(group: str) -> tuple[str, ...]:
    """The dx modules of ``group``, by file name (nothing is imported)."""
    d = sources.PKG_DIR / "research" / "alphas" / "dx"
    return tuple(
        f"{PKG}.{f.stem}" for f in sorted(d.glob("*.py")) if f.stem.startswith(GROUPS[group])
    )


@cache
def tag(group: str, version: object = "") -> str:
    """Hash of everything but the panel: group, version, input tables, code. Once per
    process."""
    h = hashlib.blake2b(digest_size=8)
    h.update(f"{group}|{version}|".encode())
    h.update(sources.files(sources.research_inputs()).encode())
    h.update(sources.code(modules(group)).encode())
    return h.hexdigest()


def key(p, group: str, version: object = "") -> str:
    """Folder name of ``group``'s arrays for panel ``p``."""
    h = hashlib.blake2b(digest_size=8)
    h.update(tag(group, version).encode())
    h.update(sources.panel_tag(p).encode())
    return h.hexdigest()


def stamp(patterns: tuple[str, ...], mods: tuple[str, ...]) -> str:
    """Hash of the files ``patterns`` match and of the code of ``mods``: for a table that
    does not depend on the panel and is costly to build, keyed on its own inputs only."""
    h = hashlib.blake2b(digest_size=6)
    h.update(sources.files(patterns).encode())
    h.update(sources.code(tuple(mods)).encode())
    return h.hexdigest()


def clear() -> None:
    """Forget the memoised keys (tests; a long session after a data rebuild)."""
    tag.cache_clear()
    sources.clear()
