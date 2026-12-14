"""Daily ideas, group FN: geography of sales (fundamental_alt.md SG1/SG2, market_relations.md
L2). Exposures are each firm's geographic revenue shares from its latest 10-K segment note,
mapped to countries/regions by hand-written rules (``_fn_geo``; no LLM) and dated from the
10-K's acceptance (15:30 rule). Grids fixed in ``GRID`` before evaluation (see ``fn_fund``).

- SG1/L2 ``geo_segment_mom``: sum over foreign classes of revenue share x the class ETF's
  return in excess of SPY over the last w sessions (country ETFs, VGK, AAXJ, ILF, EEM, ACWX
  for unknown abroad). ETF closes are known at the close the alpha trades (project
  convention: same-close execution). Domestic-only reporters score 0; firms without a
  geographic note are NaN.
- SG2 ``fx_sales_shock``: sum of revenue share x log change of the class currency against the
  dollar over the last w observations (FRED H.10 series, as published by each date through
  ``veyra.macro.asof``: the weekly H.10 release makes them up to a week stale).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.research.alphas.dx import _fn_data as D
from veyra.research.alphas.dx import _fn_geo as G

GRID: dict[str, dict] = {
    # SG1/L2: sessions of foreign ETF excess return
    "geo_segment_mom": {"param": "w", "values": (10, 21, 42), "base": 21},
    # SG2: observations (sessions) of currency change
    "fx_sales_shock": {"param": "w", "values": (32, 63, 126), "base": 63},
}


def _exposure_ids(p, c) -> tuple[np.ndarray, pl.DataFrame]:
    def build():
        e = G.exposures()
        return e.with_row_index("id")

    e = c.get("dx_fn_geo_expo", lambda: build())

    def f():
        df = e.select(
            "cik", "end", pl.col("id").cast(pl.Float64).alias("x"), pl.col("known").alias("avail")
        )
        return D.lay(p, df)[0]

    ids = c.get("dx_fn_geo_ids", lambda: D.cached(p, "geo_ids", f))
    return ids, e


def _matrix(e: pl.DataFrame, table: dict, fallback: dict) -> tuple[np.ndarray, list[str]]:
    """(n_filings, K) instrument weights: revenue share of each class spread over its
    instruments; domestic share 0."""
    keys: dict[str, int] = {}
    rows = []
    for cl, sh in zip(e["classes"].to_list(), e["shares"].to_list(), strict=True):
        w: dict[str, float] = {}
        for k, s in zip(cl, sh, strict=True):
            if k == "DOM":
                continue
            for inst, x in G.instrument_weights(k, table, fallback).items():
                w[inst] = w.get(inst, 0.0) + s * x
        rows.append(w)
        for inst in w:
            keys.setdefault(inst, len(keys))
    E = np.zeros((len(rows), len(keys)))
    for i, w in enumerate(rows):
        for inst, x in w.items():
            E[i, keys[inst]] = x
    return E, list(keys)


def _combine(ids: np.ndarray, E: np.ndarray, R: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """score[t, i] = E[ids[t, i]] . R[t] (NaN where no exposure or outside the universe)."""
    out = np.full(ids.shape, np.nan)
    Rz = np.nan_to_num(R)
    for t in range(ids.shape[0]):
        ok = np.isfinite(ids[t]) & mask[t]
        if ok.any():
            out[t, ok] = E[ids[t, ok].astype(np.int64)] @ Rz[t]
    return out


def geo_segment_mom(p, c, w: int) -> np.ndarray:
    ids, e = _exposure_ids(p, c)
    E, keys = c.get("dx_fn_geo_E_etf", lambda: _matrix(e, G.ETF, G.ETF_FALLBACK))
    r = c.get("dx_fn_geo_etf_ret", lambda: D.etf_returns(keys + ["SPY"], p.dates))
    lspy = np.log1p(np.nan_to_num(r["SPY"]))
    X = np.stack(
        [np.log1p(np.nan_to_num(r[k])) - lspy if k in r else np.zeros(len(p.dates)) for k in keys],
        axis=1,
    )
    R = np.cumsum(X, axis=0)
    R = R - np.vstack([np.zeros((w, R.shape[1])), R[:-w]])
    return _combine(ids, E, R, c.univ)


def _fx_changes(p, keys: list[str], w: int) -> np.ndarray:
    from veyra.macro import asof as A

    dates = pl.Series([d.item() for d in p.dates.astype("datetime64[D]")], dtype=pl.Date)
    cols = []
    for k in keys:
        sid, sign = G.FX_SERIES[k]
        ch = A.asof_change(sid, dates, periods=w, how="log")
        col = ch.get_column("change").cast(pl.Float64).fill_null(float("nan")).to_numpy()
        cols.append(sign * col)
    return np.stack(cols, axis=1)


def fx_sales_shock(p, c, w: int) -> np.ndarray:
    ids, e = _exposure_ids(p, c)
    E, keys = c.get("dx_fn_geo_E_fx", lambda: _matrix(e, G.FX, G.FX_FALLBACK))
    R = c.get(f"dx_fn_geo_fx_{w}", lambda: _fx_changes(p, keys, w))
    return _combine(ids, E, R, c.univ)


D.register(
    GRID, "SG1", "geo_segment_mom",
    "Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix "
    "(hand-mapped members) of share x the country/region ETF's return in excess of SPY over "
    "the last w sessions (merged with L2 foreign_ops_leadlag)",
    "1-3m", geo_segment_mom,
)  # fmt: skip

D.register(
    GRID, "SG2", "fx_sales_shock",
    "Currency shock to foreign sales: sum over the 10-K geographic revenue mix of share x the "
    "log change of that currency against the dollar (FRED H.10, as published) over the last "
    "w observations; up = the sales currencies strengthened",
    "1-6m", fx_sales_shock,
)  # fmt: skip
