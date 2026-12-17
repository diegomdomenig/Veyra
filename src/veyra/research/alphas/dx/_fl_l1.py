"""Analyst co-action graph for L1 (``dx/fl_flow.py``): which stocks one broker acts on the
same day, recovered from Benzinga analyst-rating items (metadata only).

**Broker parser.** An analyst-rating item's title opens with the broker's name followed by
an action verb (upgrades, downgrades, maintains, initiates, ...). :func:`broker_actions`
extracts that leading name with one regular expression and normalises it (lower case,
punctuation and corporate suffixes dropped, a small alias table for the common spellings of
the same firm). Only items in Benzinga's "analyst ratings" channel that tag one or two
tickers are used; no text leaves this module, only (broker, security, known session).

**Graph.** At each month end m, over the items known in the trailing 24 months: per broker
and session, the set of names it acted on, dropping broker-sessions with more than 15 names
(market-wide target resets); edge weight between i and j = the number of broker-sessions
acting on both / sqrt(n_i n_j) (n = the names' action counts in the window). Usable from the
session after m (``relations.from_edges``, top 10 neighbours).
"""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research.alphas.dx import _fl_data as D

NEWS = config.DATA_DIR / "clean" / "benzinga" / "news.parquet"
NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"

VERBS = ("Upgrades|Downgrades|Maintains|Initiates|Reiterates|Raises|Lowers|Assumes|Resumes|"
         "Reinstates|Boosts|Cuts|Reaffirms|Starts|Upgraded|Downgraded|Initiated|Reiterated|"
         "Lifts|Trims")  # fmt: skip
PAT = rf"^([A-Z][A-Za-z0-9&.,' \-]{{1,45}}?)\s+(?:{VERBS})\b"

SUFFIXES = ("securities", "capital markets", "capital", "and company", "company", "co",
            "group", "research", "markets", "partners", "llc", "inc", "ltd", "equity",
            "financial", "and co")  # fmt: skip
ALIASES = {
    "jp morgan": "jpmorgan", "j p morgan": "jpmorgan", "jpmorgan chase": "jpmorgan",
    "citigroup": "citi", "bank of america": "bofa", "bofa": "bofa", "bofa merrill lynch": "bofa",
    "bank of america merrill lynch": "bofa", "merrill lynch": "bofa", "baml": "bofa",
    "b of a": "bofa", "bofa merrill": "bofa",
    "piperjaffray": "piper", "piper jaffray": "piper", "piper sandler": "piper",
    "evercore isi": "evercore", "isi": "evercore", "evercore": "evercore",
    "canaccord genuity": "canaccord", "suntrust robinson humphrey": "suntrust",
    "rbc": "rbc", "bmo": "bmo", "stifel nicolaus": "stifel", "keybanc": "keybanc",
    "key banc": "keybanc", "sterne agee crt": "sterne agee", "wells fargo": "wells fargo",
    "deutsche": "deutsche bank", "credit suisse": "credit suisse", "cs": "credit suisse",
    "morgan stanley": "morgan stanley", "goldman": "goldman sachs", "da davidson": "da davidson",
    "d a davidson": "da davidson", "b riley": "b riley", "b riley fbr": "b riley",
    "fbr": "fbr", "cowen": "cowen", "cowen and": "cowen", "wunderlich": "wunderlich",
    "ubs": "ubs", "bernstein": "bernstein", "sanford c bernstein": "bernstein",
}  # fmt: skip


def normalise(name: str) -> str:
    s = name.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    changed = True
    while changed:
        changed = False
        for suf in SUFFIXES:
            if s.endswith(" " + suf):
                s = s[: -len(suf) - 1].strip()
                changed = True
    s = s.removesuffix(" and").strip()
    return ALIASES.get(s, s)


def broker_actions(last: date = P.DEV_END) -> pl.DataFrame:
    """(broker, security_id, known) per analyst-rating item tagging 1-2 mapped securities."""
    items = (
        pl.scan_parquet(NEWS)
        .filter(
            pl.col("channels").list.contains("analyst ratings")
            & (pl.col("n_tickers") <= 2)
            & (pl.col("known") <= last)
        )  # fmt: skip
        .select("id", pl.col("title").str.extract(PAT, 1).alias("raw"))
        .filter(pl.col("raw").is_not_null())
        .collect()
    )
    names = items["raw"].unique().to_list()
    m = pl.DataFrame({"raw": names, "broker": [normalise(n) for n in names]})
    items = items.join(m, on="raw").select("id", "broker")
    tk = (
        pl.scan_parquet(NEWS_TICKERS)
        .filter(pl.col("security_id").is_not_null())
        .select("id", "security_id", "known")
        .collect()
    )
    return items.join(tk, on="id").select("broker", "security_id", "known").unique()


def monthly_edges(acts: pl.DataFrame, months: int = 24, max_names: int = 15,
                  first: date = date(2010, 1, 31), last: date = P.LAST_MONTH_END
                  ) -> pl.DataFrame:  # fmt: skip
    """Edge tables (src_id, dst_id, weight, period, known) at every month end."""
    from veyra.links import common

    acts = acts.with_columns(pl.col("known").cast(pl.Date))
    bs = acts.group_by("broker", "known").agg(pl.col("security_id"), pl.len().alias("n"))
    bs = bs.filter((pl.col("n") >= 2) & (pl.col("n") <= max_names))
    ends = pl.date_range(first, last, "1mo", eager=True).dt.month_end().to_list()
    out = []
    for m in ends:
        lo = date(m.year - months // 12, m.month, 1)
        win = bs.filter((pl.col("known") <= m) & (pl.col("known") >= lo))
        if win.height == 0:
            continue
        a = acts.filter((pl.col("known") <= m) & (pl.col("known") >= lo))
        n = a.group_by("security_id").agg(pl.len().alias("n_i"))
        e = win.with_row_index("g").explode("security_id")
        pr = e.join(e, on="g", suffix="_d").filter(pl.col("security_id") != pl.col("security_id_d"))
        pr = pr.group_by("security_id", "security_id_d").agg(pl.len().alias("co"))
        pr = pr.join(n, on="security_id").join(
            n.rename({"security_id": "security_id_d", "n_i": "n_j"}), on="security_id_d"
        )
        pr = pr.with_columns(
            (pl.col("co") / (pl.col("n_i") * pl.col("n_j")).sqrt()).alias("weight")
        )
        out.append(pr.select(pl.col("security_id").alias("src_id"),
                             pl.col("security_id_d").alias("dst_id"), "weight",
                             pl.lit(m).alias("period"),
                             pl.lit(common.session_after(m)).alias("known")))  # fmt: skip
    return pl.concat(out)


def edges_path() -> Path:
    """File of ``edges()``: built to DEV_END, named by the FL group's tables and code
    (``_cache.tag``)."""
    from veyra.research.alphas.dx import _cache as K

    return D.ROOT / f"l1_edges_v{D.VERSION}_{P.DEV_END.year}_{K.tag('fl', D.VERSION)}.parquet"


def edges() -> pl.DataFrame:
    path = edges_path()
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        monthly_edges(broker_actions()).write_parquet(path)
    return pl.read_parquet(path)
