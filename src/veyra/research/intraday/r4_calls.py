"""When each results call starts, from the text of the release (``r4/call_clock.parquet``).

One row per 8-K with item 2.02 and a release text, 2011-2023, and security. No text is kept.

- ``start``: New York wall-clock time of the call, from the first time of day that follows words for a
  call or webcast and is not a replay's. ``zone``: ``E`` / ``C`` / ``M`` / ``P`` as printed, empty if none
  is (taken as New York; rules leave these out). ``day_from``: ``date`` (a date next to the time),
  ``word`` (today, tomorrow), whichever is nearer, or ``guess`` (the first such time after the filing).
- ``known``: when the text was public: the filing's acceptance or, where the results were in the news
  up to three days earlier, that minute (the filing's exhibit is the press release). ``filed_first``: the
  8-K itself was accepted before the call.
- ``call``: whether the text speaks of a call at all; ``before``: how many of the security's last four
  releases did, and ``had``: how many there were.
"""

from __future__ import annotations

import gzip
import html
import json
import logging
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from itertools import chain

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

ROOT = config.DATA_DIR / "research" / "intraday" / "r4"
OUT = ROOT / "call_clock.parquet"
SEC = config.DATA_DIR / "clean" / "sec"
YEARS = range(2011, config.RESEARCH_END.year + 1)

_ZONE = (r"eastern|new\s?york|e\.?[sd]?\.?t\b|central|c\.?[sd]?\.?t\b|mountain|m\.?[sd]?\.?t\b|"
         r"pacific|p\.?[sd]?\.?t\b")  # fmt: skip
CLOCK = re.compile(
    r"(?:\b(\d{1,2})(?:[:.](\d\d))?\s?([ap])\.?\s?m\b\.?|\b(12:00\s)?(noon)\b)"
    rf"(?:[\s,(\[]{{0,3}}(?:u\.?s\.?\s*)?({_ZONE}))?", re.I)  # fmt: skip
CALL = re.compile(r"conference[\s-]call|webcast|teleconference|earnings call|investor call|"
                  r"\bcall\b|simulcast", re.I)  # fmt: skip
ANYCALL = re.compile(r"conference[\s-]+call|webcast|teleconference|earnings\s+call|investor\s+call|"
                     r"dial[\s-]?in|audio\s+presentation", re.I)  # fmt: skip
REPLAY = re.compile(r"replay|re-?broadcast|playback|archiv|recording|until|through|expire|"
                    r"\bended\b|office hours|between|available (?:from|for|beginning|starting|after)", re.I)  # fmt: skip
MONTH = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
DATE = re.compile(
    r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?\b",
    re.I,
)
SHIFT = {"e": 0, "n": 0, "c": 60, "m": 120, "p": 180}


def clock(text: str) -> tuple[int, str, int, int] | None:
    """Minutes after midnight in New York, zone letter and the span of the call's time."""
    for m in CLOCK.finditer(text):
        a = text[max(m.start() - 260, 0) : m.start()]
        if not CALL.search(a) or REPLAY.search(a[-90:]):
            continue
        if m[5]:
            h, mn = 12, 0
        else:
            h, mn = int(m[1]), int(m[2] or 0)
            if not 1 <= h <= 12 or mn > 59:
                continue
            h = h % 12 + (12 if m[3].lower() == "p" else 0)
        z = (m[6] or "")[:1].lower()
        t = h * 60 + mn + SHIFT.get(z, 0)
        if 6 * 60 <= t <= 21 * 60:
            return t, {"n": "E"}.get(z, z.upper()), m.start(), m.end()
    return None


WORD = re.compile(r"\b(tomorrow)\b|\btoday\b|this (?:morning|afternoon|evening)|same day", re.I)


def _day(text: str, a: int, z: int, filed: datetime, t: int) -> tuple[date, str]:
    near = text[max(a - 200, 0) : z + 150]
    at, best = min(a, 200), []
    for m in DATE.finditer(near):
        for y in (filed.year, filed.year + 1):
            try:
                d = date(y, MONTH.index(m[1].lower()[:3]) + 1, int(m[2]))
            except ValueError:
                continue
            if -3 <= (d - filed.date()).days <= 60:
                best.append((abs(m.start() - at), d, "date"))
    for m in WORD.finditer(near):
        best.append((abs(m.start() - at), filed.date() + timedelta(days=bool(m[1])), "word"))
    if best:
        return min(best)[1:]
    d = filed.date() + timedelta(days=0 if t > filed.hour * 60 + filed.minute else 1)
    while d.weekday() > 4:
        d += timedelta(days=1)
    return d, "guess"


def parse(year: int) -> pl.DataFrame:
    x = pl.read_parquet(SEC / "text" / "sections" / f"year={year}" / "8-K.parquet",
                        columns=["cik", "accn", "accepted", "text"])  # fmt: skip
    ny = x["accepted"].dt.convert_time_zone("America/New_York").dt.replace_time_zone(None)
    rows = []
    for cik, accn, acc, f, text in zip(
        x["cik"], x["accn"], x["accepted"], ny, x["text"], strict=True
    ):
        text = text or ""
        r = {"cik": cik, "accn": accn, "accepted": acc, "filed_ny": f, "words": len(text) // 6,
             "call": bool(ANYCALL.search(text)), "start": None, "zone": "", "day_from": ""}  # fmt: skip
        c = clock(text)
        if c:
            d, how = _day(text, c[2], c[3], f, c[0])
            r |= {"start": datetime(d.year, d.month, d.day) + timedelta(minutes=c[0]), "zone": c[1],
                  "day_from": how, "call": True}  # fmt: skip
        rows.append(r)
    return pl.DataFrame(
        rows, schema_overrides={"start": pl.Datetime("us"), "filed_ny": pl.Datetime("us")}
    )


def build() -> None:
    x = pl.concat([parse(y) for y in YEARS]).filter(pl.col("words") > 100)
    c = pl.read_parquet(SEC / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    day = pl.col("filed_ny").dt.date()
    x = x.join(c, on="cik").filter(day.is_between(
        pl.col("first") - pl.duration(days=400), pl.col("last") + pl.duration(days=100)))  # fmt: skip
    x = x.unique(["security_id", "accn"]).drop("first", "last").sort("security_id", "accepted")
    # the news of the results, up to three days before the filing
    e = pl.scan_parquet(R.ROOT / "events.parquet").filter(
        (pl.col("kind") == "release") & (pl.col("session") <= date(YEARS[-1], 12, 31))).select(
        "security_id", news=pl.col("session").cast(pl.Datetime("us"))
        + pl.duration(minutes=pl.lit(570, pl.Int64) + pl.col("t").cast(pl.Int64))).collect().sort("news")  # fmt: skip
    x = x.with_columns(
        filing=pl.col("filed_ny").dt.offset_by("1m").dt.truncate("1m").dt.offset_by("1m")
    )
    x = x.sort("filing").join_asof(e, left_on="filing", right_on="news", by="security_id",
                                   tolerance="3d", check_sortedness=False)  # fmt: skip
    x = x.with_columns(known=pl.min_horizontal("filing", "news"),
                       filed_first=(pl.col("filing") < pl.col("start")).fill_null(False))  # fmt: skip
    # one release per quarter for the habit
    x = x.sort("security_id", "accepted")
    n = pl.col("call").cast(pl.Int32)
    x = x.with_columns(
        before=n.shift(1).rolling_sum(4, min_samples=1).over("security_id").fill_null(0),
        had=n.is_not_null().cast(pl.Int32).shift(1).rolling_sum(4, min_samples=1).over("security_id").fill_null(0),
    )  # fmt: skip
    ROOT.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(x.drop("accepted", "words"), OUT)
    log.info("calls: %d rows, %d with a time", x.height, x["start"].count())


OTHER = ROOT / "other_calls.parquet"
RAW = config.DATA_DIR / "raw" / "sec"


def _plain(body: str) -> str:
    x = re.sub(r"<(?:br|/p|/div|/tr|/td)[^>]*>", " ", body, flags=re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x)))


def build_other() -> None:
    """``r4/other_calls.parquet``: 8-Ks without item 2.02 of the firms whose 8-K text is on disk (about 1,900,
    2012-2021), whether they invite to a call or webcast and when it starts."""
    f = pl.scan_parquet(SEC / "filings.parquet").filter(
        (pl.col("form") == "8-K") & pl.col("accepted").is_not_null()
        & pl.col("filed").is_between(date(2012, 1, 1), date(2021, 12, 31))).select(
        "cik", "accn", "accepted", "items").collect().unique("accn")  # fmt: skip
    f = f.filter(~pl.col("items").fill_null("").str.contains("2.02", literal=True))
    f = f.with_columns(
        ny=pl.col("accepted").dt.convert_time_zone("America/New_York").dt.replace_time_zone(None)
    )
    known = {a: (c, n, i) for a, c, n, i in f.select("accn", "cik", "ny", "items").iter_rows()}
    look = re.compile(rb"conference|webcast|[^a-z]call[^a-z]", re.I)

    def read(p):
        raw = gzip.decompress(p.read_bytes())
        return p.name[:20], raw if look.search(raw) else None  # most filings speak of no call

    rows = []
    for year in range(2012, 2022):
        dirs = (RAW / "eightk" / str(year), RAW / "eightk_overnight" / "8k" / str(year))
        files = [p for d in dirs for p in sorted(d.glob("*.json.gz")) if p.name[:20] in known]
        with ThreadPoolExecutor(12) as pool:
            chunks = (pool.map(read, files[i : i + 400]) for i in range(0, len(files), 400))
            for accn, raw in chain.from_iterable(chunks):  # by parts: the texts take memory
                cik, ny, items = known[accn]
                r = {"cik": cik, "accn": accn, "filed_ny": ny, "items": items or "", "call": False,
                     "start": None, "zone": "", "day_from": ""}  # fmt: skip
                if raw is not None:
                    text = _plain(" ".join(q["body"] or "" for q in json.loads(raw)["docs"]))
                    r["call"] = bool(ANYCALL.search(text))
                    c = clock(text) if r["call"] else None
                    if c:
                        day, how = _day(text, c[2], c[3], ny, c[0])
                        r |= {"start": datetime(day.year, day.month, day.day) + timedelta(minutes=c[0]),
                              "zone": c[1], "day_from": how}  # fmt: skip
                rows.append(r)
        log.info("other 8-Ks %d: %d read", year, len(rows))
    x = pl.DataFrame(
        rows, schema_overrides={"start": pl.Datetime("us"), "filed_ny": pl.Datetime("us")}
    )
    write_parquet_atomic(x.unique("accn"), OTHER)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if "other" in sys.argv:
        build_other()
    else:
        build()
