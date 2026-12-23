"""Do ``decide_market.py`` and ``build_flow.py`` equal research? An offline check on 2012-2021.

``python -m veyra_live.replay_market --years 2012-2021 [--trade SH-02]`` feeds past sessions to the live rules: research's
minutes, openings, events, text links and threshold lists, and the shares of private investors that ``build_flow.shares`` makes of
the counted trades. Stock, session, side, minute, entry, hedge, ratio and exit are compared with the engine's stored trades, for
LD-12 the minute of the item it leaves on, and beside them what the rule says of the trade: how many of the industry fell, whether
the riser is alone, the place of the gap and that of the share. Returns are not looked at.

The picture that the rules get is cut as the scanner cuts it: only names of which :func:`decide_market.may_fall` or ``may_rise``
says that they came near. As in ``replay.py``, whose view of a year this uses, a decision that the engine could not price is looked
up in its inputs, and what has no reason there is printed as unexplained.

``--scan 10`` puts the scanner itself through so many drawn sessions of each year instead: it looks at research's minutes as they
come, now and then too late, and begins anew at noon. What the rules decide by its pictures, minute by minute, must be
what they decide by the whole session.
"""

from __future__ import annotations

import argparse
import math
import random
from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from datetime import date, timedelta
from functools import cached_property, lru_cache
from itertools import accumulate
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy as np
import polars as pl

from veyra.finra import threshold
from veyra.links import common, graph
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_data as RD

from . import build_flow as BF
from . import decide_market as DM
from . import early, scan
from . import replay as R
from .build_links import TEXT_NEAR, Lists
from .links import Link
from .model import Decision, NewsEvent, Norm
from .norms import DRUGS, OIL
from .replay_events import compare, windows
from .replay_facts import calendar
from .settings import LIVE

JUDGED = R.R3.parent / "r5" / "judged"
OUT = LIVE / "replay_market"
FILES = {
    "SH-02": JUDGED / "f403_who_sells__SH-02_fourth_or_later_sector_fund_as_hedge.parquet",
    "LD-12": JUDGED / "f450_morning_after_jump__LD-12_risers_since_the_open_lone_and_in_a_herd.parquet",
    "ST-02": JUDGED / "f458_who_trades__ST-02_trade_twenty_deepest_gaps_household_names.parquet",
}
ENTRY = {"SH-02": "market", "LD-12": "market", "ST-02": "open"}
SAID = {"SH-02": ("touched", "k", "herd", "herd"), "LD-12": ("lone", "lone"), "ST-02": ("place", "place", "household", "m_retail")}
OVER = 390
SLOPE = 60  # sessions of the beta to a fund of its own
ROWS = 800  # sessions of a name that ``r3_retail.flags`` can look back on
WORKERS = 3  # processes of 3 GB, a part of it only mapped from the disk


class Year(R.Year):
    """A year of the engine's inputs, and what these three rules want beside."""

    def __init__(self, year: int) -> None:
        super().__init__(year)
        self.year, self.x = year, MP.load_year(year, ("high",))
        more = pl.read_parquet(R.R3 / "days" / f"{year}.parquet", columns=["date", "security_id", "sic", "j"])
        x = self.table.join(more.filter(pl.col("j") >= 0).drop("j"), on=["date", "security_id"])
        self.by_day = {d: g for (d,), g in x.partition_by("date", as_dict=True).items()}

    def names(self, s: date) -> dict[str, Norm]:
        """The norms of a session with the fund of the own industry, by ``f407.own_fund``."""
        out = {r["security_id"]: replace(R.norm(r), sic=str(r["sic"] or "")) for r in self.by_day[s].iter_rows(named=True)}
        for i, n in out.items():
            own = "XBI" if n.sic in DRUGS else "XOP" if n.sic in OIL else ""
            beta = self._slope(s, i, own) if own else n.beta_sec
            out[i] = replace(n, fund=own or n.sector or "SPY", beta_fund=beta if math.isfinite(beta) else 1.0)
        return out

    def _slope(self, s: date, i: str, fund: str) -> float:
        if (s, fund) not in self._slopes:
            h = RD._history(self.year)
            e = int(np.searchsorted(h["dates"], np.datetime64(s, "D")))
            y = h["ret"][max(e - SLOPE, 0) : e].astype(np.float64)
            z = y[:, [self._j[self.etf[s][fund].security_id]]]
            ok = np.isfinite(y) & np.isfinite(z)
            with np.errstate(invalid="ignore", divide="ignore"):
                b = np.where(ok, y * z, 0).sum(axis=0) / np.where(ok, z * z, 0).sum(axis=0)
            self._slopes[s, fund] = np.where(ok.sum(axis=0) >= SLOPE // 2, np.clip(b, 0, 3), np.nan)
        return float(self._slopes[s, fund][self._j[i]])

    @cached_property
    def _slopes(self) -> dict:
        return {}

    # ---- the session as the scanner sees it

    def path(self, s: date, i: str) -> DM.Path:
        low, close = (np.asarray(x, np.float64).tolist() for x in (self.m.low[self.d[s], self._j[i]], self.b.close[self.d[s], :, self._j[i]]))
        return DM.Path(OVER, tuple(low), tuple(accumulate(close, lambda a, b: b if b == b else a)))

    def openings(self, s: date) -> dict[str, SimpleNamespace]:
        """Without the time of the first trade, research knows the price after the first five minutes with a trade."""
        traded = np.isfinite(self.b.close[self.d[s]])
        first = np.where(traded.any(axis=0), DM.GRID * (traded.argmax(axis=0) + 1), 10_000).tolist()
        x = self.by_day[s].select("security_id", "open", "open_t")
        return {i: SimpleNamespace(price=math.nan if p is None else p, t=first[self._j[i]] if t is None else t) for i, p, t in x.iter_rows()}

    def seen(self, s: date, names: dict[str, Norm]) -> DM.Seen:
        """The whole session: the minutes of the names that came near, and how all opened."""
        with np.errstate(invalid="ignore"):
            low = np.fmin.reduce(self.m.low[self.d[s]], axis=1).astype(np.float64).tolist()
            high = np.fmax.reduce(self.x.high[self.d[s]], axis=1).astype(np.float64).tolist()
        opens, spy = self.openings(s), self.etf[s]["SPY"].security_id
        index = self.path(s, spy)
        moves = [x for t in range(DM.GRID, OVER + 1, DM.GRID) if (x := DM.since_open(index, opens[spy], t)) == x] or [math.nan]
        ends, near = (min(moves), max(moves)), [spy]
        for i, n in names.items():
            j = self._j[i]
            if DM.may_fall(n, low[j]) or DM.may_rise(n, high[j], low[j], ends):
                near.append(i)
        return DM.Seen(OVER, {i: self.path(s, i) for i in near}, opens)


def settle(y: Year, s: date, names: dict[str, Norm], seen: DM.Seen, rule: Callable[[DM.Seen], DM.Decided]) -> DM.Decided:
    """Asked as live: minutes that the rule misses are read, and it is asked again."""
    while True:
        x = rule(seen)
        need = {n.symbol for n in x.missing if n.what == "bars"} - seen.paths.keys()
        if not need:
            return x
        seen = replace(seen, paths={**seen.paths, **{i: y.path(s, i) for i in need}})


def _events(y: Year) -> list[NewsEvent]:
    first = max(date(R.FIRST, 1, 1), y.sessions[0] - timedelta(days=6))
    return [e for e in R.news_events(first, y.sessions[-1]) if e.kind in ("article", "8-K")]


def sh02(y: Year) -> Iterator[tuple[Decision, int]]:
    for s, days, news in windows(y, _events(y)):
        names = y.names(s)
        x = DM.falls(days[-2:], news, names, y.seen(s, names), OVER)
        assert not x.missing, x.missing
        yield from ((d, OVER) for d in x.trades)


def text_lists(year: int) -> Lists:
    """As ``replay_peers.lists``, with research's list of similar annual reports alone."""
    since = date(year, 1, 1) - timedelta(days=graph.MAX_AGE_DAYS["tnic3"] + 10)
    edges = pl.scan_parquet(common.edges_path("tnic3")).filter(pl.col("known").is_between(since, date(year, 12, 31))).collect()
    return Lists(calendar(), "tnic3", {"tnic3": edges}, graph._member_sets(), np.zeros(0), np.zeros((0, 0)), [])


class _Text:
    """The ten nearest by text on a session, looked up when the first is asked for."""

    def __init__(self, known: Lists, session: date) -> None:
        self._known, self._session = known, session

    @cached_property
    def _links(self) -> dict[str, tuple[Link, ...]]:
        x = self._known._graph("tnic3", self._known.looks(self._session)[0]).filter(pl.col("rank") <= TEXT_NEAR)
        return {i: tuple(Link(k, math.nan, ("text",)) for k in to) for i, to in x.group_by("src").agg("dst").iter_rows()}

    def get(self, i: str, default: tuple) -> tuple[Link, ...]:
        return self._links.get(i, default)


def ld12(y: Year) -> Iterator[tuple[Decision, int]]:
    known, out = text_lists(y.year), threshold_lists()
    for s, days, news in windows(y, _events(y)):
        if y.by_day[s]["early"].any():
            continue  # the engine does not ask for trades of the session then
        names, text, listed = y.names(s), _Text(known, s), out.get(s, frozenset())
        seen, spy = y.seen(s, names), y.etf[s]["SPY"]
        x = settle(y, s, names, seen, lambda z: DM.risers(days[-2:], news, names, spy, text, listed, z, OVER))  # noqa: B023
        assert not x.missing, x.missing
        for d in x.trades:
            own = [e for e in news.events if e.security_id == d.security_id]
            lot = [SimpleNamespace(id=d.id, label="LD-12", symbol=d.symbol)]
            yield d, next((k for k in range(d.t, OVER) if own and DM.leaving(days[-2:], own, names, lot, k)), OVER)


def st02(y: Year) -> Iterator[tuple[Decision, int]]:
    cal, listed = calendar(), threshold_lists()
    ranked = y.table.filter(pl.col("member") & (pl.col("rank") < DM.SHORTS))["security_id"].unique()
    a, z = y.sessions[0], y.sessions[-1]
    count = BF.counts(BF.SINCE, z, ranked).sort("session_date")
    count = pl.concat([count.filter(pl.col("session_date") < a).group_by("security_id").tail(ROWS), count.filter(pl.col("session_date") >= a)])
    volume = BF.volumes(max(a - timedelta(days=40), date(R.FIRST, 1, 1)), z).filter(pl.col("security_id").is_in(ranked.implode()))
    if y.year > R.FIRST:  # research has the days of the year before only of names that were on its grid then
        old = MP.load_year(y.year - 1, ()).ids
        volume = volume.filter((pl.col("session_date") >= a) | pl.col("security_id").is_in(old))
    for s in y.sessions:
        if y.by_day[s]["early"].any():
            continue
        i, names, last = cal.index(s), y.names(s), {}
        here = count.filter(pl.col("session_date") == s)  # where its trades have a hole, research judges nothing
        share = dict(BF.shares(s, cal[max(i - BF.WINDOW, 0) : i], count, volume).join(here, on="security_id", how="semi").iter_rows())
        while (x := DM.deepest(cal[i - 1 : i + 1], names, last, share, listed.get(s, frozenset()))).missing:
            last |= {n.symbol: y.last(s, n.symbol) for n in x.missing}
        yield from ((d, OVER) for d in x.trades)


@lru_cache(maxsize=1)
def threshold_lists() -> dict[date, frozenset[str]]:
    """Every market's list, by the session on which it was known."""
    x = threshold.load().filter(pl.col("security_id").is_not_null(), pl.col("known") <= date(R.LAST, 12, 31))
    return {d: frozenset(i) for d, i in x.group_by("known").agg("security_id").iter_rows()}


# --------------------------------------------------------------------------- the scanner


class Past(scan.Scanner):
    """The scanner without its thread, on a session of research's: it looks when it is told to, at the minute it is told."""

    def __init__(self, y: Year, s: date, names: dict[str, Norm]) -> None:
        self._y, self._s, self._opens = y, s, y.openings(s)
        k = y.d[s]
        with np.errstate(invalid="ignore"):
            self._low = np.fmin.accumulate(np.asarray(y.m.low[k], np.float64), axis=1)
            self._high = np.fmax.accumulate(np.asarray(y.x.high[k], np.float64), axis=1)
        super().__init__(self, names, y.etf[s]["SPY"], s)
        self.look_at = 0

    def _start(self, picture):
        return SimpleNamespace(picture=scan.Look())

    def snapshot(self, _: float) -> SimpleNamespace:
        """The market's, after ``look_at`` minutes."""
        m, bar = self.look_at - 1, SimpleNamespace(start=self._bell + (self.look_at - 1) * scan.MINUTE)
        low, high = self._low[:, m].tolist(), self._high[:, m].tolist()
        return SimpleNamespace(names={i: SimpleNamespace(low=low[j], high=high[j], bar=bar) for i, j in self._y._j.items()})

    def _paths(self, names: list[Norm], until: int) -> dict[str, DM.Path]:
        whole = {n.security_id: self._y.path(self._s, n.security_id) for n in names}
        return {i: DM.Path(until, p.low[:until], p.price[: until // DM.GRID]) for i, p in whole.items()}

    def _openings(self, ids: Iterable[str]) -> dict[str, early.Opened]:
        return {i: early.Opened(o.price, o.t, auction=True) if o.t <= self.look_at else early.Opened()
                for i in ids if (o := self._opens.get(i))}  # fmt: skip

    def look(self, minute: int) -> None:
        self.look_at = minute
        with mock.patch.object(scan, "now", lambda: self._bell + minute * scan.MINUTE + scan.LATE):
            self._reader.picture = self._look(None, self._reader.picture)
        if why := self._reader.picture.failing:
            raise RuntimeError(why)


def scanned(job: tuple[int, int]) -> pl.DataFrame:
    """The decisions of drawn sessions, by the whole session and by the scanner."""
    year, n = job
    y, known, listed, dice, rows = Year(year), text_lists(year), threshold_lists(), random.Random(year), []
    days_ = set(dice.sample([s for s in y.sessions if not y.by_day[s]["early"].any()], n))
    for s, days, news in windows(y, _events(y)):
        if s not in days_:
            continue
        names, text, out, spy = y.names(s), _Text(known, s), listed.get(s, frozenset()), y.etf[s]["SPY"]

        def decide(seen: DM.Seen, at: int) -> list[DM.Decided]:
            return [DM.falls(days[-2:], news, names, seen, at),  # noqa: B023
                    DM.risers(days[-2:], news, names, spy, text, out, seen, at)]  # noqa: B023, fmt: skip

        whole = [d for k in (0, 1) for d in settle(y, s, names, y.seen(s, names), lambda z: decide(z, OVER)[k]).trades]  # noqa: B023
        eye, by_eye = Past(y, s, names), {}
        for m in range(scan.FIRST, scan.LAST + 5):
            if m == 150:  # a restart
                eye = Past(y, s, names)
            if dice.random() < 0.1:
                continue  # this look failed
            for _ in range(2):
                eye.look(m)
                got = decide(eye.seen, m)
                eye.ask(q for x in got for q in x.missing)
            assert not any(x.missing for x in got), got
            by_eye |= {d.id: (d, m) for x in got for d in x.trades if d.id not in by_eye}
        ids = {d.id: d for d in whole}
        rows += [(s, i, i in ids, i in by_eye, i in ids and i in by_eye and ids[i] == by_eye[i][0] and ids[i].inputs == by_eye[i][0].inputs,
                  by_eye[i][1] - by_eye[i][0].t if i in by_eye else None) for i in ids | by_eye]  # fmt: skip
    return pl.DataFrame(rows, orient="row", schema={
        "session": pl.Date, "id": pl.String, "whole": pl.Boolean, "scanner": pl.Boolean, "same": pl.Boolean, "late": pl.Int64})  # fmt: skip


RULES: dict[str, Callable[[Year], Iterable[tuple[Decision, int]]]] = {"SH-02": sh02, "LD-12": ld12, "ST-02": st02}

# --------------------------------------------------------------------------- comparison


def ours(trade: str, year: int) -> pl.DataFrame:
    y, out = Year(year), []
    for x, left in RULES[trade](y):
        marks = [float(x.inputs[k]) for k in SAID[trade][::2]]
        out.append((x.security_id, x.session, x.side, x.t, x.entry, x.limit, x.hedge, x.ratio, x.session,
                    "close" if left == OVER else "gone", left, y.unpriced(x, 0) or
                    ("left before it was bought" if left < x.t + R.WIDTH else ""), *marks))  # fmt: skip
    return pl.DataFrame(out, orient="row", schema={
        "security_id": pl.String, "session": pl.Date, "side": pl.Int8, "t": pl.Int32, "entry": pl.String, "limit": pl.Float64,
        "hedge": pl.String, "ratio": pl.Float64, "x_session": pl.Date, "out": pl.String, "left": pl.Int64, "unpriced": pl.String,
        **dict.fromkeys(SAID[trade][::2], pl.Float64)})  # fmt: skip


def research(trade: str, year: int) -> pl.DataFrame:
    x = pl.scan_parquet(FILES[trade]).filter(pl.col("session").dt.year() == year).collect()
    said = SAID[trade]
    return x.select(
        "security_id", "session", "side", "t", "hedge", "x_session", "x_flag", limit=pl.lit(None, pl.Float64), ratio="beta",
        entry=pl.lit(ENTRY[trade]), out=pl.col("x_kind").replace_strict({2: "close"}, default="gone", return_dtype=pl.String),
        left=pl.col("exit_t").fill_null(OVER).cast(pl.Int64),
        **{f"{k}_r": pl.col(c).cast(pl.Float64) for k, c in zip(said[::2], said[1::2], strict=True)})  # fmt: skip


def one(job: tuple[str, int]) -> pl.DataFrame:
    trade, year = job
    x = compare(ours(trade, year), research(trade, year))
    other = [pl.when(pl.col("left") != pl.col("left_r")).then(pl.lit("other minute of the exit"))]
    other += [pl.when((pl.col(k) - pl.col(f"{k}_r")).abs() > 1e-9).then(pl.lit(f"other {k}")) for k in SAID[trade][::2]]
    # research adds up the returns behind its betas in single precision
    near = (pl.col("result") == "other ratio") & ((pl.col("ratio") - pl.col("ratio_r")).abs() < 1e-6)
    same = (pl.col("result") == "same") | near
    if trade == "ST-02":  # back after months out of the table: research judges its marks by the old days, and it is counted there
        few = (pl.col("household") - pl.col("household_r")).abs().is_between(1e-9, 0.003)
        other.insert(0, pl.when(few).then(pl.lit("same, the place among one name fewer")))
    return x.with_columns(trade=pl.lit(trade), result=pl.when(same).then(pl.coalesce(*other, pl.lit("same"))).otherwise("result"))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--years", default=f"{R.FIRST}-{R.LAST}", help="2015 or 2012-2021")
    p.add_argument("--trade", choices=list(RULES), action="append", help="default: all")
    p.add_argument("--workers", type=int, default=WORKERS)
    p.add_argument("--scan", type=int, default=0, help="put the scanner through so many sessions of each year instead")
    p.add_argument("--out", type=Path, default=OUT)
    args = p.parse_args()
    lo, _, hi = args.years.partition("-")
    years = list(range(int(lo), int(hi or lo) + 1))
    if not years or years[0] < R.FIRST or years[-1] > R.LAST:
        p.error(f"only {R.FIRST}-{R.LAST} may be replayed")
    args.out.mkdir(parents=True, exist_ok=True)
    trades = args.trade or list(RULES)
    with ProcessPoolExecutor(min(args.workers, WORKERS), max_tasks_per_child=1) as pool:
        if args.scan:
            x = pl.concat(pool.map(scanned, [(y, args.scan) for y in years]))
            print(x.group_by("whole", "scanner", "same", pl.col("late").clip(0, 3)).len().sort("len", descending=True))
            return
        parts = list(pool.map(one, [(k, y) for k in trades for y in years]))
    for i, trade in enumerate(trades):
        x = pl.concat(parts[i * len(years) : (i + 1) * len(years)])
        x.write_parquet(args.out / f"{trade}.parquet")
        print(f"{trade}, {args.years}")
        for result, n in x.group_by("result").len().sort("len", descending=True).iter_rows():
            print(f"  {n:6}  {result}")


if __name__ == "__main__":
    main()
