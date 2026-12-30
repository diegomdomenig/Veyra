"""Point-in-time supply-chain graph from filing text (builder for ``rx/supply.py``).

**Why.** The stored ``customer`` graph (``veyra.links.customers``) only holds 10%-customer
disclosures: ~2,700 edges, about one universe name a day with a peer. Filings name many more
trading partners: "our customers include Apple, Dell and HP", "we purchase wafers from TSMC
and Intel", "sole source supplier", "distributors such as Arrow". This module reads every
10-K (items 1, 1A, 7) and 10-Q (MD&A, risk factors) section of the ``filing_text`` dataset
(``data/clean/sec/text/sections``) and extracts mentions of other universe companies in
sentences that talk about customers, suppliers, partners or competitors.

**Name dictionary** (``aliases``). Every name our ever-members carried
(``veyra.links.customers.candidate_names``: master, EDGAR current and former, Massive,
universe) is reduced to words (legal forms out, ``customers.words``). Aliases of a company:
its full word list, and its leading words (1 word: >= 5 letters and not a stop word; 2+:
>= 6 letters with a distinctive word). An alias pointing to two companies listed on the same
date is ambiguous and not used on that date. Single-word aliases that are common English
(the word is more often written lower case than capitalised in the scanned sentences:
target, gap, visa, ball...) are dropped after the scan, plus a short hand blacklist of
generic phrases. Short all-caps keys (IBM, CVS, AES) only match all-caps text.

**Mentions** (``scan``). A sentence is scanned when it has a keyword of one of the classes:
- ``c`` customer side (the named firm buys from the filer): customer, client, sales to,
  revenue from, distributor, retailer, reseller, licensee, OEM, "we are a supplier to";
- ``s`` supplier side (the named firm sells to the filer): supplier, vendor, sole/single
  source, purchase(d) from, supplied by, contract manufacturer, foundry, licensor;
- ``p`` partner: partner, alliance, collaboration, joint venture, co-promote;
- ``k`` competitor: compete, competitor, rival.
Capitalised runs of the sentence (split at commas, "and", "or", parentheses) are matched
greedily, longest alias first, case-sensitively. A leading-words alias must end its run (Apple
in "Apple Hospitality" is not Apple). The mention keeps the sentence's class flags and the
class of the nearest keyword.

**Point in time.** A mention is known at the filing's ``known`` session (acceptance before
15:30 ET, else the next session). Names are matched only to securities listed on that date
(ticker reuse). The dictionary uses our full name history (hindsight in identities only, as
in ``veyra.links.customers``).

Everything is cached in ``OUT`` (``cache_dir("rx_supply", ...)``, keyed by universe size,
panel end, the identity and text tables and this module's code: ``rx.stamp``).
"""

from __future__ import annotations

import logging
import re
from collections import Counter
from pathlib import Path

import polars as pl

from veyra import config
from veyra.links import customers as cu
from veyra.research import panel as P
from veyra.research import sources
from veyra.research.alphas.rx import TEXT, cache_dir
from veyra.sec import ciks as cikmod

log = logging.getLogger(__name__)

SECTIONS = config.DATA_DIR / "clean" / "sec" / "text" / "sections"
OUT = cache_dir("rx_supply", __spec__.name, (*TEXT, "raw/sec/text/lm/*"))
MENTIONS_DIR = OUT / "mentions"

KW = {
    "c": r"customers?|clients?|sales\s+to|sold\s+to|sells?\s+to|selling\s+to|revenues?\s+from|"
    r"shipments?\s+to|purchasers?|distributors?|retailers?|resellers?|licensees?|OEMs?|"
    r"(?:we|company)\s+(?:is|are)\s+(?:a|an|the)\s+(?:\w+\s+){0,3}(?:suppliers?|vendors?|"
    r"providers?)\s+(?:to|of|for)",
    "s": r"suppliers?|vendors?|sole[\s-]+source[ds]?|single[\s-]+source[ds]?|"
    r"purchases?\s+from|purchased\s+from|purchasing\s+from|buys?\s+from|sourced?\s+from|"
    r"supplied\s+by|manufactured\s+by|contract\s+manufactur\w*|foundr(?:y|ies)|licensors?|"
    r"licensed?\s+from|supply\s+agreements?",
    "p": r"partners?|partnerships?|alliances?|collaborat\w*|joint\s+ventures?|co-promot\w*|"
    r"co-market\w*",
    "k": r"compet\w*|rivals?",
}
_KW_ALL = re.compile(r"\b(?:" + "|".join(f"(?P<{k}>{v})" for k, v in KW.items()) + r")\b", re.I)
_RUN = re.compile(r"(?:[A-Z0-9][\w&'.\-]*)(?:[ \t]+(?:[A-Z0-9&][\w&'.\-]*|of|de|du|the|&))*")
_SPLIT = re.compile(r"\s+(?:and|or)\s+|[,;:()/]")
MAX_N = 6
# generic phrases that are also (leading words of) company names
BLACKLIST = {
    "UNITED",
    "AMERICAN",
    "GENERAL",
    "NATIONAL",
    "FIRST",
    "INTERNATIONAL",
    "GLOBAL",
    "STATES",
    "UNITEDSTATES",
    "NORTHAMERICA",
    "NORTH",
    "SOUTH",
    "EAST",
    "WEST",
    "SOUTHERN",
    "NORTHERN",
    "EASTERN",
    "WESTERN",
    "CENTRAL",
    "PACIFIC",
    "ATLANTIC",
    "EUROPE",
    "ASIA",
    "CHINA",
    "JAPAN",
    "CANADA",
    "MEXICO",
    "TEXAS",
    "CALIFORNIA",
    "FLORIDA",
    "NEWYORK",
    "COMPANY",
    "COMPANIES",
    "CORPORATE",
    "MEDICARE",
    "MEDICAID",
    "FEDERAL",
    "GOVERNMENT",
    "AGREEMENT",
    "PRODUCTS",
    "SERVICES",
    "SYSTEMS",
    "TECHNOLOGIES",
    "ENERGY",
    "HEALTH",
}
_PLACES = """ALABAMA ALASKA ARIZONA ARKANSAS CALIFORNIA COLORADO CONNECTICUT DELAWARE FLORIDA
    GEORGIA HAWAII IDAHO ILLINOIS INDIANA IOWA KANSAS KENTUCKY LOUISIANA MAINE MARYLAND
    MASSACHUSETTS MICHIGAN MINNESOTA MISSISSIPPI MISSOURI MONTANA NEBRASKA NEVADA NEWHAMPSHIRE
    NEWJERSEY NEWMEXICO NORTHCAROLINA NORTHDAKOTA OHIO OKLAHOMA OREGON PENNSYLVANIA RHODEISLAND
    SOUTHCAROLINA SOUTHDAKOTA TENNESSEE UTAH VERMONT VIRGINIA WASHINGTON WESTVIRGINIA WISCONSIN
    WYOMING CAROLINA DAKOTA JERSEY HAMPSHIRE AUSTRALIA AUSTRALIAN CANADIAN BRAZIL BRAZILIAN
    GERMANY GERMAN FRANCE FRENCH ITALY ITALIAN SPAIN SPANISH INDIA INDIAN KOREA KOREAN TAIWAN
    SINGAPORE ISRAEL IRELAND IRISH BRITISH BRITAIN ENGLAND SCOTLAND EUROPEAN ASIAN AFRICA
    AFRICAN ARGENTINA CHILE PERU COLOMBIA VENEZUELA RUSSIA RUSSIAN CHINESE JAPANESE MEXICAN
    NETHERLANDS DUTCH SWISS SWITZERLAND SWEDEN NORWAY DENMARK FINLAND BELGIUM AUSTRIA POLAND
    TURKEY GREECE EGYPT SAUDI ARABIA DUBAI QATAR KUWAIT NIGERIA INDONESIA MALAYSIA THAILAND
    VIETNAM PHILIPPINES HONGKONG LATIN AMERICAS AMERICA PUERTORICO GULF MIDWEST MIDWESTERN
    NORTHEAST SOUTHEAST SOUTHWEST NORTHWEST HOUSTON DALLAS CHICAGO BOSTON ATLANTA DENVER
    PHOENIX SEATTLE PORTLAND DETROIT MIAMI ORLANDO TAMPA AUSTIN LONDON PARIS TOKYO BEIJING
    SHANGHAI TORONTO MONTREAL VANCOUVER ALBERTA ONTARIO QUEBEC MARCELLUS PERMIAN BAKKEN
    APPALACHIA APPALACHIAN ROCKY MOUNTAIN MOUNTAINS DELAWAREBASIN EAGLEFORD MARKETS"""
BLACKLIST |= set(_PLACES.split())
# reviewed by hand among the most mentioned keys: acronyms of agencies and technologies
# (ACE inhibitors, ITC, CDC, USB, SNAP benefits), places and person names that are also
# leading words of a company name, exchanges and rating agencies (not trading partners)
MANUAL_BLOCK = set(
    [
        "ACE",
        "ITC",
        "CDC",
        "USB",
        "SNAP",
        "IPC",
        "APA",
        "IHS",
        "HMS",
        "RELIC",
        "ATI",
        "GRAHAM",
        "MENTOR",
        "STRIDE",
        "COMPASS",
        "ICON",
        "NOVA",
        "GMS",
        "NVE",
        "RPC",
        "SLACK",
        "STARS",
        "PROGRESSIVE",
        "TODCO",
        "UNION",
        "DPL",
        "NASDAQ",
        "NASDAQOMX",
        "NYSEEURONEXT",
        "NYMEX",
        "MOODYS",
        "LASVEGAS",
        "SILICONVALLEY",
        "CRISPR",
        "WARNERBROS",
        "WARNER",
        "COLUMBIA",
        "KANSASCITY",
        "GENCO",
        "TYLER",
        "BRIGHTSTAR",
        "HEALTHCARESERVICES",
        "APOLLO",
        "MANHATTAN",
        "WESTINGHOUSE",
        "ELDORADO",
        "HUGHES",
        "CLAYTON",
        "NORDIC",
        "CINCINNATI",
        "PIEDMONT",
        "CLEVELAND",
        "NORTHSTAR",
        "MORGAN",
        "PHILADELPHIA",
        "BRISTOL",
        "FRANKLIN",
        "MADISON",
        "ACADIA",
        "RENEWABLEENERGY",
        "PEPSI",
        "GREATPLAINS",
        "GREATLAKES",
        "THOMAS",
        "STANLEY",
        "WILMINGTON",
        "THOMPSON",
        "CAMERON",
        "WEBSTER",
        "FREMONT",
        "HUDSON",
        "BROOKLYN",
        "TAYLOR",
        "BURLINGTON",
        "EDISON",
        "JANUS",
        "BARNES",
        "AVERY",
        "PARKER",
        "INTEGRA",
        "SANTANDER",
        "MUELLER",
        "PATTERSON",
        "MARSHALL",
        "RAYMOND",
        "PHILLIPS",
        "HELIOS",
        "CAPELLA",
        "AVANT",
        "REMINGTON",
        "NORWEGIAN",
        "BLACKHAWK",
        "RUBICON",
        "EVEREST",
        "ASTORIA",
        "COVENTRY",
        "INVERNESS",
        "BRIGHAM",
        "ALLEGHENY",
        "DORAL",
        "HUNTINGTON",
        "CHESAPEAKE",
        "EDWARDS",
        "FREEPORT",
        "VULCAN",
    ]
)
# leading-word aliases that are dictionary words (Loughran-McDonald list) but mostly mean
# the company in these sentences
LM_WHITELIST = set(
    [
        "MICRON",
        "JUNIPER",
        "ARROW",
        "CUBIST",
        "MICROCHIP",
        "BROCADE",
        "MAXIM",
        "COGNIZANT",
        "RIVERBED",
        "PRUDENTIAL",
        "COUNTRYWIDE",
        "OCCIDENTAL",
        "ROPER",
        "CIRRUS",
        "HERTZ",
    ]
)
LM_PATH = config.RAW_DIR / "sec" / "text" / "lm" / "LM_MasterDictionary_1993-2025.csv.gz"
# capitalised words that open a sentence or a phrase before the name ("In 2012 Apple ...")
_LEAD = frozenset(
    [
        "IN",
        "OUR",
        "DURING",
        "WITH",
        "FOR",
        "FROM",
        "BY",
        "AT",
        "ON",
        "TO",
        "AS",
        "ALSO",
        "BOTH",
        "INCLUDING",
        "SUCH",
        "THESE",
        "THIS",
        "THAT",
        "ITS",
        "THEIR",
        "EACH",
        "UNDER",
        "WHILE",
        "WHEN",
        "ALTHOUGH",
        "IF",
        "WE",
        "OF",
        "AN",
        "A",
        "IT",
        "CERTAIN",
        "MAJOR",
        "KEY",
        "LARGEST",
        "LARGE",
        "OTHER",
        "MANY",
        "SOME",
        "SEVERAL",
        "CUSTOMERS",
        "CUSTOMER",
        "SUPPLIERS",
        "SUPPLIER",
    ]
)


# --------------------------------------------------------------------------- dictionary


def _key_ok(ws: list[str], full: bool) -> bool:
    key = "".join(ws)
    if key in BLACKLIST or not ws:
        return False
    dist = cu.distinctive(ws)
    if len(ws) == 1:
        w = ws[0]
        if w in cikmod.STOPWORDS:
            return False
        if full:
            return len(w) >= 3 and not w.isdigit()
        return len(w) >= 5 and not w.isdigit()
    if len(key) < 6:
        return False
    return bool(dist) or full


def aliases(cands: pl.DataFrame | None = None) -> pl.DataFrame:
    """(key, n, single, kind, company, security_id, first_date, last_date) for every alias."""
    cands = cu.candidate_names() if cands is None else cands
    rows = []
    for r in cands.iter_rows(named=True):
        ws = cu.words(r["name"])
        if not ws:
            continue
        base = {k: r[k] for k in ("company", "security_id", "first_date", "last_date")}
        for n in range(1, min(len(ws), MAX_N) + 1):
            full = n == len(ws)
            sub = ws[:n]
            if not _key_ok(sub, full):
                continue
            rows.append({"key": "".join(sub), "n": n, "single": n == 1,
                         "kind": "full" if full else "prefix", **base})  # fmt: skip
    df = pl.DataFrame(rows)
    # a full alias beats a prefix alias of the same key for the same company; of two spellings (BE
    # Aerospace, B/E Aerospace) the one of fewer words stays, whatever order the names come in
    return (
        df.sort("kind", "n")
        .unique(["key", "company", "security_id", "first_date", "last_date"], keep="first")
        .sort("key", "company", "security_id", "first_date", "last_date")
    )


def alias_index(al: pl.DataFrame) -> tuple[dict[str, list[tuple]], set[str]]:
    idx: dict[str, list[tuple]] = {}
    for r in al.iter_rows(named=True):
        idx.setdefault(r["key"], []).append(
            (r["company"], r["security_id"], r["first_date"], r["last_date"], r["kind"])
        )
    singles = {r for r in al.filter(pl.col("single"))["key"].to_list()}
    return idx, singles


# --------------------------------------------------------------------------- scanning


def _nearest(kws: list[tuple[int, str]], pos: int) -> str:
    best, bd = "", 10**9
    for p, c in kws:
        d = abs(p - pos)
        if d < bd:
            best, bd = c, d
    return best


def _match_run(run: str, idx: dict[str, list[tuple]]) -> tuple[str, str] | None:
    """(key, kind) of the alias opening a capitalised run (after lead words such as 'In',
    'Our'), longest first. A leading-words alias must end the run; short keys (IBM, CVS,
    AES) must be all-caps in the text."""
    ws_list: list[tuple[str, str]] = []  # (normalised word, raw token)
    for t in run.split():
        for w in cu.words(t):
            ws_list.append((w, t))
    i, n = 0, len(ws_list)
    while i < n and ws_list[i][0] in _LEAD and ws_list[i][1][:1].isupper():
        i += 1
    for m in range(min(MAX_N, n - i), 0, -1):
        key = "".join(w for w, _ in ws_list[i : i + m])
        cand = idx.get(key)
        if cand is None:
            continue
        raw = "".join(t for _, t in ws_list[i : i + m])
        raw = re.sub(r"[&.\-']", "", raw)
        if len(key) <= 4 and not any(c.isdigit() for c in key) and raw != raw.upper():
            continue
        kinds = {c[4] for c in cand}
        if "full" in kinds:
            return key, "full"
        if i + m == n:
            return key, "prefix"
    return None


def _sentences(line: str) -> list[str]:
    from veyra.sec import text_parse

    return text_parse.sentences(line)


def scan_text(text: str, idx: dict, singles: set[str], lowc: Counter | None = None
              ) -> list[dict]:  # fmt: skip
    """Mentions in one section's text: [{key, kind, cls, flags, pct, snippet}]."""
    out = []
    sid = 0
    for line in text.split("\n"):
        if len(line) < 30 or not _KW_ALL.search(line):
            continue
        for s in _sentences(line):
            sid += 1
            if len(s) > 2000:
                s = s[:2000]
            # a capitalised keyword inside a sentence is a name (Partners LP, Alliance Data)
            kws = [(m.start(), m.lastgroup) for m in _KW_ALL.finditer(s)
                   if m.start() == 0 or not m.group(0)[0].isupper()]  # fmt: skip
            if not kws:
                continue
            flags = "".join(sorted({c for _, c in kws}))
            pct = "%" in s or "percent" in s
            if lowc is not None:
                for w in re.findall(r"\b[A-Za-z]{3,}\b", s):
                    u = w.upper()
                    if u in singles:
                        lowc[(u, "lo" if w.islower() else "cap")] += 1
            for rm in _RUN.finditer(s):
                pos = rm.start()
                for part in _SPLIT.split(rm.group(0)):
                    part = part.strip(" .'-")
                    if not part:
                        continue
                    hit = _match_run(part, idx)
                    if hit is not None:
                        key, kind = hit
                        out.append({
                            "key": key, "kind": kind, "cls": _nearest(kws, pos), "sid": sid,
                            "flags": flags, "pct": pct,
                            "snippet": s[max(0, pos - 120) : pos + 120],
                        })  # fmt: skip
    return out


def scan_file(path: Path, idx: dict, singles: set[str], lowc: Counter | None,
              sections: tuple[str, ...]) -> pl.DataFrame:  # fmt: skip
    lf = pl.scan_parquet(path).filter(pl.col("section").is_in(list(sections)))
    df = lf.select("cik", "accn", "form_type", "known", "section", "text").collect()
    rows = []
    for i, r in enumerate(df.iter_rows(named=True)):
        lc = lowc if (lowc is not None and i % 10 == 0) else None
        for m in scan_text(r["text"] or "", idx, singles, lc):
            rows.append({"cik": r["cik"], "accn": r["accn"], "form_type": r["form_type"],
                         "known": r["known"], "section": r["section"], **m})  # fmt: skip
    if not rows:
        return pl.DataFrame()
    return pl.DataFrame(rows)


def scan_all(years=range(2004, P.DEV_END.year + 1), forms=("10-K", "10-Q")) -> None:
    import pickle
    import time

    MENTIONS_DIR.mkdir(parents=True, exist_ok=True)
    al = aliases()
    sources.write_table(al, OUT / "aliases.parquet")
    idx, singles = alias_index(al)
    secs = {"10-K": ("1", "1A", "7"), "10-Q": ("I-2", "II-1A"), "8-K": ("EX-99",)}
    for y in years:
        for f in forms:
            out = MENTIONS_DIR / f"{y}_{f}.parquet"
            if out.exists():
                continue
            t0 = time.time()
            lowc: Counter = Counter()
            df = scan_file(SECTIONS / f"year={y}" / f"{f}.parquet", idx, singles, lowc, secs[f])
            # the counts first, one file of them per scanned file: a scan stopped between the
            # two is done again, and counts nothing twice
            (OUT / f"lowc_{y}_{f}.pkl").write_bytes(pickle.dumps(lowc))
            sources.write_table(df, out)
            log.warning("scan %s %s: %d mentions in %.0fs", y, f, df.height, time.time() - t0)


# --------------------------------------------------------------------------- resolving


def common_words(min_ratio: float = 0.5, min_count: int = 5) -> set[str]:
    """Single-word keys written lower case at least ``min_ratio`` as often as capitalised."""
    import pickle

    lowc: Counter = Counter()
    for f in sorted(OUT.glob("lowc_*.pkl")):
        lowc.update(pickle.loads(f.read_bytes()))
    keys = {k for k, _ in lowc}
    out = set()
    for k in keys:
        lo, cap = lowc.get((k, "lo"), 0), lowc.get((k, "cap"), 0)
        if lo + cap >= min_count and lo >= min_ratio * cap:
            out.add(k)
    return out


def resolve(mentions: pl.DataFrame | None = None, extra_block: set[str] | None = None
            ) -> pl.DataFrame:  # fmt: skip
    """Mentions with filer (src_id) and named (dst_id) securities, point in time.

    The named key must map to exactly one company listed on ``known``; self mentions (the
    same company, by CIK or company key) are dropped."""
    if mentions is None:
        mentions = pl.concat(
            [pl.read_parquet(p) for p in sorted(MENTIONS_DIR.glob("*.parquet"))],
            how="diagonal_relaxed",
        )
    block = common_words() | BLACKLIST | (extra_block or set())
    m = mentions.filter(~pl.col("key").is_in(list(block)))
    al = pl.read_parquet(OUT / "aliases.parquet")
    j = (
        m.select("key", "known")
        .unique()
        .join(al, on="key")
        .filter(
            (pl.col("first_date") <= pl.col("known")) & (pl.col("known") <= pl.col("last_date"))
        )
    )
    ncomp = j.group_by("key", "known").agg(pl.col("company").n_unique().alias("nc"))
    j = j.join(ncomp, on=["key", "known"]).filter(pl.col("nc") == 1)
    j = j.select("key", "known", "company", pl.col("security_id").alias("dst_id")).unique()
    m = m.join(j, on=["key", "known"])
    # filer -> securities
    m = m.with_columns(pl.col("cik").cast(pl.Int64))
    m = cu.supplier_ids(m)  # adds src_id
    # drop self mentions: the named company is the filer
    sc = cu.common.security_ciks().select("security_id", pl.col("cik_int").alias("_c"))
    m = m.join(
        sc.rename({"security_id": "dst_id", "_c": "cik"}).with_columns(pl.lit(True).alias("_s")),
        on=["dst_id", "cik"], how="left",
    ).filter(pl.col("_s").is_null()).drop("_s")  # fmt: skip
    m = m.filter(pl.col("src_id") != pl.col("dst_id"))
    pairs = cu.common.company_pairs()
    m = m.join(pairs, left_on=["src_id", "dst_id"], right_on=["a", "b"], how="anti")
    return m


# --------------------------------------------------------------------------- edges

# relation of the named firm to the filer, by the class of the nearest keyword
REL = {"c": "cust", "s": "supp", "p": "part", "k": "comp"}


def resolved_mentions() -> pl.DataFrame:
    """Resolved mentions with ``rel`` (cust/supp/part/comp: what the named firm is to the
    filer) and ``single`` (the sentence's keywords are all of one class). Common-word
    single keys (Target, Gap) are kept only in a sentence naming two other companies;
    leading-word aliases that are dictionary words (Internet, Delta, Horizon) are dropped
    unless whitelisted, and so are the hand-reviewed ``MANUAL_BLOCK`` keys."""
    path = OUT / "resolved.parquet"
    if path.exists():
        return pl.read_parquet(path)
    raw = pl.concat(
        [pl.read_parquet(p) for p in sorted(MENTIONS_DIR.glob("*.parquet"))],
        how="diagonal_relaxed",
    )
    cw = common_words()
    sent = ["accn", "section", "sid"]
    raw = raw.with_columns(pl.col("key").is_in(list(cw)).alias("common"))
    n_ok = raw.filter(~pl.col("common")).group_by(sent).agg(pl.col("key").n_unique().alias("_n"))
    raw = raw.join(n_ok, on=sent, how="left").filter(
        ~pl.col("common") | (pl.col("_n").fill_null(0) >= 2)
    )
    lm = set(pl.read_csv(LM_PATH, columns=["Word"])["Word"].to_list()) - LM_WHITELIST
    raw = raw.filter(~((pl.col("kind") == "prefix") & pl.col("key").is_in(list(lm))))
    m = resolve(raw.drop("_n"), extra_block=MANUAL_BLOCK)
    m = m.with_columns(
        pl.col("cls").replace_strict(REL, default=None).alias("rel"),
        (pl.col("flags").str.len_chars() == 1).alias("single"),
    )
    sources.write_table(m, path)
    return m


def directed(m: pl.DataFrame, single: bool = False) -> pl.DataFrame:
    """Supplier -> customer mention rows (src supplier, dst customer): customer mentions
    (filer supplies the named firm) and supplier mentions reversed."""
    if single:
        m = m.filter(pl.col("single"))
    a = m.filter(pl.col("rel") == "cust").select("src_id", "dst_id", "accn", "known", "pct")
    b = m.filter(pl.col("rel") == "supp").select(
        pl.col("dst_id").alias("src_id"), pl.col("src_id").alias("dst_id"), "accn", "known",
        "pct",
    )  # fmt: skip
    return pl.concat([a, b])


def snapshots(rows: pl.DataFrame, window_months: int = 15, start: str = "2004-06-30",
              end: str = P.DEV_END.isoformat(), weight: str = "filings") -> pl.DataFrame:  # fmt: skip
    """Monthly edge snapshots (src_id, dst_id, weight, period, known) from mention rows
    (src_id, dst_id, accn, known): at each month end M, every pair mentioned in a filing
    known in (M - window, M]; weight = distinct filings (``filings``) or mentions."""
    from datetime import date

    ends = pl.date_range(date.fromisoformat(start), date.fromisoformat(end), "1mo", eager=True)
    ends = [cu.common.month_end(d) for d in ends.to_list()]
    out = []
    for me in ends:
        lo = cu.common.add_months(me, -window_months)
        r = rows.filter((pl.col("known") > lo) & (pl.col("known") <= me))
        if r.is_empty():
            continue
        agg = pl.col("accn").n_unique() if weight == "filings" else pl.len()
        g = r.group_by("src_id", "dst_id").agg(agg.cast(pl.Float64).alias("weight"))
        out.append(g.with_columns(pl.lit(me).alias("period"), pl.lit(me).alias("known")))
    return pl.concat(out)


def siblings(snap: pl.DataFrame, max_n: int = 40, side: str = "dst") -> pl.DataFrame:
    """Second-degree snapshots: two sources linked when they share a ``side`` node (two
    suppliers of one customer with ``side="dst"``; two customers of one supplier with
    ``side="src"``). Weight = sum over shared nodes of 1 / (their degree - 1); nodes with
    more than ``max_n`` links (Walmart, the big distributors) are skipped."""
    other = "src_id" if side == "dst" else "dst_id"
    hub = f"{side}_id"
    e = snap.select(pl.col(other).alias("a"), pl.col(hub).alias("h"), "period", "known")
    deg = e.group_by("h", "period").agg(pl.len().alias("n"))
    e = e.join(deg, on=["h", "period"]).filter((pl.col("n") >= 2) & (pl.col("n") <= max_n))
    pairs = e.join(e.select("a", "h", "period"), on=["h", "period"], suffix="_b").filter(
        pl.col("a") != pl.col("a_b")
    )
    return (
        pairs.group_by("a", "a_b", "period")
        # (added in the order of size: the same to the last bit in every run)
        .agg((1.0 / (pl.col("n") - 1)).sort().sum().alias("weight"), pl.col("known").first())
        .rename({"a": "src_id", "a_b": "dst_id"})
    )


LAST = "snap_cocust.parquet"  # the last table ``build_snapshots`` writes


def build_snapshots() -> None:
    """Resolve the scanned mentions and write the monthly snapshots the alphas read:
    ``snap_sc`` (supplier -> customer), ``snap_sc_single`` (only sentences with one keyword
    class), ``snap_part`` and ``snap_comp`` (15-month windows), ``snap_part39`` (39 months),
    ``snap_sib`` (co-suppliers of a customer) and ``snap_cocust`` (co-customers of a
    supplier)."""
    m = resolved_mentions()
    sources.write_table(snapshots(directed(m)), OUT / "snap_sc.parquet")
    sources.write_table(snapshots(directed(m, single=True)), OUT / "snap_sc_single.parquet")
    for rel in ("part", "comp"):
        r = m.filter(pl.col("rel") == rel).select("src_id", "dst_id", "accn", "known", "pct")
        sources.write_table(snapshots(r), OUT / f"snap_{rel}.parquet")
    part = m.filter(pl.col("rel") == "part").select("src_id", "dst_id", "accn", "known", "pct")
    sources.write_table(snapshots(part, window_months=39), OUT / "snap_part39.parquet")
    sc = pl.read_parquet(OUT / "snap_sc.parquet")
    sources.write_table(siblings(sc, 40, "dst"), OUT / "snap_sib.parquet")
    sources.write_table(siblings(sc, 40, "src"), OUT / LAST)


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.WARNING)
    if sys.argv[1:]:
        scan_all([int(a) for a in sys.argv[1:]])
    else:
        scan_all()
