"""Bring round 6's own tables from 2021 to 2023 (``python -m veyra.research.intraday.r6_extend <table> ...``).

The rules were found on 2012-2021 and their tables ended there. The owner opened 2022-2023 for them on 2026-12-23.
Each table is built by its own builder over the longer span, in a scratch folder. Then the rows of 2012-2021 that
the rules were judged on are kept **as they are** and only the later rows are added. How well the new build repeats
the old rows is printed: that is the test that nothing in the builder or its inputs has moved.

A table can be brought further again and again as the data grows: the rows of the added years are then replaced as a whole by the
new build's, for a source that came late (the SEC's insider data, by quarter) fills in sessions that a table already covers.
A build that ends before the calendar does is an error, not a table; only sources that come by quarter are let off (``until``).

With the holdout open (``VEYRA_HOLDOUT=open`` on its own data root) the same goes one step further: rows to the end of
2023 are kept and those of 2024-2026 added. The owner asked for that on 2026-12-23, for the frozen book (``r6_holdout``).
"""

from __future__ import annotations

import logging
import sys
from collections.abc import Callable
from datetime import date, timedelta
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
ROOT = R.ROOT.parent
R4, R5, R6 = ROOT / "r4", ROOT / "r5" / "tables", ROOT / "r6" / "tables"
A, Z = (2024, config.RESEARCH_END.year) if config.HOLDOUT_OPEN else (2022, 2023)  # the years to add
NEW = ROOT / "r6" / f"to{Z}"
SPLIT = date(A, 1, 1)


def _first_session() -> int:
    from veyra.research.intraday.rules import _calx as X

    return int((X.sessions() < SPLIT).sum())


def _last_session() -> int:
    from veyra.research.intraday.rules import _calx as X

    return len(X.sessions()) - 1


def _last(silence: int = 0) -> date:
    """The last session of the calendar, or ``silence`` days before it for a table without rows on every day."""
    from veyra.research.intraday import r3

    return r3.calendar()["date"].max() - timedelta(days=silence)


def _old(f: Path) -> bool:
    """Whether a scratch file is missing or older than the calendar's last year, which every longer data set rebuilds."""
    return not f.exists() or f.stat().st_mtime < R.days_path(Z).stat().st_mtime


def _same_sessions(years) -> None:
    """The bars, the minutes and the calendar must have grown together before anything is laid out on them."""
    from veyra.research.intraday import bars, minute_panel, r3

    cal = r3.calendar()["date"]
    for y in years:
        days = cal.filter(cal.dt.year() == y).to_numpy().astype("datetime64[D]")
        b = bars.load_year(y, fields=()).dates.astype("datetime64[D]")
        if not (minute_panel.same_grid(y) and list(days) == list(b)):
            raise RuntimeError(f"{y}: bars5, bars1 and r3/days have different sessions or names: build those first")


def join(old: Path, new: pl.DataFrame, late: pl.Expr, key: list[str], bump: str | None = None,
         until: pl.Expr | None = None) -> None:  # fmt: skip
    """Put the rows of ``new`` that are ``late`` in the place of those of the table ``old``; earlier rows stay. ``bump``: a row
    number that must not repeat an old one. ``until``: true of the rows at the calendar's end, of which ``new`` must
    have one; without it the table ends where its source does."""
    a = pl.read_parquet(old)
    early, add = new.filter(~late.fill_null(False)), new.filter(late)
    if until is None:
        log.warning("%s: ends where its source does, not compared with the calendar", old.name)
    elif not new.filter(until).height:
        raise RuntimeError(f"{old.name}: the new build ends before the calendar does ({_last()})")
    if n := a.filter(late).height:
        if add.height < n / 2:
            raise RuntimeError(f"{old.name}: {n} rows from {A} on, the new build has {add.height}: is a source missing?")
        again = a.filter(late).join(add, on=key, how="semi", nulls_equal=True).height
        a = a.filter(~late.fill_null(False))
        log.info("%s: %d rows from %d on replaced, %d of them in the new build", old.name, n, A, again)
    same = a.join(early, on=key, how="semi", nulls_equal=True).height
    if bump:
        add = add.with_columns(pl.col(bump) + a[bump].max() + 1)
    log.info("%s: %d old rows, %d of them in the new build (%d rows before %d); %d added",
             old.name, a.height, same, early.height, A, add.height)  # fmt: skip
    write_parquet_atomic(pl.concat([a, add.select(a.columns).cast(dict(a.schema))]), old)


def calls() -> None:
    from veyra.research.intraday import r4_calls as M

    old, M.OUT = M.OUT, NEW / "call_clock.parquet"
    M.build()
    x = pl.read_parquet(M.OUT)
    join(old, x, pl.col("filed_ny") >= SPLIT, ["security_id", "accn", "start", "known"],
         until=pl.col("filed_ny") >= _last(14))  # fmt: skip


def coverage() -> None:
    from veyra.research.intraday import r4_links as M

    join(M.COVER, M.coverage(range(A - 1, Z + 1)), pl.col("known") >= SPLIT, ["src_id", "dst_id", "known", "common"],
         until=pl.col("known") >= _last(45))  # fmt: skip


def tech() -> None:
    from veyra.research.intraday import r4_links2 as M

    join(M.TECH, M.tech(range(A - 1, Z + 1)), pl.col("known") >= SPLIT, ["src_id", "dst_id", "known", "cites"],
         until=pl.col("known") >= _last(100))  # fmt: skip


def release() -> None:
    from veyra.research.intraday import r4_ft_text as M

    f = NEW / "ft_release.parquet"
    if _old(f):
        M.releases(range(A - 2, Z + 1), f)
    late = pl.col("accepted").dt.date() >= SPLIT
    x = pl.read_parquet(f).with_columns(
        [pl.lit(None, t).alias(c) for c, t in pl.read_parquet_schema(R4 / "ft_release.parquet").items()
         if c not in pl.read_parquet_schema(f)])  # fmt: skip
    join(R4 / "ft_release.parquet", x, late, ["cik", "accn", "cash_flow", "n_labels", "chars"],
         until=pl.col("accepted").dt.date() >= _last(14))  # fmt: skip


def falls() -> None:
    from veyra.research.intraday.rules import _falls6 as M

    M.OUT = NEW
    M.build()
    late = pl.col("session") >= SPLIT
    join(R6 / "falls_news.parquet", pl.read_parquet(NEW / "falls_news.parquet"), late, ["security_id", "session", "t", "cls"],
         until=pl.col("session") >= _last())  # fmt: skip
    join(R6 / "falls_spread.parquet", pl.read_parquet(NEW / "falls_spread.parquet"), late, ["security_id", "session", "cents"])


def flows() -> None:
    from veyra.research.intraday.rules import _flow_more, _open6_retail, _r4flow

    _same_sessions(range(A, Z + 1))
    for m in (_open6_retail, _flow_more, _r4flow):
        m.build(range(A, Z + 1))


def pay() -> None:
    from veyra.research.intraday.rules import _lean6 as M

    M.PAY = NEW / "lean_pay.parquet"
    M.build_pay(Z)
    join(R6 / "lean_pay.parquet", pl.read_parquet(M.PAY), pl.col("s") >= _first_session(), ["security_id", "s", "y", "surge"],
         until=pl.col("s") >= _last_session() - 5)  # fmt: skip


def dividends() -> None:
    from veyra.research.intraday.rules import _events5 as M

    M.OUT = NEW
    M.build(doses=range(A - 2, Z))
    x = pl.read_parquet(NEW / "dividends.parquet")
    join(R5 / "dividends.parquet", x, pl.col("p") >= _first_session(), ["security_id", "p", "x", "y", "known"],
         until=pl.col("p") >= _last_session())  # fmt: skip
    c = pl.read_parquet(NEW / "dose_cuts.parquet")
    log.info("dose cuts, new build: %s; before: %s", c.rows(), pl.read_parquet(R5 / "dose_cuts.parquet").rows()[-2:])
    join(R5 / "dose_cuts.parquet", c, pl.col("year") >= SPLIT.year, ["year", "median"], until=pl.col("year") >= Z)


def filings() -> None:
    from veyra.research.intraday.rules import _filings6 as M

    M.OUT = NEW
    if _old(NEW / "filings6_pinned.parquet"):
        M.build()
    s0 = _first_session()

    def new(n):
        return pl.read_parquet(NEW / f"filings6_{n}.parquet")

    join(R6 / "filings6_buys.parquet", new("buys"), pl.col("session") >= SPLIT, ["security_id", "session", "t", "ref", "value"])
    join(R6 / "filings6_levels.parquet", new("levels"), pl.col("date") >= SPLIT, ["security_id", "date", "level"], bump="n")
    join(R6 / "filings6_insiders.parquet", new("insiders"), pl.col("s") >= s0, ["security_id", "s", "side", "kind"])
    join(R6 / "filings6_owners.parquet", new("owners"), pl.col("s") >= s0, ["security_id", "s", "side", "kind"])
    join(R6 / "filings6_pinned.parquet", new("pinned"), pl.col("date") >= SPLIT, ["security_id", "date", "deal", "vol"],
         until=pl.col("date") >= _last())  # fmt: skip


def sales() -> None:
    """After ``release``."""
    from veyra.research.intraday.rules import _filings6 as F
    from veyra.research.intraday.rules import _filings6b as M

    F.OUT = NEW
    M.build()
    late = pl.col("session") >= SPLIT
    join(R6 / "filings6b_sales.parquet", pl.read_parquet(NEW / "filings6b_sales.parquet"), late, ["security_id", "session", "ref", "value"])
    join(R6 / "filings6b_late.parquet", pl.read_parquet(NEW / "filings6b_late.parquet"), late, ["security_id", "session", "ref", "x"],
         until=pl.col("session") >= _last(14))  # fmt: skip


def holders() -> None:
    from veyra.research.intraday.rules import _gaps6b as M

    M.HOLDERS = NEW / "gaps6b_holders.parquet"
    M.build_holders(Z)
    # the old table's last quarter was public in March of the year after
    last = pl.read_parquet(R6 / "gaps6b_holders.parquet")["day"].max()
    join(R6 / "gaps6b_holders.parquet", pl.read_parquet(M.HOLDERS), pl.col("day") > last, ["security_id", "day", "value"])


def pinned() -> None:
    from veyra.research.intraday.rules import _open6 as M

    M.PINNED = NEW / "openings_pinned.parquet"
    M.build_pinned(2012, Z)
    join(R6 / "openings_pinned.parquet", pl.read_parquet(M.PINNED), pl.col("session") >= SPLIT, ["security_id", "session", "kind"],
         until=pl.col("session") >= _last())  # fmt: skip


def news() -> None:
    """Holdout only, like ``events`` and ``grids``: 2022-2023 were in these from the start."""
    from veyra.research.intraday import r3_data as M

    old, M.NEWS = M.NEWS, NEW / "news.parquet"
    M.build_news()
    join(old, pl.read_parquet(M.NEWS), pl.col("session") >= SPLIT, ["security_id", "session", "t", "kind", "ref"],
         until=pl.col("session") >= _last())  # fmt: skip


def events() -> None:
    """``r3_events_more`` keeps its own old rows."""
    from veyra.research.intraday import r3_data as RD
    from veyra.research.intraday import r3_events as M
    from veyra.research.intraday import r3_events_more as MORE

    old, M.EVENTS = RD.EVENTS, NEW / "events.parquet"
    M.build()
    join(old, pl.read_parquet(M.EVENTS), pl.col("session") >= SPLIT, ["security_id", "session", "t", "kind", "ref", "side"],
         until=pl.col("session") >= _last())  # fmt: skip
    MORE.build()
    if pl.scan_parquet(MORE.OUT).select(pl.col("session").max()).collect().item() < _last():
        raise RuntimeError(f"{MORE.OUT.name} ends before the calendar does ({_last()})")


def grids() -> None:
    """Norms, signed flow and the retail flags of the added years."""
    from veyra.research.intraday import r3_data, r3_flow, r3_retail

    years = list(range(A, Z + 1))
    _same_sessions(years)
    r3_data.build(years)
    r3_flow.build(years)
    r3_retail.build(years)


def peers() -> None:
    """Holdout only: our own 10-K list in TNIC-3's place from the day its last release goes stale (550 days)."""
    from datetime import timedelta

    from veyra.links import common, graph

    if not config.HOLDOUT_OPEN:
        raise PermissionError("TNIC-3 is still valid in the open years")
    a, b = common.load_edges("tnic3"), common.load_edges("tenk")
    a = a.filter(pl.col("known") <= date(2024, 12, 31))
    stale = a["known"].max() + timedelta(days=graph.MAX_AGE_DAYS["tnic3"])
    b = b.filter((pl.col("known") >= stale) & (pl.col("period") > a["period"].max()))
    common.write_edges("tnic3", pl.concat([a, b.select([c for c in b.columns if c in a.columns])], how="diagonal_relaxed"))
    log.info("peers: ours from %s, %d lists, last known %s", stale, b["period"].n_unique(), b["known"].max())


TABLES: dict[str, Callable[[], None]] = {
    f.__name__: f
    for f in (calls, coverage, tech, release, falls, flows, pay, dividends, filings, sales, holders, pinned, peers, news, events, grids)
}  # fmt: skip

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    NEW.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:]:
        log.info("--- %s", name)
        TABLES[name]()
