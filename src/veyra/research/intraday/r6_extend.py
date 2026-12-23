"""Bring round 6's own tables from 2021 to 2023 (``python -m veyra.research.intraday.r6_extend <table> ...``).

The rules were found on 2012-2021 and their tables ended there. The owner opened 2022-2023 for them on 2026-12-23.
Each table is built by its own builder over the longer span, in a scratch folder. Then the rows of 2012-2021 that
the rules were judged on are kept **as they are** and only the later rows are added. How well the new build repeats
the old rows is printed: that is the test that nothing in the builder or its inputs has moved.

With the holdout open (``VEYRA_HOLDOUT=open`` on its own data root) the same goes one step further: rows to the end of
2023 are kept and those of 2024-2026 added. The owner asked for that on 2026-12-23, for the frozen book (``r6_holdout``).
"""

from __future__ import annotations

import logging
import sys
from collections.abc import Callable
from datetime import date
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


def join(old: Path, new: pl.DataFrame, late: pl.Expr, key: list[str], bump: str | None = None) -> None:
    """Add the rows of ``new`` that are ``late`` to the table ``old``; earlier rows stay. ``bump``: a row number that
    must not repeat an old one."""
    a = pl.read_parquet(old)
    early, add = new.filter(~late.fill_null(False)), new.filter(late)
    if n := a.filter(late).height:
        if n > add.height / 2:
            log.info("%s already has later rows, left alone", old.name)
            return
        # a tail that ran over the end of 2021 with the sources cut there: the new build knows the rest
        a = a.filter(~late.fill_null(False))
        log.info("%s: %d rows from %d on replaced", old.name, n, A)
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
    join(old, x, pl.col("filed_ny") >= SPLIT, ["security_id", "accn", "start", "known"])


def coverage() -> None:
    from veyra.research.intraday import r4_links as M

    join(M.COVER, M.coverage(range(A - 1, Z + 1)), pl.col("known") >= SPLIT, ["src_id", "dst_id", "known", "common"])


def tech() -> None:
    from veyra.research.intraday import r4_links2 as M

    join(M.TECH, M.tech(range(A - 1, Z + 1)), pl.col("known") >= SPLIT, ["src_id", "dst_id", "known", "cites"])


def release() -> None:
    from veyra.research.intraday import r4_ft_text as M

    f = NEW / "ft_release.parquet"
    if not f.exists():
        M.releases(range(A - 2, Z + 1), f)
    late = pl.col("accepted").dt.date() >= SPLIT
    x = pl.read_parquet(f).with_columns(
        [pl.lit(None, t).alias(c) for c, t in pl.read_parquet_schema(R4 / "ft_release.parquet").items()
         if c not in pl.read_parquet_schema(f)])  # fmt: skip
    join(R4 / "ft_release.parquet", x, late, ["cik", "accn", "cash_flow", "n_labels", "chars"])


def falls() -> None:
    from veyra.research.intraday.rules import _falls6 as M

    M.OUT = NEW
    M.build()
    late = pl.col("session") >= SPLIT
    join(R6 / "falls_news.parquet", pl.read_parquet(NEW / "falls_news.parquet"), late, ["security_id", "session", "t", "cls"])
    join(R6 / "falls_spread.parquet", pl.read_parquet(NEW / "falls_spread.parquet"), late, ["security_id", "session", "cents"])


def flows() -> None:
    from veyra.research.intraday.rules import _flow_more, _open6_retail, _r4flow

    for m in (_open6_retail, _flow_more, _r4flow):
        m.build(range(A, Z + 1))


def pay() -> None:
    from veyra.research.intraday.rules import _lean6 as M

    M.PAY = NEW / "lean_pay.parquet"
    M.build_pay(Z)
    join(R6 / "lean_pay.parquet", pl.read_parquet(M.PAY), pl.col("s") >= _first_session(), ["security_id", "s", "y", "surge"])


def dividends() -> None:
    from veyra.research.intraday.rules import _events5 as M

    M.OUT = NEW
    M.build(doses=range(A - 2, Z))
    x = pl.read_parquet(NEW / "dividends.parquet")
    join(R5 / "dividends.parquet", x, pl.col("p") >= _first_session(), ["security_id", "p", "x", "y", "known"])
    c = pl.read_parquet(NEW / "dose_cuts.parquet")
    log.info("dose cuts, new build: %s; before: %s", c.rows(), pl.read_parquet(R5 / "dose_cuts.parquet").rows()[-2:])
    join(R5 / "dose_cuts.parquet", c, pl.col("year") >= SPLIT.year, ["year", "median"])


def filings() -> None:
    from veyra.research.intraday.rules import _filings6 as M

    M.OUT = NEW
    if not (NEW / "filings6_pinned.parquet").exists():
        M.build()
    s0 = _first_session()

    def new(n):
        return pl.read_parquet(NEW / f"filings6_{n}.parquet")

    join(R6 / "filings6_buys.parquet", new("buys"), pl.col("session") >= SPLIT, ["security_id", "session", "t", "ref", "value"])
    join(R6 / "filings6_levels.parquet", new("levels"), pl.col("date") >= SPLIT, ["security_id", "date", "level"], bump="n")
    join(R6 / "filings6_insiders.parquet", new("insiders"), pl.col("s") >= s0, ["security_id", "s", "side", "kind"])
    join(R6 / "filings6_owners.parquet", new("owners"), pl.col("s") >= s0, ["security_id", "s", "side", "kind"])
    join(R6 / "filings6_pinned.parquet", new("pinned"), pl.col("date") >= SPLIT, ["security_id", "date", "deal", "vol"])


def sales() -> None:
    """After ``release``."""
    from veyra.research.intraday.rules import _filings6 as F
    from veyra.research.intraday.rules import _filings6b as M

    F.OUT = NEW
    M.build()
    late = pl.col("session") >= SPLIT
    join(R6 / "filings6b_sales.parquet", pl.read_parquet(NEW / "filings6b_sales.parquet"), late, ["security_id", "session", "ref", "value"])
    join(R6 / "filings6b_late.parquet", pl.read_parquet(NEW / "filings6b_late.parquet"), late, ["security_id", "session", "ref", "x"])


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
    join(R6 / "openings_pinned.parquet", pl.read_parquet(M.PINNED), pl.col("session") >= SPLIT, ["security_id", "session", "kind"])


def news() -> None:
    """Holdout only, like ``events`` and ``grids``: 2022-2023 were in these from the start."""
    from veyra.research.intraday import r3_data as M

    old, M.NEWS = M.NEWS, NEW / "news.parquet"
    M.build_news()
    join(old, pl.read_parquet(M.NEWS), pl.col("session") >= SPLIT, ["security_id", "session", "t", "kind", "ref"])


def events() -> None:
    """``r3_events_more`` keeps its own old rows."""
    from veyra.research.intraday import r3_data as RD
    from veyra.research.intraday import r3_events as M
    from veyra.research.intraday import r3_events_more as MORE

    old, M.EVENTS = RD.EVENTS, NEW / "events.parquet"
    M.build()
    join(old, pl.read_parquet(M.EVENTS), pl.col("session") >= SPLIT, ["security_id", "session", "t", "kind", "ref", "side"])
    MORE.build()


def grids() -> None:
    """Norms, signed flow and the retail flags of the added years."""
    from veyra.research.intraday import r3_data, r3_flow, r3_retail

    years = list(range(A, Z + 1))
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
