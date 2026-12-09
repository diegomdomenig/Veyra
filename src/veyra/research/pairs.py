"""Cointegrated pairs within industries, re-formed at every universe formation date.

Formation, at the close of formation date f (data up to f only):
- Candidates are the members chosen at f (tradable the next month), one line per company,
  grouped by 2-digit SIC as of f. Two lines of one company (same CIK) are never paired.
- Over the last ``window`` sessions, pairs whose daily returns correlate at least
  ``min_corr`` get an Engle-Granger test: regress one log total-return index on the other,
  log p_y = alpha + beta log p_x + e, then an ADF regression without lags on e. Both
  directions are tried; the one with the lower ADF t-statistic is kept.
- A pair qualifies with an ADF t-statistic of at most ``adf_max``, a half-life of the
  spread within ``half_life`` sessions and a hedge ratio within ``beta_range``. The best
  ``n_pairs`` by t-statistic are taken, each stock in at most ``max_per_stock`` pairs.

Trading, at each close of the following month, with z = e_t / sd(e) from formation:
- open: short the spread (short y, long beta of x) when z > z_open, long it when z < -z_open;
- close when |z| < z_close, or stop out when |z| > z_stop (no re-entry until the next
  formation);
- a pair whose leg is not a member that day, or has no price, is closed.
A pair formed again keeps its open position under the new estimates; a pair dropped at
formation is closed when the new month starts.

Each open pair holds 1 / (1 + beta) of capital in y and beta / (1 + beta) in x, scaled by
1 / max(open pairs, ``min_pairs``).
"""

from __future__ import annotations

import logging
from dataclasses import asdict, dataclass

import numpy as np

from veyra.research.panel import Panel

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class Params:
    window: int = 252
    min_corr: float = 0.5
    adf_max: float = -3.34  # Engle-Granger 5% critical value, two variables with a constant
    half_life: tuple[float, float] = (3.0, 40.0)
    beta_range: tuple[float, float] = (0.2, 5.0)
    n_pairs: int = 100
    max_per_stock: int = 2
    z_open: float = 2.0
    z_close: float = 0.5
    z_stop: float = 4.0
    min_pairs: int = 20
    min_obs: int = 240  # prices needed in the formation window

    def describe(self) -> dict:
        return asdict(self)


def _ffill(a: np.ndarray) -> np.ndarray:
    """Forward-fill NaNs down each column (leading NaNs stay)."""
    idx = np.where(np.isfinite(a), np.arange(a.shape[0])[:, None], 0)
    np.maximum.accumulate(idx, axis=0, out=idx)
    out = a[idx, np.arange(a.shape[1])]
    return out


def engle_granger(y: np.ndarray, x: np.ndarray) -> dict[str, np.ndarray]:
    """Vectorized Engle-Granger: columns of y regressed on the same columns of x."""
    W = y.shape[0]
    xm, ym = x.mean(axis=0), y.mean(axis=0)
    vx = ((x - xm) ** 2).sum(axis=0)
    beta = ((x - xm) * (y - ym)).sum(axis=0) / np.where(vx > 0, vx, np.nan)
    alpha = ym - beta * xm
    e = y - alpha - beta * x
    de, el = e[1:] - e[:-1], e[:-1]
    elm, dem = el.mean(axis=0), de.mean(axis=0)
    vel = ((el - elm) ** 2).sum(axis=0)
    gamma = ((el - elm) * (de - dem)).sum(axis=0) / np.where(vel > 0, vel, np.nan)
    c = dem - gamma * elm
    u = de - c - gamma * el
    s2 = (u**2).sum(axis=0) / (W - 1 - 2)
    tstat = gamma / np.sqrt(s2 / vel)
    with np.errstate(divide="ignore", invalid="ignore"):
        hl = np.where(gamma < 0, -np.log(2) / np.log1p(gamma), np.inf)
    return {"alpha": alpha, "beta": beta, "sd": e.std(axis=0), "t": tstat, "hl": hl}


def form(p: Panel, f: int, params: Params = Params()) -> list[dict]:
    """Pairs chosen at the close of row f, for trading from row f + 1."""
    if f + 1 >= p.T:
        return []
    cand = np.flatnonzero(p.primary[f + 1] & (p.sic2[f + 1] >= 0))
    lo = f - params.window + 1
    if lo < 0:
        return []
    L = p.logp[lo : f + 1]
    R = p.ret[lo + 1 : f + 1]
    found = []
    sic = p.sic2[f + 1]
    for g in np.unique(sic[cand]):
        idx = cand[sic[cand] == g]
        idx = idx[np.isfinite(L[:, idx]).sum(axis=0) >= params.min_obs]
        if len(idx) < 2:
            continue
        Lg = _ffill(L[:, idx])
        keep = np.isfinite(Lg).all(axis=0)
        idx, Lg = idx[keep], Lg[:, keep]
        if len(idx) < 2:
            continue
        Rg = np.nan_to_num(R[:, idx])
        with np.errstate(invalid="ignore", divide="ignore"):
            C = np.corrcoef(Rg, rowvar=False)
        a, b = np.triu_indices(len(idx), k=1)
        with np.errstate(invalid="ignore"):
            sel = C[a, b] >= params.min_corr
        a, b = a[sel], b[sel]
        ciks = [p.cik[i] for i in idx]
        diff = np.array(
            [ciks[i] is None or ciks[i] != ciks[j] for i, j in zip(a, b, strict=True)], dtype=bool
        )
        a, b = a[diff], b[diff]
        if len(a) == 0:
            continue
        # Both directions; keep the more stationary residual.
        ab = engle_granger(Lg[:, a], Lg[:, b])
        ba = engle_granger(Lg[:, b], Lg[:, a])
        flip = ba["t"] < ab["t"]
        r = {k: np.where(flip, ba[k], ab[k]) for k in ab}
        ys, xs = np.where(flip, b, a), np.where(flip, a, b)
        with np.errstate(invalid="ignore"):
            good = (
                (r["t"] <= params.adf_max)
                & (r["hl"] >= params.half_life[0])
                & (r["hl"] <= params.half_life[1])
                & (r["beta"] >= params.beta_range[0])
                & (r["beta"] <= params.beta_range[1])
                & (r["sd"] > 0)
            )
        for k in np.flatnonzero(good):
            found.append(
                {
                    "y": int(idx[ys[k]]),
                    "x": int(idx[xs[k]]),
                    "alpha": float(r["alpha"][k]),
                    "beta": float(r["beta"][k]),
                    "sd": float(r["sd"][k]),
                    "t": float(r["t"][k]),
                    "hl": float(r["hl"][k]),
                    "corr": float(C[a[k], b[k]]),
                    "sic2": int(g),
                }
            )
    ok = found
    ok.sort(key=lambda c: (c["t"], c["y"], c["x"]))
    used: dict[int, int] = {}
    chosen = []
    for c in ok:
        if (
            used.get(c["y"], 0) >= params.max_per_stock
            or used.get(c["x"], 0) >= params.max_per_stock
        ):
            continue
        chosen.append(c)
        used[c["y"]] = used.get(c["y"], 0) + 1
        used[c["x"]] = used.get(c["x"], 0) + 1
        if len(chosen) == params.n_pairs:
            break
    return chosen


def weights(
    p: Panel, params: Params = Params(), start_row: int | None = None, end_row: int | None = None
) -> tuple[np.ndarray, dict]:
    """Target weights (T, N) and formation statistics."""
    end = p.T - 1 if end_row is None else end_row
    start = start_row or 0
    forms = [f for f in np.flatnonzero(p.formation) if f >= params.window - 1 and f < end]
    Wt = np.zeros((p.T, p.N))
    # Open positions: unordered pair -> direction of (y - beta x) under the current estimates.
    state: dict[tuple[int, int], int] = {}
    n_formed = []
    for k, f in enumerate(forms):
        chosen = form(p, f, params)
        n_formed.append(len(chosen))
        first = f + 1
        last = forms[k + 1] if k + 1 < len(forms) else end
        new_state = {}
        for c in chosen:
            key = (min(c["y"], c["x"]), max(c["y"], c["x"]))
            if key in state:
                d = state[key]  # stored for y = key[0]
                new_state[key] = d if c["y"] == key[0] else -d
        state = {}
        if not chosen:
            continue
        ys = np.array([c["y"] for c in chosen])
        xs = np.array([c["x"] for c in chosen])
        alpha = np.array([c["alpha"] for c in chosen])
        beta = np.array([c["beta"] for c in chosen])
        sd = np.array([c["sd"] for c in chosen])
        keys = [(min(y, x), max(y, x)) for y, x in zip(ys, xs, strict=True)]
        d = np.array([new_state.get(kk, 0) for kk in keys], dtype=np.int8)
        stopped = np.zeros(len(chosen), dtype=bool)
        for t in range(first, last + 1):
            ly, lx = p.logp[t, ys], p.logp[t, xs]
            live = p.primary[t, ys] & p.primary[t, xs] & np.isfinite(ly) & np.isfinite(lx)
            z = np.where(live, (ly - alpha - beta * lx) / sd, np.nan)
            d[~live] = 0
            with np.errstate(invalid="ignore"):
                stop = live & (d != 0) & (np.abs(z) > params.z_stop)
                stopped |= stop
                d[stop] = 0
                d[(d == 1) & (z > -params.z_close)] = 0
                d[(d == -1) & (z < params.z_close)] = 0
                can = live & ~stopped & (d == 0)
                d[can & (z > params.z_open)] = -1
                d[can & (z < -params.z_open)] = 1
            if t >= start and d.any():
                scale = 1.0 / max(int((d != 0).sum()), params.min_pairs)
                wy = d / (1 + beta) * scale
                wx = -d * beta / (1 + beta) * scale
                np.add.at(Wt[t], ys, wy)
                np.add.at(Wt[t], xs, wx)
        state = {
            kk: (int(dd) if kk[0] == y else -int(dd))
            for kk, dd, y in zip(keys, d, ys, strict=True)
            if dd
        }
    info = {"mean_pairs_formed": float(np.mean(n_formed)) if n_formed else 0.0}
    return Wt, info
