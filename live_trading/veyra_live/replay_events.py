"""Do ``decide_events.py`` and its readers of facts equal research? An offline check on 2012-2021.

``python -m veyra_live.replay_events --years 2012-2021 [--trade EV34]`` reads research's raw headlines, filing
texts and bars with the live readers, feeds the facts to the live rules and compares stock, session, side, minute,
entry, limit, hedge, ratio and exit with the engine's stored trades. ``--facts 20`` compares the facts of the
headlines themselves with research's tables, on so many drawn sessions. Returns are not looked at.

As in ``replay.py``, whose view of a year this uses, every decision that the engine could not price is looked up
in the engine's inputs, and what has no reason there is printed as unexplained.
"""

from __future__ import annotations

import argparse
import random
from bisect import bisect_left
from collections.abc import Callable, Iterator
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

import polars as pl

from . import decide_events as DE
from . import facts as F
from . import replay as R
from .decide_news import News, barred
from .model import LAST_OPEN, Decision, NewsEvent
from .replay_facts import (
    articles,
    calendar,
    calls,
    compare_headlines,
    names,
    noon,
    paid,
    pins,
    report_events,
    reports_begin,
    who,
)
from .settings import LIVE

R3 = R.R3
BOOK = R3.parent / "r6" / "book"
JUDGED = R3.parent / "r5" / "judged"
OUT = LIVE / "replay_events"
FILES = {
    "EV34": BOOK / "EV34__ex.parquet",
    "EV129": BOOK / "EV129__ex.parquet",
    "UD-03": JUDGED / "f426_fair_open__UD-03_main_pinned_targets_12_bp_under_the_fair_start_to_the_close.parquet",
    "LW-01": JUDGED / "f454_last_word__LW-01_main_results_or_a_call_today_close_to_open.parquet",
    "FI-13": JUDGED / "f451_quiet_filings__FI-13_both_fifths_no_table_in_the_release.parquet",
}


def windows(y: R.Year, ev: list[NewsEvent]) -> Iterator[tuple[date, list[date], News]]:
    """Each session with the sessions up to it and the events since the previous close."""
    cal, ev = calendar(), sorted(ev, key=lambda e: e.at)
    at = [e.at for e in ev]
    for s in y.sessions:
        i = cal.index(s)
        a, z = noon(cal[i - 1]), noon(s) + timedelta(hours=8)
        yield s, cal[: i + 1], News(ev[bisect_left(at, a) : bisect_left(at, z)], a, z)


def headlines(y: R.Year) -> Iterator[tuple[date, list[date], News]]:
    year = y.sessions[0].year
    x = articles(year - 1) + articles(year)
    return windows(y, F.dividend_events(x, who, paid()) + F.coverage_events(x, who))


def ev34(y: R.Year) -> Iterator[Decision]:
    for s, days, news in headlines(y):
        yield from DE.dividends(days[-2:], news, names(y, s), DE.LAST_DAY + 10)


def ev129(y: R.Year) -> Iterator[Decision]:
    year = y.sessions[0].year
    old = articles(year - 1) + articles(year)
    at = [a.at for a in old]
    for s, days, news in headlines(y):
        if not any(e.kind == "coverage" for e in news.events):
            continue
        days = days[-F.BACK - 2 :]
        had = F.brokers(old[bisect_left(at, noon(days[0])) : bisect_left(at, noon(days[-1]))], who, days)
        yield from DE.coverage(days[-2:], news, names(y, s), had)


def ud03(y: R.Year) -> Iterator[Decision]:
    first = max(date(R.FIRST, 1, 1), y.sessions[0] - timedelta(days=6))
    for s, days, news in windows(y, R.news_events(first, y.sessions[-1])):
        yield from R.settle(DE.pinned, y, s, days[-2:], news, names(y, s), pins(y, s))


def lw01(y: R.Year) -> Iterator[Decision]:
    first = max(date(R.FIRST, 1, 1), y.sessions[0] - timedelta(days=6))
    ev = [e for e in R.news_events(first, y.sessions[-1]) if e.kind in ("release", "8-K")]
    for s, days, news in windows(y, ev):
        here, said, current, need = names(y, s), calls(s), {}, True
        while need:  # as live: it asks for the prices that it misses
            x = DE.last_word(days[-2:], news, here, y.etf[s], said, current)
            need = x.missing
            current |= {n.symbol: float(y.b.close[y.d[s], DE.AT_CLOSE // 5 - 1, y._j[n.symbol]]) for n in need}
        yield from x.trades


def fi13(y: R.Year) -> Iterator[Decision]:
    a, z = y.sessions[0] - timedelta(days=6), y.sessions[-1] + timedelta(days=1)
    for s, days, news in windows(y, [e for e in report_events() if a <= e.at.date() <= z]):
        yield from DE.late_table(days[-2:], news, names(y, s))


# --------------------------------------------------------------------------- comparison

RULES: dict[str, Callable[[R.Year], Iterator[Decision]]] = {
    "EV34": ev34, "EV129": ev129, "UD-03": ud03, "LW-01": lw01, "FI-13": fi13}  # fmt: skip


def unpriced(y: R.Year, x: Decision, days: int) -> str:
    """Why the engine has no price for a decision ("": it has one)."""
    r = y.table.row(by_predicate=(pl.col("date") == x.session) & (pl.col("security_id") == x.security_id), named=True)
    if x.entry != "close":
        why = y.unpriced(x, days)
        return why if why or x.limit is None or r["open"] < x.limit else "limit not filled"
    if r["early"]:
        return "early close"
    if barred(x, R.norm(r), y.low(x)):
        return "Rule 201"
    if not closing(x.session.year).get((x.session, x.security_id)):
        return "no closing-auction volume"
    if x.trade == "FI-13" and x.session < reports_begin(x.security_id):
        return "research has no reports of the company yet"
    return "" if bisect_left(calendar(), x.session) + days < len(calendar()) else "exit after 2021"


@lru_cache(maxsize=1)
def closing(year: int) -> dict[tuple[date, str], float]:
    """The dollars of each closing auction."""
    x = pl.read_parquet(R3 / "days" / f"{year}.parquet", columns=["date", "security_id", "close", "close_vol"])
    return {(d, i): (c or 0) * (v or 0) for d, i, c, v in x.iter_rows()}


def ours(trade: str, years: list[int]) -> pl.DataFrame:
    cal, out = calendar(), []
    for year in years:
        y = R.Year(year)
        for x in RULES[trade](y):
            (e,) = x.exits
            i = bisect_left(cal, x.session) + e.days
            out.append((x.security_id, x.session, x.side, x.t, x.entry, x.limit, x.hedge or None, x.ratio,
                        cal[i] if i < len(cal) else None, "open" if e.at == LAST_OPEN else "close",
                        unpriced(y, x, e.days)))  # fmt: skip
    return pl.DataFrame(out, orient="row", schema={
        "security_id": pl.String, "session": pl.Date, "side": pl.Int8, "t": pl.Int32, "entry": pl.String,
        "limit": pl.Float64, "hedge": pl.String, "ratio": pl.Float64, "x_session": pl.Date, "out": pl.String,
        "unpriced": pl.String})  # fmt: skip


ENTRY = {"EV34": "market", "EV129": "open", "UD-03": "open", "LW-01": "close", "FI-13": "close"}  # the engine's ``Spec``


def research(trade: str, years: list[int]) -> pl.DataFrame:
    x = pl.scan_parquet(FILES[trade]).filter(pl.col("session").dt.year().is_in(years)).collect()
    limit = "limit" if "limit" in x.columns else pl.lit(None, pl.Float64).alias("limit")
    kind = pl.col("x_kind").replace_strict({1: "open", 2: "close"}, default="gone", return_dtype=pl.String)
    return x.select("security_id", "session", "side", "t", limit, "hedge", "x_session", "x_flag", ratio="beta",
                    entry=pl.lit(ENTRY[trade]), out=kind)  # fmt: skip


def compare(a: pl.DataFrame, b: pl.DataFrame) -> pl.DataFrame:
    """Every trade of either side, with ``result``: same, what differs, or on which side it is alone and why."""
    x = a.join(b.with_columns(there=pl.lit(True)), on=["security_id", "session"], how="full", coalesce=True,
               suffix="_r")  # fmt: skip
    slipped = pl.col("x_flag").fill_null("") != ""  # no bar on the exit session: the engine leaves later
    exact = [pl.when(pl.col(c).ne_missing(pl.col(f"{c}_r"))).then(pl.lit(f"other {c}"))
             for c in ("side", "t", "entry", "hedge")]  # fmt: skip
    near = [pl.when((pl.col(c) / pl.col(f"{c}_r") - 1).abs() > 1e-9).then(pl.lit(f"other {c}")) for c in ("limit",)]
    near.append(pl.when(pl.col("hedge").is_not_null() & (pl.col("ratio") != pl.col("ratio_r"))).then(pl.lit("other ratio")))
    left = [pl.when(~slipped & pl.col(c).ne_missing(pl.col(f"{c}_r"))).then(pl.lit(f"other {c}"))
            for c in ("x_session", "out")]  # fmt: skip
    why = pl.when(pl.col("unpriced") == "").then(pl.lit("UNEXPLAINED")).otherwise("unpriced")
    return x.with_columns(
        result=pl.when(pl.col("side").is_null()).then(pl.lit("only research: UNEXPLAINED"))
        .when(pl.col("there").is_null()).then(pl.lit("only ours: ") + why)
        .when(pl.col("unpriced") != "").then(pl.lit("traded, though: ") + pl.col("unpriced"))
        .otherwise(pl.coalesce(*exact, *near, *left, pl.when(slipped).then(pl.lit("same, no bar on the exit session")),
                               pl.lit("same")))
    ).sort("session", "security_id")  # fmt: skip


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--years", default=f"{R.FIRST}-{R.LAST}", help="2015 or 2012-2021")
    p.add_argument("--trade", choices=list(RULES), action="append", help="default: all")
    p.add_argument("--facts", type=int, default=0, help="compare the facts of the headlines of so many sessions instead")
    p.add_argument("--out", type=Path, default=OUT)
    args = p.parse_args()
    lo, _, hi = args.years.partition("-")
    years = list(range(int(lo), int(hi or lo) + 1))
    if not years or years[0] < R.FIRST or years[-1] > R.LAST:
        p.error(f"only {R.FIRST}-{R.LAST} may be replayed")
    if args.facts:
        days = [d for d in calendar() if years[0] <= d.year <= years[-1]]
        print(compare_headlines(random.Random(args.facts).sample(days, args.facts)))
        return
    args.out.mkdir(parents=True, exist_ok=True)
    for trade in args.trade or RULES:
        x = compare(ours(trade, years), research(trade, years))
        x.write_parquet(args.out / f"{trade}.parquet")
        print(f"{trade}, {args.years}")
        for result, n in x.group_by("result").len().sort("len", descending=True).iter_rows():
            print(f"  {n:6}  {result}")


if __name__ == "__main__":
    main()
