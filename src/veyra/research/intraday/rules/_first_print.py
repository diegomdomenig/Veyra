"""What F308 reads: profit against cash flow, at the moment each filing or results release first
printed it. ``build()`` writes ``r5/tables/first_print.parquet`` (events) from 2010 to 2021.

**The score.** (Net income less operating cash flow) less the same a year ago, over total assets.

- *printed*: year to date, as the statement prints it;
- *quarter*: that less the year to date of the company's **previous** report, for both years.

**Two sources, never mixed at one moment.** ``^rel_*``: read from the text of the press release in the
results 8-K itself, at its acceptance. ``^fil_*``: the XBRL facts that carry the accession number of
that very 10-Q or 10-K, comparatives included, at its acceptance. Nothing from a later filing is read:
the only other figures are those of the company's previous report, accepted earlier.

**Columns of the events.** ``x`` percentile of the score among the filings (releases) of the year before,
same day left out; ``y`` that of the company's previous quarter; ``value`` days since the results release
(filings); ``tag``: what the release had shown (``seen``: the operating cash flow row; ``absent``: no cash-flow
statement in any of its press releases; ``bad``: one we can't read; ``none``: no release, see below), then
``echo`` / ``deed`` / ``na``: whether the company's score a year ago was in the lowest tenth; ``known`` the time (UTC).

``none``: no results 8-K in 80 days, no headline figures in 45 days, no 8-K under 7.01, 8.01 or 9.01 in 20.
"""

from __future__ import annotations

import logging
import re
from datetime import date
from multiprocessing import Pool

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_events_more as RM
from veyra.research.intraday import r3_ref as R
from veyra.research.intraday import r4_features as RF
from veyra.research.intraday import r4_ft_text as T
from veyra.research.intraday import r4_release as Q

log = logging.getLogger(__name__)
OUT = R.ROOT.parent / "r5" / "tables"
TEXT, EVENTS = OUT / "release_cash.parquet", OUT / "first_print.parquet"
FIRST, LAST = date(2010, 1, 1), date(2021, 12, 31)
NI = re.compile(r"^(consolidated )?net (income|earnings|loss|\(loss\))")
DAY = pl.duration(days=1)

# ------------------------------------------------------------------ the press releases


def _read(job) -> dict:
    """Net income at the top of the cash-flow statement, operating cash flow and total assets."""
    cik, accn, acc, text = job
    tab = T.rows(text.lower().replace("\u2019", "'"))
    out = {"cik": cik, "accn": accn, "accepted": acc}

    def first(rows, pat):
        return next((n for lab, n in rows if len(n) >= 2 and pat.search(lab.strip())), None)

    at = next(
        (i for i, (lab, n) in enumerate(tab) if len(n) >= 2 and T.LAB["cfo"].search(lab.strip())),
        None,
    )
    ni = None if at is None else first(reversed(tab[max(0, at - 45) : at]), NI)
    cfo = None if at is None else tab[at][1]
    for k, v in (("ni", ni), ("cfo", cfo), ("assets", first(tab, T.LAB["assets"]))):
        out[k], out[k + "_was"] = (float(v[0]), float(v[1])) if v else (None, None)
    return out


def read_releases() -> None:
    out = []
    with Pool(4) as pool:
        for y in range(FIRST.year, LAST.year + 1):
            f = pl.scan_parquet(T.SECTIONS / f"year={y}" / "8-K.parquet").filter(
                (pl.col("section") == "EX-99") & pl.col("accepted").is_not_null())  # fmt: skip
            ciks = f.select(pl.col("cik").unique()).collect()["cik"].sort().to_list()
            for i in range(0, len(ciks), 300):
                q = f.filter(pl.col("cik").is_in(ciks[i : i + 300])).select(
                    "cik", "accn", "accepted", "n_words", "text").collect()  # fmt: skip
                low = pl.col("text").str.to_lowercase()
                some = low.str.contains("operating activities", literal=True) & low.str.contains(
                    "cash flow", literal=True)  # fmt: skip
                shown = q.group_by("accn").agg(statement=some.any())
                q = q.sort("n_words", descending=True).unique(
                    "accn", keep="first", maintain_order=True
                )
                q = q.with_columns(pl.col("text").str.slice(0, 120_000))
                rows = pool.map(
                    _read, q.select("cik", "accn", "accepted", "text").rows(), chunksize=40
                )
                out.append(pl.DataFrame(rows, schema=_SCHEMA).join(shown, on="accn"))
                del q
            log.info("press releases %d", y)
    OUT.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(pl.concat(out).sort("cik", "accepted"), TEXT)


_SCHEMA = {"cik": pl.String, "accn": pl.String, "accepted": pl.Datetime("us", "UTC")} | {
    k: pl.Float64 for k in ("ni", "ni_was", "cfo", "cfo_was", "assets", "assets_was")}  # fmt: skip

# ------------------------------------------------------------------ the periodic reports


def reports() -> pl.DataFrame:
    """One row per 10-Q or 10-K: its own year-to-date figures, this year's and last year's."""
    f = (
        pl.scan_parquet(RM.SEC / "facts.parquet")
        .filter(pl.col("item").is_in(["cfo", "net_income", "assets"]), pl.col("form").is_in(["10-Q", "10-K"]),
                pl.col("filed").is_between(FIRST, LAST),
                pl.col("end") <= pl.col("filed") + pl.duration(days=1))  # not a mistyped period still to come
        .select("cik", "accn", "form", "item", "tag", "start", "end", "val").collect()
    )  # fmt: skip
    days = (pl.col("end") - pl.col("start")).dt.total_days() + 1
    cap = pl.when(pl.col("form") == "10-K").then(380).otherwise(290)
    flow = f.filter(pl.col("item") == "cfo").with_columns(days=days).filter(pl.col("days") <= cap)
    flow = flow.sort(
        "cik", "accn", "end", "days", "tag", descending=[False, False, True, True, True]
    )
    me = ["cik", "accn"]
    head = flow.unique(me, keep="first", maintain_order=True).select(
        *me, "form", "start", "end", "days", cfo="val"
    )
    # the income of the cash-flow statement includes the minorities' where there are any
    prefer = {"ProfitLoss": 0, "NetIncomeLoss": 1}
    ni = f.filter(pl.col("item") == "net_income").with_columns(
        o=pl.col("tag").replace_strict(prefer, default=2, return_dtype=pl.Int8))  # fmt: skip

    def same(x: pl.DataFrame, back: int, name: str) -> pl.DataFrame:
        """The value of the filing for the head period moved ``back`` days."""
        lag, slack = pl.duration(days=back), 16 if back else 4
        z = head.select(*me, a="start", b="end").join(
            x.select(*me, "start", "end", "val", "o"), on=me
        )
        da = (pl.col("a") - lag - pl.col("start")).dt.total_days().abs()
        db = (pl.col("b") - lag - pl.col("end")).dt.total_days().abs()
        z = (
            z.with_columns(off=da + db)
            .filter(da <= slack, db <= slack)
            .sort(*me, "o", "off", "end", "val")
        )
        return z.unique(me, keep="first", maintain_order=True).select(
            *me, pl.col("val").alias(name)
        )

    cf = flow.with_columns(
        o=pl.when(pl.col("tag").str.ends_with("ContinuingOperations"))
        .then(1)
        .otherwise(0)
        .cast(pl.Int8)
    )
    a = f.filter(pl.col("item") == "assets").join(head.select(*me, b="end"), on=me).filter(
        (pl.col("b") - pl.col("end")).dt.total_days().abs() <= 4).sort(*me, "end").unique(me, keep="last", maintain_order=True)  # fmt: skip
    out = (
        head.join(same(ni, 0, "ni"), on=me, how="left").join(same(ni, 364, "ni_was"), on=me, how="left")
        .join(same(cf, 364, "cfo_was"), on=me, how="left").join(a.select(*me, assets="val"), on=me, how="left")
    )  # fmt: skip
    q = pl.scan_parquet(RM.SEC / "filings.parquet").filter(
        pl.col("form").is_in(["10-Q", "10-K"]), pl.col("accepted").is_not_null()).select(*me, "accepted").collect()  # fmt: skip
    out = out.join(q.unique(me), on=me).sort("cik", "accepted")
    # a report on an earlier period than the company's last one is a late or repeated filing
    newest = pl.col("end").cum_max().shift(1).over("cik")
    return out.filter((pl.col("end") > newest).fill_null(True))


RAW = ("ni", "ni_was", "cfo", "cfo_was")


def _score(x: pl.DataFrame, name: str, cols: list[str], assets: str = "assets") -> pl.DataFrame:
    a, b, c, d = (pl.col(k) for k in cols)
    v = pl.when(pl.col(assets) > 0).then((a - b - c + d) / pl.col(assets))
    return x.with_columns(v.alias(name)).with_columns(pl.when(pl.col(name).abs() < 1).then(name))


def _places(x: pl.DataFrame, name: str) -> pl.DataFrame:
    """Percentiles of a score: ``p_`` now, ``b_`` the previous quarter's, ``a_`` a year ago's."""
    x = x.sort("accepted", "accn")
    x = x.with_columns(Q._trailing(x, name).alias("p_" + name)).sort("cik", "accepted")
    near = pl.col("accepted").diff().over("cik") < pl.duration(days=140)
    x = x.with_columns(
        pl.when(near).then(pl.col("p_" + name).shift(1).over("cik")).alias("b_" + name)
    )
    old = (
        x.select("cik", back="accepted", ago=pl.col("p_" + name))
        .sort("back")
        .rename({"ago": "a_" + name})
    )
    x = x.with_columns(at=pl.col("accepted") - 364 * DAY).sort("at")
    x = x.join_asof(old, left_on="at", right_on="back", by="cik", strategy="nearest", tolerance="25d",
                    check_sortedness=False)  # fmt: skip
    return x.drop("at", "back").sort("cik", "accepted")


def filings_scored() -> pl.DataFrame:
    x = reports()
    prev = {
        c: pl.col(c).shift(1).over("cik").alias("l_" + c) for c in (*RAW, "start", "end", "days")
    }
    x = x.with_columns(**{"l_" + c: e for c, e in prev.items()})
    same_year = ((pl.col("start") - pl.col("l_start")).dt.total_days().abs() <= 7) & (
        (pl.col("end") - pl.col("l_end")).dt.total_days().is_between(75, 110))  # fmt: skip
    first = pl.col("days") <= 110
    x = x.with_columns(*[
        pl.when(first).then(pl.col(c)).when(same_year).then(pl.col(c) - pl.col("l_" + c)).alias("q_" + c)
        for c in RAW])  # fmt: skip
    x = _score(_score(x, "printed", list(RAW)), "quarter", ["q_" + c for c in RAW])
    return _places(_places(x, "printed"), "quarter")


def releases_scored(rep: pl.DataFrame) -> pl.DataFrame:
    """The first results release of each quarter (a second 8-K within 20 days is a correction)."""
    f = (
        pl.scan_parquet(RM.SEC / "filings.parquet")
        .filter(pl.col("form") == "8-K")
        .select("cik", "accn", "items")
    )
    r = pl.read_parquet(TEXT).join(
        f.collect().unique(["cik", "accn"]), on=["cik", "accn"], how="left"
    )
    r = r.filter(pl.col("items").fill_null("").str.contains("2.02", literal=True)).sort(
        "cik", "accepted"
    )
    r = r.filter((pl.col("accepted").diff().over("cik") > 20 * DAY).fill_null(True))
    last = rep.select("cik", *[pl.col(c).alias("l_" + c) for c in (*RAW, "assets", "end", "days", "form")],
                      l_at="accepted").sort("l_at")  # fmt: skip
    r = r.sort("accepted").join_asof(last, left_on="accepted", right_on="l_at", by="cik", strategy="backward",
                                     allow_exact_matches=False, tolerance="200d", check_sortedness=False)  # fmt: skip
    # the last report must be the quarter before the one released: it ended 95 to 190 days ago
    gone = (pl.col("accepted").dt.date() - pl.col("l_end")).dt.total_days()
    ok = gone.is_between(95, 190) & (pl.col("l_assets") > 0) & (pl.col("assets") > 0)
    unit = None
    for k in (1.0, 1e3, 1e6):  # the release is in dollars, thousands or millions
        hit = pl.when(ok & (pl.col("assets") * k / pl.col("l_assets")).is_between(0.5, 2)).then(
            pl.lit(k)
        )
        unit = hit if unit is None else pl.coalesce(unit, hit)
    r = r.with_columns(unit=unit)
    r = r.with_columns(*[
        pl.when(pl.col("l_form") == "10-K").then(pl.col(c))
        .otherwise(pl.col(c) - pl.col("l_" + c) / pl.col("unit")).alias("q_" + c) for c in RAW])  # fmt: skip
    r = r.with_columns(
        *[pl.when(pl.col("unit").is_not_null()).then("q_" + c).alias("q_" + c) for c in RAW]
    )
    r = _score(_score(r, "printed", list(RAW)), "quarter", ["q_" + c for c in RAW])
    return _places(_places(r, "printed"), "quarter")


# ------------------------------------------------------------------ events


def _silent(x: pl.DataFrame) -> pl.Series:
    """Filings with no results 8-K in 80 days, no headline figures in 45 and no other news 8-K in 20."""
    k = pl.scan_parquet(RM.SEC / "filings.parquet").filter(
        pl.col("form") == "8-K", pl.col("accepted").is_not_null()).select("cik", "items", at="accepted").collect()  # fmt: skip
    k = k.with_columns(pl.col("items").fill_null("")).sort("at")
    h = pl.read_parquet(RF.ROOT / "headline_numbers.parquet", columns=["security_id", "ts"]).rename(
        {"ts": "at"}
    )
    out = x.select("security_id", "cik", "accepted").with_row_index("i").sort("accepted")
    quiet = pl.lit(True)
    for n, (table, by, days) in enumerate((
        (k.filter(pl.col("items").str.contains("2.02", literal=True)), "cik", 80),
        (h.with_columns(pl.col("at").cast(pl.Datetime("us", "UTC"))).sort("at"), "security_id", 45),
        (k.filter(pl.col("items").str.contains(r"7\.01|8\.01|9\.01")), "cik", 20),
    )):  # fmt: skip
        c = f"at{n}"
        out = out.join_asof(table.select(by, "at", pl.col("at").alias(c)), left_on="accepted", right_on="at",
                            by=by, strategy="backward", check_sortedness=False).drop("at", strict=False)  # fmt: skip
        quiet = quiet & (pl.col(c).is_null() | (pl.col("accepted") - pl.col(c) > days * DAY))
    return out.with_columns(q=quiet).sort("i")["q"]


def _kind(x: pl.DataFrame, source: str, state: pl.Expr) -> list[pl.DataFrame]:
    out = []
    for name in ("printed", "quarter"):
        p, b, a = (pl.col(k + name) for k in ("p_", "b_", "a_"))
        echo = (
            pl.when(a.is_null())
            .then(pl.lit("na"))
            .when(a <= 0.1)
            .then(pl.lit("echo"))
            .otherwise(pl.lit("deed"))
        )
        z = x.filter(p.is_not_null()).with_columns(state=state, echo=echo)
        z = z.select("security_id", kind=pl.lit(f"^{source}_{name}"), ts="accepted", known="accepted", ref="accn", side=pl.lit(-1),
                     value="lag", x=p, y=b, tag=pl.col("state") + "|" + pl.col("echo"), flag=pl.lit(False))  # fmt: skip
        out.append(z)
    return out


def events() -> pl.DataFrame:
    rep = filings_scored()
    rel = releases_scored(rep)
    log.info("reports %d, releases %d", rep.height, rel.height)
    e = RM._by_security(rep)
    r = rel.select("cik", r_at="accepted", cfo_shown="cfo", statement="statement").sort("r_at")
    e = e.sort("accepted").join_asof(r, left_on="accepted", right_on="r_at", by="cik", strategy="backward",
                                     tolerance="80d", check_sortedness=False)  # fmt: skip
    own = pl.col("r_at").dt.date() > pl.col("end")  # the release of this quarter, not of the last
    e = e.with_columns(
        lag=pl.when(own).then((pl.col("accepted") - pl.col("r_at")).dt.total_minutes() / 1440)
    )
    e = e.with_columns(silent=_silent(e))
    state = (
        pl.when(own.fill_null(False) & pl.col("cfo_shown").is_not_null()).then(pl.lit("seen"))
        .when(own.fill_null(False) & ~pl.col("statement")).then(pl.lit("absent"))
        .when(own.fill_null(False)).then(pl.lit("bad"))
        .when("silent").then(pl.lit("none")).otherwise(pl.lit("unknown"))
    )  # fmt: skip
    out = _kind(e, "fil", state)
    out += _kind(RM._by_security(rel).with_columns(lag=pl.lit(0.0)), "rel", pl.lit("seen"))
    x = pl.concat(out, how="vertical_relaxed").filter(
        pl.col("ts").dt.date().is_between(RF.LO, LAST)
    )
    x = RD._on_session(x).filter(pl.col("session") <= LAST).drop("ts")
    return x.sort("session", "security_id", "t", "kind", "ref")


def add(D) -> None:
    """The year's events, put into ``Data.ev`` (so that the look-ahead test cuts and scrambles them)."""
    if D.ev is None:
        return
    e = pl.scan_parquet(EVENTS).filter(pl.col("session").dt.year() == D.year).collect()
    e = e.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    e = e.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    e = e.select(*[(pl.col(c) if c in e.columns else pl.lit(None)).cast(t).alias(c)
                   for c, t in D.ev.schema.items()])  # fmt: skip
    D.ev = pl.concat([D.ev, e]).sort("d", "t", "j", "kind", "ref")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    if not TEXT.exists():
        read_releases()
    write_parquet_atomic(events(), EVENTS)
