"""Competitor graph from 10-K text (helper of ``rx/comp.py``; not auto-imported).

**Source.** ``data/clean/sec/text/sections`` (``veyra.sec.text``): Item 1 (business) and Item
1A (risk factors) of every 10-K filed by a CIK of our securities, with ``known`` = the first
session a 15:30 decision can use the filing (EDGAR acceptance).

**Mentions.** Every run of capitalised words ("Johnson & Johnson", "Bank of America",
"AT&T", "Hewlett-Packard Enterprise") is matched, longest first, against an alias dictionary
of every name our ever-member securities carried (EDGAR current and former names, Massive and
universe names), normalised with ``veyra.sec.ciks.words`` (legal forms, share classes and
punctuation out). Aliases:

- ``full``: the name's words (level 2);
- ``short``: the name with trailing generic words dropped (Cisco Systems -> Cisco, Hewlett
  Packard Enterprise -> Hewlett Packard; level 1, a full alias of another company wins);
- ``ticker``: the ticker, when it is the initials of the name and 3+ letters (IBM, AMD).

A one-word alias must have 4+ letters and must not be a common word: it is dropped when its
lowercase form occurs in more than ``LOWER_DF`` of the sampled filings (target, express,
gap) or the capitalised form in more than ``CAP_DF`` (Texas, American, National), or it is
a geographic/generic word (``BAN``). An alias that maps to two companies listed on the
filing's date at the same level is ambiguous and skipped. Self-mentions (same company, any
share class or predecessor CIK) are dropped.

**Context.** Each mention gets a context:

- ``sent``: its sentence names competition (compet*, rival);
- ``list``: it sits in the short lines (bullets) that follow such a sentence ending in ":";
- ``block``: it sits under a "Competition"/"Competitors" heading of Item 1;
- ``other``: anywhere else (the "any firm mentioned" contrast graph).

**Edges.** ``mentions()`` caches one row per (filing, mentioned security, context) with the
sentence count. ``edges()`` turns them into ``relations.from_edges`` tables: src = filer,
dst = named security, weight = sentences naming it, period = the 10-K fiscal period, known =
the filing's known session.
"""

from __future__ import annotations

import logging
import re
from collections import Counter, defaultdict
from datetime import date

import polars as pl

from veyra import config
from veyra.sec import ciks as cikmod

log = logging.getLogger(__name__)

SECTIONS = config.DATA_DIR / "clean" / "sec" / "text" / "sections"
OUT = config.DATA_DIR / "research" / "rx_comp"
MENTIONS = OUT / "mentions.parquet"
ALIASES = OUT / "aliases.parquet"
YEARS = range(2004, 2022)  # the panel ends 2021-12-31
LOWER_DF = 0.01
CAP_DF = 0.15
UPPER_DF = 0.03
MAX_N = 7

GENERIC = frozenset(["GROUP", "INTERNATIONAL", "INTL", "INDUSTRIES", "INDS", "TECHNOLOGIES", "TECHNOLOGY", "TECH", "SYSTEMS", "SYS", "ENTERPRISES", "ENTERPRISE", "BRANDS", "SOLUTIONS", "WORLDWIDE", "GLOBAL", "USA", "US", "AMERICA", "AMERICAS", "PHARMACEUTICALS", "PHARMACEUTICAL", "PHARMA", "THERAPEUTICS", "BIOSCIENCES", "LABORATORIES", "LABS", "NETWORKS", "COMMUNICATIONS", "SOFTWARE", "ELECTRONICS", "PARTNERS", "SERVICES", "CAPITAL", "STOCK", "VOTING", "STORES", "COMPANIES", "MOTOR", "MOTORS", "AIRLINES", "AIR", "LINES", "ELECTRIC", "FOODS", "RESORTS", "HOTELS", "ENTERTAINMENT", "RESTAURANTS", "HEALTHCARE", "HEALTH"])  # fmt: skip

BAN = frozenset(["AMERICAN", "AMERICA", "NATIONAL", "UNITED", "GENERAL", "FIRST", "FEDERAL", "PACIFIC", "ATLANTIC", "CONTINENTAL", "UNIVERSAL", "STANDARD", "ROYAL", "REPUBLIC", "UNION", "LIBERTY", "HERITAGE", "PIONEER", "EAGLE", "CENTRAL", "WESTERN", "EASTERN", "NORTHERN", "SOUTHERN", "NORTH", "SOUTH", "EAST", "WEST", "MIDWEST", "GLOBAL", "INTERNATIONAL", "WORLD", "ALABAMA", "ALASKA", "ARIZONA", "ARKANSAS", "CALIFORNIA", "COLORADO", "CONNECTICUT", "DELAWARE", "FLORIDA", "GEORGIA", "HAWAII", "IDAHO", "ILLINOIS", "INDIANA", "IOWA", "KANSAS", "KENTUCKY", "LOUISIANA", "MAINE", "MARYLAND", "MASSACHUSETTS", "MICHIGAN", "MINNESOTA", "MISSISSIPPI", "MISSOURI", "MONTANA", "NEBRASKA", "NEVADA", "HAMPSHIRE", "JERSEY", "MEXICO", "YORK", "CAROLINA", "DAKOTA", "OHIO", "OKLAHOMA", "OREGON", "PENNSYLVANIA", "RHODE", "TENNESSEE", "TEXAS", "UTAH", "VERMONT", "VIRGINIA", "WASHINGTON", "WISCONSIN", "WYOMING", "CANADA", "CHINA", "JAPAN", "EUROPE", "EUROPEAN", "ASIA", "ASIAN", "INDIA", "BRAZIL", "GERMANY", "FRANCE", "BRITISH", "ENGLAND", "LONDON", "CHICAGO", "BOSTON", "DALLAS", "HOUSTON", "ATLANTA", "DENVER", "PHOENIX", "SEATTLE", "DETROIT", "HOLLYWOOD", "SILICON", "VALLEY", "MEDICARE", "MEDICAID", "INTERNET", "WINDOWS", "OFFICE", "CLOUD", "DIRECT", "EXPRESS", "SECURITY", "TRUST", "NASDAQ", "MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY", "JANUARY", "FEBRUARY", "MARCH", "APRIL", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER", "FORTUNE", "NOVA", "PALM", "VIRGIN", "CROWN", "FLEX", "FRONTIER", "INTERCEPT", "MILLENNIUM", "EDISON", "SMITH", "JONES", "KING", "KNIGHT", "ROGERS", "SHAW", "COOPER", "GRAHAM", "HUGHES", "WATSON", "HARRIS", "WILLIS", "MARSH", "MILLER", "BROWN", "JOHNSON", "WILLIAMS", "DAVIS", "MOORE", "TAYLOR", "ANDERSON", "THOMAS", "JACKSON", "WHITE", "MARTIN", "THOMPSON", "CLARK", "LEWIS", "WALKER", "HALL", "ALLEN", "YOUNG", "WRIGHT", "SCOTT", "GREEN", "ADAMS", "BAKER", "NELSON", "CARTER", "MITCHELL", "ROBERTS", "CAMPBELL", "PARKER", "EVANS", "EDWARDS", "COLLINS", "STEWART", "MORRIS", "MURPHY", "COOK", "BELL", "MORGAN", "KELLY", "HOWARD", "WARD", "GRAY", "JAMES", "BENNETT", "WOOD", "ROSS", "PERRY", "POWELL", "HAMILTON", "SULLIVAN", "WALLACE", "COLE", "JORDAN", "REYNOLDS", "MARSHALL", "HUNT", "WELLS", "BERRY", "FRANKLIN", "LINCOLN", "JEFFERSON", "MADISON", "HARRISON", "GRANT", "CLINTON", "HUDSON", "MERCURY", "APOLLO", "ARROW", "NOBLE", "QUEST", "EVEREST", "ARCH", "SAGE", "ASPEN", "COMPASS", "PHOENIX", "EMS", "EPC", "ACS", "CDC", "ITC", "SBA", "UST", "TOO", "NAT", "PMI", "ADS", "AES"])  # fmt: skip
KEEP = frozenset({"SALESFORCE", "MICRON", "IBM"})
# found by reading the most frequent matches: ratings, exchanges, places, programmes and
# phrases that are not the company (applied to the cached mentions too, see ``edges``)
POST_BAN = frozenset(
    {
        "S P",
        "MOODYS",
        "NYSE",
        "BANK OF",
        "ADVISORY BOARD",
        "M A",
        "PUBLIC SERVICE",
        "USB",
        "ATLAS",
        "PENN",
        "BHC",
        "DEAN",
        "RENEWABLE ENERGY",
        "DANA",
        "ANDREW",
        "TITAN",
        "TYLER",
        "WALTER",
        "SIERRA",
        "INFINITY",
        "TRINITY",
        "PINNACLE",
        "CELSIUS",
        "STARS",
        "PALO ALTO",
        "MONTE",
        "SPARK",
        "AGE",
        "RBA",
        "DFS",
        "DMC",
        "K 12",
        "AQUA",
        "TERRA",
        "HOLLY",
        "ICON",
        "SCRIPPS",
        "APA",
        "NOV",
        "CONSTELLATION",
        "HAWAIIAN",
        "BRUNSWICK",
        "BURLINGTON",
        "DELUXE",
        "GAP",
        "SNAP",
        "ISIS",
        "ACE",
        "QUALITY SYSTEMS",
        "DELTA",
        "AOS",
        "SMG",
    }
)
# hand-added aliases -> ticker (abbreviations the names do not give)
MANUAL = {"HP": "HPQ", "GE": "GE", "3M": "MMM", "GM": "GM", "EXXON": "XOM",
          "EXXONMOBIL": "XOM", "P G": "PG", "J J": "JNJ"}  # fmt: skip
# an alias is skipped in a filing whose text holds this phrase (another meaning of it)
CONFLICT = {"AMD": "macular degeneration", "GM": "gross margin", "GE": "gastro"}

COMP_RX = re.compile(r"compet|rival", re.I)
HEAD_RX = re.compile(r"^\W*(competition|competitors?|competitive\s+\w+|competitive)\W*$", re.I)
# a run of capitalised words, with lowercase connectors inside (Bank of America, Bed Bath &
# Beyond); tokens may carry hyphens, dots, apostrophes and & (AT&T, Amazon.com, McDonald's)
TOK = r"(?:[A-Z][\w'’.&-]*\w|[A-Z]|[a-z][A-Z][\w'’.&-]*\w)"
RUN_RX = re.compile(rf"{TOK}(?:(?:\s+|\s*&\s*|\s+(?:of|and|the|de|du|la|des|for)\s+){TOK})*")
SENT_RX = re.compile(r"(?<=[.!?;])\s+(?=[A-Z\"“(•])")


def norm(name: str | None) -> list[str]:
    """Name words (``ciks.words`` after dropping share descriptions and apostrophes)."""
    if not name:
        return []
    s = re.sub(r"[’']", "", name)
    s = re.sub(
        r"(?i)\b(class|series)\s+[a-z]\b.*$|\b(common stock|ordinary shares|capital stock|"
        r"american depositary.*|sponsored adr.*|common shares|depositary shares.*)\b.*$",
        " ", s,
    )  # fmt: skip
    return cikmod.words(s)


# --------------------------------------------------------------------------- aliases


def _candidates() -> pl.DataFrame:
    from veyra.links import common, customers

    c = customers.candidate_names()
    tick = (
        common.members()
        .select("security_id", "ticker")
        .unique()
        .join(
            c.select("security_id", "first_date", "last_date", "company").unique(), on="security_id"
        )  # fmt: skip
        .rename({"ticker": "tk"})
    )
    return c, tick


def raw_aliases() -> pl.DataFrame:
    """(alias, security_id, company, level, kind, first_date, last_date) before the common
    word filter."""
    c, tick = _candidates()
    rows = []
    for r in c.iter_rows(named=True):
        ws = norm(r["name"])
        if not ws:
            continue
        base = {k: r[k] for k in ("security_id", "company", "first_date", "last_date")}
        rows.append({**base, "alias": " ".join(ws), "level": 2, "kind": "full"})
        s = list(ws)
        while len(s) > 1 and s[-1] in GENERIC:
            s = s[:-1]
            rows.append({**base, "alias": " ".join(s), "level": 1, "kind": "short"})
        # the initials of the name as an all-caps alias when they are also the ticker
        init = "".join(w[0] for w in ws if w not in ("OF", "FOR"))
        if len(ws) >= 3 and len(init) >= 3:
            rows.append({**base, "alias": init, "level": 1, "kind": "initials"})
    for r in tick.iter_rows(named=True):
        tk = (r["tk"] or "").upper()
        if len(tk) >= 3 and tk.isalpha():
            base = {k: r[k] for k in ("security_id", "company", "first_date", "last_date")}
            rows.append({**base, "alias": tk, "level": 1, "kind": "ticker"})
    for r in tick.iter_rows(named=True):
        for al, tk in MANUAL.items():
            if r["tk"] == tk:
                base = {k: r[k] for k in ("security_id", "company", "first_date", "last_date")}
                rows.append({**base, "alias": al, "level": 2, "kind": "manual"})
    df = pl.DataFrame(rows).unique()
    # initials are kept only when they equal one of the company's tickers
    tk = df.filter(pl.col("kind") == "ticker").select("company", "alias").unique()
    ini = df.filter(pl.col("kind") == "initials").join(tk, on=["company", "alias"], how="semi")
    return pl.concat([df.filter(~pl.col("kind").is_in(["initials", "ticker"])), ini])


def word_stats(years=(2006, 2010, 2014, 2018), sample: int = 800) -> pl.DataFrame:
    """Document frequency of each word in lowercase and capitalised form (Item 1 and 1A of
    a sample of 10-Ks)."""
    lo, cap, up = Counter(), Counter(), Counter()
    n = 0
    for y in years:
        df = (
            pl.read_parquet(
                SECTIONS / f"year={y}" / "10-K.parquet", columns=["accn", "section", "text"]
            )
            .filter(pl.col("section").is_in(["1", "1A"]))
            .group_by("accn")
            .agg(pl.col("text").str.join("\n"))
            .sample(n=sample, seed=y, shuffle=True)  # fmt: skip
        )
        for t in df["text"]:
            n += 1
            lo.update({w.upper() for w in re.findall(r"\b[a-z]{3,}\b", t)})
            cap.update({w.upper() for w in re.findall(r"(?<=[a-z,] )[A-Z][a-z]{2,}\b", t)})
            up.update(set(re.findall(r"\b[A-Z][A-Z0-9&]{1,5}\b", t)))
    words = set(lo) | set(cap) | set(up)
    return pl.DataFrame({
        "word": list(words),
        "lower_df": [lo[w] / n for w in words],
        "cap_df": [cap[w] / n for w in words],
        "upper_df": [up[w] / n for w in words],
    })  # fmt: skip


def aliases(refresh: bool = False) -> pl.DataFrame:
    if ALIASES.exists() and not refresh:
        return pl.read_parquet(ALIASES)
    a = raw_aliases()
    st = word_stats()
    one = (
        a.filter(~pl.col("alias").str.contains(" "))
        .join(st, left_on="alias", right_on="word", how="left")
        .with_columns(pl.col(c).fill_null(0.0) for c in ("lower_df", "cap_df", "upper_df"))
    )
    short = (pl.col("alias").str.len_chars() <= 3) | (pl.col("kind") == "initials")
    bad = (
        (pl.col("kind") != "manual")
        & ~pl.col("alias").is_in(list(KEEP))
        & (
            pl.col("alias").is_in(list(BAN | POST_BAN))
            | pl.col("alias").str.contains(r"^\d+$")
            | (short & ((pl.col("upper_df") > UPPER_DF) | (pl.col("alias").str.len_chars() < 3)))
            | (~short & (pl.col("lower_df") > LOWER_DF))
            | (~short & (pl.col("cap_df") > CAP_DF))
        )
    )
    one = one.with_columns(bad.alias("banned"))
    multi = a.filter(pl.col("alias").str.contains(" ")).with_columns(
        pl.lit(None, pl.Float64).alias("lower_df"), pl.lit(None, pl.Float64).alias("cap_df"),
        (pl.col("alias").is_in(list(POST_BAN))
         | pl.col("alias").str.contains(r" (OF|FOR|AND|THE)$")).alias("banned"),
    )  # fmt: skip
    out = pl.concat([one, multi], how="diagonal_relaxed")
    OUT.mkdir(parents=True, exist_ok=True)
    out.write_parquet(ALIASES)
    return out


# --------------------------------------------------------------------------- mentions


class Matcher:
    def __init__(self, al: pl.DataFrame):
        al = al.filter(~pl.col("banned"))
        self.d: dict[str, list[tuple]] = defaultdict(list)
        for r in al.iter_rows(named=True):
            self.d[r["alias"]].append(
                (r["security_id"], r["company"], r["level"], r["first_date"], r["last_date"])
            )
        self.first = {k.split(" ")[0] for k in self.d}
        caps = al.filter(
            ~pl.col("alias").str.contains(" ")
            & ((pl.col("alias").str.len_chars() <= 3) | (pl.col("kind") == "initials"))
        )
        self.caps = set(caps["alias"].to_list())

    def resolve(self, alias: str, on: date) -> tuple[str, list[str]] | None:
        """(company, security_ids) an alias names on a date; None if none or ambiguous."""
        c = [x for x in self.d[alias] if x[3] <= on <= x[4]]
        if not c:
            return None
        top = max(x[2] for x in c)
        comps = {x[1] for x in c if x[2] == top}
        if len(comps) != 1:
            return None
        comp = comps.pop()
        return comp, sorted({x[0] for x in c if x[1] == comp})

    def find(self, sent: str) -> list[str]:
        """Aliases found in a sentence (longest match within each capitalised run)."""
        out = []
        for m in RUN_RX.finditer(sent):
            raw = m.group(0)
            ws = cikmod.words(re.sub(r"[’']", "", raw))
            i = 0
            while i < len(ws):
                if ws[i] not in self.first:
                    i += 1
                    continue
                for L in range(min(MAX_N, len(ws) - i), 0, -1):
                    k = " ".join(ws[i : i + L])
                    if k in self.d:
                        # short all-caps aliases (tickers, initials) must be all-caps in text
                        if k in self.caps and k not in raw:
                            continue
                        out.append(k)
                        i += L
                        break
                else:
                    i += 1
        return out


def _is_heading(line: str) -> bool:
    s = line.strip()
    return 0 < len(s.split()) <= 8 and not s.endswith((".", ":", ";", ",")) and s[:1].isupper()


def contexts(text: str) -> list[tuple[str, str]]:
    """(context, sentence) for every sentence of an Item 1 / 1A text."""
    out = []
    lines = text.split("\n")
    in_block = False
    list_left = 0
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if _is_heading(s):
            in_block = bool(HEAD_RX.match(s))
            list_left = 0
            if s in ("•", "·", "-", "—", "o"):
                list_left = list_left
            continue
        sents = SENT_RX.split(s)
        for se in sents:
            if COMP_RX.search(se):
                ctx = "sent"
            elif list_left > 0:
                ctx = "list"
            elif in_block:
                ctx = "block"
            else:
                ctx = "other"
            out.append((ctx, se))
        last = sents[-1].rstrip()
        if COMP_RX.search(last) and (last.endswith(":") or re.search(r"includ\w*\W*$", last)):
            list_left = 25
        elif list_left > 0:
            list_left = list_left - 1 if len(s) < 400 else 0
    return out


CTX_RANK = {"sent": 0, "list": 1, "block": 2, "other": 3}


def filing_mentions(text: str, matcher: Matcher) -> dict[str, tuple[int, int]]:
    """alias -> (best context rank, sentences naming it in that context... and overall)."""
    res: dict[str, list[int]] = {}
    low = text.lower()
    skip = {a for a, ph in CONFLICT.items() if ph in low}
    for ctx, se in contexts(text):
        for a in set(matcher.find(se)) - skip:
            r = res.setdefault(a, [9, 0, 0])
            cr = CTX_RANK[ctx]
            r[0] = min(r[0], cr)
            r[2] += 1
            if cr < 3:
                r[1] += 1
    return res


def build_mentions(years=YEARS, refresh_aliases: bool = False) -> pl.DataFrame:
    from veyra.links import common, customers

    m = Matcher(aliases(refresh_aliases))
    sc = common.security_ciks()
    ciks = set(sc["cik"].to_list())
    pairs = common.company_pairs()
    same = set(zip(pairs["a"].to_list(), pairs["b"].to_list(), strict=True))
    rows = []
    for y in years:
        df = (
            pl.read_parquet(SECTIONS / f"year={y}" / "10-K.parquet",
                            columns=["cik", "accn", "form", "known", "period", "section", "text"])
            .filter(pl.col("section").is_in(["1", "1A"]) & pl.col("cik").is_in(list(ciks)))
        )  # fmt: skip
        # Item 1 before Item 1A within a filing
        g = df.sort("accn", "section").group_by("accn", maintain_order=True).agg(
            pl.col("cik").first(), pl.col("form").first(), pl.col("known").first(),
            pl.col("period").first(), pl.col("text").str.join("\n"),
            pl.col("section").str.join(","),
        )  # fmt: skip
        f = (
            customers.supplier_ids(g.select("accn", pl.col("cik").cast(pl.Int64), "known"))
            .group_by("accn")
            .agg(pl.col("src_id"))
        )
        srcs = dict(zip(f["accn"].to_list(), f["src_id"].to_list(), strict=True))
        n0 = len(rows)
        for r in g.iter_rows(named=True):
            src = srcs.get(r["accn"])
            if not src:
                continue
            known = r["known"]
            for a, (cr, nc, na) in filing_mentions(r["text"], m).items():
                res = m.resolve(a, known)
                if res is None:
                    continue
                comp, sids = res
                for s in src:
                    dsts = [d for d in sids if d != s and (s, d) not in same]
                    if len(dsts) < len(sids):  # names a line of its own company
                        continue
                    for d in dsts:
                        rows.append((r["accn"], r["cik"], s, d, comp, a, known, r["period"],
                                     r["form"], cr, nc, na, len(dsts), r["section"]))  # fmt: skip
        log.info("year %d: %d filings, %d mentions", y, g.height, len(rows) - n0)
        print(y, g.height, len(rows) - n0, flush=True)
    out = pl.DataFrame(rows, orient="row", schema={
        "accn": pl.String, "cik": pl.String, "src_id": pl.String, "dst_id": pl.String,
        "dst_company": pl.String, "alias": pl.String, "known": pl.Date, "period": pl.Date,
        "form": pl.String, "ctx": pl.Int8, "n_comp": pl.Int32, "n_all": pl.Int32,
        "n_lines": pl.Int32, "sections": pl.String,
    })  # fmt: skip
    OUT.mkdir(parents=True, exist_ok=True)
    out.write_parquet(MENTIONS)
    return out


def mentions() -> pl.DataFrame:
    return pl.read_parquet(MENTIONS)


def edges(kind: str = "comp", min_sent: int = 1) -> pl.DataFrame:
    """Edge table for ``relations.from_edges``.

    kind: ``comp`` (named in a competition context: sent, list or block), ``sent`` (in a
    competition sentence or list only), ``any`` (named anywhere in Item 1 / 1A), ``other``
    (named, never in a competition context). Weight = sentences naming it (competition
    sentences for comp/sent, all for any/other) split over the company's share lines."""
    m = mentions().filter(~pl.col("alias").is_in(list(POST_BAN)))
    if kind == "comp":
        m = m.filter(pl.col("ctx") <= 2).with_columns(pl.col("n_comp").alias("w"))
    elif kind == "sent":
        m = m.filter(pl.col("ctx") <= 1).with_columns(pl.col("n_comp").alias("w"))
    elif kind == "any":
        m = m.with_columns(pl.col("n_all").alias("w"))
    elif kind == "other":
        m = m.filter(pl.col("ctx") == 3).with_columns(pl.col("n_all").alias("w"))
    else:
        raise ValueError(kind)
    m = m.filter(pl.col("w") >= min_sent)
    # a 10-K/A or two filings for one period: keep the latest known per (src, period)
    return (
        m.group_by("src_id", "dst_id", "period", "known")
        .agg((pl.col("w") / pl.col("n_lines")).sum().alias("weight"))
        .with_columns(pl.col("period").max().over("src_id", "known"))
        .select("src_id", "dst_id", "weight", "period", "known")
    )


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO)
    if "aliases" in sys.argv:
        a = aliases(refresh=True)
        print(a.group_by("kind", "banned").len())
    else:
        build_mentions()


# --------------------------------------------------------------------------- panel graphs


def snapshots(e: pl.DataFrame, every_days: int = 7, max_age_days: int = 450,
              start: date = date(2004, 1, 2), end: date = date(2021, 12, 31)) -> pl.DataFrame:  # fmt: skip
    """Per-filing edges as dated snapshots for ``relations.from_edges``: every ``every_days``
    days, each source's edges from its latest filing known on or before the snapshot date
    (dropped once older than ``max_age_days``). ``period`` = ``known`` = the snapshot date,
    so a snapshot is used from that session on and holds nothing known later."""
    snaps = pl.DataFrame({"snap": pl.date_range(start, end, f"{every_days}d", eager=True)})
    fil = e.select("src_id", "known").unique().sort("known")
    grid = (
        snaps.join(fil.select("src_id").unique(), how="cross")
        .sort("snap")
        .join_asof(fil, left_on="snap", right_on="known", by="src_id", strategy="backward")
        .filter(pl.col("known").is_not_null()
                & ((pl.col("snap") - pl.col("known")).dt.total_days() <= max_age_days))
    )  # fmt: skip
    return (
        grid.join(e.select("src_id", "dst_id", "weight", "known"), on=["src_id", "known"])
        .select("src_id", "dst_id", "weight", pl.col("snap").alias("period"),
                pl.col("snap").alias("known"))
    )  # fmt: skip


def mutual(e: pl.DataFrame) -> pl.DataFrame:
    """Snapshot edges whose reverse edge is in the same snapshot (weight: the sum)."""
    r = e.select(pl.col("dst_id").alias("src_id"), pl.col("src_id").alias("dst_id"), "period",
                 pl.col("weight").alias("w2"))  # fmt: skip
    return (
        e.join(r, on=["src_id", "dst_id", "period"])
        .with_columns((pl.col("weight") + pl.col("w2")).alias("weight"))
        .drop("w2")
    )


def earnings_days(years=YEARS) -> pl.DataFrame:
    """(security_id, known): sessions an 8-K earnings release (item 2.02) became usable."""
    from veyra.links import customers

    path = OUT / "earnings_days.parquet"
    if path.exists():
        return pl.read_parquet(path)
    parts = [
        pl.read_parquet(
            SECTIONS / f"year={y}" / "8-K.parquet", columns=["cik", "accn", "known"]
        ).unique("accn")
        for y in years
    ]
    df = pl.concat(parts).select(pl.col("cik").cast(pl.Int64), "known", "accn")
    out = customers.supplier_ids(df).select(pl.col("src_id").alias("security_id"), "known").unique()
    out.write_parquet(path)
    return out
