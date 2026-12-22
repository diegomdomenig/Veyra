"""Round 4, F211, F209 (LK42) and F220 (LK25): listed companies named in filings and stories, 2012-2021.

A company is matched by its full names of the time (``alt/gov/name_index``: at least two words and nine letters,
in force on the day), as whole words, on lower-case text without punctuation. Names that are also ordinary
phrases, or that are quoted as a source, are in ``STOP``. No text is kept: only who named whom, where, how often. Files in ``r4/``:

- ``named_exhibits.parquet``: 8-K press releases and other exhibits (first 20,000 letters): accession, filer,
  named company, times, first position.  ``release_words.parquet``: per exhibit the number of industry words
  and of company words (LK42). Known at acceptance.
- ``named_stories.parquet``: stories with a body on one to four tickers, not changed over 30 minutes after they
  appeared: article, named company, whether the headline names it, whether it is tagged. Known at publication.
- ``named_annual.parquet``: item 1 of 10-Ks: filer, named company, times, ``rival`` / ``client`` / ``partner``: a
  word of that kind within 250 letters. ``known``: the day after acceptance.
- ``color.parquet``: analyst-colour items on one ticker without a rating, target or initiation channel: name,
  time, positive less negative headline words. Known at publication.
"""

from __future__ import annotations

import gc
import sys

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_events as RE
from veyra.research.intraday.r4_links import ROOT

CLEAN = config.DATA_DIR / "clean"
BZ, SECTIONS = CLEAN / "benzinga", CLEAN / "sec" / "text" / "sections"
YEARS = range(2012, 2022)
PLACE = ROOT / "places.parquet"
EXHIBITS, WORDS, STORIES, ANNUAL, COLOR = (
    ROOT / f"{x}.parquet" for x in ("named_exhibits", "release_words", "named_stories", "named_annual", "color"))  # fmt: skip
STOP = frozenset({
    "financial institutions", "national bank", "leading brands", "independent bank", "communications systems", "market leader",
    "first bancorp", "first financial", "gas natural", "advisory board", "bank financial", "marine products", "u s energy",
    "key technology", "quality systems", "energy recovery", "national healthcare", "first community", "mine safety", "first bank",
    "on assignment", "first data", "tuesday morning", "21st century", "york times", "new york times", "prestige brands",
    "select medical", "provident financial", "community financial", "intelligent systems", "bridge bancorp", "cancer genetics",
    "finish line", "black box", "ultra clean", "health net", "service international", "video display", "regional management",
    "national research", "blue bird", "first capital", "national bancorp", "energy partners", "data storage", "united online",
    "green plains", "washington post", "thomson reuters", "ihs markit", "ims health", "fti consulting", "forrester research",
    "global payments", "waste management", "rush enterprises", "atlanta braves", "korn ferry", "nyse euronext",
    "public storage", "business services", "consumer portfolio", "medical properties", "insurance services", "oil states",
    "natural gas services", "real industry", "american software", "home bancorp", "capital southwest", "digital recorders",
    "income opportunity realty", "united states", "standard register", "general finance", "global industries", "capital product",
    "computer programs", "international business", "dynamic materials", "liquidity services", "american shared", "medical action",
    "power solutions", "american public education", "world fuel", "web com", "information services", "global power",
})

INDUSTRY = ("demand", "orders", "pricing", "traffic", "inventory", "inventories", "weather", "market conditions", "industry",
            "end markets", "backlog", "commodity", "commodity prices", "macroeconomic", "consumer spending", "volumes")  # fmt: skip
OWN = ("tax", "litigation", "impairment", "integration", "restructuring", "one time", "settlement", "divestiture",
       "goodwill", "severance", "refinancing", "transition", "discontinued operations", "write down")  # fmt: skip
PLACES = {"china": "china|chinese", "japan": "japan|japanese", "germany": "germany|german", "brazil": "brazil|brazilian",
          "mexico": "mexico|mexican", "canada": "canada|canadian", "uk": "united kingdom|britain|british",
          "europe": "europe|european|emea"}  # fmt: skip
COMMON = (
    "american",
    "united",
    "first",
    "general",
    "national",
    "international",
    "home",
    "health",
    "energy",
    "global",
    "pacific",
    "southern",
    "northern",
    "western",
    "eastern",
    "north",
    "south",
    "great",
    "capital",
    "premier",
    "advanced",
    "applied",
    "standard",
    "universal",
    "world",
    "future",
    "select",
    "target",
    "tuesday",
    "morning",
    "quality",
    "royal",
    "express",
    "service",
    "public",
    "super",
    "simply",
    "best",
    "liberty",
    "digital",
    "trade",
    "life",
    "gold",
    "silver",
    "blue",
    "green",
    "black",
    "white",
    "penn",
    "texas",
    "ohio",
    "central",
    "community",
    "medical",
    "live",
    "news",
    "new",
    "the",
)
GOOD = ("beat", "beats", "strong", "stronger", "upside", "positive", "bullish", "raises", "raised", "higher", "above", "better",
        "outperform", "buy", "opportunity", "growth", "accelerating", "favorable", "attractive", "improving", "solid", "win", "gains")  # fmt: skip
BAD = ("miss", "misses", "weak", "weaker", "downside", "negative", "bearish", "cuts", "cut", "lower", "below", "worse", "concern",
       "concerns", "risk", "risks", "sell", "slowing", "slower", "decline", "unfavorable", "pressure", "disappointing", "caution",
       "cautious", "headwinds", "delay", "loses", "loss")  # fmt: skip


def clean(c: str) -> pl.Expr:
    """Lower-case letters and digits with single spaces, padded by one."""
    x = (
        pl.col(c)
        .str.replace_all(r"<[^>]+>", " ")
        .str.to_lowercase()
        .str.replace_all(r"['’]s\b", "")
    )
    x = (
        x.str.replace_all(r"&", " and ")
        .str.replace_all(r"[^a-z0-9 ]", " ")
        .str.replace_all(r" +", " ")
    )
    return pl.concat_str(pl.lit(" "), x.fill_null(""), pl.lit(" "))


def names() -> pl.DataFrame:
    n = pl.read_parquet(CLEAN / "alt" / "gov" / "name_index.parquet")
    n = n.with_columns(key=pl.col("key").str.to_lowercase().str.replace_all(r"&", " and ").str.replace_all(
        r"[^a-z0-9 ]", " ").str.replace_all(r" +", " ").str.strip_chars())  # fmt: skip
    n = n.filter(
        (pl.col("key").str.len_chars() >= 9)
        & pl.col("key").str.contains(" ")
        & ~pl.col("key").is_in(list(STOP))
    )
    return n.select("key", "security_id", "company", "first", "last").unique()


def find(x: pl.DataFrame, by: str, when: str) -> pl.DataFrame:
    """One row per row of ``x`` (key ``by``, date ``when``, padded clean ``text``) and named security: times,
    first position."""
    n = names()
    keys = n["key"].unique().sort().to_list()
    pat = [f" {k} " for k in keys]
    parts = []
    for a in range(0, x.height, 400):
        y = x.slice(a, 400).select(
            by, when, at=pl.col("text").str.find_many(pat), k=pl.col("text").str.extract_many(pat)
        )
        parts.append(y.explode("at", "k").drop_nulls("k"))
    y = pl.concat(parts).with_columns(key=pl.col("k").str.strip_chars()).drop("k")
    y = y.join(n, on="key").filter(pl.col(when).is_between(pl.col("first"), pl.col("last")))
    return y.select(by, "key", "security_id", "company", "at")


def _own(x: pl.DataFrame, by: str, cik: str) -> pl.DataFrame:
    """Without the rows whose named company is the filer itself."""
    s = pl.read_parquet(CLEAN / "sec" / "security_ciks.parquet").select(
        "security_id", c2=pl.col("cik").str.strip_chars_start("0")
    )
    same = x.join(s, on="security_id").filter(
        pl.col("c2") == pl.col(cik).str.strip_chars_start("0")
    )
    return x.join(same.select(by, "security_id").unique(), on=[by, "security_id"], how="anti")


def exhibits() -> None:
    out, words = [], []
    for y in YEARS:
        x = pl.scan_parquet(SECTIONS / f"year={y}" / "8-K.parquet").filter(pl.col("accepted").is_not_null()).select(
            "accn", "cik", "accepted", "section", day=pl.col("accepted").dt.date(),
            text=pl.col("text").str.slice(0, 24_000)).collect()  # fmt: skip
        x = x.with_columns(text=clean("text").str.slice(0, 20_000)).with_row_index("i")
        f = (
            find(x, "i", "day")
            .group_by("i", "security_id")
            .agg(n=pl.len(), at=pl.col("at").min(), key=pl.col("key").first())
        )
        f = f.join(x.drop("text", "day"), on="i")
        out.append(_own(f, "i", "cik").drop("i"))
        c = {
            k: sum(pl.col("text").str.count_matches(rf" {w} ") for w in v)
            for k, v in (("industry", INDUSTRY), ("own", OWN))
        }
        words.append(
            x.select(
                "accn", "cik", "accepted", "section", length=pl.col("text").str.len_chars(), **c
            )
        )
        print(y, x.height, out[-1]["accn"].n_unique(), out[-1].height, flush=True)
        del x, f
        gc.collect()
    write_parquet_atomic(pl.concat(out), EXHIBITS)
    write_parquet_atomic(pl.concat(words), WORDS)


def places() -> None:
    """How often each exhibit names a country or region (``PLACES``)."""
    out = []
    for y in YEARS:
        x = pl.scan_parquet(SECTIONS / f"year={y}" / "8-K.parquet").filter(pl.col("accepted").is_not_null()).select(
            "accn", "accepted", text=pl.col("text").str.slice(0, 24_000)).collect()  # fmt: skip
        x = x.with_columns(text=clean("text").str.slice(0, 20_000))
        out.append(x.select("accn", "accepted", **{k: pl.col("text").str.count_matches(rf" (?:{v})\b") for k, v in PLACES.items()}))
        print(y, x.height, out[-1].select((pl.col(list(PLACES)) >= 3).sum()).row(0), flush=True)
        del x
        gc.collect()
    write_parquet_atomic(pl.concat(out), PLACE)


def stories() -> None:
    out = []
    first = pl.read_parquet(CLEAN / "alt" / "gov" / "name_index.parquet").select(
        "security_id",
        "first",
        "last",
        word=pl.col("key").str.to_lowercase().str.extract(r"^([a-z0-9]+)"),
    )
    first = first.filter(
        (pl.col("word").str.len_chars() >= 4) & ~pl.col("word").is_in(list(COMMON))
    )
    first = pl.concat(
        [
            first,
            first.select(
                "security_id",
                "first",
                "last",
                word=pl.col("security_id").str.extract(r"^([A-Z]+)").str.to_lowercase(),
            ).filter(pl.col("word").str.len_chars() >= 3),
        ]
    ).unique()
    for y in YEARS:
        n = pl.scan_parquet(BZ / "news.parquet").filter(
            (pl.col("published").dt.year() == y) & pl.col("n_tickers").is_between(1, 4) & (pl.col("body_len") > 200)
            & ~RE._has(RE.ANALYST) & ~RE._has(RE.LISTS)
            & ((pl.col("last_updated") - pl.col("published")) <= pl.duration(minutes=30)).fill_null(True)
        ).select("id", "published", "title", "n_tickers", day=pl.col("published").dt.date()).collect().unique("id")  # fmt: skip
        b = pl.scan_parquet(BZ / "news_body" / f"{y}.parquet").select("id", pl.col("body").str.slice(0, 12_000)).join(
            n.lazy().select("id"), on="id", how="semi").collect().unique("id")  # fmt: skip
        b = b.with_columns(text=clean("body").str.slice(0, 8_000)).drop("body")
        n = n.join(b, on="id")
        f = (
            find(n, "id", "day")
            .group_by("id", "security_id")
            .agg(n=pl.len(), at=pl.col("at").min(), key=pl.col("key").first())
        )
        h = (
            find(n.select("id", "day", text=clean("title")), "id", "day")
            .select("id", "security_id", head=pl.lit(True))
            .unique()
        )
        f = f.join(h, on=["id", "security_id"], how="full", coalesce=True)
        t = pl.scan_parquet(BZ / "news_tickers.parquet").filter(pl.col("security_id").is_not_null()).select(
            "id", "security_id", tagged=pl.lit(True)).join(n.lazy().select("id"), on="id", how="semi").collect().unique()  # fmt: skip
        f = f.join(t, on=["id", "security_id"], how="full", coalesce=True)
        g = f.filter(pl.col("tagged")).select("id", "security_id").join(first, on="security_id")
        g = g.join(n.select("id", "day", head_text=clean("title")), on="id")
        g = (
            g.filter(
                pl.col("day").is_between(pl.col("first"), pl.col("last"))
                & pl.col("head_text").str.contains(
                    pl.concat_str(pl.lit(" "), "word", pl.lit(" ")), literal=True
                )
            )
            .select("id", "security_id", sub=pl.lit(True))
            .unique()
        )
        f = f.join(g, on=["id", "security_id"], how="left")
        f = f.with_columns(
            head=pl.col("head").fill_null(False) | pl.col("sub").fill_null(False),
            tagged=pl.col("tagged").fill_null(False),
            n=pl.col("n").fill_null(0),
        ).drop("sub")
        out.append(f.join(n.select("id", "published", "n_tickers"), on="id"))
        print(y, n.height, f.filter(~pl.col("tagged"))["id"].n_unique(), f.height, flush=True)
        del n, b, f
        gc.collect()
    write_parquet_atomic(pl.concat(out), STORIES)


def annual() -> None:
    kinds = {
        "rival": "compet",
        "client": "customer",
        "partner": "partner|collaborat|licens|alliance|joint venture",
    }
    out = []
    for y in range(2011, 2022):
        q = pl.scan_parquet(SECTIONS / f"year={y}" / "10-K.parquet").filter(
            (pl.col("section") == "1") & pl.col("filed").is_not_null()
        )
        total = q.select(pl.len()).collect().item()
        for a in range(0, total, 1000):
            x = (
                q.slice(a, 1000)
                .select("accn", "cik", day="filed", text=pl.col("text").str.slice(0, 250_000))
                .collect()
            )
            x = x.with_columns(text=clean("text")).with_row_index("i")
            f = find(x, "i", "day")
            text = x["text"].to_list()
            i, at = f["i"].to_numpy(), f["at"].to_numpy()
            around = pl.Series(
                [text[r][max(p - 250, 0) : p + 250] for r, p in zip(i, at, strict=True)],
                dtype=pl.String,
            )
            f = f.with_columns(**{k: around.str.contains(v) for k, v in kinds.items()})
            f = f.group_by("i", "security_id").agg(
                n=pl.len(), key=pl.col("key").first(), **{k: pl.col(k).any() for k in kinds}
            )
            f = _own(f.join(x.drop("text"), on="i"), "i", "cik").drop("i")
            out.append(f)
            del x, text, around
            gc.collect()
        print(y, total, sum(o.height for o in out), flush=True)
    e = pl.concat(out).with_columns(known=pl.col("day") + pl.duration(days=1))
    write_parquet_atomic(e, ANNUAL)


def color() -> None:
    n = pl.scan_parquet(BZ / "news.parquet").filter(
        pl.col("published").dt.year().is_between(2012, 2021) & (pl.col("n_tickers") == 1) & RE._has(["analyst color"])
        & ~RE._has(["price target", "upgrades", "downgrades", "initiation"])
        & ((pl.col("last_updated") - pl.col("published")) <= pl.duration(minutes=30)).fill_null(True)
    ).select("id", "title", ts="published").collect().unique("id")  # fmt: skip
    t = pl.scan_parquet(BZ / "news_tickers.parquet").filter(pl.col("security_id").is_not_null()).select(
        "id", "security_id").join(n.lazy().select("id"), on="id", how="semi").collect().unique()  # fmt: skip
    x = n.with_columns(text=clean("title"))
    c = {
        k: sum(pl.col("text").str.count_matches(rf" {w} ") for w in v)
        for k, v in (("good", GOOD), ("bad", BAD))
    }
    x = x.select("id", "ts", words=(c["good"].cast(pl.Int32) - c["bad"].cast(pl.Int32))).join(
        t, on="id"
    )
    write_parquet_atomic(x, COLOR)
    print(x.height, x["words"].sign().value_counts())


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    for what in sys.argv[1:]:
        {"exhibits": exhibits, "stories": stories, "annual": annual, "color": color, "places": places}[what]()
