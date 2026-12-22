"""The events of ``r4_holders`` in ``Data.ev`` (the look-ahead test sees them), and shares outstanding."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r4_holders

from . import _more as M
from . import ratio


def _add(D):
    if D.ev is None:
        return
    e = pl.read_parquet(r4_holders.OUT).filter(pl.col("ts").dt.year().is_between(D.year - 1, D.year))
    e = RD._on_session(e)
    # a lock-up end is dated midnight of its session: known since long before
    e = e.with_columns(t=pl.when(pl.col("kind") == "+lock").then(-600).otherwise("t"), day=pl.lit(None))
    e = e.join(pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id")
    e = e.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    e = e.select([pl.col(k).cast(v) for k, v in D.ev.schema.items()])
    D.ev = pl.concat([D.ev, e]).sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)


def outstanding(D):
    """(D, N) shares outstanding, from the previous session's market value and price."""
    return ratio(D.pre["mcap"], D.pre["pc"])


def normal(D):
    """(D, N) shares of a normal day."""
    return ratio(D.pre["adv"], D.pre["pc"])


ev = M.ev
