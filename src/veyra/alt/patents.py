"""US patent grants per company and week (PatentsView), with forward citations and KPSS
economic values.

**Sources.**

- PatentsView granted-patent tables (``g_patent``, ``g_application``,
  ``g_assignee_disambiguated``, ``g_us_patent_citation``), final release with data through
  2024-12-31. PatentsView's own bulk site moved to the USPTO Open Data Portal in 2025, whose
  API needs a key tied to a USPTO.gov account (``api.uspto.gov`` answers 401; the old S3
  bucket answers 403), so the files come from the USPTO's deposit of that release on Zenodo
  (record 15783125, CC BY 4.0), no account needed. Newer grants (2025 on) need the ODP.
- Kogan, Papanikolaou, Seru and Stoffman (2017) extended data (GitHub
  ``KPSS2017/...-Extended-Data``, version of 2026-09-09, through 2025): per patent the
  economic value xi (nominal and 1982 dollars, from the stock's 3-day return after grant)
  and the CRSP ``permno`` of the owner. There are no names or CUSIPs, so permnos cannot be
  mapped to our securities directly; they are used as a *bridge*: a permno whose patents we
  matched by name to one security lends that security its other patents (subsidiaries such
  as "Dow Global Technologies" or "Pioneer Hi-Bred" under their parents).

**Mapping** (``patent_firms``). Each assignee organisation on a patent is matched to a
security at the grant date with ``veyra.alt.sponsors.Matcher`` (``map_method`` alias, exact,
compact, core, prefix). Then for every KPSS permno with at least ``BRIDGE_MIN`` name-matched
patents, if ``BRIDGE_PURITY`` of them point at one company, the permno's unmatched patents
granted while that security traded (within the matched patents' date span plus
``BRIDGE_PAD_DAYS``) are mapped too (``map_method = 'kpss_permno'``), except assignees we
know to be another company (``Matcher.outside``: Robert Bosch, 17,500 patents KPSS gives to
Parker Hannifin's permno) and universities, foundations and hospitals (``NOT_A_UNIT``), whose
patents carry the permno of some company in KPSS (Stanford: Parker Hannifin's). KPSS gives no
reason for a permno, and a patent of two owners carries the permno of one of them, so a name
must also look like a unit (``units``): it resembles a name of the company ("GE Aviation
Systems", "Googel LLC"), or it has ``BRIDGE_UNIT`` such patents, most of its own patents of
that time carry the permno, and most are not held together with the company itself. That
drops small units with a name of their own along with the strangers, which were three in four.
A name the company took only later does not count before that day (T-Mobile USA's patents are
not MetroPCS's before the merger of 2013, though the security is one).
Restrict to the other methods for names alone. The permno<->security agreement rate is
reported by ``validate``. Co-assigned patents count fractionally (``share`` = 1 / number of
assignees).

**Point in time.** Patents are granted, and their full text published, on Tuesdays (USPTO
Official Gazette, 00:01 Eastern), so a grant is ``known`` on its ``patent_date`` session
(the next session if that Tuesday is a market holiday). The assignee is the one printed on
the grant (later reassignments are not applied). KPSS xi uses the return over the grant day
and the next two sessions, so ``xi_known`` is the third session from the grant; its
parameters are estimated on the full sample (mild hindsight). Forward citations are dated by
the *citing* patent's grant, so the weekly ``cites_received`` are point in time; the
patent-level ``cites_total`` (all citations through 2024) is not, and is kept only for
descriptive work.

**Clean tables** in ``data/clean/alt/patents/``:

- ``patent_firms.parquet``: patent_id, patent_date, known, filing_date, num_claims,
  assignee_id, organization, security_id, map_method, share, permno, xi_nominal, xi_real,
  xi_known, cites_total.
- ``weekly.parquet``: security_id x grant week: patents, patents_frac, claims, xi_nominal,
  xi_real (sum, known at ``xi_known``), cites_received (citations granted that week to the
  firm's earlier patents), known. Ends with the security's last trading day.

**Limit for research.** Patents are matched by names, and a small company bought early is easier
to miss than its buyer. "This company has no patents" is partly a fact about our matching: do not
use it as a signal or a filter (``docs/alpha_research/data_fixes/rebuild_runbook.md``, section 7).
"""

from __future__ import annotations

import logging
import tempfile
import zipfile
from collections import Counter
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path

import polars as pl

from veyra.alt.sponsors import (
    CLEAN_ALT,
    GENERIC,
    RAW_ALT,
    Matcher,
    client,
    download_file,
    norm,
    session_on_or_after,
)
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar
from veyra.sec.ciks import STOPWORDS

log = logging.getLogger(__name__)

RAW = RAW_ALT / "patents"
CLEAN = CLEAN_ALT / "patents"

ZENODO = "https://zenodo.org/api/records/15783125/files/{name}/content"
PV_FILES = [
    "g_patent.tsv.zip",
    "g_application.tsv.zip",
    "g_assignee_disambiguated.tsv.zip",
    "g_us_patent_citation.tsv.zip",
]
KPSS = (
    "https://raw.githubusercontent.com/KPSS2017/"
    "Technological-Innovation-Resource-Allocation-and-Growth-Extended-Data/master/{name}"
)
KPSS_FILES = ["KPSS_2025.zip", "Match_patent_permco_permno_2025.zip"]
CITATIONS_DERIVED = RAW / "derived" / "citations_to_mapped.parquet"
CITED_IDS = RAW / "derived" / "cited_universe.parquet"  # the ids CITATIONS_DERIVED covers

START = date(2000, 1, 1)  # grants kept (citations reach back further)
BRIDGE_MIN = 20
BRIDGE_PURITY = 0.8
BRIDGE_PAD_DAYS = 730
# what a name that does not resemble the company's needs to pass as its unit: patents with the
# permno, and the share of its patents of that time that have it
BRIDGE_UNIT = 50
BRIDGE_UNIT_SHARE = 0.5
# assignees that are never a unit of a listed company
NOT_A_UNIT = (
    r"(?i)\b(universit|universid|college|trustees|regents|hospital|foundation|"
    r"institut(e|es|o|et)? (of|for|fur|national|de)\b)"
)


def download(drop_citation_zip: bool = False) -> None:
    """Download PatentsView and KPSS files (skipped when on disk). The 2.2 GB citation zip
    is not needed once ``citations()`` has written its derived table."""
    with client(900.0) as http:
        for name in KPSS_FILES:
            download_file(KPSS.format(name=name), RAW / "kpss" / name, http)
        for name in PV_FILES:
            if name.startswith("g_us_patent_citation") and CITED_IDS.exists():
                continue
            download_file(ZENODO.format(name=name), RAW / "patentsview" / name, http)
    if drop_citation_zip and CITATIONS_DERIVED.exists():
        (RAW / "patentsview" / "g_us_patent_citation.tsv.zip").unlink(missing_ok=True)


def _read_tsv(name: str, columns: list[str], dtypes: dict | None = None) -> pl.DataFrame:
    """Read selected columns of a zipped PatentsView TSV (quoted, tab-separated)."""
    path = RAW / "patentsview" / name
    with zipfile.ZipFile(path) as z, z.open(z.namelist()[0]) as f:
        return pl.read_csv(
            f.read(),
            separator="\t",
            quote_char='"',
            columns=columns,
            schema_overrides=dtypes or {c: pl.String for c in columns},
            infer_schema=dtypes is not None,
        )


def patents() -> pl.DataFrame:
    p = _read_tsv(
        "g_patent.tsv.zip",
        ["patent_id", "patent_type", "patent_date", "num_claims", "withdrawn"],
    ).with_columns(
        pl.col("patent_date").str.to_date(strict=False),
        pl.col("num_claims").cast(pl.Int32, strict=False),
        (pl.col("withdrawn") == "1").alias("withdrawn"),
    )
    a = _read_tsv("g_application.tsv.zip", ["patent_id", "filing_date"]).with_columns(
        pl.col("filing_date").str.to_date(strict=False)
    )
    return p.join(a.unique("patent_id"), on="patent_id", how="left")


def assignees() -> pl.DataFrame:
    df = _read_tsv(
        "g_assignee_disambiguated.tsv.zip",
        [
            "patent_id",
            "assignee_sequence",
            "assignee_id",
            "disambig_assignee_organization",
            "assignee_type",
        ],
    ).rename({"disambig_assignee_organization": "organization"})
    df = df.with_columns(pl.col("organization").replace("", None))
    n = df.group_by("patent_id").agg(pl.len().alias("n_assignees"))
    return df.join(n, on="patent_id").with_columns((1.0 / pl.col("n_assignees")).alias("share"))


def kpss() -> pl.DataFrame:
    with zipfile.ZipFile(RAW / "kpss" / "KPSS_2025.zip") as z, z.open(z.namelist()[0]) as f:
        k = pl.read_csv(f.read(), schema_overrides={"patent_num": pl.String, "permno": pl.Int64})
    return k.select(
        pl.col("patent_num").alias("patent_id"),
        "permno",
        pl.col("xi_nominal").cast(pl.Float64),
        pl.col("xi_real").cast(pl.Float64),
        pl.col("cites").cast(pl.Int64).alias("cites_total"),
    )


def _sessions(dates: pl.Series, after: int = 0) -> dict[date, date]:
    """date -> the session on or after it, moved ``after`` sessions further."""
    out = {}
    for d in dates.drop_nulls().unique().to_list():
        s = session_on_or_after(d)
        for _ in range(after):
            s = nyse_calendar.next_session(s)
        out[d] = s
    return out


def _life() -> pl.DataFrame:
    """The first and last trading day of every security."""
    return (
        pl.read_parquet(
            RAW.parents[2] / "clean" / "ticker_map.parquet",
            columns=["security_id", "start_date", "end_date"],
        )
        .group_by("security_id")
        .agg(pl.col("start_date").min(), pl.col("end_date").max())
    )


def bridge(pf: pl.DataFrame) -> pl.DataFrame:
    """permno -> security links from name-matched patents: permno, security_id, lo, hi,
    n_matched, purity (share of the permno's matched patent weight on that company). The
    dates reach ``BRIDGE_PAD_DAYS`` beyond the matched patents, but not before the first day
    the matched names count (``named_from``, if ``pf`` has it): the permno of IonQ says
    nothing of the merger vehicle it was before."""
    m = pf.filter(pl.col("security_id").is_not_null() & pl.col("permno").is_not_null())
    m = m.with_columns(pl.col("company").fill_null(pl.col("security_id")))
    if "named_from" not in m.columns:
        m = m.with_columns(pl.lit(None, pl.Date).alias("named_from"))
    by = m.group_by("permno", "company").agg(
        pl.col("named_from").min(),
        pl.col("patent_id").n_unique().alias("n"),
        pl.col("patent_date").min().alias("lo"),
        pl.col("patent_date").max().alias("hi"),
    )
    tot = by.group_by("permno").agg(pl.col("n").sum().alias("n_matched"))
    best = (
        by.join(tot, on="permno")
        .with_columns((pl.col("n") / pl.col("n_matched")).alias("purity"))
        .sort("n", descending=True)
        .unique("permno", keep="first")
    )
    good = best.filter(
        (pl.col("n_matched") >= BRIDGE_MIN) & (pl.col("purity") >= BRIDGE_PURITY)
    ).with_columns(
        pl.max_horizontal(
            pl.col("lo") - timedelta(days=BRIDGE_PAD_DAYS), pl.col("named_from")
        ).alias("lo"),
        (pl.col("hi") + timedelta(days=BRIDGE_PAD_DAYS)).alias("hi"),
    )
    lines = m.select("company", "security_id").unique()
    return good.join(lines, on="company").select(
        "permno", "security_id", "company", "lo", "hi", "n_matched", "purity"
    )


def _plain(key: str) -> str:
    """A normalised name without its generic words, unless nothing is left."""
    ws = [w for w in key.split() if w not in GENERIC and w not in STOPWORDS]
    return "".join(ws) or key.replace(" ", "")


def _near(a: str, b: str) -> bool:
    """Almost the same letters: one in seven off, or two of them swapped ("GOOGEL")."""
    r = SequenceMatcher(None, a, b, autojunk=False).ratio()
    return r >= 0.85 or (r >= 0.8 and sorted(a) == sorted(b))


def resembles(key: str, names: set[str], common: Counter) -> bool:
    """Whether the normalised name ``key`` could be a unit or a misspelling of the company
    with these ``names``: they share a word that few companies have (``common`` counts the
    companies per word), begin with the same one ("GE", "3M"), or are nearly the same letters
    ("Googel", "Medronic Vascular")."""
    ws = key.split()
    if not ws:
        return False
    own = {w for n in names for w in n.split()}
    if any(
        len(w) >= 3 and w in own and common[w] <= 3 and w not in GENERIC and w not in STOPWORDS
        for w in ws
    ):
        return True
    if len(ws[0]) >= 2 and common[ws[0]] <= 6 and any(n.split()[0] == ws[0] for n in names):
        return True
    s, whole = _plain(key), key.replace(" ", "")
    for n in names:
        t = _plain(n)
        if min(len(s), len(t)) < 5:
            continue
        if whole.startswith(t) or _near(s, t):
            return True
        if len(t) >= 6 and _near(s[: len(t)], t):  # with a unit's words behind it
            return True
    return False


def units(via: pl.DataFrame, pf: pl.DataFrame, names: dict[str, dict[str, date]]) -> pl.DataFrame:
    """The rows of ``via`` (patents the bridge would give to a company) whose assignee looks
    like a unit of it, see the module docstring. ``pf`` holds every assignee row with the
    matches by name, ``names`` the names of each company with the first day of each
    (``Matcher.company_names``): a patent granted before every name its assignee resembles
    is not the company's."""
    orgs = pf["organization"].drop_nulls().unique().to_list()
    keys = pl.DataFrame({"organization": orgs, "_key": [norm(o) for o in orgs]})
    via = via.filter(pl.col("organization").is_not_null()).join(keys, on="organization")
    link = ["_key", "company"]
    # patents another owner of which is the company itself, by name
    held = pf.filter(pl.col("company").is_not_null()).select("patent_id", "company").unique()
    row = via.unique(["patent_id", "assignee_sequence", "company"]).join(
        held.with_columns(pl.lit(1).alias("_with")), on=["patent_id", "company"], how="left"
    )
    g = row.group_by(link).agg(
        pl.col("patent_id").n_unique().alias("n"),
        pl.col("_with").sum().alias("n_with"),
        pl.col("patent_date").min().alias("_lo"),
        pl.col("patent_date").max().alias("_hi"),
    )
    every = (
        pf.join(keys, on="organization")
        .filter(pl.col("_key").is_in(g["_key"].unique().implode()))
        .select("_key", "patent_id", "patent_date")
        .unique()
    )
    total = (
        g.select(*link, "_lo", "_hi")
        .join(every, on="_key")
        .filter(pl.col("patent_date").is_between("_lo", "_hi"))
        .group_by(link)
        .agg(pl.len().alias("n_all"))
    )
    g = g.join(total, on=link)
    common = Counter(w for ns in names.values() for w in {w for n in ns for w in n.split()})
    first = [
        min((a for n, a in names.get(c, {}).items() if resembles(k, {n}, common)), default=None)
        for k, c in g.select(link).iter_rows()
    ]
    g = g.with_columns(pl.Series("_since", first, dtype=pl.Date))
    good = g.filter(
        pl.col("_since").is_not_null()
        | (
            (pl.col("n") >= BRIDGE_UNIT)
            & (pl.col("n") >= BRIDGE_UNIT_SHARE * pl.col("n_all"))
            & (pl.col("n_with") < 0.5 * pl.col("n"))
        )
    )
    via = via.join(good.select(*link, "_since"), on=link)
    since = pl.col("_since")
    return via.filter(since.is_null() | (pl.col("patent_date") >= since)).drop("_key", "_since")


def patent_firms(matcher: Matcher | None = None) -> pl.DataFrame:
    """One row per patent x assignee x mapped security (see module docstring)."""
    matcher = matcher or Matcher.load()
    pt = patents().filter(
        (pl.col("patent_date") >= START)
        & ~pl.col("withdrawn")
        & pl.col("patent_date").is_not_null()
    )
    asg = assignees().join(pt.select("patent_id", "patent_date"), on="patent_id", how="inner")
    log.info("patents: %d grants since %s, %d assignee rows", len(pt), START, len(asg))
    orgs = asg.filter(pl.col("organization").is_not_null())
    pairs = orgs.select("organization", "patent_date").unique()
    mapped = matcher.map_events(pairs, "organization", "patent_date")
    company = {
        sid: (matcher.lines.get(sid) or [sid])[0]
        for sid in mapped["security_id"].drop_nulls().unique()
    }
    mapped = mapped.with_columns(
        pl.col("security_id").replace_strict(company, default=None).alias("company")
    )
    pf = asg.join(mapped, on=["organization", "patent_date"], how="left")
    pf = pf.join(kpss(), on="patent_id", how="left")

    # KPSS permno bridge for assignees without a name match
    since = (
        matcher.match_names(pairs["organization"].unique().to_list())
        .filter(pl.col("security_id").is_not_null())
        .group_by(pl.col("raw_name").alias("organization"), "security_id")
        .agg(pl.col("valid_from").min().alias("named_from"))
    )
    br = bridge(pf.join(since, on=["organization", "security_id"], how="left"))
    unm = pf.filter(pl.col("security_id").is_null() & pl.col("permno").is_not_null()).drop(
        "security_id", "map_method", "n_lines", "company"
    )
    out = matcher.outside(unm["organization"].drop_nulls().unique().to_list())
    not_ours = (
        unm.select("organization", "patent_date")
        .unique()
        .join(out, left_on="organization", right_on="raw_name")
        .filter(pl.col("patent_date").is_between("valid_from", "valid_to"))
        .select("organization", "patent_date")
        .unique()
    )
    via = (
        unm.join(not_ours, on=["organization", "patent_date"], how="anti")
        .filter(~pl.col("organization").fill_null("").str.contains(NOT_A_UNIT))
        .join(br.drop("n_matched", "purity"), on="permno", how="inner")
        .filter(pl.col("patent_date").is_between(pl.col("lo"), pl.col("hi")))
        .drop("lo", "hi")
    )
    via = (
        via.join(_life(), on="security_id")
        .filter(pl.col("patent_date").is_between(pl.col("start_date"), pl.col("end_date")))
        .drop("start_date", "end_date")
        .pipe(units, pf, matcher.company_names())
        .with_columns(
            pl.lit("kpss_permno").alias("map_method"),
            pl.len().over("patent_id", "assignee_sequence").cast(pl.Int32).alias("n_lines"),
        )
    )
    keep = pf.filter(~(pl.col("security_id").is_null() & pl.col("permno").is_not_null()))
    rest = unm.join(
        via.select("patent_id", "assignee_sequence").unique(),
        on=["patent_id", "assignee_sequence"],
        how="anti",
    ).with_columns(
        pl.lit(None, pl.String).alias("security_id"),
        pl.lit(None, pl.String).alias("map_method"),
        pl.lit(None, pl.Int32).alias("n_lines"),
        pl.lit(None, pl.String).alias("company"),
    )
    pf = pl.concat([keep, via, rest], how="diagonal_relaxed")
    pf = pf.join(pt.drop("patent_date", "withdrawn"), on="patent_id", how="left")
    known = _sessions(pf["patent_date"])
    xi_known = _sessions(pf["patent_date"], after=2)
    return pf.with_columns(
        pl.col("patent_date").replace_strict(known, return_dtype=pl.Date).alias("known"),
        pl.when(pl.col("xi_nominal").is_not_null())
        .then(pl.col("patent_date").replace_strict(xi_known, return_dtype=pl.Date))
        .alias("xi_known"),
    ).select(
        "patent_id",
        "patent_type",
        "patent_date",
        "known",
        "filing_date",
        "num_claims",
        "assignee_sequence",
        "assignee_id",
        "organization",
        "assignee_type",
        "share",
        "security_id",
        "company",
        "map_method",
        "n_lines",
        "permno",
        "xi_nominal",
        "xi_real",
        "xi_known",
        "cites_total",
    )


def citations(cited: pl.DataFrame) -> pl.DataFrame:
    """Citations to the ``cited`` patents (column patent_id) from every US patent:
    citing_id, cited_id. The 10 GB TSV is extracted to a temporary file next to the raw
    data, scanned and deleted; the result is kept as ``CITATIONS_DERIVED`` with the id set
    it covers (``CITED_IDS``), and recomputed only when ``cited`` has ids outside it. The
    build passes every mapped patent plus every KPSS (CRSP-matched) patent, so better name
    matching later rarely forces a rescan."""
    ids = cited["patent_id"].unique()
    if CITATIONS_DERIVED.exists() and CITED_IDS.exists():
        have = pl.read_parquet(CITED_IDS)["patent_id"]
        if ids.is_in(have.implode()).all():
            return pl.read_parquet(CITATIONS_DERIVED)
    zpath = RAW / "patentsview" / "g_us_patent_citation.tsv.zip"
    download_file(ZENODO.format(name=zpath.name), zpath)
    with tempfile.TemporaryDirectory(dir=RAW) as tmp:
        with zipfile.ZipFile(zpath) as z:
            member = z.namelist()[0]
            z.extract(member, tmp)
        lf = pl.scan_csv(
            Path(tmp) / member,
            separator="\t",
            quote_char='"',
            schema_overrides={"patent_id": pl.String, "citation_patent_id": pl.String},
            infer_schema=False,
        )
        out = (
            lf.select(
                pl.col("patent_id").alias("citing_id"),
                pl.col("citation_patent_id").alias("cited_id"),
            )
            .filter(pl.col("cited_id").is_in(ids.implode()))
            .unique()
            .collect(engine="streaming")
        )
    write_parquet_atomic(out, CITATIONS_DERIVED)
    write_parquet_atomic(pl.DataFrame({"patent_id": ids}), CITED_IDS)
    return out


def weekly(
    pf: pl.DataFrame,
    cites: pl.DataFrame,
    grant_dates: pl.DataFrame,
    life: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """security_id x grant week counts (see module docstring), to the last trading day of each
    security in ``life`` (security_id, end_date): citations go on for ever."""
    m = pf.filter(pl.col("security_id").is_not_null())
    grants = m.group_by("security_id", "patent_date", "known").agg(
        pl.col("patent_id").n_unique().alias("patents"),
        pl.col("share").sum().alias("patents_frac"),
        (pl.col("num_claims") * pl.col("share")).sum().alias("claims"),
        (pl.col("xi_nominal") * pl.col("share")).sum().alias("xi_nominal"),
        (pl.col("xi_real") * pl.col("share")).sum().alias("xi_real"),
        pl.col("xi_known").max().alias("xi_known"),
    )
    owners = m.select(
        pl.col("patent_id").alias("cited_id"),
        "security_id",
        "share",
        pl.col("patent_date").alias("cited_date"),
    )
    rc = (
        cites.join(
            grant_dates.rename({"patent_id": "citing_id", "patent_date": "citing_date"}),
            on="citing_id",
        )
        .join(owners, on="cited_id")
        .filter(pl.col("citing_date") > pl.col("cited_date"))
        .group_by("security_id", pl.col("citing_date").alias("patent_date"))
        .agg(pl.col("share").sum().alias("cites_received"))
    )
    out = grants.join(rc, on=["security_id", "patent_date"], how="full", coalesce=True)
    if life is not None:
        out = (
            out.join(life.select("security_id", "end_date"), on="security_id", how="left")
            .filter(pl.col("end_date").is_null() | (pl.col("patent_date") <= pl.col("end_date")))
            .drop("end_date")
        )
    known = _sessions(out["patent_date"])
    return (
        out.with_columns(
            pl.col("patent_date").replace_strict(known, return_dtype=pl.Date).alias("known"),
            pl.col("patents").fill_null(0),
            pl.col("patents_frac").fill_null(0.0),
            pl.col("cites_received").fill_null(0.0),
        )
        .rename({"patent_date": "grant_date"})
        .sort("security_id", "grant_date")
    )


def build(matcher: Matcher | None = None) -> dict[str, pl.DataFrame]:
    pf = patent_firms(matcher)
    write_parquet_atomic(pf, CLEAN / "patent_firms.parquet")
    log.info("patent_firms: %d rows, %d mapped", len(pf), pf["security_id"].is_not_null().sum())
    cited = (
        pf.filter(pl.col("security_id").is_not_null() | pl.col("permno").is_not_null())
        .select("patent_id")
        .unique()
    )
    cites = citations(cited)
    grant_dates = patents().select("patent_id", "patent_date")
    wk = weekly(pf, cites, grant_dates, _life())
    write_parquet_atomic(wk, CLEAN / "weekly.parquet")
    log.info("weekly: %d rows", len(wk))
    return {"patent_firms": pf, "weekly": wk}


def validate(pf: pl.DataFrame | None = None) -> pl.DataFrame:
    """Agreement of name matches with KPSS permnos: for each permno with name-matched
    patents, the share of its matched patents on its main company (1.0 = consistent)."""
    pf = pf if pf is not None else pl.read_parquet(CLEAN / "patent_firms.parquet")
    m = pf.filter(
        pl.col("security_id").is_not_null()
        & pl.col("permno").is_not_null()
        & (pl.col("map_method") != "kpss_permno")
    )
    by = m.group_by("permno", "company").agg(pl.col("patent_id").n_unique().alias("n"))
    tot = by.group_by("permno").agg(
        pl.col("n").sum().alias("n_matched"), pl.col("n").max().alias("n_top")
    )
    return tot.with_columns((pl.col("n_top") / pl.col("n_matched")).alias("purity")).sort(
        "n_matched", descending=True
    )
