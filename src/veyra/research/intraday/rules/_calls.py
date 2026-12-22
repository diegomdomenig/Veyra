"""Results calls by their start time (``r4_calls``) as events of the year.

``+call``: ``session`` is the one the call belongs to (previous 16:00 to 16:00), ``x`` its start in minutes
after 09:30 of that session and ``t`` the minute the release text was public; ``flag``: the 8-K itself was
in before the call; ``tag``: zone letter and where the day comes from; ``value``: how many of the last
four releases had a call. ``+nocall``: a release whose text speaks of none (``value`` the same, ``y`` how many
releases that counts). Both go into ``Data.ev`` when a year is loaded, so the look-ahead test sees them."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3, r4_calls
from veyra.research.intraday import r3_data as RD

from . import _events as E
from . import _more as M


def _on(x, col):
    """``session`` and minutes ``m`` after its 09:30 of the New York wall-clock time ``col``."""
    cal = r3.calendar().select(session="date").with_columns(
        end=pl.col("session").cast(pl.Datetime("us")) + pl.duration(hours=16))  # fmt: skip
    x = x.drop_nulls(col).sort(col).join_asof(cal.sort("end"), left_on=col, right_on="end",
                                              strategy="forward").drop("end")  # fmt: skip
    zero = pl.col("session").cast(pl.Datetime("us")) + pl.duration(minutes=570)
    return x.drop_nulls("session"), zero


def _add(D):
    if D.ev is None:
        return
    x = pl.read_parquet(r4_calls.OUT)
    c, zero = _on(x, "start")

    def mins(col):
        return ((pl.col(col) - zero).dt.total_seconds() / 60).ceil().clip(-7_999, None)

    c = c.with_columns(kind=pl.lit("+call"), x=mins("start"), t=mins("known"), y=pl.lit(None, pl.Float64),
                       flag=pl.col("filed_first"), tag=pl.col("zone") + "/" + pl.col("day_from"))  # fmt: skip
    n, zero = _on(x.filter(~pl.col("call")), "known")
    n = n.with_columns(kind=pl.lit("+nocall"), x=pl.lit(None, pl.Float64), t=mins("known"),
                       y=pl.col("had"), flag=pl.lit(False), tag=pl.lit(""))  # fmt: skip
    e = pl.concat([c, n], how="diagonal_relaxed").with_columns(
        side=pl.lit(0), value=pl.col("before"), ref=pl.col("accn"), day=pl.lit(None))  # fmt: skip
    e = e.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    e = e.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    e = e.select([pl.col(k).cast(v) for k, v in D.ev.schema.items()])
    D.ev = pl.concat([D.ev, e]).sort("d", "t", "j", "kind", "ref")


def _add_other(D):
    """``+ucall``: 8-Ks without results; ``y`` 1 if they invite to a call, ``x`` its start in minutes after 09:30 of the
    filing's session (NaN: none given), ``tag`` the items."""
    if D.ev is None or not r4_calls.OTHER.exists():
        return
    x = pl.read_parquet(r4_calls.OTHER).filter(pl.col("filed_ny").dt.year().is_between(D.year - 1, D.year))
    ids = pl.read_parquet(r4_calls.SEC / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    day = pl.col("filed_ny").dt.date()
    x = x.join(ids, on="cik").filter(day.is_between(
        pl.col("first") - pl.duration(days=400), pl.col("last") + pl.duration(days=100)))  # fmt: skip
    # public a minute after acceptance, rounded up
    x = x.with_columns(known=pl.col("filed_ny").dt.offset_by("1m")).unique(["security_id", "accn"])
    x, zero = _on(x, "known")
    good = (pl.col("zone") != "") & (pl.col("day_from") != "guess")
    e = x.with_columns(
        kind=pl.lit("+ucall"), side=pl.lit(0), value=pl.lit(None), day=pl.lit(None), ref=pl.col("accn"),
        tag=pl.col("items"), flag=good, y=pl.col("call").cast(pl.Float64),
        x=((pl.col("start") - zero).dt.total_seconds() / 60),
        t=((pl.col("known") - zero).dt.total_seconds() / 60).ceil().clip(-7_999, None))  # fmt: skip
    e = e.join(pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id")
    e = e.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    e = e.select([pl.col(k).cast(v) for k, v in D.ev.schema.items()])
    D.ev = pl.concat([D.ev, e]).sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)
RD.MORE.append(_add_other)


def calls(D, lo, hi, filed=True):
    """The first call of a name in the session that starts at ``lo``..``hi`` and whose time (with zone and
    day printed) was public before: ``d``, ``j``, ``t``, ``x``."""
    q = (pl.col("x").is_between(lo, hi) & (pl.col("t") < pl.col("x"))
         & ~pl.col("tag").str.starts_with("/") & ~pl.col("tag").str.ends_with("guess"))  # fmt: skip
    if filed:
        q = q & pl.col("flag")
    return (
        M.ev(D, "+call", q=q)
        .sort("d", "x", "j")
        .unique(["d", "j"], keep="first", maintain_order=True)
    )


def reported(D):
    """Results known before the open of the session: ``d``, ``j``."""
    e = D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
    return E.once(e.filter(pl.col("t") <= -5))


def early(D):
    """Reporters since the last close whose call was over by the open: started before 08:35 or the evening
    before; with a clock time drawn like those of the calls in the session (fixed by name and date)."""
    e = calls(D, -7_000, -55).join(reported(D).select("d", "j"), on=["d", "j"], how="semi")
    d, j = E.cols(e, "d", "j")
    u = (D.dates[d].astype("datetime64[D]").astype(int) * 7919 + j * 104_729) % 100
    return d, j, np.select([u < 47, u < 57, u < 90], [30, 60, 90], 150)


def grid(x):
    return (np.asarray(x) // 5 * 5).astype(np.int64)
