"""Shared plumbing for the EV group of daily-idea alphas (``dx/ev_*.py``): events, filings,
earnings, analysts, news, insiders (docs/daily_ideas/fundamental_alt.md).

- :func:`cached` keeps a (T, N) float32 array on disk under
  ``<research dir>/dx_ev/<key>/<name>.npy`` (``_cache.key``: the panel's content, the input
  tables and the group's code), so evaluation workers build each heavy event panel once;
- :func:`rows` / :func:`cols` / :func:`scatter` lay long event tables on the panel grid;
- :func:`decay` / :func:`hold` turn event panels into held scores;
- :func:`grid` registers one idea's robustness grid (3 parameter values x rank / z).

Point in time: every event table carries ``known``, the first session a 15:30 ET decision can
use it; an event is placed on the first panel session on or after ``known`` and the alpha's
row t is used at the close of t.
"""

from __future__ import annotations

import os
import time
from collections.abc import Callable

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research import panel as P
from veyra.research.alphas.base import alpha
from veyra.research.alphas.dx import _cache as K
from veyra.research.panel import Panel

ROOT = P.research_dir() / "dx_ev"  # per universe (data/research for the top 1000)
FAMILY = "D"


# --------------------------------------------------------------------------- disk cache


def _key(p: Panel, group: str = "ev") -> str:
    return K.key(p, group)


def cached(p: Panel, name: str, fn: Callable[[], np.ndarray], root=None,
           group: str = "ev") -> np.ndarray:  # fmt: skip
    """``fn()`` as a float32 (T, N) array (or stack), kept on disk per panel under ``root``
    (default ``ROOT``) in the folder of ``group``'s key; read back as a float64 copy."""
    path = (root or ROOT) / _key(p, group) / f"{name}.npy"
    if not path.exists():
        a = np.asarray(fn(), dtype=np.float32)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f"{name}.{os.getpid()}.tmp.npy")
        np.save(tmp, a)
        if path.exists():  # another worker wrote it meanwhile: keep theirs
            tmp.unlink(missing_ok=True)
        else:
            try:
                os.replace(tmp, path)
            except OSError:
                tmp.unlink(missing_ok=True)
    # Windows: a file being replaced by another process is briefly unreadable
    for _ in range(120):
        try:
            return np.load(path).astype(np.float64)
        except (PermissionError, FileNotFoundError, ValueError, OSError):
            time.sleep(0.5)
    return np.load(path).astype(np.float64)


def require_through(df: pl.DataFrame, col: str, p: Panel, what: str,
                    slack_days: int = 10) -> pl.DataFrame:  # fmt: skip
    """``df`` when its ``col`` (date or datetime) reaches the panel's last session within
    ``slack_days``; raises otherwise. Tables built by other research rounds carry no date
    range in their names: one that stops before the panel would leave its alphas silently
    empty from its end on, so it must be rebuilt first."""
    last = df[col].max() if df.height else None
    end = p.dates[-1].astype("datetime64[D]")
    if last is None or np.datetime64(str(last)[:10], "D") < end - np.timedelta64(slack_days, "D"):
        raise RuntimeError(f"{what} ends {str(last)[:10]}, before the panel's last session "
                           f"{end}: rebuild it to cover the panel")  # fmt: skip
    return df


# --------------------------------------------------------------------------- grid placement


def rows(p: Panel, dates) -> np.ndarray:
    """Panel row of the first session on or after each date (T when after the panel)."""
    d = np.asarray(dates).astype("datetime64[D]")
    return np.searchsorted(p.dates.astype("datetime64[D]"), d, side="left")


def date_of(p: Panel, r: np.ndarray) -> np.ndarray:
    return p.dates.astype("datetime64[D]")[np.clip(r, 0, p.T - 1)]


def cols(p: Panel, sids) -> np.ndarray:
    """Panel column of each security id (-1 when not in the panel)."""
    pos = {s: i for i, s in enumerate(p.ids)}
    return np.array([pos.get(s, -1) for s in sids], dtype=np.int64)


def scatter(p: Panel, r: np.ndarray, c: np.ndarray, v: np.ndarray | float = 1.0,
            how: str = "sum") -> np.ndarray:  # fmt: skip
    """(T, N) zeros with ``v`` placed at (r, c); duplicates summed (``how="sum"``), the
    largest kept (``"max"``), or the last in order kept (``"last"``)."""
    out = np.zeros((p.T, p.N))
    v = np.broadcast_to(np.asarray(v, dtype=np.float64), r.shape)
    ok = (r >= 0) & (r < p.T) & (c >= 0) & np.isfinite(v)
    r, c, v = r[ok], c[ok], v[ok]
    if how == "sum":
        np.add.at(out, (r, c), v)
    elif how == "max":
        out[:] = -np.inf
        np.maximum.at(out, (r, c), v)
        out[~np.isfinite(out)] = 0.0
    elif how == "last":
        out[r, c] = v
    else:
        raise ValueError(how)
    return out


def scatter_nan(p: Panel, r: np.ndarray, c: np.ndarray, v: np.ndarray) -> np.ndarray:
    """(T, N) NaN with ``v`` placed at (r, c) (the last of duplicates wins)."""
    out = np.full((p.T, p.N), np.nan)
    ok = (r >= 0) & (r < p.T) & (c >= 0) & np.isfinite(v)
    out[r[ok], c[ok]] = v[ok]
    return out


def bars(p: Panel, x: np.ndarray) -> np.ndarray:
    """x where the security has a bar that session, NaN elsewhere."""
    return np.where(np.isfinite(p.ret), x, np.nan)


# --------------------------------------------------------------------------- holding


def decay(e: np.ndarray, h: int) -> np.ndarray:
    """Linear decay of event weights over ``h`` sessions: row t gets
    sum_{a=0}^{h-1} e[t-a] * (1 - a/h). Rows are sessions of the panel (not of the security),
    so a gap in trading still ages the event."""
    e = np.nan_to_num(e)
    T = e.shape[0]
    k = np.arange(T, dtype=np.float64)[:, None]
    c0 = np.cumsum(e, axis=0, dtype=np.float64)
    c1 = np.cumsum(e * k, axis=0, dtype=np.float64)

    def win(c):
        out = c.copy()
        out[h:] -= c[:-h]
        return out

    w0, w1 = win(c0), win(c1)
    out = w0 - (k * w0 - w1) / h
    out[np.abs(out) < 1e-12] = 0.0
    return out


def box(e: np.ndarray, h: int) -> np.ndarray:
    """Sum of event weights over the last ``h`` sessions (rows t-h+1..t)."""
    c = np.cumsum(np.nan_to_num(e), axis=0, dtype=np.float64)
    out = c.copy()
    out[h:] -= c[:-h]
    out[np.abs(out) < 1e-12] = 0.0
    return out


def hold(v: np.ndarray, h: int) -> np.ndarray:
    """Hold the latest value (NaN = no new value) for ``h`` sessions after it appears, 0 once
    it is older; a newer value replaces it."""
    return np.nan_to_num(ops.ffill(np.asarray(v, dtype=np.float64), h - 1))


def ewsum(x: np.ndarray, hl: float, cap: int | None = None) -> np.ndarray:
    """Exponentially decayed sum along rows: s_t = 0.5^(1/hl) s_{t-1} + x_t (NaN as 0).
    With ``cap``, the kernel is cut after ``cap`` rows: row t sums rows t-cap+1..t only
    (s_t - 0.5^(cap/hl) s_{t-cap}; values under 1e-12 in size set to 0)."""
    a = 0.5 ** (1.0 / hl)
    x = np.nan_to_num(x)
    out = np.empty_like(x, dtype=np.float64)
    s = np.zeros(x.shape[1])
    for t in range(x.shape[0]):
        s = a * s + x[t]
        out[t] = s
    if cap is not None and cap < x.shape[0]:
        full = out.copy()
        out[cap:] -= a**cap * full[:-cap]
        out[np.abs(out) < 1e-12] = 0.0
    return out


# --------------------------------------------------------------------------- registration


def grid(
    idea_name: str, idea: str, description: str, param: str, values: tuple, base,
    build: Callable[[Panel, object, object], np.ndarray], horizon: str = "",
    neutral: str = "industry+style", fmt: Callable[[object], str] = str,
) -> dict[str, tuple]:  # fmt: skip
    """Register ``dx_<idea_name>`` (``base`` value, rank) and ``dx_<idea_name>__<param><v>_<tr>``
    for every other (value, transform) cell of ``values`` x (rank, z): six alphas. ``build(p,
    ctx, value)`` returns the raw (T, N) score. Returns {alpha name: (value, transform)}."""
    assert base in values
    out = {}
    for v in values:
        for tr in ("rank", "z"):
            name = f"dx_{idea_name}" if (v == base and tr == "rank") else \
                f"dx_{idea_name}__{param}{fmt(v)}_{tr}"  # fmt: skip
            desc = f"{description} [{param}={fmt(v)}, {tr}]"

            def fn(p, c, v=v):
                return build(p, c, v)

            alpha(name, FAMILY, idea, desc, neutral=neutral, horizon=horizon,
                  transform=tr)(fn)  # fmt: skip
            out[name] = (v, tr)
    return out


GRIDS: dict[str, dict] = {}  # idea id -> {"name", "param", "values", "base", "cells"}


def register(idea: str, idea_name: str, description: str, param: str, values: tuple, base,
             build, horizon: str = "", neutral: str = "industry+style",
             fmt: Callable[[object], str] = str) -> None:  # fmt: skip
    cells = grid(idea_name, idea, description, param, values, base, build, horizon, neutral, fmt)
    GRIDS[idea] = {"name": idea_name, "param": param, "values": values, "base": base,
                   "cells": cells, "neutral": neutral}  # fmt: skip


# --------------------------------------------------------------------------- securities


def resid_events(x: np.ndarray, reg: np.ndarray, mask: np.ndarray, min_n: int = 5) -> np.ndarray:
    """``x`` with the part explained by ``reg`` removed on the names where ``x`` is non-zero
    only: per session, a no-intercept least-squares slope of x on reg - (mean of reg over
    ``mask``) is fitted on those names and subtracted there. Other names in ``mask`` get 0,
    names outside ``mask`` NaN. (Residualising a sparse score over the whole universe would
    hand every non-event name a small multiple of ``reg``, which a rank transform turns into
    a dense bet on ``reg``.) Sessions with fewer than ``min_n`` such names keep x as is."""
    m = mask & np.isfinite(reg)
    with np.errstate(invalid="ignore"):
        mu = np.nanmean(np.where(m, reg, np.nan), axis=1, keepdims=True)
    rc = reg - mu
    xv = np.where(mask, np.nan_to_num(x), np.nan)
    out = np.where(mask, 0.0, np.nan)
    ev = m & (np.nan_to_num(x) != 0)
    for t in np.flatnonzero(ev.any(axis=1)):
        o = ev[t]
        if o.sum() < min_n:
            out[t, o] = xv[t, o]
            continue
        a = rc[t, o]
        den = a @ a
        b = (a @ xv[t, o]) / den if den > 0 else 0.0
        out[t, o] = xv[t, o] - b * a
    return out


def with_security(df: pl.DataFrame, cik_col: str = "cik") -> pl.DataFrame:
    """Rows of ``df`` (``cik_col``, ``known``) mapped to securities through the CIK history
    (``veyra.sec.insider.with_security``: the CIK counts for a security only inside its
    bounds, which handles reorganisations and ticker reuse)."""
    from veyra.sec import insider as INS

    d = df.rename({cik_col: "issuer_cik"}) if cik_col != "issuer_cik" else df
    out = INS.with_security(d)
    return out.rename({"issuer_cik": cik_col}) if cik_col != "issuer_cik" else out


def ny_session(p: Panel, ts_ny: np.ndarray, cutoff_min: int | None = None) -> np.ndarray:
    """Row of the first session a decision at the cutoff can use a timestamp given as naive
    New York datetime64: the same day if before that day's cutoff (15:30, 12:30 on an early
    close: ``nyse_calendar.cutoff_minutes``; ``cutoff_min`` fixes one for every day) and the
    day is a session, else the next session."""
    from veyra.qa.nyse_calendar import cutoff_minutes

    t = np.asarray(ts_ny).astype("datetime64[m]")
    day = t.astype("datetime64[D]")
    mins = (t - day.astype("datetime64[m]")).astype(np.int64)
    cut = cutoff_minutes(day) if cutoff_min is None else cutoff_min
    d = np.where(mins < cut, day, day + np.timedelta64(1, "D"))
    return rows(p, d)
