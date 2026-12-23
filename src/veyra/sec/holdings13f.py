"""Form 13F institutional holdings, point in time, mapped to our securities.

**Source.** The SEC's "Form 13F Data Sets" (``DATASETS_PAGE``): one zip per period, holding
the XML part of every 13F-HR / 13F-NT filing (and amendments) as tab-separated tables
(SUBMISSION, COVERPAGE, SUMMARYPAGE, INFOTABLE, OTHERMANAGER, ...), from the start of
mandatory XML filing (2013 Q2) on. Zips are grouped by *filing* date, not report period:
calendar quarters through 2023 (``2013q2_form13f.zip``), then two- and three-month windows
(``01mar2024-31may2024_form13f.zip``). A filing accepted after 17:30 on a window's last
business day lands in the next zip. Raw zips are kept untouched in ``data/raw/sec/13f``.

**Units.** ``VALUE`` is in thousands of dollars in filings made before 2023-01-03 and in
dollars from then on (SEC readme). Thousands of filers got it wrong (about 3,000 reported
dollars before the switch, 8,800 kept reporting thousands after it; a few are off by 10,
100 or 10^6), so the unit is decided per filing, not by date alone: a filing's implied
prices (value / shares over its rows we can price) are compared with our closes and a
median ratio at a power of ten rescales the whole filing (``unit_fix``). Filers who scaled
shares and values alike cannot be seen in prices; their filings are flagged when the total
is far from the filer's usual (``scale_suspect``), and single bad rows by ``px_ratio``.
Values in the clean table are dollars; leave ``suspect`` rows out of aggregates.

**Point in time.** The data sets carry the filing date (``FILING_DATE``) but not the
acceptance time, so a filing is ``known`` from the first session strictly after its filing
date (a filing accepted after 17:30 gets the next business day as filing date, so this is
never earlier than the acceptance + 15:30 rule of ``veyra.sec.filings.known_from``; it
loses the same-day 15:30 window for filings accepted early in the day). Every submission
is its own record: an original 13F-HR, a 13F-HR/A "RESTATEMENT" (a full replacement of the
period's report) and a 13F-HR/A "NEW HOLDINGS" (extra rows, often positions first withheld
under a confidential-treatment request and disclosed months later) each keep their own
accession, filing date and ``known`` date; nothing is overwritten. ``effective_filings`` /
``holdings_asof`` resolve, as of a date, what was public then.

**Mapping CUSIPs to securities** (``build_map`` -> ``cusip_map.parquet``). 13F rows identify
a security by CUSIP and issuer name; we have neither CUSIPs nor a licensed CUSIP master, and
OpenFIGI only knows live CUSIPs. So the mapping is a price fingerprint: for each CUSIP and
quarter, the median over filers of value / shares (``consensus``) is compared with the
close, on the report date, of every security that was ever a universe member and whose
names share a distinctive word with the issuer name. A pair is accepted for runs of
consecutive quarters agreeing within ``PRICE_TOL`` (1%; true pairs agree to 0.0% in the
median quarter, 97.5% within 0.5%), long enough for the name evidence; OpenFIGI answers
(CUSIP -> composite FIGI, matched to ours) add candidates and break ties between share
classes. Validity is the interval of quarters a pair won; a quarter whose prices disagree
ends it (a CUSIP filers keep using after a merger, ticker reuse). Rejected candidates stay
in the map with the reason.
"""

from __future__ import annotations

import io
import logging
import re
import shutil
import zipfile
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

SEC_WWW = "https://www.sec.gov"
DATASETS_PAGE = f"{SEC_WWW}/data-research/sec-markets-data/form-13f-data-sets"
RAW_13F = config.RAW_DIR / "sec" / "13f"
MANIFEST = RAW_13F / "manifest.parquet"
CLEAN_SEC = config.DATA_DIR / "clean" / "sec"
HOLDINGS_PATH = CLEAN_SEC / "holdings_13f.parquet"
FILINGS_PATH = CLEAN_SEC / "filings_13f.parquet"
CUSIP_MAP_PATH = CLEAN_SEC / "cusip_map.parquet"
MCAP_PATH = config.DATA_DIR / "clean" / "links" / "mcap_quarter_end.parquet"  # links.ownership

ZIP_RE = re.compile(r'href="([^"]*form-13f-data-sets/[^"]+_form13f\.zip)"', re.I)


# --------------------------------------------------------------------------------------------
# Download
# --------------------------------------------------------------------------------------------


def list_datasets(client) -> list[str]:
    """Absolute URLs of every data set zip linked from the SEC page, oldest first."""
    html = client.get_bytes(DATASETS_PAGE).decode("utf-8", "replace")
    urls = {u if u.startswith("http") else SEC_WWW + u for u in ZIP_RE.findall(html)}
    return sorted(urls, key=lambda u: _zip_period(Path(u).name)[0])


def download(refresh: bool = False) -> pl.DataFrame:
    """Fetch every data set zip not yet on disk (all if ``refresh``) into ``RAW_13F``.
    Zips are written atomically, so an interrupted run resumes where it stopped."""
    from veyra.sec.client import SecClient, check_zip

    RAW_13F.mkdir(parents=True, exist_ok=True)
    old = pl.read_parquet(MANIFEST) if MANIFEST.exists() else None
    rows = []
    with SecClient(max_rps=4) as client:
        urls = list_datasets(client)
        log.info("13F data sets: %d listed", len(urls))
        for url in urls:
            path = RAW_13F / Path(url).name
            if path.exists() and not refresh:
                continue
            body = client.get_bytes(url)
            check_zip(io.BytesIO(body), url)
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(body)
            tmp.replace(path)
            rows.append(
                {"file": path.name, "url": url, "bytes": len(body), "fetched_at": datetime.now(UTC)}
            )
            log.info("13F: %s (%.0f MB)", path.name, len(body) / 1e6)
    new = pl.DataFrame(
        rows,
        schema={"file": pl.String, "url": pl.String, "bytes": pl.Int64,
                "fetched_at": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    if old is not None:
        new = pl.concat([old.filter(~pl.col("file").is_in(new["file"])), new])
    write_parquet_atomic(new.sort("file"), MANIFEST)
    return new


_MON = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}  # fmt: skip


def _zip_period(name: str) -> tuple[str, str]:
    """(first, last) filing date covered by a data set zip, as ISO strings, from its name."""
    m = re.match(r"(\d{4})q([1-4])_", name)
    if m:
        y, q = int(m[1]), int(m[2])
        ends = {1: "03-31", 2: "06-30", 3: "09-30", 4: "12-31"}
        return f"{y}-{3 * q - 2:02d}-01", f"{y}-{ends[q]}"
    m = re.match(r"(\d{2})([a-z]{3})(\d{4})-(\d{2})([a-z]{3})(\d{4})_", name.lower())
    if m:
        a = f"{m[3]}-{_MON[m[2]]:02d}-{m[1]}"
        b = f"{m[6]}-{_MON[m[5]]:02d}-{m[4]}"
        return a, b
    return name, name


# --------------------------------------------------------------------------------------------
# Parse: one staged pair of tables per zip
# --------------------------------------------------------------------------------------------

STAGE_DIR = CLEAN_SEC / "13f_stage"

_CUSIP_VALUES = {**{str(i): i for i in range(10)},
                 **{chr(ord("A") + i): 10 + i for i in range(26)}, "*": 36, "@": 37, "#": 38}  # fmt: skip


def cusip_check_digit(base8: str) -> str | None:
    """The CUSIP check digit of an 8-character base (modulus 10, double-add-double)."""
    total = 0
    for i, ch in enumerate(base8):
        v = _CUSIP_VALUES.get(ch)
        if v is None:
            return None
        if i % 2 == 1:
            v *= 2
        total += v // 10 + v % 10
    return str((10 - total % 10) % 10)


def cusip_valid(c: str | None) -> bool:
    return bool(c) and len(c) == 9 and cusip_check_digit(c[:8]) == c[8]


def normalize_cusip(raw: str | None) -> str | None:
    """Clean a CUSIP as filed. Filers drop leading zeros (``4225108`` for ``004225108``), pad
    with spaces, use lower case or leave out the check digit; the repaired form is returned
    when it has a valid check digit, else the cleaned string as is (still usable as a key)."""
    if raw is None:
        return None
    c = re.sub(r"[^0-9A-Z*@#]", "", raw.upper())
    if not c:
        return None
    if len(c) >= 9:
        return c[:9]
    padded = c.zfill(9)
    if cusip_valid(padded):
        return padded
    if len(c) == 8:  # check digit left out
        d = cusip_check_digit(c)
        if d is not None:
            return c + d
    return padded


def _tsv(z: zipfile.ZipFile, name: str) -> pl.DataFrame:
    """A table of the zip, every column as a string (the files are unquoted TSV)."""
    member = next((n for n in z.namelist() if n.upper().endswith(name)), None)
    if member is None:
        return pl.DataFrame()
    return pl.read_csv(
        z.read(member), separator="\t", quote_char=None, infer_schema=False,
        truncate_ragged_lines=True, encoding="utf8-lossy",
    )  # fmt: skip


def _date(col: str) -> pl.Expr:
    return pl.col(col).str.strip_chars().str.to_date("%d-%b-%Y", strict=False)


def _int(col: str) -> pl.Expr:
    return pl.col(col).str.strip_chars().str.replace_all(",", "").cast(pl.Int64, strict=False)


def _str(col: str) -> pl.Expr:
    s = pl.col(col).str.strip_chars()
    return pl.when(s == "").then(None).otherwise(s)


def parse_zip(path: Path) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(submissions, info table rows) of one data set zip, typed, values in the units filed."""
    with zipfile.ZipFile(path) as z:
        sub, cover, summary, info = (
            _tsv(z, f"{t}.TSV") for t in ("SUBMISSION", "COVERPAGE", "SUMMARYPAGE", "INFOTABLE")
        )
    subs = (
        sub.select(
            _str("ACCESSION_NUMBER").alias("accession"),
            _str("CIK").cast(pl.Int64, strict=False).alias("filer_cik"),
            _str("SUBMISSIONTYPE").alias("form"),
            _date("PERIODOFREPORT").alias("period"),
            _date("FILING_DATE").alias("filed"),
        )
        .join(
            cover.select(
                _str("ACCESSION_NUMBER").alias("accession"),
                _str("FILINGMANAGER_NAME").alias("filer_name"),
                _str("REPORTTYPE").alias("report_type"),
                _str("ISAMENDMENT").alias("is_amendment"),
                _int("AMENDMENTNO").alias("amendment_no"),
                _str("AMENDMENTTYPE").str.to_uppercase().alias("amendment_type"),
                _str("CONFDENIEDEXPIRED").alias("conf_denied_expired"),
                _date("DATEDENIEDEXPIRED").alias("date_denied_expired"),
                _date("DATEREPORTED").alias("date_reported"),
                _str("REASONFORNONCONFIDENTIALITY").alias("reason_non_conf"),
                _str("FORM13FFILENUMBER").alias("file_number"),
            ),
            on="accession",
            how="left",
        )
        .join(
            summary.select(
                _str("ACCESSION_NUMBER").alias("accession"),
                _int("OTHERINCLUDEDMANAGERSCOUNT").alias("n_other_managers"),
                _int("TABLEENTRYTOTAL").alias("table_entries"),
                _int("TABLEVALUETOTAL").alias("table_value_filed"),
                _str("ISCONFIDENTIALOMITTED").alias("conf_omitted"),
            )
            if summary.height
            else pl.DataFrame(schema={"accession": pl.String}),
            on="accession",
            how="left",
        )
        .with_columns(pl.lit(path.name).alias("dataset"))
    )
    raw_cusips = info["CUSIP"].unique().to_list()
    cmap = {c: normalize_cusip(c) for c in raw_cusips}
    rows = info.select(
        _str("ACCESSION_NUMBER").alias("accession"),
        pl.col("CUSIP").replace_strict(cmap, default=None, return_dtype=pl.String).alias("cusip"),
        _str("NAMEOFISSUER").str.to_uppercase().alias("issuer"),
        _str("TITLEOFCLASS").str.to_uppercase().alias("title"),
        (_str("FIGI") if "FIGI" in info.columns else pl.lit(None, pl.String)).alias("figi"),
        _int("VALUE").alias("value_filed"),
        _int("SSHPRNAMT").alias("shares"),
        _str("SSHPRNAMTTYPE").str.to_uppercase().alias("sh_prn"),
        _str("PUTCALL").str.to_uppercase().alias("put_call"),
        _str("INVESTMENTDISCRETION").str.to_uppercase().alias("discretion"),
        _int("VOTING_AUTH_SOLE").alias("vote_sole"),
        _int("VOTING_AUTH_SHARED").alias("vote_shared"),
        _int("VOTING_AUTH_NONE").alias("vote_none"),
    )
    return subs, rows


def stage(refresh: bool = False) -> list[Path]:
    """Parse every downloaded zip into ``STAGE_DIR`` (skipping zips already staged)."""
    STAGE_DIR.mkdir(parents=True, exist_ok=True)
    out = []
    for z in sorted(RAW_13F.glob("*_form13f.zip"), key=lambda p: _zip_period(p.name)[0]):
        info_p = STAGE_DIR / f"{z.stem}.info.parquet"
        subs_p = STAGE_DIR / f"{z.stem}.subs.parquet"
        if refresh or not (info_p.exists() and subs_p.exists()):
            subs, rows = parse_zip(z)
            write_parquet_atomic(rows, info_p)
            write_parquet_atomic(subs, subs_p)
            log.info("13F staged %s: %d filings, %d rows", z.name, subs.height, rows.height)
        out.append(info_p)
    return out


# --------------------------------------------------------------------------------------------
# Filings: one record per submission, with its point-in-time dates
# --------------------------------------------------------------------------------------------

DOLLARS_FROM = date(2023, 1, 3)  # filings from this date report VALUE in dollars, not $000


def sessions() -> pl.Series:
    """Every NYSE session we have bars for (sorted dates)."""
    from veyra.clean import prices

    return prices.scan().select("date").unique().collect()["date"].sort()


def known_after(filed: pl.Expr, sess: pl.Series) -> pl.Expr:
    """First session strictly after the filing date: the data sets give no acceptance time,
    and a filing accepted after 17:30 already carries the next business day as its filing
    date, so the next session is always late enough for a 15:30 decision."""
    s = sess.sort()
    return filed.map_batches(
        lambda d: pl.Series(
            [
                None if x is None or i >= len(s) else s[i]
                for x, i in zip(d, s.search_sorted(d, side="right"), strict=True)
            ],  # a null sorts first: without the check it would get the first session
            dtype=pl.Date,
        ),
        return_dtype=pl.Date,
    )


def build_filings(sess: pl.Series | None = None) -> pl.DataFrame:
    """All staged submissions as one table (``filings_13f.parquet`` before unit checks).

    A submission appearing in two zips (it should not) keeps its earliest filing date.
    ``value_scale`` is the date rule (1000 before ``DOLLARS_FROM``, else 1); ``holdings`` may
    revise it per filing from prices."""
    sess = sessions() if sess is None else sess
    subs = pl.concat(
        [pl.read_parquet(p) for p in sorted(STAGE_DIR.glob("*.subs.parquet"))], how="diagonal"
    )
    return (
        subs.sort("filed")
        .unique("accession", keep="first")
        .with_columns(
            known_after(pl.col("filed"), sess).alias("known"),
            pl.col("filer_cik").cast(pl.Int32),
            pl.when(pl.col("filed") < DOLLARS_FROM).then(1000.0).otherwise(1.0).alias("scale_rule"),
            pl.col("amendment_type").fill_null(
                pl.when(pl.col("form").str.ends_with("/A")).then(pl.lit("UNSPECIFIED"))
            ),
        )
        .sort("filed", "accession")
    )


# --------------------------------------------------------------------------------------------
# Prices and names of our securities
# --------------------------------------------------------------------------------------------

FUND_TYPES = ("ETP", "Closed-End Fund", "Open-End Fund", "Mutual Fund", "Unit Inv Tr", "BDC")
PRICE_TOL = 0.01  # |log(13F implied price / our close)| for a CUSIP-quarter to validate
MIN_VALUE_FOR_PRICE = 100_000.0  # rows below this carry too much rounding (values in $000)
QUARTER_ENDS = ("03-31", "06-30", "09-30", "12-31")


def candidate_ids() -> list[str]:
    """Securities we map to: every security that was ever a universe member."""
    u = pl.read_parquet(config.universe_path(),
                        columns=["security_id", "member"])  # fmt: skip
    return sorted(u.filter("member")["security_id"].unique().to_list())


def period_closes(periods: list[date], ids: list[str], sess: pl.Series) -> pl.DataFrame:
    """(security_id, period, session, close, ticker): the close of the last session on or
    before each report period end, as traded (not split-adjusted, like 13F share counts)."""
    from veyra.clean import prices

    s = sess.sort()
    idx = s.search_sorted(pl.Series(periods, dtype=pl.Date), side="right").cast(pl.Int64) - 1
    sel = [s[int(i)] if i >= 0 else None for i in idx]
    pmap = pl.DataFrame(
        {"period": periods, "session": sel}, schema={"period": pl.Date, "session": pl.Date}
    )
    pmap = pmap.filter(pl.col("period") <= s[-1]).drop_nulls()
    bars = (
        prices.scan()
        .filter(pl.col("date").is_in(pmap["session"].unique().implode()))
        .filter(pl.col("security_id").is_in(pl.Series(ids).implode()))
        .select(
            "security_id",
            pl.col("date").alias("session"),
            "ticker",
            pl.col("close_clean").alias("close"),
        )  # fmt: skip
        .collect()
    )
    return (
        pmap.join(bars, on="session")
        .filter(pl.col("close") > 0)
        .select("security_id", "period", "session", "close", "ticker")
    )


_STOP_WORDS = (
    "INC INCORPORATED CORP CORPORATION CO COMPANY COS LTD LIMITED PLC THE COM COMMON STOCK STK "
    "CL CLASS SHS SH SHARES ORD ORDINARY NEW HLDGS HOLDINGS HOLDING HLDG GROUP GRP NV SA AG SE "
    "LP LLC L P DEL DE MD PA NY NJ PAR VALUE USD CAP SER SERIES AND OF A B C D N V REIT TR "
    "TRUST UNIT UNITS INTL INTERNATIONAL AMER AMERICA AMERICAN NATL NATIONAL FIRST US USA "
    "BANCORP FINL FINANCIAL ENERGY SYS SYSTEMS TECHNOLOGIES TECHNOLOGY TECH INDS INDUSTRIES "
    "PPTYS PROPERTIES REALTY RES RESOURCES SVCS SERVICES ENTMT ENTERTAINMENT PHARMACEUTICALS "
    "THERAPEUTICS BRANDS PARTNERS CAPITAL SOLUTIONS ADR SPONSORED SPONS ADS DEPOSITARY "
    "ENTERPRISES ENTERPRISE GLOBAL WORLDWIDE ACQUISITION ACQ CORPORATION INVESTMENT INVESTMENTS "
    "MANAGEMENT MGMT PUT CALL CALLS PUTS OPTION OPTIONS WT WTS WARRANT WARRANTS RIGHTS"
)
_STOP = frozenset(_STOP_WORDS.split())


def name_tokens(name: str | None) -> list[str]:
    """Distinctive words of an issuer or security name (generic words dropped)."""
    if not name:
        return []
    words = re.sub(r"[^A-Z0-9 ]", " ", name.upper().replace("&", " ").replace("'", "")).split()
    return [w for w in words if len(w) >= 2 and w not in _STOP and not w.isdigit()]


def name_score(issuer: str | None, names: list[str] | None) -> float:
    """Share of the 13F issuer's distinctive words found among a security's names (a word
    matches when equal or, from 4 letters, a prefix of the other: MACHS / MACHINES fails,
    PHARMA / PHARMACEUTICA matches). 13F names are abbreviated by the filer, so this only
    has to separate plausible candidates from absurd ones; prices do the rest."""
    a = name_tokens(issuer)
    if not a or not names:
        return 0.0
    b = {w for n in names for w in name_tokens(n)}
    if not b:
        return 0.0

    def hit(w: str) -> bool:
        if w in b:
            return True
        return len(w) >= 4 and any(len(x) >= 4 and (x.startswith(w) or w.startswith(x)) for x in b)

    return sum(hit(w) for w in a) / len(a)


def security_names(ids: list[str]) -> pl.DataFrame:
    """(security_id, names): every name a security carried in our reference data."""
    keep = pl.Series(ids).implode()
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    parts = [
        tm.select("security_id", "name"),
        pl.read_parquet(
            config.DATA_DIR / "clean" / "security_master.parquet", columns=["security_id", "name"]
        ),  # fmt: skip
    ]
    ciks = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
    if ciks.exists():
        parts.append(
            pl.read_parquet(ciks, columns=["security_id", "names"])
            .explode("names")
            .rename({"names": "name"})
        )
    det = config.RAW_DIR / "ticker_details" / "monthly"
    if det.exists():
        d = pl.scan_parquet(det / "*.parquet").select("ticker", "date", "name").collect()
        segs = tm.select("security_id", "ticker", "start_date", "end_date")
        d = (
            d.join(segs, on="ticker")
            .filter(
                pl.col("date").is_between(
                    pl.col("start_date") - pl.duration(days=31),
                    pl.col("end_date") + pl.duration(days=31),
                )
            )  # fmt: skip
            .select("security_id", "name")
        )
        parts.append(d)
    return (
        pl.concat(parts)
        .filter(pl.col("security_id").is_in(keep))
        .drop_nulls()
        .with_columns(pl.col("name").str.to_uppercase())
        .unique()
        .group_by("security_id")
        .agg(pl.col("name").alias("names"))
    )


# --------------------------------------------------------------------------------------------
# CUSIP consensus prices and the CUSIP -> security map
# --------------------------------------------------------------------------------------------


def is_quarter_end(col: str = "period") -> pl.Expr:
    return pl.col(col).dt.strftime("%m-%d").is_in(QUARTER_ENDS)


def consensus(rows: pl.LazyFrame | pl.DataFrame, filings: pl.DataFrame) -> pl.DataFrame:
    """Per (cusip, period): the median over filers of value / shares (dollars per share),
    the number of filers, total value, and the most common issuer name and class title.

    Share rows (SH) of quarter-end periods with a value large enough to make the $000
    rounding negligible; option rows (whose value is that of the underlying shares) only
    for CUSIPs with no plain rows that quarter, so the option CUSIPs filers invent (issue
    codes 9xx) can be mapped too. Each filing's ``scale`` converts its values to dollars.
    One vote per filer and period: the filer's median, so a manager with many sub-accounts
    (DFND / OTR rows) does not outvote the rest."""
    f = filings.lazy().select("accession", "filer_cik", "period", "scale")
    return (
        rows.lazy()
        .filter((pl.col("sh_prn") == "SH") & (pl.col("shares") > 0) & (pl.col("value_filed") > 0))
        .join(f, on="accession")
        .filter(is_quarter_end())
        .with_columns(
            (pl.col("value_filed") * pl.col("scale")).alias("value"),
            option_flag().is_not_null().alias("opt"),
        )
        .filter(pl.col("value") >= MIN_VALUE_FOR_PRICE)
        .filter(~pl.col("opt") | pl.col("opt").all().over("cusip", "period"))
        .with_columns((pl.col("value") / pl.col("shares")).alias("px"))
        .group_by("cusip", "period", "filer_cik")
        .agg(
            pl.col("px").median(),
            pl.col("value").sum(),
            pl.col("issuer").first(),
            pl.col("title").first(),
        )  # fmt: skip
        .group_by("cusip", "period")
        .agg(
            pl.col("px").median().alias("price"),
            pl.len().alias("n_filers"),
            pl.col("value").sum().alias("value"),
            pl.col("issuer").mode().first().alias("issuer"),
            pl.col("title").mode().first().alias("title"),
        )
        .collect()
    )


def price_candidates(cq: pl.DataFrame, closes: pl.DataFrame, tol: float = PRICE_TOL,
                     min_filers: int = 2) -> pl.DataFrame:  # fmt: skip
    """(cusip, security_id, period) where the CUSIP's consensus price is within ``tol`` (log)
    of the security's close. A bucket join on log price keeps this linear."""
    width = tol
    c = cq.filter(pl.col("n_filers") >= min_filers).select(
        "cusip", "period", pl.col("price").log().alias("lp")
    ).with_columns((pl.col("lp") / width).floor().cast(pl.Int64).alias("b"))  # fmt: skip
    s = closes.select("security_id", "period", pl.col("close").log().alias("lc")).with_columns(
        (pl.col("lc") / width).floor().cast(pl.Int64).alias("b")
    )
    s3 = pl.concat([s.with_columns(pl.col("b") + k) for k in (-1, 0, 1)])
    return (
        c.join(s3, on=["period", "b"])
        .filter((pl.col("lp") - pl.col("lc")).abs() <= tol)
        .select("cusip", "security_id", "period")
    )


def _token_keys(col: str) -> pl.Expr:
    """Distinctive words of a name column, cut to 4 letters (a cheap key for prefix matches)."""
    return pl.col(col).map_elements(
        lambda s: sorted({w[:4] for w in name_tokens(s)}), return_dtype=pl.List(pl.String)
    )


def name_pairs(cq: pl.DataFrame, names: pl.DataFrame) -> pl.DataFrame:
    """(cusip, security_id) whose names share a distinctive word (first 4 letters), over
    every issuer name filers used for the CUSIP and every name the security carried."""
    c = (
        cq.select("cusip", "issuer").drop_nulls().unique()
        .with_columns(_token_keys("issuer").alias("k")).explode("k")
        .select("cusip", "k").drop_nulls().unique()
    )  # fmt: skip
    s = (
        names.explode("names").drop_nulls()
        .with_columns(_token_keys("names").alias("k")).explode("k")
        .select("security_id", "k").drop_nulls().unique()
    )  # fmt: skip
    return c.join(s, on="k").select("cusip", "security_id").unique()


def validate_pairs(pairs: pl.DataFrame, cq: pl.DataFrame, closes: pl.DataFrame,
                   tol: float = PRICE_TOL) -> pl.DataFrame:  # fmt: skip
    """Every quarter in which both a candidate pair's CUSIP has a consensus price and the
    security has a close: the log error and whether it is within ``tol``."""
    return (
        pairs.select("cusip", "security_id")
        .unique()
        .join(cq.select("cusip", "period", "price", "n_filers"), on="cusip")
        .join(closes.select("security_id", "period", "close"), on=["security_id", "period"])
        .with_columns((pl.col("price") / pl.col("close")).log().alias("err"))
        .with_columns((pl.col("err").abs() <= tol).alias("ok"))
    )


def _figi_ids() -> pl.DataFrame:
    """(composite_figi, security_id) from our reference data."""
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet",
                         columns=["security_id", "composite_figi"])  # fmt: skip
    sm = pl.read_parquet(config.DATA_DIR / "clean" / "security_master.parquet",
                         columns=["security_id", "composite_figi"])  # fmt: skip
    return pl.concat([tm, sm]).drop_nulls().unique()


def build_map(
    cq: pl.DataFrame,
    closes: pl.DataFrame,
    names: pl.DataFrame,
    figi: pl.DataFrame | None = None,
    tol: float = PRICE_TOL,
    price_only_quarters: int = 12,
    figi_answers: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """The CUSIP -> security map: one row per validity interval of an accepted pair, and one
    row per rejected candidate pair (``status`` says why; no interval).

    1. Candidates: pairs whose prices agree in at least one quarter and whose names share a
       word (``name_pairs``), pairs whose prices agree in ``price_only_quarters`` quarters,
       and OpenFIGI pairs (``figi``: cusip, security_id).
    2. Every quarter where both are priced is checked (``validate_pairs``) and split into
       runs of consecutive agreeing quarters. A run is kept when it is long enough for the
       evidence behind the pair (``_run_kept``): 3 quarters with a name in common, 2 with a
       strong name match or OpenFIGI, 1 when the pair could only ever be checked once and
       the name or OpenFIGI agrees, ``price_only_quarters`` on prices alone. Runs, not the
       whole history, because a CUSIP outlives the line it named (filers keep using the old
       CUSIP after a merger, and our ticker-based lines can be reused).
       A pair OpenFIGI contradicts (``figi_answers``: the CUSIP is a listing of another of
       our securities, or a fund) is rejected whatever the prices say.
    3. A CUSIP-quarter claimed by several kept runs goes to the best pair: OpenFIGI-confirmed,
       then best name score, then smallest price error (share classes at similar prices).
    4. Intervals are runs of quarters won, from the first to the last (unpriced quarters in
       between are covered; a quarter whose prices disagree ends the interval)."""
    hits = price_candidates(cq, closes, tol).group_by("cusip", "security_id").len("n_hit")
    gen = (
        pl.concat(
            [
                hits.join(name_pairs(cq, names), on=["cusip", "security_id"], how="semi"),
                hits.filter(pl.col("n_hit") >= price_only_quarters),
            ]
        )
        .select("cusip", "security_id")
        .unique()
    )
    fset = pl.DataFrame(schema={"cusip": pl.String, "security_id": pl.String})
    if figi is not None and figi.height:
        fset = figi.select("cusip", "security_id").unique()
        ours = closes.select("security_id").unique()
        gen = pl.concat([gen, fset.join(ours, on="security_id", how="semi")]).unique()
    contra = pl.DataFrame(schema={"cusip": pl.String, "contra": pl.Boolean})
    if figi_answers is not None and figi_answers.height:
        has_ours = fset.select("cusip").unique().with_columns(pl.lit(True).alias("ours"))
        contra = (
            figi_answers.group_by("cusip")
            .agg(pl.col("security_type").is_in(FUND_TYPES).all().alias("fund"))
            .join(has_ours, on="cusip", how="left")
            .select("cusip", (pl.col("fund") | pl.col("ours").fill_null(False)).alias("contra"))
        )
    issuer = (
        cq.sort("value", descending=True)
        .group_by("cusip")
        .agg(pl.col("issuer").first(), pl.col("title").first(), pl.col("value").sum())
    )
    pairs = (
        gen.join(issuer, on="cusip", how="left")
        .join(names, on="security_id", how="left")
        .join(
            fset.with_columns(pl.lit(True).alias("figi_match")),
            on=["cusip", "security_id"],
            how="left",
        )  # fmt: skip
        .with_columns(
            pl.col("figi_match").fill_null(False),
            pl.struct("issuer", "names")
            .map_elements(lambda r: name_score(r["issuer"], r["names"]), return_dtype=pl.Float64)
            .alias("name_score"),
            pl.col("names").list.first().alias("our_name"),
        )
        .drop("names")
        .join(contra, on="cusip", how="left")
        .with_columns((pl.col("contra").fill_null(False) & ~pl.col("figi_match")).alias("contra"))
    )
    v = (
        validate_pairs(gen, cq, closes, tol)
        .with_columns(pl.col("err").abs())
        .sort("cusip", "security_id", "period")
        .with_columns(
            (pl.col("ok") != pl.col("ok").shift().over("cusip", "security_id"))
            .fill_null(True)
            .cum_sum()
            .over("cusip", "security_id")
            .alias("run")
        )
    )
    n_both = v.group_by("cusip", "security_id").len("n_both")
    runs = (
        v.filter("ok")
        .group_by("cusip", "security_id", "run")
        .agg(pl.len().alias("run_len"))
        .join(n_both, on=["cusip", "security_id"])
        .join(
            pairs.select("cusip", "security_id", "name_score", "figi_match", "contra"),
            on=["cusip", "security_id"],
        )
        .with_columns((_run_kept(price_only_quarters) & ~pl.col("contra")).alias("kept"))
    )
    # every agreeing quarter of a kept run competes for its CUSIP-quarter
    q = (
        v.filter("ok")
        .join(
            runs.filter("kept").select("cusip", "security_id", "run"),
            on=["cusip", "security_id", "run"],
        )  # fmt: skip
        .join(
            pairs.select("cusip", "security_id", "name_score", "figi_match"),
            on=["cusip", "security_id"],
        )  # fmt: skip
        .sort(
            ["cusip", "period", "figi_match", "name_score", "err"],
            descending=[False, False, True, True, False],
        )  # fmt: skip
        .unique(["cusip", "period"], keep="first", maintain_order=True)
        .select("cusip", "security_id", "period", pl.lit(True).alias("won"))
    )
    w = (
        v.join(q, on=["cusip", "security_id", "period"], how="left")
        .with_columns(pl.col("won").fill_null(False))
        .with_columns(
            (pl.col("won") != pl.col("won").shift().over("cusip", "security_id"))
            .fill_null(True)
            .cum_sum()
            .over("cusip", "security_id")
            .alias("wrun")
        )
        .filter("won")
        .group_by("cusip", "security_id", "wrun")
        .agg(
            pl.col("period").min().alias("from_period"),
            pl.col("period").max().alias("to_period"),
            pl.len().alias("n_quarters"),
            pl.col("err").median().alias("med_abs_err"),
        )
        .drop("wrun")
    )
    summary = (
        v.group_by("cusip", "security_id")
        .agg(pl.col("ok").sum().alias("n_ok"), pl.len().alias("n_both"))
        .join(
            runs.group_by("cusip", "security_id").agg(pl.col("kept").any()),
            on=["cusip", "security_id"],
            how="left",
        )  # fmt: skip
    )
    named = (pl.col("name_score") > 0) | pl.col("figi_match")
    out = (
        pairs.join(summary, on=["cusip", "security_id"], how="left")
        .join(w, on=["cusip", "security_id"], how="left")
        .with_columns(
            pl.col("n_ok", "n_both").fill_null(0),
            pl.when(pl.col("from_period").is_not_null())
            .then(pl.lit("ok"))
            .when(pl.col("contra"))
            .then(pl.lit("figi_conflict"))
            .when(pl.col("kept").fill_null(False))
            .then(pl.lit("lost_to_other"))
            .when(pl.col("n_both") == 0)
            .then(pl.lit("no_overlap"))
            .when(pl.col("n_ok") == 0)
            .then(pl.lit("price_mismatch"))
            .when(~named)
            .then(pl.lit("name_mismatch"))
            .otherwise(pl.lit("too_few_quarters"))
            .alias("status"),
            pl.when(pl.col("figi_match"))
            .then(pl.lit("figi+price"))
            .when(named)
            .then(pl.lit("name+price"))
            .otherwise(pl.lit("price"))
            .alias("method"),
        )
        .drop("kept", "contra")
    )
    return out.sort("cusip", "from_period", "security_id", nulls_last=True)


def _run_kept(price_only_quarters: int) -> pl.Expr:
    n, s, f = pl.col("run_len"), pl.col("name_score"), pl.col("figi_match")
    return (
        ((n >= 3) & ((s > 0) | f))
        | ((n >= 2) & ((s >= 0.5) | f))
        | ((n >= 1) & (pl.col("n_both") == 1) & ((s >= 0.99) | f))
        | (n >= price_only_quarters)
    )


def map_intervals(cmap: pl.DataFrame) -> pl.DataFrame:
    """Accepted mappings as validity intervals (cusip, security_id, from_period, to_period)."""
    return cmap.filter(pl.col("status") == "ok").select(
        "cusip", "security_id", "from_period", "to_period"
    )


def assign(rows: pl.LazyFrame, intervals: pl.DataFrame) -> pl.LazyFrame:
    """Attach ``security_id`` to holding rows (needs cusip and a quarter-end ``period``). A
    period outside every interval of its CUSIP stays unmapped. Intervals of one CUSIP do not
    overlap (each quarter was won by one pair)."""
    iv = intervals.lazy()
    keyed = rows.with_row_index("_r")
    hit = (
        keyed.select("_r", "cusip", "period")
        .join(iv, on="cusip")
        .filter(pl.col("period").is_between(pl.col("from_period"), pl.col("to_period")))
        .unique("_r", keep="first")
        .select("_r", "security_id")
    )
    return keyed.join(hit, on="_r", how="left", maintain_order="left").drop("_r")


# --------------------------------------------------------------------------------------------
# OpenFIGI: CUSIP -> FIGI for CUSIPs still alive
# --------------------------------------------------------------------------------------------

OPENFIGI_URL = "https://api.openfigi.com/v3/mapping"
OPENFIGI_CACHE = RAW_13F / "openfigi.jsonl"
OPENFIGI_BATCH = 10  # jobs per request without an API key
OPENFIGI_RPM = 24  # requests per minute without a key (documented limit: 25)


def _figi_cache() -> dict[str, dict]:
    import json

    out: dict[str, dict] = {}
    if OPENFIGI_CACHE.exists():
        with OPENFIGI_CACHE.open(encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    r = json.loads(line)
                    out[r["cusip"]] = r["answer"]
    return out


def openfigi(cusips: list[str], max_minutes: float = 30.0) -> pl.DataFrame:
    """Ask OpenFIGI for US listings of ``cusips`` (answers cached raw, one JSON line per
    CUSIP, in ``OPENFIGI_CACHE``; already-asked CUSIPs are not asked again).

    OpenFIGI only knows CUSIPs that are still live: delisted and superseded CUSIPs come back
    "No identifier found", so this confirms recent mappings and cannot replace the price
    fingerprint for history. Returns (cusip, composite_figi, figi_ticker, figi_name,
    security_type) for every answered CUSIP with a US composite listing."""
    import json
    import time

    import httpx

    cache = _figi_cache()
    todo = [c for c in dict.fromkeys(cusips) if c not in cache]
    deadline = time.monotonic() + max_minutes * 60
    if todo:
        log.info("OpenFIGI: %d CUSIPs to ask (%d cached)", len(todo), len(cache))
    with httpx.Client(timeout=60) as http, OPENFIGI_CACHE.open("a", encoding="utf-8") as fh:
        for i in range(0, len(todo), OPENFIGI_BATCH):
            if time.monotonic() > deadline:
                log.info("OpenFIGI: time budget spent, %d CUSIPs left", len(todo) - i)
                break
            batch = todo[i : i + OPENFIGI_BATCH]
            jobs = [{"idType": "ID_CUSIP", "idValue": c, "exchCode": "US"} for c in batch]
            t0 = time.monotonic()
            for _attempt in range(6):
                r = http.post(OPENFIGI_URL, json=jobs)
                if r.status_code == 429:
                    time.sleep(float(r.headers.get("retry-after", 60)))
                    continue
                r.raise_for_status()
                break
            else:
                raise RuntimeError("OpenFIGI keeps answering 429")
            for c, ans in zip(batch, r.json(), strict=True):
                cache[c] = ans
                fh.write(json.dumps({"cusip": c, "answer": ans}) + "\n")
            fh.flush()
            time.sleep(max(0.0, 60.0 / OPENFIGI_RPM - (time.monotonic() - t0)))
    rows = [
        {
            "cusip": c,
            "composite_figi": d.get("compositeFIGI"),
            "figi_ticker": d.get("ticker"),
            "figi_name": d.get("name"),
            "security_type": d.get("securityType"),
        }
        for c in cusips
        for d in (cache.get(c) or {}).get("data") or []
    ]
    schema = dict.fromkeys(
        ("cusip", "composite_figi", "figi_ticker", "figi_name", "security_type"), pl.String
    )
    return pl.DataFrame(rows, schema=schema).unique()


def figi_pairs(answers: pl.DataFrame) -> pl.DataFrame:
    """(cusip, security_id) where OpenFIGI's composite FIGI is one of our securities'."""
    return (
        answers.drop_nulls("composite_figi")
        .join(_figi_ids(), on="composite_figi")
        .select("cusip", "security_id")
        .unique()
    )


# --------------------------------------------------------------------------------------------
# Units, the holdings table and the whole build
# --------------------------------------------------------------------------------------------

UNIT_TOL = 0.15  # log10 distance of a filing's median price ratio from a power of ten
SUSPECT_JUMP = 100.0  # a filing this far from the filer's usual total is suspect
SUSPECT_JUMP_LARGE = 20.0  # ...or this far, for a filing above SUSPECT_LARGE dollars
SUSPECT_LARGE = 2e10
SUSPECT_CAP = 8e12  # no 13F filer holds more than this (Vanguard: about $6tn in 2025)
# A jump between the two limits is kept when the book holds together (``book_checks``):
FIT_MIN_POSITIONS = 500  # enough positions with a market cap for an inflated book to show
FIT_MAX_OVER = 0.01  # largest share of value in positions bigger than their company
FIT_MIN_PRICED = 0.8  # smallest share of value whose implied price is right
PX_BAND = (0.5, 2.0)  # a share row whose implied price is outside this x our close is suspect


def quarter_end(col: str = "period") -> pl.Expr:
    """The calendar quarter end on or after a date (a few filers date reports oddly)."""
    d = pl.col(col)
    return pl.date(d.dt.year(), (d.dt.month() - 1) // 3 * 3 + 3, 1).dt.month_end()


def unit_fix(ratios: pl.DataFrame, min_rows_odd: int = 3) -> pl.DataFrame:
    """Per filing, the factor to apply on top of the date rule, from ``ratios`` (accession,
    ratio = implied price with the date rule / our close, one per mapped share row).

    When the median ratio is a power of ten (within ``UNIT_TOL`` in log10) other than 1,
    the whole filing used another unit: ~1000 is dollars reported where thousands were due
    (x 1/1000), ~1/1000 the reverse; a few filers are off by 10^6 or by 10 or 100 (cents,
    typos in a template). Powers that are not multiples of 1000 need ``min_rows_odd`` priced
    rows. Anything else is left alone: a filing with some bad rows is the filer's error in
    those rows (``px_ratio`` flags them), not a unit."""
    k = (pl.col("med_ratio").log10()).round()
    off = (pl.col("med_ratio").log10() - k).abs()
    good = (k != 0) & (off <= UNIT_TOL) & ((k % 3 == 0) | (pl.col("n_priced") >= min_rows_odd))
    return (
        ratios.filter(pl.col("ratio") > 0)
        .group_by("accession")
        .agg(pl.col("ratio").median().alias("med_ratio"), pl.len().alias("n_priced"))
        .with_columns(pl.when(good).then(pl.lit(10.0).pow(-k)).otherwise(1.0).alias("unit_fix"))
    )


def filing_totals(rows: pl.LazyFrame, filings: pl.DataFrame) -> pl.DataFrame:
    """(accession, value_total, value_shares): the dollar value of every row of a filing,
    and of its plain share rows, with the filing's ``scale``."""
    f = filings.lazy().select("accession", "scale")
    return (
        rows.select("accession", "cusip", "value_filed", "sh_prn", "put_call", "title")
        .join(f, on="accession")
        .with_columns((pl.col("value_filed") * pl.col("scale")).alias("v"))
        .group_by("accession")
        .agg(
            pl.col("v").sum().alias("value_total"),
            pl.col("v")
            .filter((pl.col("sh_prn") == "SH") & option_flag().is_null())
            .sum()
            .alias("value_shares"),
        )  # fmt: skip
        .collect()
    )


def book_checks(holdings: pl.DataFrame, mcap: pl.DataFrame) -> pl.DataFrame:
    """(accession, book_fits): whether a filing's share positions hold together: at least
    ``FIT_MIN_POSITIONS`` of them with a company market cap (``mcap``: security_id, period,
    mcap at the quarter end), at most ``FIT_MAX_OVER`` of their value in positions larger than
    the company, and ``FIT_MIN_PRICED`` of the mapped value at the right price. A broad book
    scaled up by 20 or more fails it: its smaller companies would be owned several times over."""
    lo, hi = PX_BAND
    pos = (
        holdings.filter(pl.col("put_call").is_null() & (pl.col("sh_prn") == "SH"))
        .with_columns(pl.col("px_ratio").is_between(lo, hi).fill_null(False).alias("_ok"))
        .group_by("accession", "security_id", "period")
        .agg(pl.col("value").sum(), pl.col("value").filter(pl.col("_ok")).sum().alias("_priced"))
        .join(mcap.select("security_id", "period", "mcap"), on=["security_id", "period"], how="left")
    )
    known = pl.col("mcap") > 0
    over = known & (pl.col("value") > pl.col("mcap"))
    return pos.group_by("accession").agg(
        (
            (known.sum() >= FIT_MIN_POSITIONS)
            & (pl.col("value").filter(over).sum()
               <= FIT_MAX_OVER * pl.col("value").filter(known).sum())
            & (pl.col("_priced").sum() >= FIT_MIN_PRICED * pl.col("value").sum())
        ).fill_null(False).alias("book_fits")
    )  # fmt: skip


def scale_suspects(
    filings: pl.DataFrame, window_days: int = 730, fits: pl.DataFrame | None = None
) -> pl.DataFrame:
    """(accession, total_vs_usual, scale_suspect): filings whose total value is more than
    ``SUSPECT_JUMP`` times above or below the filer's usual total, ``SUSPECT_JUMP_LARGE``
    times above it when over ``SUSPECT_LARGE`` dollars, or above ``SUSPECT_CAP``. Usual is the
    median total of the filer's earlier full reports (known before it, periods within
    ``window_days``).

    Catches what the price check cannot: filers who scaled shares and values alike (both
    x1000: implied prices are right, positions are absurd). Only earlier filings are used,
    so the flag is point in time; a filer's first report can only fail the cap. Needs
    ``value_total``.

    A NEW HOLDINGS amendment adds a few positions to a report: it is no measure of the usual
    total and is never too small (until 2026-12-22 it was both, which discarded 13 quarters of
    Citadel's full reports). A jump of ``SUSPECT_JUMP_LARGE`` to ``SUSPECT_JUMP`` is accepted
    where ``fits`` (``book_checks``) says the positions hold together: BlackRock Inc. took over
    its subsidiaries' reports in 2017 and rose 27 times."""
    amend = pl.col("amendment_type") if "amendment_type" in filings.columns else pl.lit(None)
    o = filings.filter(
        pl.col("form").str.starts_with("13F-HR") & (pl.col("value_total") > 0)
    ).select(
        "accession", "filer_cik", "period", "known", "value_total",
        (amend.cast(pl.String) == "NEW HOLDINGS").fill_null(False).alias("_adds"),
    )  # fmt: skip
    v = pl.col("value_total_n")
    ref = (
        o.join(o, on="filer_cik", suffix="_n")
        .filter(pl.col("known_n") < pl.col("known"))
        .filter((pl.col("period") - pl.col("period_n")).dt.total_days().is_between(0, window_days))
        .group_by("accession")
        .agg(
            pl.coalesce(
                v.filter(~pl.col("_adds_n")).median(),
                # a filer that only ever files additions: they are its yardstick for the next
                pl.when(pl.col("_adds").first()).then(v.median()),
            ).alias("usual")
        )
    )
    if fits is None:
        fits = pl.DataFrame(schema={"accession": pl.String, "book_fits": pl.Boolean})
    r = pl.col("total_vs_usual").fill_null(1.0)
    return (
        o.join(ref, on="accession", how="left")
        .join(fits, on="accession", how="left")
        .with_columns((pl.col("value_total") / pl.col("usual")).alias("total_vs_usual"))
        .with_columns(
            (
                (r > SUSPECT_JUMP)
                | ((r < 1 / SUSPECT_JUMP) & ~pl.col("_adds"))
                | (
                    (r > SUSPECT_JUMP_LARGE)
                    & (pl.col("value_total") > SUSPECT_LARGE)
                    & ~pl.col("book_fits").fill_null(False)
                )
                | (pl.col("value_total") > SUSPECT_CAP)
            ).alias("scale_suspect")
        )
        .select("accession", "total_vs_usual", "scale_suspect")
    )


def large_jumps(filings: pl.DataFrame) -> list[str]:
    """Accessions flagged only by the ``SUSPECT_JUMP_LARGE`` limit: the ones ``book_checks``
    can clear."""
    s = scale_suspects(filings).filter(
        pl.col("scale_suspect") & (pl.col("total_vs_usual") <= SUSPECT_JUMP)
        & (pl.col("total_vs_usual") > SUSPECT_JUMP_LARGE)
    )  # fmt: skip
    return s["accession"].to_list()


def price_ratios(rows: pl.LazyFrame, filings: pl.DataFrame, intervals: pl.DataFrame,
                 closes: pl.DataFrame) -> pl.DataFrame:  # fmt: skip
    """(accession, ratio) for every plain share row we can map and price, values in the
    filing's current ``scale``."""
    f = filings.lazy().select("accession", "period", "scale")
    r = (
        rows.filter((pl.col("sh_prn") == "SH") & option_flag().is_null())
        .filter((pl.col("shares") > 0) & (pl.col("value_filed") > 0))
        .select("accession", "cusip", "value_filed", "shares")
        .join(f, on="accession")
        .with_columns(quarter_end().alias("period"))
    )
    return (
        assign(r, intervals)
        .drop_nulls("security_id")
        .join(closes.lazy().select("security_id", "period", "close"), on=["security_id", "period"])
        .select(
            "accession",
            (pl.col("value_filed") * pl.col("scale") / pl.col("shares") / pl.col("close")).alias(
                "ratio"
            ),
        )
        .collect()
    )


HOLDING_COLS = (
    "filer_cik", "filer_name", "period", "filed", "known", "accession", "form", "amendment_type",
    "cusip", "security_id", "shares", "sh_prn", "value", "put_call", "discretion",
    "vote_sole", "vote_shared", "vote_none", "px_ratio", "suspect",
)  # fmt: skip


def option_flag() -> pl.Expr:
    """PUT / CALL as filed, else read from the class title (filers who leave the column
    empty write CALL, PUT or OPTION there), else ``OPT`` for the option CUSIPs filers make
    up (issue numbers 90x for calls, 95x for puts, after the OCC convention). Needs the
    ``put_call``, ``title`` and ``cusip`` columns."""
    title = pl.col("title").fill_null("")
    return pl.coalesce(
        pl.col("put_call"),
        pl.when(title.str.contains(r"\bCALLS?\b"))
        .then(pl.lit("CALL"))
        .when(title.str.contains(r"\bPUTS?\b"))
        .then(pl.lit("PUT"))
        .when(title.str.contains(r"\bOPTIONS?\b"))
        .then(pl.lit("OPT"))
        .when(pl.col("cusip").str.slice(6, 2).is_in(["90", "95"]))
        .then(pl.lit("OPT")),
    )


def holdings_part(
    info: pl.LazyFrame,
    filings: pl.DataFrame,
    intervals: pl.DataFrame,
    closes: pl.DataFrame | None = None,
    mapped_only: bool = True,
) -> pl.LazyFrame:
    """Holding rows of staged info tables with filing dates, dollar values and security_id.

    ``period`` is the report period moved to its calendar quarter end. Option rows are
    kept, flagged in ``put_call`` (``option_flag``): they are options on the security, not
    ownership, and must be filtered out for ownership measures. ``px_ratio`` is the row's
    implied price (value / shares) over our close on the period end: near 1 for a sound
    share row; far from 1 flags a filer's unit or share-count error in that row. ``suspect``
    marks rows to leave out of value or share aggregates: ``px_ratio`` outside ``PX_BAND``,
    or a filing whose total is implausible for its filer (``scale_suspect``)."""
    f = filings.lazy().select(
        "accession", "filer_cik", "filer_name", "period", "filed", "known", "form",
        "amendment_type", "scale", "scale_suspect",
    )  # fmt: skip
    r = info.join(f, on="accession").with_columns(quarter_end().alias("period"))
    r = assign(r, intervals)
    if mapped_only:
        r = r.filter(pl.col("security_id").is_not_null())
    r = r.with_columns(
        (pl.col("value_filed") * pl.col("scale")).alias("value"),
        pl.col("filer_cik").cast(pl.Int32),
        option_flag().alias("put_call"),
    )
    if closes is not None:
        r = r.join(
            closes.lazy().select("security_id", "period", "close"),
            on=["security_id", "period"],
            how="left",
        ).with_columns(
            pl.when((pl.col("sh_prn") == "SH") & (pl.col("shares") > 0))
            .then(pl.col("value") / pl.col("shares") / pl.col("close"))
            .cast(pl.Float32)
            .alias("px_ratio")
        )
    else:
        r = r.with_columns(pl.lit(None, pl.Float32).alias("px_ratio"))
    lo, hi = PX_BAND
    r = r.with_columns(
        (
            pl.col("scale_suspect").fill_null(False)
            | ~pl.col("px_ratio").is_between(lo, hi).fill_null(True)
        ).alias("suspect")
    )
    return r.select(HOLDING_COLS).sort("period", "filer_cik", "accession")


PERIODS_PER_BATCH = 8  # report periods read at once by the full-table steps of ``build``


def by_periods(fn, rows: pl.LazyFrame, filings: pl.DataFrame, *args, n: int = PERIODS_PER_BATCH):
    """``fn(rows, filings, *args)`` run on the filings of ``n`` report periods at a time and
    concatenated. Exact for steps that group within a filing or a (cusip, period): every
    accession has one period. Run over all staged rows at once, ``consensus`` (a window over
    cusip and period) does not stream and needed about 20 GB on the top-2000 candidates."""
    periods = sorted(filings["period"].drop_nulls().unique().to_list())
    batches = [
        filings.filter(pl.col("period").is_in(periods[i : i + n]))
        for i in range(0, len(periods), n)
    ]
    batches.append(filings.filter(pl.col("period").is_null()))  # every filing, exactly once
    out = []
    for f in batches:
        if f.height:
            acc = f["accession"].implode()
            out.append(fn(rows.filter(pl.col("accession").is_in(acc)), f, *args))
    return (
        pl.concat(out, how="diagonal_relaxed") if out else fn(rows.head(0), filings.head(0), *args)
    )


def build(
    figi_minutes: float = 30.0,
    ids: list[str] | None = None,
    datasets: list[str] | None = None,
) -> dict:
    """Stage the zips, map CUSIPs, fix units and write the clean tables.

    Steps: (1) filings and a first consensus price per CUSIP-quarter with the date rule for
    units; (2) a first map; (3) per-filing unit check against our closes; (4) consensus and
    map again with fixed units, OpenFIGI answers as extra candidates and confirmation;
    (5) ``filings_13f.parquet``, ``cusip_map.parquet``, ``holdings_13f.parquet`` (mapped
    rows only; the raw zips keep the rest). ``datasets`` restricts to some zips (by stem),
    for a slice."""
    stage()
    sess = sessions()
    filings = build_filings(sess)
    parts = sorted(STAGE_DIR.glob("*.info.parquet"))
    if datasets is not None:
        parts = [p for p in parts if p.name.split(".")[0] in datasets]
        filings = filings.filter(pl.col("dataset").str.replace(".zip", "", literal=True)
                                 .is_in(datasets))  # fmt: skip
    rows = pl.scan_parquet(parts)
    ids = candidate_ids() if ids is None else ids
    names = security_names(ids)

    filings = filings.with_columns(pl.col("scale_rule").alias("scale"))
    cq = by_periods(consensus, rows, filings)
    periods = sorted(cq["period"].unique().to_list())
    closes = period_closes(periods, ids, sess)
    log.info("13F: %d CUSIP-quarters, %d security-quarters", cq.height, closes.height)
    m1 = build_map(cq, closes, names)
    fix = unit_fix(by_periods(price_ratios, rows, filings, map_intervals(m1), closes))
    filings = (
        filings.join(fix, on="accession", how="left")
        .with_columns(pl.col("unit_fix").fill_null(1.0))
        .with_columns((pl.col("scale_rule") * pl.col("unit_fix")).alias("scale"))
    )
    log.info("13F: %d filings rescaled", filings.filter(pl.col("unit_fix") != 1).height)

    cq = by_periods(consensus, rows, filings)
    recent = cq.filter(pl.col("period") >= closes["period"].max() - timedelta(days=400))
    ask = (
        recent.filter(pl.col("n_filers") >= 3)
        .group_by("cusip")
        .agg(pl.col("value").sum())
        .sort("value", descending=True)
        .head(6000)["cusip"]
        .to_list()
    )
    answers = openfigi(ask, max_minutes=figi_minutes) if figi_minutes > 0 else None
    fp = figi_pairs(answers) if answers is not None else None
    cmap = build_map(cq, closes, names, figi=fp, figi_answers=answers)
    if answers is not None:
        cmap = cmap.join(
            answers.group_by("cusip").agg(pl.col("composite_figi", "figi_ticker").first()),
            on="cusip",
            how="left",
        )
    tick = closes.sort("period").group_by("security_id").agg(pl.col("ticker").last())
    cmap = cmap.join(tick, on="security_id", how="left")
    write_parquet_atomic(cmap, CUSIP_MAP_PATH)
    iv = map_intervals(cmap)

    filings = filings.join(by_periods(filing_totals, rows, filings), on="accession", how="left")
    fits = None
    if (jumps := large_jumps(filings)) and MCAP_PATH.exists():
        rows_j = rows.filter(pl.col("accession").is_in(jumps))
        plain = filings.with_columns(pl.lit(False).alias("scale_suspect"))
        fits = book_checks(
            holdings_part(rows_j, plain, iv, closes).collect(), pl.read_parquet(MCAP_PATH)
        )
    filings = filings.join(
        scale_suspects(filings, fits=fits), on="accession", how="left"
    ).with_columns(pl.col("scale_suspect").fill_null(False))
    log.info("13F: %d filings with suspect totals", filings["scale_suspect"].sum())
    write_parquet_atomic(filings.drop("scale_rule").rename({"scale": "value_scale"}), FILINGS_PATH)
    # One staged part (a quarter's zip) at a time, then a streaming concat of the part files:
    # a single lazy concat over all parts does not stream (the joins in ``holdings_part``) and
    # reached 23 GB on the top-2000 candidates.
    tmp = HOLDINGS_PATH.with_name(f".{HOLDINGS_PATH.name}.tmp")
    part_dir = HOLDINGS_PATH.with_name(f".{HOLDINGS_PATH.stem}.parts")
    shutil.rmtree(part_dir, ignore_errors=True)
    part_dir.mkdir(parents=True)
    for i, p in enumerate(parts):
        holdings_part(pl.scan_parquet(p), filings, iv, closes).collect().write_parquet(
            part_dir / f"{i:04d}.parquet", compression="zstd"
        )
    pl.scan_parquet(sorted(part_dir.glob("*.parquet"))).sink_parquet(
        tmp, compression="zstd", row_group_size=1 << 20
    )
    tmp.replace(HOLDINGS_PATH)
    shutil.rmtree(part_dir, ignore_errors=True)
    n = pl.scan_parquet(HOLDINGS_PATH).select(pl.len()).collect().item()
    log.info("13F: %d holding rows written", n)
    return {"filings": filings.height, "cusip_pairs_ok": iv.height, "holding_rows": n}


# --------------------------------------------------------------------------------------------
# Point-in-time use
# --------------------------------------------------------------------------------------------


def effective_filings(filings: pl.DataFrame, asof: date) -> pl.DataFrame:
    """The submissions that make up each filer's report for each period as it was public
    on ``asof`` (``known <= asof``).

    A report is its latest full version (the original 13F-HR, or a later 13F-HR/A
    RESTATEMENT, or a repeated 13F-HR, which replaces it) plus every NEW HOLDINGS
    amendment known after that version. Amendments known later than ``asof`` are ignored,
    so a backtest never sees a restatement or a confidential position before it was filed.
    Notices (13F-NT) carry no holdings and are dropped."""
    f = filings.filter(pl.col("known") <= asof).filter(pl.col("form").str.starts_with("13F-HR"))
    full = ~pl.col("amendment_type").fill_null("").eq("NEW HOLDINGS")
    base = (
        f.filter(full)
        .sort("known", "filed", "accession")
        .group_by("filer_cik", "period")
        .agg(pl.col("accession").last().alias("base"), pl.col("known").last().alias("base_known"))
    )
    adds = (
        f.filter(~full)
        .join(base, on=["filer_cik", "period"], how="left")
        .filter(pl.col("base_known").is_null() | (pl.col("known") >= pl.col("base_known")))
    )
    return pl.concat(
        [
            f.join(base, left_on="accession", right_on="base", how="semi"),
            adds.select(f.columns),
        ]
    ).sort("filer_cik", "period", "known")


def holdings_asof(asof: date, holdings: pl.LazyFrame | None = None,
                  filings: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """Every filer's latest report public on ``asof`` (rows of the effective submissions of
    the latest period each filer had reported by then)."""
    f = pl.read_parquet(FILINGS_PATH) if filings is None else filings
    eff = effective_filings(f, asof)
    last = eff.group_by("filer_cik").agg(pl.col("period").max())
    eff = eff.join(last, on=["filer_cik", "period"]).select("accession")
    h = pl.scan_parquet(HOLDINGS_PATH) if holdings is None else holdings.lazy()
    return h.join(eff.lazy(), on="accession", how="semi").collect()


# --------------------------------------------------------------------------------------------
# Sanity checks
# --------------------------------------------------------------------------------------------


def summary() -> dict[str, pl.DataFrame]:
    """Checks on the built tables. Per report quarter (original 13F-HR reports): filers,
    rows, total value of every row (after unit fixes, without filings with implausible
    totals), value in mapped securities (share rows, no options, no suspect rows) and its
    share of the total; the filing lag of originals and amendments; mapping methods."""
    f = pl.read_parquet(FILINGS_PATH).filter(pl.col("form").str.starts_with("13F-HR"))
    f = f.with_columns(quarter_end().alias("q")).filter(pl.col("q") >= date(2013, 6, 30))
    orig = f.filter(pl.col("form") == "13F-HR")
    sane = orig.filter(~pl.col("scale_suspect"))
    per_q = (
        orig.group_by("q")
        .agg(
            pl.col("filer_cik").n_unique().alias("filers"),
            pl.col("table_entries").sum().alias("rows"),
            pl.col("scale_suspect").sum().alias("suspect_filings"),
            (pl.col("unit_fix") != 1).sum().alias("unit_fixed"),
        )
        .join(
            sane.group_by("q").agg(
                pl.col("value_total").sum().alias("value_all"),
                pl.col("value_shares").sum().alias("value_shares"),
            ),
            on="q",
            how="left",
        )
        .join(
            f.filter(pl.col("form") == "13F-HR/A").group_by("q").len("amendments"),
            on="q",
            how="left",
        )
    )
    h = pl.scan_parquet(HOLDINGS_PATH)
    mapped = (
        h.filter(pl.col("put_call").is_null() & (pl.col("form") == "13F-HR") & ~pl.col("suspect"))
        .group_by("period")
        .agg(
            pl.len().alias("rows_mapped"),
            pl.col("value").sum().alias("value_mapped"),
            pl.col("security_id").n_unique().alias("securities"),
        )
        .collect()
        .rename({"period": "q"})
    )
    per_q = (
        per_q.join(mapped, on="q", how="left")
        .with_columns(
            (pl.col("value_mapped") / pl.col("value_all")).alias("mapped_of_all"),
            (pl.col("value_mapped") / pl.col("value_shares")).alias("mapped_of_shares"),
        )
        .sort("q")
    )
    lag = orig.with_columns(
        (pl.col("filed") - pl.col("period")).dt.total_days().alias("lag")
    ).select(
        *[pl.col("lag").quantile(q).alias(f"p{int(q * 100)}")
          for q in (0.05, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99)],
        (pl.col("lag") > 45).mean().alias("share_after_45d"),
    )  # fmt: skip
    amend_lag = (
        f.filter(pl.col("form") == "13F-HR/A")
        .with_columns((pl.col("filed") - pl.col("period")).dt.total_days().alias("lag"))
        .group_by("amendment_type")
        .agg(pl.len(), pl.col("lag").median().alias("median_lag_days"))
    )
    cmap = pl.read_parquet(CUSIP_MAP_PATH)
    methods = cmap.group_by("status", "method").len().sort("status", "len", descending=True)
    return {"per_quarter": per_q, "filing_lag": lag, "amendment_lag": amend_lag,
            "map_methods": methods}  # fmt: skip


def spot_check(filer_cik: int, security_id: str) -> pl.DataFrame:
    """One filer's position in one security per quarter, as first reported (originals
    only), with the dates it became usable."""
    return (
        pl.scan_parquet(HOLDINGS_PATH)
        .filter(
            (pl.col("filer_cik") == filer_cik)
            & (pl.col("security_id") == security_id)
            & pl.col("put_call").is_null()
        )
        .group_by("period", "accession", "form", "filed", "known")
        .agg(pl.col("shares").sum(), pl.col("value").sum(), pl.col("px_ratio").median())
        .sort("period", "filed")
        .collect()
    )
