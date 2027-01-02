"""The state at 15:45 on the research panel's grid: what a daily idea of the closing auction knows
of the session it trades in (docs/lab/open_close.md).

Orders for the closing auction must be in before 15:50, so the lab's ideas decide at 15:45 (12:45 on
an early close), not at 15:30 as the older alphas do. ``snapshot`` has the state at 15:30 and stays
as it is; these are the same fields 15 minutes later, by the same formulas (``snapshot.derive``),
from ``veyra.intraday.preclose``:

- as traded: ``last_1545``, ``high_1545``, ``low_1545``, ``vwap_1545``, ``volume_1545``,
  ``trades_1545``, ``n_minutes_1545``;
- ``r_1545`` (close of t-1 to 15:45 of t, with splits and dividends), ``logp_1545``, ``r_id_1545``
  (open to 15:45) and ``q_1545`` (the price over the close of t, which gives the close away).

NaN where a stock has no regular trade before 15:45. Kept on disk as ``opening`` keeps its arrays.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import numpy as np
import polars as pl

from veyra.intraday import preclose as PC
from veyra.research import opening, snapshot
from veyra.research.panel import Panel

RAW = PC.FIELDS
DERIVED = tuple(k.replace("1530", "1545") for k in snapshot.DERIVED)
FIELDS = RAW + DERIVED


def derive(p: Panel, raw: Mapping[str, np.ndarray]) -> dict[str, np.ndarray]:
    """``DERIVED`` from ``last_1545`` and the panel."""
    got = snapshot.derive(p, {"last_1530": raw["last_1545"]})
    return {k.replace("1530", "1545"): v for k, v in got.items()}


def _snapshot(p: Panel, df: pl.DataFrame | None = None) -> dict[str, np.ndarray]:
    if df is None:
        df = PC.scan().filter(opening._mine(p)).select("security_id", "session_date", *RAW).collect()
    raw = opening._grid(p, df.filter(pl.col("last_1545") > 0), RAW)
    return raw | derive(p, raw)


def snapshot_arrays(p: Panel) -> dict[str, np.ndarray]:
    """``FIELDS`` on the panel's grid."""
    files = PC.files() if opening._on_disk(p) else ()
    return opening._kept(p, "session1545", files, FIELDS, lambda: _snapshot(p))


def etf_series(
    p: Panel, ids: Mapping[str, str] | Sequence[str] | None = None
) -> dict[str, dict[str, np.ndarray]]:
    """The ETFs at 15:45 on the panel's sessions: ``snapshot.etf_series`` (which has the arguments, the
    fields of 15:30 and the whole day's ``ret``, ``close`` and ``open``) with ``RAW`` and
    ``DERIVED`` but the log price: {label: {field: (T,) float64}}."""
    if ids is None:
        ids = snapshot.etf_ids()
    elif not isinstance(ids, Mapping):
        ids = {s: s for s in ids}
    sel = pl.col("security_id").is_in(pl.Series(sorted(set(ids.values())), dtype=pl.String).implode())
    df = PC.scan().filter(sel & pl.col("session_date").is_between(*opening._span(p)))
    df = df.filter(pl.col("last_1545") > 0).select("security_id", "session_date", *RAW).collect()
    df = df.join(snapshot._session_frame(p.dates), on="session_date")
    out = snapshot.etf_series(p, ids)
    for label, sid in ids.items():
        s, o = df.filter(pl.col("security_id") == sid), out[label]
        for c in RAW:
            o[c] = np.full(p.T, np.nan)
            o[c][s["_t"].to_numpy()] = s[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
        with np.errstate(divide="ignore", invalid="ignore"):
            o["q_1545"] = np.where(o["close"] > 0, o["last_1545"] / o["close"], np.nan)
            o["r_1545"] = (1.0 + o["ret"]) * o["q_1545"] - 1.0
            o["r_id_1545"] = np.where(o["open"] > 0, o["last_1545"] / o["open"] - 1.0, np.nan)
    return out
