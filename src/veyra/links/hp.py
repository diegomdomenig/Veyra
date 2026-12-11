"""Hoberg-Phillips text-based industries: TNIC-3 pairwise similarity and FIC industries.

**Source.** The Hoberg-Phillips Data Library (hobergphillips.tuck.dartmouth.edu): TNIC-3
(``tnic3_data.zip``: year, gvkey1, gvkey2, score; 1988-2023 in the November 2024 release)
and the fixed FIC-25 ... FIC-500 industries (``fic_data.zip``: gvkey, year, icodeN; 1996-2015,
no longer updated). Scores are cosine similarities of 10-K business descriptions minus the
TNIC-3 inclusion threshold (calibrated so that as many pairs are linked as share a SIC3), so
a score near zero is a pair that just made the cut. Kept raw in ``data/raw/links/
hoberg_phillips/``.

**Bridge to our securities.** The files have Compustat gvkeys only. The free ``farr`` R
package (Gow, MIT licence, CRAN 1.1.1, 2026-10) ships ``gvkey_ciks``: gvkey, iid, CIK and
the first and last filing dates of each link (49,089 rows; read with ``veyra.links.rdata``,
no R needed). A gvkey's CIK for year t is any CIK linked to it at some time from Jan 1 of t
to Dec 31 of t+1 (when that year's 10-K is filed); the CIK's securities are those whose
validated CIK history (``security_ciks.parquet``) covers that window. Share classes of one
company all get its edges. The bridge reaches 95% of universe members' CIKs in 2004-2008
and 98-100% from 2012; 74-84% of members have a TNIC-3 neighbour among members (the rest:
no TNIC record that year, such as foreign filers and firms new to CRSP, or no peer above the
threshold; Exxon's 10-K text has almost none). The link table is fitted with hindsight (as is our CUSIP map); only identities, not
values, come from it.

**Point in time.** TNIC year t is built from the 10-Ks of fiscal years ending in calendar
year t (Readme technical note 3: "year" is the first four digits of Compustat's datadate,
not lagged). The last of those 10-Ks (December fiscal year ends, smaller filers: 90 days,
plus 15 with an NT 10-K) is due by mid-April of t+1, and the scores of every pair depend on
the whole year's cross-section (word screens and the threshold are per year). So year t is
``known`` from the first session on or after ``KNOWN_MONTH_DAY`` (July 1) of t+1: 2.5 months
of margin after the last regular deadline, and never before every input was public.
Caveats: (1) Hoberg and Phillips release with a lag of a year or more (2023 data was posted
in November 2024), so in live trading the latest year would have to be rebuilt from EDGAR;
for a backtest the July rule is what a self-built TNIC would allow. (2) The library is
re-estimated with each release, so old years are the current vintage, not as first posted.
(3) Firms must be in CRSP and Compustat in year t (survivors of that year, which is fine).
"""

from __future__ import annotations

import io
import logging
import zipfile
from datetime import date
from pathlib import Path

import httpx
import polars as pl

from veyra.links import common, rdata

log = logging.getLogger(__name__)

HP_BASE = "https://hobergphillips.tuck.dartmouth.edu/idata/"
HP_FILES = ("tnic3_data.zip", "fic_data.zip", "Readme_tnic3.txt", "Readme_fic.txt")
FARR_URL = "https://cran.r-project.org/src/contrib/farr_1.1.1.tar.gz"
RAW_HP = common.RAW / "hoberg_phillips"
RAW_FARR = common.RAW / "farr"
BRIDGE_PATH = common.CLEAN / "gvkey_bridge.parquet"
FIC_PATH = common.CLEAN / "fic_industries.parquet"

FIRST_YEAR = 2003  # TNIC year 2003 is known mid-2004, the start of our data
KNOWN_MONTH_DAY = (7, 1)
TOP_K = 100
FIC_LEVEL = "icode300"
# scores above this (top 0.05%) are near-identical business descriptions: parent and
# subsidiary or tracking stock (DNB/MCO, GM/EDS, LMC/LVNTA), or the HP crawler reading the
# wrong company's 10-K (Loews scores 0.6 against Lowe's every year 2003-2019)
SHARED_TEXT = 0.5


# --------------------------------------------------------------------------------------------
# Download
# --------------------------------------------------------------------------------------------


def download(refresh: bool = False) -> list[Path]:
    """Fetch the TNIC-3 and FIC zips and readmes, and the farr package source (resumable:
    files on disk are skipped)."""
    RAW_HP.mkdir(parents=True, exist_ok=True)
    RAW_FARR.mkdir(parents=True, exist_ok=True)
    todo = [(HP_BASE + f, RAW_HP / f) for f in HP_FILES]
    todo.append((FARR_URL, RAW_FARR / FARR_URL.rsplit("/", 1)[1]))
    out = []
    with httpx.Client(headers={"User-Agent": common.USER_AGENT}, timeout=600,
                      follow_redirects=True) as client:  # fmt: skip
        for url, path in todo:
            if path.exists() and not refresh:
                out.append(path)
                continue
            tmp = path.with_suffix(path.suffix + ".part")
            with client.stream("GET", url) as r:
                r.raise_for_status()
                with open(tmp, "wb") as fh:
                    for chunk in r.iter_bytes(1 << 20):
                        fh.write(chunk)
            tmp.replace(path)
            log.info("hp: downloaded %s", path.name)
            out.append(path)
    return out


# --------------------------------------------------------------------------------------------
# gvkey -> CIK -> security_id
# --------------------------------------------------------------------------------------------


def farr_links() -> pl.DataFrame:
    """gvkey (zero-padded string), cik_int, first_date, last_date from farr's table."""
    import tarfile

    tgz = RAW_FARR / FARR_URL.rsplit("/", 1)[1]
    with tarfile.open(tgz) as tf:
        raw = tf.extractfile("farr/data/gvkey_ciks.rda").read()  # type: ignore[union-attr]
    tmp = RAW_FARR / "gvkey_ciks.rda"
    if not tmp.exists():
        tmp.write_bytes(raw)
    obj = rdata.read(tmp)["gvkey_ciks"]
    df = pl.DataFrame(rdata.to_columns(obj))
    return (
        df.with_columns(
            pl.col("gvkey").cast(pl.Int64), pl.col("cik").cast(pl.Int64).alias("cik_int")
        )  # fmt: skip
        .group_by("gvkey", "cik_int")
        .agg(pl.col("first_date").min(), pl.col("last_date").max())
    )


def bridge(years: list[int], links: pl.DataFrame | None = None,
           sc: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """(year, gvkey, security_id, cik_int) for each TNIC year: CIK links active from Jan 1
    of the year to Dec 31 of the next, then securities whose CIK history covers that
    window."""
    links = farr_links() if links is None else links
    sc = common.security_ciks() if sc is None else sc
    yrs = pl.DataFrame({"year": years}).with_columns(
        pl.date(pl.col("year"), 1, 1).alias("lo"), pl.date(pl.col("year") + 1, 12, 31).alias("hi")
    )
    g = links.join(yrs, how="cross").filter(
        (pl.col("first_date") <= pl.col("hi")) & (pl.col("last_date") >= pl.col("lo"))
    )
    # security_ciks first/last are month ends of the monthly snapshots: allow a month
    s = sc.select("security_id", "cik_int", pl.col("first").dt.offset_by("-1mo").alias("sf"),
                  pl.col("last").dt.offset_by("1mo").alias("sl"))  # fmt: skip
    b = g.join(s, on="cik_int").filter(
        (pl.col("sf") <= pl.col("hi")) & (pl.col("sl") >= pl.col("lo"))
    )
    return b.select("year", "gvkey", "security_id", "cik_int").unique().sort("year", "gvkey")


def known_for_year(year: int) -> date:
    return common.on_or_after(date(year + 1, *KNOWN_MONTH_DAY))


# --------------------------------------------------------------------------------------------
# TNIC-3 edges
# --------------------------------------------------------------------------------------------


def read_tnic(path: Path | None = None, first_year: int = FIRST_YEAR) -> pl.DataFrame:
    path = RAW_HP / "tnic3_data.zip" if path is None else path
    with zipfile.ZipFile(path) as z:
        name = next(n for n in z.namelist() if n.endswith(".txt") and "data" in n.lower())
        raw = z.read(name)
    df = pl.read_csv(io.BytesIO(raw), separator="\t", schema_overrides={
        "year": pl.Int32, "gvkey1": pl.Int64, "gvkey2": pl.Int64, "score": pl.Float64})  # fmt: skip
    return df.filter(pl.col("year") >= first_year)


def tnic_edges(tnic: pl.DataFrame, br: pl.DataFrame, nodes: set[str] | None) -> pl.DataFrame:
    """Map gvkey pairs to security pairs. A security reached through two gvkeys in one year
    (rare: predecessor and successor) keeps its highest score per partner."""
    b = br.select("year", "gvkey", "security_id")
    if nodes is not None:
        b = b.filter(pl.col("security_id").is_in(nodes))
    e = (
        tnic.filter(pl.col("gvkey1") != pl.col("gvkey2"))
        .join(b.rename({"gvkey": "gvkey1", "security_id": "src_id"}), on=["year", "gvkey1"])
        .join(b.rename({"gvkey": "gvkey2", "security_id": "dst_id"}), on=["year", "gvkey2"])
        .group_by("year", "src_id", "dst_id")
        .agg(
            pl.col("score").max().alias("weight"),
            pl.col("gvkey1").first(),
            pl.col("gvkey2").first(),
        )  # fmt: skip
    )
    known = {y: known_for_year(y) for y in e["year"].unique().to_list()}
    return e.with_columns(
        pl.date(pl.col("year"), 12, 31).alias("period"),
        pl.col("year").replace_strict(known, return_dtype=pl.Date).alias("known"),
    )


def build_tnic(k: int | None = TOP_K) -> pl.DataFrame:
    """Write ``edges_tnic3.parquet`` and ``gvkey_bridge.parquet``."""
    download()
    tnic = read_tnic()
    years = sorted(tnic["year"].unique().to_list())
    br = bridge(years)
    from veyra.ingest.storage import write_parquet_atomic

    write_parquet_atomic(br, BRIDGE_PATH)
    e = tnic_edges(tnic, br, set(common.ever_members()))
    edges = common.finish(e, k=k).with_columns(
        pl.col("year").cast(pl.Int16), (pl.col("weight") > SHARED_TEXT).alias("shared_text")
    )
    common.write_edges("tnic3", edges)
    return edges


# --------------------------------------------------------------------------------------------
# FIC industries
# --------------------------------------------------------------------------------------------


def read_fic(path: Path | None = None) -> pl.DataFrame:
    path = RAW_HP / "fic_data.zip" if path is None else path
    with zipfile.ZipFile(path) as z:
        name = next(n for n in z.namelist() if n.endswith(".txt") and "fic_data" in n.lower())
        raw = z.read(name)
    return pl.read_csv(io.BytesIO(raw), separator="\t", infer_schema_length=10000).with_columns(
        pl.col("gvkey").cast(pl.Int64), pl.col("year").cast(pl.Int32)
    )


def build_fic(level: str = FIC_LEVEL) -> pl.DataFrame:
    """Write ``fic_industries.parquet`` (security_id, year, every icodeN, known) and
    ``edges_fic.parquet``: members of one FIC-300 industry (by default) linked with weight
    1 / (industry size among our nodes - 1)."""
    download()
    fic = read_fic().filter(pl.col("year") >= FIRST_YEAR)
    br = bridge(sorted(fic["year"].unique().to_list()))
    nodes = set(common.ever_members())
    known = {y: known_for_year(y) for y in fic["year"].unique().to_list()}
    ind = (
        fic.join(br.select("year", "gvkey", "security_id"), on=["year", "gvkey"])
        .filter(pl.col("security_id").is_in(nodes))
        .with_columns(pl.col("year").replace_strict(known, return_dtype=pl.Date).alias("known"))
        .unique(["year", "security_id"], keep="first")
        .sort("year", "security_id")
    )
    from veyra.ingest.storage import write_parquet_atomic

    write_parquet_atomic(ind, FIC_PATH)
    x = ind.select("year", "security_id", "known", pl.col(level).alias("ind"))
    e = (
        x.rename({"security_id": "src_id"})
        .join(x.select("year", "ind", pl.col("security_id").alias("dst_id")), on=["year", "ind"])
        .filter(pl.col("src_id") != pl.col("dst_id"))
    )
    size = e.group_by("year", "ind").agg(pl.col("src_id").n_unique().alias("n"))
    e = e.join(size, on=["year", "ind"]).with_columns(
        (1.0 / (pl.col("n") - 1)).alias("weight"), pl.date(pl.col("year"), 12, 31).alias("period")
    )
    edges = common.finish(e.rename({"ind": "fic"}).drop("n"), k=None)
    edges = edges.with_columns(pl.col("year").cast(pl.Int16))
    common.write_edges("fic", edges)
    return edges
