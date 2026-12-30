"""Cheap signatures of what a research disk cache was built from, for the cache keys of the
``dx`` and ``rx`` alpha groups (``alphas/dx/_cache.py``, ``alphas/rx/__init__.py``).

A cache keyed on a signature is never refreshed in place: when an input changes the key
changes, the arrays are built again under the new key, and the old directory is left
unread (delete it by hand).

- :func:`files`: the relative path, size and modification time of every file the glob
  patterns match under ``config.DATA_DIR``, like ``derived.signature`` and
  ``panel.input_stamp`` (a rebuilt table has a new modification time). Staging folders and
  the top-1000 backups (``u1000``) are skipped: other jobs write there.
- :func:`code`: the syntax trees of the given modules, with comments, docstrings and layout
  left out (editing a comment keeps the caches), and of every ``veyra`` module they import,
  followed all the way (until 2026-12-25 only inside ``veyra.research.alphas``: the matching of
  names in ``sec.ciks`` or the pairs of ``links.common`` were in no key). ``veyra.config`` and
  ``veyra.research.panel`` are left out (the panel's content is hashed by :func:`panel_tag`), and
  so are the modules that drive a run (``CUT``).
- :func:`panel_tag`: the panel's sessions, securities, prices (close, returns, VWAP), dollar
  volume, membership, tradable universe (``primary``), industries (``sic2``) and
  ``panel.CACHE_VERSION``, so the 15:30 panel of ``exec1530`` (same sessions and securities,
  other prices), a rebuilt panel or a new panel version never reads another panel's arrays.
  Memoised per panel.

Cost: a few hundred file stats and a parse of the group's modules (well under a second),
and one pass over seven panel fields (well under a second on the top-2000 panel), once per
process.
"""

from __future__ import annotations

import ast
import contextlib
import hashlib
import os
import weakref
from collections.abc import Iterable
from functools import cache
from pathlib import Path

import numpy as np

import veyra
from veyra import config

PKG_DIR = Path(veyra.__file__).resolve().parent
# Not hashed: settings, and the panel module (the panel's content is in ``panel_tag``)
SKIP = frozenset({"veyra", "veyra.config", "veyra.research.panel"})
# Modules that drive or judge a run and compute no input: not part of a computation's code
CUT = frozenset({
    "veyra.research.shared_inputs", "veyra.research.derived", "veyra.research.library",
    "veyra.research.views", "veyra.research.slots", "veyra.research.evaluate",
})  # fmt: skip
# How a company's market cap is worked out
CAPS = ("veyra.sec.caps", "veyra.sec.fundamentals", "veyra.sec.fsds")
# Part of a module wherever that one is hashed: the compiled loops that ``ops`` runs, and the
# rules of the market caps that ``fund`` and ``ownership`` hand out
WITH = {
    "veyra.research.ops": ("veyra.research.fast_ops",),
    "veyra.research.fund": CAPS,
    # (for an alpha's fingerprint, ``evaluate._module_source``: ``panel.share_splits``)
    "veyra.research.panel": CAPS[:1],
    "veyra.links.ownership": CAPS,
}
# Folders other jobs write to while they run, and the top-1000 backups: never inputs
_SKIP_PARTS = ("stage", "tmp", "u1000")


def research_inputs() -> tuple[str, ...]:
    """Glob patterns (under ``config.DATA_DIR``) of every table the ``dx`` and ``rx`` builders
    read, one list for all of them: the groups read each other's tables and builders, so a
    per-group list would be easy to get wrong. A rebuild of any of these tables rebuilds the
    caches on first use. The tick-trade summary (``clean/intraday``, downloaded while research
    runs) is not in it: dx reads it only through the ix group's cache."""
    from veyra.research import panel as P

    universe = config.universe_path().relative_to(config.DATA_DIR).as_posix()
    bars = tuple(f"clean/bars/{y}/*.parquet" for y in range(2004, P.DEV_END.year + 1))
    return (
        universe,
        "clean/ticker_map.parquet",
        "clean/security_master.parquet",
        *bars,
        "clean/sec/*.parquet",
        "clean/sec/fsds/*.parquet",
        "clean/sec/adv/*.parquet",
        "clean/sec/13f_text/*.parquet",
        "clean/sec/text/*.parquet",
        "clean/sec/text/sections/*/*.parquet",
        "clean/alt/**/*.parquet",
        "clean/benzinga/*.parquet",
        "clean/finra/*.parquet",
        "clean/finra/short_volume/*.parquet",
        "clean/links/*.parquet",
        "clean/macro/*.parquet",
        "clean/news/*.parquet",
        "raw/dividends.parquet",
        "raw/sec/companyfacts_manifest.parquet",  # the 4,669 company-facts files' manifest
        "raw/sec/insider/*_form345.zip",
        "raw/sec/text/lm/*",
        "research/intraday/r2_earnings/*.parquet",
        "research/intraday/bars5/*/meta.json",
        "research/intraday/bars5/*/*.npy",
        "research/r2_edgar/typed_events.parquet",
        "research/news_jev/v1/**/*.parquet",
        "research/llm/**/*.parquet",
    )


def _skipped(rel: Path) -> bool:
    return any(s in part for part in rel.parts[:-1] for s in _SKIP_PARTS)


def files(patterns: Iterable[str], root: Path | None = None) -> str:
    """Hash of (path relative to ``root``, size, modification time) of every file matched by
    ``patterns`` (``Path.glob`` patterns relative to ``root``, default ``config.DATA_DIR``).
    A pattern that matches nothing hashes as such, so a table appearing changes it too.
    Computed once per process (the rx cache folders are named at import)."""
    return _files(tuple(patterns), Path(root or config.DATA_DIR))


@cache
def _files(patterns: tuple[str, ...], root: Path, without: tuple[str, ...] = ()) -> str:
    h = hashlib.blake2b(digest_size=8)
    for pat in patterns:
        h.update(f"{pat}\n".encode())
        for f in sorted(root.glob(pat)):
            rel = f.relative_to(root)
            if _skipped(rel) or rel.as_posix() in without:
                continue
            try:
                st = f.stat()
            except OSError:
                continue
            if f.is_file():
                h.update(f"{rel.as_posix()}|{st.st_size}|{st.st_mtime_ns}\n".encode())
    return h.hexdigest()


def module_file(name: str) -> Path | None:
    """Source file of the ``veyra`` module ``name`` (None: not a veyra module or a package
    attribute rather than a module). Found on disk, without importing anything."""
    if name != "veyra" and not name.startswith("veyra."):
        return None
    parts = name.split(".")[1:]
    if not parts:
        return PKG_DIR / "__init__.py"
    rel = Path(*parts)
    for f in (PKG_DIR / rel.with_suffix(".py"), PKG_DIR / rel / "__init__.py"):
        if f.is_file():
            return f
    return None


def _strip_docstrings(tree: ast.AST) -> ast.AST:
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if (
            isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef)
            and body
            and isinstance(body[0], ast.Expr)
            and isinstance(body[0].value, ast.Constant)
            and isinstance(body[0].value.value, str)
        ):
            node.body = body[1:] or [ast.Pass()]
    return tree


def _imports(tree: ast.AST) -> set[str]:
    """``veyra`` modules a module imports (at the top or inside functions)."""
    out: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            out |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            for a in node.names:
                sub = f"{node.module}.{a.name}"
                out.add(sub if module_file(sub) is not None else node.module)
    return {m for m in out if module_file(m) is not None and m not in SKIP}


def normalised(src: str | bytes) -> str:
    """The syntax tree of ``src`` as text, without comments, docstrings or layout."""
    return ast.dump(_strip_docstrings(ast.parse(src)), annotate_fields=False)


@cache
def _parsed(name: str) -> tuple[str, frozenset[str]]:
    """(normalised syntax tree, veyra imports) of module ``name``."""
    tree = ast.parse(module_file(name).read_bytes())
    deps = frozenset(_imports(tree))
    return ast.dump(_strip_docstrings(tree), annotate_fields=False), deps


def closure(modules: Iterable[str]) -> list[str]:
    """``modules`` and the modules :func:`code` hashes with them, sorted."""
    seen: set[str] = set()
    todo = [m for m in modules if module_file(m) is not None and m not in SKIP]
    while todo:
        m = todo.pop()
        if m in seen or m in CUT:
            continue
        seen.add(m)
        todo += [*WITH.get(m, ()), *_parsed(m)[1]]
    return sorted(seen)


@cache
def code(modules: tuple[str, ...]) -> str:
    """Hash of the code of ``modules`` and of what they import (see the module docstring)."""
    h = hashlib.blake2b(digest_size=8)
    for m in closure(modules):
        h.update(f"{m}\n{_parsed(m)[0]}\n".encode())
    return h.hexdigest()


@cache
def own_code(modules: tuple[str, ...]) -> str:
    """Hash of the code of ``modules`` alone, without what they import."""
    return hashlib.blake2b(
        "".join(_parsed(m)[0] for m in modules).encode(), digest_size=4
    ).hexdigest()


def write_table(df, path: Path) -> None:
    """``df`` as the parquet file ``path``, whole or not at all: a builder stopped while it
    writes must not leave a file that the next one takes for finished."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.stem}.{os.getpid()}.tmp.parquet")
    df.write_parquet(tmp)
    if tmp.exists():  # (not where a test forbids writes)
        put(tmp, path)


def put(tmp: Path, path: Path) -> None:
    """The finished file ``tmp`` as ``path``, on the disk before it gets the name: after a power
    cut a file of the right name and size can be empty inside, and builders go on from what is
    there. When another process has ``path`` open (Windows then refuses), it built the same under
    the same key: its file stays."""
    with open(tmp, "rb+") as f:
        os.fsync(f.fileno())
    try:
        os.replace(tmp, path)
    except PermissionError:
        tmp.unlink(missing_ok=True)
        if not path.exists():
            raise


_PANEL_FIELDS = ("ret", "close", "vwap", "dv", "member", "primary", "sic2")
_PANEL_TAGS: dict[int, tuple[weakref.ref, str]] = {}


def panel_tag(p) -> str:
    """Hash of ``panel.CACHE_VERSION``, the panel's sessions, securities and ``_PANEL_FIELDS``
    (those it has)."""
    from veyra.research import panel as P

    hit = _PANEL_TAGS.get(id(p))
    if hit is not None and hit[0]() is p:
        return hit[1]
    h = hashlib.blake2b(digest_size=8)
    h.update(f"panel_v{P.CACHE_VERSION}|".encode())
    h.update(np.ascontiguousarray(p.dates).view(np.uint8))
    h.update("|".join(p.ids).encode())
    for name in _PANEL_FIELDS:
        a = getattr(p, name, None)
        if a is None:
            continue
        a = np.ascontiguousarray(a)
        h.update(f"{name}{a.dtype}{a.shape}".encode())
        h.update(a.view(np.uint8))
    tag = h.hexdigest()
    with contextlib.suppress(TypeError):  # no weak references (a test stand-in): not memoised
        _PANEL_TAGS[id(p)] = (weakref.ref(p), tag)
    return tag


def clear() -> None:
    """Forget the memoised signatures (tests; a long session after a data rebuild)."""
    _files.cache_clear()
    _parsed.cache_clear()
    code.cache_clear()
    own_code.cache_clear()
    _PANEL_TAGS.clear()
