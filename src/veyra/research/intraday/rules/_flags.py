"""Red flags of all kinds, with the days since the last different one (``+flag`` in ``Data.ev``), over year ends."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_events_more

from . import _more as M  # noqa: F401 - its events come first

HARMLESS = ("5.03", "5.05")


def _table():
    e = pl.scan_parquet(r3_events_more.OUT).filter(
        pl.col("kind").is_in(["+8k", "+nt", "+amend", "+mgmt"]) & (pl.col("session") < pl.date(2022, 1, 1)))  # fmt: skip
    k, tag = pl.col("kind"), pl.col("tag")
    out = []
    for name, q in {
        "4.01": (k == "+8k") & tag.str.contains("4.01", literal=True),
        "4.02": (k == "+8k") & tag.str.contains("4.02", literal=True),
        "3.01": (k == "+8k") & tag.str.contains("3.01", literal=True),
        "2.04": (k == "+8k") & tag.str.contains("2.04", literal=True),
        "nt": k == "+nt",
        "amend": (k == "+amend") & ~pl.col("flag"),
        "cfo": (k == "+mgmt") & (tag == "cfo"),
        "5.03": (k == "+8k") & tag.str.contains("5.03", literal=True),
        "5.05": (k == "+8k") & tag.str.contains("5.05", literal=True),
    }.items():
        out.append(e.filter(q).select("security_id", "session", "t", tag=pl.lit(name)))
    return pl.concat(out).collect().unique(["security_id", "session", "tag"]).sort("security_id", "session", "t", "tag")


def _add(D):
    if D.ev is None:
        return
    x = _table().join(pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id")
    x = x.sort("j", "session", "t", "tag")
    days, last = [], {}
    for j, s, tag in x.select("j", "session", "tag").iter_rows():
        soft = tag in HARMLESS
        g = [(s - v).days for (jj, k), v in last.items() if jj == j and k != tag and (k in HARMLESS) == soft]
        days.append(float(min(g)) if g else None)
        last = {k: v for k, v in last.items() if k[0] == j}
        last[(j, tag)] = s
    x = x.with_columns(x=pl.Series(days, dtype=pl.Float64), kind=pl.lit("+flag"), side=pl.lit(-1), value=pl.lit(None),
                       flag=pl.col("tag").is_in(list(HARMLESS)), ref=pl.col("tag"), day=pl.lit(None), y=pl.lit(None))  # fmt: skip
    x = x.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    x = x.select([pl.col(k).cast(v) for k, v in D.ev.schema.items()])
    D.ev = pl.concat([D.ev, x]).sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)
