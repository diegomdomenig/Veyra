"""Company identifiers to mask before sending news to Jev.

Step 1 (``mine``) runs locally. For every universe company it collects the capitalised
words and phrases that show up in its own Benzinga articles (title, teaser, first
``BODY_HEAD`` characters of the body). A string becomes a candidate when it is frequent
there and concentrated on that company: short forms, misspellings, former names, brands
and executives all surface this way.

Step 2 is a review: Claude subagents read ``candidates/batch_*.jsonl`` and write
``reviewed/batch_*.jsonl`` with the strings that identify each company. ``load`` merges the
reviewed strings into ``security_id -> [(string, kind, case_sensitive)]`` for ``jev.anonymise``.
"""

from __future__ import annotations

import json
import logging
import math

import numpy as np
import polars as pl

from veyra import config
from veyra.news import jev

log = logging.getLogger(__name__)

ROOT = config.DATA_DIR / "research" / "news_jev" / "aliases"
BODY_HEAD = 1200
YEARS = range(2012, config.SEALED_END.year + 1)  # the in-sample years
MIN_DF, MIN_SHARE, MIN_CONC, TOP = 3, 0.01, 0.25, 60

_WORD = r"[A-Z][A-Za-z0-9&'\.\-]*[A-Za-z0-9]|[A-Z]"
_SEQ = rf"(?:{_WORD})(?:\s+(?:of|de|and|&|the)?\s*(?:{_WORD})){{0,4}}"
_STRIP = r"<[^>]+>|&[a-z]+;|&#\d+;"


def _universe() -> pl.Series:
    from veyra.research import panel as P

    p = P.cached()
    d = np.asarray(p.dates).astype("datetime64[D]")
    rows = (d >= np.datetime64(P.IS_START)) & (d <= np.datetime64(P.IS_END))
    ever = p.member[rows].any(axis=0)
    return pl.Series("security_id", np.asarray(p.ids)[ever])


def _year(y: int, uni: pl.Series) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    nt = (pl.scan_parquet(jev.BZ / "news_tickers.parquet")
          .filter(pl.col("security_id").is_in(uni.implode()) & (pl.col("n_tickers") <= 2)
                  & (pl.col("published").dt.year() == y))
          .select("id", "security_id").unique().collect())  # fmt: skip
    ids = nt["id"].unique()
    art = (pl.scan_parquet(jev.BZ / "news.parquet").filter(pl.col("id").is_in(ids.implode()))
           .select("id", "title", "teaser").collect())  # fmt: skip
    bf = jev.BZ / "news_body" / f"{y}.parquet"
    if bf.exists():
        body = (pl.scan_parquet(bf).filter(pl.col("id").is_in(ids.implode()))
                .select("id", pl.col("body").str.replace_all(_STRIP, " ").str.slice(0, BODY_HEAD))
                .collect().unique("id"))  # fmt: skip
        art = art.join(body, on="id", how="left")
    else:
        art = art.with_columns(pl.lit("").alias("body"))
    text = pl.concat_str([pl.col("title").fill_null(""),
                          pl.col("teaser").fill_null("").str.replace_all(_STRIP, " "),
                          pl.col("body").fill_null("")], separator=" . ")  # fmt: skip
    seqs = (art.select("id", text.str.extract_all(_SEQ).alias("c")).explode("c")
            .drop_nulls().with_columns(pl.col("c").str.strip_chars(" .-'")))  # fmt: skip
    words = seqs.select("id", pl.col("c").str.split(" ")).explode("c")
    cands = pl.concat([seqs, words]).filter(pl.col("c").str.len_chars() >= 2).unique()
    df_all = cands.group_by("c").agg(pl.len().alias("df_all"))
    df_sid = cands.join(nt, on="id").group_by("security_id", "c").agg(pl.len().alias("df"))
    n_sid = nt.group_by("security_id").agg(pl.len().alias("n"))
    return df_sid, df_all, n_sid


def mine(n_batches: int = 6) -> pl.DataFrame:
    uni = _universe()
    parts = [_year(y, uni) for y in YEARS]
    for y, (a, _, _) in zip(YEARS, parts, strict=True):
        log.info("mined %d: %d (company, string) pairs", y, a.height)
    df_sid = pl.concat([p[0] for p in parts]).group_by("security_id", "c").agg(pl.col("df").sum())
    df_all = pl.concat([p[1] for p in parts]).group_by("c").agg(pl.col("df_all").sum())
    n_sid = pl.concat([p[2] for p in parts]).group_by("security_id").agg(pl.col("n").sum())
    c = (df_sid.join(df_all, on="c").join(n_sid, on="security_id")
         .with_columns((pl.col("df") / pl.col("df_all")).alias("conc"),
                       (pl.col("df") / pl.col("n")).alias("share"))
         .filter((pl.col("df") >= MIN_DF) & (pl.col("share") >= MIN_SHARE)
                 & (pl.col("conc") >= MIN_CONC))
         .sort("security_id", "df", descending=[False, True])
         .group_by("security_id", maintain_order=True).head(TOP))  # fmt: skip
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    meta = (tm.filter(pl.col("security_id").is_in(uni.implode()))
            .group_by("security_id").agg(pl.col("ticker").unique().alias("tickers"),
                                         pl.col("name").drop_nulls().unique().alias("names")))  # fmt: skip
    from veyra.research.alphas.rx._comp_build import ALIASES  # the competitor builder's aliases

    al = pl.read_parquet(ALIASES).filter(~pl.col("banned"))
    al = al.group_by("security_id").agg(pl.col("alias").unique().alias("aliases"))
    cand = c.group_by("security_id", maintain_order=True).agg(
        pl.struct(pl.col("c").alias("s"), "df", pl.col("conc").round(2)).alias("candidates")
    )
    out = (meta.join(n_sid, on="security_id", how="inner").join(al, on="security_id", how="left")
           .join(cand, on="security_id", how="left").sort("n", descending=True))  # fmt: skip
    (ROOT / "candidates").mkdir(parents=True, exist_ok=True)
    rows = out.to_dicts()
    per = math.ceil(len(rows) / n_batches)
    for k in range(n_batches):
        with open(ROOT / "candidates" / f"batch_{k}.jsonl", "w", encoding="utf-8") as f:
            for r in rows[k::n_batches]:  # interleaved: each batch gets big and small names
                r["aliases"] = r.get("aliases") or []
                r["candidates"] = r.get("candidates") or []
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    log.info("%d companies in %d batches of ~%d", len(rows), n_batches, per)
    return out


def load() -> dict[str, list[tuple[str, str, bool]]]:
    """security_id -> [(string, kind, case_sensitive)] from the reviewed batches."""
    out: dict[str, list[tuple[str, str, bool]]] = {}
    for f in sorted((ROOT / "reviewed").glob("batch_*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            out.setdefault(str(r["security_id"]), []).extend(
                (m["s"], m.get("type", "name"), bool(m.get("case_sensitive", False)))
                for m in r.get("mask", [])
                if m.get("s")
            )
    return out
