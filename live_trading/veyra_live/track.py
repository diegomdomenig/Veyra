"""What each alpha made on a session that is over, by our own rules at Massive's prices: the graph on its page goes on day by day.

``python -m veyra_live.track``                 the evening job: the sessions that are new, and the last one again, whose data are final now
``python -m veyra_live.track --session D``     one session, once more
``python -m veyra_live.track --since D``       every session from ``D`` on, or up to ``--until D``
``--no-insiders``                              don't read the insiders' filings (Forms 4) that the live program has not read, about 400 a session:
                                               EV110, EV110 3d and EV111 are then "not complete" there
``--again``                                    make our tables of the morning anew as well

This has nothing to do with the paper account: a session with the program off comes out whole. For each session it

1. puts together what was known (``track_inputs.py``) and asks the live rules for every decision (``track_rules.py``);
2. keeps these decisions (``work/decisions``), or why there are none;
3. lets research's engine price them and what was still held (``track_price.py``).

**What it writes**, in ``data/live/tracked``, each file at once or not at all:

- ``daily.parquet``: a row for each alpha and session, as research's ``alone_daily.parquet``. Zeros: calculated, and nothing held. No row: not
  calculated. If an alpha could not be calculated but still held something from before, it has the row of what it held (``n`` 0);
- ``trades.parquet``: as ``alone_trades.parquet``, then ``open`` and more of the engine's columns. A trade that is ``open`` has its gross up to
  the last close; ``x_session`` is the day it is planned to leave;
- ``status.json``: which sessions are there, which are missing, which alphas are not complete and why, and what the last run could not calculate.

A run replaces the rows of its sessions and of the three before, whose trades may still have been held; the same data give the same rows.

**When everything is there** (New York time, measured on 2026-12-31):

- 16:15  the session's minutes, auctions, news and filings: a run at 16:59 found every decision that the program had made. EDGAR's lists of
         latest filings have all of the session; its index of the day comes about 22:10;
- 11:30 the next day  Massive marks its closes as final, and its file of all minutes is there. The hours after the close, which LL21 needs
         for the *next* session only, end at 20:00.

So one run in the evening tells the result, and the run of the next evening, which does the session before once more, corrects it. Recommended:
17:00. At that hour the program that trades has finished, and its evening work (20:15 to 22:50) has not begun. A session takes 1 to 2
minutes, one to two more if the program was off that morning, and 3 to 4 more if it has not read the insiders' filings.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import logging
import sys
import time
from collections.abc import Collection, Iterator, Mapping, Sequence
from datetime import date, datetime
from pathlib import Path

import polars as pl

from . import track_inputs as I
from . import track_price as P
from .settings import ETFS, LIVE, NY

log = logging.getLogger(__name__)

HERE = LIVE / "tracked"
WORK = I.WORK
FIRST = date(2026, 9, 24)  # the first session, a holding time before the insiders' data of the backtest end; until 19 November only for the
# insiders' alphas (``track_inputs.WHOLE``)
HELD = 3  # a trade leaves at most so many sessions after its first one
AT_ONCE = 25  # sessions priced together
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
    I._write(x, _file("decisions", day), made_at=datetime.now(NY).isoformat(timespec="seconds"), lacks=json.dumps(lacks))
    log.info("%s: %d decisions%s", day, len(decisions), "".join(f"; {a}: {why}" for a, why in lacks.items()))


def keep_prices(day: date, table: pl.DataFrame, bars: pl.DataFrame) -> None:
    """The rows of ``day`` for the engine, without the close, and the day's sums for the spreads."""
    fund = c("ticker").is_in(ETFS) & (c("ref") > 0) & c("sector").is_null() & ~c("member")
    x = table.with_columns(date=pl.lit(day), etf=pl.when(fund).then("ticker"), div=c("dps") * c("split"))
    I._write(x.select(c(k).cast(t) for k, t in P.ROW.items() if k != "close"), _file("rows", day))
    keep_sums(day, bars)


def keep_sums(day: date, bars: pl.DataFrame) -> None:
    I._write(P.ar_sums(bars), _file("ar", day))
    x = bars.filter(c("m").is_between(0, 389)).sort("m").group_by("security_id", maintain_order=True).agg(c("date").first(), last=c("close").last())
    I._write(x.sort("security_id"), _file("last", day))


def _holes(day: date) -> Path:
    return WORK / "holes" / f"{day}.json"


def done(day: date) -> bool:
    return _file("decisions", day).exists()


def lacks(day: date) -> dict[str, str]:
    return json.loads(pl.read_parquet_metadata(_file("decisions", day))["lacks"])


# --------------------------------------------------------------------------- the prices of a stretch of sessions


def _rows(days: Sequence[date], wanted: pl.DataFrame) -> tuple[pl.DataFrame, list[str]]:
    """``P.ROW`` for the names of ``wanted`` (security, session) and all funds, and what is odd. A name that is no member any more, or whose
    session was not calculated, has a row of the daily bars and of the splits and dividends of the day."""
    out, odd, known = [], [], {}
    before = [d for d in I.calendar(days[0], 12) if d < days[0]]
    closes = {before[-1]: I.daily(before[-1])}
    for d in days:
        f = _file("rows", d)
        x = pl.read_parquet(f) if f.exists() else pl.DataFrame(schema={k: t for k, t in P.ROW.items() if k != "close"})
        known |= dict(x.filter(c("ticker") != "").select("security_id", "ticker").iter_rows())
        need = set(wanted.filter(c("date") == d)["security_id"])
        x = x.filter(c("security_id").is_in(list(need)) | c("etf").is_not_null())
        closes[d] = I.daily(d)
        prev = closes[max(q for q in closes if q < d)]
        lost = [i for i in need - set(x.filter(c("ticker") != "", c("ref") > 0)["security_id"]) if i in known]
        if lost:
            split, paid = _actions(d)
            t = [known[i] for i in lost]
            s = [split.get(k, 1.0) for k in t]
            fund = {k: i for i, k in known.items() if k in ETFS}
            own = pl.DataFrame({"security_id": lost, "date": d, "ticker": t, "etf": [k if fund.get(k) == i else None for i, k in zip(lost, t, strict=True)],
                                "member": False, "ref": [prev.get(k) and prev[k] / q for k, q in zip(t, s, strict=True)], "split": s,
                                "div": [paid.get(k, 0.0) for k in t], "ssr_prev": False}, strict=False)  # fmt: skip
            x = pl.concat([x.filter(~c("security_id").is_in(lost)), own.select(pl.lit(None, v).alias(k) if k not in own.columns else c(k).cast(v)
                                                                             for k, v in P.ROW.items() if k != "close")])  # fmt: skip
        x = x.with_columns(close=c("ticker").replace_strict(closes[d], default=None, return_dtype=pl.Float64))
        gone = x.filter(c("close").is_null() | c("ref").is_null())
        odd += [f"{t or i} has no close on {d}" for i, t in gone.select("security_id", "ticker").iter_rows() if i in need]
        out.append(x.filter(c("close").is_not_null(), c("ref").is_not_null()).select(list(P.ROW)))
    return pl.concat(out), odd


def _actions(day: date) -> tuple[dict[str, float], dict[str, float]]:
    """The splits and the dividends of ``day`` by ticker, from Massive."""
    from . import prices as px

    got = []
    for name, key in (("splits", "execution_date"), ("dividends", "ex_dividend_date")):
        path = WORK / "actions" / f"{day}.{name}.json"
        if not path.exists():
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


def price(days: list[date]) -> tuple[pl.DataFrame, pl.DataFrame, Holes, list[str]]:
    """The trades entered on ``days`` and the daily rows; the alphas of a session of which a price could not be had, so that they are not
    complete; and what is odd."""
    x = pl.concat([pl.read_parquet(_file("decisions", d)) for d in days if done(d)])
    every = I.calendar(days[-1], 200)
    at = {d: k for k, d in enumerate(every)}
    # each name is needed from its entry to its exit, and so is its hedge
    fund = {t: i for d in days if _file("rows", d).exists() for t, i in pl.read_parquet(_file("rows", d)).filter(c("etf").is_not_null()).select("etf", "security_id").iter_rows()}
    spans = {k: v.days for k, v in P.SPECS.items()}
    want = {(i, d) for i in fund.values() for d in days}
    opens, closes, uses = {(fund["SPY"], d) for d in days}, set(), []
    for trade, i, d, hedge in x.select("trade", "security_id", "session", "hedge").iter_rows():
        both = [q for q in (i, fund.get(hedge or "")) if q]
        held = [q for q in every[at[d] : at[d] + spans[trade] + 1] if q in at]
        want |= {(q, e) for q in both for e in held}
        spec = P.SPECS[trade]
        o = {(q, d) for q in both if spec.entry in ("moo", "loo")} | {(q, held[-1]) for q in both if spec.exit == "open" and len(held) > 1}
        z = {(q, d) for q in both if spec.entry == "moc"}
        opens, closes = opens | o, closes | z
        uses.append((trade, d, o, z, {(q, d) for q in both}))
    names = pl.DataFrame(sorted(want), schema={"security_id": pl.String, "date": pl.Date}, orient="row")
    rows, odd = _rows(days, names)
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


def update(changed: Collection[date], failed: Mapping[date, str] | None = None) -> None:
    """Price anew whatever a change of these sessions can move, and write the files. ``failed``: for the status."""
    stored = sorted(date.fromisoformat(f.stem) for f in (WORK / "decisions").glob("*.parquet"))
    every = [d for d in I.calendar(stored[-1]) if d >= stored[0]]
    if not (changed := [d for d in changed if d in every]):
        return status(every, failed or {})
    k = max(every.index(min(changed)) - HELD, 0)  # what was open then is priced again: its last closes may not have been final
    odd, holes = [], {}
    for i in range(k, len(every), AT_ONCE):
        write = every[i : i + AT_ONCE]
        # what those before hold still counts on the first days; what the last ones hold is seen to its end if that is there
        days = every[max(i - 2 * HELD, 0) : i + AT_ONCE + HELD]
        t, d, gone, said = price(days)
        holes |= {q: why for q, why in gone.items() if q[0] in write}
        t, d = t.filter(c("session").is_in(write)), d.filter(c("date").is_in(write))
        odd += said
        # an alpha that could not be calculated has a row only for what it still held
        none = [(q, a) for q in write for a in (lacks(q) if done(q) else P.alone.NAMES)] + [q for q in gone if q[0] in write]
        none = pl.DataFrame(none, schema={"date": pl.Date, "trade": pl.String}, orient="row")
        d = d.join(none, on=["date", "trade"], how="anti").vstack(d.join(none, on=["date", "trade"], how="semi").filter(c("gross") != 0))
        old = _old("trades", P.TRADES).filter(~c("session").is_in(write)), _old("daily", P.DAILY).filter(~c("date").is_in(write))
        I._write(pl.concat([old[0], t]).sort("session", "trade", "t", "security_id", "side"), HERE / "trades.parquet")
        I._write(pl.concat([old[1], d]).sort("date", "trade"), HERE / "daily.parquet")
    for text in dict.fromkeys(odd):
        log.warning("%s", text)
    for q in {q for q, _ in holes} | set(every[k:]):
        said = {a: why for (d, a), why in holes.items() if d == q}
        if done(q) and (said or _holes(q).exists()):
            _swap(json.dumps(said), _holes(q))
    status(every, failed or {})


def status(every: Sequence[date], failed: Mapping[date, str]) -> None:
    """``failed``, by session: why the last run could not calculate it (one that was calculated before keeps what it had)."""
    def incomplete(d: date) -> dict[str, str]:
        f = _holes(d)
        return (json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}) | lacks(d)

    have = [d for d in every if done(d)]
    one = {str(d): {"made_at": pl.read_parquet_metadata(_file("decisions", d))["made_at"], "incomplete": incomplete(d)} for d in have}
    x = {"written": datetime.now(NY).isoformat(timespec="seconds"), "first": str(every[0]), "last": str(every[-1]),
         "missing": [str(d) for d in every if d not in have], "sessions": one,
         "failed": {str(d): why for d, why in failed.items()}}  # fmt: skip
    _swap(json.dumps(x, indent=1, ensure_ascii=False), HERE / "status.json")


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
    from .sessions import close

    end = close(day)
    return end is not None and (datetime.now(NY) - end).total_seconds() > 15 * 60


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--session", type=date.fromisoformat)
    p.add_argument("--since", type=date.fromisoformat)
    p.add_argument("--until", type=date.fromisoformat)
    p.add_argument("--no-insiders", action="store_true", help="do not read the Forms 4 that the live program has not read")
    p.add_argument("--again", action="store_true", help="make our own tables of the morning anew")
    a = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", stream=sys.stdout)
    for name in ("httpx", "botocore", "boto3", "urllib3"):
        logging.getLogger(name).setLevel(logging.WARNING)
    t0, today = time.monotonic(), datetime.now(NY).date()
    days = [d for d in I.calendar(today) if d >= FIRST and over(d)]
    if a.session:
        days = [d for d in days if d == a.session]
    elif a.since:
        days = [d for d in days if a.since <= d <= (a.until or today)]
    else:
        have = [d for d in days if done(d)]
        days = [d for d in days if have and (d >= have[-1] or d > have[0] and not done(d))] or days[-1:]
    if not days:
        print("no such session is over")
        return 2
    failed, good = {}, []
    with alone(), I.polite():
        for d in days:
            try:
                decide(d, not a.no_insiders, a.again)
                good.append(d)
            except Exception as e:  # noqa: BLE001 - the other sessions are calculated all the same; this one stays missing, or as it was
                log.exception("%s", d)
                failed[d] = f"{type(e).__name__}: {e}"
        if any((WORK / "decisions").glob("*.parquet")):
            update(good, failed)
    log.info("%d sessions in %.0f s; %d requests to Massive, %d to the SEC", len(good), time.monotonic() - t0, I.COUNT.massive, I.COUNT.sec)
    for d, why in failed.items():
        print(f"{d} is not calculated: {why}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
