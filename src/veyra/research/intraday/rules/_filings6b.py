"""Large insider sales and late quarterly reports as events, for F451.

``build()`` writes ``r6/tables/filings6b_{sales,late}.parquet`` for 2011 to 2023; importing this module adds them to
every ``Data`` loaded afterwards, so the look-ahead test sees them. ``t``: one minute after acceptance, as every event.

- ``sale6``: a Form 4 of an officer with open-market sales (code S, Table I) of $5m or more. Left out: amendments, swaps,
  forms over five business days after the last trade. ``value``: dollars; ``tag``: ``plan`` (a 10b5-1 footnote) or
  ``free``; ``flag``: options exercised on the same form; ``x``: other officers with a sale over $1m outside a plan
  whose forms came in the 14 days before; ``y``: business days from trade to form.
- ``late6``: a 10-Q or 10-K accepted 10 to 75 days after the company's last results release, that release being later than
  the end of the period. ``flag``: the release had a cash flow statement; releases cut off by the reader, or with hardly any
  table, are left out. ``value``: C, the quarter's operating cash flow less net income, less the same a year
  before, over assets (year-to-date figures less those of the previous report); ``x``: its percentile among the 250
  reports accepted before it, of companies that ever were members; ``y``: the company's percentile a report before.

A figure is used only from filings made before the report, or from the report itself."""

import logging
from functools import lru_cache

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_events_more as RM
from veyra.research.intraday import r3_ref as R

from . import _calx as X
from . import _filings6 as F
from . import _head, _holders  # noqa: F401 - their events come first

log = logging.getLogger(__name__)
C = pl.col
LEN = 250


def _sales() -> pl.DataFrame:
    from veyra.sec import insider as INS

    x = F._lines(("S",))
    m = pl.scan_parquet(INS.TRADES_PATH).filter(C("code") == "M").select("accn").unique().collect()
    g = (
        x.group_by("security_id", "accn")
        .agg(C("usd").sum(), C("owner_cik").first(), C("session").first(), C("t").first(), C("ts").first(),
             C("trans_date").max(), C("filed").first(), C("plan_fn").fill_null(False).any(),
             C("is_officer").any())
        .filter("is_officer", C("usd") >= 1e6)
        .with_columns(ex=C("accn").is_in(m["accn"].implode()))
        .sort("ts", "accn")
    )  # fmt: skip
    past: dict[str, list] = {}
    n = []
    for sec, ts, own, plan in g.select("security_id", "ts", "owner_cik", "plan_fn").iter_rows():
        q = past.setdefault(sec, [])
        n.append(len({o for a, o in q if (ts - a).days <= 14 and o != own}))
        if not plan:
            q.append((ts, own))
    lag = np.busday_count(g["trans_date"].to_numpy().astype("datetime64[D]"),
                          g["filed"].to_numpy().astype("datetime64[D]"))  # fmt: skip
    g = g.with_columns(x=pl.Series(n, dtype=pl.Float64), y=pl.Series(lag).cast(pl.Float64))
    g = g.filter(C("usd") >= 5e6, C("y") <= 5)
    tag = pl.when("plan_fn").then(pl.lit("plan")).otherwise(pl.lit("free"))
    return g.select(
        "security_id", "session", "t", "x", "y", value="usd", flag="ex", ref="accn", tag=tag
    )


def _near(store: dict, s, e, tol: int = 10):
    """The value of the period (s, e), each end within ``tol`` days."""
    if (s, e) in store:
        return store[s, e]
    for (a, b), v in store.items():
        if abs((a - s).days) <= tol and abs((b - e).days) <= tol:
            return v
    return None


def _quarter(store: dict, s, e):
    """The last quarter of the year to date (s, e)."""
    v = _near(store, s, e)
    if v is None or (e - s).days <= 110:
        return v if (e - s).days >= 70 else None
    for (a, b), w in store.items():
        if abs((a - s).days) <= 10 and 75 <= (e - b).days <= 110:
            return v - w
    return None


def _accruals() -> pl.DataFrame:
    """C of every 10-Q and 10-K with a cash flow statement in its tagged figures."""
    from datetime import timedelta

    f = (
        pl.scan_parquet(F.SEC / "facts.parquet")
        .filter(C("item").is_in(["cfo", "net_income", "assets"]), C("form").is_in(["10-Q", "10-K"]),
                C("filed").is_between(pl.date(2009, 6, 1), F.LAST),
                C("end") <= C("filed") + pl.duration(days=1))  # not a mistyped period still to come
        .select("cik", "accn", "item", "prio", "start", "end", "val", "form")
        .collect()
    )  # fmt: skip
    a = pl.scan_parquet(F.SEC / "filings.parquet").filter(C("form").is_in(["10-Q", "10-K"]))
    a = a.select("cik", "accn", "accepted").collect().drop_nulls().unique(["cik", "accn"])
    f = f.join(a, on=["cik", "accn"]).sort(
        "cik", "accepted", "accn", "item", "prio", descending=False
    )
    f = f.unique(["cik", "accn", "item", "start", "end"], keep="first", maintain_order=True)
    out = []
    for (cik,), h in f.group_by(["cik"], maintain_order=True):
        store: dict[str, dict] = {"cfo": {}, "net_income": {}}
        for (accn,), g in h.group_by(["accn"], maintain_order=True):
            total, last = None, None
            for item, s, e, v in g.select("item", "start", "end", "val").iter_rows():
                if item == "assets":
                    if last is None or e > last:
                        total, last = v, e
                elif s is not None:
                    store[item][s, e] = v
            now = g.filter(C("item") == "cfo", C("start").is_not_null()).sort("end", "start")
            if not now.height or not total or total <= 0:
                continue
            e = now["end"][-1]
            s = now.filter(C("end") == e)["start"][0]
            if (e - s).days > 380:
                continue
            y = timedelta(days=365)
            q = [
                _quarter(store[i], *p)
                for p in ((s, e), (s - y, e - y))
                for i in ("cfo", "net_income")
            ]
            if None in q:
                continue
            out.append(
                (
                    cik,
                    accn,
                    g["accepted"][0],
                    g["form"][0],
                    e,
                    ((q[0] - q[1]) - (q[2] - q[3])) / total,
                )
            )
    return pl.DataFrame(out, orient="row", schema={
        "cik": pl.String, "accn": pl.String, "accepted": a.schema["accepted"], "form": pl.String,
        "end": pl.Date, "c": pl.Float64})  # fmt: skip


def _late() -> pl.DataFrame:
    x = _accruals()
    log.info("reports with C: %d", x.height)
    ids = pl.concat(
        [pl.scan_parquet(R.days_path(y)).filter("member").select("security_id") for y in F.YEARS]
    )
    ids = ids.unique().collect()
    ever = pl.read_parquet(F.SEC / "security_ciks.parquet").join(ids, on="security_id", how="semi")
    x = x.join(ever.select("cik").unique(), on="cik", how="semi").sort("accepted", "accn")
    v = x["c"].to_numpy()
    p = np.full(v.size, np.nan)
    for i in range(LEN, v.size):
        w = v[i - LEN : i]
        p[i] = ((w < v[i]).sum() + (w <= v[i]).sum()) / 2 / LEN
    x = x.with_columns(p=pl.Series(p).fill_nan(None)).sort("cik", "accepted")
    near = (C("accepted") - C("accepted").shift(1).over("cik")).dt.total_days() <= 140
    x = x.with_columns(back=pl.when(near).then(C("p").shift(1).over("cik")))
    r = pl.read_parquet(R.ROOT.parent / "r4" / "ft_release.parquet",
                        columns=["cik", "accn", "accepted", "cash_flow", "n_labels", "chars"])  # fmt: skip
    i = (
        pl.scan_parquet(F.SEC / "filings.parquet")
        .filter(C("form") == "8-K")
        .select("cik", "accn", "items")
        .collect()
    )
    r = r.join(i.unique(["cik", "accn"]), on=["cik", "accn"]).filter(
        C("items").fill_null("").str.contains("2.02", literal=True)
    )
    ok = C("cash_flow") | ((C("n_labels") >= 5) & (C("chars") < 119_000))
    r = r.select("cik", rel="accepted", had=pl.when(ok).then("cash_flow")).sort("rel")
    x = x.sort("accepted").join_asof(
        r, left_on="accepted", right_on="rel", by="cik", check_sortedness=False
    )
    days = (C("accepted") - C("rel")).dt.total_hours() / 24
    x = x.filter(
        days.is_between(10, 75),
        C("rel").dt.date() > C("end"),
        C("had").is_not_null(),
        C("p").is_not_null(),
    )
    x = RM._by_security(x).join(ids, on="security_id", how="semi")
    x = RD._on_session(x.rename({"accepted": "ts"}))
    return x.select(
        "security_id",
        "session",
        "t",
        value="c",
        x="p",
        y="back",
        flag="had",
        ref="accn",
        tag="form",
    )


def build() -> None:
    for name, x in (("sales", _sales()), ("late", _late())):
        write_parquet_atomic(x, F.OUT / f"filings6b_{name}.parquet")
        log.info("%s: %d rows", name, x.height)


@lru_cache(maxsize=2)
def table(name: str) -> pl.DataFrame:
    return pl.read_parquet(F.OUT / f"filings6b_{name}.parquet")


def _add(D) -> None:
    if D.ev is None:
        return
    pos = X.ids(D)
    out = [D.ev]
    for name, kind in (("sales", "sale6"), ("late", "late6")):
        e = table(name).filter(C("session").dt.year() == D.year)
        j = np.array([pos.get(q, -1) for q in e["security_id"]], np.int64)
        d = np.searchsorted(D.dates, e["session"].to_numpy().astype("datetime64[D]"))
        e = e.with_columns(
            d=pl.Series(d), j=pl.Series(j), kind=pl.lit(kind), side=pl.lit(-1, pl.Int8)
        )
        e = e.filter(C("j") >= 0).drop("security_id", "session")
        out.append(e.with_columns([C(c).cast(t) for c, t in D.ev.schema.items() if c in e.columns]))
    D.ev = pl.concat(out, how="diagonal").sort("d", "t", "j", "kind", "ref")


# the older adders want the plain columns of ``Data.ev``; ``_filings6`` adds two of its own, so it goes last
RD.MORE.append(_add)
RD.MORE.remove(F._add)
RD.MORE.append(F._add)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
