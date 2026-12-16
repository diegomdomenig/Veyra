"""Intraday 8-K filings as a news source: which ones, their text, and Jev scores.

**Which filings** (``targets``). Every 8-K and 8-K/A of a universe security (the companies
with Jev identifier lists, ``veyra.news.jev_aliases``) whose EDGAR acceptance time falls in
the regular session, 09:30-15:30 New York, on a weekday, 2012 to the end of the in-sample
window (``YEARS``). The filings and their
acceptance times (UTC, true to the second) come from ``data/clean/sec/filings.parquet``
(``veyra.sec.filings``); a CIK maps to a security inside the window it belonged to it
(``veyra.sec.ciks.for_ids``). One row per (filing, security); ``report`` is EDGAR's "period of
report", the date of the earliest event reported (many 8-Ks file a press release days later).

**Fetching** (``download``). One request per filing: the full submission ``<accn>.txt``;
kept: the 8-K document itself and every EX-99 exhibit (the press release), each cut to
``KEEP_CHARS``. Raw files go gzipped into ``data/raw/sec/eightk/<year>/<accn>.json.gz``;
``manifest.jsonl`` makes the download resumable. Shares the SEC's 10 requests a second
(``MAX_RPS``). Other fetchers reuse ``fetch_one`` / ``download`` / ``manifest`` with their own
``raw_dir``, ``manifest_path`` and target table. A cut submission body (an unterminated last
``<DOCUMENT>``) keeps the start of its last document (``split_submission``; ``cut`` in the
manifest).

**Text** (``text_of``). The item text of the 8-K (from its first "Item x.xx" heading up to the
signature block, so the cover page with name, address and identifiers is dropped), then the
start of EX-99.1, together at most ``TEXT_CHARS`` characters, anonymised with the security's
reviewed identifier lists (``veyra.news.jev.anonymise``).

**Scoring** (``score``): ``veyra.news.jev.run`` with ``source="8k"``; the unit's ``published``
is the acceptance time.

Run ``uv run python -m veyra.sec.eightk download|score``.
"""

from __future__ import annotations

import gzip
import json
import logging
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import polars as pl

from veyra import config
from veyra.news import jev
from veyra.sec import ciks as K
from veyra.sec import text as T

log = logging.getLogger(__name__)

RAW = config.RAW_DIR / "sec" / "eightk"
MANIFEST = RAW / "manifest.jsonl"
TARGETS = config.DATA_DIR / "research" / "news_jev" / "eightk_targets.parquet"
MAX_RPS = 5.0
KEEP_CHARS = 200_000
TEXT_CHARS = 4000
ITEM_CHARS = 1500
YEARS = (2012, config.SEALED_END.year)
OPEN_MIN, CLOSE_MIN = 9 * 60 + 30, 15 * 60 + 30


def cik_map() -> pl.DataFrame:
    """(security_id, cik, lo, hi) of the securities with Jev identifier lists: each CIK's
    filing-date bounds for that security (``ciks.for_ids``; null: open)."""
    from veyra.news import jev_aliases

    ids = sorted(jev_aliases.load())
    rows = [(sid, c, lo, hi) for sid, lst in zip(ids, K.for_ids(ids), strict=True)
            for c, lo, hi in lst]  # fmt: skip
    return pl.DataFrame(rows, schema=["security_id", "cik", "lo", "hi"], orient="row")


def in_window(df: pl.DataFrame, m: pl.DataFrame) -> pl.DataFrame:
    """Filings (``cik``, ``filed``) joined to ``cik_map`` rows whose bounds hold the filing."""
    return df.join(m, on="cik").filter(
        (pl.col("lo").is_null() | (pl.col("filed") >= pl.col("lo")))
        & (pl.col("hi").is_null() | (pl.col("filed") <= pl.col("hi")))
    )


def targets(refresh: bool = False) -> pl.DataFrame:
    if TARGETS.exists() and not refresh:
        return pl.read_parquet(TARGETS)
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
    hm = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
    fl = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "filings.parquet").filter(
        pl.col("form").is_in(["8-K", "8-K/A"])
        & pl.col("accepted").dt.year().is_between(*YEARS)
        & hm.is_between(OPEN_MIN, CLOSE_MIN)
        & (ny.dt.weekday() <= 5)
    )
    out = (
        in_window(fl, cik_map())
        .select("security_id", "cik", "accn", "form", "items", "filed", "report", "accepted")
        .unique(["security_id", "accn"])
        .sort("accepted")
    )
    TARGETS.parent.mkdir(parents=True, exist_ok=True)
    out.write_parquet(TARGETS)
    return out


def raw_path(accn: str, year: int, raw_dir: Path = RAW) -> Path:
    return raw_dir / str(year) / f"{accn}.json.gz"


def _keep(docs: list[dict]) -> list[dict]:
    out = []
    for i, d in enumerate(docs):
        t = (d.get("type") or "").upper()
        if t.startswith("8-K") or t.startswith("EX-99") or (i == 0 and not t):
            out.append(d | {"body": (d.get("body") or "")[:KEEP_CHARS]})
    return out


_OPEN_DOC = re.compile(rb"<DOCUMENT>", re.I)
_CLOSE_DOC = re.compile(rb"</DOCUMENT>", re.I)


def split_submission(body: bytes) -> tuple[str | None, list[dict], bool]:
    """``text.split_submission`` that tolerates a cut body: when the last ``<DOCUMENT>`` is
    not closed (a size-capped or interrupted fetch), it is closed (and its ``<TEXT>``) so that
    its start is kept. Returns (acceptance, documents, cut)."""
    opens = [m.start() for m in _OPEN_DOC.finditer(body)]
    last_close = max((m.end() for m in _CLOSE_DOC.finditer(body)), default=-1)
    cut = bool(opens) and opens[-1] > last_close
    if cut:
        tail = body[opens[-1] :]
        has_text = re.search(rb"<TEXT>", tail, re.I) is not None
        closed = re.search(rb"</TEXT>", tail, re.I) is not None
        body = body + (b"\n</TEXT>" if has_text and not closed else b"") + b"\n</DOCUMENT>\n"
    accepted, docs = T.split_submission(body)
    return accepted, docs, cut


def fetch_one(client, row: dict, raw_dir: Path = RAW) -> dict:
    """Fetch one submission (``row``: accn, cik, filed) and keep its 8-K and EX-99 documents
    under ``raw_dir``."""
    from veyra.sec.client import NotFound

    accn, cik = row["accn"], row["cik"]
    rec = {"accn": accn, "cik": cik}
    try:
        body = client.get_bytes(T.doc_url(cik, accn, f"{accn}.txt"))
    except NotFound:
        return rec | {"status": "missing"}
    accepted, docs, cut = split_submission(body)
    docs = _keep(docs)
    path = raw_path(accn, row["filed"].year, raw_dir)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    out = {"accn": accn, "cik": cik, "accepted_hdr": accepted, "docs": docs}
    tmp.write_bytes(gzip.compress(json.dumps(out).encode("utf-8"), compresslevel=6))
    tmp.replace(path)
    if cut:
        rec["cut"] = True
    return rec | {"status": "ok", "n_docs": len(docs), "bytes": len(body)}


def manifest(path: Path = MANIFEST) -> set[str]:
    """Accession numbers already fetched (any status) according to the manifest at ``path``."""
    if not path.exists():
        return set()
    done = set()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                done.add(json.loads(line)["accn"])
            except (json.JSONDecodeError, KeyError):
                continue
    return done


def download(workers: int = 6, max_rps: float = MAX_RPS, limit: int | None = None,
             raw_dir: Path = RAW, manifest_path: Path | None = None,
             tg: pl.DataFrame | None = None) -> dict:  # fmt: skip
    """Fetch the targets (``tg``: accn, cik, filed, accepted; default ``targets()``) not yet in
    the manifest, oldest acceptance first, into ``raw_dir`` (manifest: ``manifest_path``, by
    default ``raw_dir/manifest.jsonl``)."""
    from veyra.sec.client import SecClient

    t0 = time.monotonic()
    mpath = manifest_path or raw_dir / "manifest.jsonl"
    tg = (targets() if tg is None else tg).unique("accn").sort("accepted")
    done = manifest(mpath)
    rows = [r for r in tg.to_dicts() if r["accn"] not in done][:limit]
    log.info("8-K: %d filings to fetch (%d done before)", len(rows), len(done))
    stats = {"ok": 0, "missing": 0, "error": 0, "bytes": 0}
    lock = threading.Lock()
    mpath.parent.mkdir(parents=True, exist_ok=True)
    with SecClient(max_rps=max_rps) as client, open(mpath, "a", encoding="utf-8") as mf, \
            ThreadPoolExecutor(workers) as ex:  # fmt: skip
        futs = [ex.submit(fetch_one, client, r, raw_dir) for r in rows]
        for i, f in enumerate(as_completed(futs), 1):
            try:
                rec = f.result()
            except Exception as e:  # noqa: BLE001 - keep going, a rerun retries it
                log.warning("8-K: %s", e)
                stats["error"] += 1
                continue
            with lock:
                mf.write(json.dumps(rec) + "\n")
                mf.flush()
            stats[rec["status"]] += 1
            stats["bytes"] += rec.get("bytes", 0)
            if i % 1000 == 0:
                log.info("8-K: %d/%d in %.0fs %s", i, len(rows), time.monotonic() - t0, stats)
    stats["seconds"] = round(time.monotonic() - t0)
    log.info("8-K: done %s", stats)
    return stats


_BOILER = re.compile(
    r"(?i)(shall not be deemed|General Instruction B\.2|Section 18 of the Securities Exchange|"
    r"incorporated by reference|safe harbor|forward-looking statements?|Private Securities "
    r"Litigation Reform)"
)
_PHONE = re.compile(r"\(?\b\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b|\+\d[\d\s-]{8,}\d")
_EMAIL = re.compile(r"\S+@\S*")
_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\u201c\"])")


def tidy(t: str) -> str:
    """Drop legal boilerplate sentences, phone numbers and e-mail addresses."""
    t = _EMAIL.sub(" ", _PHONE.sub(" ", t))
    return " ".join(x for x in _SENT.split(t) if not _BOILER.search(x)).strip()


_ITEM = re.compile(r"(?i)\bItem\s+\d{1,2}\.\d{2}\b")
_SIG = re.compile(r"(?i)\bSIGNATURES?\b\s+Pursuant to the requirements")
_EX_LIST = re.compile(r"(?i)\bItem\s+9\.01\b.*", re.S)


def item_text(body: str) -> str:
    """The 8-K's item text: from the first item heading to the signature block, without the
    exhibit list (item 9.01)."""
    t = jev.html_text(body)
    m = _ITEM.search(t)
    t = t[m.start() :] if m else t
    s = _SIG.search(t)
    t = t[: s.start()] if s else t
    t = _EX_LIST.sub("", t) if not t.lower().startswith("item 9.01") else t
    return t.strip()


def main_and_releases(docs: list[dict]) -> tuple[dict | None, list[dict]]:
    """A kept 8-K's own document (else its first) and its EX-99 exhibits, by type."""
    main = next((d for d in docs if (d.get("type") or "").upper().startswith("8-K")),
                docs[0] if docs else None)  # fmt: skip
    ex = sorted((d for d in docs if (d.get("type") or "").upper().startswith("EX-99")),
                key=lambda d: d.get("type") or "")  # fmt: skip
    return main, ex


def text_of(raw: dict, items: str | None) -> str:
    main, ex = main_and_releases(raw["docs"])
    parts = [f"Form 8-K current report. Items: {items or 'n/a'}."]
    if main is not None:
        parts.append(tidy(item_text(main.get("body") or ""))[:ITEM_CHARS])
    if ex:
        parts.append("Exhibit (press release): " + tidy(jev.html_text(ex[0].get("body") or "")))
    return "\n\n".join(p for p in parts if p)[:TEXT_CHARS]


def units(years: tuple[int, int] = YEARS) -> pl.DataFrame:
    """One unit per (filing, security) with its anonymised text, for ``jev.run``."""
    tg = targets().filter(pl.col("accepted").dt.year().is_between(*years))
    ok = manifest()
    tg = tg.filter(pl.col("accn").is_in(list(ok)))
    mk = jev.masks()
    out = []
    for r in tg.iter_rows(named=True):
        p = raw_path(r["accn"], r["filed"].year)
        if not p.exists():
            continue
        raw = json.loads(gzip.decompress(p.read_bytes()))
        txt = jev.anonymise(text_of(raw, r["items"]), mk.get(r["security_id"], []))
        out.append({"id": r["accn"], "security_id": r["security_id"], "published": r["accepted"],
                    "report": r["report"], "items": r["items"], "text": txt})  # fmt: skip
    return pl.DataFrame(out)


def score(budget: float = 3.0, years: tuple[int, int] = YEARS) -> pl.DataFrame:
    u = units(years)
    log.info("8-K: %d units to score (cached ones skipped)", u.height)
    return jev.run(u.drop("items", "report"), budget=budget, source="8k")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "download"
    if cmd == "download":
        print(download())
    elif cmd == "score":
        print(score(float(sys.argv[2]) if len(sys.argv) > 2 else 3.0).height)
    else:
        raise SystemExit(f"unknown command {cmd}")
