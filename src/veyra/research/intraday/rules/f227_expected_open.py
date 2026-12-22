"""F227 (FT1, the table of averages): what should the open have been? Every overnight company event has an average
opening gap (residual, in normal nights) by its kind, direction and size and the company's liquidity group, from
the years before (none for 2012). A gap with the right sign that covers under half of it is said to be
unfinished. Only gaps are averaged, never a later return. ``python -m ...rules.f227_expected_open`` builds the table."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _r4f as R

LAST = -10  # known by 09:20
SAID = ("fda", "m&a", "offerings", "guidance")  # subjects of stories with a usual direction


def keyed(D) -> pl.DataFrame:
    """Overnight events as (d, j, key): kind, plain direction and size."""
    if "_keyed" in D.__dict__:
        return D.__dict__["_keyed"]
    s, v, tag = pl.col("side"), pl.col("value"), pl.col("tag")
    sg = pl.when(s > 0).then(pl.lit("+")).when(s < 0).then(pl.lit("-"))
    surprise = pl.when(v.abs() < 3).then(pl.lit("0")).when(v.abs() < 12).then(pl.lit("1")).otherwise(pl.lit("2"))
    far = pl.when(v.abs() <= 1).then(pl.lit("in")).when(v.abs() <= 3).then(pl.lit("1")).otherwise(pl.lit("3"))
    moved = pl.when(v.abs() < 0.02).then(pl.lit("0")).when(v.abs() < 0.08).then(pl.lit("2")).otherwise(pl.lit("8"))
    tone = pl.when(pl.col("x") >= 0.9).then(pl.lit("+")).when(pl.col("x") <= 0.1).then(pl.lit("-"))
    sized = pl.when(pl.col("x") > 0.05).then(pl.lit("5")).otherwise(pl.lit("0"))
    parts = [
        ("release", pl.concat_str(sg, surprise), None), ("rating", sg, None), ("insider", pl.lit("+"), None),
        ("offering", pl.lit("-"), None), ("13D", pl.lit("+"), None), ("story", tag, tag.is_in(SAID)),
        ("+buyback", tag, tag == "new"), ("+div", tag, tag != "same"), ("+contract", pl.lit("+"), None),
        ("+nt", pl.lit("-"), None), ("+norelease", sg, None), ("~phrase", tag, pl.col("flag")), ("~outlook", tag, None),
        ("~range", pl.concat_str(sg, far), v.is_not_null() & pl.col("flag")), ("~guide", pl.concat_str(sg, moved), v.is_not_null()),
        ("~tone", tone, None), ("~left", tag, None), ("~usd", pl.concat_str(tag, sg, sized), None),
    ]  # fmt: skip
    out = []
    for kind, how, q in parts:
        e = D.events(kind).filter(pl.col("t") <= LAST)
        if q is not None:
            e = e.filter(q)
        e = e.with_columns(key=how).drop_nulls("key")
        out.append(e.select("d", "j", key=pl.concat_str(pl.lit(kind + " "), "key")))
    D.__dict__["_keyed"] = pl.concat(out).unique().sort("d", "j", "key")
    return D.__dict__["_keyed"]


def gap(D, t=5):
    """(D, N) the residual opening gap in normal nights, of names that have opened by minute ``t``."""
    with np.errstate(invalid="ignore", divide="ignore"):
        return D.resid(D.opening("r_on", t)) / D.pre["sig_on"]


def build(years=range(2012, 2022)) -> None:
    from veyra.ingest.storage import write_parquet_atomic
    from veyra.research.intraday import r3_data as RD

    out = []
    for y in years:
        D = RD.load(y)
        x = keyed(D)
        d, j = E.cols(x, "d", "j")
        x = x.with_columns(tier=pl.Series(R.tier(D)[d, j]), g=pl.Series(np.clip(gap(D)[d, j], -8, 8)))
        x = x.filter((pl.col("tier") >= 0) & pl.col("g").is_finite())
        out.append(x.group_by("key", "tier").agg(n=pl.len(), s=pl.col("g").sum()).with_columns(year=pl.lit(y)))
        print(y, x.height, flush=True)
    write_parquet_atomic(pl.concat(out).sort("year", "key", "tier"), R.ROOT / "ft_gaps.parquet")


@lru_cache(maxsize=2)
def means(year: int) -> pl.DataFrame:
    """key, tier, the average gap in the years before ``year``, drawn towards the key's average (30 events' weight)."""
    x = pl.read_parquet(R.ROOT / "ft_gaps.parquet").filter(pl.col("year") < year)
    x = x.group_by("key", "tier").agg(pl.col("n").sum(), pl.col("s").sum())
    a = x.group_by("key").agg(N=pl.col("n").sum(), S=pl.col("s").sum()).filter(pl.col("N") >= 60)
    x = x.join(a, on="key").with_columns(m=(pl.col("s") + 30 * pl.col("S") / pl.col("N")) / (pl.col("n") + 30))
    return x.select("key", pl.col("tier").cast(pl.Int64), "m")


def expected(D) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Names with an overnight event: d, j, the expected gap (that of its strongest event)."""
    x = keyed(D)
    d, j = E.cols(x, "d", "j")
    x = x.with_columns(tier=pl.Series(R.tier(D)[d, j].astype(np.int64))).join(means(D.year), on=["key", "tier"])
    x = x.sort(pl.col("m").abs(), descending=True).unique(["d", "j"], keep="first", maintain_order=True).sort("d", "j")
    return E.cols(x, "d", "j", "m")


def short_of(D, t=5, least=0.5, how="under", mixed=False, top=2000, lo=0):
    """Towards the expected gap (at least ``least`` normal nights) at minute ``t``: ``under``: the gap has its sign and
    covers under half; ``over``: more than twice it: against it; ``wrong``: the other sign; ``met``: between half
    and twice. ``mixed``: each name gets the expectation of another name of its day."""
    d, j, m = expected(D)
    if not d.size:
        return D.frame([], [], 0, [])
    if mixed:
        rng = np.random.default_rng(D.year)
        m = m[np.lexsort((rng.random(d.size), d))]
    g = gap(D, t)[d, j]
    with np.errstate(invalid="ignore"):
        k = (np.abs(m) >= least) & E.member(D, d, j, top, lo) & np.isfinite(g)
        c = g / m
        k &= {"under": (c > 0) & (c < 0.5), "over": c > 2, "wrong": c <= 0, "met": (c >= 0.5) & (c <= 2)}[how]
    side = np.sign(m) * (-1 if how == "over" else 1)
    return D.frame(d[k], j[k], t, side[k])


def V(name, spec=None, **kw):
    return Variant("FT1", name, sector(partial(short_of, **kw)), spec or Spec(), "expected gaps from earlier years only; none in 2012")


VARIANTS = [
    V("main: gap under half of the expected one, at 09:35, close"),
    V("expectation of another event of the day (control), close", mixed=True),
    V("gap about as expected (control), close", how="met"),
    V("at 10:00, close", t=30),
    V("over twice the expected gap, faded, close", how="over"),
    V("gap of the wrong sign, towards the expected, close", how="wrong"),
    V("under half, next close", Spec(exit="close", days=1)),
    V("under half, expected over 1 night, close", least=1.0),
    V("under half, ranks 1001-2000, close", lo=1000),
]  # fmt: skip

if __name__ == "__main__":
    from veyra.research.intraday.rules import f227_expected_open as me

    me.build()
