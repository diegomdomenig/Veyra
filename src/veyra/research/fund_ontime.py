"""Fundamentals for the daily ideas: a report counts from the decision after EDGAR accepted it.

``clean/sec/fundamentals.parquet`` and the arrays of ``research.fund`` let a 10-K or 10-Q count from
the day after its filing date, whatever the time. 44% of them were accepted before 15:30 of that
date, and 20% before 09:25 (2012-2023): the evening before, or that morning. Here each row gets the
day from which the decision of a kind (``at``) may use it, from the times of acceptance:

- *close*: the filing date when accepted before 15:45 of it, else the day after;
- *open*: the filing date when accepted before its 09:25, which those of the evening before are (after
  17:30 a filing gets the next business day as its date, and is public from 6:00), else the day after.

Only the day changes. Which value is used, "as first reported", and the order of amendments are those
of ``sec.fundamentals``. What an earnings release dates (``ANNOUNCED_ITEMS``, ``earnings_ann``) counts
from the release's 8-K in the same way, or from the report when that came first.

**Never too early.** The day after filing stays where the time does not prove more: no filing of that
company and date in ``filings.parquet`` (2%), a stamp of midnight sharp (a date), one more than two
business days before the filing date (held back). A time after the filing date counts as it is, so a
few values come later than in the other arrays. When a company filed several reports on a date (0.7% of
the dates), or several 8-Ks with results, the last time counts: the table does not say which of them
had the number. ``real_leak`` looks that up in the full table, so the wait is none of its findings.

**The arrays** are files of their own, ``at_1545/<item>.npy`` and ``at_open/<item>.npy`` in the folder
of ``research.fund``. Nothing else reads them: the intraday project, the live copy and the
evaluator's styles keep theirs. ``Ctx.fund`` gives them to ideas (``Ctx.on_time``).

``mcap`` at the close is the close of t times the shares known at 15:45 of t; at the open the close
of t-1, in the shares of t, times those known at 09:25 of t.
"""

from __future__ import annotations

import logging
import os
from datetime import timedelta
from types import SimpleNamespace

import numpy as np
import polars as pl

from veyra import config
from veyra.research import fund as F
from veyra.research import ops, sources, timing

log = logging.getLogger(__name__)

HELD_BACK = 2  # business days from acceptance to the filing date
FOLDERS = {"close": "at_1545", "open": "at_open"}


# --------------------------------------------------------------------------- times


def _filings(where: pl.Expr) -> pl.DataFrame:
    """``cik``, ``filed`` and ``accepted`` of the filings ``where``, one row per company on them."""
    from veyra.sec import filings

    if not filings.FILINGS_PATH.exists():
        return pl.DataFrame(schema={"cik": pl.String, "filed": pl.Date,
                                    "accepted": pl.Datetime("us", "UTC")})  # fmt: skip
    lf = pl.scan_parquet(filings.FILINGS_PATH).filter(where)
    df = lf.select("accn", "cik", "filed", "accepted").collect()
    if filings.FILING_CIKS_PATH.exists():
        pairs = pl.scan_parquet(filings.FILING_CIKS_PATH)
        df = filings.expand(df, pairs.filter(pl.col("accn").is_in(df["accn"].implode())).collect())
    return df.select("cik", "filed", "accepted")


def releases() -> pl.DataFrame:
    """The last 8-K with results (item 2.02) of each company and day ``known`` at 15:30:
    ``cik, known, accepted``."""
    from veyra.sec import filings

    df = _filings((pl.col("form") == "8-K") & pl.col("accepted").is_not_null()
                  & pl.col("items").str.contains(filings.EARNINGS_ITEM, literal=True))  # fmt: skip
    df = df.with_columns(filings.known_from(pl.col("accepted")).alias("known"))
    return df.group_by("cik", "known").agg(pl.col("accepted").max())


def reports() -> pl.DataFrame:
    """The last 10-K or 10-Q (amendments too) of each company and filing date: ``cik, filed,
    accepted``, null where the time of one of them is missing or is none."""
    from veyra.sec.fundamentals import FORMS

    df = _filings(pl.col("form").is_in(sorted(FORMS)))
    a = timing._new_york("accepted", df.schema["accepted"])
    days = pl.business_day_count(a.dt.date(), pl.max_horizontal(a.dt.date(), "filed"))
    ok = timing._is_time(a) & (days <= HELD_BACK).fill_null(False)
    return (
        df.with_columns(pl.when(ok).then(pl.col("accepted")).alias("accepted"))
        .group_by("cik", "filed")
        .agg(pl.when(pl.col("accepted").is_not_null().all()).then(pl.col("accepted").max()))
    )


def on_time(lf: pl.LazyFrame, at: str, times=None) -> pl.LazyFrame:
    """Rows of ``fundamentals.parquet`` or ``fundamentals_ext.parquet`` (``cik, item, filed, avail``
    and more) with ``_day``, the first day whose decision may use them. ``times``: (``reports()``,
    ``releases()``) when the caller has them."""
    rep, rel = times or (reports(), releases())
    names = lf.collect_schema().names()
    lf = lf.join(rep.lazy().rename({"accepted": "_rep"}), on=["cik", "filed"], how="left",
                 maintain_order="left")  # fmt: skip
    lf = lf.join(rel.lazy().rename({"known": "avail", "accepted": "_rel"}), on=["cik", "avail"],
                 how="left", maintain_order="left")  # fmt: skip
    schema, one = lf.collect_schema(), pl.duration(days=1)
    filed, avail = pl.col("filed"), pl.col("avail")
    a = timing._new_york("_rep", schema["_rep"])
    report = pl.when(a.is_null()).then(filed + one).otherwise(pl.max_horizontal(filed, timing.from_time(a, at)))
    b = timing._new_york("_rel", schema["_rel"])
    if at == "open":
        release = pl.when(timing._in_time(b, avail)).then(avail).otherwise(avail + one)
    else:
        release = pl.when(timing._sooner(avail, b, at)).then(b.dt.date()).otherwise(avail)
    day = (
        pl.when(pl.col("item") == "earnings_ann").then(release)
        .when(avail <= filed).then(pl.min_horizontal(release, report))
        .otherwise(report)
    )  # fmt: skip
    return lf.select(*names, day.alias("_day"))


# --------------------------------------------------------------------------- arrays


def _dated(lf: pl.LazyFrame, at: str) -> pl.DataFrame:
    """Rows with ``avail`` as the decision of ``at`` has it, and the table's own as ``_was``.
    ``end`` and ``value`` of an ``earnings_ann`` are its day, so they come forward with it (``asof``
    drops a row that ends after it was known)."""
    day = pl.col("_day")
    lf = on_time(lf, at).with_columns(pl.col("avail").alias("_was"), day.alias("avail"))
    sooner = (pl.col("item") == "earnings_ann") & (day < pl.col("end"))
    number = day.cast(pl.Int32).cast(pl.Float64)
    lf = lf.with_columns(pl.when(sooner).then(day).otherwise("end").alias("end"),
                         pl.when(sooner).then(number).otherwise("value").alias("value"))  # fmt: skip
    return lf.drop("_day").collect()


def rows(items, at: str) -> pl.DataFrame:
    """``fundamentals.parquet`` of ``items`` with ``avail`` as the decision of ``at`` has it."""
    lf = pl.scan_parquet(config.DATA_DIR / timing.FUND).filter(pl.col("item").is_in(list(items)))
    return _dated(lf, at)


def companies(ids: list[str]) -> list:
    """Whose reports each stock reads (``sec.ciks.for_ids``). A name of its own for ``real_leak``:
    its worlds end every open span on the last day, here a day too early.

    One exception: where a listed company goes on under a new number and its old one goes to a
    spin-off (Hertz in June 2016: the old number is Herc's since), the old number ends the day
    before the spin-off starts to trade. ``for_ids`` keeps it until the new number first files;
    until then Herc's share count would stand on Hertz's row."""
    from veyra.sec import ciks
    from veyra.sec.fundamentals import _cik_lists

    who = ciks.for_ids(ids)
    master = config.DATA_DIR / "clean" / "security_master.parquet"
    if not master.exists():
        return who
    first = dict(pl.scan_parquet(master).select("security_id", "first_date").collect().iter_rows())
    spans = _cik_lists(who)
    taken = {}  # number -> the first day of a stock that has this one only, without an end
    for i, w in zip(ids, spans, strict=True):
        if len(w) == 1 and w[0][1:] == (None, None) and i in first:
            taken[w[0][0]] = min(first[i], taken.get(w[0][0], first[i]))
    out = []
    for i, was, w in zip(ids, who, spans, strict=True):
        ends = [(k, lo, day - timedelta(days=1)) if (day := taken.get(k)) and hi and i in first
                and max(lo or first[i], first[i]) < day <= hi else (k, lo, hi) for k, lo, hi in w]  # fmt: skip
        out.append(ends if ends != w and any(b[1:] == (None, None) for b in w) else was)
    return out


def _bounded(who: list, *frames) -> tuple[list, list]:
    """``who`` (``sec.ciks.for_ids``) and ``frames`` with a number for each (CIK, first, last day) in
    place of the CIK. The days say which reports of a company are a stock's, where it changed from
    one company to another, and they are meant for the table's own ``avail`` (``_was``): by the new
    one Praxair's last report would be Linde's first."""
    from veyra.sec.fundamentals import _cik_lists

    lists = _cik_lists(who)
    spans = sorted({b for bs in lists for b in bs}, key=lambda b: (b[0], str(b[1]), str(b[2])))
    number = {b: f"{k:010d}" for k, b in enumerate(spans, 1)}  # (in the order of the CIKs)
    of = pl.DataFrame(
        [(k, lo, hi, number[k, lo, hi]) for k, lo, hi in spans], orient="row",
        schema={"cik": pl.String, "_lo": pl.Date, "_hi": pl.Date, "_n": pl.String},
    )  # fmt: skip
    was = pl.col("_was")
    out = []
    for x in frames:
        if x is not None:
            x = x.join(of, on="cik", maintain_order="left").filter(
                (was >= pl.col("_lo")).fill_null(True) & (was <= pl.col("_hi")).fill_null(True)
            ).with_columns(pl.col("_n").alias("cik")).drop("_n", "_lo", "_hi", "_was")  # fmt: skip
        out.append(x)
    return [[(number[b], None, None) for b in bs] for bs in lists], out


def _amendments(at: str) -> pl.DataFrame | None:
    """``fundamentals.share_amendments`` (there from the day after filing), on time."""
    from veyra.sec import fundamentals as U

    if not U.FACTS_PATH.exists():
        return None
    x = U.share_amendments()
    lf = x.lazy().with_columns((pl.col("avail") - timedelta(days=1)).alias("filed"))
    return _dated(lf, at).select(*x.columns, "_was")


def _before_the_open(p):
    """What ``market_cap`` reads of a panel, as it stands at 09:25: on row t the close, volume and
    bars of t-1, the close in the shares of t (its split is known)."""
    from veyra.research.panel import share_splits

    close = ops.delay(np.asarray(p.close, np.float64), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        close = close / np.nan_to_num(share_splits(p), nan=1.0)
    return SimpleNamespace(
        T=p.T, N=p.N, dates=p.dates, ids=p.ids, cik=p.cik, company=p.company, split=p.split,
        primary=p.primary, member=p.member, ret=ops.delay(p.ret, 1), close=close,
        dv=ops.delay(np.asarray(p.dv, np.float64), 1),
    )  # fmt: skip


def market_cap(p, at: str) -> np.ndarray:
    """``sec.fundamentals.market_cap`` with the share counts of this kind (same steps)."""
    from veyra.research.panel import company_best
    from veyra.sec import caps, fsds
    from veyra.sec import fundamentals as U

    who = companies(p.ids)
    q = _before_the_open(p) if at == "open" else p
    classes = None
    if fsds.CLASS_SHARES_PATH.exists() and fsds.CLASS_MAP_PATH.exists():
        cf = fsds.class_filings(fsds.load("class_shares"), fsds.load("class_map"))
        cf = _class_counts(cf, at)
        classes = fsds.class_market_cap(q, cf, ciks=who, with_since=True)
    mine, (counts, amended) = _bounded(who, rows(U.SHARE_ITEMS, at), _amendments(at))
    got = U._settled(q, counts, mine, classes, amended)
    dv = caps.mean_dv(np.asarray(q.dv, np.float64))
    mc = np.full(p.ret.shape, np.nan)
    for x in (got.classes, got.reported, got.carried):
        company_best(q, x, np.where(np.isfinite(x), np.nan_to_num(dv), -1.0), np.isfinite(q.close))
        mc = np.where(np.isfinite(mc), mc, x)
    return mc


def _class_counts(cf: pl.DataFrame, at: str) -> pl.DataFrame:
    """Counts by class with ``known``, which goes by the acceptance and 15:30, for the decision ``at``:
    at 09:25 a page accepted after it counts from the day after, at 15:45 one of the last quarter of
    an hour on the day."""
    t = timing.table_of(timing.FILINGS)
    times = pl.scan_parquet(config.DATA_DIR / timing.FILINGS).select("accn", pl.col(t.stamp).alias("_a"))
    cf = cf.join(times.filter(pl.col("accn").is_in(cf["accn"].unique().implode())).collect()
                 .unique("accn"), on="accn", how="left", maintain_order="left")  # fmt: skip
    a = timing._new_york("_a", cf.schema["_a"])
    known = pl.col("known")
    if at == "open":
        day = pl.when(timing._in_time(a, known)).then(known).otherwise(known + pl.duration(days=1))
    else:
        day = pl.when(timing._sooner(known, a, at)).then(a.dt.date()).otherwise(known)
    return cf.with_columns(day.alias("known")).drop("_a")


def _stamp() -> str:
    from veyra.sec import filings, fundamentals

    files = [*F._sources(), fundamentals.FACTS_PATH, filings.FILINGS_PATH, filings.FILING_CIKS_PATH]
    return F._stamp(files) + "\n" + sources.own_code((__name__,))


def load(p, item: str, at: str, now: str = "") -> np.ndarray:
    """``item`` (of ``fund.ITEMS``) on the panel as the decision of ``at`` of each session knows it,
    read-only. Made and kept when it is missing, or when a table or this module has changed (``now``:
    ``_stamp()`` when the caller has it)."""
    from veyra.research import derived
    from veyra.sec.fundamentals import asof

    d = F._dir(p) / FOLDERS[at]  # (folders: ``derived`` goes by the files beside them)
    path, now = d / f"{item}.npy", now or _stamp()
    if not F._fresh(path, now):
        log.info("fundamentals on time: laying %s (%s)", item, at)
        if item == "mcap":
            a = market_cap(p, at)
        else:
            who, (x,) = _bounded(companies(p.ids), rows([item], at))
            a = asof(x, item, p.dates, who)[0]
        d.mkdir(parents=True, exist_ok=True)
        tmp = d / f"{item}.{os.getpid()}.tmp.npy"
        np.save(tmp, a.astype(np.float32))
        F._made_from(path).unlink(missing_ok=True)
        try:
            os.replace(tmp, path)
        except PermissionError:  # another process has it open: it made the same
            tmp.unlink(missing_ok=True)
            return a.astype(p.ret.dtype)
        F.write_text(F._made_from(path), now)
    return derived._map(path).astype(p.ret.dtype, copy=False)


def build(p) -> None:
    """Make every array that is missing (about four minutes for all). To be called before ideas
    run: an idea may not write."""
    now = _stamp()
    for at in ("close", "open"):
        for item in F.ITEMS:
            load(p, item, at, now)
