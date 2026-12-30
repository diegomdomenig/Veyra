"""What ``flow.py`` reads, for one session: ``python -m veyra_live.build_flow [--session 2027-01-04]``.

Run it early in the morning of the session, after its norms: Massive's file with all trades of the day before comes between
midnight and 05:30 New York time. The program waits for it, until ``--until``.

- ``share`` (ST-02): retail buys and sells over all signed volume of the 20 sessions before (``f77.retail_share``), for the names
  whose retail trades can be recognised (``r3_retail.flags``, by up to 750 sessions of the name). Both are counted by research's own
  functions out of the single trades. Research's tables are read as far as they reach; each day after them is fetched
  once, reduced while it streams, and kept as a small table of sums. **Every day since research's last must be there**, else
  there is no table: a day left out would look like a day without private investors.
- ``listed`` (LD-12, ST-02): the threshold list of the day before, by ``finra.threshold``. Only Nasdaq's, as in research since
  2015: the lists of the New York exchanges cannot be had from here.

An offline tool: it imports ``veyra``, and writes nothing into research's folders. The exit code is 1 if a part failed.
"""

from __future__ import annotations

import argparse
import ctypes
import json
import logging
import sys
import time
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from pathlib import Path

import polars as pl

from veyra.finra import map_security, threshold
from veyra.intraday import flat
from veyra.intraday import trade_buckets as TB
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF
from veyra.intraday.minute import ETF_TICKERS
from veyra.qa import nyse_calendar as cal
from veyra.research.intraday import r3_retail

from . import flow, supervise
from . import norms as N
from .build_links import tickers
from .settings import NY, research_keys

log = logging.getLogger(__name__)

WINDOW = 20  # sessions of the share
SINCE = date(2008, 1, 1)  # ``r3_retail`` counts a name's sessions, not days: one that was seldom in the universe goes far back
LAST_BUCKET = 77  # of the regular session; 16:00 is a bucket of its own
VOLUMES = ["buy_vol", "sell_vol", "retail_buy_vol", "retail_sell_vol"]
KEY = ["security_id", "session_date"]
SCHEMA = {"security_id": pl.String, "session_date": pl.Date, "n_trades": pl.Float64, "retail": pl.Float64,
          **dict.fromkeys(VOLUMES, pl.Float64)}  # fmt: skip
WHOLE = 0.9  # of the session's names must have traded in a day's file, else it is not whole
FREE, NEEDS = 3.0, 3.0  # GB of memory: that stay free, and that one file takes at most
AGAIN = 300  # seconds between two looks for a file that is not there yet
UNTIL = clock(8)
AGENT = "Mozilla/5.0 (compatible; daily list reader)"


class NotThere(RuntimeError):
    """The day's file has not been published yet."""


def _sums(trades: pl.DataFrame, s: TF.Session, primary=None) -> pl.DataFrame:
    """A day's trades of some names -> their row: research's daily counts, and its sums over the buckets of the session."""
    count = TF.session_features(trades, s, primary).select(
        *KEY, pl.col("n_trades").cast(pl.Float64), retail=(pl.col("retail_buy_trades") + pl.col("retail_sell_trades")).cast(pl.Float64))  # fmt: skip
    volume = TB.bucket_features(trades, s, primary).filter(pl.col("bucket").is_between(0, LAST_BUCKET))
    volume = volume.group_by(KEY).agg(pl.col(VOLUMES).cast(pl.Float64).sum())
    return count.join(volume, on=KEY, how="left").with_columns(pl.col(VOLUMES).fill_null(0.0)).select(list(SCHEMA))


PRODUCT = T.Product("sums", "1", flow.FOLDER / "days", _sums, SCHEMA, lambda x, _: x)


# --------------------------------------------------------------------------- the days


def _parts(root: Path, first: date, last: date) -> pl.LazyFrame:
    """Research's monthly tables, those from 2022 on too."""
    months = pl.date_range(first.replace(day=1), last, "1mo", eager=True)
    files = [f for m in months if (f := N._shared(T.month_path(m.year, m.month, root))).exists()]
    return pl.scan_parquet(files).filter(pl.col("session_date").is_between(first, last))


def counts(first: date, last: date, ids: pl.Series) -> pl.DataFrame:
    """Trades and retail trades of the names ``ids`` by session, as ``r3_retail.build`` takes them."""
    n = [pl.col(c).fill_null(0).cast(pl.Float64) for c in ("n_trades", "retail_buy_trades", "retail_sell_trades")]
    x = _parts(T.OUT_DIR, first, last).filter(pl.col("security_id").is_in(ids.implode())).select(*KEY, n[0], retail=n[1] + n[2])
    return x.collect().unique(KEY, keep="first")


def volumes(first: date, last: date) -> pl.DataFrame:
    """The volumes by name and session."""
    x = _parts(TB.OUT_DIR, first, last).filter(pl.col("bucket").is_between(0, LAST_BUCKET))
    return x.group_by(KEY).agg(pl.col(VOLUMES).cast(pl.Float64).sum()).collect()


def reach(session: date) -> date:
    """The last session that is in both of research's tables."""
    first = session - timedelta(days=370)
    return min(_parts(root, first, session).select(pl.col("session_date").max()).collect().item() for root in (T.OUT_DIR, TB.OUT_DIR))


def day(d: date, names: pl.DataFrame, scope: pl.DataFrame, s3, rules) -> pl.DataFrame:
    """The sums of session ``d``: our file, else out of Massive's, of the tickers in ``scope``. ``names``: of the norms, to see
    whether the file is whole."""
    file = flow.FOLDER / "days" / f"{d}.parquet"
    if file.exists():
        return pl.read_parquet(file)
    if (free := memory()) < FREE + NEEDS:
        raise MemoryError(f"only {free:.1f} GB are free")
    t = scope.filter(pl.col("start_date") <= d, pl.col("end_date") >= d)
    t = t.select("ticker", "security_id").unique("ticker", keep="last", maintain_order=True)
    x = T.process_day(s3, d, t, rules, product=PRODUCT)
    if x.frame is None:
        raise NotThere(f"the trades of {d} are not there yet")
    there = names["security_id"].is_in(x.frame["security_id"].implode()).mean()
    if there < WHOLE:
        raise ValueError(f"only {there:.0%} of the names are in the trades of {d}")
    log.info("%s: %.1f GB in %.0f s, %d names", d, x.gz_bytes / 1e9, x.seconds, x.frame.height)
    N._write(x.frame, file, {"read_at": datetime.now(UTC).isoformat()})
    return x.frame


def memory() -> float:
    """Free memory in GB."""
    if sys.platform != "win32":
        return float("inf")

    class Status(ctypes.Structure):
        _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [  # noqa: RUF012
            (k, ctypes.c_ulonglong) for k in ("total", "free", "a", "b", "c", "d", "e")]  # fmt: skip

    s = Status()
    s.length = ctypes.sizeof(s)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s))
    return s.free / 2**30


# --------------------------------------------------------------------------- the parts


def shares(session: date, before: list[date], count: pl.DataFrame, volume: pl.DataFrame) -> pl.DataFrame:
    """``security_id`` and ``share`` of the names whose marks can be trusted on ``session``. ``before``: the ``WINDOW`` sessions
    before it; ``count`` and ``volume``: the days before, by name. A name that has not been among the trades for a week
    has an old history, which says nothing of now."""
    now = count.filter(pl.col("session_date").is_in(before[-5:])).select("security_id").unique()
    now = now.with_columns(session_date=pl.lit(session), n_trades=pl.lit(0.0), retail=pl.lit(0.0))
    past = count.filter(pl.col("session_date") < session).select(now.columns)
    good = r3_retail.flags(pl.concat([past, now])).filter(pl.col("session_date") == session, "ok")
    x = volume.filter(pl.col("session_date").is_in(before)).group_by("security_id").agg(pl.col(VOLUMES).sum())
    x = x.with_columns(share=(pl.col("retail_buy_vol") + pl.col("retail_sell_vol")) / (pl.col("buy_vol") + pl.col("sell_vol")))
    return x.filter(pl.col("share").is_finite()).join(good, on="security_id", how="semi").select("security_id", "share").sort("security_id")


def share(session: date, names: pl.DataFrame, days: list[date]) -> str:
    known, before, ids = reach(session), days[-WINDOW:], names["security_id"]
    new, own = [d for d in days if d > known], pl.DataFrame(schema=SCHEMA)
    if new:
        # who is not in the universe today may be tomorrow, and wants the days between: whom research has ever counted
        who = pl.concat([_parts(T.OUT_DIR, SINCE, known).select("security_id").unique().collect()["security_id"], ids]).unique()
        s3, rules = flat.s3_client(1), TF.condition_rules(T.load_conditions())
        scope = tickers(names).filter(pl.col("security_id").is_in(who.implode()), ~pl.col("ticker").is_in(ETF_TICKERS))
        own = pl.concat([own, *(day(d, names, scope, s3, rules) for d in new)])
    count = pl.concat([counts(SINCE, known, ids), own.select(*KEY, "n_trades", "retail")])
    volume = pl.concat([volumes(before[0], known), own.select(*KEY, *VOLUMES)])
    x = shares(session, before, count, volume).filter(pl.col("security_id").is_in(ids.implode()))
    if x.height < names.height / 2:
        raise ValueError(f"the marks of only {x.height} of {names.height} names can be trusted")
    N._write(x, flow.path("share", session), {"session": str(session)})
    return f"{x.height} of {names.height} names; research's days to {known}, {len(new)} of our own"


def listed(session: date, names: pl.DataFrame, days: list[date], transport=None) -> str:
    threshold.USER_AGENT, d = AGENT, days[-1]
    web = threshold.Polite(1.0, transport)
    try:
        body = threshold.fetch(web, "nasdaq", d)
    finally:
        web.close()
    if body is None:
        raise NotThere(f"Nasdaq has no threshold list of {d}")
    x = threshold.parse(body, "nasdaq", d)
    if x.is_empty():
        raise ValueError(f"the threshold list of {d} is empty")
    ids = map_security(x, "date", ticker_map=tickers(names))["security_id"].drop_nulls().unique().sort().to_list()
    file = flow.path("listed", session)
    file.parent.mkdir(parents=True, exist_ok=True)
    tmp = file.with_suffix(".tmp")
    tmp.write_text(json.dumps({"session": str(session), "of": str(d), "listed": ids}), encoding="utf-8")
    N.px.swap(tmp, file)
    return f"{x.height} securities, {len(set(ids) & set(names['security_id']))} of them ours"


def sessions(session: date) -> list[date]:
    """Those of the year before ``session``, without the closures that nobody could plan for, which the norms know."""
    shut = {date.fromisoformat(d) for d in N.notes(session).get("closed_unplanned", ())}
    x = (session - timedelta(days=k) for k in range(370, 0, -1))
    return [d for d in x if cal.is_session(d) and d not in shut]


def build(session: date, until: datetime) -> tuple[dict[str, str], bool]:
    """What was made, and whether all is there. A file that is not published yet is waited for, and keeps no other part waiting:
    the days of ``share`` take long, and Nasdaq's list may come late."""
    x = pl.read_parquet(N.norms_path(session), columns=["security_id", "ticker", "rank"])
    names, days, said, good = x.filter(pl.col("rank") >= 0), sessions(session), {}, True
    parts: dict[str, Callable] = {"listed": listed, "share": share}
    while parts:
        for name, make in list(parts.items()):
            try:
                said[name] = make(session, names, days)
            except NotThere as e:
                if datetime.now(NY) < until:
                    log.warning("%s; again in %d minutes", e, AGAIN // 60)
                    continue
                said[name], good = f"FAILED: {e}", False
            except Exception as e:  # noqa: BLE001 - the other part is made all the same
                log.exception(name)
                said[name], good = f"FAILED: {type(e).__name__}: {e}", False
            del parts[name]
        if parts:
            time.sleep(AGAIN)
    return said, good


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    research_keys()
    log.setLevel(logging.INFO)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", type=date.fromisoformat, help="default: the next session")
    ap.add_argument("--until", type=clock.fromisoformat, default=UNTIL, help="New York time to wait for the files until")
    args = ap.parse_args()
    session = args.session or N.next_session()
    if session < datetime.now(NY).date():
        raise SystemExit("past sessions are not built: the rules must not run on them")
    supervise.alone(supervise.FLOW)
    said, good = build(session, datetime.combine(session, args.until, tzinfo=NY))
    print(json.dumps({"session": str(session), **said}, indent=1))
    raise SystemExit(0 if good else 1)


if __name__ == "__main__":
    main()
