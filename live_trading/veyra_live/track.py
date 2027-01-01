"""What each alpha made on a session that is over, by our own rules at Massive's prices: the graph on its page goes on day by day.

``python -m veyra_live.track``                 the evening job: every session that is not final yet: the new one, the one before, and any gap
``python -m veyra_live.track --session D``     one session, once more
``python -m veyra_live.track --since D``       every session from ``D`` on, or up to ``--until D``
``--no-insiders``                              don't read the insiders' filings (Forms 4) that the live program has not read, about 400 a session:
                                               EV110, EV110 3d and EV111 are then "not complete" there
``--again``                                    make our tables of the morning anew as well
``--force``                                    also in market hours and while the program that trades prepares the next session
``--no-alert``                                 the evening job tells nobody of a failure (else it does, by the live program's alerts: ``alerts.py``)
``--log``                                      write the log to ``work/track.log``, for a run without a window
``--task``                                     have Windows start the evening job at 17:00 on weekdays, and do nothing else

This has nothing to do with the paper account: a session with the program off comes out whole. For each session it

1. puts together what was known (``track_inputs.py``) and asks the live rules for every decision (``track_rules.py``);
2. keeps these decisions (``work/decisions``), or why there are none;
3. lets research's engine price them and what was still held (``track_price.py``).

**What it writes**, in ``data/live/tracked``, each file at once or not at all:

- ``daily.parquet``: a row for each alpha and session, as research's ``alone_daily.parquet``. Zeros: calculated, and nothing held. No row: not
  calculated. If an alpha could not be calculated but still held something from before, it has the row of what it held (``n`` 0);
- ``trades.parquet``: as ``alone_trades.parquet``, then ``open`` and more of the engine's columns. A trade that is ``open`` has its gross up to
  the last close; ``x_session`` is the day it is planned to leave;
- ``status.json``: which sessions are there (``final``: nothing will change any more), which are missing, which alphas are not complete and why,
  and what the last run could not do.

A run replaces the rows of its sessions and of those before whose trades were still held; the same data give the same rows.

**A session is final** when it was calculated after 11:30 of the next day (below), from Massive's file of all minutes, with no alpha and no price
missing. Until then every evening calculates it once more, but after 11:30 of the next day only ``TRIES`` times: some things never come.
``work/state`` has for each session how often that was, and which decisions its rows are of. A session whose decisions were never
priced, because the run was stopped or failed, is priced by the next run, whichever sessions that is for.

``VEYRA_TRACKED`` in the environment puts all of it, and what the builders keep, in another folder: for a trial.

**When everything is there** (New York time, measured on 2026-12-31):

- 16:15  the session's minutes, auctions, news and filings: a run at 16:59 found every decision that the program had made. EDGAR's lists of
         latest filings have all of the session; its index of the day comes about 22:10;
- 11:30 the next day  Massive marks its closes as final, and its file of all minutes is there. The hours after the close, which LL21 needs
         for the *next* session only, end at 20:00.

So one run in the evening tells the result, and the run of the next evening corrects it. ``--task`` starts it at 17:00. At that hour the program that trades has finished, and its evening work (20:15 to 22:50) has not begun. A session takes 1 to 2
minutes, one to two more if the program was off that morning, and 3 to 4 more if it has not read the insiders' filings.
No session is begun from 19:50 to 22:50, nor while the market is open: what is left is for the next evening.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import logging
import os
import subprocess
import sys
import time
from collections.abc import Collection, Iterator, Mapping, Sequence
from datetime import date, datetime, timedelta
from datetime import time as clock
from logging.handlers import RotatingFileHandler
from pathlib import Path

import polars as pl

from . import alerts, supervise
from . import track_inputs as I
from . import track_price as P
from .sessions import close
from .settings import ETFS, NY, ROOT, secret
from .track_build import TRACKED

log = logging.getLogger(__name__)

HERE = TRACKED
WORK = I.WORK
FIRST = date(2026, 9, 24)  # the first session, a holding time before the insiders' data of the backtest end; until 19 November only for the
# insiders' alphas (``track_inputs.WHOLE``)
HELD = 3  # a trade leaves at most so many sessions after its first one
SPAN = HELD + P.LATE  # and if it does not trade then, as research has it, on the first day it does within so many more
AT_ONCE = 25  # sessions priced together
SILENT = "VEYRA_NO_ALERTS"  # set in the environment, no run tells anybody anything: for the tests
SESSIONS = 3  # in a row without an alpha, and the owner is told
TRIES = 5  # evenings on which a session is calculated again that could have been final and is not
SETTLED = timedelta(minutes=15)  # after the close: then its last prices are there
SHUT_FROM = clock(9)  # until ``SETTLED`` after the close the PC belongs to the program that trades,
PREPARING = clock(19, 50), clock(22, 50)  # and here too
LATER = "this alpha was added to the list after the day was calculated"
c = pl.col


# --------------------------------------------------------------------------- one session's decisions


def _file(kind: str, day: date) -> Path:
    return WORK / kind / f"{day}.parquet"


def decide(day: date, insiders: bool, again: bool) -> None:
    """Keep the decisions of ``day``, and what the pricing needs of it."""
    from .track_rules import decide, frame

    facts, table, bars = I.gather(day, insiders, again)
    keep_prices(day, table, bars)
    decisions, lacks = decide(facts)
    x = frame(facts, [d for d in decisions if d.trade not in lacks])
    keep(day, x, lacks)
    log.info("%s: %d decisions%s", day, len(decisions), "".join(f"; {a}: {why}" for a, why in lacks.items()))


def keep(day: date, x: pl.DataFrame, why: Mapping[str, str]) -> None:
    """Write the decisions ``x`` of ``day``. An alpha that is lacking now and was not before keeps its first decisions: ``kept``."""
    path, why, kept = _file("decisions", day), dict(why), []
    if path.exists() and (kept := sorted(set(why) - set(lacks(day)))):
        log.warning("%s: the first decisions stay for %s", day, "; ".join(f"{a}: {why[a]}" for a in kept))
        x = pl.concat([x, pl.read_parquet(path).filter(c("trade").is_in(kept)).select(x.columns)])
        why = {a: w for a, w in why.items() if a not in kept}
    I._write(x, path, made_at=datetime.now(NY).isoformat(timespec="seconds"), lacks=json.dumps(why), kept=json.dumps(kept), alphas=json.dumps(list(P.SPECS)))


def keep_prices(day: date, table: pl.DataFrame, bars: pl.DataFrame) -> None:
    """The rows of ``day`` for the engine, without the close, and the day's sums for the spreads."""
    fund = c("ticker").is_in(ETFS) & (c("ref") > 0) & c("sector").is_null() & ~c("member")
    x = table.with_columns(date=pl.lit(day), etf=pl.when(fund).then("ticker"), div=c("dps"))  # as announced, for a share of before a split: research's ``div``
    I._write(x.select(c(k).cast(t) for k, t in P.ROW.items() if k != "close"), _file("rows", day))
    keep_sums(day, bars)


def keep_sums(day: date, bars: pl.DataFrame) -> None:
    I._write(P.ar_sums(bars), _file("ar", day))
    x = bars.filter(c("m").is_between(0, 389)).sort("m").group_by("security_id", maintain_order=True).agg(c("date").first(), last=c("close").last())
    I._write(x.sort("security_id"), _file("last", day))


def done(day: date) -> bool:
    return _file("decisions", day).exists()


def lacks(day: date) -> dict[str, str]:
    """By alpha, why it has no decisions of ``day``. One that came to the list after the day was calculated has none either."""
    meta = pl.read_parquet_metadata(_file("decisions", day))
    asked = json.loads(meta["alphas"]) if "alphas" in meta else P.alone.ST.NAMES  # before 2027 they were these
    return json.loads(meta["lacks"]) | {a: LATER for a in P.SPECS if a not in asked}


def made_at(day: date) -> str:
    return pl.read_parquet_metadata(_file("decisions", day))["made_at"]


# --------------------------------------------------------------------------- what is final and what is not


def _state(day: date) -> dict:
    """``tries``: how often it was calculated when it could have been final; ``priced``: ``made_at`` of the decisions that its rows are of;
    ``half``: its rows were being written; ``holes``: by alpha, the price that could not be had."""
    try:
        return json.loads((WORK / "state" / f"{day}.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def _note(day: date, **kw: object) -> None:
    _swap(json.dumps(_state(day) | kw, ensure_ascii=False), WORK / "state" / f"{day}.json")


def priced(day: date) -> bool:
    """Its rows are there, and of the decisions that are there."""
    x = _state(day)
    return done(day) and not x.get("half") and x.get("priced") == made_at(day)


def incomplete(day: date) -> dict[str, str]:
    return _state(day).get("holes", {}) | lacks(day)


def final(day: date) -> bool:
    """To calculate it again would change nothing."""
    f = WORK / "bars" / f"{day}.parquet"
    return (done(day) and not json.loads(pl.read_parquet_metadata(_file("decisions", day)).get("kept", "[]")) and datetime.fromisoformat(made_at(day)) >= I.due(day) and f.exists() and pl.read_parquet_metadata(f).get("source") == "file"
            and not [a for a, why in incomplete(day).items() if why not in (I.OLDER, LATER)])  # fmt: skip


def todo(days: Sequence[date]) -> list[date]:
    """What the evening job has to calculate of the finished sessions ``days``: the last two first, in case the time does not do for all."""
    have = [d for d in days if done(d)]
    if not have:
        return list(days[-1:])
    x = [d for d in days if d >= have[0] and not final(d) and _state(d).get("tries", 0) < TRIES]
    return [d for d in x if d in days[-2:]] + [d for d in reversed(x) if d not in days[-2:]]


# --------------------------------------------------------------------------- the prices of a stretch of sessions


def _rows(days: Sequence[date], wanted: pl.DataFrame) -> tuple[pl.DataFrame, list[str]]:
    """``P.ROW`` for the names of ``wanted`` (security, session) and all funds, and what is odd. A name that is no member any more, or whose
    session was not calculated, has a row of the daily bars and of the splits and dividends of the day."""
    out, odd, known = [], [], {}
    before = [d for d in I.calendar(days[0], 12) if d < days[0]]
    prev = dict(I.daily(before[-1]))  # the last close of each ticker: one that is halted keeps its own
    for d in days:
        f = _file("rows", d)
        x = pl.read_parquet(f) if f.exists() else pl.DataFrame(schema={k: t for k, t in P.ROW.items() if k != "close"})
        known |= dict(x.filter(c("ticker") != "").select("security_id", "ticker").iter_rows())
        need = set(wanted.filter(c("date") == d)["security_id"])
        x = x.filter(c("security_id").is_in(list(need)) | c("etf").is_not_null())
        today = I.daily(d)
        lost = [i for i in need - set(x.filter(c("ticker") != "", c("ref") > 0)["security_id"]) if i in known]
        if lost:
            split, paid = _actions(d)
            t = [known[i] for i in lost]
            s = [split.get(k, 1.0) for k in t]
            fund = {k: i for i, k in known.items() if k in ETFS}
            own = pl.DataFrame({"security_id": lost, "date": d, "ticker": t, "etf": [k if fund.get(k) == i else None for i, k in zip(lost, t, strict=True)],
                                "member": False, "ref": [prev.get(k) and prev[k] / q for k, q in zip(t, s, strict=True)], "split": s,
                                "div": [paid.get(k, 0.0) for k in t], "ssr_prev": False}, strict=False)  # fmt: skip
            prev |= {k: prev[k] / q for k, q in zip(t, s, strict=True) if prev.get(k)}
            x = pl.concat([x.filter(~c("security_id").is_in(lost)), own.select(pl.lit(None, v).alias(k) if k not in own.columns else c(k).cast(v)
                                                                             for k, v in P.ROW.items() if k != "close")])  # fmt: skip
        x = x.with_columns(close=c("ticker").replace_strict(today, default=None, return_dtype=pl.Float64))
        gone = x.filter(c("close").is_null() | c("ref").is_null())
        odd += [f"{t or i} has no close on {d}" for i, t in gone.select("security_id", "ticker").iter_rows() if i in need]
        out.append(x.filter(c("close").is_not_null(), c("ref").is_not_null()).select(list(P.ROW)))
        prev |= today
    return pl.concat(out), odd


def _actions(day: date) -> tuple[dict[str, float], dict[str, float]]:
    """The splits and the dividends of ``day`` by ticker, from Massive."""
    from . import prices as px

    got = []
    for name, key in (("splits", "execution_date"), ("dividends", "ex_dividend_date")):
        path = WORK / "actions" / f"{day}.{name}.json"
        if not I.settled(path, day):
            _swap(json.dumps(px.pages(f"/stocks/v1/{name}", {key: str(day), "limit": 5000})), path)
        got.append(json.loads(path.read_text(encoding="utf-8")))
    split = {x["ticker"]: x["split_to"] / x["split_from"] for x in got[0] if x.get("split_from")}
    paid: dict[str, float] = {}
    for x in got[1]:
        if x.get("currency", "USD") == "USD":
            paid[x["ticker"]] = paid.get(x["ticker"], 0.0) + float(x["cash_amount"] or 0)
    return split, paid


def _table(kind: str, days: Collection[date]) -> pl.DataFrame:
    """Ours of ``ar`` or ``last``, and before them research's."""
    old = pl.read_parquet(P.seed(WORK / "seed") / f"{kind}.parquet")
    new = [pl.read_parquet(f) for d in sorted(days) if (f := _file(kind, d)).exists()]
    if not new:
        return old
    x = pl.concat(new)
    return pl.concat([old.filter(~c("date").is_in(x["date"].unique().to_list())), x.select(c(k).cast(t) for k, t in old.schema.items())])


Holes = dict[tuple[date, str], str]


def price(days: list[date], until: date) -> tuple[pl.DataFrame, pl.DataFrame, Holes, list[str]]:
    """The trades entered on ``days`` up to ``until`` and the daily rows; the alphas of a session of which a price could not be had, so that
    they are not complete; and what is odd. ``days`` after ``until`` only tell how the trades ended."""
    x = pl.concat([pl.DataFrame(schema=P.FRAME), *(pl.read_parquet(_file("decisions", d)) for d in days if d <= until and done(d))])
    every = I.calendar(days[-1], 200)
    at = {d: k for k, d in enumerate(every)}
    # each name is needed from its entry to its exit, and so is its hedge
    fund = {t: i for d in days if _file("rows", d).exists() for t, i in pl.read_parquet(_file("rows", d)).filter(c("etf").is_not_null()).select("etf", "security_id").iter_rows()}
    spans = {k: v.days for k, v in P.SPECS.items()}
    want = {(i, d) for i in fund.values() for d in days}
    opens, closes, uses, ends = {(fund["SPY"], d) for d in days}, set(), [], set()
    for trade, i, d, hedge in x.select("trade", "security_id", "session", "hedge").iter_rows():
        both = [q for q in (i, fund.get(hedge or "")) if q]
        held = [q for q in every[at[d] : at[d] + spans[trade] + 1] if q in at]
        want |= {(q, e) for q in both for e in held}
        spec = P.SPECS[trade]
        if len(held) == spans[trade] + 1 > 1:
            ends.add((i, held[-1]))
        o = {(q, d) for q in both if spec.entry in ("moo", "loo")} | {(q, held[-1]) for q in both if spec.exit == "open" and len(held) > 1}
        z = {(q, d) for q in both if spec.entry == "moc"}
        opens, closes = opens | o, closes | z
        uses.append((trade, d, o, z, {(q, d) for q in both}))
    asked = lambda: pl.DataFrame(sorted(want), schema={"security_id": pl.String, "date": pl.Date}, orient="row")  # noqa: E731
    rows, odd = _rows(days, asked())
    # one that did not trade on the day it should leave is looked for on the next ones, as the engine does
    if late := ends - set(rows.select("security_id", "date").iter_rows()):
        want |= {(i, e) for i, d in late for e in every[at[d] + 1 : at[d] + 1 + P.LATE]}
        rows, _ = _rows(days, asked())
    names = asked()
    ticker = {(i, d): t for i, d, t in rows.select("security_id", "date", "ticker").iter_rows()}
    o, z, bars, minutes = [], [], [], set()
    for d in days:
        o.append(I.openings(d, {i: ticker[i, d] for i, e in opens if e == d and (i, d) in ticker}).with_columns(date=pl.lit(d)))
        z.append(I.closings(d, {i: ticker[i, d] for i, e in closes if e == d and (i, d) in ticker}).with_columns(date=pl.lit(d)))
        if (f := I.WORK / "bars" / f"{d}.parquet").exists():
            minutes |= {(i, d) for i in json.loads(pl.read_parquet_metadata(f)["names"])}
            bars.append(pl.scan_parquet(f).filter(c("m").is_between(0, 389), c("security_id").is_in(names.filter(c("date") == d)["security_id"].to_list())).collect())
    got = [{(i, d) for i, d in pl.concat(q).select("security_id", "date").iter_rows()} for q in (o, z)] + [minutes]
    holes = {}
    for trade, d, *need in uses:
        for what, have, asked in zip(("opening", "closing auction", "minutes"), got, need, strict=True):
            for i, e in asked - have:
                holes[d, trade] = f"the {what} of {ticker.get((i, e), i)} on {e} could not be had"
    x = x.join(pl.DataFrame(list(holes), schema={"session": pl.Date, "trade": pl.String}, orient="row"), on=["session", "trade"], how="anti")
    pick = lambda q, s: pl.concat(q).select(c(k).cast(t) for k, t in s.items())  # noqa: E731
    seed, last = P.seed(WORK / "seed"), days[-1]
    world = P.World(rows, pick(o, P.OPENING).with_columns(c("open").fill_nan(None)).drop_nulls("open"), pick(z, P.CLOSING).with_columns(c("close_vol").fill_nan(None)),
                    pick(bars, P.BARS), _table("ar", every), _table("last", every), pl.read_parquet(seed / "names.parquet"),
                    pl.read_parquet(seed / "funds.parquet"))  # fmt: skip
    with world():
        t, drops = P.priced(x, world.days[-1])
        trades, daily = P.results(t, last, days)
    log.info("not traded: %s", drops)
    return trades, daily, holes, odd


# --------------------------------------------------------------------------- the files


def _swap(text: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    from .prices import swap

    swap(tmp, path)


def _old(name: str, schema: dict) -> pl.DataFrame:
    path = HERE / f"{name}.parquet"
    return pl.read_parquet(path) if path.exists() else pl.DataFrame(schema=schema)


def update(changed: Collection[date], failed: Mapping[date, str] | None = None, until: date | None = None) -> None:
    """Price anew whatever a change of these sessions can move, and all that was never priced, and write the files. ``failed``, ``until`` (the
    last session that is over): for the status."""
    stored = sorted(date.fromisoformat(f.stem) for f in (WORK / "decisions").glob("*.parquet"))
    every = [d for d in I.calendar(stored[-1]) if d >= stored[0]]
    if changed := sorted({d for d in changed if d in every} | {d for d in stored if not priced(d)}):
        _update(every, changed[0])
    status([d for d in I.calendar(max(until or stored[-1], stored[-1])) if d >= stored[0]], failed or {})


def _update(every: list[date], changed: date) -> None:
    """Price the sessions from ``changed`` on, and those before whose trades were held then: its closes may not have been final."""
    old = _old("trades", P.TRADES)
    held = old.filter(c("open") | (c("x_session") >= changed))["session"].to_list()
    k = min([max(every.index(changed) - HELD, 0), *(every.index(d) for d in held if d in every)])
    odd = []
    for q in every[k:]:
        _note(q, half=True)  # a run that is stopped on the way leaves this behind, and the next one prices them all again
    for i in range(k, len(every), AT_ONCE):
        write = every[i : i + AT_ONCE]
        # what those before hold still counts on the first days; what the last ones hold is seen to its end if that is there
        t, d, holes, said = price(every[max(i - SPAN, 0) : i + AT_ONCE + SPAN], write[-1])
        holes = {q: why for q, why in holes.items() if q[0] in write}
        t, d = t.filter(c("session").is_in(write)), d.filter(c("date").is_in(write))
        odd += said
        # an alpha that could not be calculated has a row only for what it still held
        none = [(q, a) for q in write for a in (lacks(q) if done(q) else P.alone.NAMES)] + list(holes)
        none = pl.DataFrame(none, schema={"date": pl.Date, "trade": pl.String}, orient="row")
        d = d.join(none, on=["date", "trade"], how="anti").vstack(d.join(none, on=["date", "trade"], how="semi").filter(c("gross") != 0))
        t = pl.concat([_old("trades", P.TRADES).filter(~c("session").is_in(write)), t]).sort("session", "trade", "t", "security_id", "side")
        d = pl.concat([_old("daily", P.DAILY).filter(~c("date").is_in(write)), d]).sort("date", "trade")
        I._write(t, HERE / "trades.parquet")
        I._write(d, HERE / "daily.parquet")
        for q in write:
            _note(q, half=False, priced=made_at(q) if done(q) else None, holes={a: why for (x, a), why in holes.items() if x == q})
    for text in dict.fromkeys(odd):
        log.warning("%s", text)


def status(every: Sequence[date], failed: Mapping[date, str]) -> None:
    """``failed``, by session: what the last run could not do (one that was calculated before keeps what it had)."""
    have = [d for d in every if done(d) and _state(d).get("priced")]
    one = {str(d): {"made_at": made_at(d), "final": final(d) and priced(d), "incomplete": incomplete(d)} for d in have}
    x = {"written": datetime.now(NY).isoformat(timespec="seconds"), "first": str(every[0]), "last": str(have[-1]) if have else None,
         "missing": [str(d) for d in every if d not in have], "sessions": one,
         "failed": {str(d): why for d, why in failed.items()}}  # fmt: skip
    _swap(json.dumps(x, indent=1, ensure_ascii=False), HERE / "status.json")


# --------------------------------------------------------------------------- the run


@contextlib.contextmanager
def alone() -> Iterator[None]:
    """One run at a time."""
    import msvcrt

    WORK.mkdir(parents=True, exist_ok=True)
    with open(WORK / "lock", "a+b") as f:
        f.seek(0)
        try:
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            raise SystemExit("another run is under way") from None
        yield


def over(day: date) -> bool:
    """The session is finished, and its last prices have had time to come."""
    end = close(day)
    return end is not None and datetime.now(NY) - end > SETTLED


def busy(at: datetime) -> str:
    """Why nothing may be begun at this moment ("": it may)."""
    end = close(at.date())
    if end and at.time() >= SHUT_FROM and at <= end + SETTLED:
        return "the market is open"
    return "the program that trades prepares the next session" if PREPARING[0] <= at.time() < PREPARING[1] else ""


def stuck(today: date) -> list[str]:
    """The alphas that could not be calculated on any of the last ``SESSIONS`` sessions, on the evening when they are as many: a day that
    lacks one alpha is no failure of the run, and its page says so, but this should not go on unseen."""
    have = sorted(date.fromisoformat(f.stem) for f in (WORK / "decisions").glob("*.parquet"))
    if not have or have[-1] != today:
        return []
    lost = [{a for a, why in lacks(d).items() if why not in (I.OLDER, LATER)} for d in have[-SESSIONS - 1 :]]
    return sorted(set.intersection(*lost[-SESSIONS:]) - (lost[0] if len(lost) > SESSIONS else set())) if len(lost) >= SESSIONS else []


def tell(failed: Mapping[date, str], why: str = "", lost: Collection[str] = ()) -> None:
    """One message to the owner. ``why``: the whole run broke; ``lost``: ``stuck``. What an error says stands in the log only."""
    text = [f"Paper tracking of the alphas: the evening run broke ({why})."] if why else []
    if lost:
        text.append(f"Paper tracking of the alphas: no results of {', '.join(lost)} for {SESSIONS} sessions in a row; the alpha's page says why.")
    gone, old = [d for d in failed if not _state(d).get("priced")], [d for d in failed if _state(d).get("priced")]
    for days, what in ((gone, "no results, the graphs have a gap there"), (old, "could not be calculated again, the first results stay")):
        if days:
            kinds = sorted({failed[d].split(":")[0] for d in days})
            text.append(f"Paper tracking of the alphas: {', '.join(map(str, sorted(days)))}: {what} ({', '.join(kinds)}).")
    over_ = sorted(d for d in failed if _state(d).get("tries", 0) >= TRIES)
    if failed or why:
        text.append("The run of the next evening tries again" + (f", but not {', '.join(map(str, over_))} any more" if over_ else "") + ". Nothing that trades is touched by this.")
    alerts.start(lambda: secret("NTFY_TOPIC"))
    alerts.alert("\n".join(text), critical=False)


def _run(a: argparse.Namespace) -> tuple[dict[date, str], int]:
    """What failed, and the exit code."""
    t0, today = time.monotonic(), datetime.now(NY).date()
    over_ = [d for d in I.calendar(today) if d >= FIRST and over(d)]
    evening = not (a.session or a.since)
    with alone():
        if a.session:
            days = [d for d in over_ if d == a.session]
        elif a.since:
            days = [d for d in over_ if a.since <= d <= (a.until or today)]
        else:
            days = todo(over_)
        if not days and not evening:
            print("no such session is over")
            return {}, 2
        failed, good, tried = {}, [], []
        with I.polite():
            for k, d in enumerate(days):
                if not a.force and (why := busy(datetime.now(NY))):
                    log.warning("%s: %s left for the next run", why, ", ".join(map(str, days[k:])))
                    break
                if datetime.now(NY) >= I.due(d):
                    tried.append(d)
                try:
                    decide(d, not a.no_insiders, a.again)
                    good.append(d)
                except Exception as e:  # noqa: BLE001 - the other sessions are calculated all the same; this one stays missing, or as it was
                    log.exception("%s", d)
                    failed[d] = f"{type(e).__name__}: {e}"
            for d in tried if good else ():  # a run that reached nothing at all, as in an outage, is no try
                _note(d, tries=_state(d).get("tries", 0) + 1)
            stored = any((WORK / "decisions").glob("*.parquet"))
            try:
                if stored:
                    update(good, failed, over_[-1])
            except Exception as e:  # noqa: BLE001 - the status must say so; the next run prices what has no rows
                log.exception("prices")
                failed |= {d: f"{type(e).__name__}: its decisions could not be priced: {e}" for d in {*good, *(d for d in over_ if done(d) and not priced(d))} if not priced(d)}
                failed = failed or {over_[-1]: f"{type(e).__name__}: {e}"}
                stored = False
            if not stored and over_:
                first = min((d for d in over_ if done(d)), default=min(days, default=over_[-1]))
                status([d for d in over_ if d >= first], failed)
    log.info("%d sessions in %.0f s; %d requests to Massive, %d to the SEC", len(good), time.monotonic() - t0, I.COUNT.massive, I.COUNT.sec)
    for d, why in failed.items():
        print(f"{d} is not calculated: {why}")
    return failed, 1 if failed else 0


TASK = "Veyra track"


def task() -> str:
    """The PowerShell commands that register the evening job, as ``supervise.py`` has them for the other two. The hour is this PC's."""
    here = I.HERE
    python = ROOT / ".venv-live" / "Scripts" / "pythonw.exe"
    if (here.parent / ".git").is_file():
        raise SystemExit(f"{here.parent} is a worktree: register it from the folder that the program runs in")
    if not python.exists():
        raise SystemExit(f"{python} is not there")
    if datetime.now().astimezone().utcoffset() != datetime.now(NY).utcoffset():
        raise SystemExit("this PC is not on New York time")
    first = datetime.now(NY) + timedelta(hours=7)  # today if it is not 17:00 yet
    return f"""$ErrorActionPreference = 'Stop'
$set = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
  -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 3)
$at = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At 17:00
$at.StartBoundary = '{first:%Y-%m-%d}T17:00:00'  # without a zone: else it would be 18:00 in summer
$do = New-ScheduledTaskAction -Execute '{python}' -Argument '-m veyra_live.track --log' -WorkingDirectory '{here}'
Register-ScheduledTask -TaskName '{TASK}' -Trigger $at -Settings $set -Action $do -Force | Out-Null
"""


def _logs(to_file: bool) -> None:
    if to_file:
        WORK.mkdir(parents=True, exist_ok=True)
        h = RotatingFileHandler(WORK / "track.log", maxBytes=2_000_000, backupCount=3, encoding="utf-8")
    else:
        h = logging.StreamHandler(sys.stdout)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", handlers=[h])
    for name in ("httpx", "botocore", "boto3", "urllib3"):
        logging.getLogger(name).setLevel(logging.WARNING)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--session", type=date.fromisoformat)
    p.add_argument("--since", type=date.fromisoformat)
    p.add_argument("--until", type=date.fromisoformat)
    p.add_argument("--no-insiders", action="store_true", help="do not read the Forms 4 that the live program has not read")
    p.add_argument("--again", action="store_true", help="make our own tables of the morning anew")
    p.add_argument("--force", action="store_true", help="at any hour")
    p.add_argument("--no-alert", action="store_true", help="the evening job tells nobody of a failure")
    p.add_argument("--log", action="store_true", help="write the log to a file")
    p.add_argument("--task", action="store_true", help="have Windows start the evening job at 17:00 on weekdays")
    a = p.parse_args(argv)
    if a.task:
        code = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", task()], check=False).returncode
        print(f"'{TASK}' is {'not ' if code else ''}registered")
        return code
    _logs(a.log or sys.stdout is None)  # none: ``pythonw``
    if not a.force and (why := busy(datetime.now(NY))):
        log.warning("not now: %s", why)
        return 4
    evening = not (a.session or a.since)
    broke = ""
    supervise.awake(True)
    try:
        failed, code = _run(a)
    except (Exception, SystemExit) as e:
        log.exception("the run broke")
        if not evening:
            raise
        failed, code, broke = {}, 1, str(e) if isinstance(e, SystemExit) else type(e).__name__
    finally:
        supervise.awake(False)
    lost = stuck(datetime.now(NY).date()) if evening and not broke else []
    if evening and (failed or broke or lost) and not a.no_alert and not os.environ.get(SILENT) and not os.environ.get("VEYRA_TRACKED"):
        tell(failed, broke, lost)
    return code


if __name__ == "__main__":
    sys.exit(main())
