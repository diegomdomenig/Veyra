"""Shared plumbing for the EV2 group (``dx/ev2_*.py``). Reuses the EV group's helpers
(``_ev_common``: placement, decay, hold, grid registration) and only adds:

- :func:`cached`: the same disk cache, under ``data/research/dx_ev2/<panel key>/`` (EV2
  never writes into the EV group's cache);
- :func:`register`: ``_ev_common.grid`` with the grid recorded in this module's ``GRIDS``
  (not the EV group's), so each group's report lists only its own ideas.
"""

from __future__ import annotations

import os
import time
from collections.abc import Callable

import numpy as np

from veyra import config
from veyra.research.alphas.dx import _ev_common as E

ROOT = config.DATA_DIR / "research" / "dx_ev2"

GRIDS: dict[str, dict] = {}  # idea id -> {"name", "param", "values", "base", "cells"}


def cached(p, name: str, fn: Callable[[], np.ndarray]) -> np.ndarray:
    """``fn()`` as a float32 (T, N) array kept on disk per panel; read back as float64. Put a
    version tag in ``name`` and bump it when ``fn`` changes."""
    path = ROOT / E._key(p) / f"{name}.npy"
    if not path.exists():
        a = np.asarray(fn(), dtype=np.float32)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f"{name}.{os.getpid()}.tmp.npy")
        np.save(tmp, a)
        if path.exists():
            tmp.unlink(missing_ok=True)
        else:
            try:
                os.replace(tmp, path)
            except OSError:
                tmp.unlink(missing_ok=True)
    for _ in range(120):
        try:
            return np.load(path).astype(np.float64)
        except (PermissionError, FileNotFoundError, ValueError, OSError):
            time.sleep(0.5)
    return np.load(path).astype(np.float64)


def register(idea: str, idea_name: str, description: str, param: str, values: tuple, base,
             build, horizon: str = "", neutral: str = "industry+style",
             fmt: Callable[[object], str] = str) -> None:  # fmt: skip
    cells = E.grid(idea_name, idea, description, param, values, base, build, horizon, neutral,
                   fmt)  # fmt: skip
    GRIDS[idea] = {"name": idea_name, "param": param, "values": values, "base": base,
                   "cells": cells, "neutral": neutral}  # fmt: skip
