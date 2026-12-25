"""EDGAR filings for the round-2 EDGAR batch (``veyra.research.intraday.alphas.r2_edgar``):
overnight 8-Ks, offering prospectuses and late-filing notices, with their text.

**Which filings.**

- ``targets()``: every 8-K and 8-K/A of a universe security (the companies with Jev identifier
  lists) that does **not** report item 2.02 and whose EDGAR acceptance falls *overnight*:
  from 15:50 New York on a weekday to 09:20 the next morning, or any time on a weekend
  (``overnight``). Same CIK mapping as ``veyra.sec.eightk.targets`` (``ciks.for_ids`` inside
  each CIK's window). ``YEARS``: 2012 to the end of the in-sample window.
- ``offering_targets()``: the 424B prospectuses (``events.parquet`` ``offering`` and
  ``resale_offering`` rows) in ``YEARS``, any time of day.
- ``late_targets()``: NT 10-K / NT 10-Q (and their amendments) in ``YEARS``, any time.

**Fetching** (``download(kind)``). One request per filing: the full submission
``<accn>.txt``, streamed and cut after ``EIGHTK_BYTES`` (8-Ks) or ``HEAD_BYTES`` (prospectuses
and notices: the cover page names the security offered). 8-Ks keep the 8-K document and every
EX-99 (``veyra.sec.eightk._keep``, each cut to ``eightk.KEEP_CHARS``); a cut submission keeps
the start of its last document, so an EX-99 placed after very long exhibits can be lost
(``cut`` in the manifest). Prospectuses and notices keep their first document. Raw files go
gzipped into ``data/raw/sec/eightk_overnight/<kind>/<year>/<accn>.json.gz`` with one
``manifest_<kind>.jsonl`` per kind, so a run resumes. The shared ``SecClient`` is capped at
``MAX_RPS`` requests a second (the SEC allows 10 across all our processes).

**Text** for Jev: ``unit_text`` (8-Ks: ``eightk.text_of``; others: the cleaned cover text),
anonymised with ``jev.anonymise`` and the security's masks before it is sent.

Run ``uv run python -m veyra.sec.r2_overnight download 8k|offer|nt``.
"""

from __future__ import annotations

import gzip
import hashlib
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
from veyra.ingest.atomic import write_json_gz
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec import eightk as EK
from veyra.sec import text as T
from veyra.sec.filings import _per_cik

log = logging.getLogger(__name__)

RAW = config.RAW_DIR / "sec" / "eightk_overnight"
OUT = config.DATA_DIR / "research" / "r2_edgar"
MAX_RPS = 6.0
HEAD_BYTES = 60_000
EIGHTK_BYTES = 600_000  # 8-Ks: the first 600 kB (90% of the bytes are XBRL, graphics, EX-10s)
YEARS = EK.YEARS
ON_START, ON_END = 15 * 60 + 50, 9 * 60 + 20  # overnight: 15:50 .. next 09:20 New York
KINDS = ("8k", "offer", "nt")


# --------------------------------------------------------------------------- targets


def overnight(accepted: pl.Expr) -> pl.Expr:
    """True when an acceptance time (UTC) is overnight in New York: 15:50 or later, before
    09:20, or on a weekend. Holidays and early closes are handled when the event is mapped
    to its trade session (``r2_edgar.trade_session``)."""
    ny = accepted.dt.convert_time_zone("America/New_York")
    hm = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
    return (hm >= ON_START) | (hm < ON_END) | (ny.dt.weekday() > 5)


def _path(kind: str) -> Path:
    return OUT / f"targets_{kind}.parquet"


def targets(refresh: bool = False) -> pl.DataFrame:
    """Overnight non-2.02 8-Ks: one row per (filing, security)."""
    p = _path("8k")
    if p.exists() and not refresh:
        return pl.read_parquet(p)
    fl = _per_cik().filter(
        pl.col("form").is_in(["8-K", "8-K/A"])
        & pl.col("accepted").dt.year().is_between(*YEARS)
        & ~pl.col("items").fill_null("").str.contains("2.02", literal=True)
        & overnight(pl.col("accepted"))
    )
    out = (
        EK.in_window(fl, EK.cik_map())
        .select("security_id", "cik", "accn", "form", "items", "filed", "report", "accepted")
        .unique(["security_id", "accn"])
        .sort("accepted")
    )
    write_parquet_atomic(out, p)
    return out


def _events_path() -> Path:
    return config.DATA_DIR / "clean" / "sec" / "events.parquet"


def _offer_source() -> str:
    """What the offering list is made from: ``YEARS`` and the events table (size and time)."""
    st = _events_path().stat()
    return f"{YEARS}|{st.st_size}|{st.st_mtime_ns}"


def offering_targets(refresh: bool = False) -> pl.DataFrame:
    """The 424B prospectuses of ``YEARS``: one row per (filing, security). The list is made
    again when the events table it was made from has changed (``targets_offer.source`` beside
    it; a list without that note is made again too). It reads no filing: texts not fetched yet
    are left to ``download("offer")``."""
    p = _path("offer")
    note = p.with_suffix(".source")
    if p.exists() and not refresh:
        if not _events_path().exists():
            raise FileNotFoundError(f"{p} cannot be checked: no {_events_path()}")
        if note.exists() and note.read_text(encoding="utf-8") == _offer_source():
            return pl.read_parquet(p)
        log.warning("%s is older than the events table: making it again", p.name)
    source = _offer_source()
    ev = (
        pl.scan_parquet(_events_path())
        .filter(
            pl.col("event_type").is_in(["offering", "resale_offering"])
            & pl.col("filed").dt.year().is_between(*YEARS)
            & pl.col("accepted").is_not_null()
        )  # fmt: skip
        .select(
            "security_id", "cik", "accn", "form", "event_type", "note_program", "filed", "accepted"
        )  # fmt: skip
        .unique(["security_id", "accn"])
        .sort("accepted")
        .collect()
    )
    write_parquet_atomic(ev, p)
    note.write_text(source, encoding="utf-8")
    return ev


def offering_stamp() -> str:
    """Hash of the offering list and of which of its texts are on disk, for the names of the
    tables made from them. The list's content counts, not its time: a new events table with the
    same prospectuses gives the same stamp."""
    done = manifest("offer")
    h = hashlib.blake2b(digest_size=6)
    cols = ("security_id", "accn", "form", "event_type", "note_program", "filed", "accepted")
    for row in offering_targets().select(cols).sort("accn", "security_id").iter_rows():
        h.update(f"{row}|{row[1] in done}\n".encode())
    return h.hexdigest()


def late_targets(refresh: bool = False) -> pl.DataFrame:
    p = _path("nt")
    if p.exists() and not refresh:
        return pl.read_parquet(p)
    fl = _per_cik().filter(
        pl.col("form").is_in(["NT 10-K", "NT 10-Q", "NT 10-K/A", "NT 10-Q/A"])
        & pl.col("accepted").dt.year().is_between(*YEARS)
    )
    out = (
        EK.in_window(fl, EK.cik_map())
        .select("security_id", "cik", "accn", "form", "filed", "report", "accepted")
        .unique(["security_id", "accn"])
        .sort("accepted")
    )
    write_parquet_atomic(out, p)
    return out


TARGETS = {"8k": targets, "offer": offering_targets, "nt": late_targets}


# --------------------------------------------------------------------------- fetching


def raw_path(kind: str, accn: str, year: int) -> Path:
    return RAW / kind / str(year) / f"{accn}.json.gz"


def manifest_path(kind: str) -> Path:
    return RAW / f"manifest_{kind}.jsonl"


def manifest(kind: str) -> set[str]:
    return EK.manifest(manifest_path(kind))


def fetch_one(client, row: dict, kind: str) -> dict:
    """``eightk.fetch_one`` with this batch's own folder; prospectuses and notices keep only
    the head of the submission."""
    from veyra.sec.client import NotFound

    accn, cik = row["accn"], row["cik"]
    rec = {"accn": accn, "cik": cik}
    url = T.doc_url(cik, accn, f"{accn}.txt")
    try:
        body = client.get_bytes(url, EIGHTK_BYTES if kind == "8k" else HEAD_BYTES)
    except NotFound:
        return rec | {"status": "missing"}
    cut = kind == "8k" and len(body) >= EIGHTK_BYTES
    # a cut submission: close its last document so that its start is kept
    accepted, docs = T.split_submission(body + b"\n</TEXT>\n</DOCUMENT>\n" if cut else body)
    docs = EK._keep(docs) if kind == "8k" else head_docs(body, docs)
    if cut:
        rec["cut"] = True
    out = {"accn": accn, "cik": cik, "accepted_hdr": accepted, "docs": docs}
    write_json_gz(raw_path(kind, accn, row["filed"].year), out)
    return rec | {"status": "ok", "n_docs": len(docs), "bytes": len(body)}


def head_docs(body: bytes, docs: list[dict]) -> list[dict]:
    """The first document of a (possibly range-cut) submission: ``split_submission`` finds
    only complete ``<DOCUMENT>`` blocks, so a cut one is read from its ``<TEXT>`` tag."""
    if docs:
        return [d | {"body": (d.get("body") or "")[:HEAD_BYTES]} for d in docs[:1]]
    i = body.find(b"<TEXT>")
    if i < 0:
        return []
    m = re.search(rb"<TYPE>([^\r\n<]*)", body[:i])
    typ = m.group(1).strip().decode("latin-1") if m else None
    return [{"type": typ, "body": T._decode(body[i + 6 :])[:HEAD_BYTES]}]


def download(kind: str, workers: int = 6, max_rps: float = MAX_RPS, limit: int | None = None,
             accns: list[str] | None = None) -> dict:  # fmt: skip
    """Fetch the ``kind`` targets not yet in its manifest (``accns``: only these, in this
    order; else by acceptance time)."""
    from veyra.sec.client import SecClient

    t0 = time.monotonic()
    tg = TARGETS[kind]().unique("accn")
    done = manifest(kind)
    if accns is not None:
        pos = {a: i for i, a in enumerate(accns)}
        tg = (
            tg.filter(pl.col("accn").is_in(accns))
            .with_columns(pl.col("accn").replace_strict(pos, return_dtype=pl.Int64).alias("_o"))
            .sort("_o")
        )
    else:
        tg = tg.sort("accepted")
    rows = [r for r in tg.to_dicts() if r["accn"] not in done][:limit]
    log.info("%s: %d filings to fetch (%d done before)", kind, len(rows), len(done))
    stats = {"ok": 0, "missing": 0, "error": 0, "bytes": 0}
    lock = threading.Lock()
    mp = manifest_path(kind)
    mp.parent.mkdir(parents=True, exist_ok=True)
    with SecClient(max_rps=max_rps) as client, open(mp, "a", encoding="utf-8") as mf, \
            ThreadPoolExecutor(workers) as ex:  # fmt: skip
        futs = [ex.submit(fetch_one, client, r, kind) for r in rows]
        for i, f in enumerate(as_completed(futs), 1):
            try:
                rec = f.result()
            except Exception as e:  # noqa: BLE001 - keep going, a rerun retries it
                log.warning("%s: %s", kind, e)
                stats["error"] += 1
                continue
            with lock:
                mf.write(json.dumps(rec) + "\n")
                mf.flush()
            stats[rec["status"]] += 1
            stats["bytes"] += rec.get("bytes", 0)
            if i % 2000 == 0:
                log.info("%s: %d/%d in %.0fs %s", kind, i, len(rows), time.monotonic() - t0,
                         stats)  # fmt: skip
    stats["seconds"] = round(time.monotonic() - t0)
    stats["requests"] = len(rows)
    log.info("%s: done %s", kind, stats)
    return stats


def load_raw(kind: str, accn: str, year: int) -> dict | None:
    p = raw_path(kind, accn, year)
    if not p.exists():
        return None
    return json.loads(gzip.decompress(p.read_bytes()))


def cover_text(raw: dict, chars: int = 6000) -> str:
    """The cleaned start of a prospectus or notice (``jev.html_text`` of its first document)."""
    from veyra.news import jev

    if not raw or not raw.get("docs"):
        return ""
    return jev.html_text(raw["docs"][0].get("body") or "")[:chars]


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "download"
    if cmd == "download":
        kind = sys.argv[2] if len(sys.argv) > 2 else "8k"
        print(download(kind, limit=int(sys.argv[3]) if len(sys.argv) > 3 else None))
    elif cmd == "targets":
        for k, f in TARGETS.items():
            print(k, f(refresh=True).height)
    else:
        raise SystemExit(f"unknown command {cmd}")
