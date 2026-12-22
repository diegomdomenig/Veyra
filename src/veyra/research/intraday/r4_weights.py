"""Weights of the event labels of ``rules._score``: each label bought in the closing auction after it and held four
sessions, sector hedged, 2012-2017; the mean times 1 - 1/t^2, zero below |t| of 1 (t by session)."""

from __future__ import annotations

import gc
import logging
from datetime import date

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday.rules import Spec, to_sector
from veyra.research.intraday.rules import _events as E
from veyra.research.intraday.rules import _score as S

log = logging.getLogger(__name__)
SPEC = Spec(entry="moc", exit="close", days=4)
CUT = 370
LAST = date(2017, 12, 22)  # held four sessions: every exit is in 2017


def build() -> None:
    parts, tr = [], []
    for y in range(2012, 2018):
        D = RD.load(y)
        x = S.labels(D).with_columns(at=pl.col("d") + (pl.col("t") > CUT).cast(pl.Int64)).filter(pl.col("at") < D.D)
        d, j = E.cols(x, "at", "j")
        k = D.pre["member"][d, j]
        x, d, j = x.filter(pl.Series(k)), d[k], j[k]
        parts.append(pl.DataFrame({"security_id": D.ids[j].astype(str), "session": D.dates[d], "label": x["label"]}))
        u = np.unique(np.column_stack([d, j]), axis=0)
        tr.append(to_sector(D, D.frame(u[:, 0], u[:, 1], CUT, np.ones(len(u)))))
        log.info("%d: %d labels on %d name-sessions", y, x.height, len(u))
        del D
        gc.collect()
    r = r3.run(pl.concat(tr), SPEC, "ex", "labels").trades.select("security_id", "session", "gross")
    x = pl.concat(parts).with_columns(pl.col("session").cast(pl.Date)).join(
        r.with_columns(pl.col("session").cast(pl.Date)), on=["security_id", "session"])  # fmt: skip
    x = x.filter(pl.col("session") < LAST)
    m = x.group_by("label").agg(n=pl.len(), mean=pl.col("gross").mean())
    # t: sums by session, holding periods of four sessions overlap
    e = x.join(m.select("label", "mean"), on="label").with_columns(e=pl.col("gross") - pl.col("mean"))
    b = e.with_columns(b=pl.col("session").dt.epoch("d") // 7).group_by("label", "b").agg(pl.col("e").sum())
    se = b.group_by("label").agg(se=(pl.col("e") ** 2).sum().sqrt())
    m = m.join(se, on="label").with_columns(t_stat=pl.col("mean") * pl.col("n") / pl.col("se"))
    ok = (pl.col("t_stat").abs() >= 1) & (pl.col("n") >= 50)
    m = m.with_columns(w=pl.when(ok).then(pl.col("mean") * (1 - 1 / pl.col("t_stat") ** 2)).otherwise(0.0))
    write_parquet_atomic(m.sort("t_stat"), S.WEIGHTS)
    for q in m.sort("t_stat").iter_rows(named=True):
        log.info("%-26s n %6d mean %6.1f t %5.1f weight %6.1f", q["label"], q["n"], q["mean"] * 1e4, q["t_stat"], q["w"] * 1e4)


def brokers() -> None:
    """``r4/broker_weights.parquet``: the mean from the opening auction to the next close after each broker's action
    (upgrade, downgrade, target raised or cut by over 10% beyond the stock's own move), 2012-2017, shrunk towards
    the action's mean with the weight of 100 items."""
    from veyra.research.intraday.rules import _brokers as K

    parts, tr = [], []
    for y in range(2012, 2018):
        D = RD.load(y)
        x = K.actions(D)
        d, j = E.cols(x, "d", "j")
        k = D.pre["member"][d, j]
        x, d, j = x.filter(pl.Series(k)), d[k], j[k]
        parts.append(x.select("act", "broker").with_columns(
            security_id=pl.Series(D.ids[j].astype(str)), session=pl.Series(D.dates[d]).cast(pl.Date)))  # fmt: skip
        u = np.unique(np.column_stack([d, j]), axis=0)
        tr.append(to_sector(D, D.frame(u[:, 0], u[:, 1], -5, np.ones(len(u)))))
        del D
        gc.collect()
    r = r3.run(pl.concat(tr), Spec(entry="moo", exit="close", days=1), "ex", "brokers").trades
    r = r.select("security_id", pl.col("session").cast(pl.Date), "gross")
    x = pl.concat(parts).join(r, on=["security_id", "session"]).filter(pl.col("session") < LAST)
    a = x.group_by("act").agg(m=pl.col("gross").mean(), na=pl.len())
    b = x.group_by("act", "broker").agg(mb=pl.col("gross").mean(), n=pl.len()).join(a, on="act")
    b = b.with_columns(w=(pl.col("mb") * pl.col("n") + 100 * pl.col("m")) / (pl.col("n") + 100))
    write_parquet_atomic(b.sort("act", "broker"), K.WEIGHTS)
    log.info("brokers: %s; %d broker-actions", a.with_columns(pl.col("m") * 1e4).rows(), b.height)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
    brokers()
