"""Broker actions before the open with weights of 2012-2017 (``r4_weights.brokers``)."""

import numpy as np
import polars as pl

from veyra.research.intraday import r4_calls

from . import _events as E
from . import _ratings as A
from . import ratio

WEIGHTS = r4_calls.ROOT / "broker_weights.parquet"


def actions(D):
    """``d``, ``j``, ``act`` (``up``, ``down``, ``raise``, ``cut``), ``broker``: items known by 09:25 since the last close."""
    e = A.items(D).filter((pl.col("t") <= -5) & (pl.col("broker") != ""))
    d, j, new, old, ref0 = E.cols(e, "d", "j", "pt_new", "pt0", "ref0")
    ch = ratio(new, old) - 1 - (ratio(D.pre["ref"][d, j], ref0) - 1)
    ch = pl.Series(np.where(np.isfinite(ch) & (np.abs(ch) < 2), ch, 0.0))
    act = pl.when(pl.col("side") > 0).then(pl.lit("up")).when(pl.col("side") < 0).then(pl.lit("down")).when(
        ch >= 0.10).then(pl.lit("raise")).when(ch <= -0.10).then(pl.lit("cut"))  # fmt: skip
    e = e.with_columns(act=act, ch=ch).drop_nulls("act")
    return e.unique(["d", "j", "broker"], keep="first", maintain_order=True).select("d", "j", "t", "act", "broker", "ch")


def score(D, only=None, shuffle=False, change=0.0):
    """(D, N) sum of the weights of the session's actions."""
    w = pl.read_parquet(WEIGHTS).select("act", "broker", "w", "m")
    if shuffle:  # each broker gets the record of another
        r = np.random.default_rng(0)
        w = pl.concat([g.with_columns(w=pl.Series(r.permutation(g["w"].to_numpy()))) for _, g in
                       w.sort("act", "broker").group_by("act", maintain_order=True)])  # fmt: skip
    e = actions(D)
    if only:
        e = e.filter(pl.col("act").is_in(list(only)) & (pl.col("ch").abs() >= change))
    e = e.join(w, on=["act", "broker"], how="left").with_columns(pl.col("w").fill_null(0.0))
    s = np.zeros((D.D, D.N))
    d, j, v = E.cols(e, "d", "j", "w")
    np.add.at(s, (d, j), v)
    return np.where(D.top(2000), s, 0.0)
