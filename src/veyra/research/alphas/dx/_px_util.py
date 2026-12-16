"""Shared helpers for the PX group (prices, volatility, calendar, intraday-derived daily
signals; docs/daily_ideas/market_relations.md sections M, P, V, C, X).

- :func:`grid` registers an idea's robustness grid: three values of its one main parameter
  (short / base / long) crossed with the evaluator's transform {"rank", "z"}. The base alpha
  ``dx_<idea>`` is the base value with rank; the other five cells are
  ``dx_<idea>__<label>_<transform>``. The raw score of each parameter value is built once per
  process and shared by its two transforms (``Ctx`` cache).
- :func:`disk_cached` keeps heavy (T, N) intermediates as float32 ``.npy`` under
  ``data/research/dx_px/<panel key>/`` (the PX group's own cache), tagged with a version and
  the last bar year read (``LAST_IS_YEAR``).
- Calendar helpers (weekday, trading day of month) for the seasonality ideas.
"""

from __future__ import annotations

import hashlib
import os
from collections.abc import Callable

import numpy as np

from veyra import config
from veyra.research import panel as P
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import Panel

ROOT = config.DATA_DIR / "research" / "dx_px"
LAST_IS_YEAR = P.DEV_END.year  # builders that read raw/intraday files never read later years

Builder = Callable[[Panel, Ctx, object], np.ndarray]


def grid(idea: str, idea_id: str, description: str, builder: Builder,
         values: dict[str, object], base: str, horizon: str = "",
         neutral: str = "industry+style", param: str = "") -> None:  # fmt: skip
    """Register the 6 cells of ``dx_<idea>``. ``values`` maps a short label ("w21") to the
    parameter value passed to ``builder(p, c, value)``; ``base`` is the base label."""
    if base not in values or len(values) != 3:
        raise ValueError("a grid has three values and names its base")
    for label, val in values.items():
        key = f"dx_px_{idea}_{label}"

        def f(p, c, key=key, val=val):
            return c.get(key, lambda: np.asarray(builder(p, c, val), dtype=np.float64))

        for tr in ("rank", "z"):
            name = f"dx_{idea}" if (label == base and tr == "rank") else f"dx_{idea}__{label}_{tr}"
            desc = f"{description} [{param or 'param'}={val}, {tr}]"
            alpha(name, "D", idea_id, desc, neutral=neutral, horizon=horizon, transform=tr)(f)


def cells(idea: str, values: dict[str, object], base: str) -> list[str]:
    """The six alpha names of a grid, base first."""
    out = [f"dx_{idea}"]
    for label in values:
        for tr in ("rank", "z"):
            if not (label == base and tr == "rank"):
                out.append(f"dx_{idea}__{label}_{tr}")
    return out


# --------------------------------------------------------------------------- disk cache


def panel_key(p: Panel, version: int) -> str:
    h = hashlib.blake2b(digest_size=8)
    h.update(f"px{version}:{LAST_IS_YEAR}".encode())  # the bar years read
    h.update(np.ascontiguousarray(p.dates).view(np.uint8))
    h.update("|".join(p.ids).encode())
    return h.hexdigest()


def disk_cached(p: Panel, name: str, version: int, fn: Callable[[], np.ndarray]) -> np.ndarray:
    """(T, N) float32 array cached under the PX group's own directory (memory map)."""
    path = ROOT / panel_key(p, version) / f"{name}.npy"
    if path.exists():
        return np.load(path, mmap_mode="r")
    a = np.asarray(fn(), dtype=np.float32)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{name}.{os.getpid()}.tmp.npy")
    np.save(tmp, a)
    try:
        os.replace(tmp, path)
    except OSError:
        tmp.unlink(missing_ok=True)
    return np.load(path, mmap_mode="r")


# --------------------------------------------------------------------------- calendar


def weekday(dates: np.ndarray) -> np.ndarray:
    """Monday = 0 ... Friday = 4 for datetime64[D] dates."""
    d = dates.astype("datetime64[D]").astype(np.int64)
    return ((d + 3) % 7).astype(np.int8)  # 1970-01-01 was a Thursday


def next_session_dates(dates: np.ndarray) -> np.ndarray:
    """The session after each row: the next row's date; for the last row the next weekday
    (the exchange calendar is published in advance, so this is known at the close)."""
    d = dates.astype("datetime64[D]")
    nxt = np.empty_like(d)
    nxt[:-1] = d[1:]
    one = np.timedelta64(1, "D")
    last = d[-1] + one
    while weekday(np.array([last]))[0] > 4:
        last = last + one
    nxt[-1] = last
    return nxt


def day_of_month_cat(dates: np.ndarray) -> np.ndarray:
    """Trading-day-of-month category of each session: 0-9 = the 1st-10th session of the month
    counted from its start; 10-19 = the last-10th last session counted from the end (when not
    within the first 10); 20 = the middle. Uses the month's full trading calendar."""
    d = dates.astype("datetime64[D]")
    m = d.astype("datetime64[M]")
    n = len(d)
    start_idx = np.zeros(n, dtype=np.int64)
    end_idx = np.zeros(n, dtype=np.int64)
    bounds = np.flatnonzero(np.r_[True, m[1:] != m[:-1], True])
    for a, b in zip(bounds[:-1], bounds[1:], strict=True):
        k = np.arange(b - a)
        start_idx[a:b] = k + 1
        end_idx[a:b] = (b - a) - k
    cat = np.full(n, 20, dtype=np.int8)
    tail = end_idx <= 10
    cat[tail] = (10 + end_idx[tail] - 1).astype(np.int8)
    head = start_idx <= 10
    cat[head] = (start_idx[head] - 1).astype(np.int8)
    return cat


def same_category_mean(x: np.ndarray, cat_row: np.ndarray, cat_next: np.ndarray, window: int,
                       skip: int, min_obs: int) -> np.ndarray:  # fmt: skip
    """Score at row t = mean of x over rows s in [t - skip - window + 1, t - skip] whose
    category ``cat_row[s]`` equals ``cat_next[t]`` (the category of the coming session).
    Rows up to t - skip only, so the score is known at the close of t."""
    from veyra.research import ops

    out = np.full(x.shape, np.nan)
    for k in np.unique(cat_next):
        xk = np.where((cat_row == k)[:, None], x, np.nan)
        mk = ops.delay(ops.ts_mean(xk, window, min_obs), skip)
        rows = cat_next == k
        out[rows] = mk[rows]
    return out
