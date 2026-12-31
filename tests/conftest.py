"""Test-session guard: no test may write into the real data root.

A test that builds a ``Ctx`` on a synthetic panel without injecting fundamentals used to lay
the real SEC fundamentals on it and cache the (all-NaN) result under ``data/research``
(``fund_v2_2012-07-04_120_*``, from ``test_ix_ix`` before 29bb376). Any such write now fails
the test that makes it: a Python audit hook refuses file writes, directory creation, renames
and deletions under ``config.DATA_DIR`` and ``<project>/data``. Tests that need files point
``config.DATA_DIR`` or a module's path constants at ``tmp_path``.

Reads are allowed (a few tests skip unless real data exist). Writes made by native code that
does not go through Python's file functions (polars ``write_parquet``) are not seen by the
hook; the registry and cache paths tests write through are monkeypatched to ``tmp_path``.
"""

from __future__ import annotations

import os
import sys

from veyra import config

_WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
_PATH_EVENTS = {
    "os.mkdir": (0,),
    "os.remove": (0,),
    "os.rmdir": (0,),
    "os.truncate": (0,),
    "shutil.rmtree": (0,),
    "os.rename": (0, 1),
    "os.replace": (0, 1),
    "os.link": (0, 1),
    "os.symlink": (1,),
}


def _norm(path) -> str | None:
    if isinstance(path, int) or path is None:
        return None
    try:
        return os.path.normcase(os.path.abspath(os.fsdecode(path)))
    except (TypeError, ValueError):
        return None


ROOTS = tuple({_norm(config.DATA_DIR), _norm(config.PROJECT_ROOT / "data")} - {None})


def _inside(path) -> bool:
    p = _norm(path)
    return p is not None and any(p == r or p.startswith(r + os.sep) for r in ROOTS)


def _is_write(args) -> bool:
    mode, flags = (args[1], args[2]) if len(args) >= 3 else (None, 0)
    if isinstance(mode, str):
        return any(c in mode for c in "wax+")
    return isinstance(flags, int) and bool(flags & _WRITE_FLAGS)


def _hook(event: str, args: tuple) -> None:
    if event == "open":
        if args and _is_write(args) and _inside(args[0]):
            raise PermissionError(f"tests must not write into the real data root: {args[0]}")
        return
    idx = _PATH_EVENTS.get(event)
    if idx is not None:
        for i in idx:
            if i < len(args) and _inside(args[i]):
                raise PermissionError(
                    f"tests must not change the real data root ({event}): {args[i]}"
                )


if not getattr(sys, "_veyra_data_guard", False):
    sys.addaudithook(_hook)
    sys._veyra_data_guard = True


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _research_logs_in_tmp(tmp_path_factory, monkeypatch):
    """The cf view log (``veyra.research.views``) and the cross-process lock files
    (``veyra.research.slots``) of every test live in a temporary folder: an evaluation of a
    window that covers 2022-2023 appends a view record, which must never reach the real
    registry."""
    from veyra.research import slots, views

    d = tmp_path_factory.mktemp("research_logs")
    monkeypatch.setattr(views, "PATH", d / "cf_views.jsonl")
    monkeypatch.setattr(slots, "LOCK_DIR", d / "locks")


@pytest.fixture
def toys(monkeypatch):
    """Three registered alphas: the library itself holds none until new ones are written."""
    from veyra.research.alphas import REGISTRY, Alpha

    names = ["toy_a", "toy_b", "toy_c"]
    for k, n in enumerate(names):
        a = Alpha(n, "F", "-", "a toy", lambda p, c, k=k: -c.lr * (k + 1), neutral="industry")
        monkeypatch.setitem(REGISTRY, n, a)
    return names
