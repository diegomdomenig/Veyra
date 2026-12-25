"""Event-driven daily-idea alphas from EDGAR events and stakes (docs/daily_ideas/
market_relations.md): O16 ``activism_threat``, L10 ``rival_deal_spillover``, F10
``secondary_supply_recovery``. Events are placed on their ``known`` session (15:30 rule of
``veyra.sec.events``); peers are the top-10 business-text peers of ``rx/_sim_build``.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research import panel as P
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _fl_data as D

GRIDS: dict[str, dict] = {}
EVENTS = config.DATA_DIR / "clean" / "sec" / "events.parquet"


def text_peers(p):
    from veyra.research.alphas.rx import _sim_build as B

    return D.memo(p, "text_bus_k10", lambda: B.text_graph(p, "bus", k=10))


def _event_panel(p, name: str, frame: pl.DataFrame) -> np.ndarray:
    """(T, N) count of events (security_id, known) per session, 0 elsewhere."""

    def f():
        a = D.lay(p, frame.select("security_id", pl.col("known").cast(pl.Date),
                                  pl.lit(1.0).alias("n")), ["n"], "known", agg="sum")["n"]  # fmt: skip
        return np.nan_to_num(a)

    return D.cached(p, name, f)


# --------------------------------------------------------------------------- O16


def _o16(p, c, h):
    from veyra.research import relations as R
    from veyra.research.alphas.dx import fl_own

    def f():
        ev = fl_own.activist_events(p)
        recent = (ops.ts_sum(ev, h, 1) > 0).astype(np.float64)
        peer = R.peer_mean(text_peers(p), recent)
        mc = c.fund("mcap")
        with np.errstate(invalid="ignore", divide="ignore"):
            btop = c.fund("equity") / mc
            payout = c.fund("dividends_paid_ttm") / mc
        vuln = 0.5 + 0.5 * (c.rank(btop) + c.rank(-np.abs(payout)))  # cheap, low payout
        return peer * vuln

    return c.get(f"fl_o16_{h}", lambda: D.cached(p, f"o16_{h}_{price_tag(p)}", f))


GRIDS["activism_threat"] = D.grid(
    "activism_threat", "O16",
    lambda h: "Activism threat: share of the top-10 business-text peers with a first-time "
    f"activist 13D in the last {h} sessions x own vulnerability (book-to-price and low "
    "payout ranks)",
    _o16, (126, 252, 504), 252, "h", horizon="3-12m")  # fmt: skip


# --------------------------------------------------------------------------- L10


def target_events(p) -> np.ndarray:
    """(T, N) takeover-target events: the first third-party tender offer, merger proxy or
    going-private filing naming the security as subject in 365 days, on ``known``."""
    e = (
        pl.scan_parquet(EVENTS)
        .filter(pl.col("security_id").is_not_null() & pl.col("known").is_not_null()
                & (((pl.col("event_type") == "tender_offer_third_party")
                    & (pl.col("role") == "subject"))
                   | (pl.col("event_type") == "merger_proxy")
                   | ((pl.col("event_type") == "going_private") & (pl.col("role") == "subject"))))
        .select("security_id", "known")
        .collect()
        .sort("security_id", "known")
    )  # fmt: skip
    e = e.with_columns(pl.col("known").diff().over("security_id").dt.total_days().alias("gap"))
    e = e.filter(pl.col("gap").is_null() | (pl.col("gap") > 365))
    return _event_panel(p, "l10_targets", e)


def _l10(p, c, h):
    from veyra.research import relations as R

    def f():
        ev = target_events(p)
        recent = (ops.ts_sum(ev, h, 1) > 0).astype(np.float64)
        own = recent > 0
        x = R.peer_mean(text_peers(p), recent, normalize=False)
        return np.where(own, np.nan, x)  # names that are themselves targets are left out

    return c.get(f"fl_l10_{h}", lambda: D.cached(p, f"l10_{h}", f))


GRIDS["rival_deal_spillover"] = D.grid(
    "rival_deal_spillover", "L10",
    lambda h: "Rival deal spillover: weighted count of top-10 business-text peers that became "
    f"takeover targets (tender offer, merger proxy, going private) in the last {h} sessions",
    _l10, (32, 63, 126), 63, "h", horizon="1-6m")  # fmt: skip


# --------------------------------------------------------------------------- F10


def offering_events(p) -> np.ndarray:
    """(T, N) share offerings: ``offering`` or ``resale_offering`` events that are not note
    programmes, the first in 10 days per security, on ``known``."""
    e = (
        pl.scan_parquet(EVENTS)
        .filter(pl.col("security_id").is_not_null() & pl.col("known").is_not_null()
                & pl.col("event_type").is_in(["offering", "resale_offering"])
                & ~pl.col("note_program").fill_null(False))
        .select("security_id", "known")
        .unique()
        .collect()
        .sort("security_id", "known")
    )  # fmt: skip
    e = e.with_columns(pl.col("known").diff().over("security_id").dt.total_days().alias("gap"))
    e = e.filter(pl.col("gap").is_null() | (pl.col("gap") > 10))
    return _event_panel(p, "f10_offerings", e)


def _f10(p, c, h):
    def f():
        ev = offering_events(p)
        drop = np.maximum(0.0, -np.nan_to_num(c.rel_lr))  # day-0 fall against industry
        size = np.where(ev > 0, 0.001 + drop, 0.0)
        out = np.zeros((p.T, p.N))
        for k in range(h):
            out += ops.delay(size, k) if k else size
        return np.nan_to_num(out)

    x = c.get(f"fl_f10_{h}", f)
    return np.where(c.univ, x, np.nan)


GRIDS["secondary_supply_recovery"] = D.grid(
    "secondary_supply_recovery", "F10",
    lambda h: f"Long for {h} sessions after a share offering becomes public (EDGAR offering / "
    "resale prospectus, no note programmes), sized by the day-0 fall against the industry",
    _f10, (3, 5, 10), 5, "h", horizon="3-10d")  # fmt: skip


# --------------------------------------------------------------------------- F1


SP500 = config.DATA_DIR / "clean" / "sec" / "events_sp500.parquet"


def sp500_members_pit(dates: np.ndarray, ids: list[str], mcap: np.ndarray,
                      size: int = 500, among: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """(T, N) point-in-time S&P 500 membership estimate: a security's status at t is that of
    its latest change *public* by t (add -> in, delete -> out, from the earlier of the
    ``known`` and ``effective`` sessions); securities with no change public yet are filled
    by market cap at t up to ``size`` members. Unlike ``r2_flows.sp500_members`` (which sets
    the status before a security's first change from that change, i.e. knows which names
    will be added later), nothing after t is used. ``among`` (T, N): only these cells count (the
    universe of the day: a column that joins it later does not exist yet)."""
    e = pl.read_parquet(SP500).filter(pl.col("security_id").is_not_null())
    e = e.with_columns(pl.min_horizontal(pl.col("known").fill_null(pl.col("effective")),
                                         pl.col("effective")).alias("d")).sort("d")  # fmt: skip
    pos = {s: i for i, s in enumerate(ids)}
    T, N = len(dates), len(ids)
    status = np.full((T, N), -1, np.int8)  # -1 no public change yet, 0 out, 1 in
    for r in e.iter_rows(named=True):
        j = pos.get(r["security_id"])
        if j is None or r["d"] is None:
            continue
        k = np.searchsorted(dates, np.datetime64(r["d"], "D"))
        status[k:, j] = 1 if r["action"] == "add" else 0
    if among is not None:
        mcap = np.where(among, mcap, np.nan)
        status[~among] = 0
    mem = status == 1
    for t in range(T):
        need = size - int(mem[t].sum())
        if need <= 0:
            continue
        cand = np.where((status[t] == -1) & np.isfinite(mcap[t]), mcap[t], -np.inf)
        top = np.argsort(-cand)[:need]
        mem[t, top[np.isfinite(cand[top])]] = True
    return mem


def sp500_member_panel(p, c) -> np.ndarray:
    """(T, N) point-in-time S&P 500 membership estimate (:func:`sp500_members_pit`)."""

    def f():
        return sp500_members_pit(p.dates.astype("datetime64[D]"), list(p.ids),
                                 c.fund("mcap"), among=c.univ).astype(np.float64)  # fmt: skip

    return c.get("fl_sp500_mem_pit", lambda: D.cached(p, f"sp500_mem_pit_{price_tag(p)}", f)) > 0.5


def sp500_eligible(p, c) -> np.ndarray:
    """(T, N) bool: universe non-members of the S&P 500 that meet the published-rule
    proxies at t: market cap at least the 10th percentile of members' (the stated minimum
    tracks it), positive trailing-twelve-month and latest-quarter GAAP net income."""
    mem = sp500_member_panel(p, c)
    mc = c.fund("mcap")
    mm = np.where(mem & np.isfinite(mc), mc, np.nan)
    with np.errstate(invalid="ignore"):
        floor = np.nanpercentile(mm, 10, axis=1)
        return (c.univ & ~mem & (mc >= floor[:, None]) & (c.fund("net_income_ttm") > 0)
                & (c.fund("net_income_q") > 0))  # fmt: skip


def _f1(p, c, k):
    def f():
        el = sp500_eligible(p, c)
        # sessions since the name last became eligible
        since = np.zeros((p.T, p.N))
        run = np.zeros(p.N)
        for t in range(p.T):
            run = np.where(el[t], run + 1, 0)
            since[t] = run
        mc = c.fund("mcap")
        size = ops.cs_rank(np.where(el, np.log(np.where(mc > 0, mc, np.nan)), np.nan), el) + 0.5
        s = np.where(el, np.nan_to_num(size) * np.exp(-(since - 1) / k), 0.0)
        return s

    x = c.get(f"fl_f1pit_{k}", lambda: D.cached(p, f"f1pit_{k}_{price_tag(p)}", f))
    return np.where(c.univ, x, np.nan)


GRIDS["sp500_queue"] = D.grid(
    "sp500_queue", "F1",
    lambda k: "S&P 500 eligibility queue: universe non-members passing size (>= 10th pct of "
    "members' cap) and GAAP-profit (TTM and latest quarter > 0) proxies: size rank among them "
    f"x exp(-sessions since becoming eligible / {k}); 0 otherwise",
    _f1, (63, 126, 252), 126, "k", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- F9

F9_END = P.IS_END  # offerings read up to the in-sample end (ph.guard refuses later)


def f9_cache() -> Path:
    """File of the F9 offering events, named by the code that fetches and types them, the list
    of prospectuses and the texts on disk (``r2_overnight.offering_stamp``)."""
    from veyra.research.alphas.dx import _cache as K
    from veyra.sec import r2_overnight

    tag = K.stamp((), ("veyra.research.intraday.alphas.r2_edgar",))
    return (
        D.ROOT / f"f9_offer_events_v1_{F9_END.year}_{tag}_{r2_overnight.offering_stamp()}.parquet"
    )


def convertible_events(p) -> np.ndarray:
    """(T, N) 1 on the day-0 row of each convertible offering: overnight 424B prospectuses
    typed ``convertible`` by ``intraday/alphas/r2_edgar.offering_events`` (fetched from 2004
    to ``F9_END``; cached), the first per security in 10 days; day 0 = the first session
    that opens after the filing's acceptance (New York time)."""

    cache = f9_cache()

    def f():
        if cache.exists():
            e = pl.read_parquet(cache)
        else:
            from datetime import date

            from veyra.research.intraday.alphas import r2_edgar

            e = r2_edgar.offering_events(date(2004, 1, 1), F9_END)
            cache.parent.mkdir(parents=True, exist_ok=True)
            e.write_parquet(cache)
        # about four offerings a day: a month without any means the fetch stopped
        E.require_through(e, "ts", p, "r2_edgar offering events", slack_days=31)
        ny = pl.col("ts").dt.convert_time_zone("America/New_York")
        # hours are 8-bit numbers: without the cast 21:52 counts as before the open of its day
        minute = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
        e = (e.filter(pl.col("security") == "convertible")
             .with_columns(ny.dt.date().alias("d"), minute.alias("m"))
             .sort("security_id", "ts"))  # fmt: skip
        dates = p.dates.astype("datetime64[D]")
        d = e["d"].to_numpy().astype("datetime64[D]")
        before_open = e["m"].to_numpy() < 9 * 60 + 30
        r0 = np.where(before_open, np.searchsorted(dates, d, side="left"),
                      np.searchsorted(dates, d, side="right"))  # fmt: skip
        pos = {s: i for i, s in enumerate(p.ids)}
        out = np.zeros((p.T, p.N))
        last: dict[int, int] = {}
        for s, r in zip(e["security_id"].to_list(), r0.tolist(), strict=True):
            j = pos.get(s)
            if j is None or r >= p.T:
                continue
            if j in last and r - last[j] < 10:
                continue
            last[j] = r
            out[r, j] = 1.0
        return out

    return D.cached(p, f"f9_conv_events_{cache.stem.removeprefix('f9_offer_events_')}", f)


def _f9(p, c, h):
    ev = convertible_events(p)
    s = ops.ts_sum(ev, h, 1)  # rows r0 .. r0+h-1: from the day-0 close for h sessions
    return np.where(c.univ, np.nan_to_num(s), np.nan)


GRIDS["convert_hedge_pressure"] = D.grid(
    "convert_hedge_pressure", "F9",
    lambda h: "Convertible issuance (overnight 424B typed convertible): long "
    f"from the close of day 0 for {h} sessions (recovery from the hedgers' short)",
    _f9, (3, 5, 10), 5, "h", horizon="1-2w")  # fmt: skip
