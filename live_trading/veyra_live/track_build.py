"""The norms, links and other tables of one session, for ``track.py``, where the live program did not make them that morning.

``python -m veyra_live.track_build norms|DAY|...`` is only called by ``track_inputs.py``, in the environment of the version of research that the
live builds use (``freeze.py``). It runs the live builders as they are, but for a session that is over, and in a folder of its own:

- everything is read and written below ``data/live/tracked/work``; what the live builders have kept (daily bars, auctions,
  articles, filings) is copied there first and saves the requests;
- Massive's list of tickers is asked for as it was on that day, and research's map of tickers ends with it: the names of today are those that
  the map has on its last day, and one that is gone since would be lost;
- a stock counts though Alpaca may not have it: research does not ask Alpaca either.
"""

from __future__ import annotations

import dataclasses
import json
import os
import shutil
import sys
import threading
from datetime import date, datetime
from pathlib import Path
from unittest import mock

import httpx
import polars as pl

from .settings import LIVE, NY, research_keys

TRACKED = Path(os.environ.get("VEYRA_TRACKED") or LIVE / "tracked")  # another folder for a trial: these builders are programs of their own
WORK = TRACKED / "work"
SHARED = ("norms/universe", "market/bars", "market/opens", "market/closes", "links/articles", "links/lists", "links/words", "links/reports",
          "pinned/index", "pinned/headers.parquet", "pinned/jumps.parquet", "flow/days")  # fmt: skip
AT_ONCE = 4  # requests to Massive


def borrow(live: Path = LIVE, work: Path = WORK) -> None:
    """Bring ours up to what the live builders have; a file of ours that is newer stays. The times are kept: they say what is final."""
    for part in SHARED:
        a = live / part
        for f in [a] if a.is_file() else sorted(a.rglob("*")) if a.is_dir() else []:
            to = work / f.relative_to(live)
            if f.is_file() and f.suffix != ".tmp" and (not to.exists() or to.stat().st_mtime < f.stat().st_mtime - 1):
                to.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, tmp := to.with_name(to.name + ".copy"))
                tmp.replace(to)


def _until(tickers: pl.DataFrame, day: date) -> pl.DataFrame:
    """Research's map of tickers as if it had been made on ``day``."""
    return tickers.filter(pl.col("start_date") <= day).with_columns(pl.min_horizontal("end_date", pl.lit(day)).alias("end_date"))


def _point(day: date) -> None:
    """The builders of this process work in our folder, and on ``day``."""
    from veyra.clean import identity

    from . import build_flow, build_links, facts_pinned, facts_tables, flow, links, norms, prices

    norms.NORMS, norms.MARKET, prices.OPENS, prices.WORKERS = WORK / "norms", WORK / "market", WORK / "market" / "opens", AT_ONCE
    links.LINKS = build_links.LINKS = WORK / "links"
    facts_tables.FOLDER, facts_pinned.HERE, flow.FOLDER = WORK / "facts", WORK / "pinned", WORK / "flow"
    known = _until(identity.load_ticker_map(), day)
    identity.load_ticker_map = lambda: known
    build_flow.PRODUCT = dataclasses.replace(build_flow.PRODUCT, root=WORK / "flow" / "days")


class _All(dict):
    """Every stock can be traded."""

    def get(self, key, default=None):
        return {"tradable": True}


def norms_of(day: date) -> str:
    from veyra.qa import nyse_calendar as cal

    from . import norms as N
    from . import prices as px

    pages = px.pages

    def then(path: str, params: dict) -> list[dict]:
        return pages(path, params | ({"date": str(day)} if path == "/v3/reference/tickers" else {}))

    def open_days(first: date, last: date) -> set[date]:
        days = (date.fromordinal(k) for k in range(first.toordinal(), last.toordinal() + 1))
        return {d for d in days if cal.is_session(d)}

    with (mock.patch.object(px, "pages", then), mock.patch.object(N, "_open_days", open_days), mock.patch.object(N, "_alpaca", _All)):
        notes = N.build(day)
    return f"{notes['members']} members"


def _links(day: date) -> str:
    from . import build_links as L

    return f"{L.make(day).height} pairs"


def _share(day: date) -> str:
    return _flow("share", day)


def _listed(day: date) -> str:
    return _flow("listed", day)


def _flow(part: str, day: date) -> str:
    from . import build_flow as F
    from . import norms as N

    x = pl.read_parquet(N.norms_path(day), columns=["security_id", "ticker", "rank"])
    return getattr(F, part)(day, x.filter(pl.col("rank") >= 0), F.sessions(day))


def _night(part: str, day: date) -> str:
    from . import build_facts as F

    return F.PARTS[part](F.Night(day))


PARTS = {"links": _links, "brokers": lambda d: _night("brokers", d), "paid": lambda d: _night("paid", d),
         "pins": lambda d: _night("pins", d), "share": _share, "listed": _listed}  # fmt: skip


def _count() -> dict[str, int]:
    """The requests of this process to Massive and to the SEC, whoever sends them."""
    n, send, lock = {"massive": 0, "sec": 0}, httpx.Client.send, threading.Lock()

    def counted(self: httpx.Client, request: httpx.Request, **kw: object) -> httpx.Response:
        for what, host in (("massive", ("massive.com", "polygon.io")), ("sec", ("sec.gov",))):
            with lock:
                n[what] += request.url.host.endswith(host)
        return send(self, request, **kw)

    httpx.Client.send = counted
    return n


def main() -> None:
    """``norms DAY`` or ``tables DAY PART...``: a line of JSON says what became of each."""
    import logging

    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    what, day, *parts = sys.argv[1:]
    day = date.fromisoformat(day)
    if day > datetime.now(NY).date():
        raise SystemExit("only for sessions that have begun")
    research_keys()
    _point(day)
    asked = _count()
    out = {}
    for part, make in {"norms": norms_of}.items() if what == "norms" else ((p, PARTS[p]) for p in parts):
        try:
            out[part] = {"ok": True, "said": make(day)}
        except Exception as e:  # noqa: BLE001 - the others are made all the same
            logging.getLogger(__name__).exception("%s of %s", part, day)
            out[part] = {"ok": False, "said": f"{type(e).__name__}: {e}"}
    print(json.dumps(out | {"requests": asked}))


if __name__ == "__main__":
    main()
