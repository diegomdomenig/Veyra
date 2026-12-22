"""Dated filings behind the round-4 supply rules (F216): which 8-Ks, notices and prospectuses a company has
had, with the session and minute they were public (from ``r3_events``' own tables), and what
``r4_filing_text`` read in them. Tables read here are static: rules may use a row only from its (session, t)."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_events_more
from veyra.research.intraday import r4_filing_text as T

from . import _calx as X


@lru_cache(maxsize=8)
def table(kind: str, item: str | None = None) -> pl.DataFrame:
    """security_id, ``s`` (session number), ``t``, ``tag``, ``ref`` of every event of ``kind`` to 2021."""
    f = r3_events_more.OUT if kind.startswith("+") else RD.EVENTS
    e = pl.scan_parquet(f).filter(pl.col("kind") == kind, pl.col("session").dt.year() <= 2021)
    if item:
        e = e.filter(pl.col("tag").str.contains(item, literal=True))
    e = e.select("security_id", "session", "t", "tag", "ref").collect()
    s = np.searchsorted(X.sessions(), e["session"].to_numpy().astype("datetime64[D]"))
    return e.with_columns(s=pl.Series(s.astype(np.int64))).drop("session").sort("s", "t")


def since(D, e: pl.DataFrame, today=None) -> np.ndarray:
    """(D, N) sessions since the last row of ``e`` before each session (10**6: none). ``today``: rows of the
    session itself up to that minute count too (0)."""
    pos, a = X.ids(D), int(X.where(D)[0])
    j = np.array([pos.get(q, -1) for q in e["security_id"]], np.int64)
    s, t = e["s"].to_numpy(), e["t"].to_numpy()
    at = s if today is None else np.where(t <= today, s, s + 1)
    first = at + 1 if today is None else at  # from this session on the row may be used
    k = (j >= 0) & (first < a + D.D)
    last = np.full((D.D, D.N), -(10**6), np.int64)
    np.maximum.at(last, (np.maximum(first[k] - a, 0), j[k]), s[k])
    last = np.maximum.accumulate(last, axis=0)
    return np.minimum(np.arange(D.D)[:, None] + a - last, 10**6)


@lru_cache(maxsize=1)
def prices() -> pl.DataFrame:
    x = pl.read_parquet(T.OUT / "offer_prices.parquet").filter(pl.col("price").is_not_null(), ~pl.col("atm"))
    return x.select(ref="accn", offer="price")


@lru_cache(maxsize=8)
def texts(flag: str, without: str | None = None) -> pl.DataFrame:
    """8-Ks whose text has ``flag`` (and not ``without``), as :func:`table`."""
    x = pl.read_parquet(T.OUT / "eightk_flags.parquet").filter(pl.col(flag))
    if without:
        x = x.filter(~pl.col(without))
    return table("8-K").join(x.select("accn", "asr_usd"), left_on="ref", right_on="accn")
