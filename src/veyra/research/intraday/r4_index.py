"""Changes in the S&P 500, 400 and 600 and the Nasdaq-100 read from headlines (F219, idea CF24). No text is kept.

The article bodies on disk hold almost none of these announcements, so only the headline is parsed: which company
joins or leaves which index. The date of the change isn't in it. ``trade`` is therefore the session within 12 of
the announcement with the largest closing auction, if at least 4 times its usual size (20 sessions): **found on the tape
afterwards**, although the public announcement stated it. Rules that use ``trade`` must say so.

``r4/index_changes.parquet``: security, ``side`` (+1 joins), ``index``, ``published`` (UTC), ``move`` (it also left
or joined a sister index within 3 days), ``trade``.
"""

from __future__ import annotations

import logging
import re
from collections import defaultdict

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)
BZ = config.DATA_DIR / "clean" / "benzinga"
OUT = config.DATA_DIR / "research" / "intraday" / "r4" / "index_changes.parquet"
IDX = re.compile(r"S&P\s*(?:Mid\s?Cap\s*)?(500|400|600|Mid\s?Cap|Small\s?Cap)(?:\s*(?:400|600))?|(Nasdaq[- ]?100)\b", re.I)
WORDS = r"(?i)\b(join\w*|add(?:ed|s|ing|ition)?|replac\w*|remov\w*|delet\w*|drop\w*|leav\w*|enter\w*|index changes?|mov\w+)\b"
IN = re.compile(r"\b(join\w*|added|addition|enter\w*|replac(?:e|es|ing)\b|inclu\w*|mov\w+ to|will be in)", re.I)
GONE = re.compile(r"\b(replaced|remov\w*|delet\w*|drop\w*|leav\w*|exit\w*|out of)", re.I)
SUFFIX = re.compile(r"[,.]|\b(inc|corp|corporation|co|company|companies|ltd|limited|plc|llc|lp|holdings?|group|the|n\.?v|s\.?a|trust|class [abc]|new|de|md)\b", re.I)


def short(name: str) -> str:
    return " ".join(SUFFIX.sub(" ", re.sub(r"/.*?/|\\.*", " ", name.replace("&amp;", "&"))).split()).lower()


def role(title: str, a: int, b: int, last: tuple[int, int, int] | None) -> int:
    """+1 joins, -1 leaves, 0 unclear, for the company at ``a:b``; ``last``: the one before it (start, end, role)."""
    pre, post = title[:a], title[b:]
    if last and re.fullmatch(r"\s*(\([^)]*\))?\s*(,|and|&|, and|/)\s*(shares of )?", title[last[1] : a], re.I):
        return last[2]
    if re.search(r"replaced (in .{0,25})?(by|with)\s+(\w+\s+)?$", pre, re.I):
        return 1
    if re.search(r"(replac(e|es|ing)|remov(e|es|ing)|delet(e|es|ing)|drop(s|ping)?|deletion of|removal of)[: ]+(\w+\s+)?$", pre, re.I):
        return -1
    if re.search(r"(add(s|ing)?|addition of|replaces? .{0,40} with|joining .{0,25} (is|are))[: ]+(\w+\s+)?$", pre, re.I):
        return 1
    i, o = IN.search(post[:70]), GONE.search(post[:70])
    if i and (not o or i.start() <= o.start()):
        return 1
    return -1 if o else 0


def parse() -> pl.DataFrame:
    n = pl.scan_parquet(BZ / "news.parquet").filter(
        pl.col("published").dt.year().is_between(2011, 2021), pl.col("title").str.contains(WORDS),
        pl.col("title").str.contains(r"(?i)S&P\s*(500|400|600|Mid\s?Cap|Small\s?Cap)|Nasdaq[- ]?100")).select("id", "published", "title").collect().sort("published")  # fmt: skip
    tick = pl.scan_parquet(BZ / "news_tickers.parquet").filter(pl.col("id").is_in(n["id"].to_list()), pl.col("n_tickers") <= 12).select("id", "ticker", "security_id").collect()
    tags = defaultdict(list)
    for i, t, s in tick.drop_nulls().iter_rows():
        tags[i].append((t, s))
    c = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet")
    names, spell = {}, []
    for s, f, e, v in c.select("security_id", "first", "last", "names").iter_rows():
        k = {short(x) for x in v or []} - {""}
        names.setdefault(s, set()).update(k)
        spell += [(x, s, f, e) for x in k if len(x) >= 6 and (" " in x or len(x) >= 8)]
    by = defaultdict(list)
    for x, s, f, e in spell:
        by[x.split()[0]].append((x, s, f, e))
    rows = []
    for i, ts, title in n.iter_rows():
        hits = {}
        for t, s in tags[i]:
            keys = [re.escape(x) for x in names.get(s, ())]
            keys += [re.escape(x.split()[0]) for x in names.get(s, ()) if len(x.split()[0]) >= 3]
            m = re.search(r"\b(" + "|".join(keys) + r")\b", title, re.I) if keys else None
            m = m or re.search(r"\b" + re.escape(t) + r"\b", title)
            if m:
                hits[s] = (m.start(), m.end())
        low = title.lower()
        for w in set(re.findall(r"[\w&'-]+", low)):
            for x, s, f, e in by.get(w, ()):
                p = low.find(x)
                if s not in hits and p >= 0 and f <= ts.date() and (e is None or (ts.date() - e).days < 60) and not low[p + len(x) : p + len(x) + 1].isalnum() \
                        and not any(a < p + len(x) and p < b for a, b in hits.values()):
                    hits[s] = (p, p + len(x))
        ix = [(m.start(), m.group(1) or "100") for m in IDX.finditer(title)]
        last = None
        for s, (a, b) in sorted(hits.items(), key=lambda q: q[1]):
            r = role(title, a, b, last)
            last = (a, b, r)
            k = [v for p, v in ix if p >= b] or [v for p, v in ix if p < a][-1:]
            if r and k:
                v = k[0].lower()
                v = "400" if v.startswith("mid") else "600" if v.startswith("small") else v
                rows.append((s, r, v, ts))
    d = pl.DataFrame(rows, schema=["security_id", "side", "index", "published"], orient="row").sort("published")
    # the first report of each change; repeats within 45 days are comment
    keep, seen = [], {}
    for s, r, v, ts in d.iter_rows():
        q = seen.get((s, r, v))
        keep.append(q is None or (ts - q).days > 45)
        seen[(s, r, v)] = ts
    d = d.filter(pl.Series(keep))
    o = d.select("security_id", other=-pl.col("side"), at="published")
    m = d.with_row_index("i").join(o, on="security_id").filter(pl.col("side") == pl.col("other"), (pl.col("published") - pl.col("at")).abs() < pl.duration(days=4))["i"].unique()
    return d.with_row_index("i").with_columns(move=pl.col("i").is_in(m.to_list())).drop("i")


def tape(d: pl.DataFrame) -> pl.DataFrame:
    """Adds ``trade`` (see the head of the file)."""
    from . import r3
    from .rules import _calx as X

    d = d.with_row_index("i")
    use = d["security_id"].unique().to_list()
    v = pl.concat([
        pl.scan_parquet(r3.R.days_path(y)).filter(pl.col("security_id").is_in(use))
        .select("security_id", "date", m=pl.col("close_vol").cast(pl.Float64) / pl.col("close_vol20").cast(pl.Float64)).collect()
        for y in range(2012, 2022)
    ]).filter(pl.col("m").is_finite())  # fmt: skip
    s = X.sessions()
    et = d["published"].dt.convert_time_zone("America/New_York").dt.replace_time_zone(None).to_numpy().astype("M8[us]")
    # the first session whose close comes after the headline, and the 11 after it
    a = np.searchsorted(s.astype("M8[us]") + np.timedelta64(15 * 60 + 50, "m"), et)
    v = v.with_columns(s=pl.Series(np.searchsorted(s, v["date"].to_numpy().astype(s.dtype)).astype(np.int64)))
    x = d.select("i", "security_id", a=pl.Series(a.astype(np.int64))).join(v, on="security_id")
    x = x.filter(pl.col("s").is_between(pl.col("a"), pl.col("a") + 11), pl.col("m") >= 4)
    x = x.sort("m", descending=True).unique("i", keep="first", maintain_order=True)
    return d.join(x.select("i", trade="date", size="m"), on="i", how="left").drop("i")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    d = tape(parse())
    write_parquet_atomic(d, OUT)
    log.info("%d changes, %d with a day on the tape", d.height, d["trade"].is_not_null().sum())
