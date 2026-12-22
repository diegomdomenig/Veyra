"""Result figures and the estimate quoted next to them in the same headline (``r4/headline_numbers.parquet``).

One row per article (at most two tickers) and figure, 2011-2021; no text is kept. ``what``: ``eps`` / ``rev``
(the quarter reported), ``geps`` / ``grev`` (what the company expects). ``a``: the figure (the middle of a
range), ``b``: the estimate in the headline, ``cmp``: ``est``, ``inline`` (said to be in line, ``b`` = ``a``
if none is given), ``nc`` (flagged as not comparable), ``yoy`` (``b`` is last year's figure) or empty. ``fy``: about
a full year; ``word``: +1 raises, -1 lowers. Unlike the vendor's earnings table, whose estimate is the latest version, these are the
numbers of that minute. Articles revised more than half an hour later are left out."""

from __future__ import annotations

import logging
import re
from datetime import date

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r4_calls

log = logging.getLogger(__name__)

OUT = r4_calls.ROOT / "headline_numbers.parquet"
BZ = config.DATA_DIR / "clean" / "benzinga"

_N = r"[(\-]{0,2}\s?\$?\s?[(\-]{0,2}\$?\d[\d,]*(?:\.\d+)?|[(\-]{0,2}\$?[(\-]{0,2}\.\d+"
_U = r"(?:\s?(?:billion|million|thousand|bln|mln|mil|bn|mm|[bmk])\b)?"
NUM = re.compile(rf"(?:{_N}){_U}\)?(?!\s?%|\d|q\b)", re.I)
METRIC = re.compile(r"\b(?:(eps|ffo|earnings per share|loss per share)|(sales|revenues?|revs?))\b", re.I)
GUIDE = re.compile(r"\b(sees|seeing|guidance|expects|outlook|raises|raised|lowers|lowered|cuts|narrows|"
                   r"reaffirms|affirms|reiterates|guides|boosts|projects|forecasts)\b", re.I)  # fmt: skip
UP = re.compile(r"\b(raises|raised|boosts|increases)\b", re.I)
DOWN = re.compile(r"\b(lowers|lowered|cuts|reduces)\b", re.I)
EST = re.compile(r"\b(est|ests|estimates?|consensus|expectations?|street)\b", re.I)
NC = re.compile(r"not\s+(?:be\s+)?compar", re.I)
IN = re.compile(r"\bin[\s-]?line\b|\bmeets\b|\bmatches\b", re.I)
YOY = re.compile(r"\byoy\b|same (?:qtr|quarter|period)|last year|prior[\s-]year|year[\s-]ago|\bin same\b|year over year", re.I)
FY = re.compile(r"\bfy\b|\bfy\s?'?\d\d|full[\s-]?year|\b20\d\d\b|fiscal year", re.I)
MULT = {"b": 1e9, "m": 1e6, "k": 1e3, "t": 1e3}


def value(s: str) -> float:
    s = s.strip()
    d = re.search(r"\d[\d,]*(?:\.\d+)?|\.\d+", s)
    v = float(d[0].replace(",", ""))
    u = re.search(r"([a-z])[a-z]*\)?$", s.lower())
    v *= MULT.get(u[1], 1.0) if u else 1.0
    head = s[: d.start()]
    return -v if "-" in head or "(" in head else v


def _numbers(s: str) -> list[tuple[int, int, float]]:
    """Figures of a clause with their span, ranges as their middle."""
    raw = [(m.start(), m.end(), m[0]) for m in NUM.finditer(s)]
    out, i = [], 0
    while i < len(raw):
        a, z, x = raw[i]
        v = value(x)
        if i + 1 < len(raw):
            a2, z2, y = raw[i + 1]
            gap = s[z:a2]
            dash = y.lstrip().startswith("-") and not gap.strip()
            if dash or re.fullmatch(r"\s*(?:-|to|\u2013)\s*", gap):
                w = value(y.lstrip()[1:] if dash else y)
                if abs(v) < 1e5 <= abs(w) and not re.search(r"[a-z]\)?$", x.lower()):
                    v *= w and 10 ** (3 * round(len(str(int(abs(w)))) // 3 - 1)) or 1  # "$1.1-$1.2B"
                    v = v if 0.2 < abs(v / w) < 5 else (value(x) * 1e9 if abs(w) >= 1e9 else value(x) * 1e6)
                out.append((a, z2, (v + w) / 2))
                i += 2
                continue
        out.append((a, z, v))
        i += 1
    return out


def clause(s: str, guide: bool) -> dict | None:
    """The figure and what it is compared with, from the text after ``EPS`` or ``sales``."""
    n = _numbers(s)
    if guide and len(n) >= 2 and re.search(r"\bfrom\b", s[: n[0][0]], re.I) and re.search(r"\bto\b", s[n[0][1] : n[1][0]]):
        n = n[1:]
    if not n:
        return None
    a = n[0][2]
    r = {"a": a, "b": None, "cmp": ""}
    rest = s[n[0][1] :]
    if NC.search(rest):
        r["cmp"], r["b"] = "nc", n[1][2] if len(n) > 1 else None
    elif len(n) > 1 and EST.search(s[n[0][1] : n[1][1] + 14]) and not YOY.search(s[n[0][1] : n[1][1] + 6]):
        r["cmp"], r["b"] = "est", n[1][2]
    elif IN.search(rest[:25]):
        r["cmp"], r["b"] = "inline", a
    elif len(n) > 1 and (YOY.search(rest) or re.search(r"\bfrom\b", s[n[0][1] : n[1][0]], re.I)):
        r["cmp"], r["b"] = "yoy", n[1][2]
    return r


def parse(title: str) -> list[dict]:
    ms = list(METRIC.finditer(title))
    if not ms:
        return []
    out, seen = [], set()
    for i, m in enumerate(ms):
        s = title[m.end() : ms[i + 1].start() if i + 1 < len(ms) else len(title)]
        before = title[: m.start()]
        g = list(GUIDE.finditer(before))
        guide = bool(g) or bool(re.match(r"\s*(guidance|outlook|forecast)", s, re.I))
        r = clause(s, guide)
        if r is None:
            continue
        what = ("g" if guide else "") + ("eps" if m[1] else "rev")
        big = abs(r["a"]) > 500
        if (what.endswith("eps") and big) or (what.endswith("rev") and not abs(r["a"]) >= 1e4):
            continue
        if what in seen:
            continue
        seen.add(what)
        near = title[g[-1].start() : m.end()] if g else title[: m.end()]
        w = title[g[0].start() :] if g else ""
        out.append({"what": what, **r, "fy": bool(FY.search(near)),
                    "word": 1 if UP.search(w) else -1 if DOWN.search(w) else 0})  # fmt: skip
    return out


def build() -> None:
    win = pl.col("published").dt.date().is_between(date(2010, 12, 25), date(2021, 12, 31))
    late = (pl.col("last_updated") - pl.col("published")) > pl.duration(minutes=30)
    a = pl.scan_parquet(BZ / "news.parquet").filter(
        win & pl.col("title").str.contains(r"(?i)\beps\b|\bffo\b|sales|revenue|per share")).filter(
        ~late.fill_null(False)).select("id", "title").collect()  # fmt: skip
    t = pl.scan_parquet(BZ / "news_tickers.parquet").filter(
        win & pl.col("security_id").is_not_null() & (pl.col("n_tickers") <= 2)).select(
        "id", "security_id", ts="published").unique(["id", "security_id"]).collect()  # fmt: skip
    a = a.join(t.select("id").unique(), on="id", how="semi")
    rows = [{"id": i, **r} for i, s in a.iter_rows() for r in parse(s or "")]
    x = pl.DataFrame(rows, schema_overrides={"a": pl.Float64, "b": pl.Float64}, infer_schema_length=None)
    x = x.join(t, on="id").sort("ts", "security_id", "what")
    write_parquet_atomic(x, OUT)
    log.info("headline numbers: %d articles read, %d figures", a.height, x.height)
    for r in x.group_by("what", "cmp").len().sort("what", "cmp").rows():
        log.info("%s", r)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
