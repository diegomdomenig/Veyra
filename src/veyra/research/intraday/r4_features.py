"""Round-4 tables built from data already held (families F222 and F224), under ``r4/ft_*.parquet``.

Events (``ft_ev_*``) have the columns of ``r3_events_more`` and kinds that start with ``~``; ``rules._r4f``
puts them into ``Data.ev`` so that the look-ahead test scrambles them. Slow tables have ``security_id``,
``day`` (public that day, used from the session after it) and ``value``. Everything ends in 2021.

- :func:`digest`: how each past event was priced: the residual move of its first hour and of the rest of the
  session, and the volume of its first half hour. A row is known the next session.
- :func:`load`: 8-Ks with the number of 8-Ks of listed companies accepted in the 10 minutes up to them,
  as a percentile of the same half hour's filings of the 90 days before.
- :func:`first_13g`: original Schedule 13Gs with the filer's count of them so far.
- :func:`fails`: fails to deliver over shares, by the day the file was published.
- :func:`holders`: 13F holdings over market value.
- :func:`preferreds`: daily returns of preferred shares by issuer.
"""

from __future__ import annotations

import gc
import logging
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_events_more as RM

log = logging.getLogger(__name__)
ROOT = config.DATA_DIR / "research" / "intraday" / "r4"
CLEAN = config.DATA_DIR / "clean"
LO, HI = date(2010, 12, 25), date(2021, 12, 31)
KINDS = ("story", "8-K", "release", "rating", "insider", "13D", "offering", "+buyback", "+div", "+mgmt")


def save_events(e: pl.DataFrame, name: str) -> None:
    """Events with a UTC time ``ts`` to ``ft_ev_<name>.parquet``."""
    e = RD._on_session(e.filter(pl.col("ts").dt.date().is_between(LO, HI)))
    e = e.filter(pl.col("session") <= HI).drop("ts").sort("session", "security_id", "t", "ref")
    write_parquet_atomic(e, ROOT / f"ft_ev_{name}.parquet")
    log.info("%s: %d events", name, e.height)


def digest(years=range(2012, 2022)) -> None:
    from veyra.research.intraday.rules import _events as E
    from veyra.research.intraday.rules import _more  # noqa: F401 - adds its events to each year

    out = []
    for y in years:
        D = RD.load(y)
        for kind in KINDS:
            e = D.events(kind)
            if kind == "story":
                e = e.filter(pl.col("flag"))
            e = E.once(e.filter((pl.col("t") <= -5) | pl.col("t").is_between(5, 300)))
            if not e.height:
                continue
            d, j, t, side = E.cols(e, "d", "j", "t", "side")
            k = D.pre["member"][d, j] & ~D.early[d]
            d, j, t, side = d[k], j[k], t[k], side[k]
            night = t <= -5
            t0 = np.where(night, -1, (np.maximum(t, 1) - 1) // 5 * 5)
            t1 = np.where(night, 60, -(-(t + 60) // 5) * 5)
            a = E.move(D, d, j, t0, t1)[0]
            b = E.move(D, d, j, t1, np.full(d.size, 390))[0]
            v = E.move(D, d, j, np.maximum(t0, 0), np.where(night, 30, -(-(t + 30) // 5) * 5))[2]
            s = D.pre["sigma"][d, j]
            out.append(pl.DataFrame({
                "security_id": D.ids[j].astype(str), "session": D.dates[d], "kind": kind, "t": t,
                "side": side.astype(np.int8), "a": a / s, "b": b / s, "rv": v, "rank": D.pre["rank"][d, j]}))  # fmt: skip
        log.info("digest %d: %d", y, sum(x.height for x in out))
        del D
        gc.collect()
    write_parquet_atomic(pl.concat(out).fill_nan(None), ROOT / "ft_digest.parquet")


def load() -> None:
    f = (
        pl.scan_parquet(CLEAN / "sec" / "filings.parquet")
        .filter((pl.col("form") == "8-K") & pl.col("accepted").is_not_null()
                & pl.col("accepted").dt.date().is_between(date(2010, 9, 1), HI))
        .select("cik", "accn", "accepted", "items").collect()
    )  # fmt: skip
    f = RM._by_security(f).sort("accepted", "accn")
    # one count per filing, whatever its number of share classes
    u = f.unique("accn", maintain_order=True)
    ts = u["accepted"].dt.epoch("s").to_numpy()
    n = np.arange(ts.size) - np.searchsorted(ts, ts - 600, side="left") + 1
    et = u["accepted"].dt.convert_time_zone("America/New_York")
    slot = (et.dt.hour().cast(pl.Int32) * 2 + et.dt.minute() // 30).to_numpy()
    day = ts // 86400
    pct = np.full(ts.size, np.nan)
    for s in np.unique(slot):
        i = np.flatnonzero(slot == s)
        lo, hi = np.searchsorted(day[i], day[i] - 90), np.searchsorted(day[i], day[i])
        for q in range(i.size):
            if hi[q] - lo[q] >= 40:
                w = n[i[lo[q] : hi[q]]]
                pct[i[q]] = (w < n[i[q]]).mean() + (w == n[i[q]]).mean() / 2
    u = u.select("accn").with_columns(x=pl.Series(pct), y=pl.Series(n.astype(float)))
    e = f.join(u, on="accn").rename({"accepted": "ts"})
    items = pl.col("items").fill_null("")
    save_events(RM._cols(e, "~8k", tag=items, ref=pl.col("accn"),
                         flag=items.str.contains("2.02", literal=True)), "load")  # fmt: skip


def first_13g() -> None:
    s = pl.read_parquet(CLEAN / "sec" / "stakes_filings.parquet").filter(
        (pl.col("schedule") == "13G") & ~pl.col("amendment") & pl.col("accepted").is_not_null()
        & pl.col("security_id").is_not_null() & (pl.col("accepted").dt.date() <= HI)
    ).sort("accepted", "accn")  # fmt: skip
    s = s.unique(["accn", "security_id"], maintain_order=True)
    # filings of the filer before this one
    k = s.unique("accn", maintain_order=True).with_columns(
        n=pl.int_range(pl.len()).over("filer_cik")).select("accn", "n")  # fmt: skip
    s = s.join(k, on="accn")
    a = pl.read_parquet(CLEAN / "sec" / "adv" / "filer_class_13f.parquet").filter(
        pl.col("hf_any").is_not_null()).select(
        pl.col("filer_cik").cast(pl.Int64), pl.col("known").alias("day"), "hf_any").sort("day")  # fmt: skip
    s = s.with_columns(day=pl.col("accepted").dt.date(), filer_cik=pl.col("filer_cik").cast(pl.Int64, strict=False))
    s = s.sort("day").join_asof(a, on="day", by="filer_cik", strategy="backward", check_sortedness=False)
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
    feb = (ny.dt.month() == 2) & (ny.dt.day() <= 16)
    e = s.with_columns(y=feb.cast(pl.Float64)).rename({"accepted": "ts"})
    save_events(RM._cols(e, "~13g", value=pl.col("n"), x=pl.col("percent"), side=pl.lit(1),
                      flag=pl.col("hf_any").fill_null(False), ref=pl.col("accn"), tag=pl.lit("")), "13g")  # fmt: skip


def fails() -> None:
    f = pl.scan_parquet(CLEAN / "sec" / "ftd.parquet").filter(
        pl.col("security_id").is_not_null() & (pl.col("known") <= HI) & (pl.col("known") >= date(2010, 6, 1)))  # fmt: skip
    f = f.group_by("security_id", pl.col("known").alias("day"), "settlement_date").agg(pl.col("quantity").max())
    # the mean over the file's settlement days on which it is listed, and its worst day
    f = f.group_by("security_id", "day").agg(value=pl.col("quantity").sum(), top=pl.col("quantity").max(),
                                             n=pl.len()).collect()  # fmt: skip
    write_parquet_atomic(f.sort("day", "security_id"), ROOT / "ft_fails.parquet")
    log.info("fails: %d", f.height)


def holders() -> None:
    """13F holdings over market value at the quarter's end, by the day the quarter's filings are in."""
    from veyra.research.alphas.rx import _own_build

    _own_build.build_positions()
    x = pl.scan_parquet(_own_build.POS_PATH).filter(
        pl.col("known").is_between(date(2010, 6, 1), HI)).group_by("security_id", "period", "known").agg(
        pl.col("value").sum()).collect()  # fmt: skip
    fs = [r3.R.days_path(y) for y in range(2011, 2022)]
    m = pl.scan_parquet(fs).filter(pl.col("mcap") > 0).select("security_id", "date", "mcap").collect().sort("date")
    x = x.sort("period").join_asof(m, left_on="period", right_on="date", by="security_id", strategy="forward",
                                   tolerance="10d", check_sortedness=False)  # fmt: skip
    x = x.drop_nulls("mcap").select("security_id", day="known", value=pl.col("value") / pl.col("mcap"))
    write_parquet_atomic(x.sort("day", "security_id"), ROOT / "ft_holders.parquet")
    log.info("holders: %d, median %.2f", x.height, x["value"].median())


def preferreds() -> None:
    """Preferred shares of listed companies: ``security_id`` of the common, ``ticker``, ``date``, daily return
    and dollar volume. A day's row is known after its close."""
    c = pl.read_parquet(CLEAN / "sec" / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    names = []
    for y in range(2010, 2022):
        for m in range(1, 13):
            fs = sorted((config.DATA_DIR / "raw" / "tickers_snapshots").glob(f"{y}-{m:02d}-*.parquet"))
            if not fs:
                continue
            x = pl.read_parquet(fs[-1]).filter(pl.col("type") == "PFD").select("ticker", "cik")
            d = date.fromisoformat(fs[-1].stem)
            names.append(x.with_columns(snap=pl.lit(d)))
    n = pl.concat(names).drop_nulls().unique(["ticker", "snap"]).join(c, on="cik").filter(
        pl.col("snap").is_between(pl.col("first"), pl.col("last") + pl.duration(days=5)))  # fmt: skip
    n = n.select("ticker", "security_id", day="snap").sort("day")
    want = n["ticker"].unique().to_list()
    px = []
    for y in range(2010, 2022):
        fs = sorted((config.DATA_DIR / "raw" / "grouped_daily" / str(y)).glob("*.parquet"))
        for f in fs:
            g = pl.read_parquet(f)
            if g.height and "ticker" in g.columns:
                g = g.filter(pl.col("ticker").is_in(want))
                px.append(g.select("ticker", pl.col("close").cast(pl.Float64), pl.col("volume").cast(pl.Float64))
                          .with_columns(date=pl.lit(date.fromisoformat(f.stem))))  # fmt: skip
    p = pl.concat(px).sort("ticker", "date")
    # the security a ticker belonged to by the last month-end list before the day
    p = p.sort("date").join_asof(n, left_on="date", right_on="day", by="ticker", strategy="backward",
                                 tolerance="45d", allow_exact_matches=False, check_sortedness=False)  # fmt: skip
    p = p.drop_nulls("security_id").sort("ticker", "date")
    v = pl.read_parquet(config.DATA_DIR / "raw" / "dividends.parquet").filter(pl.col("ticker").is_in(want))
    v = v.select("ticker", pl.col("ex_dividend_date").str.to_date().alias("date"), "cash_amount").drop_nulls()
    v = v.group_by("ticker", "date").agg(div=pl.col("cash_amount").sum())
    p = p.filter(pl.col("ticker").is_in(v["ticker"].unique().to_list())).join(v, on=["ticker", "date"], how="left")
    p = p.join(r3.calendar().select("date", "s"), on="date").sort("ticker", "date")
    last = pl.col("close").shift(1).over("ticker")
    p = p.with_columns(
        r=pl.when(pl.col("s") - pl.col("s").shift(1).over("ticker") == 1)
        .then((pl.col("close") + pl.col("div").fill_null(0)) / last - 1),
        dv=pl.col("close") * pl.col("volume"), ex=pl.col("div").is_not_null())  # fmt: skip
    # against the median preferred of the day, over the series' own 60 sessions before
    p = p.with_columns(e=pl.col("r") - pl.col("r").median().over("date"))
    sd = pl.col("e").rolling_std(60, min_samples=30).shift(1).over("ticker")
    p = p.with_columns(z=pl.col("e") / sd, dv0=pl.col("dv").shift(1).over("ticker"))
    write_parquet_atomic(p.select("security_id", "ticker", "date", "s", "close", "r", "e", "z", "dv", "dv0", "ex"),
                         ROOT / "ft_pref.parquet")  # fmt: skip
    log.info("preferreds: %d rows, %d names", p.height, p["security_id"].n_unique())


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    ROOT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:]:
        globals()[name]()
