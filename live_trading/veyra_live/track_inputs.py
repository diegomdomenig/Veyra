"""Everything that was known of a session that is over, for ``track.py``: put together afresh, never from what the running program saw.

===============  =====================================================================================================================
norms, links,    The live program's own of that morning if they are there and whole, else made here (``track_build.py``)
tables
minutes          Of every member and fund, from 04:00 on: one request a name in the evening (Massive's own file of the day comes the
                 next morning and is one request; then it is taken, and has the hours after the close too)
auctions         From the tape, for the names that need one
articles         Massive's list of the three sessions before, and the earnings calendar of twelve days
8-Ks, Forms 4,   EDGAR: the day's index if it is there, else its lists of latest filings. Each filing is read once; what the live program
reports          has read is taken from it
===============  =====================================================================================================================

All of it is kept below ``data/live/tracked/work``, so a second run asks only for what may have changed. Nothing is written to a folder of the
live program. No text of an article or a filing is kept, but the headlines are (``track_calls.py``).
"""

from __future__ import annotations

import contextlib
import gzip
import io
import json
import logging
import math
import re
import sqlite3
import subprocess
import sys
import threading
import time
from collections.abc import Callable, Collection, Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from pathlib import Path
from unittest import mock

import httpx
import polars as pl

from . import decide_market as DM
from . import (
    early,
    edgar,
    facts,
    facts_pinned,
    facts_store,
    facts_tables,
    flow,
    freeze,
    links,
    news,
    sessions,
)
from . import norms as N
from . import prices as px
from .decide_peers import LARGE, Evening
from .edgar import SEC
from .engine import window
from .links import Links
from .model import Decision, InsiderBuy, NewsEvent, Norm
from .news import Filing
from .settings import LIVE, NY, research_keys
from .track_build import AT_ONCE, WORK, borrow
from .track_price import BARS, SPECS
from .track_rules import Facts, near

log = logging.getLogger(__name__)

c = pl.col
SEC_RATE = 2.0  # requests a second
HERE = Path(__file__).resolve().parents[1]
PARTS = {"links": "links/{}.parquet", "brokers": "facts/brokers/{}.parquet", "paid": "facts/paid/{}.parquet", "pins": "pinned/{}.parquet",
         "share": "flow/share/{}.parquet", "listed": "flow/listed/{}.json"}  # fmt: skip
BUILD = 30 * 60  # seconds for the builders of one session, at most
FORMS = {"8-K": ("8-K", "8-K/A"), "10-Q": ("10-Q",), "10-K": ("10-K",)}
INSIDERS = {"4": ("4",)}
FOR = {"8-K": tuple(a for a in ("LL25", "LL21", "L-04", "EV39", "UD-03", "SH-02", "LD-12", "LW-01")), "10-Q": ("FI-13",), "10-K": ("FI-13",),
       "4": ("EV110", "EV110 3d", "EV111")}  # fmt: skip
OPENS = {"security_id": pl.String, "open": pl.Float64, "open_t": pl.Int32, "open_vol": pl.Float64}
CLOSES = {"security_id": pl.String, "close_vol": pl.Float64}
FROM, TO = clock(4), clock(20)  # of the bars
EARLIEST = -330  # 04:00 in minutes after 09:30: Massive's file has trades of the night before it, which research and the program leave out
CALLS = timedelta(days=62)  # of releases that LW-01 needs; those that FI-13 asks for beyond it are of the quarter before
WHOLE = date(2026, 11, 20)  # sessions before it are there for the insiders' alphas only, of which research has nothing after September 2026
OLDER = f"before {WHOLE} only the insiders' alphas are calculated: the backtest has the others"
REFUSED = 0.02  # of the names may be without minutes: each costs only decisions on itself


class NotReady(RuntimeError):
    """Something without which nothing can be said of the session is not there."""


class Count:
    """Requests of this run."""

    def __init__(self) -> None:
        self.massive, self.sec = 0, 0
        self._lock = threading.Lock()

    def add(self, what: str, n: int = 1) -> None:
        with self._lock:
            setattr(self, what, getattr(self, what) + n)


COUNT = Count()


@contextlib.contextmanager
def polite() -> Iterator[None]:
    """Few requests at a time, counted; more patience than the program has that trades."""
    get, ask = px.get, edgar.Sec._ask

    def massive(path: str, params: dict | None = None, tries: int = 1, longest: float = 30.0) -> dict:
        COUNT.add("massive")
        return get(path, params, max(tries, 4), max(longest, 30.0))

    def sec(self, *a) -> edgar.Answer:
        COUNT.add("sec")
        return ask(self, *a)

    research_keys()
    shared = edgar.Sec(rps=SEC_RATE)
    with (mock.patch.object(px, "get", massive), mock.patch.object(px, "WORKERS", AT_ONCE), mock.patch.object(edgar.Sec, "_ask", sec),
          mock.patch.object(edgar, "_shared", [shared])):  # fmt: skip
        yield


def calendar(day: date, back: int = 400) -> list[date]:
    """The sessions up to ``day``."""
    from veyra.qa import nyse_calendar as cal

    return [d for k in range(back, -1, -1) if cal.is_session(d := day - timedelta(days=k))]


def due(day: date) -> datetime:
    """From then on all that Massive has of ``day`` is final."""
    return datetime.combine(day + timedelta(days=1), N.FINAL, tzinfo=NY)


def settled(path: Path, day: date) -> bool:
    """The file was written when that was so."""
    return path.exists() and datetime.fromtimestamp(path.stat().st_mtime, NY) >= due(day)


def _write(x: pl.DataFrame, path: Path, **meta: str) -> None:
    N._write(x, path, meta or None)


# --------------------------------------------------------------------------- norms, links, tables


def _good_norms(day: date) -> bool:
    """The live program's norms can be used: made on the morning of the session itself, with every field."""
    path = LIVE / "norms" / f"{day}.parquet"
    with mock.patch.object(N, "NORMS", LIVE / "norms"):
        return path.exists() and N.fresh(day) and set(N.FIELDS) <= set(pl.read_parquet_schema(path))


def _run(env: dict[str, str], *args: str) -> dict[str, dict]:
    env = env | {"VEYRA_SEC_RPS": str(SEC_RATE), "POLARS_MAX_THREADS": "4", "PYTHONUTF8": "1"}
    p = subprocess.run([sys.executable, "-m", "veyra_live.track_build", *args], cwd=HERE, env=env, capture_output=True, text=True,
                       encoding="utf8", errors="replace", timeout=BUILD)  # fmt: skip
    try:
        out = json.loads(p.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        raise NotReady(f"the builder of {args[0]} broke: {(p.stderr.strip().splitlines() or ['?'])[-1][:300]}") from None
    for what, n in out.pop("requests", {}).items():
        COUNT.add(what, n)
    for part, x in out.items():
        log.info("%s of %s: %s", part, args[1], x["said"])
    return out


def ready(day: date, again: bool = False) -> tuple[dict[str, Path], dict[str, str]]:
    """The folder (live's or ours) that has the norms and each table of ``day``, and why one is nowhere. ``again``: ours are
    made anew."""
    at, why = {}, {}
    folder = {k: LIVE for k, f in PARTS.items() if (LIVE / f.format(day)).exists()}
    ours = lambda f: not again and (WORK / f.format(day)).exists()  # noqa: E731
    at["norms"] = LIVE if _good_norms(day) else WORK
    lack = [k for k, f in PARTS.items() if k not in folder and not ours(f)] if day >= WHOLE else []
    if (at["norms"] == WORK and not ours("norms/{}.parquet")) or lack:
        borrow()
        # the tables are made out of what the build of the norms leaves, so it comes first
        if not (x := _run(freeze.env(freeze.current()), "norms", str(day))["norms"])["ok"]:
            raise NotReady(f"no norms: {x['said']}")
        for k, x in _run(freeze.extras_env(), "tables", str(day), *lack).items() if lack else ():
            if not x["ok"]:
                why[k] = x["said"]
    return at | {k: folder.get(k, WORK) for k in PARTS}, why


# --------------------------------------------------------------------------- prices


def _ms(day: date, t: clock) -> int:
    return px._ms(day, t)


def _file_of(day: date) -> bytes | None:
    """Massive's file of all minutes of the day; None if it is not there, or does not come."""
    import boto3
    from botocore.config import Config
    from botocore.exceptions import BotoCoreError, ClientError
    from urllib3.exceptions import HTTPError

    from veyra import config
    from veyra.intraday import flat

    kid, secret = config.flatfiles_credentials()
    s3 = boto3.client("s3", endpoint_url=config.FLATFILES_ENDPOINT, aws_access_key_id=kid, aws_secret_access_key=secret,
                      config=Config(signature_version="s3v4", connect_timeout=15, read_timeout=30, retries={"max_attempts": 2, "mode": "standard"}))  # fmt: skip
    for _ in range(3):  # once it stood still in the middle
        try:
            return s3.get_object(Bucket=config.FLATFILES_BUCKET, Key=flat.day_key(day))["Body"].read()
        except ClientError as e:
            if e.response.get("Error", {}).get("Code") in ("NoSuchKey", "404", "403", "AccessDenied"):
                return None
            log.warning("file of %s: %s", day, e)
        except (BotoCoreError, HTTPError) as e:
            log.warning("file of %s: %s", day, type(e).__name__)
    return None


def _from_file(day: date, ticker: dict[str, str]) -> pl.DataFrame | None:
    """The minutes out of Massive's file of the day; None if it can't be had yet."""
    from veyra.intraday import flat

    if (raw := _file_of(day)) is None:
        return None
    COUNT.add("massive")
    x = pl.read_csv(io.BytesIO(raw), schema_overrides=flat.CSV_SCHEMA, columns=["ticker", "volume", "close", "high", "low", "window_start"])
    who = pl.DataFrame({"ticker": list(ticker.values()), "security_id": list(ticker)})
    m = (c("window_start") // 10**6 - _ms(day, clock(9, 30))) // 60_000
    return x.join(who, on="ticker").with_columns(m=m.cast(pl.Int32), date=pl.lit(day)).select(c(k).cast(t) for k, t in BARS.items())


def _by_name(day: date, ticker: dict[str, str]) -> tuple[pl.DataFrame, set[str]]:
    """The same with a request for each name, and those that failed."""
    a, b, bell = _ms(day, FROM), _ms(day, TO), _ms(day, clock(9, 30))

    def one(i: str) -> list[tuple]:
        d = px.get(f"/v2/aggs/ticker/{ticker[i]}/range/1/minute/{a}/{b - 1}", {"adjusted": "false", "sort": "asc", "limit": 50_000})
        return [(i, day, (r["t"] - bell) // 60_000, r["h"], r["l"], r["c"], r["v"]) for r in d.get("results") or [] if a <= r["t"] < b]

    got = px._each(one, ticker)
    return pl.DataFrame([r for x in got.values() for r in x], schema=BARS, orient="row"), set(ticker) - got.keys()


def minutes(day: date, names: Iterable[Norm]) -> tuple[pl.DataFrame, set[str]]:
    """The minutes of ``names`` (``BARS``, also before the open and after the close), and the names whose minutes could not be read."""
    path = WORK / "bars" / f"{day}.parquet"
    ticker = {n.security_id: n.ticker for n in names if n.ticker}
    meta = pl.read_parquet_metadata(path) if path.exists() else {}
    if meta.get("source") != "file" and (x := _from_file(day, ticker)) is not None:
        _write(x.sort("security_id", "m"), path, source="file", names=json.dumps(sorted(ticker)))
        meta = pl.read_parquet_metadata(path)
    have = set(json.loads(meta["names"])) if meta else set()
    # another list of names than the last time
    if meta.get("source") == "file" and not set(ticker) <= have and (x := _from_file(day, ticker)) is not None:
        _write(x.sort("security_id", "m"), path, source="file", names=json.dumps(sorted(ticker)))
        have = set(ticker)
    lost: set[str] = set()
    if lack := {i: t for i, t in ticker.items() if i not in have}:
        # asked while the day goes on, the last hours are missing: they count for the next session only, which asks for them
        x, lost = _by_name(day, lack)
        x = pl.concat([pl.read_parquet(path), x]) if have else x
        _write(x.sort("security_id", "m"), path, source="names", names=json.dumps(sorted(have | (set(lack) - lost))), at=datetime.now(UTC).isoformat())
    return pl.read_parquet(path).filter(c("security_id").is_in(list(ticker))), lost


def _kept(kind: str, day: date, schema: dict, ticker: dict[str, str], one: Callable[[str], tuple]) -> pl.DataFrame:
    """A row for each name of ``ticker``, out of our file or asked for. That there was no auction is believed only if it was asked for
    when the day was final: in the evening it may not be on the tape yet."""
    path = WORK / kind / f"{day}.parquet"
    whole = pl.all_horizontal(c(k).is_not_null() & c(k).is_not_nan() for k, t in schema.items() if t == pl.Float64)
    have = pl.read_parquet(path) if path.exists() else pl.DataFrame(schema=schema)
    have = have if settled(path, day) else have.filter(whole)
    if todo := sorted(set(ticker) - set(have["security_id"])):
        got = px._each(lambda i: (i, *one(ticker[i])), todo)
        have = pl.concat([have, pl.DataFrame(list(got.values()), schema=schema, orient="row")])
        _write(have, path)
    return have.filter(c("security_id").is_in(list(ticker)))


def openings(day: date, ticker: dict[str, str]) -> pl.DataFrame:
    """How the names (security -> ticker) opened: price, minute from which it was known, shares in the auction. NaN: not at all."""

    def one(t: str) -> tuple[float, int, float]:
        o = early._opening(t, day, _exchange(t, day))
        return o.price, o.t, o.shares if o.auction else math.nan  # without an auction it is the first trade, which research's engine does not take

    return _kept("opens", day, OPENS, ticker, one)


def closings(day: date, ticker: dict[str, str]) -> pl.DataFrame:
    """The shares in the closing auctions."""
    return _kept("closes", day, CLOSES, ticker, lambda t: (N._closing(t, day, _exchange(t, day), day in sessions.EARLY),))


def _exchange(ticker: str, day: date) -> int:
    """The exchange that listed the name on that day. It may have moved since, or be gone."""
    d = px.get(f"/v3/reference/tickers/{ticker}", {"date": str(day)}).get("results")
    if not (v := px.venue(d.get("primary_exchange")) if d else 0):
        raise LookupError(f"no exchange lists {ticker}")
    return v


def daily(day: date) -> dict[str, float]:
    """The official closes by ticker. Massive marks them final the next morning; then they are asked for once more."""
    with mock.patch.object(N, "MARKET", WORK / "market"):
        x = N._day_bars(day, {})
    return dict(x.select("ticker", "close").iter_rows())


def evening(day: date, names: Iterable[Norm]) -> dict[str, Evening]:
    """How the largest names traded after the close of ``day``, for LL21: as ``evening.py`` has it, by symbol."""
    big = [n for n in names if n.member and 0 <= n.rank < LARGE]
    path, got = WORK / "bars" / f"{day}.parquet", {}
    if path.exists() and pl.read_parquet_metadata(path).get("source") == "file":
        x = pl.read_parquet(path).filter(c("m").is_between(390, 629)).sort("m").group_by("security_id").agg(c("close").last(), n=(c("m") // 5).n_unique())
        there = set(json.loads(pl.read_parquet_metadata(path)["names"]))
        had = {i: (p, k) for i, p, k in x.iter_rows()}
        got = {n.symbol: had.get(n.security_id, (math.nan, 0)) for n in big if n.security_id in there}
    if lack := {n.ticker: n for n in big if n.symbol not in got}:
        from . import evening as E

        try:
            kept = json.loads((LIVE / "evening" / f"{day}.json").read_text(encoding="utf8"))
        except (OSError, ValueError):
            kept = {}
        more = {t: kept[t] for t in lack if t in kept} | px._each(lambda t: E.read(t, day), [t for t in lack if t not in kept])
        got |= {lack[t].symbol: v for t, v in more.items()}
    return {n.symbol: Evening(float(got[n.symbol][0]), n.ref * _split(n), int(got[n.symbol][1])) for n in big if n.symbol in got}


_SPLITS: dict[str, float] = {}  # by security, those of the session at hand: ``Norm`` has only the price after it


def _split(n: Norm) -> float:
    return _SPLITS.get(n.security_id, 1.0)


# --------------------------------------------------------------------------- filings


class Filed:
    """Filings of the members by EDGAR's day, each read once. A day whose index was read is closed, for the companies it was read for."""

    TABLES = ("CREATE TABLE IF NOT EXISTS filings (accn TEXT, cik TEXT, form TEXT, at TEXT, items TEXT, buy TEXT, PRIMARY KEY (accn, cik))",
              "CREATE TABLE IF NOT EXISTS indexes (day TEXT, form TEXT, ciks TEXT, PRIMARY KEY (day, form))")  # fmt: skip

    def __init__(self, folder: Path | None = None) -> None:
        folder = folder or WORK
        folder.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(folder / "filings.sqlite")
        for t in self.TABLES:
            self._db.execute(t)
        self._reached: datetime | None = None  # by the list of 8-Ks

    def close(self) -> None:
        self._db.close()

    def borrow(self) -> None:
        """What the live program has read already."""
        rows = []
        for accn, cik, form, at, items in _live("news", "SELECT data FROM items WHERE source = 'filings'", _filing):
            rows.append((accn, cik, form, at, items, None))
        for r in _live("edgar", "SELECT accn, cik, '4', accepted, '', COALESCE(buy, '') FROM filings WHERE status IN ('buy', 'none')", tuple):
            rows.append((r[0], r[1].zfill(10), *r[2:]))
        for r in _live("facts", "SELECT accn, cik, form, at, '', NULL FROM filings WHERE form != '8-K'", tuple, "filings.sqlite"):
            rows.append(r)
        self._db.executemany("INSERT OR IGNORE INTO filings VALUES (?, ?, ?, ?, ?, ?)", rows)
        self._db.commit()

    def collect(self, since: datetime, until: datetime, ciks: Collection[str], forms: dict[str, tuple[str, ...]]) -> dict[str, str]:
        """Have every filing of ``ciks`` of these forms accepted in the span. By form, why some may be missing."""
        lacks: dict[str, str] = {}
        for form, kinds in forms.items():
            try:
                self._form(form, kinds, since, until, set(ciks))
            except (httpx.HTTPError, ValueError, NotReady) as e:
                lacks[form] = f"EDGAR's {form} filings are not complete ({edgar.why(e) if isinstance(e, httpx.HTTPError) else e})"
        return lacks

    def _form(self, form: str, kinds: tuple[str, ...], since: datetime, until: datetime, ciks: set[str]) -> None:
        sec, listed = edgar.shared(), {}
        first = None  # the first day whose index is not there
        for day in sorted(edgar.weekdays(since, until)):
            old = self._db.execute("SELECT ciks FROM indexes WHERE day = ? AND form = ?", (str(day), form)).fetchone()
            old = set(old[0].split()) if old else None
            if old is not None and ciks <= old:  # a new month has new members, whose filings were not looked for
                continue
            x = self._index(sec, day, kinds)
            if x is None:
                first = first or day
                continue
            self._read({(a.accn, a.cik.zfill(10)): (a.form, None, None) for a in x if a.cik.zfill(10) in ciks}, form)
            self._db.execute("INSERT OR REPLACE INTO indexes VALUES (?, ?, ?)", (str(day), form, " ".join(sorted(ciks | (old or set())))))
            self._db.commit()
        if first:
            # what is accepted after 17:30 has the date of the next day, and the days before have been read from their indexes
            eve = next(d for k in range(1, 20) if not edgar.shut(d := first - timedelta(days=k)))
            back = max(since, datetime.combine(eve, clock(17, 15), tzinfo=NY))
            url = edgar.LIST if form == "4" else edgar.ALL.replace("type=", f"type={form}")
            start, oldest = 0, datetime.max.replace(tzinfo=UTC)
            while True:
                _, lines = edgar.page(sec, url, start, news.read_filings if form == "8-K" else edgar.read_list)
                times = [f.at if form == "8-K" else f.accepted for f in lines]
                for f, at in zip(lines, times, strict=True):
                    if f.form in kinds and f.cik.zfill(10) in ciks:
                        listed[f.accn, f.cik.zfill(10)] = f.form, at, ",".join(f.items) if form == "8-K" else None
                oldest = min([oldest, *times])
                if not lines and oldest >= back and not (form in ("10-Q", "10-K") and self._reached and self._reached <= back):
                    raise NotReady(f"the list of latest filings does not go back to {back:%Y-%m-%d %H:%M}")
                if not lines or max(times) < back:  # it ends sooner if there were no more: the list of 8-Ks says how far lists go back
                    self._reached = back if form == "8-K" else self._reached
                    break
                start += edgar.STEP
            self._read(listed, form)

    def _index(self, sec: edgar.Sec, day: date, kinds: tuple[str, ...]) -> list[edgar.Listed] | None:
        """The day's index; an empty list if EDGAR was closed; None if it is not there yet."""
        if edgar.shut(day):
            return []
        if datetime.now(NY) < edgar.due(day):
            return None
        try:
            return edgar.daily_index(sec, day, kinds)
        except edgar.Absent:
            text = _quarter(sec, day)  # on 29 December 2026 EDGAR was open and made no index of the day
            rows = [q for q in (x.split("|") for x in text if x.count("|") == 4) if q[3] == str(day) and q[2] in kinds]
            newest = max(re.findall(r"\|(\d{4}-\d\d-\d\d)\|edgar/", "\n".join(text)), default="")
            if not rows and newest < str(day):
                return None
            return [edgar.Listed(re.search(r"(\d{10}-\d{2}-\d{6})", q[4])[1], q[0], q[2], datetime.max) for q in rows]

    def _read(self, lines: dict[tuple[str, str], tuple], form: str) -> None:
        """Note each line. What it does not say itself comes from the filing: a joint one is read once."""
        have = {(a, k) for a, k in self._db.execute("SELECT accn, cik FROM filings")}
        new = {k: v for k, v in lines.items() if k not in have}
        known = {a: v for a, *v in self._db.execute("SELECT accn, at, items, buy FROM filings")}
        need = sorted({(a, k) for (a, k), (_, at, _) in new.items() if a not in known and (at is None or form == "4")})
        need = list({a: (a, k) for a, k in need}.values())

        def ask(x: tuple[str, str]) -> tuple | Exception:
            try:
                return self._four(*x) if form == "4" else self._cover(*x)
            except (httpx.HTTPError, ValueError) as e:
                return e

        failed = 0
        for i in range(0, len(need), 40):
            with ThreadPoolExecutor(3) as pool:
                got = list(zip(need[i : i + 40], pool.map(ask, need[i : i + 40]), strict=True))
            rows = []
            for (accn, _), x in got:
                if isinstance(x, edgar.Absent):
                    continue
                if isinstance(x, Exception):
                    log.warning("filing %s: %s", accn, edgar.why(x))
                    failed += 1
                    continue
                known[accn] = x
                rows += [(accn, k, new[a, k][0], *x) for a, k in new if a == accn]
            self._db.executemany("INSERT OR IGNORE INTO filings VALUES (?, ?, ?, ?, ?, ?)", rows)
            self._db.commit()
        rest = [(a, k, f, *(known.get(a) or (at.isoformat(), items, None))) for (a, k), (f, at, items) in new.items() if a in known or (at and form != "4")]
        self._db.executemany("INSERT OR IGNORE INTO filings VALUES (?, ?, ?, ?, ?, ?)", rest)
        self._db.commit()
        if failed:
            raise NotReady(f"{failed} filings could not be read")

    @staticmethod
    def _cover(accn: str, cik: str) -> tuple:
        url = f"{SEC}/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/{accn}-index.htm"
        at, items = edgar.shared().get(url, lambda a: news.read_cover(a.text), edgar.INDEX_LONGEST)
        return at.isoformat(), ",".join(items), None

    @staticmethod
    def _four(accn: str, cik: str) -> tuple:
        a = edgar.shared().get(f"{SEC}/Archives/edgar/data/{int(cik)}/{accn}.txt", longest=edgar.INDEX_LONGEST)
        if b"</SEC-DOCUMENT>" not in a.body[-200:]:
            raise ValueError("cut short")
        buy, _ = edgar.parse(a.body, accn)
        at = edgar.header_time(a.body)
        return at and at.isoformat(), "", json.dumps(asdict(buy), default=lambda d: d.isoformat()) if buy else ""

    def of(self, forms: Collection[str], since: datetime, until: datetime) -> list[Filing]:
        x = self._db.execute(f"SELECT accn, cik, form, at, items FROM filings WHERE form IN ({','.join('?' * len(forms))})", tuple(forms))
        out = [Filing(a, k, f, datetime.fromisoformat(at), tuple(filter(None, (items or "").split(",")))) for a, k, f, at, items in x if at]
        return [f for f in out if since <= f.at <= until]

    def buys(self, since: datetime, until: datetime) -> list[InsiderBuy]:
        x = {a: edgar._load(b) for a, b in self._db.execute("SELECT accn, buy FROM filings WHERE form = '4' AND buy != ''")}
        return [b for b in x.values() if since <= b.accepted <= until]


_quarters: dict[str, list[str]] = {}


def _quarter(sec: edgar.Sec, day: date) -> list[str]:
    key = f"{day.year}/QTR{(day.month + 2) // 3}"
    if key not in _quarters:
        url = f"{SEC}/Archives/edgar/full-index/{key}/master.gz"
        _quarters[key] = sec.get(url, lambda a: gzip.decompress(a.body).decode("latin-1"), facts_pinned.QUARTER_LONGEST).splitlines()
    return _quarters[key]


def _live(part: str, query: str, make: Callable, file: str = "index.sqlite") -> list:
    """Rows of a database of the live program, which is only read."""
    path = LIVE / part / file
    if not path.exists():
        return []
    db = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True, timeout=30)
    try:
        return [make(r) for r in db.execute(query)]
    finally:
        db.close()


def _filing(r: tuple) -> tuple:
    f = news._load(Filing, r[0])
    return f.accn, f.cik, f.form, f.at.isoformat(), ",".join(f.items)


# --------------------------------------------------------------------------- the releases and reports


def papers(day: date, end: datetime, filed: Filed, by_cik: Collection[str]) -> tuple[list, list, str]:
    """The releases and reports of the weeks before ``end``, and why too many are not read ("" if not). As ``build_facts.papers`` in the
    evening, but as of the session."""
    folder = WORK / "facts"
    f = facts_store.FilingFacts(by_cik, folder=folder, at_once=3)
    try:
        for t in ("filings", "companies"):
            rows = _live("facts", f"SELECT * FROM {t}" + (" WHERE facts IS NOT NULL" if t == "filings" else ""), tuple, "filings.sqlite")
            if rows:
                f._db.executemany(f"INSERT OR REPLACE INTO {t} VALUES ({','.join('?' * len(rows[0]))})", rows)
        # reports whose figures the live program doesn't need are listed there all the same
        rows = _live("facts", "SELECT accn, cik, form, at FROM filings", tuple, "filings.sqlite")
        f._db.executemany("INSERT OR IGNORE INTO filings (accn, cik, form, at) VALUES (?, ?, ?, ?)", rows)
        f._db.commit()
        with mock.patch.object(facts_store, "now", lambda: end + timedelta(hours=1)):
            if why := _covered(f, day, end):
                return [], [], why
            f.note(filed.of(("8-K",), end - facts_store.RELEASES, end))
            f._add([(x.accn, x.cik, x.form, x.at) for x in filed.of(("10-Q", "10-K"), end - facts_store.REPORTS, end)])
            # those filed later wait for their own session
            late = {a for (a,) in f._db.execute("SELECT accn FROM filings WHERE at > ?", (facts_store._iso(end),))}
            todo = f._todo
            f._todo = lambda: [q for q in todo() if q[0] not in late]
            left = f.wanted()
            for _ in range(100):
                if not left:
                    break
                f.poll(30.0)  # each time it sees whether there are enough reports
                if (now := f.wanted()) >= left:
                    left = now
                    break
                left = now
        releases, reports = ([r for r in x if r.at <= end] for x in (f.releases(), f.reports()))
    finally:
        f.close()
    n, why = sum(r.c is not None for r in reports), ""
    if left > max(0.02 * len(releases), 5):
        why = f"{left} results releases and reports are not read"
    elif n < facts_store.FP.BEFORE:
        why = f"only {n} quarterly reports to compare with"
    return releases, reports, why


def _covered(f: facts_store.FilingFacts, day: date, end: datetime) -> str:
    """Have every release since ``CALLS`` listed. The live program has read each company's page, which tells the 80 days before; for a
    session further back they are read once more. Why not, if not."""
    f._db.execute("CREATE TABLE IF NOT EXISTS cover (since TEXT)")
    since = [datetime.fromisoformat(x) for (x,) in f._db.execute("SELECT since FROM cover")]
    (read,) = f._db.execute("SELECT max(read) FROM companies").fetchone()
    since += [datetime.fromisoformat(read) - facts_store.RELEASES] if read else []
    if since and min(since) <= end - CALLS:
        return ""
    f._db.execute("DELETE FROM companies")
    f._db.commit()
    if len(failed := f.catch_up(timedelta(0))) > 5:
        return f"the pages of {len(failed)} companies at the SEC could not be read"
    f._db.execute("INSERT INTO cover VALUES (?)", ((end - facts_store.RELEASES).isoformat(),))
    f._db.commit()
    return ""


# --------------------------------------------------------------------------- the news


def told(day: date, days: list[date], names: dict[str, Norm], by_cik: dict[str, list[Norm]], filings: list[Filing], paid: facts.Paid,
         ) -> list[NewsEvent]:  # fmt: skip
    """The events since the close three sessions before, results since twelve days before, as ``news.NewsFeed.events``."""
    since, back = window(days[-3]), window(days[-7])
    end = datetime.combine(day, clock(16, 5), tzinfo=NY)
    lo = since.astimezone(UTC) - news.QUIET
    raw = px.pages("/benzinga/v2/news", {"published.gte": f"{lo:%Y-%m-%dT%H:%M:%SZ}", "published.lte": f"{end.astimezone(UTC):%Y-%m-%dT%H:%M:%SZ}",
                                         "sort": "published.asc", "limit": 10_000})  # fmt: skip
    first = (since - news.BACK).date()
    cal = px.pages("/benzinga/v1/earnings", {"date.gte": str(first), "date.lte": str(day), "limit": 10_000})
    if len(raw) < 100 or not cal:
        raise NotReady(f"{len(raw)} articles and {len(cal)} results from Massive are too few")
    articles, releases = news.latest(_all(news.read_article, raw)), _all(news.read_release, cal)
    ticker = {n.ticker: n.security_id for n in names.values() if n.ticker}
    who = lambda t, _: ticker.get(t)  # noqa: E731
    ciks = {k: [n.security_id for n in x] for k, x in by_cik.items()}
    x = news.article_events(articles, who) + news.filing_events(filings, ciks, {n.cik for n in names.values() if n.cik})
    x += news.release_events(releases, filings, who, ciks)
    x += facts.dividend_events(articles, who, paid) + facts.coverage_events(articles, who)
    return [e for e in news.once((e for e in x if e.at <= end), days) if e.at >= (back if e.kind == "release" else since)]


def calls(day: date, table: pl.DataFrame, names: dict[str, Norm]) -> tuple[list[Decision], str]:
    """What NE65 trades, or why that is not known. Nothing that goes wrong here may cost the alphas of the strategy their day."""
    from . import track_calls

    try:
        days = calendar(day, (day - track_calls.beside.BEGIN).days + 30)  # all since then, and some before
        return track_calls.decisions(track_calls.calls(days, table), names), ""
    except (Exception, pl.exceptions.PanicException) as e:  # noqa: BLE001 - that one is no ``Exception``
        log.exception("NE65 of %s", day)
        return [], f"the brokers' calls could not be had ({e if isinstance(e, track_calls.NoNews) else type(e).__name__})"


def _all(read: Callable, raw: list[dict]) -> list:
    out, bad = [], 0
    for x in raw:
        try:
            out.append(read(x))
        except (AttributeError, KeyError, TypeError, ValueError):
            bad += 1
    if bad > 0.05 * len(raw):
        raise NotReady(f"{bad} of {len(raw)} records of Massive's are not understood")
    return out


# --------------------------------------------------------------------------- all of it


def gather(day: date, insiders: bool = True, again: bool = False) -> tuple[Facts, pl.DataFrame, pl.DataFrame]:
    """The facts of ``day``, its norms as a table, and the minutes. ``insiders``: ask for the Forms 4 too, hundreds of requests where
    the live program has not read them."""
    days, lacks, whole = calendar(day)[-40:], {}, day >= WHOLE
    t0 = time.monotonic()

    def step(what: str) -> None:
        nonlocal t0
        log.info("%s: %s in %.0f s", day, what, time.monotonic() - t0)
        t0 = time.monotonic()

    at, why = ready(day, again)
    with (mock.patch.object(N, "NORMS", at["norms"] / "norms")):
        names, by_cik = N.load(day), N.names_by_cik(day)
        table = pl.read_parquet(N.norms_path(day))
    _SPLITS.clear()
    _SPLITS.update(table.select("security_id", "split").filter(c("split") != 1).iter_rows())
    linked = None
    if "links" not in why and whole:
        try:
            linked = links.load(day, at["links"] / "links")
        except links.NoLinks as e:
            log.error("%s", e)
    with (mock.patch.object(facts_pinned, "HERE", at["pins"] / "pinned"), mock.patch.object(facts_tables, "FOLDER", WORK / "facts"),
          mock.patch.object(facts_tables, "path", lambda part, d: at.get(part, WORK) / "facts" / part / f"{d}.parquet"),
          mock.patch.object(flow, "path", lambda part, d: at[part] / PARTS[part].format(d))):  # fmt: skip
        logging.getLogger(facts_tables.__name__).setLevel(logging.ERROR)  # ``why`` says what is missing; ``papers`` always is, for it is read below
        tables, traded = facts_tables.load(day), flow.load(day)
    step("norms and tables")

    end = datetime.combine(day, clock(16), tzinfo=NY)
    filed = Filed()
    try:
        filed.borrow()
        ciks = set(by_cik)
        missing = filed.collect(window(days[-3]), end, ciks, FORMS) if whole else {}
        missing |= filed.collect(window(days[-2]), end, ciks, INSIDERS) if insiders else {"4": "the insiders' filings (Forms 4) of the day have not been read"}
        for form, text in missing.items():
            lacks |= dict.fromkeys(FOR[form], text)
        filings, buys = filed.of(("8-K", "8-K/A"), window(days[-3]).replace(hour=0, minute=0), end), filed.buys(window(days[-2]), end)
        step("filings")
        releases, reports, unread = papers(day, end, filed, ciks) if whole else ([], [], "")
        if unread:
            lacks |= {k: unread for k in ("LW-01", "FI-13") if k not in lacks}
        step("releases and reports")
    finally:
        filed.close()
    tables = facts_tables.Tables(tables.pins, tables.brokers, tables.paid, True, tables.remarks)
    events = told(day, days, names, by_cik, filings, facts.paid_by(tables.paid) if tables.paid else (lambda name, at: None)) if whole else []
    lacks |= {} if whole else dict.fromkeys(sorted(set(SPECS) - set(FOR["4"])), OLDER)
    called = []
    if whole:
        called, unread = calls(day, table, names)
        lacks |= {"NE65": unread} if unread else {}
    step("news")

    bars, lost = minutes(day, names.values())
    if len(lost) > REFUSED * len(names):
        raise NotReady(f"the minutes of {len(lost)} of {len(names)} names did not come")
    step("minutes")
    f = Facts(day, days, names, by_cik, buys, events, evening(days[-2], names.values()) if linked else {}, linked, tables, traded,
              releases, reports, last_before(bars, names, lost), DM.Seen(), lambda i: None, lambda ids: {}, lacks, called)  # fmt: skip
    look(f, bars, lost)
    step("the evening before and the openings")
    return f, table, bars


def last_before(bars: pl.DataFrame, names: dict[str, Norm], lost: set[str]) -> dict[str, float]:
    """The last price of 04:00 to 09:25 by symbol; NaN: no trade. A name whose minutes could not be read is not in it."""
    x = dict(bars.filter(c("m").is_between(EARLIEST, -6)).sort("m").group_by("security_id").agg(c("close").last()).iter_rows())
    return {n.symbol: x.get(i, math.nan) for i, n in names.items() if n.symbol and i not in lost}


def look(f: Facts, bars: pl.DataFrame, lost: set[str]) -> None:
    """Give ``f`` the session's minutes and openings."""
    x = bars.filter(c("m").is_between(0, 389)).sort("security_id", "m")
    span = {i: (a, b) for i, a, b in x.group_by("security_id").agg(c("low").min(), c("high").max()).iter_rows()}
    rows = {i: g for (i,), g in x.select("security_id", "m", "low", "close").partition_by("security_id", as_dict=True).items()}
    paths: dict[str, DM.Path] = {}

    def path(i: str) -> DM.Path | None:
        if i in lost:
            return None
        if i not in paths:
            paths[i] = DM.Path.of(rows[i].select("m", "low", "close").iter_rows() if i in rows else (), 390)
        return paths[i]

    def opened(ids: Collection[str]) -> dict[str, early.Opened]:
        got = openings(f.session, {i: f.names[i].ticker for i in ids})
        return {i: early.Opened(p, t, v, True) for i, p, t, v in got.iter_rows()}

    spy = next(n.security_id for n in f.names.values() if n.ticker == "SPY")
    seen = near(f.names, {i: s[0] for i, s in span.items()}, {i: s[1] for i, s in span.items()}, spy, path, opened)
    f.path, f.opened, f.seen = path, opened, DM.Seen(seen.until, seen.paths, seen.opens, frozenset(lost))


__all__ = ["COUNT", "Links", "NotReady", "closings", "daily", "gather", "openings", "polite"]
