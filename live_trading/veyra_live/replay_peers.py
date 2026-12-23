"""Do ``decide_peers.py`` and the links of ``build_links.py`` equal research? An offline check on 2012-2021.

``python -m veyra_live.replay_peers --years 2012-2021`` feeds past sessions, with research's link tables and events, to
the live rules, asking for prices as the engine does, and compares every decision twice:

- with the orders that research's own rules give (stock, side, minute, limit, hedge and its ratio, what is implied);
- with the engine's stored trades. It drops what it cannot price; the reason is looked up in its inputs, a limit
  that did not fill among them, and what has none is printed as unexplained.

``--text tenk`` puts our own list of similar annual reports in place of ``tnic3`` and prints how many orders stay the
same: a count, not a check. ``--speed`` times the rules. Returns are not looked at.
"""

from __future__ import annotations

import argparse
import math
import time
from bisect import bisect_left
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from datetime import date, datetime, timedelta

import numpy as np
import polars as pl

from veyra.links import common, graph
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3, r3_confirm, r5_run
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday.rules import _links4 as L4

from . import replay as R
from .build_links import Lists
from .decide_news import News
from .decide_peers import OWN, Evening, Morning, decide
from .links import Links, grouped
from .model import Decision, NewsEvent
from .settings import LIVE, NY

OUT = LIVE / "replay_peers"
WORKERS = 2  # processes of 3 GB
STORED = {
    "LL25": R.R3 / "book" / "LL25__ex.parquet", "LL21": R.R3 / "book" / "LL21__ex.parquet",
    "L-04": R.R3.parent / "r5" / "judged" / "f301_limit__L-04_main_limit_at_a_third.parquet",
}  # fmt: skip
KEY = ["trade", "security_id", "session"]
SCHEMA = {"trade": pl.String, "security_id": pl.String, "session": pl.Date, "side": pl.Int8, "t": pl.Int32,
          "hedge": pl.String, "ratio": pl.Float64, "limit": pl.Float64, "implied": pl.Float64, "unpriced": pl.String}  # fmt: skip


def calendar() -> list[date]:
    return [d for d in r3.calendar()["date"].to_list() if d.year <= R.LAST]


def events(first: date, last: date) -> list[NewsEvent]:
    """What the research puts on the sessions from ``first`` to ``last``: as ``replay.news_events``, and offerings and 13Ds."""
    more = pl.scan_parquet(R.R3 / "events.parquet").filter(
        pl.col("session").is_between(first, last) & pl.col("kind").is_in(["offering", "13D"])).collect()  # fmt: skip
    out = R.news_events(first, last)
    for k, i, s, t, ref in more.select("kind", "security_id", "session", "t", "ref").iter_rows():
        at = datetime(s.year, s.month, s.day, tzinfo=NY) + timedelta(minutes=569 + t)  # wall clock
        out.append(NewsEvent(k, i, at, ref=ref or ""))
    return sorted((e for e in out if e.kind in OWN), key=lambda e: e.at)


def lists(year: int, text: str) -> Lists:
    """Research's tables, and its returns of the year's names."""
    ids = MP.load_year(year, ()).ids
    since = date(year, 1, 1) - timedelta(days=max(graph.MAX_AGE_DAYS.values()) + 10)  # what is older is stale all year
    edges = {k: pl.scan_parquet(common.edges_path(k)).filter(pl.col("known").is_between(since, date(year, 12, 31))).collect()
             for k in (text, "news_bz", "own13f", "customer")}  # fmt: skip
    for k, p in (("cover", L4.r4_links.COVER), ("tech", L4.r4_links2.TECH)):
        edges[k] = pl.scan_parquet(p).filter(pl.col("known").dt.year() == year).collect()
    h = RD._history(year)
    return Lists(calendar(), text, edges, graph._member_sets(), h["dates"], h["resid"], ids)


class Prices:
    """What the live sources would say, by name: the security id stands in for the symbol."""

    def __init__(self, y: R.Year) -> None:
        self.y, self.j = y, {s: j for j, s in enumerate(y.m.ids)}
        self.close = {(d, i): c for d, i, c in y.table.select("date", "security_id", "close").iter_rows()}

    def of(self, session: date) -> tuple[dict[str, float], dict[str, Evening]]:
        d = self.y.d[session]

        def last(x: np.ndarray) -> np.ndarray:
            ok = np.isfinite(x)
            at = x.shape[1] - 1 - ok[:, ::-1].argmax(axis=1)
            return np.where(ok.any(axis=1), x[np.arange(len(x)), at], np.nan)

        pre = last(np.asarray(self.y.m.ext_close[d, :, : R.PRE])).astype(float).tolist()
        # the evening before the first session of the year is in another file; research does without it
        eve = {i: Evening(math.nan, math.nan, 0) for i in self.j}
        if d:
            x, day = np.asarray(self.y.m.ext_close[d - 1, :, R.PRE + 1 :]), self.y.sessions[d - 1]
            p, n = last(x).astype(float).tolist(), np.isfinite(x).sum(axis=1).tolist()
            eve = {i: Evening(p[j], self.close.get((day, i)) or math.nan, n[j]) for i, j in self.j.items()}
        return dict(zip(self.j, pre, strict=True)), eve


def mornings(year: int, text: str) -> Iterator[tuple[R.Year, Morning, dict, dict]]:
    """Each session's inputs without a price, and the prices and evenings to ask for."""
    y, known, cal = R.Year(year), lists(year, text), calendar()
    a = cal.index(y.sessions[0])
    ev = events(max(cal[max(a - 2, 0)], date(R.FIRST, 1, 1)), y.sessions[-1])
    at, px = [e.at for e in ev], Prices(y)
    mcap = pl.scan_parquet(R.R3 / "days" / f"{year}.parquet").select("date", "security_id", "mcap").collect()
    table = y.table.join(mcap, on=["date", "security_id"]).partition_by("date", as_dict=True)
    for i, s in enumerate(y.sessions, a):
        since, to = (datetime(d.year, d.month, d.day, 12, tzinfo=NY) for d in (cal[i - 3], s))
        news = News(ev[bisect_left(at, since) : bisect_left(at, to)], since, to)
        names = {r["security_id"]: replace(R.norm(r), mcap=math.nan if r["mcap"] is None else r["mcap"])
                 for r in table[(s,)].iter_rows(named=True)}  # fmt: skip
        m = Morning(cal[i - 3 : i + 1], news, names, y.etf[s]["SPY"], Links(s, *grouped(known.rows(s))), {}, {})
        yield y, m, *px.of(s)


def settle(m: Morning, last: dict, evening: dict) -> tuple[list[Decision], int, int]:
    """The decisions, asked for as live: with no prices first, then with those missing. And how many were asked for."""
    got = {"last": {}, "evening": {}}
    while True:
        x = decide(replace(m, last=got["last"], evening=got["evening"]))
        if not x.missing:
            return x.trades, len(got["last"]), len(got["evening"])
        for n in x.missing:
            got[n.what][n.symbol] = {"last": last, "evening": evening}[n.what][n.symbol]


def unpriced(y: R.Year, x: Decision) -> str:
    if (why := y.unpriced(x, 0)) or x.limit is None:
        return why
    here = (pl.col("date") == x.session) & (pl.col("security_id") == x.security_id)
    return "" if (x.limit - y.table.row(by_predicate=here, named=True)["open"]) * x.side > 0 else "limit not filled"


def ours(year: int, text: str) -> pl.DataFrame:
    out = []
    for y, m, last, evening in mornings(year, text):
        for x in settle(m, last, evening)[0]:
            out.append((x.trade, x.security_id, x.session, x.side, x.t, x.hedge, x.ratio, x.limit,
                        x.inputs["implied"], unpriced(y, x)))  # fmt: skip
    print(f"  {year}: {len(out)} decisions", flush=True)
    return pl.DataFrame(out, schema=SCHEMA, orient="row")


def orders(year: int) -> pl.DataFrame:
    """What research's own rules order, before the engine drops anything."""
    (l04,) = (v for v in r5_run._module("f301_limit").VARIANTS if v.name == "main: limit at a third")
    rules = {"LL25": r3_confirm.variant("f67_earnings_peers", "LL25", "evening reports, larger reporter"),
             "LL21": r3_confirm.variant("f67_earnings_peers", "LL21", "opening auction, blind"), "L-04": l04}  # fmt: skip
    D, parts = RD.load(year), []
    days = pl.scan_parquet(R.R3 / "days" / f"{year}.parquet")
    sigma = days.select(pl.col("date").alias("session"), "security_id", "sigma").collect()
    for k, v in rules.items():
        x = v.fn(D).with_columns(trade=pl.lit(k))
        if k == "L-04":
            x = x.join(sigma, on=["session", "security_id"]).with_columns(
                implied=pl.col("want") * pl.col("sigma"), ratio=pl.col("beta"))  # fmt: skip
        else:  # a dollar of the hedge for a dollar of the stock
            x = x.with_columns(implied=pl.col("want") / 1e4, ratio=pl.lit(1.0), limit=pl.lit(None, pl.Float64))
        parts.append(x.select(pl.col(c).cast(SCHEMA[c]) for c in SCHEMA if c != "unpriced"))
    return pl.concat(parts)


def stored(years: list[int]) -> pl.DataFrame:
    parts = []
    for k, p in STORED.items():
        x = pl.scan_parquet(p).filter(pl.col("session").dt.year().is_in(years)).with_columns(trade=pl.lit(k))
        if k != "L-04":
            x = x.with_columns(limit=pl.lit(None, pl.Float64))
        parts.append(x.select(*KEY, "side", "t", "hedge", pl.col("beta").alias("ratio"), "limit").collect())
    return pl.concat(parts)


def compare(a: pl.DataFrame, b: pl.DataFrame, traded: bool) -> pl.DataFrame:
    """Every decision of ours (``a``) and of research (``b``) with ``result``."""
    x = a.join(b.with_columns(there=pl.lit(True)), on=KEY, how="full", coalesce=True, suffix="_r")
    differs = [pl.when(pl.col(c) != pl.col(f"{c}_r")).then(pl.lit(f"other {c}")) for c in ("side", "t", "hedge")]
    for c in ("ratio", "limit", "implied"):
        if f"{c}_r" in x.columns:
            far = (pl.col(c) - pl.col(f"{c}_r")).abs() > 1e-6 * pl.col(f"{c}_r").abs()
            differs.append(pl.when(far | (pl.col(c).is_null() != pl.col(f"{c}_r").is_null())).then(pl.lit(f"other {c}")))
    first = pl.col("session") == pl.col("session").min().over(pl.col("session").dt.year())
    ll25 = b.filter(pl.col("trade") == "LL25").select("security_id", "session", "side", gives_way=pl.lit(True))
    x = x.with_columns(_side=pl.coalesce("side", "side_r")).join(
        ll25, left_on=["security_id", "session", "_side"], right_on=["security_id", "session", "side"], how="left")  # fmt: skip
    why = pl.when(pl.col("unpriced") == "").then(pl.lit("UNEXPLAINED")).otherwise("unpriced") if traded else pl.lit("UNEXPLAINED")
    return x.with_columns(
        result=pl.when(pl.col("side").is_null() & (pl.col("trade") == "LL21") & pl.col("gives_way"))
        .then(pl.lit("only research: gives way to LL25"))
        .when(pl.col("side").is_null() & first).then(pl.lit("only research: first session of the year"))
        .when(pl.col("side").is_null()).then(pl.lit("only research: UNEXPLAINED"))
        .when(pl.col("there").is_null()).then(pl.lit("only ours: ") + why)
        .when(pl.lit(traded) & (pl.col("unpriced") != "")).then(pl.lit("traded, though: ") + pl.col("unpriced"))
        .otherwise(pl.coalesce(*differs, pl.lit("same")))).sort(KEY)  # fmt: skip


def table(x: pl.DataFrame) -> None:
    n = x.group_by("trade", "result").len().sort("trade", "len", descending=[False, True])
    for trade, result, k in n.iter_rows():
        print(f"  {trade:5} {k:6}  {result}")


def speed(year: int) -> None:
    """How long one call takes, by session, with every price at hand."""
    ms, ask, eve = [], [], []
    for _, m, last, evening in mornings(year, "tnic3"):
        _, a, b = settle(m, last, evening)
        full, t0 = replace(m, last=last, evening=evening), time.perf_counter()
        decide(full)
        ms.append(1000 * (time.perf_counter() - t0))
        ask.append(a)
        eve.append(b)
    for what, v in (("ms a call", ms), ("prices asked for", ask), ("evenings asked for", eve)):
        print(f"  {what}: median {np.median(v):.0f}, 99% {np.quantile(v, 0.99):.0f}, most {max(v):.0f}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--years", default=f"{R.FIRST}-{R.LAST}", help="2015 or 2012-2021")
    p.add_argument("--text", choices=("tnic3", "tenk"), default="tnic3")
    p.add_argument("--speed", action="store_true")
    args = p.parse_args()
    lo, _, hi = args.years.partition("-")
    years = list(range(int(lo), int(hi or lo) + 1))
    if not years or years[0] < R.FIRST or years[-1] > R.LAST:
        p.error(f"only {R.FIRST}-{R.LAST} may be replayed")
    if args.speed:
        return speed(years[-1])
    OUT.mkdir(parents=True, exist_ok=True)

    def every(f, *a) -> pl.DataFrame:
        with ProcessPoolExecutor(WORKERS, max_tasks_per_child=1) as pool:
            return pl.concat(pool.map(f, years, *([x] * len(years) for x in a)))

    a = every(ours, args.text)
    if args.text != "tnic3":
        b = every(ours, "tnic3")
        x = a.join(b, on=[*KEY, "side"], how="full", coalesce=True, suffix="_r")
        n = x.group_by("trade").agg(
            pl.col("t").count().alias(args.text), pl.col("t_r").count().alias("tnic3"),
            (pl.col("t").is_not_null() & pl.col("t_r").is_not_null()).sum().alias("both")).sort("trade")  # fmt: skip
        return print(n)
    for name, b, traded in (("orders", every(orders), False), ("trades", stored(years), True)):
        x = compare(a, b, traded)
        x.write_parquet(OUT / f"{name}_{args.years}.parquet")
        print(f"against research's {name}, {args.years}")
        table(x)


if __name__ == "__main__":
    main()
