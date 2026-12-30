"""The links between companies for one session: ``python -m veyra_live.build_links [--session 2027-01-04]``.

Run it after the norms of the session, every day. It makes ``data/live/links/<session>.parquet``, which ``links.py`` reads,
out of the eight lists and the daily returns up to the evening before; and first, when a month has begun, the
month's lists that are not there yet, into ``data/live/links/lists/``. A list that is there is not made again, and one
that fails is reported and leaves the others alone: the old one counts until it expires.

======== ==================================================== ======================= ====================================
list     from                                                 new one                 research drops it
======== ==================================================== ======================= ====================================
text     annual reports, our own reading (``links.tenk``)     month (the formation)   45 days after it was known
news     Benzinga: named together in 12 months                month                   45 days
cover    Benzinga: written on by the same brokers, 24 months  month                   never; here after 45 days
owners   Form 13F                                             quarter, 48 days late   190 days
supplier annual reports: customers of over 10%                with every report       550 days, each supplier by itself
customer the same the other way round                         the same                the same
tech     patents of five years                                quarter                 never; here after 105 days
corr     daily returns                                        every 21 sessions       it is made anew
======== ==================================================== ======================= ====================================

**An offline tool.** It runs research's own functions with our inputs in place of its tables, and writes nothing into
research's folders. New annual reports come from the SEC, two requests a second, new articles from Massive. Of an
article its number, time, tickers and the broker in its headline are kept, no text. ``Lists`` says which links hold on
a session; ``replay_peers.py`` runs it on research's tables of 2012-2021.

Not made here: a new ``owners``, for which research's 13F tables have to be brought up to date first: the last one is
carried on until it expires. ``tech`` is made each quarter, but research's table of patents ends with 2024.
"""

from __future__ import annotations

import argparse
import gzip
import json
import logging
import re
import shutil
import tempfile
from collections.abc import Callable, Mapping, Sequence
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import numpy as np
import polars as pl

from veyra import config
from veyra.links import common, customers, graph, tenk
from veyra.links import news as link_news
from veyra.qa import nyse_calendar as cal
from veyra.research.intraday import r3_data as RD

from . import norms as N
from . import prices as px
from . import sessions, supervise
from .links import KINDS, LEAST, LINKS, path
from .settings import NY, research_keys

log = logging.getLogger(__name__)

NEAR, TEXT_NEAR = 15, 10  # nearest names of a list: for L-04; for LL25 and LL21
SLOPE = 60  # sessions
STEP, CORR_STEP = 5, 21  # sessions, counted from the year's first, between two looks at the lists
IN_GRAPH = {"news": "news_bz", "owners": "own13f", "supplier": "supplier", "customer": "customer"}
# research makes these two anew on the first of the month and of the quarter and has no age limit
AGE = {"cover": 45, "tech": 105}

# --------------------------------------------------------------------------- which links hold on a session


def slopes(resid: np.ndarray, peer: np.ndarray, source: np.ndarray) -> np.ndarray:
    """Slope of columns ``peer`` on columns ``source`` of ``resid`` (sessions x names, float32), as
    ``r3_data.pair_beta``; NaN with fewer than half of the sessions."""
    out = np.full(peer.size, np.nan, np.float32)
    r = np.ascontiguousarray(resid.T)
    for a in range(0, peer.size, 100_000):
        s = slice(a, a + 100_000)
        y, x = r[peer[s]], r[source[s]]
        ok = np.isfinite(x) & np.isfinite(y)
        with np.errstate(invalid="ignore", divide="ignore"):
            b = np.where(ok, x * y, 0).sum(axis=1) / np.where(ok, x * x, 0).sum(axis=1)
        out[s] = np.where(ok.sum(axis=1) >= SLOPE // 2, b, np.nan)
    return out


class Lists:
    """The eight lists and the daily residual returns, and which of it research would use on a session.

    ``days``: every session from the year before; ``edges``: by the graph's name (``text``: ``tnic3`` or ``tenk``),
    ``cover`` and ``tech``, tables with src_id, dst_id, weight, known (and period); ``members``: by formation date;
    ``resid``: sessions ``dates`` x names ``ids``. The order of ``ids`` decides between equal weights, as in research."""

    def __init__(self, days: Sequence[date], text: str, edges: Mapping[str, pl.DataFrame],
                 members: Mapping[date, frozenset[str]], dates: np.ndarray, resid: np.ndarray, ids: Sequence[str]):  # fmt: skip
        self.days, self.text, self.edges, self.members = list(days), text, edges, members
        self.dates, self.resid, self.ids = dates, resid, list(ids)
        self.col = pl.DataFrame({"id": self.ids, "c": np.arange(len(self.ids))})
        self._kept: dict[str, tuple[object, pl.DataFrame]] = {}

    def looks(self, session: date) -> tuple[date, date]:
        """The session before the last look at the lists, and the last look at the correlations."""
        i = self.days.index(session)
        first = next(k for k, d in enumerate(self.days) if d.year == session.year)
        return self.days[i - (i - first) % STEP - 1], self.days[i - (i - first) % CORR_STEP]

    def _once(self, kind: str, key: object, make) -> pl.DataFrame:
        if kind not in self._kept or self._kept[kind][0] != key:
            self._kept[kind] = key, make()
        return self._kept[kind][1]

    def _graph(self, name: str, asof: date) -> pl.DataFrame:
        with (mock.patch.object(graph, "_edges", lambda k: self.edges["customer"].rename(
                {"src_id": "dst_id", "dst_id": "src_id"}) if k == "supplier" else self.edges[k]),
              mock.patch.object(graph, "_member_sets", lambda: self.members)):  # fmt: skip
            e = graph.neighbors(asof, name, NEAR)
        return e.select(src="src_id", dst="dst_id", rank="rank")

    def _table(self, kind: str, known: date) -> pl.DataFrame:
        """``rules._links4``: the ``NEAR`` heaviest among the names of the year."""
        e = self.edges[kind].filter(pl.col("known") == known)
        e = e.join(self.col, left_on="dst_id", right_on="id").join(self.col.select("id"), left_on="src_id", right_on="id")
        e = e.sort("src_id", "weight", "c", descending=[False, True, False])
        return e.group_by("src_id", maintain_order=True).head(NEAR).select(src="src_id", dst="dst_id", rank=pl.lit(0, pl.Int32))

    def _corr(self, start: date) -> pl.DataFrame:
        past = max((d for d in self.members if d < start), default=None)
        mem = pl.DataFrame({"security_id": sorted(self.members[past])})
        hist = {"dates": self.dates, "resid": self.resid}
        with (mock.patch.object(RD, "_history", lambda _: hist),
              mock.patch.object(RD, "MP", SimpleNamespace(load_year=lambda *_: SimpleNamespace(ids=self.ids))),
              mock.patch.object(common, "members_on", lambda _: mem)):  # fmt: skip
            e = RD._most_correlated(start.year, np.datetime64(start, "D"), NEAR)
        ids = np.array(self.ids, dtype=object)
        return pl.DataFrame({"src": ids[e["a"].to_numpy()], "dst": ids[e["b"].to_numpy()]},
                            schema={"src": pl.String, "dst": pl.String}).with_columns(rank=pl.lit(0, pl.Int32))  # fmt: skip

    def known(self, kind: str, session: date) -> date | None:
        """When ``cover`` or ``tech`` in force on ``session`` was known, None if it is too old."""
        x = self.edges[kind].filter(pl.col("known") <= session)["known"].max()
        return x if x and (session - x).days <= AGE[kind] else None

    def pairs(self, session: date) -> pl.DataFrame:
        """``src``, ``dst``, ``text`` (among the ten nearest by text), ``kinds``: every pair that some trade can use."""
        before, look = self.looks(session)
        parts = {"text": self._once("text", before, lambda: self._graph(self.text, before)),
                 "corr": self._once("corr", look, lambda: self._corr(look))}  # fmt: skip
        for k, name in IN_GRAPH.items():
            parts[k] = self._once(k, before, lambda name=name: self._graph(name, before))
        for k in AGE:
            if known := self.known(k, session):
                parts[k] = self._once(k, known, lambda k=k, known=known: self._table(k, known))
        return self._once("all", (before, look, *(self.known(k, session) for k in AGE)), lambda: _joined(parts))

    def rows(self, session: date) -> pl.DataFrame:
        """What a file of links holds (``links.py``)."""
        x = self.pairs(session)
        x = x.join(self.col.rename({"id": "src", "c": "a"}), on="src").join(self.col.rename({"id": "dst", "c": "b"}), on="dst")
        s = int(np.searchsorted(self.dates, np.datetime64(session, "D")))
        beta = slopes(self.resid[max(s - SLOPE, 0) : s], x["b"].to_numpy(), x["a"].to_numpy())
        return x.select("src", "dst", pl.Series("beta", beta), "text", "kinds")

    def last(self, kind: str, session: date, days: Sequence[date]) -> date | None:
        """The last of ``days`` (from ``session`` on) on which research would still use what there is of ``kind``."""
        if kind == "corr":  # made anew every ``CORR_STEP`` sessions out of the returns
            return self.looks(session)[1] + timedelta(days=45)
        if kind in AGE:
            known = self.known(kind, session)
            return known and known + timedelta(days=AGE[kind])
        name = self.text if kind == "text" else IN_GRAPH[kind]
        newest = self.edges["customer" if kind == "supplier" else name]["known"].max()
        if newest is None:
            return None
        whole = Lists([*self.days[: self.days.index(session)], *days], "", {}, {}, self.dates, self.resid, [])
        good = [d for d in days if (whole.looks(d)[0] - newest).days <= graph.MAX_AGE_DAYS[name]]
        return good[-1] if good else None


def _joined(parts: Mapping[str, pl.DataFrame]) -> pl.DataFrame:
    x = pl.concat([v.select("src", "dst", "rank", kind=pl.lit(k)) for k, v in parts.items()])
    x = x.filter(pl.col("src") != pl.col("dst")).with_columns(pl.col("kind").cast(pl.Enum(KINDS)))
    x = x.group_by("src", "dst").agg(
        ((pl.col("kind") == "text") & (pl.col("rank") <= TEXT_NEAR)).any().alias("text"),
        pl.col("kind").unique().sort().cast(pl.String).alias("kinds"))  # fmt: skip
    return x.filter(pl.col("text") | (pl.col("kinds").list.len() >= LEAST)).sort("src", "dst")


# --------------------------------------------------------------------------- our folders and research's tables

BASE = config.DATA_DIR  # not ``ROOT``: ``freeze.extras_env`` may point it to tables that were kept
BOOK = BASE / "ho_book"  # research's tables beyond 2023
R4 = BOOK / "research" / "intraday" / "r4"
RATINGS = BOOK / "research" / "intraday" / "r2_earnings" / "analyst_articles.parquet"
SECTIONS = BASE / "clean" / "sec" / "text" / "sections"
TABLES = {
    "tenk": BOOK / "clean" / "links" / "edges_tenk.parquet", "news_bz": BASE / "clean" / "links" / "edges_news_bz.parquet",
    "own13f": BASE / "clean" / "links" / "edges_own13f.parquet",
    "customer": BASE / "clean" / "links" / "edges_customer.parquet",
    "cover": R4 / "coverage_edges.parquet", "tech": R4 / "tech_edges.parquet",
}  # fmt: skip
EDGE = ["src_id", "dst_id", "weight", "period", "known"]
SEC_RATE = 2.0  # requests a second
MOST = 2000  # annual reports in one run; February has 1,200


def _own(what: str) -> Path:
    return LINKS / what


def edges(kind: str) -> pl.DataFrame:
    """Research's table of a list and what was made here; where both have a day, research's."""
    x = pl.read_parquet(TABLES[kind])
    if "period" not in x.columns:
        x = x.with_columns(period=pl.col("known"))
    x = x.select(pl.col(c).cast(t) for c, t in common.EDGE_SCHEMA.items())
    for f in sorted((_own("lists") / kind).glob("*.parquet")):
        y = pl.read_parquet(f, columns=EDGE)
        key = ["src_id", "period"] if kind == "customer" else ["known"]
        x = pl.concat([x, y.join(x.select(key).unique(), on=key, how="anti")])
    return x


def _put(kind: str, known: date, x: pl.DataFrame) -> None:
    N._write(x.select(pl.col(c).cast(t) for c, t in common.EDGE_SCHEMA.items()), _own("lists") / kind / f"{known}.parquet")


def formations() -> dict[date, frozenset[str]]:
    """The members by formation date, research's table and the ones ``norms.py`` made since."""
    from veyra import universe as U

    out: dict[date, frozenset[str]] = {}
    for f in (U.path(), *sorted((N.NORMS / "universe").glob("*.parquet"))):
        x = pl.read_parquet(f, columns=["formation_date", "security_id", "member"]).filter("member")
        for (d,), g in x.group_by("formation_date"):
            out.setdefault(d, frozenset(g["security_id"]))
    return out


def _on(members: Mapping[date, frozenset[str]]) -> Callable[[date], pl.DataFrame]:
    """``common.members_on`` for them."""
    return lambda day: pl.DataFrame({"security_id": sorted(members[max(d for d in members if d < day)])})


# --------------------------------------------------------------------------- new annual reports


def new_reports(ciks: set[str], until: date, most: int = MOST, client=None) -> dict:
    """Fetch and read the annual reports of ``ciks`` filed by ``until`` that neither research nor we have. Two
    requests each: the company's list of filings, for the time and the name of the document, and the document."""
    from veyra.sec import text as T
    from veyra.sec.client import SecClient

    def read(name: str, folder: Path) -> pl.DataFrame:
        files = [f for y in (until.year - 1, until.year) if (f := folder / name.format(y)).exists()]
        return pl.concat([pl.read_parquet(f, columns=["accn", "filed"]) for f in files]) if files else pl.DataFrame()

    theirs, ours = read("year={}/10-K.parquet", BASE / "clean/sec/text/split_status"), read("{}.parquet", _own("reports"))
    have = set(theirs["accn"]) | (set(ours["accn"]) if ours.height else set())
    # from research's last day, whatever was read here since: a new member's report may lie in between
    since = theirs["filed"].max() - timedelta(days=5)
    out, rows, parsed = {"filed since": str(since), "new": 0, "read": 0, "failed": []}, [], []
    with (client or SecClient(max_rps=SEC_RATE) as c, tempfile.TemporaryDirectory() as tmp,
          mock.patch.object(T, "raw_path", lambda accn, filed: Path(tmp) / f"{accn}.json.gz")):  # fmt: skip
        todo = [q for q in _filed(c, since, until) if q[0] in ciks and q[1] not in have]
        out["new"] = len(todo)
        for cik, accn in todo[:most]:
            try:
                recent = json.loads(c.get_bytes(f"https://data.sec.gov/submissions/CIK{cik}.json"))["filings"]["recent"]
                (r,) = (r for r in T.submission_rows([recent], cik) if r["accessionNumber"] == accn)
                row = {"cik": cik, "accn": accn, "form": r["form"], "form_type": "10-K", "size": r["size"],
                       "filed": date.fromisoformat(r["filingDate"]), "primary_doc": r["primaryDocument"] or None,
                       "period": date.fromisoformat(r["reportDate"]) if r["reportDate"] else None,
                       "accepted": datetime.fromisoformat(r["acceptanceDateTime"])}  # fmt: skip
                if T.fetch_one(c, row)["status"] != "ok":
                    raise ValueError("the document is missing")
                parsed.append(T.parse_path(str(T.raw_path(accn, row["filed"])), compact=False))
                rows.append(row)
            except Exception as e:  # noqa: BLE001 - the next month's run tries it again
                out["failed"].append(f"{accn}: {type(e).__name__} {e}")
    if len(todo) > most:
        out["failed"].append(f"{len(todo) - most} more than {most}: run again")
    if rows:
        _keep_reports(T, rows, parsed)
        out["read"] = len(rows)
    return out


FORM = re.compile(r"^(10-K|10-K405|10-KT)\s{2,}")


def _filed(client, since: date, until: date) -> list[tuple[str, str]]:
    """(CIK, accession number) of the annual reports in the SEC's index of all filings of a quarter."""
    out, q = [], date(since.year, 3 * ((since.month - 1) // 3) + 1, 1)
    while q <= until:
        url = f"https://www.sec.gov/Archives/edgar/full-index/{q.year}/QTR{q.month // 3 + 1}/form.gz"
        for line in gzip.decompress(client.get_bytes(url)).decode("latin-1").splitlines():
            if FORM.match(line):
                cik, filed, name = line.split()[-3:]
                if str(since) <= filed <= str(until):
                    out.append((f"{int(cik):010d}", Path(name).stem))
        q = date(q.year + q.month // 10, (q.month + 2) % 12 + 1, 1)
    return sorted(set(out))


def _keep_reports(T, rows: list[dict], parsed: list[dict]) -> None:
    """What was read, by year of filing: which reports, the words of the business sections, the customers."""
    meta = T.with_known(pl.DataFrame(rows, infer_schema_length=None).with_columns(
        accepted=pl.col("accepted").cast(pl.Datetime("us", "UTC")), accepted_hdr=pl.lit(None, pl.String)))  # fmt: skip
    for (y,), g in meta.group_by(pl.col("filed").dt.year()):
        mine = [p for p in parsed if p["accn"] in set(g["accn"])]
        words = [{"accn": p["accn"], "n_words": s["n_words"], **tenk.words_of(s["text"])}
                 for p in mine for s in p["sections"] if s["section"] == "1"]  # fmt: skip
        words = pl.DataFrame(words, schema={"accn": pl.String, "n_words": pl.Int64, **tenk.WORD_SCHEMA})
        sold = pl.DataFrame([{"accn": p["accn"], "customer": c["customer"], "pct": c["pct"]} for p in mine for c in p["customers"]],
                            schema={"accn": pl.String, "customer": pl.String, "pct": pl.Float64})  # fmt: skip
        g = g.select("cik", "accn", "form", "filed", "known", "period")
        new = {"words": g.select("cik", "accn", "known").join(words, on="accn"),
               "customers": g.join(sold, on="accn"), "reports": g}  # fmt: skip
        for what, x in new.items():  # ``reports`` last: it says which are done
            f = _own(what) / f"{y}.parquet"
            N._write(pl.concat([pl.read_parquet(f), x]).unique(maintain_order=True) if f.exists() else x, f)


# --------------------------------------------------------------------------- new articles


def tickers(names: pl.DataFrame) -> pl.DataFrame:
    """Research's map of tickers, carried on after its last day; the tickers in the norms (``names``) go before."""
    from veyra.benzinga import common as bz

    x = bz.ticker_map().select("ticker", "security_id", "start_date", "end_date")
    end = x["end_date"].max()
    new = names.filter(pl.col("ticker") != "").select(
        "ticker", "security_id", start_date=pl.lit(end + timedelta(days=1)), end_date=pl.lit(date.max))  # fmt: skip
    gone = pl.col("ticker").is_in(new["ticker"].implode()) | pl.col("security_id").is_in(new["security_id"].implode())
    runs = (pl.col("end_date") == end) & ~gone
    return pl.concat([x.with_columns(pl.when(runs).then(pl.lit(date.max)).otherwise("end_date").alias("end_date")), new])


def new_articles(after: datetime, until: datetime) -> pl.DataFrame:
    """Articles published after ``after`` and before ``until``: ``id``, ``published``, ``tickers``, ``broker`` ("" if
    it is no analyst's or on more than one stock). Kept by first day; what is there is not asked for again."""
    from veyra.research.intraday.alphas import r2_earnings as E

    folder, parts, a = _own("articles"), [], after
    for f in sorted(folder.glob("*.parquet")):
        parts.append(pl.read_parquet(f))
        a = max(a, datetime.fromisoformat(pl.read_parquet_metadata(f)["until"]))
    while a < until:
        z = min(a + timedelta(days=3), until)
        rows = px.pages("/benzinga/v2/news", {"published.gte": f"{a:%Y-%m-%dT%H:%M:%SZ}", "sort": "published.asc",
                                              "published.lt": f"{z:%Y-%m-%dT%H:%M:%SZ}", "limit": 1000})  # fmt: skip
        if not rows:
            raise ValueError(f"no articles from {a} to {z}")
        out = []
        for r in rows:
            t = [x for x in r.get("tickers") or [] if x]
            rated = len(t) == 1 and set(r.get("channels") or ()) & set(E.ANALYST_CHANNELS)
            out.append((r["benzinga_id"], datetime.fromisoformat(r["published"]), t,
                        E.parse_rating(r.get("title") or "")["broker"] if rated else ""))  # fmt: skip
        x = pl.DataFrame(out, orient="row", schema={"id": pl.Int64, "published": pl.Datetime("us", "UTC"),
                                                    "tickers": pl.List(pl.String), "broker": pl.String})  # fmt: skip
        x = x.unique("id")
        N._write(x, folder / f"{a:%Y-%m-%d_%H%M%S}.parquet", {"until": z.isoformat()})
        parts.append(x)
        a = z
    return pl.concat(parts).filter((pl.col("published") > after) & (pl.col("published") < until)).unique("id")


# --------------------------------------------------------------------------- the month's lists


class Month:
    """The lists that are known at the start of the month of ``session``."""

    def __init__(self, session: date, names: pl.DataFrame, most: int = MOST) -> None:
        self.first, self.names, self.most = session.replace(day=1), names, most
        self.end = common.last_session_of_month(self.first - timedelta(days=1))  # the formation
        self.members = formations()
        self.notes: dict = {}
        self.whole = self.end in self.members  # none is lacking
        self._articles: pl.DataFrame | None = None

    def due(self) -> dict[str, date]:
        """By list the day from which this month's is known."""
        after, quarter = cal.next_session(self.end), self.first.replace(month=3 * ((self.first.month - 1) // 3) + 1)
        return {"tenk": after, "news_bz": after, "cover": self.first, "tech": quarter}

    def make(self) -> dict:
        """Make what is missing. A list that is there is never made again, so none is made with last month's members: until the norms
        have written the new ones, the evening after the month's last session, the old lists stay in use."""
        if self.end not in self.members:
            self.notes["failed"] = [f"no universe formed on {self.end} yet: the lists of the month wait for it"]
            return self.notes
        for kind, known in self.due().items():
            if not (edges(kind)["known"] == known).any():
                self._try(kind, known)
        if _own("customers").exists() and not (_own("lists") / "customer" / f"{self.end}.parquet").exists():
            self._try("customer", self.end)
        return self.notes

    def _try(self, kind: str, known: date) -> None:
        t0 = datetime.now()
        try:
            x = getattr(self, f"_{kind}")(known)
            if not x.height and kind != "customer":  # of a few reports none may name a customer that we know
                raise ValueError("it is empty")
            _put(kind, known, x)
            self.notes[kind] = f"{x.height} links of {x['src_id'].n_unique()} names, {(datetime.now() - t0).seconds} s"
        except Exception as e:  # noqa: BLE001 - the others are still wanted, and the old one is used
            log.exception("the list %s of %s was not made", kind, known)
            self.whole = False
            self.notes.setdefault("failed", []).append(f"the list '{kind}' of {known} was not made: {type(e).__name__}: {e}")

    def _tenk(self, known: date) -> pl.DataFrame:
        now = sorted(self.members[self.end])
        ciks = pl.read_parquet(common.SECURITY_CIKS_PATH).filter(pl.col("security_id").is_in(now))["cik"]
        self.notes["annual reports"] = got = new_reports(set(ciks), self.end, self.most)
        if got["failed"]:
            self.notes.setdefault("failed", []).append(f"annual reports not read: {got['failed'][:5]}")
        return text_list(self.end, now)

    def _customer(self, _: date) -> pl.DataFrame:
        """The customers named in the annual reports read here, each known with its report."""
        raw = pl.concat([pl.read_parquet(f) for f in sorted(_own("customers").glob("*.parquet"))])
        if not raw.height:
            return pl.DataFrame(schema=common.EDGE_SCHEMA)
        names = customers.candidate_names()
        last = names["last_date"].max()  # research's last day: a name still listed then counts as listed
        names = names.with_columns(pl.when(pl.col("last_date") == last).then(date.max).otherwise("last_date").alias("last_date"))
        return customers.edges_from(raw.select("cik", "accn", "known", "period", "customer", "pct"), names)[0]

    def articles(self) -> tuple[pl.DataFrame, pl.DataFrame]:
        """Research's table of articles by security with ours after it, and the brokers' in the same way."""
        from veyra.benzinga import common as bz
        from veyra.benzinga import news as bz_news

        old = pl.scan_parquet(BASE / "clean" / "benzinga" / "news_tickers.parquet").select("id", "security_id", "known", "published")
        after = old.select(pl.col("published").max()).collect().item()
        lo = common.add_months(self.end, -link_news.WINDOW_MONTHS)
        old = old.filter(pl.col("known") > lo).drop("published").collect()
        rated = pl.read_parquet(RATINGS, columns=["security_id", "ny", "broker"])
        until = min(datetime.combine(self.first, clock(0), tzinfo=NY).astimezone(UTC), datetime.now(UTC))
        if self._articles is None:
            self._articles = new_articles(after, until) if after < until else pl.DataFrame()
        if not self._articles.height:
            return old, rated
        days = pl.Series([d for d in _sessions(after.date() - timedelta(days=9), self.first + timedelta(days=9))])
        x = self._articles.with_columns(known=bz.known_session(pl.col("published"), days),
                                        n_tickers=pl.col("tickers").list.len().cast(pl.Int16))  # fmt: skip
        t = bz_news.ticker_table(x, tickers(self.names))
        one = t.filter(pl.col("security_id").is_not_null()).join(x.filter(pl.col("broker") != "").select("id", "broker"), on="id")
        one = one.select("security_id", pl.col("published").dt.convert_time_zone("America/New_York").dt.replace_time_zone(None)
                         .cast(rated.schema["ny"]).alias("ny"), "broker")  # fmt: skip
        return pl.concat([old, t.select(old.columns)], how="vertical_relaxed"), pl.concat([rated, one])

    def _news_bz(self, known: date) -> pl.DataFrame:
        pairs = link_news.monthly(link_news.article_pairs(self.articles()[0]))
        month = common.month_end(self.end)
        x = link_news.window_edges(pairs, month, set().union(*self.members.values()))
        return common.finish(x.with_columns(period=pl.lit(month), known=pl.lit(known)), k=link_news.TOP_K)

    def _cover(self, known: date) -> pl.DataFrame:
        from veyra.research.intraday import r4_links

        with tempfile.TemporaryDirectory() as tmp:
            self.articles()[1].write_parquet(items := Path(tmp) / "items.parquet")
            with (mock.patch.object(r4_links, "ITEMS", items), _until(r4_links, known),
                  mock.patch.object(common, "members_on", _on(self.members))):  # fmt: skip
                x = r4_links.coverage([known.year])
        return x.filter(pl.col("known") == known).with_columns(period=pl.col("known"))

    def _tech(self, known: date) -> pl.DataFrame:
        from veyra.research.intraday import r4_links2

        with (mock.patch.object(r4_links2, "PAT", BASE / "clean" / "alt" / "patents"), _until(r4_links2, known),
              mock.patch.object(common, "members_on", _on(self.members))):  # fmt: skip
            x = r4_links2.tech([known.year])
        return x.filter(pl.col("known") == known).with_columns(period=pl.col("known"))


def _until(module, day: date):
    """Research's modules stop at the end of 2023 by their configuration; here they may read up to ``day``."""
    return mock.patch.object(module, "config", SimpleNamespace(RESEARCH_END=day, DATA_DIR=BASE))


def text_list(day: date, ids: list[str]) -> pl.DataFrame:
    """The names nearest to each of ``ids`` by the annual reports known on ``day`` (``tenk.peers_on``)."""
    theirs, found = BOOK / "clean" / "links" / "tenk_words", tenk.texts_on

    def texts(day: date) -> pl.DataFrame:
        """Research's words, those of the texts it has since read, and ours."""
        years = range(day.year - 2, day.year + 1)
        with tempfile.TemporaryDirectory() as tmp:
            for y in years:
                if (f := theirs / f"year={y}.parquet").exists():
                    shutil.copy(f, tmp)
            with (mock.patch.object(tenk, "WORDS", Path(tmp)), mock.patch.object(tenk, "SECTIONS", SECTIONS),
                  mock.patch.object(tenk, "FIRST_YEAR", years[0])):  # fmt: skip
                tenk.update_words(day, live=True)
                for f in _own("words").glob("*.parquet"):
                    g = Path(tmp) / f"year={f.stem}.parquet"
                    x = pl.read_parquet(f)
                    if g.exists():
                        x = pl.concat([y := pl.read_parquet(g), x.select(y.columns).join(y, on="accn", how="anti")])
                    x.write_parquet(g)
                return found(day)

    with mock.patch.object(tenk, "texts_on", texts):
        return tenk.peers_on(day, ids, live=True)


# --------------------------------------------------------------------------- the session's links


def _sessions(first: date, last: date, shut: Sequence[str] = ()) -> list[date]:
    days = (first + timedelta(days=k) for k in range((last - first).days + 1))
    return [d for d in days if cal.is_session(d) and str(d) not in shut]


def returns(session: date, names: pl.DataFrame, days: list[date], actions: Path) -> tuple[np.ndarray, np.ndarray, list[str]]:
    """Daily returns less beta x SPY's (sessions x names, float32), as ``r3_data._history``: beta is that of the 252
    sessions before each. ``names``: security_id, ticker, of the members and SPY; ``actions``: the folder of
    splits and dividends that the norms of the session left."""
    from veyra.clean import identity

    raw, tmap = pl.concat([N._day_bars(d, {}) for d in days]), identity.load_ticker_map()
    now = tmap.filter(pl.col("end_date") == tmap["end_date"].max()).select("security_id", "ticker")
    renamed = now.join(names.select("security_id", now="ticker"), on="security_id").filter(
        (pl.col("now") != pl.col("ticker")) & (pl.col("now") != ""))  # fmt: skip
    ids = sorted(names["security_id"])
    _, prints, _ = N._table_auctions(days[0], days[-1], ids)
    bars, _ = N._clean(raw, ids, days, session, N._segments(tmap, raw, renamed), actions, prints)
    spy = names.filter(pl.col("ticker") == "SPY")["security_id"].item()
    x = bars.select("security_id", "date", "ret").join(
        bars.filter(pl.col("security_id") == spy).select("date", m="ret"), on="date").sort("security_id", "date")  # fmt: skip
    m = pl.when(pl.col("ret").is_not_null()).then(pl.col("m"))
    beta = pl.rolling_cov(pl.col("ret"), pl.col("m"), window_size=252, min_samples=60) / m.rolling_var(252, min_samples=60)
    x = x.with_columns(beta=beta.shift(1).over("security_id").fill_nan(None).fill_null(1.0))
    x = x.with_columns(resid=pl.col("ret") - pl.col("beta") * pl.col("m"))
    at = pl.DataFrame({"date": days, "s": np.arange(len(days))}), pl.DataFrame({"security_id": ids, "j": np.arange(len(ids))})
    x = x.join(at[0], on="date").join(at[1], on="security_id")
    out = np.full((len(days), len(ids)), np.nan, np.float32)
    out[x["s"].to_numpy(), x["j"].to_numpy()] = x["resid"].cast(pl.Float64).fill_null(np.nan).to_numpy()
    return np.array(days, "datetime64[D]"), out, ids


def make(session: date, notes: dict | None = None) -> pl.DataFrame:
    """The file of links of ``session``, out of the lists there are."""
    row = pl.read_parquet(N.norms_path(session), columns=["security_id", "ticker", "rank"])
    names = row.filter((pl.col("rank") >= 0) | (pl.col("ticker") == "SPY"))
    shut = N.notes(session).get("closed_unplanned", [])
    past = _sessions(session - timedelta(days=N.SPAN), session - timedelta(days=1), shut)
    dates, resid, ids = returns(session, names, past, N.MARKET / "actions")
    members = formations()
    # a list is cut to its nearest among all names of the year, and only then to those of today
    more = sorted(set().union(*(m for d, m in members.items() if d >= date(session.year - 1, 12, 1))) - set(ids))
    resid = np.concatenate([resid, np.full((len(past), len(more)), np.nan, np.float32)], axis=1)
    x = Lists([*past, session], "tenk", {k: edges(k) for k in TABLES}, members, dates, resid, ids + more)
    rows = x.rows(session).filter(pl.col("src").is_in(ids) & pl.col("dst").is_in(ids))
    ahead = _sessions(session, session + timedelta(days=600))
    last = {k: x.last(k, session, ahead) for k in KINDS}
    meta = {"session": str(session), "built_at": datetime.now(UTC).isoformat(timespec="seconds"),
            "lists": json.dumps({k: {"last": str(v)} for k, v in last.items() if v}),
            "failed": json.dumps((notes or {}).get("failed", []))}  # fmt: skip
    N._write(rows, path(session, LINKS), meta)
    return rows


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    research_keys()
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", type=date.fromisoformat, help="default: the next session")
    ap.add_argument("--most", type=int, default=MOST, help="annual reports to fetch at most")
    args = ap.parse_args()
    session = args.session or N.next_session()
    if session < datetime.now(NY).date():
        raise SystemExit("past sessions are not built: the rules must not run on them")
    supervise.alone(supervise.LINKS)
    names = pl.read_parquet(N.norms_path(session), columns=["security_id", "ticker", "rank"]).filter(pl.col("rank") >= 0)
    month = Month(session, names, args.most)
    notes = month.make()
    rows = make(session, notes)
    with_two = rows.filter(pl.col("kinds").list.len() >= LEAST)
    notes |= {"session": str(session), "pairs by text": rows["text"].sum(), "pairs in two lists": with_two.height,
              "sources": with_two["src"].n_unique()}  # fmt: skip
    print(json.dumps(notes, indent=1))
    if not month.whole:  # the session's links are there, but ``supervise`` has to call again
        raise SystemExit(sessions.NOT_READY)


if __name__ == "__main__":
    main()
