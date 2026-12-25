"""Round 2, batch 3: SEC EDGAR as the primary news source (ideas I6, I7, I8, I10-I15 of
``reports/intraday/ideas_round2_information.md`` and M20 of ``ideas_round2_mechanics.md``).

**Event time.** The EDGAR acceptance time (UTC, to the second) is the event time. It is mapped
to a trade by ``trade_session``:

- *overnight*: accepted from 10 minutes before the previous session's close (15:50, or 12:50
  on an early close: the MOC order cut-off) to 09:20 New York of session d, or on a day without
  a session. Traded at d's opening auction (MOO) and closed at d's closing auction (MOC), via the
  auction family's evaluator (``auction.trade_log``, leg ``"id"``, SPY-hedged at the auctions).
  09:20 leaves room before the 09:28 MOO cut-off.
- *in session*: accepted from 09:30 to 30 minutes before the close of session d. Entered with a
  3-minute VWAP from 1 minute after acceptance (``minute_events``) and held to the last 3-minute
  window that ends before the close (``run_to_close``: the longest of a ladder of holds that
  fits, so the exit is a 15:42-15:57 VWAP, not the closing auction).
- anything else (09:20-09:30, the last 30 minutes) is not traded.

**Signals.** Event tables (one row per security and event with ``ts``, ``side``) become (T, N)
int8 arrays on the auction dataset's grid (``to_signal``): one trade per company and session
(the most liquid line of a company with two share classes), opposite sides netting out.

**Horizons beyond the close** (``hold_log``): MOO d -> MOC d+k, the auction legs chained with
close-to-close returns; SPY the same way. **Move before acceptance** (``pre_move``): the
side-signed, SPY-hedged return over the session before the event, and the five before that, in
bp; for in-session events also the 60 and 30 minutes before acceptance (``minute_events`` with
a negative delay).

**Costs.** Auction legs at ``CostModel.auction_bps`` a side (1 bp; 3 bp shown as well);
continuous entries with ``CostModel(spread_model="quote")``; $25k a trade; ``capped`` flags
trades above 10% of the auction's (or the entry window's) dollar volume.

Every evaluation is logged with ``events.log_run(family="r2_edgar")``. Only in-sample
sessions are evaluated: the auction dataset ends with the in-sample window and the daily panel
used for in-session costs is cut at the same date (``panel_is``). The sealed holdout is never
read.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.news.jev import QUESTIONS as JQ
from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import auction as AU

log = logging.getLogger(__name__)

FAMILY = "r2_edgar"
OUT = config.DATA_DIR / "research" / "r2_edgar"
IS_END = ph.IS_END
PRE_OPEN = 9 * 60 + 20  # last minute an overnight event can still reach the MOO
OPEN = 9 * 60 + 30
MOC_LEAD = 10  # the MOC cut-off is 10 minutes before the close
LAST_ENTRY = 30  # in-session events must come at least 30 minutes before the close

CM1 = C.CostModel(auction_bps=1.0, spread_model="quote")
CM3 = C.CostModel(auction_bps=3.0, spread_model="quote")

NONE, OVERNIGHT, INSESSION = 0, 1, 2


# --------------------------------------------------------------------------- timing


def trade_session(ts: pl.Series, dates: np.ndarray, early: np.ndarray
                  ) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(row d of the trade session, kind) for each acceptance time ``ts`` (tz-aware UTC).
    ``dates``: the session calendar (datetime64[D]); ``early``: early-close flags. Kind is
    ``OVERNIGHT`` (trade d's opening auction), ``INSESSION`` (enter during session d) or
    ``NONE``; d is -1 when there is no such session in the calendar."""
    ny = ts.dt.convert_time_zone("America/New_York")
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    T = len(dates)
    i = np.searchsorted(dates, day)  # first session on or after the day
    ic = np.minimum(i, T - 1)
    is_sess = (i < T) & (dates[ic] == day)
    close = np.where(early[ic], 13 * 60, 16 * 60)
    d = np.full(day.size, -1, np.int64)
    kind = np.full(day.size, NONE, np.int8)
    pre = is_sess & (mod < PRE_OPEN)
    post = is_sess & (mod >= close - MOC_LEAD)
    off = ~is_sess
    ins = is_sess & (mod >= OPEN) & (mod < close - LAST_ENTRY)
    d[pre], kind[pre] = i[pre], OVERNIGHT
    d[post], kind[post] = i[post] + 1, OVERNIGHT
    d[off], kind[off] = i[off], OVERNIGHT
    d[ins], kind[ins] = i[ins], INSESSION
    bad = (d >= T) | ((kind == OVERNIGHT) & (d < 0))
    d[bad], kind[bad] = -1, NONE
    return d, kind


# --------------------------------------------------------------------------- context


class Ctx:
    """The auction family's dataset (sessions from 2010 to the end of the in-sample window)
    plus lookups for event tables. Another ``window`` needs a view ``v`` of a dataset that
    covers it; every evaluation of this context then uses that window."""

    def __init__(self, v: AU.View | None = None, window: str = "is", allow_ph: bool = False):
        ph.require(window, allow_ph)
        self.window = window
        if v is None and window != "is":
            v = AU.View(window=window, allow_ph=allow_ph)
        if getattr(v, "window", "is") != window:
            raise ValueError(f"a {getattr(v, 'window', 'is')!r} view in a {window!r} context")
        self.v = v or AU.View()
        a = self.v.ad
        self.dates = a.dates
        self.early = np.asarray(a.early, bool)
        self.ids = a.ids
        self.pos = {s: j for j, s in enumerate(a.ids)}
        self.T, self.N = a.T, a.N

    def place(self, ev: pl.DataFrame, ts: str = "ts") -> pl.DataFrame:
        """Adds ``d`` (trade-session row), ``kind``, ``col`` (column, -1 if not in the
        dataset), ``session``, ``member`` and ``dv_rank`` to an event table."""
        d, kind = trade_session(ev[ts], self.dates, self.early)
        col = np.array([self.pos.get(s, -1) for s in ev["security_id"].to_list()], np.int64)
        ok = (d >= 0) & (col >= 0)
        dd, cc = np.where(ok, d, 0), np.where(ok, col, 0)
        mem = ok & self.v.member[dd, cc]
        rank = np.where(ok, self.v.dv_rank[dd, cc], np.nan)
        return ev.with_columns(
            pl.Series("d", d), pl.Series("kind", kind), pl.Series("col", col),
            pl.Series("session", np.where(d >= 0, self.dates[np.maximum(d, 0)],
                                          np.datetime64("NaT"))).cast(pl.Date),
            pl.Series("member", mem), pl.Series("dv_rank", rank),
        )  # fmt: skip

    def one_per_company(self, ev: pl.DataFrame, key: str = "cik") -> pl.DataFrame:
        """One row per (company, session, kind): the most liquid line."""
        return ev.sort("dv_rank", nulls_last=True).unique([key, "d", "kind"], keep="first")

    def to_signal(self, ev: pl.DataFrame, side: str = "side") -> np.ndarray:
        """(T, N) int8 from placed overnight events (``kind == OVERNIGHT``, members): the
        sign of the summed sides per (session, security)."""
        e = ev.filter((pl.col("kind") == OVERNIGHT) & pl.col("member") & (pl.col(side) != 0))
        s = np.zeros((self.T, self.N), np.float64)
        np.add.at(s, (e["d"].to_numpy(), e["col"].to_numpy()), e[side].to_numpy())
        return np.sign(s).astype(np.int8)


# --------------------------------------------------------------------------- evaluation


def _log(res: E.Result, idea: str, params: dict | None, log_run: bool,
         window: str = "is") -> E.Result:  # fmt: skip
    if log_run:
        if window == "is":
            E.log_run(res, FAMILY, idea, params)
        else:
            E.log_run(res, FAMILY, idea, ph.tag(params, window), window=window)
    return res


def _sessions(v: AU.View, window: str = "is") -> np.ndarray:
    a0, a1 = ph.window(window)
    return v.dates[(v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))]


def hold_log(v: AU.View, sig: np.ndarray, k: int = 0, cm: C.CostModel = CM1,
             start: str = "open", window: str = "is") -> pl.DataFrame:  # fmt: skip
    """Trade log for MOO d -> MOC d+k (k = 0: ``auction.trade_log`` leg "id"), or with
    ``start="close"`` MOC d -> MOC d+k (k >= 1; decided before d's close). Trades whose exit
    falls after the dataset's last session are dropped."""
    tl = AU.trade_log(v, sig, "id", True, cm, window=window)
    if (k == 0 and start == "open") or tl.is_empty():
        return tl
    d = np.searchsorted(v.dates, tl["session"].to_numpy().astype("datetime64[D]"))
    j = tl["col"].to_numpy()
    T = len(v.dates)
    r = 1 + v.r_id[d, j] if start == "open" else np.ones(d.size)
    rs = 1 + v.spy_id[d] if start == "open" else np.ones(d.size)
    ok = d + k < T
    for i in range(1, k + 1):
        di = np.minimum(d + i, T - 1)
        r = r * (1 + v.ret[di, j])
        rs = rs * (1 + v.spy_cc[di])
    side = tl["side"].to_numpy().astype(np.float64)
    ret, rh = r - 1, rs - 1
    ok &= np.isfinite(ret) & np.isfinite(rh)
    with np.errstate(invalid="ignore"):
        dk = np.minimum(d + k, T - 1)
        c_x = np.asarray(v.ad.ca_vol)[dk, j] * v.close[dk, j]
        o_dv = np.asarray(v.ad.oa_vol)[d, j] * v.oa[d, j]
        if start == "close":
            o_dv = np.asarray(v.ad.ca_vol)[d, j] * v.close[d, j]
    capped = ~(cm.notional <= cm.max_participation * np.nan_to_num(np.fmin(o_dv, c_x)))
    gross = side * (ret - rh)
    return tl.with_columns(
        pl.Series("ret", ret), pl.Series("hedge_ret", rh), pl.Series("gross", gross),
        pl.Series("net", gross - tl["cost"].to_numpy()), pl.Series("capped", capped),
    ).filter(pl.Series(ok))  # fmt: skip


@dataclass(frozen=True)
class HoldSpec(AU.AuctionSpec):
    k: int = 0

    def describe(self) -> str:
        return (f"MOO d -> MOC d+{self.k}; SPY-hedged at the same prices; "
                f"{self.cost.auction_bps:g} bp per auction side")  # fmt: skip


def eval_overnight(cx: Ctx, sig: np.ndarray, name: str, idea: str, params: dict | None = None,
                   k: int = 0, cm: C.CostModel = CM1, log_run: bool = True,
                   start: str = "open") -> E.Result:  # fmt: skip
    """MOO d -> MOC d+k (or MOC d -> MOC d+k) of a (T, N) signal; logged under ``FAMILY``."""
    tl = hold_log(cx.v, sig, k, cm, start, window=cx.window)
    spec = HoldSpec(exit="close", entry="auction", hedge="SPY", cost=cm, leg="id", k=k)
    res = E.summarise(name, spec, tl, _sessions(cx.v, cx.window), 0)
    return _log(res, idea, {"k": k, "start": start, "auction_bps": cm.auction_bps,
                            **(params or {})}, log_run, cx.window)  # fmt: skip


def recost(res: E.Result, cm: C.CostModel, name: str | None = None) -> E.Result:
    """The same auction trades at another ``auction_bps`` (both sides and the hedge)."""
    f = cm.auction_bps / res.spec.cost.auction_bps
    tl = res.trades.with_columns((pl.col("cost") * f).alias("cost"),
                                 (pl.col("cost_hedge") * f).alias("cost_hedge"))  # fmt: skip
    tl = tl.with_columns((pl.col("gross") - pl.col("cost")).alias("net"))
    sess = res.daily["session"].to_numpy().astype("datetime64[D]")
    return E.summarise(name or res.name, res.spec, tl, sess, 0)


# --------------------------------------------------------------------------- in session

_PANEL: P.Panel | None = None
HOLDS = tuple(range(10, 391, 5))


def panel_is() -> P.Panel:
    """The daily panel through the in-sample end only (``panel.cached(end=IS_END)``, built
    once), from 2010, laid out on the columns of the development panel the 5-minute bars were
    built against (only that panel's ``ids`` are read from its file; securities that joined
    later get empty columns). No row after ``IS_END`` is ever loaded."""
    global _PANEL
    if _PANEL is None:
        import dataclasses

        from veyra.research import slots

        slots.acquire_slot()
        p = P.cached(end=IS_END)
        from veyra.research.intraday.alphas.r2_flows import PANEL_NPZ

        with np.load(PANEL_NPZ) as z:
            ids = [str(i) for i in z["ids"]]
        rows = p.dates >= np.datetime64("2010-01-01")
        src = {s: i for i, s in enumerate(p.ids)}
        take = np.array([src.get(s, -1) for s in ids])
        has = take >= 0
        kw = {"dates": p.dates[rows], "ids": ids,
              "cik": [p.cik[t] if t >= 0 else None for t in take]}  # fmt: skip
        for f in dataclasses.fields(P.Panel):
            a = getattr(p, f.name)
            if f.name in kw or a is None:
                continue
            a = np.asarray(a)[rows]
            if a.ndim == 1:
                kw[f.name] = a
                continue
            fill = False if a.dtype == bool else (-1 if a.dtype.kind == "i" else np.nan)
            out = np.full((a.shape[0], len(ids)), fill, dtype=a.dtype)
            out[:, has] = a[:, take[has]]
            kw[f.name] = out
        if "company" in kw:  # a line missing from the daily panel: a company of its own
            kw["company"] = P.company_fill(kw["company"])
        del p
        _PANEL = P.Panel(**kw)
    return _PANEL


_PANEL_OTHER: P.Panel | None = None


def panel_for(window: str = "is") -> P.Panel:
    """The daily panel of a window: ``panel_is()`` in-sample; otherwise the panel through the
    window's end (``panel.cached(end=...)``) from 2010. Never a row past ``ph.HARD_STOP``."""
    global _PANEL_OTHER
    _, end = ph.window(window)
    if window == "is":
        return panel_is()
    if _PANEL_OTHER is None:
        import dataclasses

        from veyra.research import slots

        slots.acquire_slot()
        p = P.cached(end=end)
        ph.guard(p.dates, f"{window} panel")
        rows = p.dates >= np.datetime64("2010-01-01")
        kw = {"dates": p.dates[rows], "ids": list(p.ids), "cik": list(p.cik)}
        for f in dataclasses.fields(P.Panel):
            a = getattr(p, f.name)
            if f.name in kw or a is None:
                continue
            kw[f.name] = np.asarray(a)[rows]
        del p
        _PANEL_OTHER = P.Panel(**kw)
    return _PANEL_OTHER


@dataclass(frozen=True)
class CloseSpec:
    delay: float = 1.0
    width: int = 3
    hedge: str | None = "SPY"
    cost: C.CostModel = CM1

    def describe(self) -> str:
        return (f"minute events: {self.width}-min VWAP entry {self.delay:g} min after "
                f"acceptance, exit at the last {self.width}-min VWAP before the close, hedge "
                f"{self.hedge}; {self.cost.describe()}")  # fmt: skip


EMPTY = pl.DataFrame(
    schema={
        "session": pl.Date,
        "side": pl.Int8,
        "gross": pl.Float64,
        "cost": pl.Float64,
        "net": pl.Float64,
        "capped": pl.Boolean,
    }
)


def _run_logs(ev: pl.DataFrame, specs: list, window: str = "is"
              ) -> tuple[list[pl.DataFrame], np.ndarray]:  # fmt: skip
    """``minute_events.run_many`` without the summaries (which fail on a spec with no
    trades): one trade log per spec, and the window's sessions (in-sample by default)."""
    from veyra.research.intraday import bars as B
    from veyra.research.intraday import minute_events as ME

    p = panel_for(window)
    d0, d1, years = E._window_years(window)
    risk = C.daily_risk(p)
    ev = ME._minutes(ev.filter(pl.col("side") != 0)).filter(
        pl.col("session").is_between(d0.astype(object), d1.astype(object)))  # fmt: skip
    logs: list[list[pl.DataFrame]] = [[] for _ in specs]
    sessions = []
    prev = B.load_year(years[0] - 1) if years[0] - 1 in set(B.years_built()) else None
    for y in years:
        b = B.load_year(y)
        sessions.append(np.asarray(b.dates).astype("datetime64[D]"))
        e = ev.filter(pl.col("session").dt.year() == y)
        if e.height:
            for si, (t, _) in enumerate(ME._year(e, specs, b, prev, p, risk)):
                if t.height:
                    logs[si].append(t)
        prev = b
    s = np.concatenate(sessions)
    s = s[(s >= np.datetime64(d0)) & (s <= np.datetime64(d1))]
    return [pl.concat(x, how="diagonal_relaxed") if x else pl.DataFrame() for x in logs], s


def run_to_close(ev: pl.DataFrame, name: str, idea: str, params: dict | None = None,
                 delay: float = 1.0, cm: C.CostModel = CM1, log_run: bool = True,
                 holds: tuple[int, ...] = HOLDS,
                 pre: tuple[tuple[int, int], ...] = ((-60, -30), (-30, 0)),
                 window: str = "is") -> E.Result:  # fmt: skip
    """In-session events (``security_id``, ``ts``, ``side``): enter 1 minute after the event,
    exit with the last 3-minute VWAP that ends before the close. Implemented as a ladder of
    ``minute_events`` holds; each event keeps its longest hold that fits the session. The
    side-signed moves over the ``pre`` minute windows before the event are attached as
    ``res.pre`` ({window: (gross bp, t, n)}), read from the same pass over the bars."""
    from veyra.research.intraday import minute_events as ME

    ev = ev.drop("session", strict=False).with_row_index("eid")
    # only holds that some event can fit
    ny = ev["ts"].dt.convert_time_zone("America/New_York")
    m = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy() - 570
    hmax = 390 - (m + int(np.ceil(delay)) + 1) - 3
    holds = tuple(h for h in holds if h <= hmax.max()) or (holds[0],)
    specs = [ME.MSpec(delay=delay, width=3, hold=h, cost=cm) for h in holds]
    specs += [ME.MSpec(delay=a, width=3, hold=b - a, cost=cm) for a, b in pre]
    logs_by, sess = _run_logs(ev, specs, window)
    pre_logs, logs_by = logs_by[len(holds) :], logs_by[: len(holds)]
    logs = [t.with_columns(pl.lit(h).alias("hold")) for t, h in zip(logs_by, holds, strict=True)
            if t.height]  # fmt: skip
    if logs:
        tl = (pl.concat(logs, how="diagonal_relaxed").sort("hold")
              .unique("eid", keep="last").drop("eid").sort("session"))  # fmt: skip
    else:
        tl = EMPTY
    res = E.summarise(name, CloseSpec(delay=delay, cost=cm), tl, sess,
                      ev.height - tl.height)  # fmt: skip
    res.pre = {f"{a}..{b}": _stats(t) for (a, b), t in zip(pre, pre_logs, strict=True)}
    return _log(res, idea, {"entry": f"+{delay:g}min", "exit": "last VWAP before close",
                            **(params or {})}, log_run, window)  # fmt: skip


def _stats(t: pl.DataFrame) -> tuple[float, float, int]:
    if t.height < 3:
        return (float("nan"), float("nan"), t.height)
    g = t["gross"].to_numpy()
    return (float(g.mean() * 1e4), _cluster_t(g, t["session"].to_numpy()), t.height)


def pre_minutes(ev: pl.DataFrame, windows: tuple[tuple[int, int], ...] = ((-60, -30), (-30, 0)),
                cm: C.CostModel = CM1) -> dict[str, float]:  # fmt: skip
    """Side-signed, SPY-hedged gross bp over minute windows before the event (VWAPs of
    3-minute windows starting at the window's ends), for in-session events. Not logged."""
    from veyra.research.intraday import minute_events as ME

    specs = [ME.MSpec(delay=a, width=3, hold=b - a, cost=cm) for a, b in windows]
    logs, _ = _run_logs(ev.select("security_id", "ts", "side"), specs)
    return {f"{a}..{b}": _stats(t) for (a, b), t in zip(windows, logs, strict=True)}


# --------------------------------------------------------------------------- diagnostics


def pre_move(cx: Ctx, ev: pl.DataFrame) -> dict[str, float]:
    """Mean side-signed, SPY-hedged return (bp) of placed events over windows before and
    around the trade: ``d-1`` (close d-2 -> close d-1, the session the overnight filing
    followed), ``d-5..d-2``, and ``gap`` (close d-1 -> 09:25 pre-market price of d, after
    acceptance but before the MOO; not hedged), with day-clustered t's."""
    v = cx.v
    e = ev.filter(pl.col("member") & (pl.col("d") >= 6))
    d, j = e["d"].to_numpy(), e["col"].to_numpy()
    side = e["side"].to_numpy().astype(np.float64)
    out: dict[str, float] = {}
    with np.errstate(invalid="ignore"):
        r1 = v.ret[d - 1, j] - v.spy_cc[d - 1]
        r5 = np.zeros(d.size)
        for i in range(2, 6):
            r5 += v.ret[d - i, j] - v.spy_cc[d - i]
        g = np.asarray(v.ad.pm_gap, dtype=np.float64)[d, j]
    for k, x in (("d-1", r1), ("d-5..d-2", r5), ("gap", g)):
        y = side * x
        ok = np.isfinite(y)
        out[k] = float(np.mean(y[ok]) * 1e4) if ok.any() else float("nan")
        out[k + "_t"] = _cluster_t(y[ok], d[ok])
    return out


def ext_move(cx: Ctx, ev: pl.DataFrame, spy: str = "SPY@2004-01-02") -> dict[str, float]:
    """Extended-hours split of an overnight event's pre-open move, from the flat minute
    files: ``pre`` = previous regular close -> last trade before acceptance, ``post`` = that
    price -> last trade before 09:25 of the trade session; both side-signed, minus SPY's
    move over the same clock times, in bp with day-clustered t's. ``traded_pre`` is the
    share of events with any extended-hours trade between the close and acceptance (with
    none, ``pre`` is 0). Filings accepted before the regular close (15:50-16:00) count
    from the close."""
    from veyra.intraday.flat import month_path

    e = ev.filter((pl.col("kind") == OVERNIGHT) & pl.col("member") & (pl.col("d") >= 1))
    if e.is_empty():
        return {}
    tz = "America/New_York"
    d = e["d"].to_numpy()
    e = e.select(
        "security_id", "side", "d",
        acc=pl.col("ts").dt.convert_time_zone(tz).dt.cast_time_unit("ms"),
        prev=pl.Series(cx.dates[d - 1]).cast(pl.Date),
        sess=pl.Series(cx.dates[d]).cast(pl.Date),
    ).with_row_index("eid")  # fmt: skip
    e = e.with_columns(
        cut=(
            pl.col("sess").cast(pl.Datetime("ms")) + pl.duration(hours=9, minutes=24)
        ).dt.replace_time_zone(tz),
        ym=pl.col("sess").dt.year() * 100 + pl.col("sess").dt.month(),
    )
    parts = []
    for (ym,), g in e.group_by(["ym"], maintain_order=True):
        months = {(int(ym) // 100, int(ym) % 100)}
        for p in g["prev"].unique().to_list():
            months.add((p.year, p.month))
        files = [month_path(y, m) for y, m in sorted(months)]
        files = [f for f in files if f.exists()]
        if not files:
            continue
        ids = list(set(g["security_id"].to_list()) | {spy})
        bars = (
            pl.scan_parquet(files)
            .filter(pl.col("security_id").is_in(ids))
            .select("security_id", "ts", "session_date", "regular", "close")
            .collect()
            .with_columns(pl.col("ts").dt.cast_time_unit("ms"))
            .sort("ts")
        )
        reg = (
            bars.filter(pl.col("regular"))
            .group_by("security_id", "session_date")
            .agg(pc=pl.col("close").last(), pc_ts=pl.col("ts").max())
        )
        ext = bars.filter(~pl.col("regular")).select("security_id", "ts", px="close", bts="ts")
        rows = pl.concat([
            g.select("eid", "security_id", "prev", "acc", "cut"),
            g.select("eid", pl.lit(spy).alias("security_id"), "prev", "acc", "cut"),
        ]).with_columns(is_spy=pl.col("security_id") == spy)  # fmt: skip
        rows = rows.join(
            reg.rename({"session_date": "prev"}), on=["security_id", "prev"], how="left"
        )
        rows = rows.with_columns(a_key=pl.col("acc") - pl.duration(minutes=1), c_key=pl.col("cut"))
        a = rows.sort("a_key").join_asof(
            ext,
            left_on="a_key",
            right_on="ts",
            by="security_id",
            strategy="backward",
            check_sortedness=False,
        )
        a = a.with_columns(
            a_ok=pl.col("bts").is_not_null() & (pl.col("bts") > pl.col("pc_ts")),
        ).with_columns(p_acc=pl.when(pl.col("a_ok")).then("px").otherwise("pc"))
        a = (
            a.drop("ts", "px", "bts", strict=False)
            .sort("c_key")
            .join_asof(
                ext,
                left_on="c_key",
                right_on="ts",
                by="security_id",
                strategy="backward",
                check_sortedness=False,
            )
        )
        a = a.with_columns(
            p_cut=pl.when(pl.col("bts").is_not_null() & (pl.col("bts") > pl.col("pc_ts")))
            .then("px")
            .otherwise("p_acc")
        )
        parts.append(a.select("eid", "is_spy", "pc", "p_acc", "p_cut", "a_ok"))
    if not parts:
        return {}
    x = pl.concat(parts).with_columns(
        pre=(pl.col("p_acc") / pl.col("pc")).log(),
        post=(pl.col("p_cut") / pl.col("p_acc")).log(),
    )
    st = x.filter(~pl.col("is_spy")).join(
        x.filter(pl.col("is_spy")).select("eid", spre="pre", spost="post"), on="eid"
    )
    st = st.join(e.select("eid", "side", "d"), on="eid").drop_nulls(["pre", "post"])
    side = st["side"].to_numpy().astype(np.float64)
    dd = st["d"].to_numpy()
    out: dict[str, float] = {"n": float(st.height),
                             "traded_pre": float(st["a_ok"].mean() or 0.0)}  # fmt: skip
    for k, s in (("pre", "spre"), ("post", "spost")):
        y = side * (st[k].to_numpy() - st[s].fill_null(0.0).to_numpy())
        ok = np.isfinite(y)
        out[k] = float(np.mean(y[ok]) * 1e4) if ok.any() else float("nan")
        out[k + "_t"] = _cluster_t(y[ok], dd[ok])
    return out


def _cluster_t(y: np.ndarray, g: np.ndarray) -> float:
    if y.size < 3:
        return float("nan")
    u, inv = np.unique(g, return_inverse=True)
    m = np.bincount(inv, weights=y) / np.bincount(inv)
    if m.size < 3 or m.std(ddof=1) == 0:
        return float("nan")
    return float(m.mean() / (m.std(ddof=1) / np.sqrt(m.size)))


def report_row(res: E.Result, n_years: int | None = None) -> dict:
    """The candidate-table fields of a result (``n_years``: years in the window; default the
    result's calendar years)."""
    s = res.summary
    yrs = res.by_year
    n_years = n_years or max(yrs.height, 1)
    return {
        "name": res.name, "n": s["n_trades"], "per_year": s["n_trades"] / n_years,
        "per_day": s["trades_per_day"], "gross": s["gross_bps"], "t": s["t_gross"],
        "cost": s["cost_bps"], "net": s["net_bps"], "hit": s["hit_rate"],
        "sh_g": s["sharpe_gross"], "sh_n": s["sharpe_net"],
        "yrs_pos": int((yrs["gross_bps"] > 0).sum()) if yrs.height else 0,
        "n_years": yrs.height, "capped": s["capped_share"], "top5": s["top5pct_days_share"],
    }  # fmt: skip


def by_liq(res: E.Result) -> dict[str, tuple[int, float]]:
    if res.trades.is_empty() or "dv_rank" not in res.trades.columns:
        return {}
    t = AU.by_liquidity(res)
    return {r["liq"]: (r["n"], r["gross_bps"]) for r in t.iter_rows(named=True)}


def by_year(res: E.Result) -> dict[int, float]:
    return {int(r["year"]): r["gross_bps"] for r in res.by_year.iter_rows(named=True)}


# --------------------------------------------------------------------------- I11 insiders

_CXO = r"(?i)\b(CEO|CFO|chief\s+executive|chief\s+financial|principal\s+executive|principal\s+financial)"


def insider_buys(min_value: float = 250_000, min_cxo: float = 100_000) -> pl.DataFrame:
    """Form 4 open-market purchases (code P, non-derivative, original forms, not flagged as a
    10b5-1 plan), one row per (filing, owner, security): the summed dollar value, the
    owner's role, and flags. Kept: value >= ``min_value``, or >= ``min_cxo`` for a CEO or CFO;
    10% owners that are neither officers nor directors (funds) are dropped. ``first2y``: no
    purchase by any insider of the company accepted in the two years before; the event time
    ``ts`` is the EDGAR acceptance."""
    from veyra.sec import insider as INS

    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            pl.col("code") == "P",
            ~pl.col("derivative"),
            pl.col("form") == "4",
            ~pl.col("amendment"),
            pl.col("accepted").is_not_null(),
            pl.col("filed").dt.year().is_between(2009, ph.HARD_STOP.year - 1),
        )  # fmt: skip
        .select(
            "accn",
            "issuer_cik",
            "owner_cik",
            "accepted",
            "known",
            "filed",
            "trans_date",
            "shares",
            "price",
            "plan_fn",
            "is_director",
            "is_officer",
            "is_ten_pct",
            "officer_title",
        )  # fmt: skip
        .collect()
    )
    t = t.with_columns((pl.col("shares") * pl.col("price")).fill_null(0).alias("value"))
    g = t.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("accepted").first(), pl.col("known").first(), pl.col("value").sum(),
        pl.col("trans_date").max(), pl.col("plan_fn").any(),
        pl.col("is_director").first(), pl.col("is_officer").first(),
        pl.col("is_ten_pct").first(), pl.col("officer_title").first(),
    )  # fmt: skip
    cxo = pl.col("officer_title").fill_null("").str.contains(_CXO)
    g = g.with_columns(cxo.alias("cxo"))
    # first purchase in two years (any size, any insider of the issuer), point in time
    g = g.sort("issuer_cik", "accepted").with_columns(
        pl.col("accepted").shift(1).over("issuer_cik").alias("prev_any")
    )
    g = g.with_columns(
        (pl.col("prev_any").is_null()
         | ((pl.col("accepted") - pl.col("prev_any")) > pl.duration(days=730))).alias("first2y"),
    )  # fmt: skip
    keep = (
        ~pl.col("plan_fn")
        & ((pl.col("value") >= min_value) | (pl.col("cxo") & (pl.col("value") >= min_cxo)))
        & ~(pl.col("is_ten_pct") & ~pl.col("is_director") & ~pl.col("is_officer"))
    )
    g = g.filter(keep)
    g = INS.with_security(g).rename({"issuer_cik": "cik", "accepted": "ts"})
    return g.with_columns(pl.lit(1, pl.Int8).alias("side"))


def second_insider(ev: pl.DataFrame, days: int = 7) -> pl.Series:
    """True when another owner of the same company had a qualifying purchase accepted in the
    ``days`` calendar days (about 5 sessions) before this one."""
    e = ev.select("cik", "owner_cik", "ts").with_row_index("_i").sort("cik", "ts")
    out = np.zeros(ev.height, bool)
    for (_,), grp in e.group_by(["cik"]):
        ts = grp["ts"].to_numpy()
        ow = grp["owner_cik"].to_list()
        ii = grp["_i"].to_numpy()
        for a in range(len(ts)):
            lo = ts[a] - np.timedelta64(days, "D")
            for b in range(a - 1, -1, -1):
                if ts[b] < lo:
                    break
                if ow[b] != ow[a] and ts[b] < ts[a]:
                    out[ii[a]] = True
                    break
    return pl.Series("second", out)


def drop_z(cx: Ctx, ev: pl.DataFrame, w: int = 5) -> pl.Series:
    """Hedged return over the ``w`` sessions before the trade session (closes d-w-1 .. d-1)
    over sigma * sqrt(w), sigma = 63-session close-to-close volatility through d-1."""
    v = cx.v
    d = ev["d"].to_numpy()
    j = ev["col"].to_numpy()
    ok = (d > w) & (j >= 0)
    dd, jj = np.where(ok, d, w + 1), np.where(ok, j, 0)
    r = np.zeros(d.size)
    with np.errstate(invalid="ignore"):
        for i in range(1, w + 1):
            r += np.log1p(v.ret[dd - i, jj]) - np.log1p(v.spy_cc[dd - i])
        z = r / (v.sig_cc[dd, jj] * np.sqrt(w))
    return pl.Series("drop_z", np.where(ok, z, np.nan))


# --------------------------------------------------------------------------- I12 activists

_FLAGS = ("flag_board", "flag_sale", "flag_strategic", "flag_engagement", "flag_management")


def activist_events() -> pl.DataFrame:
    """Schedule 13D rungs (``stakes_filings``), excluding merger and voting-agreement 13Ds
    (``flag_deal``); one row per (filing, security) with ``rung``:

    - ``orig``: an original 13D; ``serial`` when the filer had at least two earlier original
      13Ds (any company, counted point in time from 2004);
    - ``switch``: a 13G -> 13D switch;
    - ``escalate``: a 13D/A whose Item 4 raises a demand flag (board, sale, strategic
      alternatives, engagement, management) the filer's previous filing on the company did
      not have, or whose stake rose by at least 1 point;
    - ``exit``: a 13D/A reporting a drop below 5% (side -1; the others +1)."""
    s = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "stakes_filings.parquet").filter(
        pl.col("accepted").is_not_null()
    )
    d = s.filter(pl.col("schedule") == "13D").sort("accepted")
    d = d.with_columns(
        (~pl.col("amendment")).cast(pl.Int32).cum_sum().over("filer_cik").alias("_n")
    )
    d = d.with_columns((pl.col("_n") - (~pl.col("amendment")).cast(pl.Int32)).alias("prior_orig"))
    grp = ["filer_cik", "subject_cik"]
    prev = [pl.col(f).shift(1).over(grp).fill_null(False).alias(f"_p_{f}") for f in _FLAGS]
    d = d.with_columns(*prev, pl.col("percent_last").shift(1).over(grp).alias("_p_pct"))
    new_flag = pl.any_horizontal([pl.col(f).fill_null(False) & ~pl.col(f"_p_{f}") for f in _FLAGS])
    up = (pl.col("percent_last") - pl.col("_p_pct")) >= 1
    rung = (
        pl.when(~pl.col("amendment") & (pl.col("switch") == "G_to_D")).then(pl.lit("switch"))
        .when(~pl.col("amendment")).then(pl.lit("orig"))
        .when(pl.col("below5").fill_null(False)).then(pl.lit("exit"))
        .when(new_flag | up.fill_null(False)).then(pl.lit("escalate"))
    )  # fmt: skip
    d = d.with_columns(rung.alias("rung"), (pl.col("prior_orig") >= 2).alias("serial"))
    d = d.filter(pl.col("rung").is_not_null() & ~pl.col("flag_deal").fill_null(False))
    side = pl.when(pl.col("rung") == "exit").then(-1).otherwise(1).cast(pl.Int8)
    return d.select(
        "security_id", pl.col("subject_cik").alias("cik"), "accn", "filer_cik", "rung", "serial",
        "known_activist", pl.col("accepted").alias("ts"), side.alias("side"),
    )  # fmt: skip


# --------------------------------------------------------------------------- Jev, custom sets

JEV_CACHE = config.DATA_DIR / "research" / "news_jev" / "r2_edgar"


def jev_cached(source: str, root=JEV_CACHE) -> pl.DataFrame:
    """Cached answers of a custom set (``root``: ``JEV_CACHE``, or another cache root)."""
    d = root / source / "anon"
    files = sorted(d.glob("part-*.parquet"))
    return pl.concat([pl.read_parquet(f) for f in files], how="diagonal_relaxed") if files \
        else pl.DataFrame()  # fmt: skip


def jev_custom(u: pl.DataFrame, questions: dict, source: str, budget: float,
               workers: int = 8, chunk: int = 400, root=JEV_CACHE) -> pl.DataFrame:  # fmt: skip
    """``jev.run`` for a custom question set: units (``id``, ``security_id``, ``published``,
    ``text`` already anonymised) not yet cached under ``news_jev/r2_edgar/<source>/anon`` are
    sent with ``jev.decide(text, questions)``; stops once ``budget`` dollars are spent.
    ``root``: the cache root (another window's scores: ``ph.cache_root(JEV_CACHE, window)``)."""
    import threading
    from concurrent.futures import ThreadPoolExecutor
    from datetime import UTC, datetime

    from veyra.news import jev

    done = jev_cached(source, root)
    if done.height:
        u = u.join(done.select("id", "security_id"), on=["id", "security_id"], how="anti")
    d = root / source / "anon"
    d.mkdir(parents=True, exist_ok=True)
    spent = 0.0
    lock = threading.Lock()
    stop = threading.Event()
    for c0 in range(0, u.height, chunk):
        if stop.is_set():
            break
        part = u.slice(c0, chunk)

        def one(r: dict) -> dict | None:
            nonlocal spent
            if stop.is_set():
                return None
            try:
                a = jev.decide(r["text"], questions)
            except RuntimeError as e:
                log.warning("jev %s: %s", r["id"], e)
                return None
            f = jev._flatten(a)
            with lock:
                spent += f.get("cost") or 0.0
                if spent >= budget:
                    stop.set()
            return {"id": r["id"], "security_id": r["security_id"], "published": r["published"],
                    "chars": len(r["text"]), **f}  # fmt: skip

        with ThreadPoolExecutor(workers) as ex:
            rows = [x for x in ex.map(one, part.iter_rows(named=True)) if x is not None]
        if rows:
            stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%f")
            pl.DataFrame(rows).write_parquet(d / f"part-{stamp}.parquet")
        log.info("jev %s: %d/%d, $%.4f this run", source, min(c0 + chunk, u.height), u.height,
                 spent)  # fmt: skip
    return jev_cached(source, root)


def side_of(df: pl.DataFrame, q: str = "direction", p: float = 0.5) -> pl.Expr:
    """+1 / -1 / 0 from a choice question with up / down probabilities."""
    up, dn = pl.col(f"{q}_p_up").fill_null(0), pl.col(f"{q}_p_down").fill_null(0)
    return (pl.when((up > dn) & (up >= p)).then(1).when((dn > up) & (dn >= p)).then(-1)
            .otherwise(0).cast(pl.Int8))  # fmt: skip


# --------------------------------------------------------------------------- I10 late filings

NT_QUESTIONS: dict = {
    "reason": {"type": "choice",
               "instructions": "Why is Company A filing its periodic report late, according to "
                               "`news` (a notice of late filing)?",
               "criteria": {
                   "accounting": "Accounting problems: restatement, errors, internal control "
                                 "weaknesses, auditor disagreement or change, an investigation, "
                                 "or impairment and valuation questions still being resolved",
                   "transaction": "A recent acquisition, divestiture, financing, bankruptcy, "
                                  "or a systems conversion delays the report",
                   "administrative": "Time, staffing or data-compilation delays, with no "
                                     "accounting problem disclosed"}},
    "direction": JQ["direction"],
}  # fmt: skip


def nt_text(raw: dict | None, chars: int = 2500) -> str:
    """Part III (the narrative) and Part IV of a late-filing notice, cleaned."""
    import re

    from veyra.sec import r2_overnight as R

    t = R.cover_text(raw, 30000)
    m = re.search(r"(?i)PART\s+III\s*[-—–:]*\s*NARRATIVE", t)
    if m:
        t = t[m.end() :]
        k = re.search(r"(?i)prescribed (?:time )?period\.", t[:600])
        t = t[k.end() :] if k else t
    return ("Notification of late filing (Form 12b-25). " + t.strip())[:chars]


def nt_units() -> pl.DataFrame:
    """Late-filing notices (NT 10-K / NT 10-Q, originals) with anonymised text."""
    from veyra.news import jev
    from veyra.sec import r2_overnight as R

    tg = R.late_targets().filter(pl.col("form").is_in(["NT 10-K", "NT 10-Q"]))
    done = R.manifest("nt")
    mk = jev.masks()
    out = []
    for r in tg.filter(pl.col("accn").is_in(list(done))).iter_rows(named=True):
        txt = nt_text(R.load_raw("nt", r["accn"], r["filed"].year))
        out.append({"id": r["accn"], "security_id": r["security_id"], "cik": r["cik"],
                    "form": r["form"], "published": r["accepted"],
                    "text": jev.anonymise(txt, mk.get(r["security_id"], []))})  # fmt: skip
    return pl.DataFrame(out)


# --------------------------------------------------------------------------- I13 / M20 / I14

_RX = {
    "convertible": r"(?i)\bconvertible\s+(senior\s+|subordinated\s+)*(notes|debentures|bonds|"
                   r"preferred)|exchangeable\s+(senior\s+)?notes",
    "preferred": r"(?i)\bpreferred\s+(stock|shares)|depositary\s+shares",
    "debt": r"(?i)\d\s*%\s*(senior\s+|subordinated\s+|fixed[\w\s-]*\s+)?notes\s+due|"
            r"\bdebentures\s+due|floating\s+rate\s+notes|medium[-\s]term\s+notes|"
            r"\bdebt\s+securities\b",
    "common": r"(?i)\bcommon\s+(stock|shares)|ordinary\s+shares|class\s+[ab]\s+(common\s+)?shares"
              r"|\bshares\s+of\s+(our\s+)?common",
    "atm": r"(?i)at[-\s]the[-\s]market|equity\s+distribution\s+agreement|sales\s+agreement|"
           r"distribution\s+agency\s+agreement|equity\s+sales\s+agreement",
    "selling": r"(?i)selling\s+(stock|share)holders?",
    "prelim": r"(?i)subject\s+to\s+completion",
    "warrant": r"(?i)\bwarrants?\b",
}  # fmt: skip


def offering_type(text: str) -> dict:
    """Classify a prospectus by its cover (the first ``COVER`` characters after the fee
    table): security offered (convertible, preferred, debt, common, other), at-the-market
    programme, selling holders (secondary), preliminary ("subject to completion")."""
    import re

    t = text
    k = re.search(r"(?i)prospectus\s+supplement|\bprospectus\b", t[200:])
    cover = t[:2500] if k is None else t[max(0, k.start() + 200 - 200) : k.start() + 200 + 2500]
    f = {k_: bool(re.search(rx, cover)) for k_, rx in _RX.items()}
    if f["convertible"]:
        sec = "convertible"
    elif f["common"] and not f["debt"]:
        sec = "common"
    elif f["preferred"]:
        sec = "preferred"
    elif f["debt"]:
        sec = "debt"
    else:
        sec = "other"
    return {"security": sec, "atm": f["atm"], "secondary": f["selling"], "prelim": f["prelim"]}


def offering_events(start=None, end=None) -> pl.DataFrame:
    """Overnight prospectuses (424B, not banks' note programmes) fetched by
    ``r2_overnight``, typed by ``offering_type``; optionally only those accepted (New York
    date) from ``start`` to ``end`` (default the in-sample end; never past ``ph.HARD_STOP``)."""
    from veyra.sec import r2_overnight as R

    tg = R.offering_targets().filter(~pl.col("note_program"))
    if start is not None or end is not None:
        ph.guard(end, "offering_events end")
        ny = pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date()
        tg = tg.filter(ny.is_between(start or date(1990, 1, 1), end or ph.IS_END))
    done = R.manifest("offer")
    if missing := tg.filter(~pl.col("accn").is_in(list(done)))["accn"].n_unique():
        log.warning("offerings: %d of %d prospectuses have no text on disk and are left out "
                    "(r2_overnight download offer)", missing, tg["accn"].n_unique())  # fmt: skip
    rows = []
    for r in tg.filter(pl.col("accn").is_in(list(done))).iter_rows(named=True):
        txt = R.cover_text(R.load_raw("offer", r["accn"], r["filed"].year), 8000)
        if not txt:
            continue
        rows.append({"security_id": r["security_id"], "cik": r["cik"], "accn": r["accn"],
                     "form": r["form"], "event_type": r["event_type"], "ts": r["accepted"],
                     **offering_type(txt)})  # fmt: skip
    return pl.DataFrame(rows)


def subset(res: E.Result, mask: pl.Expr, name: str, idea: str, params: dict | None = None,
           log_run: bool = True, window: str = "is") -> E.Result:  # fmt: skip
    """Re-summarise (and log) part of a run's trade log, e.g. one variant of a pooled
    in-session run; ``res.pre`` is not carried."""
    sess = res.daily["session"].to_numpy().astype("datetime64[D]")
    r = E.summarise(name, res.spec, res.trades.filter(mask), sess, 0)
    return _log(r, idea, params, log_run, window)


# --------------------------------------------------------------------------- I6 / I7 8-Ks

BAD_ITEMS = ("5.02", "4.01", "4.02", "2.05", "2.06", "1.02", "3.01", "2.04")


def eightk_units(years: tuple[int, int] = (ph.IS_START.year, ph.IS_END.year),
                 members_only: bool = True, cx: Ctx | None = None,
                 start: date | None = None) -> pl.DataFrame:  # fmt: skip
    """Overnight non-2.02 8-Ks fetched by ``r2_overnight`` as Jev units: ``eightk.text_of``
    (item text + start of EX-99.1), anonymised with the security's masks. With
    ``members_only`` (needs the auction dataset, so in-sample years only; ``cx``: another
    context) just the filings whose trade session finds the security in the universe.
    ``start``: only acceptances on or after this New York date. Filings dated on or after
    ``ph.HARD_STOP`` (one accepted on the last day after 17:30 is filed the next day) are
    never read."""
    from veyra.news import jev
    from veyra.sec import eightk as EK
    from veyra.sec import r2_overnight as R

    ph.guard(years[1], "eightk_units years")
    tg = R.targets().filter(
        pl.col("accepted").dt.year().is_between(*years), pl.col("filed") < ph.HARD_STOP
    )
    if start is not None:
        ny = pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date()
        tg = tg.filter(ny >= start)
    tg = tg.filter(pl.col("accn").is_in(list(R.manifest("8k"))))
    if members_only:
        cx = cx or Ctx()
        tg = (
            cx.place(tg.rename({"accepted": "ts"}))
            .filter(pl.col("member") & (pl.col("kind") == OVERNIGHT))
            .rename({"ts": "accepted"})
        )
    mk = jev.masks()
    out = []
    for r in tg.iter_rows(named=True):
        raw = R.load_raw("8k", r["accn"], r["filed"].year)
        if raw is None:
            continue
        txt = jev.anonymise(EK.text_of(raw, r["items"]), mk.get(r["security_id"], []))
        has99 = any((d.get("type") or "").upper().startswith("EX-99") for d in raw["docs"])
        out.append({"id": r["accn"], "security_id": r["security_id"], "published": r["accepted"],
                    "has_ex99": has99, "text": txt})  # fmt: skip
    return pl.DataFrame(out)


def firm_late_hour(q: float = 0.9, min_prior: int = 8) -> pl.DataFrame:
    """(accn, cik, late_for_firm): the filing's time of day (minutes after 04:00 New York)
    is above the ``q`` quantile of the same CIK's earlier 8-K acceptances (at least
    ``min_prior`` of them; point in time)."""
    import bisect

    f = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "sec" / "filings.parquet")
        .filter(pl.col("form").is_in(["8-K", "8-K/A"]), pl.col("accepted").is_not_null())
        .select("cik", "accn", "accepted").collect().sort("cik", "accepted")
    )  # fmt: skip
    ny = f["accepted"].dt.convert_time_zone("America/New_York")
    tod = ((ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)) - 240) % 1440
    f = f.with_columns(tod.alias("tod"))
    out = np.zeros(f.height, bool)
    cik = f["cik"].to_list()
    t = f["tod"].to_numpy()
    prev, hist = None, []
    for i in range(f.height):
        if cik[i] != prev:
            prev, hist = cik[i], []
        if len(hist) >= min_prior:
            out[i] = t[i] > hist[int(q * (len(hist) - 1))]
        bisect.insort(hist, t[i])
    return f.select("accn", "cik").with_columns(pl.Series("late_for_firm", out))


def eightk_events(cx: Ctx) -> pl.DataFrame:
    """Overnight 8-K events (in-sample, members) with the burial features and the Benzinga
    article counts around them. ``bz_before``: articles on the security from 3 hours before
    acceptance to the acceptance; ``bz_after``: from the acceptance to 09:25 of the trade
    session (both known before the MOO). ``fresh``: EDGAR's report date within one business
    day of the acceptance date."""
    from veyra.sec import r2_overnight as R

    tg = R.targets().filter(
        pl.col("accepted").dt.year().is_between(ph.IS_START.year, ph.IS_END.year)
    )
    ev = cx.place(tg.rename({"accepted": "ts"})).filter(
        pl.col("member") & (pl.col("kind") == OVERNIGHT)
    )
    ny = pl.col("ts").dt.convert_time_zone("America/New_York")
    hm = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
    adate = ny.dt.date()
    items = pl.col("items").fill_null("")
    bad = pl.any_horizontal([items.str.contains(i, literal=True) for i in BAD_ITEMS])
    rep = ev["report"].to_numpy().astype("datetime64[D]")
    ad = ev.select(adate)["ts"].to_numpy().astype("datetime64[D]")
    fil = ev["filed"].to_numpy().astype("datetime64[D]")
    ok = ~np.isnat(rep)
    rep_ = np.where(ok, rep, ad)
    deadline = np.busday_offset(rep_, 4, roll="forward")
    fresh = ok & (np.busday_count(rep_, ad) <= 1)
    ev = ev.with_columns(
        (hm >= 17 * 60 + 30).alias("after1730"),
        ((pl.col("session") - adate).dt.total_days() >= 2).alias("pre_break"),
        pl.Series("on_deadline", ok & (fil >= deadline)),
        bad.alias("bad_item"),
        pl.Series("fresh", fresh),
    )  # fmt: skip
    ev = ev.join(firm_late_hour().drop("cik"), on="accn", how="left").with_columns(
        pl.col("late_for_firm").fill_null(False)
    )
    return ev.join(_bz_counts(ev), on=["security_id", "accn"], how="left")


def _bz_counts(ev: pl.DataFrame) -> pl.DataFrame:
    nt = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet")
        .filter(pl.col("n_tickers") <= 2, pl.col("security_id").is_in(ev["security_id"].unique()),
                pl.col("published").dt.year().is_between(ph.IS_START.year - 1, ph.IS_END.year))
        .select("security_id", "published").collect()
    )  # fmt: skip
    e = ev.select("security_id", "accn", "ts", "session").with_columns(
        pl.col("session").cast(pl.Datetime("us")).dt.replace_time_zone("America/New_York")
        .dt.offset_by("9h25m").dt.convert_time_zone("UTC").alias("cut"))  # fmt: skip
    j = e.join(nt, on="security_id", how="inner").filter(
        (pl.col("published") >= pl.col("ts") - pl.duration(hours=3))
        & (pl.col("published") < pl.col("cut")))  # fmt: skip
    return j.group_by("security_id", "accn").agg(
        (pl.col("published") < pl.col("ts")).sum().alias("bz_before"),
        (pl.col("published") >= pl.col("ts")).sum().alias("bz_after"),
    )  # fmt: skip


# --------------------------------------------------------------------------- I8 / I14 / I15

TYPED_QUESTIONS: dict = {
    "event": {"type": "choice",
              "instructions": "Which of these does `news` (a current report filed by Company A) "
                              "mainly report?",
              "criteria": {
                  "cfo_exit": "Company A's chief financial officer or chief accounting officer "
                              "resigns, is removed or steps down, and no permanent successor "
                              "is named",
                  "covenant_relief": "Lenders grant a waiver, forbearance or amendment that "
                                     "relieves a breach or likely breach of a debt covenant",
                  "auditor_exit": "The independent auditor resigns or is dismissed and the "
                                  "report discloses disagreements or reportable events such as "
                                  "material weaknesses",
                  "non_reliance": "Previously issued financial statements should no longer be "
                                  "relied upon (a restatement)",
                  "deficiency": "A stock exchange notifies Company A that it does not meet a "
                                "continued listing standard",
                  "acceleration": "A default or triggering event accelerates or may accelerate "
                                  "Company A's debt",
                  "convertible": "Company A announces or prices an offering of convertible notes "
                                 "or convertible preferred stock",
                  "stock_acquisition": "Company A agrees to acquire another business and pays "
                                       "wholly or partly with its own shares",
                  "other": "None of the above"}},
    "deal_size": {"type": "choice",
                  "instructions": "If `news` reports an acquisition or securities offering by "
                                  "Company A, how large is it relative to Company A?",
                  "criteria": {
                      "large": "Large: about a tenth of Company A's market value or more",
                      "small": "Small relative to Company A",
                      "na": "No acquisition or offering, or the size cannot be judged"}},
}  # fmt: skip

_TYPED_RX = {
    "cfo": (r"(?i)chief\s+financial\s+officer|chief\s+accounting\s+officer|principal\s+"
            r"(financial|accounting)\s+officer", r"(?i)resign|terminat|depart|step(ped|s)?\s+down"
            r"|retire|leave"),
    "waiver": (r"(?i)forbearance|waiver", r"(?i)credit\s+agreement|covenant|indenture|lender"),
    "convertible": (r"(?i)convertible\s+(senior\s+)?(notes|debentures|preferred)",
                    r"(?i)offering|pric(ed|ing)|purchasers"),
    "merger": (r"(?i)merger\s+agreement|agreement\s+and\s+plan\s+of\s+merger|definitive\s+agreement",
               r"(?i)shares\s+of\s+\S+(\s+\S+)?\s+common\s+stock|exchange\s+ratio|stock\s+"
               r"consideration|in\s+stock"),
}  # fmt: skip
TYPED_ITEMS = ("4.01", "4.02", "3.01", "2.04")


def typed_prefilter(text: str, items: str | None) -> bool:
    """Whether a filing could belong to a typed class (cheap regexes before Jev)."""
    import re

    it = items or ""
    if any(i in it for i in TYPED_ITEMS):
        return True
    for key, (a, b) in _TYPED_RX.items():
        if key == "cfo" and "5.02" not in it:
            continue
        if re.search(a, text) and re.search(b, text):
            return True
    return False


I8_CLASSES = ("cfo_exit", "covenant_relief", "auditor_exit", "non_reliance", "deficiency",
              "acceleration")  # fmt: skip


_AMT = r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*(million|billion|mm|bn)?"


def convertible_amount(text: str) -> float | None:
    """The largest dollar amount within 300 characters of "convertible" (the issue size)."""
    import re

    best = None
    for m in re.finditer(r"(?i)convertible", text):
        win = text[max(0, m.start() - 300) : m.end() + 300]
        for a in re.finditer(_AMT, win, re.I):
            try:
                x = float(a.group(1).replace(",", ""))
            except ValueError:
                continue
            u = (a.group(2) or "").lower()
            x *= 1e6 if u in ("million", "mm") else 1e9 if u in ("billion", "bn") else 1.0
            if x >= 1e6 and (best is None or x > best):
                best = x
    return best


def market_cap_at(ev: pl.DataFrame, window: str = "is") -> pl.Series:
    """Company market cap (``fundamentals.market_cap``) at the session before each placed
    event's trade session (NaN when unknown), from the window's panel (``panel_for``)."""
    from veyra.sec import fundamentals as F

    p = panel_for(window)
    fund = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "fundamentals.parquet")
    if window != "is":
        end = ph.window(window)[1]
        fund = fund.filter(pl.col("avail") <= end, pl.col("filed") <= end)
    mc = F.market_cap(p, fund)
    pos = {s: i for i, s in enumerate(p.ids)}
    sess = ev["session"].to_numpy().astype("datetime64[D]")
    r = np.searchsorted(p.dates, sess) - 1
    c = np.array([pos.get(s, -1) for s in ev["security_id"].to_list()])
    ok = (r >= 0) & (c >= 0)
    out = np.full(ev.height, np.nan)
    out[ok] = mc[r[ok], c[ok]]
    return pl.Series("mcap", out)
