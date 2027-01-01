"""What the trades of ``track.py`` made, by research's own engine at Massive's prices.

The engine (``veyra.research.intraday.r3``) reads tables of whole years which research builds now and then. Here the same tables
are made small, for a few sessions and the names that were traded, and put in their place **in this process only**
(:class:`World`). All that decides on a result is research's code as it is: fills, exits, the hedge, spreads and other
costs, the profit of each session (``r3_book.marks``) and the size (``alone.sized``).

**A trade that is not over.** Behind the last session stand ``AHEAD`` more in which nothing moves: every close is the last one
known. The engine lets the trade leave there, on the day it is planned for. So its gross return is that up to the last close, it has its
whole cost on its first session, as every trade has, and its row changes when the next session is there.

**Spreads** come from the minute bars of the 63 sessions before (``costs.spread_table``). Of research's bars the sums that this
needs are kept once, in ``seed``; each session tracked adds its own. The funds have research's last measured spread. What it costs to
borrow a stock is research's last figure for it, or the usual rate.
"""

from __future__ import annotations

import contextlib
import json
from collections import Counter
from collections.abc import Iterable, Iterator, Sequence
from datetime import date
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy as np
import polars as pl

from veyra.research import borrow, ph
from veyra.research.intraday import alone, r3
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import r3_book as RB
from veyra.research.intraday.r3 import Spec

from . import sessions
from .settings import ROOT

AHEAD = 6  # sessions behind the last one: more than any trade is held
LATE = r3.LATE_EXIT  # sessions by which the engine puts off the exit of a stock that does not trade
BACK = 63  # sessions of the profile of the spreads (``costs.half_spread``)
CUTOFF = 950  # 15:50: from then on research takes no closing auction for a stock that is bought only then
RESEARCH = ROOT / "data" / "ho_book" / "research" / "intraday"

# as in ``r6_holdout.plan``, and ``beside`` has those of the alphas with no orders; a test compares them
SPECS = {
    "LL25": Spec(entry="moo"), "LL21": Spec(entry="moo"), "EV111": Spec(entry="moo"), "EV110": Spec(), "EV110 3d": Spec(days=3),
    "EV39": Spec(entry="moo", days=1), "EV34": Spec(days=3), "EV129": Spec(entry="moo", days=3), "L-04": Spec(entry="loo"),
    "LW-01": Spec(entry="moc", exit="open", days=1), "LD-12": Spec(exit="minute", at=390), "FI-13": Spec(entry="moc", days=3),
    "ST-02": Spec(entry="moo"), "SH-02": Spec(), "UD-03": Spec(entry="loo", hedge=None), "NE65": Spec(entry="moo"),
}  # fmt: skip

# one decision, as the engine wants it
FRAME = {"trade": pl.String, "security_id": pl.String, "session": pl.Date, "side": pl.Int8, "t": pl.Int32, "limit": pl.Float64,
         "exit_t": pl.Float64, "hedge": pl.String, "beta": pl.Float64}  # fmt: skip
# a name on a session: what it was before the open, and what came of it
ROW = {"security_id": pl.String, "date": pl.Date, "ticker": pl.String, "etf": pl.String, "member": pl.Boolean, "rank": pl.Int32,
       "ref": pl.Float64, "split": pl.Float64, "div": pl.Float64, "sigma": pl.Float64, "adv": pl.Float64, "ssr_prev": pl.Boolean,
       "close": pl.Float64}  # fmt: skip
OPENING = {"security_id": pl.String, "date": pl.Date, "open": pl.Float64, "open_t": pl.Int32, "open_vol": pl.Float64}
CLOSING = {"security_id": pl.String, "date": pl.Date, "close_vol": pl.Float64}
BARS = {"security_id": pl.String, "date": pl.Date, "m": pl.Int32, "high": pl.Float64, "low": pl.Float64, "close": pl.Float64,
        "volume": pl.Float64}  # ``m``: minutes after 09:30  # fmt: skip
AR = {"security_id": pl.String, "date": pl.Date, "h": pl.Int32, "ar_num": pl.Float64, "ar_n": pl.Float64}
KEYS = "security_id", "date"
c = pl.col


# --------------------------------------------------------------------------- the spreads


def ar_sums(bars: pl.DataFrame) -> pl.DataFrame:
    """Research's sums for the spreads by half hour, of a session's regular minutes (``BARS``)."""
    ts = c("date").cast(pl.Datetime("ms")).dt.replace_time_zone("America/New_York") + pl.duration(minutes=c("m") + 570)
    x = B._ar_products(bars.filter(c("m").is_between(0, 389)).with_columns(ts=ts).rename({"date": "session_date"}))
    return x.rename({"session_date": "date"}).select(c(k).cast(t) for k, t in AR.items()).sort("date", "security_id", "h")


def seed(folder: Path) -> Path:
    """Research's part of what is needed: made once."""
    if (folder / "READY").exists():
        return folder
    folder.mkdir(parents=True, exist_ok=True)
    at = RESEARCH / "bars5" / "2026"
    meta, days = json.loads((at / "meta.json").read_text()), np.load(at / "dates.npy").astype("datetime64[D]")
    ids, k = np.array(meta["ids"]), slice(max(days.size - 2 * BACK, 0), None)
    num, n, last = (np.load(at / f"{f}.npy", mmap_mode="r") for f in ("ar_num", "ar_n", "close"))
    num, n, last = np.asarray(num[k]), np.asarray(n[k]), np.asarray(last[k, -1])
    d, h, j = np.nonzero(n > 0)
    pl.DataFrame({"security_id": ids[j], "date": days[k][d], "h": h, "ar_num": num[d, h, j], "ar_n": n[d, h, j]}).select(
        c(q).cast(t) for q, t in AR.items()).write_parquet(folder / "ar.parquet")  # fmt: skip
    d, j = np.nonzero(np.isfinite(last))
    pl.DataFrame({"security_id": ids[j], "date": days[k][d], "last": last[d, j].astype(float)}).write_parquet(folder / "last.parquet")
    x = pl.read_parquet(RESEARCH / "r3" / "days" / "2026.parquet", columns=["security_id", "date", "borrow", "etf"]).sort("date")
    x.group_by("security_id").agg(c("borrow", "etf").last()).with_columns(c("borrow").cast(pl.Float64)).write_parquet(folder / "names.parquet")
    hs = np.load(RESEARCH / "r3" / "hs" / "2026.npy", mmap_mode="r")[-1]
    pl.DataFrame({t: np.asarray(hs[:, q], float) for t, q in meta["etf"].items()}).write_parquet(folder / "funds.parquet")
    (folder / "READY").write_text(str(days[-1]), encoding="utf-8")
    return folder


def spreads(days: Sequence[date], ids: list[str], etf: dict[str, int], rank: np.ndarray, ar: pl.DataFrame, last: pl.DataFrame,
            funds: pl.DataFrame) -> np.ndarray:  # fmt: skip
    """The table of half spreads (sessions x 13 x names) of ``days``, from the sessions in ``ar`` before each. All names with sums count,
    for the profile of the day is that of the median name."""
    past = sorted({*ar["date"].unique(), *days})
    every = [*ids, *sorted(set(ar["security_id"]) - set(ids))]
    d_of, j_of = {d: i for i, d in enumerate(past)}, {i: k for k, i in enumerate(every)}
    num = np.zeros((2, len(past), B.NH, len(every)))
    at = [ar[k].replace_strict(m, return_dtype=pl.Int64).to_numpy() for k, m in (("date", d_of), ("security_id", j_of))]
    for q, k in enumerate(("ar_num", "ar_n")):
        num[q, at[0], ar["h"].to_numpy(), at[1]] = ar[k].to_numpy()
    ends = np.full((len(past), len(every)), np.nan)
    y = last.filter(c("date").is_in(past) & c("security_id").is_in(every))
    ends[y["date"].replace_strict(d_of, return_dtype=pl.Int64).to_numpy(), y["security_id"].replace_strict(j_of, return_dtype=pl.Int64).to_numpy()] = y["last"].to_numpy()
    ranks = np.full(ends.shape, 10**6)
    for i, d in enumerate(days):
        ranks[d_of[d], : len(ids)] = rank[i]
    b = SimpleNamespace(ar_num=num[0], ar_n=num[1], D=len(past), N=len(every), ids=every, etf=etf, early=np.zeros(len(past), bool),
                        close=np.broadcast_to(ends[:, None, :], (len(past), B.NB, len(every))))  # fmt: skip
    hs = C.spread_table(b, None, None, "quote2", rank=ranks)[[d_of[d] for d in days]][:, :, : len(ids)]
    for t, j in etf.items():
        if t in funds.columns:
            hs[:, :, j] = funds[t].to_numpy()
    return hs


# --------------------------------------------------------------------------- the small tables


class World:
    """Research's tables for the sessions of ``rows``, and ``AHEAD`` still ones behind them."""

    def __init__(self, rows: pl.DataFrame, opens: pl.DataFrame, closes: pl.DataFrame, bars: pl.DataFrame, ar: pl.DataFrame,
                 last: pl.DataFrame, names: pl.DataFrame, funds: pl.DataFrame) -> None:  # fmt: skip
        real = sorted(rows["date"].unique())
        self.last, days = real[-1], list(real)
        while len(days) < len(real) + AHEAD:
            days.append(sessions.following(days[-1]))
        self.days, early = days, np.array([d in sessions.EARLY and d <= self.last for d in days])
        self.ids = sorted(bars["security_id"].unique())
        at = {i: j for j, i in enumerate(self.ids)}
        self.etf = {t: at[i] for t, i in rows.filter(c("etf").is_not_null()).select("etf", "security_id").unique().iter_rows() if i in at}
        self._cal = pl.DataFrame({"s": np.arange(len(days), dtype=np.int32), "date": days, "early": early}).with_columns(
            first=c("s").min().over(c("date").dt.year()))
        self._table = self._daily(rows, opens, closes, names, at)
        self._grids(bars, at)
        rank = np.full((len(days), len(self.ids)), 10**6)
        x = self._table.filter(c("j") >= 0, c("rank") >= 0).select("s", "j", "rank").to_numpy()
        rank[x[:, 0], x[:, 1]] = x[:, 2]
        self._spread = spreads(days, self.ids, self.etf, rank, ar, last, funds)

    def _daily(self, rows: pl.DataFrame, opens: pl.DataFrame, closes: pl.DataFrame, names: pl.DataFrame, at: dict) -> pl.DataFrame:
        me = "security_id"
        x = rows.select(c(k).cast(t) for k, t in ROW.items()).unique(KEYS, keep="first").sort(me, "date")
        still = x.group_by(me).agg(pl.exclude("date").last()).join(self._cal.filter(c("date") > self.last).select("date"), how="cross")
        still = still.with_columns(ref=c("close"), split=1.0, div=0.0, ssr_prev=False).select(list(ROW))
        x = pl.concat([x, still]).sort(me, "date").with_columns(pc=c("ref") * c("split"))
        x = x.with_columns(tr=((c("close") * c("split") + c("div")) / c("pc")).fill_null(1.0).cum_prod().over(me))
        x = x.with_columns(trp=c("tr").shift(1).over(me).fill_null(1.0))
        x = x.join(opens.select(list(OPENING)), on=KEYS, how="left").join(closes.select(list(CLOSING)), on=KEYS, how="left")
        x = x.join(names.select(me, "borrow"), on=me, how="left").join(self._cal.select("s", "date", "early"), on="date")
        # the next morning's opening of a trade that is not over
        x = x.with_columns(open=pl.when(c("date") > self.last).then(c("close")).otherwise("open"))
        return x.with_columns(
            c("open").is_not_null().alias("open_ok"), c("borrow").fill_null(borrow.GC_RATE), c("sigma", "adv", "open").fill_nan(None),
            j=c(me).replace_strict(at, default=-1, return_dtype=pl.Int32), dlret=pl.lit(None, pl.Float64), ssr_day=pl.lit(True),
            cutoff=pl.lit(CUTOFF, pl.Int32)).sort("s", me)  # fmt: skip

    def _grids(self, bars: pl.DataFrame, at: dict) -> None:
        x = bars.filter(c("m").is_between(0, 389)).with_columns(px=(c("high") + c("low") + c("close")) / 3)  # as in the bars of the flat files
        s = {d: k for k, d in enumerate(self.days)}
        where = [x["date"].replace_strict(s, return_dtype=pl.Int64).to_numpy(), x["security_id"].replace_strict(at, return_dtype=pl.Int64).to_numpy(), x["m"].to_numpy()]
        self._data = {}
        for k in ("px", "high", "low", "volume"):
            g = np.full((len(self.days), len(self.ids), r3.NMIN), np.nan, np.float32)
            g[tuple(where)] = x[k].to_numpy()
            self._data[k] = g

    def _of(self, year: int) -> np.ndarray:
        return np.flatnonzero(np.array([d.year == year for d in self.days]))

    def minutes(self, year: int) -> SimpleNamespace:
        k = self._of(year)
        k = slice(k[0], k[-1] + 1)
        return SimpleNamespace(year=year, ids=self.ids, etf=self.etf, **{f: g[k] for f, g in self._data.items()})

    @contextlib.contextmanager
    def __call__(self) -> Iterator[None]:
        """Within it the engine sees these tables and no others."""
        ids = {k: (self.ids[j], j) for k, j in self.etf.items()}
        first = dict(self._cal.select(c("date").dt.year(), "first").iter_rows())
        with (mock.patch.object(r3, "days", lambda y: self._table.filter(c("date").dt.year() == y)),
              mock.patch.object(r3, "_minutes", self.minutes), mock.patch.object(r3, "_hs", lambda y: self._spread[self._of(y)]),
              mock.patch.object(r3, "calendar", lambda: self._cal), mock.patch.object(r3, "_first_s", first.__getitem__),
              mock.patch.object(r3, "known_etfs", lambda: frozenset(self.etf)), mock.patch.object(r3, "_etf_ids", lambda y: ids)):  # fmt: skip
            yield


# --------------------------------------------------------------------------- the results


def priced(x: pl.DataFrame, last: date) -> tuple[pl.DataFrame, dict[str, dict[str, int]]]:
    """The trades that the engine makes of the decisions ``x`` (``FRAME``), with ``trade`` and ``RB.KEEP``, and by alpha why others are none.
    ``last``: the last session that an exit may be on. It uses the tables the engine has: research's, or a ``World``'s."""
    out, drops = [], {}
    with mock.patch.object(ph, "window", lambda _: (date(2012, 1, 1), last)):
        for trade, spec in SPECS.items():
            g = x.filter(c("trade") == trade).drop("trade")
            if g.is_empty():
                continue
            why: Counter = Counter()
            p = r3._prepare(g, spec, "", why)
            parts = [r3._price_chunk(p.filter(c("_y") == y), spec, last, why) for y in p["_y"].unique().sort()] if p.height else []
            if parts:
                out.append(r3._finish(pl.concat(parts), spec).select(pl.lit(trade).alias("trade"), *RB.KEEP))
            drops[trade] = {k: v for k, v in why.items() if v}
    empty = pl.DataFrame(schema={"trade": pl.String, **KEPT})
    t = pl.concat([empty, *(y.select(c(k).cast(v) for k, v in empty.schema.items()) for y in out)])
    return t.sort("session", "t", "trade", "security_id", "side").with_row_index("i"), drops


KEPT = {"security_id": pl.String, "session": pl.Date, "x_session": pl.Date, "side": pl.Int8, "t": pl.Int32, "e_t": pl.Int64,
        "x_t": pl.Int64, "x_kind": pl.Int8, "x_flag": pl.String, "hedge": pl.String, **dict.fromkeys(
            ("beta", "weight", "frac", "sigma"), pl.Float64), "rank": pl.Int32, **dict.fromkeys(
            ("gross", "gross_u", "ret", "hedge_ret", "cost", "cost_borrow", "px_e"), pl.Float64)}  # fmt: skip
# the columns of research's ``alone_trades.parquet``, then ours
TRADES = {"trade": pl.String, "session": pl.Date, "x_session": pl.Date, "security_id": pl.String, "side": pl.Int8, "t": pl.Int32,
          "x_t": pl.Int64, "hedge": pl.String, "usd": pl.Float64, "gross": pl.Float64, "cost": pl.Float64, "w": pl.Float64,
          "open": pl.Boolean}  # fmt: skip
TRADES |= {k: v for k, v in KEPT.items() if k not in TRADES}
DAILY = {"date": pl.Date, "trade": pl.String, "gross": pl.Float64, "gross_long": pl.Float64, "gross_short": pl.Float64,
         "cost": pl.Float64, "cost_long": pl.Float64, "usd": pl.Float64, "n": pl.UInt32, "n_long": pl.UInt32, "net": pl.Float64}  # fmt: skip


def sized(x: pl.DataFrame) -> pl.DataFrame:
    """``alone.sized``, but that a stock without a known volatility gets the size of the mean volatility of research's trades, not
    of the few trades at hand, which would change with each day."""
    return alone.sized(x.with_columns(c("sigma").fill_null(USUAL))).with_columns(sigma=x["sigma"])


USUAL = 0.0277  # none was without one since 2024


def results(x: pl.DataFrame, last: date, days: Iterable[date]) -> tuple[pl.DataFrame, pl.DataFrame]:
    """``TRADES`` and ``DAILY`` of the priced trades ``x``, within the ``World`` that priced them. ``last``: its last real session;
    ``days``: those that want a line per alpha, with zeros where nothing was held."""
    z = sized(x)
    with mock.patch.object(r3, "calendar", lambda f=r3.calendar: f().filter(c("date").dt.year() >= 2012)):
        d = alone.daily(z, RB.marks(x)) if x.height else pl.DataFrame(schema=DAILY)
    want = pl.DataFrame({"date": sorted(days)}, schema={"date": pl.Date}).join(pl.DataFrame({"trade": list(alone.NAMES)}), how="cross")
    d = want.join(d, on=["date", "trade"], how="left").with_columns(pl.exclude("date", "trade").fill_null(0))
    t = z.with_columns(w=c("weight") * c("frac"), open=c("x_session") > last)
    return (t.select(c(k).cast(v) for k, v in TRADES.items()),
            d.select(c(k).cast(v) for k, v in DAILY.items()).sort("date", "trade"))  # fmt: skip
