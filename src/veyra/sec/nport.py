"""Form N-PORT: registered funds' quarter-end holdings and monthly flows, point in time.

**Source.** The SEC's "Form N-PORT Data Sets" (``DATASETS_PAGE``): one zip per calendar
quarter of *filing* date (``2019q4_nport.zip`` on; a document filed after 17:30 on a quarter's
last business day goes to the next zip), holding every disseminated NPORT-P and NPORT-P/A as
tab-separated tables. Used here: SUBMISSION (accession, filing date, report date, type),
REGISTRANT (trust CIK and name), FUND_REPORTED_INFO (one row per fund series: total and net
assets, and Item B.6 sales, reinvestments and redemptions for each month of the quarter),
MONTHLY_TOTAL_RETURN (per share class) and FUND_REPORTED_HOLDING / IDENTIFIERS (every
position, with CUSIP and ISIN). Money market funds do not file N-PORT.

**Which reports are public, and when.** Funds report each month, but under the 2019 interim
final rule (IC-33384, 84 FR 7980, 2019-03-06) every month of a fiscal quarter is filed within
60 days after the quarter ends, "the quarter-end report (i.e., the last month of the
quarter) will become publicly available immediately upon filing", and the first two months'
reports stay non-public. The data sets "only include publicly available information from
filings that have been disseminated". So each row here is a fund's *fiscal* quarter-end
report (fiscal quarters differ across funds, so report dates fall in every month), and the
flows of all three months of that quarter arrive with it. The 2024 amendments
(IC-35308: monthly filing within 30 days, every month public after 60 days) were postponed
to 2027-11-17 and a 2026 proposal would revert them, so nothing in the data so far follows
them; if they take effect, months 1 and 2 will appear as separate public filings and the
monthly logic below still holds (each row carries its own report date).

``known`` is the first NYSE session strictly after the filing date: the data sets carry no
acceptance time, and a filing accepted after 17:30 already carries the next business day as
its filing date, so the next session is always late enough for a 15:30 decision (the same
rule as ``veyra.sec.holdings13f``). Amendments (NPORT-P/A) are their own rows with their own
dates; ``effective_filings`` resolves what was public on a date.

**Holdings** (``nport_holdings/<filing quarter>.parquet``): long positions and shorts in
common equity (asset category EC, balance in shares) whose CUSIP, or the CUSIP inside a US
ISIN, ``cusip_map`` assigns to one of our securities in the report's quarter. ``value`` is
in US dollars as filed, ``pct_nav`` in percent of the fund's net assets. ``px_ratio`` is
value / shares over our close on the report date (it should be near 1; far from it flags
a unit or share-class error).

**Flows** (``nport_flows.parquet``): one row per fund series and month: sales (including
exchanges in), reinvested distributions, redemptions (including exchanges out), net flow =
sales + reinvestment - redemptions, and the median of the share classes' monthly total
returns. Net assets are reported only at quarter end; ``flow_rate`` divides the month's net
flow by the net assets of the fund's previous report (about one to three months earlier).

**Flow-induced trading** (``flow_pressure``), after Lou (2012): for each security and month,
the shares the funds would trade if they scaled their latest known holdings in proportion to
their net flow, as a fraction of all shares those funds hold:
``fit = sum_j shares_ij * flow_rate_j / sum_j shares_ij``, with ``known`` the latest of the
contributing filings' dates (a month's figure is complete about two to four months later).
"""

from __future__ import annotations

import logging
import re
import shutil
import zipfile
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

SEC_WWW = "https://www.sec.gov"
DATASETS_PAGE = f"{SEC_WWW}/data-research/sec-markets-data/form-n-port-data-sets"
RAW_DIR = config.RAW_DIR / "sec" / "nport"
CLEAN_SEC = config.DATA_DIR / "clean" / "sec"
STAGE_DIR = CLEAN_SEC / "nport_stage"
FUNDS_PATH = CLEAN_SEC / "nport_funds.parquet"
FLOWS_PATH = CLEAN_SEC / "nport_flows.parquet"
HOLDINGS_DIR = CLEAN_SEC / "nport_holdings"
FIT_PATH = CLEAN_SEC / "nport_fit.parquet"
MAX_RPS = 2.0
ZIP_RE = re.compile(r'href="([^"]*form-n-port-data-sets/(\d{4}q[1-4])_nport\.zip)"', re.I)
DATE_FMT = "%d-%b-%Y"  # 30-SEP-2019


# --------------------------------------------------------------------------------------------
# Download
# --------------------------------------------------------------------------------------------


def list_datasets(client) -> dict[str, str]:
    """{quarter: absolute zip URL} linked from the SEC page, oldest first."""
    html = client.get_bytes(DATASETS_PAGE).decode("utf-8", errors="replace")
    out = {}
    for href, q in ZIP_RE.findall(html):
        out[q.lower()] = href if href.startswith("http") else SEC_WWW + href
    return dict(sorted(out.items()))


def zip_path(quarter: str) -> Path:
    return RAW_DIR / f"{quarter}_nport.zip"


def staged(quarter: str) -> bool:
    return (STAGE_DIR / f"{quarter}.done").exists()


def fetch_zip(client, url: str, path: Path) -> Path:
    """Stream one data set zip to ``path`` (CRC check, atomic rename); one gated request."""
    from veyra.sec.client import check_zip

    client._gate()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".part")
    with client._http.stream("GET", url) as resp:
        resp.raise_for_status()
        with tmp.open("wb") as fh:
            for chunk in resp.iter_bytes(1 << 20):
                fh.write(chunk)
    check_zip(tmp, url)  # a bad file under ``path`` would never be fetched again
    tmp.replace(path)
    return path


def download(
    client=None, quarters: list[str] | None = None, refresh_last: bool = True
) -> list[str]:
    """Fetch every quarter not yet staged (and the newest one again when ``refresh_last``,
    since the SEC re-posts the current quarter). Returns the quarters fetched."""
    from veyra.sec.client import SecClient

    own = client is None
    client = SecClient(max_rps=MAX_RPS) if own else client
    try:
        links = list_datasets(client)
        newest = max(links) if links else None
        got = []
        for q, url in links.items():
            if quarters is not None and q not in quarters:
                continue
            fresh = refresh_last and q == newest
            if (staged(q) or zip_path(q).exists()) and not fresh:
                continue
            log.info("nport: fetching %s", q)
            fetch_zip(client, url, zip_path(q))
            if fresh:
                (STAGE_DIR / f"{q}.done").unlink(missing_ok=True)
            got.append(q)
        return got
    finally:
        if own:
            client.close()


# --------------------------------------------------------------------------------------------
# Stage: the tables we use from one zip, as Parquet
# --------------------------------------------------------------------------------------------


def _read(z: zipfile.ZipFile, name: str, columns: list[str] | None = None) -> pl.DataFrame:
    with z.open(name) as fh:
        df = pl.read_csv(
            fh.read(), separator="\t", quote_char=None, infer_schema=False,
            truncate_ragged_lines=True, encoding="utf8-lossy",
        )  # fmt: skip
    return df.select(columns) if columns else df


def _num(col: str) -> pl.Expr:
    return pl.col(col).cast(pl.Float64, strict=False)


def _date(col: str) -> pl.Expr:
    return pl.col(col).str.to_date(DATE_FMT, strict=False)


def stage_info(z: zipfile.ZipFile) -> pl.DataFrame:
    """One row per filing (fund series report): submission, registrant, assets, flows and
    median class returns."""
    sub = _read(z, "SUBMISSION.tsv").select(
        pl.col("ACCESSION_NUMBER").alias("accn"),
        _date("FILING_DATE").alias("filed"),
        pl.col("SUB_TYPE").alias("sub_type"),
        _date("REPORT_ENDING_PERIOD").alias("fiscal_year_end"),
        _date("REPORT_DATE").alias("report_date"),
        (pl.col("IS_LAST_FILING") == "Y").alias("is_last"),
    )
    reg = _read(z, "REGISTRANT.tsv").select(
        pl.col("ACCESSION_NUMBER").alias("accn"),
        pl.col("CIK").alias("cik"),
        pl.col("REGISTRANT_NAME").alias("registrant"),
    )
    flows = [f"{k}_FLOW_MON{m}" for m in (1, 2, 3) for k in ("SALES", "REINVESTMENT", "REDEMPTION")]
    info = _read(z, "FUND_REPORTED_INFO.tsv").select(
        pl.col("ACCESSION_NUMBER").alias("accn"),
        pl.col("SERIES_ID").alias("series_id"),
        pl.col("SERIES_NAME").alias("series_name"),
        pl.col("SERIES_LEI").alias("series_lei"),
        _num("TOTAL_ASSETS").alias("total_assets"),
        _num("NET_ASSETS").alias("net_assets"),
        *[_num(c).alias(c.lower()) for c in flows],
    )
    ret = (
        _read(z, "MONTHLY_TOTAL_RETURN.tsv")
        .select(
            pl.col("ACCESSION_NUMBER").alias("accn"),
            *[_num(f"MONTHLY_TOTAL_RETURN{m}").alias(f"ret_mon{m}") for m in (1, 2, 3)],
        )
        .group_by("accn")
        .agg(pl.col(f"ret_mon{m}").median() for m in (1, 2, 3))
    )
    return (
        sub.join(reg.unique("accn"), on="accn", how="left")
        .join(info.unique("accn"), on="accn", how="left")
        .join(ret, on="accn", how="left")
    )


def _extract(z: zipfile.ZipFile, name: str, tmp: Path) -> Path:
    tmp.mkdir(parents=True, exist_ok=True)
    out = tmp / name
    with z.open(name) as src, out.open("wb") as dst:
        shutil.copyfileobj(src, dst, 1 << 22)
    return out


def _scan(path: Path) -> pl.LazyFrame:
    return pl.scan_csv(
        path, separator="\t", quote_char=None, infer_schema=False,
        truncate_ragged_lines=True, encoding="utf8-lossy",
    )  # fmt: skip


def stage_holdings(z: zipfile.ZipFile, tmp: Path) -> pl.DataFrame:
    """Equity positions held in shares (asset category EC, unit NS), with CUSIP and ISIN."""
    from veyra.sec.holdings13f import normalize_cusip

    hp = _extract(z, "FUND_REPORTED_HOLDING.tsv", tmp)
    ip = _extract(z, "IDENTIFIERS.tsv", tmp)
    try:
        h = (
            _scan(hp)
            .filter((pl.col("ASSET_CAT") == "EC") & (pl.col("UNIT") == "NS"))
            .select(
                pl.col("ACCESSION_NUMBER").alias("accn"),
                pl.col("HOLDING_ID").alias("holding_id"),
                pl.col("ISSUER_NAME").alias("issuer"),
                pl.col("ISSUER_TITLE").alias("title"),
                pl.col("ISSUER_CUSIP").alias("cusip_raw"),
                _num("BALANCE").alias("shares"),
                pl.col("CURRENCY_CODE").alias("currency"),
                _num("CURRENCY_VALUE").alias("value"),
                _num("PERCENTAGE").alias("pct_nav"),
                pl.col("PAYOFF_PROFILE").alias("payoff"),
                pl.col("INVESTMENT_COUNTRY").alias("country"),
            )
            .collect()
        )
        ids = (
            _scan(ip)
            .select(
                pl.col("HOLDING_ID").alias("holding_id"),
                pl.col("IDENTIFIER_ISIN").alias("isin"),
                pl.col("IDENTIFIER_TICKER").alias("ticker"),
            )
            .join(h.lazy().select("holding_id"), on="holding_id", how="semi")
            .collect()
            .unique("holding_id", keep="first")
        )
    finally:
        hp.unlink(missing_ok=True)
        ip.unlink(missing_ok=True)
    h = h.join(ids, on="holding_id", how="left")
    raw = h["cusip_raw"].to_list()
    norm = {c: normalize_cusip(c) for c in set(raw) if c}
    return h.with_columns(
        pl.Series("cusip", [norm.get(c) if c else None for c in raw], dtype=pl.String),
        pl.when(pl.col("isin").str.contains(r"^US[0-9A-Z]{9}\d$"))
        .then(pl.col("isin").str.slice(2, 9))
        .otherwise(None)
        .alias("isin_cusip"),
    )


def stage(quarters: list[str] | None = None, delete_zip: bool = True) -> list[str]:
    """Stage every downloaded zip not yet staged (``<q>_info.parquet``,
    ``<q>_holdings.parquet``), then delete the zip (it can be fetched again)."""
    done = []
    for zp in sorted(RAW_DIR.glob("*_nport.zip")):
        q = zp.name.split("_")[0]
        if quarters is not None and q not in quarters:
            continue
        if staged(q):
            if delete_zip:
                zp.unlink()
            continue
        log.info("nport: staging %s", q)
        with zipfile.ZipFile(zp) as z:
            info = stage_info(z)
            hold = stage_holdings(z, STAGE_DIR / "tmp")
        write_parquet_atomic(info.with_columns(pl.lit(q).alias("zip_quarter")),
                             STAGE_DIR / f"{q}_info.parquet")  # fmt: skip
        write_parquet_atomic(hold, STAGE_DIR / f"{q}_holdings.parquet")
        (STAGE_DIR / f"{q}.done").write_text(f"{info.height} {hold.height}\n")
        log.info("nport: %s: %d filings, %d equity positions", q, info.height, hold.height)
        if delete_zip:
            zp.unlink()
        done.append(q)
    return done


# --------------------------------------------------------------------------------------------
# Build: funds, flows, holdings mapped to securities
# --------------------------------------------------------------------------------------------


def sessions() -> pl.Series:
    from veyra.sec.holdings13f import sessions as s

    return s()


def known_after(filed: pl.Expr, sess: pl.Series) -> pl.Expr:
    """First session strictly after the filing date (calendar rule beyond our bars)."""
    from veyra.qa.nyse_calendar import next_session

    s = sess.sort()
    last = s[-1] if len(s) else date(1900, 1, 1)

    def f(d: pl.Series) -> pl.Series:
        idx = s.search_sorted(d, side="right")
        out = []
        for x, i in zip(d.to_list(), idx.to_list(), strict=True):
            if x is None:
                out.append(None)
            elif i < len(s) and x < last:
                out.append(s[i])
            else:
                out.append(next_session(x))
        return pl.Series(out, dtype=pl.Date)

    return filed.map_batches(f, return_dtype=pl.Date)


def _month_end(d: pl.Expr, back: int) -> pl.Expr:
    return d.dt.offset_by(f"-{back}mo").dt.month_end()


def build_funds(sess: pl.Series | None = None) -> pl.DataFrame:
    """All staged filings as one table (``nport_funds.parquet``), with ``known``."""
    sess = sessions() if sess is None else sess
    parts = [pl.read_parquet(p) for p in sorted(STAGE_DIR.glob("*_info.parquet"))]
    if not parts:
        raise RuntimeError(f"nothing staged in {STAGE_DIR}: run download() and stage()")
    f = (
        pl.concat(parts, how="vertical_relaxed")
        .sort("filed", "zip_quarter")
        .unique("accn", keep="first")
        .with_columns(
            known_after(pl.col("filed"), sess).alias("known"),
            # single-fund registrants (most closed-end funds) have no series: key by CIK
            pl.coalesce("series_id", pl.lit("CIK") + pl.col("cik")).alias("series_id"),
        )
        .sort("series_id", "report_date", "filed", "accn")
    )
    write_parquet_atomic(f, FUNDS_PATH)
    log.info("nport: %d filings, %d series", f.height, f["series_id"].n_unique())
    return f


def build_flows(funds: pl.DataFrame | None = None) -> pl.DataFrame:
    """Monthly flows per series (``nport_flows.parquet``), from each filing's three months.
    Where a series has several filings for one report date (amendments), every one is kept
    with its own ``known``; ``latest`` marks the most recent."""
    f = pl.read_parquet(FUNDS_PATH) if funds is None else funds
    f = f.filter(pl.col("sub_type").str.starts_with("NPORT-P") & pl.col("series_id").is_not_null())
    longs = []
    for m in (1, 2, 3):
        longs.append(
            f.select(
                "accn",
                "series_id",
                "cik",
                "sub_type",
                "report_date",
                "filed",
                "known",
                pl.lit(m, pl.Int8).alias("month_of_quarter"),
                _month_end(pl.col("report_date"), 3 - m).alias("month"),
                pl.col(f"sales_flow_mon{m}").alias("sales"),
                pl.col(f"reinvestment_flow_mon{m}").alias("reinvestment"),
                pl.col(f"redemption_flow_mon{m}").alias("redemptions"),
                pl.col(f"ret_mon{m}").alias("ret_pct"),
                pl.when(pl.lit(m) == 3).then(pl.col("net_assets")).alias("net_assets"),
            )  # fmt: skip
        )
    fl = pl.concat(longs).with_columns(
        (pl.col("sales").fill_null(0) + pl.col("reinvestment").fill_null(0)
         - pl.col("redemptions").fill_null(0)).alias("net_flow"),
    )  # fmt: skip
    # previous report's net assets (as first reported, so a later amendment of it cannot
    # leak in): the latest earlier report date of the series
    nav = (
        f.sort("filed")
        .unique(["series_id", "report_date"], keep="first")
        .select("series_id", "report_date", pl.col("net_assets").alias("prev_net_assets"))
        .sort("series_id", "report_date")
        .with_columns(pl.col("report_date").alias("prev_report_date"))
    )
    fl = (
        fl.with_columns(pl.col("month").dt.month_start().alias("_m0"))
        .sort("_m0")
        .join_asof(
            nav.sort("report_date").select(
                "series_id",
                "prev_report_date",
                "prev_net_assets",
                (pl.col("report_date") + pl.duration(days=1)).alias("_k"),
            ),  # fmt: skip
            left_on="_m0",
            right_on="_k",
            by="series_id",
            strategy="backward",
            check_sortedness=False,
        )
        .drop("_k", "_m0")
        .with_columns(
            pl.when(pl.col("prev_net_assets") > 0)
            .then(pl.col("net_flow") / pl.col("prev_net_assets"))
            .alias("flow_rate"),
            (pl.col("filed") == pl.col("filed").max().over("series_id", "month")).alias("latest"),
        )
        .sort("series_id", "month", "filed")
    )
    write_parquet_atomic(fl, FLOWS_PATH)
    log.info("nport: %d series-months of flows", fl.height)
    return fl


def quarter_end(col: str) -> pl.Expr:
    d = pl.col(col)
    return pl.date(d.dt.year(), ((d.dt.month() - 1) // 3 + 1) * 3, 1).dt.month_end()


def map_holdings(h: pl.DataFrame, intervals: pl.DataFrame) -> pl.DataFrame:
    """Attach ``security_id`` by CUSIP (then by the CUSIP inside a US ISIN) where the report's
    quarter end lies in one of ``cusip_map``'s validity intervals for it."""
    keyed = h.with_row_index("_r").with_columns(quarter_end("report_date").alias("_q"))
    hits = []
    for col in ("cusip", "isin_cusip"):
        hit = (
            keyed.select("_r", pl.col(col).alias("cusip"), "_q")
            .drop_nulls("cusip")
            .join(intervals, on="cusip")
            .filter(pl.col("_q").is_between(pl.col("from_period"), pl.col("to_period")))
            .select("_r", "security_id", pl.lit(col).alias("map_key"))
        )
        hits.append(hit)
    hit = pl.concat(hits).unique("_r", keep="first", maintain_order=True)
    return keyed.join(hit, on="_r", how="inner").drop("_r", "_q")


def report_closes(ids: list[str], dates: list[date]) -> pl.DataFrame:
    """(security_id, report_date, close): the last close on or before each report date."""
    from veyra.clean import prices

    lo = min(dates)
    bars = (
        prices.scan()
        .filter(pl.col("security_id").is_in(ids) & (pl.col("date") >= lo.replace(day=1)))
        .select("security_id", "date", "close")
        .collect()
        .sort("date")
    )
    grid = pl.DataFrame({"report_date": sorted(set(dates))}).sort("report_date")
    return (
        grid.join(pl.DataFrame({"security_id": ids}), how="cross")
        .sort("report_date")
        .join_asof(
            bars,
            left_on="report_date",
            right_on="date",
            by="security_id",
            tolerance="7d",
            check_sortedness=False,
        )  # fmt: skip
        .select("security_id", "report_date", "close")
    )


def build_holdings(funds: pl.DataFrame | None = None, quarters: list[str] | None = None) -> int:
    """Map staged equity positions to securities, one Parquet per filing quarter in
    ``HOLDINGS_DIR``. Returns the number of rows written."""
    from veyra.sec.holdings13f import CUSIP_MAP_PATH, map_intervals

    f = pl.read_parquet(FUNDS_PATH) if funds is None else funds
    meta = f.select("accn", "series_id", "cik", "sub_type", "report_date", "filed", "known",
                    "net_assets")  # fmt: skip
    iv = map_intervals(pl.read_parquet(CUSIP_MAP_PATH))
    total = 0
    for p in sorted(STAGE_DIR.glob("*_holdings.parquet")):
        q = p.name.split("_")[0]
        if quarters is not None and q not in quarters:
            continue
        h = pl.read_parquet(p).join(meta, on="accn", how="inner")
        m = map_holdings(h, iv)
        if m.height:
            cl = report_closes(m["security_id"].unique().to_list(),
                               m["report_date"].unique().to_list())  # fmt: skip
            m = m.join(cl, on=["security_id", "report_date"], how="left").with_columns(
                pl.when((pl.col("shares") > 0) & (pl.col("close") > 0))
                .then(pl.col("value") / pl.col("shares") / pl.col("close"))
                .alias("px_ratio")
            )
        m = m.select(
            "accn", "series_id", "cik", "sub_type", "report_date", "filed", "known",
            "security_id", "cusip", "isin", "map_key", "issuer", "title", "shares", "value",
            "currency", "pct_nav", "payoff", "net_assets", "px_ratio",
        )  # fmt: skip
        write_parquet_atomic(m, HOLDINGS_DIR / f"{q}.parquet")
        log.info("nport: %s: %d of %d positions mapped", q, m.height, h.height)
        total += m.height
    return total


def build(quarters: list[str] | None = None) -> dict[str, int]:
    """Funds, flows, holdings and flow pressure from everything staged."""
    f = build_funds()
    fl = build_flows(f)
    n = build_holdings(f, quarters)
    fit = build_fit()
    return {"filings": f.height, "flow_rows": fl.height, "holding_rows": n, "fit_rows": fit.height}


def update(client=None) -> dict[str, int]:
    """Download new quarters, stage them (deleting the zips) and rebuild."""
    download(client)
    stage()
    return build()


# --------------------------------------------------------------------------------------------
# Point-in-time views
# --------------------------------------------------------------------------------------------


def scan_holdings() -> pl.LazyFrame:
    return pl.scan_parquet(HOLDINGS_DIR / "*.parquet")


def effective_filings(funds: pl.DataFrame, asof: date) -> pl.DataFrame:
    """For each (series, report date), the latest filing known by ``asof`` (an NPORT-P/A
    restates the whole report)."""
    return (
        funds.filter(pl.col("known") <= asof)
        .sort("known", "filed", "accn")
        .unique(["series_id", "report_date"], keep="last")
    )


def holdings_asof(asof: date, max_age_days: int = 200) -> pl.DataFrame:
    """Each fund series' latest report known by ``asof`` (no older than ``max_age_days``),
    its mapped positions."""
    f = pl.read_parquet(FUNDS_PATH)
    eff = effective_filings(f, asof).filter(
        pl.col("report_date") >= asof - pl.duration(days=max_age_days)
    )
    latest = eff.sort("report_date").unique("series_id", keep="last").select("accn")
    return (
        scan_holdings()
        .filter(pl.col("known") <= asof)
        .join(latest.lazy(), on="accn", how="semi")
        .collect()
    )


def flow_pressure(asof: date | None = None, min_funds: int = 3) -> pl.DataFrame:
    """Flow-induced trading per (security_id, month), Lou (2012) style.

    For month ``m``, every fund series with a flow rate for ``m`` scales the holdings of its
    latest report dated before ``m`` (at most ``max lag`` 6 months old) by that rate:
    ``fit = sum shares * flow_rate / sum shares`` and ``fit_value`` (dollars at the report).
    Flows and holdings are taken as first reported (amendments ignored). With ``asof``, only
    filings known by then are used (a point-in-time recomputation); otherwise everything,
    and ``known`` is the latest contributing filing's date, which is conservative: funds
    with fiscal quarters ending up to two months after ``m`` report ``m`` last, about
    four months after it."""
    fl = pl.scan_parquet(FLOWS_PATH).filter(pl.col("flow_rate").is_not_null())
    h = scan_holdings().filter(pl.col("payoff") == "Long")
    if asof is not None:
        fl = fl.filter(pl.col("known") <= asof)
        h = h.filter(pl.col("known") <= asof)
    fl = (
        fl.sort("known", "filed")
        .group_by("series_id", "month")
        .agg(pl.col("flow_rate").first(), pl.col("known").first().alias("known_flow"))
        .with_columns(pl.col("flow_rate").clip(-0.9, 2.0))
    )
    # positions summed within a filing (a fund can list one stock in several lots), then the
    # first filing per series and report date: values as first reported, so a late amendment
    # neither revises history nor delays ``known``
    latest = (
        h.select("accn", "series_id", "report_date", "known", "filed")
        .unique()
        .sort("known", "filed", "accn")
        .group_by("series_id", "report_date")
        .agg(pl.col("accn").first())
    )
    h = (
        h.join(latest, on=["series_id", "report_date", "accn"], how="semi")
        .group_by("series_id", "report_date", "security_id")
        .agg(pl.col("shares").sum(), pl.col("value").sum(), pl.col("known").max().alias("known_h"))
    )
    reports = h.select("series_id", "report_date").unique().sort("report_date")
    # for each series-month, the latest report dated before the month starts (<= 6 months)
    pick = (
        fl.with_columns(pl.col("month").dt.month_start().alias("_m0"))
        .sort("_m0")
        .join_asof(
            reports.with_columns(pl.col("report_date").alias("_rd")),
            left_on="_m0",
            right_on="_rd",
            by="series_id",
            strategy="backward",
            check_sortedness=False,
            tolerance="190d",
        )  # fmt: skip
        .drop_nulls("report_date")
        .drop("_m0", "_rd")
    )
    j = pick.join(h, on=["series_id", "report_date"])
    out = (
        j.group_by("security_id", "month")
        .agg(
            ((pl.col("shares") * pl.col("flow_rate")).sum() / pl.col("shares").sum()).alias("fit"),
            (pl.col("value") * pl.col("flow_rate")).sum().alias("fit_value"),
            pl.col("value").sum().alias("fund_value"),
            pl.col("shares").sum().alias("fund_shares"),
            pl.col("series_id").n_unique().alias("n_funds"),
            pl.max_horizontal(pl.col("known_flow").max(), pl.col("known_h").max()).alias("known"),
        )
        .filter(pl.col("n_funds") >= min_funds)
        .sort("security_id", "month")
        .collect()
    )
    return out


def build_fit() -> pl.DataFrame:
    fit = flow_pressure()
    write_parquet_atomic(fit, FIT_PATH)
    log.info("nport: flow pressure for %d security-months", fit.height)
    return fit
