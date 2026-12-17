"""Shared plumbing for the EV2 group (``dx/ev2_*.py``). Reuses the EV group's helpers
(``_ev_common``: placement, decay, hold, grid registration) and only adds:

- :func:`cached`: the same disk cache, under ``<research dir>/dx_ev2/<key>/`` (EV2 never
  writes into the EV group's cache; the key hashes the EV2 modules and what they import);
- :func:`register`: ``_ev_common.grid`` with the grid recorded in this module's ``GRIDS``
  (not the EV group's), so each group's report lists only its own ideas.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

from veyra.research import panel as P
from veyra.research.alphas.dx import _ev_common as E

ROOT = P.research_dir() / "dx_ev2"  # per universe, like the EV group's

GRIDS: dict[str, dict] = {}  # idea id -> {"name", "param", "values", "base", "cells"}


def cached(p, name: str, fn: Callable[[], np.ndarray]) -> np.ndarray:
    """``_ev_common.cached`` under this group's ``ROOT`` and key."""
    return E.cached(p, name, fn, root=ROOT, group="ev2")


def register(idea: str, idea_name: str, description: str, param: str, values: tuple, base,
             build, horizon: str = "", neutral: str = "industry+style",
             fmt: Callable[[object], str] = str) -> None:  # fmt: skip
    cells = E.grid(idea_name, idea, description, param, values, base, build, horizon, neutral,
                   fmt)  # fmt: skip
    GRIDS[idea] = {"name": idea_name, "param": param, "values": values, "base": base,
                   "cells": cells, "neutral": neutral}  # fmt: skip
