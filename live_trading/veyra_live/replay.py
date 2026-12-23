"""Do ``decide.py`` and ``decide_news.py`` take the trades of the research engine? An offline check on
2012-2021.

``python -m veyra_live.replay --years 2012-2021`` feeds past sessions to the live decision functions and
compares stock, session, side, minute, hedge and exit session with the engine's stored trades
(``data/research/intraday/r3/book/<trade>__ex.parquet``). Returns are not looked at.

The inputs are built here from the raw tables (Form 4 lines, news and events, daily reference rows, the
minute and 5-minute panels), not taken from the research rules' own steps: events are grouped, timed
and matched to names by this file and by ``model.py``. Only the table of which issuer CIK a security had
when is shared. Articles and 8-Ks are timed from their publication; of results the table keeps
only the minute, so their time is worked back from it.

The engine cannot price every decision and drops the rest. For each decision without a trade the
reason is looked up in the engine's inputs (``Year.unpriced``); what has none is printed as
unexplained. The same test runs on the matched trades, where it must find nothing.

To add a rule: a function from a :class:`Year` to its decisions, in ``RULES``. The comparison takes
the names of the stored files from the exits of the decisions.
"""

from __future__ import annotations

import argparse
import math
from bisect import bisect_left
from collections import defaultdict
from collections.abc import Callable, Iterator
from datetime import UTC, date, datetime, timedelta
from functools import cached_property, lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.sec import insider as INS

from . import decide
from . import decide_news as DN
from .model import Decision, InsiderBuy, NewsEvent, Norm, session_of
from .settings import ETFS, LIVE, NY, ROOT

FIRST, LAST = 2012, 2021  # later years are sealed or already used up
R3 = ROOT / "data" / "research" / "intraday" / "r3"
OUT = LIVE / "replay"
# the auction records of these sessions, and norms that look back on them, were repaired on
# 2026-12-22; the stored trades were computed again that evening
REPAIRED = date(2016, 3, 28), date(2016, 7, 22)
PRE = 65  # 5-minute buckets from 04:00 to 09:25
WIDTH = 3  # minutes of the engine's entry window
CXO = r"(?i)\b(CEO|CFO|chief\s+executive|chief\s+financial|principal\s+executive|principal\s+financial)"
COLS = ["date", "security_id", "j", "etf", "member", "rank", "ref", "div", "split", "sector", "beta", "beta_sec",
        "sigma", "sig_on", "adv", "ssr_prev", "open_vol20", "open", "open_ok", "open_t", "open_vol",
        "close", "early"]  # fmt: skip


@lru_cache(maxsize=1)
def sessions() -> list[date]:
    """Every session of 2012-2021."""
    x = pl.scan_parquet([R3 / "days" / f"{y}.parquet" for y in range(FIRST, LAST + 1)])
    return x.select(pl.col("date").unique().sort()).collect()["date"].to_list()


class Year:
    """One year of the engine's inputs, by session and security."""

    def __init__(self, year: int) -> None:
        self.m = MP.load_year(year, (*MP.EXTENDED, "px", "volume", "low"))
        self.b = B.load_year(year, fields=("close", "volume"))
        x = pl.read_parquet(R3 / "days" / f"{year}.parquet", columns=COLS).filter(pl.col("j") >= 0)
        self.table = x
        self.sessions = x["date"].unique().sort().to_list()
        self.d = {s: i for i, s in enumerate(self.sessions)}
        self.etf: dict[date, dict[str, Norm]] = defaultdict(dict)
        for r in x.filter(pl.col("etf").is_in(ETFS)).iter_rows(named=True):
            self.etf[r["date"]][r["etf"]] = norm(r)

    def rows(self, keys: pl.DataFrame) -> Iterator[dict]:
        """The reference rows of ``keys`` (``date``, ``security_id``, and what else they carry)."""
        return self.table.join(keys, on=["date", "security_id"]).iter_rows(named=True)

    def premarket(self, session: date, norms: list[Norm]) -> dict[str, float]:
        """The last price from 04:00 to 09:25 by symbol; names without one are left out."""
        x = np.asarray(
            self.m.ext_close[self.d[session], [self._j[n.security_id] for n in norms], :PRE]
        )
        out = {}
        for n, p in zip(norms, x, strict=True):
            p = p[np.isfinite(p)]
            if p.size:
                out[n.symbol] = float(p[-1])
        return out

    def answer(self, session: date, n: DN.Need) -> float | DN.Opened:
        """What a live price source would say about one input of ``decide_news.py``."""
        d, j = self.d[session], self._j[n.symbol]
        if n.what == "last":
            p = self.m.ext_close[d, j, :PRE]
            return float(p[np.isfinite(p)][-1]) if np.isfinite(p).any() else math.nan
        if n.what == "dollars":
            k = slice((n.t - DN.PRE) // 5, PRE)
            return float(np.nansum(self.m.ext_px[d, j, k] * self.m.ext_volume[d, j, k]))
        if n.what == "price":  # bucket 2 ends at 09:45; the panel carries the last trade forward
            return float(self.b.close[d, DN.QUIET_AT // 5 - 1, j])
        return self.opened[session, n.symbol]

    @cached_property
    def opened(self) -> dict[tuple[date, str], DN.Opened]:
        """How every name opened. Without the time of an auction the price is known from the end of the
        first 5 minutes that trade."""
        out = {}
        for r in self.table.select(
            "date", "security_id", "j", "open", "open_t", "open_vol", "open_ok"
        ).iter_rows():
            s, k, j, p, t, v, ok = r
            if t is None:
                traded = np.flatnonzero(self.b.volume[self.d[s], :, j] > 0)
                t = 5 * int(traded[0]) + 5 if traded.size else 10_000
            out[s, k] = DN.Opened(
                math.nan if p is None else p, t, math.nan if v is None else v, bool(ok)
            )
        return out

    @cached_property
    def _j(self) -> dict[str, int]:
        return {s: j for j, s in enumerate(self.m.ids)}

    def low(self, x: Decision) -> float:
        """The lowest price of the session before a decision (NaN: none)."""
        p = self.m.low[self.d[x.session], self._j[x.security_id], : max(x.t, 0)]
        return float(np.nanmin(p)) if np.isfinite(p).any() else math.nan

    def unpriced(self, x: Decision, days: int) -> str:
        """Why the engine has no price for a decision ("": it has one)."""
        r = self.table.row(
            by_predicate=(pl.col("date") == x.session) & (pl.col("security_id") == x.security_id),
            named=True,
        )
        if r["early"]:
            return "early close"
        if DN.barred(x, norm(r), self.low(x)):
            return "Rule 201"
        if x.entry == "open":
            if not (r["open_vol"] or 0) * (r["open"] or 0) > 0:
                return "no opening-auction volume"
        else:
            i = self.d[x.session], r["j"], slice(max(x.t, 0), max(x.t, 0) + WIDTH)
            if not self.m.volume[i][np.isfinite(self.m.px[i])].sum() > 0:
                return "no volume in the entry minutes"
        if not days and r["close"] is None:
            return "no close"
        if days and bisect_left(sessions(), x.session) + days >= len(sessions()):
            return "exit after 2021"
        return ""


def norm(r: dict, cik: str = "") -> Norm:
    """A reference row as the live code sees it. The security id stands in for the symbol."""
    f = {k: math.nan if r[k] is None else r[k]
         for k in ("ref", "beta", "beta_sec", "sigma", "sig_on", "adv", "open_vol20")}  # fmt: skip
    return Norm(
        security_id=r["security_id"], symbol=r["security_id"], ticker=r["security_id"], cik=cik,
        member=r["member"], rank=r["rank"], dps=(r["div"] or 0.0) / (r["split"] or 1.0),
        sector=r["sector"], ssr_prev=bool(r["ssr_prev"]), **f,
    )  # fmt: skip


# --------------------------------------------------------------------------- insider purchases


def form4_buys(first: date, last: date) -> pl.DataFrame:
    """Open-market purchases per filing, accepted from ``first`` to ``last`` (UTC dates)."""
    lo = datetime(first.year, first.month, first.day, tzinfo=UTC)
    hi = datetime(last.year, last.month, last.day, tzinfo=UTC) + timedelta(days=1)
    x = pl.scan_parquet(INS.TRADES_PATH).filter(
        pl.col("accepted").is_between(lo, hi, closed="left"),
        pl.col("form") == "4", pl.col("code") == "P", ~pl.col("derivative"),
    )  # fmt: skip
    boss = pl.col("is_director").any() | pl.col("is_officer").any()
    role = (
        pl.when(pl.col("officer_title").first().fill_null("").str.contains(CXO)).then(pl.lit("cxo"))
        .when(pl.col("is_officer").any()).then(pl.lit("officer")).otherwise(pl.lit("director"))
    )  # fmt: skip
    # like the research, a filer who ticked neither "director" nor "officer" is dropped only when
    # it is a 10% owner; one with just "other" stays
    return (
        x.group_by("accn", "issuer_cik")
        .agg(pl.col("owner_cik", "accepted").first(), pl.col("trans_date").max(), role=role,
             value=(pl.col("shares") * pl.col("price")).sum(), plan=pl.col("plan_fn").any(),
             fund=pl.col("is_ten_pct").any() & ~boss)
        .filter(~pl.col("plan"), ~pl.col("fund")).drop("plan", "fund").collect()
    )  # fmt: skip


def insider(y: Year) -> Iterator[Decision]:
    """EV111 and EV110, session by session."""
    days = sessions()
    # evenings before the first session of the year belong to it; 2011 is outside the replay
    a = max(date(y.sessions[0].year - 1, 12, 20), date(FIRST, 1, 1))
    events: dict[date, list[InsiderBuy]] = defaultdict(list)
    for r in form4_buys(a, y.sessions[-1]).iter_rows(named=True):
        i = bisect_left(days, r["accepted"].date() - timedelta(days=1))
        if s := session_of(r["accepted"], days[i : i + 9]):
            events[s].append(InsiderBuy(**r))
    keys = pl.DataFrame(
        [(s, c) for s, es in events.items() for c in {e.issuer_cik for e in es}],
        schema={"date": pl.Date, "issuer_cik": pl.String}, orient="row",
    ).join(INS.security_map(), on="issuer_cik")  # fmt: skip
    keys = keys.filter(
        pl.col("lo").is_null() | (pl.col("date") >= pl.col("lo")),
        pl.col("hi").is_null() | (pl.col("date") <= pl.col("hi")),
    ).unique(["date", "issuer_cik", "security_id"])  # fmt: skip
    names: dict[date, dict[str, list[Norm]]] = defaultdict(lambda: defaultdict(list))
    for r in y.rows(keys):
        names[r["date"]][r["issuer_cik"]].append(norm(r, r["issuer_cik"]))
    for s in y.sessions:
        etf = y.etf[s]
        last = y.premarket(s, [n for v in names[s].values() for n in v] + list(etf.values()))
        yield from decide.insider_open(s, events[s], names[s], etf, last)
        yield from decide.insider_day(s, events[s], names[s])


# --------------------------------------------------------------------------- news

# the last sessions of 2011, from the calendar: news of the first ones of 2012 begins after them
BEFORE = [date(2011, 12, d) for d in (22, 23, 27, 28, 29, 30)]


def news_events(first: date, last: date) -> list[NewsEvent]:
    """Events and articles that the research puts on the sessions from ``first`` to ``last``, by time."""
    win = pl.col("session").is_between(first, last)
    key = ["security_id", "ref"]
    raw = pl.scan_parquet(R3 / "news.parquet").filter(win).select(*key, "ts", "kind").collect()
    ev = pl.scan_parquet(R3 / "events.parquet").filter(
        win & pl.col("kind").is_in(["story", "rating", "8-K", "release"])).collect()  # fmt: skip
    ev = ev.join(raw.select(*key, "ts"), on=key, how="left")
    minute = pl.col("session").cast(pl.Datetime("us")) + pl.duration(minutes=569 + pl.col("t"))
    ts = pl.coalesce(
        "ts", minute.dt.replace_time_zone("America/New_York").dt.convert_time_zone("UTC")
    )
    ev = ev.with_columns(ts=ts)
    # any article and any 8-K, amended ones too, as ``news.py`` gives them
    new = raw.with_columns(kind=pl.lit("article"))
    x = pl.concat([ev, new], how="diagonal").sort("ts").with_columns(
        pl.col("side").fill_null(0), pl.col("flag").fill_null(False), pl.col("tag").fill_null(""))  # fmt: skip
    cols = x.select("kind", "security_id", "ts", "side", pl.col("value").fill_null(math.nan), "flag",
                    "tag", "ref")  # fmt: skip
    return [NewsEvent(*r) for r in cols.iter_rows()]


ASKS = {DN.ratings: ("last",), DN.guidance: ("last",), DN.quiet_news: ("dollars", "opened", "price"),
        DN.fade: ("opened",)}  # fmt: skip


def settle(f: Callable[..., DN.Decided], y: Year, s: date, *args) -> list[Decision]:
    """The decisions of ``f``, called as live: with nothing at first, then with what it said is missing."""
    got = {k: {} for k in ASKS[f]}
    while True:
        x = f(*args, *got.values())
        if not x.missing:
            return x.trades
        for n in x.missing:
            got[n.what][(n.symbol, n.t) if n.what == "dollars" else n.symbol] = y.answer(s, n)


def news(y: Year) -> Iterator[Decision]:
    """EV122, EV39, EV12 and LL58, session by session."""
    days = BEFORE + sessions()
    a = days.index(y.sessions[0])
    ev = news_events(max(days[a - DN.REPORTED], date(FIRST, 1, 1)), y.sessions[-1])
    at = [e.at for e in ev]
    results = [e for e in ev if e.kind == "release"]
    results_at = [e.at for e in results]
    table = y.table.filter(pl.col("member") | pl.col("etf").is_in(ETFS)).partition_by(
        "date", as_dict=True
    )
    for i, s in enumerate(y.sessions, a):
        back = days[i - 1 - DN.REPORTED : i + 1]
        old, prev, end = (
            datetime(d.year, d.month, d.day, 12, tzinfo=NY) for d in (back[0], back[-2], s)
        )
        end += timedelta(hours=8)
        near = ev[bisect_left(at, prev) : bisect_left(at, end)]
        far = results[bisect_left(results_at, old) : bisect_left(results_at, prev)]
        names = {r["security_id"]: norm(r) for r in table[(s,)].iter_rows(named=True)}
        for f in ASKS:
            told = DN.News(far + near, old, end) if f is DN.guidance else DN.News(near, prev, end)
            yield from settle(f, y, s, back, told, names, y.etf[s])


# rule -> (its decisions, the trades it makes: names of the exits)
RULES: dict[str, tuple[Callable[[Year], Iterator[Decision]], tuple[str, ...]]] = {
    "insider": (insider, ("EV111", "EV110", "EV110 3d")),
    "news": (news, ("EV122", "EV39", "EV12", "LL58")),
}

# --------------------------------------------------------------------------- comparison


def ours(rule: str, years: list[int]) -> pl.DataFrame:
    """One row per decision and exit, with the reason why the engine could not price it."""
    out, days = [], sessions()
    for year in years:
        y = Year(year)
        for x in RULES[rule][0](y):
            for e in x.exits:
                i = bisect_left(days, x.session) + e.days
                out.append((e.label, x.security_id, x.session, x.side, x.t, x.hedge,
                            days[i] if i < len(days) else None, getattr(e, "at", None),
                            y.unpriced(x, e.days)))  # fmt: skip
    return pl.DataFrame(
        out, orient="row",
        schema={"trade": pl.String, "security_id": pl.String, "session": pl.Date, "side": pl.Int8,
                "t": pl.Int32, "hedge": pl.String, "x_session": pl.Date, "x_t": pl.Int32,
                "unpriced": pl.String},
    )  # fmt: skip


def research(rule: str, years: list[int]) -> pl.DataFrame:
    """The engine's trades of the same exits. Reads 2012-2021 files only."""
    parts = []
    for k in RULES[rule][1]:
        x = pl.read_parquet(
            R3 / "book" / f"{k.replace(' ', '_')}__ex.parquet",
            columns=["security_id", "session", "side", "t", "hedge", "x_session", "x_t"],
        )
        parts.append(
            x.filter(pl.col("session").dt.year().is_in(years)).with_columns(trade=pl.lit(k))
        )
    return pl.concat(parts)


def compare(a: pl.DataFrame, b: pl.DataFrame) -> pl.DataFrame:
    """Every trade of either side, with ``result``: same, what differs, or on which side it is alone
    and why."""
    x = a.join(b.with_columns(there=pl.lit(True)), on=["trade", "security_id", "session"], how="full",
               coalesce=True, suffix="_r")  # fmt: skip
    differs = [
        pl.when(pl.col(c).ne_missing(pl.col(f"{c}_r"))).then(pl.lit(f"other {c}"))
        for c in ("side", "t", "hedge", "x_session")
    ]
    # of exits at a minute; for the others the engine's column only says when the auction was
    differs.append(pl.when(pl.col("x_t") != pl.col("x_t_r")).then(pl.lit("other x_t")))
    why = pl.when(pl.col("unpriced") == "").then(pl.lit("UNEXPLAINED")).otherwise("unpriced")
    return x.with_columns(
        result=pl.when(pl.col("side").is_null()).then(pl.lit("only research: UNEXPLAINED"))
        .when(pl.col("there").is_null()).then(pl.lit("only ours: ") + why)
        .when(pl.col("unpriced") != "").then(pl.lit("traded, though: ") + pl.col("unpriced"))
        .otherwise(pl.coalesce(*differs, pl.lit("same"))),
        repaired=pl.col("session").is_between(*REPAIRED),
    ).sort("trade", "session", "security_id")  # fmt: skip


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--years", default=f"{FIRST}-{LAST}", help="2015 or 2012-2021")
    p.add_argument("--rule", choices=list(RULES), action="append", help="default: all")
    args = p.parse_args()
    lo, _, hi = args.years.partition("-")
    years = list(range(int(lo), int(hi or lo) + 1))
    if not years or years[0] < FIRST or years[-1] > LAST:
        p.error(f"only {FIRST}-{LAST} may be replayed")
    OUT.mkdir(parents=True, exist_ok=True)
    for rule in args.rule or RULES:
        x = compare(ours(rule, years), research(rule, years))
        x.write_parquet(OUT / f"{rule}.parquet")
        print(f"{rule}, {args.years}; repaired: {REPAIRED[0]} to {REPAIRED[1]}")
        n = x.group_by("trade", "repaired", "result").len().sort("trade", "repaired", "len",
                                                                descending=[False, False, True])  # fmt: skip
        for trade, repaired, result, k in n.iter_rows():
            print(f"  {trade:9} {'repaired' if repaired else 'main':9} {k:6}  {result}")


if __name__ == "__main__":
    main()
