"""Minute-level event backtest: trade a timestamped event (a news article, say) shortly after it.

For an event at time ``ts`` and a ``MSpec(delay, width, hold, exit)``:

- **entry**: the volume-weighted price of the ``width`` minute bars starting at the first
  minute that starts at or after ``ts + delay`` minutes (Massive's minute ``ts`` is the
  start of the minute, so that bar holds only trades after the decision);
- **exit** (``exit=None``): the same-width VWAP starting ``hold`` minutes after the entry
  window starts; ``exit="last"``: the session's last ``width``-minute VWAP (a per-event hold
  that ends at the close); ``exit="close"``: the official close (closing auction print, the
  daily panel's ``close``; MOC); ``exit="next_open"``: the next session's official open (MOO;
  overnight return with splits and dividends; a next session after the window is never
  read, so those events are dropped). With ``close_exit="auto"``, a ``"close"`` trade whose
  entry window ends after its name's MOC cut-off (``events.moc_cutoff``) exits instead at the
  VWAP of the session's last 5 minutes, costed as a continuous-trading exit (``moc_late``
  in the log); this is the default; ``"moc"`` keeps the auction exit;
- **hedge**: SPY (``hedge``) over the same two windows (beta 1), one SPY order per trade; for
  the auction exits, SPY's official closing / next opening auction print from the trade
  summary (its last regular trade, or its last 5-minute close, where missing). As in
  ``events``, its dividends and splits count overnight only with ``hedge_total_return=True``;
- **costs**: as ``events.simulate``: half-spread (``CostModel.spread_model``, by half hour,
  from past sessions; the session median where missing) plus square-root impact plus fees,
  on entry and exit (an auction exit pays ``auction_bps`` instead), and SPY's half-spread plus
  fees on the hedge.

Only events inside the regular session whose exit window ends before the close (auction
exits: whose entry window does) are traded; the rest count as ``dropped``. A window with no
volume (no trades) drops the event as well. Trade logs carry ``dv_rank``
(``costs.liquidity_rank``) and ``dv_entry`` (the entry window's dollar volume) unless the
events already have columns of those names (they are carried as they are).
Bar prices are ``bars.minute_price``: Massive's per-minute VWAP when inside the bar's
[low, high], else (h + l + c) / 3.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import polars as pl

from veyra.intraday import flat as FL
from veyra.intraday import minute as M
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E

NMIN = 390
LAST_MIN = 5  # the late-MOC fallback: VWAP of the session's last 5 minutes
# what ``_cum`` reads of the minute bars
BAR_COLS = ("security_id", "ts", "session_date", "regular", "high", "low", "close", "volume",
            "vwap")  # fmt: skip


EXITS = (None, "last", "close", "next_open")
AUCTION_EXITS = ("close", "next_open")


@dataclass(frozen=True)
class MSpec:
    delay: float = 1.0  # minutes from the event to the decision
    width: int = 3  # entry / exit VWAP window, minutes
    hold: int = 30  # minutes from the start of the entry window to the start of the exit window
    hedge: str | None = "SPY"
    cost: C.CostModel = field(default_factory=C.CostModel)
    exit: str | None = None  # None (``hold``), "last", "close" (MOC) or "next_open" (MOO)
    close_exit: str = "auto"  # after the MOC cut-off, the last 5 minutes' VWAP; "moc": always
    hedge_total_return: bool = False  # next_open: the hedge ETF's dividends and splits

    def __post_init__(self) -> None:
        if self.exit not in EXITS:
            raise ValueError(f"exit must be one of {EXITS}, not {self.exit!r}")
        if self.close_exit not in ("moc", "auto"):
            raise ValueError(f"close_exit must be 'moc' or 'auto', not {self.close_exit!r}")

    @property
    def auto_close(self) -> bool:
        return self.exit == "close" and self.close_exit == "auto"

    def describe(self) -> str:
        ex = {None: f"exit {self.hold} min later ({self.width}-min VWAP)",
              "last": f"exit at the session's last {self.width}-min VWAP",
              "close": "exit at the official close (MOC)"
              + (" or, after the MOC cut-off, the last 5 minutes' VWAP" if self.auto_close
                 else ""),
              "next_open": "exit at the next official open (MOO)"}[self.exit]  # fmt: skip
        tr = " (total return)" if self.hedge and self.hedge_total_return else ""
        return (f"minute events: decision {self.delay:g} min after the event, {self.width}-min "
                f"VWAP entry, {ex}, hedge {self.hedge}{tr}; {self.cost.describe()}")  # fmt: skip

    def tag(self) -> str:
        base = f"d{self.delay:g}_w{self.width}"
        return f"{base}_h{self.hold}" if self.exit is None else f"{base}_{self.exit}"


def _minutes(ev: pl.DataFrame) -> pl.DataFrame:
    """Adds ``session`` (New York date) and ``_m``, minutes since 09:30 (fractional)."""
    ny = pl.col("ts").dt.convert_time_zone("America/New_York")
    mins = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32) - 570).cast(
        pl.Float64
    ) + ny.dt.second().cast(pl.Float64) / 60
    return ev.with_columns(ny.dt.date().alias("session"), mins.alias("_m"))


def _entry_minute(m: np.ndarray, spec: MSpec) -> np.ndarray:
    """Index of the first minute bar that starts at or after the decision (0 = 09:30)."""
    return np.ceil(np.round(m + spec.delay, 9)).astype(np.int64)


def _windows(ev: pl.DataFrame, spec: MSpec) -> pl.DataFrame:
    """Adds session, ``_m`` and the entry window's first minute ``a``."""
    ev = _minutes(ev)
    return ev.with_columns(pl.Series("a", _entry_minute(ev["_m"].to_numpy(), spec), pl.Int32))


def _cum(bars: pl.DataFrame, pairs: pl.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """Cumulative price*volume and volume by minute (P, 391) for the (security_id, session)
    ``pairs`` (row order = pair index); column i + 1 includes minute i (0 = 09:30)."""
    px = B.minute_price()
    x = (
        bars.filter(pl.col("regular"))
        .with_columns(
            (
                (
                    pl.col("ts").dt.hour().cast(pl.Int32) * 60
                    + pl.col("ts").dt.minute().cast(pl.Int32)
                )
                - 570
            ).alias("i"),  # fmt: skip
            (px * pl.col("volume")).alias("pv"),
        )
        .filter((pl.col("i") >= 0) & (pl.col("i") < NMIN))
        .join(
            pairs.with_row_index("pid"),
            left_on=["security_id", "session_date"],
            right_on=["security_id", "session"],
        )  # fmt: skip
    )
    n = pairs.height
    pv = np.zeros((n, NMIN + 1))
    vol = np.zeros((n, NMIN + 1))
    pid = x["pid"].to_numpy().astype(np.int64)
    i = x["i"].to_numpy().astype(np.int64) + 1
    np.add.at(pv, (pid, i), np.nan_to_num(x["pv"].to_numpy()))
    np.add.at(vol, (pid, i), np.nan_to_num(x["volume"].to_numpy()))
    return np.cumsum(pv, axis=1, out=pv), np.cumsum(vol, axis=1, out=vol)


def _vwap(cpv: np.ndarray, cv: np.ndarray, pid: np.ndarray, a: np.ndarray, w: int) -> np.ndarray:
    a = np.clip(a, 0, NMIN)
    b = np.clip(a + w, 0, NMIN)
    v = cv[pid, b] - cv[pid, a]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(v > 0, (cpv[pid, b] - cpv[pid, a]) / v, np.nan)


def official_prints(b: B.Bars, ticker: str, next_year: bool = False
                    ) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(D,) an ETF's official close (closing auction print, else its last regular trade, else
    its last 5-minute close) and the next session's official open (opening auction print,
    else the next session's first 5-minute open). The last session's next open needs the
    next year's trade summary (``next_year``); without it, NaN."""
    from veyra.intraday import trades as TR

    h = b.etf[ticker]
    sid = b.ids[h]
    yrs = [b.year, b.year + 1] if next_year else [b.year]
    t = (
        TR.scan(yrs).filter(pl.col("security_id") == sid)
        .select("session_date", "open_auction_price", "close_auction_price", "last_regular")
        .collect().sort("session_date")
    )  # fmt: skip
    dates = np.asarray(b.dates).astype("datetime64[D]")
    td = t["session_date"].to_numpy().astype("datetime64[D]")
    pos = {d: i for i, d in enumerate(td.astype(object))}
    end = E._session_end(b) - 1
    bar_close = np.asarray(b.close[np.arange(b.D), end, h], dtype=np.float64)
    bar_open = np.asarray(b.open[:, 0, h], dtype=np.float64)
    ca = t["close_auction_price"].fill_null(t["last_regular"]).cast(pl.Float64).to_numpy()
    oa = t["open_auction_price"].cast(pl.Float64).to_numpy()
    close = np.array([ca[pos[d]] if d in pos else np.nan for d in dates.astype(object)])
    close = np.where(np.isfinite(close) & (close > 0), close, bar_close)
    opens = np.array([oa[pos[d]] if d in pos else np.nan for d in dates.astype(object)])
    opens = np.where(np.isfinite(opens) & (opens > 0), opens, bar_open)
    nopen = np.append(opens[1:], np.nan)
    if next_year:
        later = np.flatnonzero(td > dates[-1])
        if later.size and np.isfinite(oa[later[0]]) and oa[later[0]] > 0:
            nopen[-1] = oa[later[0]]
    return close, nopen


def _year(ev: pl.DataFrame, specs: list[MSpec], b: B.Bars, prev: B.Bars | None, p: P.Panel,
          risk: tuple[np.ndarray, np.ndarray], d1: np.datetime64 | None = None,
          next_year: bool = False) -> list[tuple[pl.DataFrame, int]]:  # fmt: skip
    """One (trade log, dropped) per spec; the month's minute bars are read once for all.
    ``d1``: the window's last session (``next_open`` never reads past it); ``next_year``: the
    next year is inside the window (for SPY's next open after the year's last session)."""
    dates = np.asarray(b.dates).astype("datetime64[D]")
    di = {d: i for i, d in enumerate(dates.astype(object))}
    ci = {s: i for i, s in enumerate(b.ids)}
    nb = np.where(b.early, B.NB_EARLY, B.NB) * 5  # session length in minutes
    n0 = ev.height
    ev = ev.filter(pl.col("session").is_in(list(di)) & pl.col("security_id").is_in(list(ci)))
    d = np.array([di[s] for s in ev["session"].to_list()], dtype=np.int64)
    j = np.array([ci[s] for s in ev["security_id"].to_list()], dtype=np.int64)
    m = ev["_m"].to_numpy()
    member = b.daily(p, p.member, False)[d, j] & ~b.daily(p, p.suspect, True)[d, j]
    base = (m >= 0) & (m < nb[d]) & member & (b.col[j] >= 0)
    pre_drop = n0 - ev.height + int((~base).sum())
    ev, d, j, m = ev.filter(pl.Series(base)), d[base], j[base], m[base]
    if ev.is_empty():
        return [(pl.DataFrame(), pre_drop) for _ in specs]
    hedges = {s.hedge for s in specs if s.hedge}
    hid_of = {h: b.ids[b.etf[h]] for h in hedges}
    cols = {k: [[] for _ in specs] for k in ("px_e", "px_x", "rh", "vol_e", "idx", "px_l", "rh_l")}
    month = ev["session"].dt.month().to_numpy()
    for mo in np.unique(month):
        sel = np.nonzero(month == mo)[0]
        e = ev[sel]
        pairs = e.select("security_id", "session").unique(maintain_order=True)
        for hid in hid_of.values():
            sp = e.select(pl.lit(hid).alias("security_id"), "session").unique()
            pairs = pl.concat([pairs, sp]).unique(maintain_order=True)
        raw = FL.month_bars(b.year, int(mo), columns=BAR_COLS,
                            pairs=pairs.rename({"session": "session_date"}))  # fmt: skip
        cpv, cv = _cum(raw, pairs)
        del raw
        pmap = {k: i for i, k in enumerate(zip(pairs["security_id"], pairs["session"],
                                                strict=True))}  # fmt: skip
        pid = np.array([pmap[k] for k in zip(e["security_id"], e["session"], strict=True)])
        for si, spec in enumerate(specs):
            aa = _entry_minute(m[sel], spec)
            w = spec.width
            xa = _exit_minute(aa, nb[d[sel]], spec)
            cols["px_e"][si].append(_vwap(cpv, cv, pid, aa, w))
            if spec.exit in AUCTION_EXITS:
                cols["px_x"][si].append(np.full(sel.size, np.nan))
            else:
                cols["px_x"][si].append(_vwap(cpv, cv, pid, xa, w))
            cols["vol_e"][si].append(
                cv[pid, np.clip(aa + w, 0, NMIN)] - cv[pid, np.clip(aa, 0, NMIN)]
            )
            if spec.hedge:
                hp = np.array([pmap[(hid_of[spec.hedge], s)] for s in e["session"]])
                if spec.exit in AUCTION_EXITS:
                    rh = _vwap(cpv, cv, hp, aa, w)  # the hedge's entry price, for now
                else:
                    rh = _vwap(cpv, cv, hp, xa, w) / _vwap(cpv, cv, hp, aa, w) - 1
            else:
                rh = np.zeros(sel.size)
            cols["rh"][si].append(rh)
            cols["idx"][si].append(sel)
            # the continuous-trading fallback of a late MOC: the session's last 5 minutes
            pl_, rl = np.full(sel.size, np.nan), np.zeros(sel.size)
            if spec.auto_close:
                xl = nb[d[sel]] - LAST_MIN
                pl_ = _vwap(cpv, cv, pid, xl, LAST_MIN)
                if spec.hedge:
                    rl = _vwap(cpv, cv, hp, xl, LAST_MIN) / _vwap(cpv, cv, hp, aa, w) - 1
            cols["px_l"][si].append(pl_)
            cols["rh_l"][si].append(rl)
    sig_d, adv_d = risk
    rank_all = C.liquidity_rank(b, p, adv=adv_d)
    tables = {m: C.spread_table(b, prev, p, m, rank=rank_all)
              for m in {s.cost.spread_model for s in specs}}  # fmt: skip
    floor_all = C.tick_floor(b)
    rows_all = b.rows_in(p)
    official = {}
    for spec in specs:
        if spec.hedge and spec.exit in AUCTION_EXITS and spec.hedge not in official:
            official[spec.hedge] = official_prints(b, spec.hedge, next_year)
    out = []
    for si, spec in enumerate(specs):
        cm = spec.cost
        hs = tables[cm.spread_model]
        idx = np.concatenate(cols["idx"][si])
        g = {
            k: np.concatenate(cols[k][si]) for k in ("px_e", "px_x", "rh", "vol_e", "px_l", "rh_l")
        }
        dd, jj = d[idx], j[idx]
        a = _entry_minute(m[idx], spec)
        xa = _exit_minute(a, nb[dd], spec)
        pc = b.col[jj]
        rows = rows_all[dd]
        auction = spec.exit in AUCTION_EXITS
        if auction:
            fits = a + spec.width <= nb[dd]
            close_d = p.close[rows, pc].astype(np.float64)
            if spec.exit == "close":
                r = close_d / g["px_e"] - 1
            else:
                pn = np.minimum(rows + 1, p.T - 1)
                ok_n = rows + 1 < p.T
                if d1 is not None:
                    ok_n &= p.dates[pn] <= d1  # never read past the window
                rn = np.where(ok_n, p.r_on[pn, pc], np.nan)
                r = (close_d / g["px_e"]) * (1 + rn) - 1
            if spec.hedge:
                hc, hn = official[spec.hedge]
                if spec.exit == "next_open" and spec.hedge_total_return:
                    split, div = E.etf_actions(b, spec.hedge, p.dates[-1] if d1 is None else d1)
                    hn = hn * split + div
                hpx = hc[dd] if spec.exit == "close" else hn[dd]
                g["rh"] = hpx / g["rh"] - 1
        else:
            fits = (xa + spec.width <= nb[dd]) & (xa >= a + spec.width if spec.exit else True)
            r = g["px_x"] / g["px_e"] - 1
        late = np.zeros(idx.size, bool)
        if spec.auto_close:
            late = M.REG_OPEN_MIN + a + spec.width > E.moc_cutoff(b)[dd, jj]
            r = np.where(late, g["px_l"] / g["px_e"] - 1, r)
            g["rh"] = np.where(late, g["rh_l"], g["rh"])
            xa = np.where(late, nb[dd] - LAST_MIN, xa)
        rh = np.nan_to_num(g["rh"])
        side = ev["side"].to_numpy().astype(np.float64)[idx]
        floor = floor_all[dd, jj]
        fallback = E._fallback(hs) * cm.spread_mult
        he = np.minimum(a // 30, B.NH - 1)
        hx = np.minimum(np.minimum(xa, NMIN - 1) // 30, B.NH - 1)
        spread_e = E._spread(hs[dd, he, jj] * cm.spread_mult, floor, fallback[dd, he])
        spread_x = E._spread(hs[dd, hx, jj] * cm.spread_mult, floor, fallback[dd, hx])
        imp = C.impact(sig_d[rows, pc], adv_d[rows, pc], cm)
        imp = np.where(np.isfinite(imp), imp, 0.0)
        fee = cm.fee_bps / 1e4
        cost_h = np.zeros(idx.size)
        if spec.hedge:
            h_hs = np.nan_to_num(hs[dd, he, b.etf[spec.hedge]] * cm.spread_mult, nan=0.5e-4)
            cost_h = 2 * (h_hs + fee)
        gross = side * (r - rh)
        if auction:
            cost = spread_e + imp + fee + cm.auction_bps / 1e4 + cost_h
            cost_impact = imp
            if late.any():  # a late MOC exits in continuous trading instead
                cost = np.where(late, spread_e + spread_x + 2 * imp + 2 * fee + cost_h, cost)
                cost_impact = np.where(late, 2 * imp, imp)
            spread_x = np.where(late, spread_x, 0.0)
        else:
            cost = spread_e + spread_x + 2 * imp + 2 * fee + cost_h
            cost_impact = 2 * imp
        dv_e = g["vol_e"] * g["px_e"]
        capped = cm.notional > cm.max_participation * g["vol_e"] * g["px_e"]
        keep = [c for c in ev.columns if not c.startswith("_")]
        df = ev[idx].select(keep).with_columns(
            pl.Series("entry_min", a, pl.Int32), pl.Series("ret", r), pl.Series("hedge_ret", rh),
            pl.Series("gross", gross), pl.Series("cost", cost),
            pl.Series("cost_spread", spread_e + spread_x), pl.Series("cost_impact", cost_impact),
            pl.Series("cost_hedge", cost_h), pl.Series("net", gross - cost),
            pl.Series("capped", capped),
        )  # fmt: skip
        liq = [pl.Series("dv_rank", rank_all[dd, jj], pl.Int32), pl.Series("dv_entry", dv_e)]
        df = df.with_columns(c for c in liq if c.name not in keep)  # the caller's columns win
        if spec.exit == "last":
            df = df.with_columns(pl.Series("exit_min", xa, pl.Int32))
        if spec.auto_close:
            df = df.with_columns(pl.Series("moc_late", late))
        ok = fits & np.isfinite(gross)
        out.append((df.filter(pl.Series(ok)), pre_drop + int((~ok).sum())))
    return out


def _exit_minute(a: np.ndarray, nbm: np.ndarray, spec: MSpec) -> np.ndarray:
    """First minute of the exit window: ``hold`` after the entry window's start, or the
    session's last ``width`` minutes (``exit="last"``; auction exits: the same, for the cost
    tables only)."""
    if spec.exit is None:
        return a + spec.hold
    return nbm - spec.width


def run_many(ev: pl.DataFrame, specs: list[MSpec], window: str = "is", names: list[str] | None = None,
             p: P.Panel | None = None, allow_ph: bool = False) -> list[E.Result]:  # fmt: skip
    """Backtest the same events under several specs, reading each month's bars once.
    ``ev``: one row per trade with ``security_id``, ``ts`` (event time, tz-aware) and ``side``
    (+1 / -1); other columns are carried into the trade logs. A spec with no trades gets a
    summary of 0 trades. Windows as in ``events.open_window``."""
    E.open_window(window, allow_ph)
    p = p or P.cached()
    names = names or [s.tag() for s in specs]
    d0, d1, years = E._window_years(window)
    risk = C.daily_risk(p)
    ev = _minutes(ev.filter(pl.col("side") != 0)).filter(
        pl.col("session").is_between(d0.astype(object), d1.astype(object)))  # fmt: skip
    logs: list[list[pl.DataFrame]] = [[] for _ in specs]
    dropped = [0] * len(specs)
    sessions = []
    built = set(B.years_built())
    prev = B.load_year(years[0] - 1) if years[0] - 1 in built else None
    for y in years:
        b = B.load_year(y)
        sessions.append(np.asarray(b.dates).astype("datetime64[D]"))
        e = ev.filter(pl.col("session").dt.year() == y)
        if e.height:
            nxt = y + 1 in years
            for si, (t, dr) in enumerate(_year(e, specs, b, prev, p, risk, d1, nxt)):
                dropped[si] += dr
                if t.height:
                    logs[si].append(t)
        prev = b
    s = np.concatenate(sessions)
    s = s[(s >= np.datetime64(d0)) & (s <= np.datetime64(d1))]
    out = []
    for si, spec in enumerate(specs):
        trades = pl.concat(logs[si], how="diagonal_relaxed") if logs[si] else pl.DataFrame()
        out.append(E.summarise(names[si], spec, trades, s, dropped[si]))
    return out


def run(ev: pl.DataFrame, spec: MSpec | None = None, window: str = "is", name: str = "",
        p: P.Panel | None = None, allow_ph: bool = False) -> E.Result:  # fmt: skip
    """``run_many`` for one spec."""
    return run_many(ev, [spec or MSpec()], window, [name], p, allow_ph)[0]


def subset(r: E.Result, mask: pl.Expr, name: str) -> E.Result:
    """Re-summarise a filtered part of a result's trade log (same sessions, same spec)."""
    return E.summarise(name, r.spec, r.trades.filter(mask),
                       r.daily["session"].to_numpy().astype("datetime64[D]"),
                       r.summary["dropped"])  # fmt: skip
