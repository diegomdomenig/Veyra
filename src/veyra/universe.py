"""Point-in-time monthly top-N universe of US common stocks (Phase 3).

At the close of the last session of each month (the *formation date*) every common stock is
ranked by its median daily dollar volume over the trailing 60 sessions, using only bars up to
and including that close. The membership chosen then holds for every session of the
following month: a signal computed on day d may only trade names that are members on day d.

Eligibility at formation:
- security type CS on the formation date: the type of the ticker-map segment that holds it
  (``identity.pit_types``; ADRs, ETFs, funds, preferreds, units, warrants and rights are
  excluded), not the master's, which is the line's last segment's (a later successor's type
  must not remove a stock's earlier history) and, as of the formation date, not an ADR, not
  typed as something other than a common stock, not a closed-end fund (by name, or by its SEC
  filings), not a business development company (by its SEC filings, or "BDC" in the name), not
  a REIT (SIC 6798 from Massive or EDGAR, or by name; see ``flag_reits``) and not a publicly
  traded partnership or other pass-through vehicle (by name); the ticker that day has no non-common
  suffix (lower-case ``pA``/``w``, or ``.U``/``.WS``/``.P``; share classes like BRK.B are
  kept);
- a bar on the formation date with a close of at least $5 (raw, not split-adjusted);
- traded on at least 50 of the last 60 sessions and 240 of the last 252 (about a year of
  history, needed to estimate betas and pair relationships);
- no ``ret_suspect`` bar in the last 60 sessions (an unexplained >5x move).

Selection keeps the size fixed while limiting turnover: a member stays while it ranks within
``buffer`` (1.2 x size); the remaining seats go to the best-ranked non-members.
"""

from __future__ import annotations

import logging
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.clean import identity, prices
from veyra.ingest import details
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar
from veyra.sec import investco

log = logging.getLogger(__name__)

SIZE = config.UNIVERSE_SIZE
BUFFER = round(1.2 * SIZE)
TYPES = ("CS",)
MIN_PRICE = 5.0
ADV_WINDOW = 60  # sessions
ADV_MIN_BARS = 50
HISTORY_WINDOW = 252  # sessions
HISTORY_MIN_BARS = 240
SUSPECT_WINDOW = 60  # sessions
# Ticker suffixes that mark something other than a common share: lower-case Massive suffixes
# (pA preferred, w when-issued, r rights) and dotted ones (.U units, .WS warrants, .P
# preferred, .R rights, .CL called). Share classes such as BRK.B or BF.A are kept.
NON_COMMON_TICKER = r"[a-z]|\.(U|UN|WS|WT|P|PR|R|RT|CL)$"
REIT_SIC = "6798"  # SIC "Real Estate Investment Trusts", as of the formation date
# Ticker details give a point-in-time security type, but before this month-end Massive types
# ADRs as CS (or leaves the type empty); from it on, ADRs are typed ADRC/ADRP.
TYPE_RELIABLE_FROM = date(2016, 10, 31)
# Point-in-time types that are kept. UNIT is kept because Massive still labels some converted
# partnerships as units (KKR & Co. Inc., 2018-2020); real units fail the other rules.
COMMON_TYPES = ("CS", "UNIT")
# ADRs recognised by name, needed before TYPE_RELIABLE_FROM: "TEVA PHARMACEUTCL INDS ADR",
# "TOTAL S.A. ADS (REPTG 1/2 OF A SH)", "ANGLOGOLD ASHANTI LIMITEDADS (EA REPTG ONE ORD)",
# "CNINSURE INC SPON ADR", "EDP-ELECT DE PORTUGAL S A (REPTG 10 ORD)", "EMPRESA NACIONAL
# CHILE(RP30SHS" (Endesa Chile, typed CS by Massive even after 2016).
ADR_NAME = (
    r"(?i)\bADRS?\b|\bADSS?\b(?:[^-]|$)|LIMITEDADS\b|\bAMERICAN DEPOSIT[AO]RY\b"
    r"|\bSPON(?:SORED)? AD[RS]|\bRE?P[A-Z]*\.? \(?(?:ONE|\d+(?:/\d+)?)(?: OF A)? (?:ORD|PFD|SH)"
    r"|\(RE?P\d+ ?SHS?\b"
)
# Publicly traded partnerships (MLPs and others issuing K-1s) and other pass-through vehicles
# (LLC units, royalty trusts, Canadian income trusts, income deposit securities), recognised by
# their name as of the formation date: "ENTERPRISE PRODS PARTNERS L P", "Energy Transfer LP
# Common Units", "THE BLACKSTONE GROUP L.P. COM UNITS RPTG LTD PTNR INTERESTS" (until 2019),
# "LINN ENERGY LLC COM UTS REP LTD LIABILITY CO INTS", "APOLLO GLOBAL MGMT LLC CL A RPSTG CL A
# LTD LIABILITY CO" (until 2019), "SAN JUAN BASIN ROYALTY TR", "PRECISION DRILLING TR UNIT".
PARTNERSHIP_NAME = (
    r"(?i)\bL\.?\s?P\.?(?:$|[\s,)])|\bLIMITED PARTNERSHIP\b|\bLTD\.? PART|\bPTNR\b"
    r"|\bCOMMON UNITS\b|\bUNITS REPRESENTING\b|\bLIMITED PARTNER\b"
    r"|\bLTD\.? LIAB|\bLIMITED LIABILITY COMPANY INT|\bUTS\b|\bUBI\b"
    r"|\bTR(?:UST)?\.? UNITS?\b|\bTR-TR UNITS\b|\bROYALTY (?:TR|TRUST|TST)\b"
)
# Closed-end funds, by their name as of the formation date. Massive types most of them CS, in
# the snapshots before 2016 and after ("PREFERRED INCOME STRATEGIES FUND INC.", later
# "BLACKROCK CREDIT ALLOCATION INCOME TRUST"; "NUVEEN PREMIUN INC MUN FUND"; "Calamos
# Convertible Opportunities and Income Fund"), so the type rule misses them: 43 were top-2000
# members (2,057 member-months, up to 37 in a month) before this rule (2026-12-17); no ETF
# was. A fund is a name with FUND/FD, or a fund sponsor's name followed by a fund word
# (TRUST, INCOME, MUNI, YIELD, ...). BDCs named "Fund" (Blackstone Secured Lending Fund) go
# too. Every other BDC and registered fund is found from its SEC filings (``bdc``, below).
FUND_NAME = (
    r"(?i)\bFUNDS?\b|\bFN?DS?\b|\bCLOSED[- ]END\b"
    r"|\b(?:BLACK ?ROCK|BALCKROCK|NUVEEN|CALAMOS|EATON VANCE|PIMCO|COHEN & STEERS|GABELLI|ABERDEEN"
    r"|TEMPLETON|DWS|SCUDDER|WESTERN ASSET|ALLIANCEBERNSTEIN|JOHN HANCOCK|DOUBLELINE|MFS|PUTNAM"
    r"|NEUBERGER|KAYNE ANDERSON|TORTOISE|CLEARBRIDGE|VIRTUS|FIRST TRUST|DELAWARE INVTS|BARINGS"
    r"|ROYCE|HELIOS|RMR)\b.*\b(?:TR|TST|TRUST|INCOME|INCM|MUNI\w*|OPPORTUNIT\w*|OPPTY|PORTFOLIO"
    r"|STRATEG\w*|YIELD|YLD|BOND|BD)\b"
)
# Operating companies with a fund word in the name: Enerplus (an income trust until 2011,
# named "Enerplus Resources Fund" in Massive's records after it became a corporation).
FUND_NAME_KEEP = r"(?i)\bENERPLUS\b"
# Business development companies (decision 13, 2026-12-17): closed-end investment companies
# that Massive types CS under operating-company names (Ares Capital, Main Street Capital). They
# are found point in time from their SEC filings (``sec.investco``: 10-K and 10-Q under a
# ``814-`` file number, N-54A elections, N-54C withdrawals), reason ``bdc``; registered
# closed-end funds found the same way (N-CSR and the like: Tri-Continental, Altaba from 2017)
# get ``fund``. The name is the fallback for a security without SEC data.
BDC_NAME = r"(?i)\bBDC\b"
# BDCs the SEC data on disk does not show (no cached submissions document; the full-index on
# disk keeps few N-54A or N-2 forms): MVC Capital.
BDC_IDS = ("MVC@2004-01-02",)
# REITs (decision 13): SIC 6798 from Massive (the last code seen up to the formation date, as
# its monthly records often lack one: Universal Health Realty) or from EDGAR (FSDS, the SIC of
# the latest 10-K or 10-Q: Ramco-Gershenson, Urstadt Biddle), "REIT" in the name of the
# month, or a real-estate SIC (65xx, either source) with a REIT-style name (Government
# Properties Income Trust, Piedmont Office Realty Trust, Getty Realty). Real-estate operators
# (CBRE, Jones Lang LaSalle, St. Joe, Kennedy-Wilson, Forestar, Howard Hughes) pass.
REIT_NAME = r"(?i)\bREITS?\b|\bREAL ESTATE INVESTMENT TR"
REIT_STYLE_NAME = r"(?i)\b(?:TRUST|TR|TRST|TST|PROPERTIES|PPTYS|REALTY|RLTY)\b"
REAL_ESTATE_SIC = "65"
# REITs the rules above miss (real-estate SIC, no REIT word in the name), from the date they
# became REITs (2026-12-17 review of the top-2000 members).
REIT_IDS: dict[str, date] = {
    "DFT@2007-10-19": date(2007, 10, 19),  # DuPont Fabros Technology, a REIT from its IPO
    "CCG@2010-10-14": date(2010, 10, 14),  # Campus Crest Communities, a REIT from its IPO
    "RESI@2012-12-24": date(2012, 12, 24),  # Altisource Residential / Front Yard Residential
    "INVH@2017-02-01": date(2017, 2, 1),  # Invitation Homes
    "EFC@2010-10-08": date(2019, 1, 1),  # Ellington Financial: a partnership for tax until 2018
    "NRF@2004-10-26": date(2004, 10, 26),  # NorthStar Realty Finance (no SIC before 2012)
    # REITs for as long as we have prices, but without an SIC code or a telling name in their
    # first years (2026-12-24, after the SEC data sets were fetched again)
    "BRE@2004-01-02": date(2004, 1, 2),  # BRE Properties
    "CLP@2004-01-02": date(2004, 1, 2),  # Colonial Properties Trust
    "EQY@2004-01-02": date(2004, 1, 2),  # Equity One
    "GRT@2004-01-02": date(2004, 1, 2),  # Glimcher Realty Trust
    "HME@2004-01-02": date(2004, 1, 2),  # Home Properties
    "LRY@2004-01-02": date(2004, 1, 2),  # Liberty Property Trust
    "NNN@2004-01-02": date(2004, 1, 2),  # Commercial Net Lease Realty
    "PSA@2004-01-02": date(2004, 1, 2),  # Public Storage
    "RPT@2004-01-02": date(2004, 1, 2),  # Ramco-Gershenson Properties Trust
    "TCO@2004-01-02": date(2004, 1, 2),  # Taubman Centers
    "YSI@2004-10-22": date(2004, 10, 22),  # U-Store-It Trust
}
# Not REITs from the given date, whatever the SIC code or name says: Howard Hughes (never a
# REIT; Massive and EDGAR code it 6798), Walter Investment Management (a REIT until 2011, which
# EDGAR coded 6798 until 2014) and Regional Health Properties (SIC 6519, never a REIT).
REIT_KEEP: dict[str, date] = {
    "HHCw@2010-11-05": date(2010, 11, 5),
    "HCM@2004-01-02": date(2011, 7, 1),
    "ADK@2006-12-21": date(2006, 12, 21),  # Regional Health Properties, a healthcare operator
    # operating companies Massive codes 6798 (2026-12-17 review)
    "NDN@2004-01-02": date(2004, 1, 2),  # 99 Cents Only Stores, a retailer
    "ARC@2004-02-12": date(2007, 7, 31),  # Hilltop Holdings after selling the ARC REIT business
    "ATLS@2004-05-11": date(2004, 5, 11),  # Atlas Energy / Atlas America, oil and gas
    "DEXO@2010-02-01": date(2010, 2, 1),  # Dex One, directory publisher
    "VCG@2005-02-09": date(2005, 2, 9),  # Valor Communications / Windstream, telecom
    "WRD@2009-08-20": date(2009, 8, 20),  # WildHorse Resource Development, oil and gas
}
# Massive sometimes drops the "L.P." for a while ("Enterprise Products Partners", 2016-2019),
# so a partnership stays one until a later name marks a corporation ("KKR & Co. Inc.").
CORPORATION_NAME = r"(?i)\b(?:INC|INCORPORATED|CORP|CORPORATION|PLC|LTD|LIMITED|N\.V|S\.A|AG|SE)\b"


def path(size: int = SIZE) -> Path:
    return config.universe_path(size)


# --------------------------------------------------------------------------- formation dates


def formation_dates(cal: pl.DataFrame) -> pl.DataFrame:
    """Last session of every complete month in the data calendar ``cal`` (date, di), with the
    session range its membership covers (the whole next month, by the NYSE calendar)."""
    data_end = cal["date"].max()
    last = cal.group_by(pl.col("date").dt.strftime("%Y-%m").alias("ym")).agg(
        pl.col("date").max(), pl.col("di").max()
    )
    rows = []
    for d, di in last.sort("date").select("date", "di").iter_rows():
        if d == data_end and d != nyse_calendar.last_session_of_month(d.year, d.month):
            continue  # month still in progress
        nxt = nyse_calendar.next_session(d)
        rows.append(
            {
                "formation_date": d,
                "di": di,
                "effective_start": nxt,
                "effective_end": nyse_calendar.last_session_of_month(nxt.year, nxt.month),
            }
        )
    return pl.DataFrame(
        rows,
        schema={
            "formation_date": pl.Date,
            "di": pl.UInt32,
            "effective_start": pl.Date,
            "effective_end": pl.Date,
        },
    )


# --------------------------------------------------------------------------- candidates


def trailing_stats(bars: pl.LazyFrame) -> pl.LazyFrame:
    """Per-bar trailing statistics. ``bars`` has security_id, di, dollar_volume, ret_suspect,
    one row per traded session; windows count sessions, so missing bars shrink the counts."""
    one = pl.col("di").is_not_null().cast(pl.Int32)  # a column of 1s
    return bars.sort("security_id", "di").with_columns(
        pl.col("dollar_volume")
        .rolling_median_by("di", window_size=f"{ADV_WINDOW}i")
        .over("security_id")
        .alias("adv"),
        one.rolling_sum_by("di", window_size=f"{ADV_WINDOW}i")
        .over("security_id")
        .alias("adv_bars"),
        one.rolling_sum_by("di", window_size=f"{HISTORY_WINDOW}i")
        .over("security_id")
        .alias("history_bars"),
        pl.col("ret_suspect")
        .fill_null(False)
        .cast(pl.Int32)
        .rolling_max_by("di", window_size=f"{SUSPECT_WINDOW}i")
        .over("security_id")
        .cast(pl.Boolean)
        .alias("suspect_recent"),
    )


def exclusion_reason() -> pl.Expr:
    """First failed eligibility rule, or null for an eligible row."""
    return (
        pl.when(pl.col("ticker").str.contains(NON_COMMON_TICKER))
        .then(pl.lit("ticker_suffix"))
        .when(
            pl.col("pit_type").str.starts_with("ADR").fill_null(False)
            | pl.col("pit_name").str.contains(ADR_NAME).fill_null(False)
            | (pl.col("adr_before_typed") & (pl.col("formation_date") < TYPE_RELIABLE_FROM))
        )
        .then(pl.lit("adr"))
        .when(pl.col("pit_type").is_not_null() & ~pl.col("pit_type").is_in(COMMON_TYPES))
        .then(pl.lit("not_common"))
        .when(
            pl.col("pit_name").str.contains(FUND_NAME).fill_null(False)
            & ~pl.col("pit_name").str.contains(FUND_NAME_KEEP).fill_null(False)
        )
        .then(pl.lit("fund"))
        .when(
            (pl.col("investco") == "bdc").fill_null(False)
            | (
                pl.col("investco").is_null()
                & pl.col("pit_name").str.contains(BDC_NAME).fill_null(False)
            )
            | pl.col("security_id").is_in(BDC_IDS)
        )
        .then(pl.lit("bdc"))
        .when((pl.col("investco") == "fund").fill_null(False))
        .then(pl.lit("fund"))
        .when(pl.col("reit"))
        .then(pl.lit("reit"))
        .when(pl.col("partnership"))
        .then(pl.lit("partnership"))
        .when(pl.col("close").is_null() | (pl.col("close") < MIN_PRICE))
        .then(pl.lit("price"))
        .when(pl.col("history_bars") < HISTORY_MIN_BARS)
        .then(pl.lit("history"))
        .when(pl.col("adv_bars") < ADV_MIN_BARS)
        .then(pl.lit("thin_trading"))
        .when(pl.col("suspect_recent"))
        .then(pl.lit("suspect_return"))
        .when(pl.col("adv").is_null() | (pl.col("adv") <= 0))
        .then(pl.lit("no_volume"))
    )


def candidates(
    cal: pl.DataFrame, forms: pl.DataFrame, master: pl.DataFrame, end: date | None = None
) -> pl.DataFrame:
    """Every security of an allowed type that traded on a formation date, with its stats,
    exclusion reason and rank among the eligible. ``end`` hides bars after that date.

    SIC code, name and type come from Massive's ticker details as of the formation date (the
    month-end download in ``ingest.details``); for a month without them see ``add_pit_name``.
    The type rule reads the segment holding the formation date (``common_at_formation``)."""
    tmap = identity.load_ticker_map()
    seg_types = identity.pit_types(tmap, master)
    typed = seg_types.filter(pl.col("seg_type").is_in(TYPES)).select("security_id").unique()
    ids = master.join(typed, on="security_id", how="semi").select("security_id", "cik", "name")
    lf = prices.scan()
    if end is not None:
        lf = lf.filter(pl.col("date") <= end)
    bars = (
        lf.select("date", "security_id", "ticker", "close_clean", "dollar_volume", "ret_suspect")
        .join(ids.lazy().select("security_id"), on="security_id", how="semi")
        .join(cal.lazy(), on="date")
    )
    stats = (
        trailing_stats(bars)
        .join(forms.lazy().select("di", "formation_date"), on="di")
        .rename({"close_clean": "close"})
        .collect()
        .pipe(common_at_formation, seg_types)
    )
    pit = details.scan_monthly().select(
        "ticker",
        pl.col("date").alias("formation_date"),
        "sic_code",
        pl.col("name").alias("details_name"),
        pl.col("type").alias("pit_type"),
    )
    stats = (
        stats.join(ids, on="security_id", how="left")
        .join(pit.collect(), on=["ticker", "formation_date"], how="left")
        .pipe(add_pit_name)
        .join(adrs_before_typed(tmap), on="security_id", how="left")
        .with_columns(pl.col("adr_before_typed").fill_null(False))
        .pipe(flag_partnerships)
        .pipe(add_sec_status)
        .pipe(flag_reits)
        .drop("details_name", "edgar_sic")
    )
    return rank(stats)


def common_at_formation(stats: pl.DataFrame, seg_types: pl.DataFrame) -> pl.DataFrame:
    """The rows of ``stats`` (security_id, ticker, formation_date, ...) whose security is of
    a type in ``TYPES`` on the formation date: the type of its ticker-map segment that holds
    that date under that ticker (``seg_types``: ``identity.pit_types``). A line the linker ran
    from a common stock into a preferred, an ETF or an ADR (before that was refused,
    2026-12-18) keeps its common-stock years; a security that was something else first (a
    unit, a when-issued line) enters only from its common-stock segment."""
    seg = seg_types.select(
        "security_id", "ticker", "start_date", "end_date", pl.col("seg_type").alias("_seg_type")
    )
    keyed = stats.with_row_index("_r")
    hit = (
        keyed.select("_r", "security_id", "ticker", "formation_date")
        .join(seg, on=["security_id", "ticker"])
        .filter(pl.col("formation_date").is_between(pl.col("start_date"), pl.col("end_date")))
        .unique("_r", keep="first")
        .select("_r", "_seg_type")
    )
    out = keyed.join(hit, on="_r", how="left")
    missing = out.filter(pl.col("_seg_type").is_null()).height
    if missing:
        log.warning("universe: %d candidate rows without a ticker-map segment dropped", missing)
    return out.filter(pl.col("_seg_type").is_in(TYPES)).sort("_r").drop("_r", "_seg_type")


def add_pit_name(stats: pl.DataFrame) -> pl.DataFrame:
    """Add ``pit_name``, the name the ADR, fund, BDC, REIT and partnership rules read.

    ``details_name`` is Massive's name as of the formation date, null in a month without
    ticker details for the ticker. ``pit_name`` carries the security's last earlier details
    name over such months and stays null before its first one. It never uses the master's
    name (the latest, years later for a renamed company: a partnership since converted, a fund
    since renamed) nor any later name: a later name would differ from what a build with data up
    to the date sees, so ``check_point_in_time`` would flag it. The month-end download covers
    each universe candidate's first month in scope (``ingest.details.ingest_candidates``), so
    the null case is left for tickers Massive does not know. The rule that ends a partnership
    (a corporate name) reads only ``details_name``, the month's own record."""
    return stats.with_columns(
        pl.col("details_name")
        .forward_fill()
        .over("security_id", order_by="formation_date")
        .alias("pit_name")
    )


def add_sec_status(stats: pl.DataFrame) -> pl.DataFrame:
    """Add ``investco`` (``bdc``, ``fund`` or null) and ``edgar_sic``, as of each formation
    date, from the SEC data on disk for the security's master CIK (``sec.investco``)."""
    keys = stats.select("cik", "formation_date").drop_nulls().unique()
    ciks = keys["cik"].unique().to_list()
    ev = investco.events(ciks)
    log.info("universe: %d investment-company filings of %d CIKs", ev.height, len(ciks))
    keys = investco.sic_asof(investco.edgar_sic(ciks), investco.states(ev, keys))
    return stats.join(keys, on=["cik", "formation_date"], how="left")


def flag_reits(stats: pl.DataFrame) -> pl.DataFrame:
    """Add ``reit`` (see ``REIT_NAME``). Massive's SIC and name are carried forward over
    months that lack one; only codes and names up to each formation date are used."""
    massive = pl.col("sic_code").forward_fill().over("security_id", order_by="formation_date")
    edgar = pl.col("edgar_sic")
    name = pl.col("pit_name")
    real_estate = massive.str.starts_with(REAL_ESTATE_SIC).fill_null(False) | edgar.str.starts_with(
        REAL_ESTATE_SIC
    ).fill_null(False)
    rule = (
        (massive == REIT_SIC).fill_null(False)
        | (edgar == REIT_SIC).fill_null(False)
        | name.str.contains(REIT_NAME).fill_null(False)
        | (real_estate & name.str.contains(REIT_STYLE_NAME).fill_null(False))
    )
    listed = pl.col("formation_date") >= pl.col("security_id").replace_strict(
        REIT_IDS, default=None, return_dtype=pl.Date
    )
    kept = pl.col("formation_date") >= pl.col("security_id").replace_strict(
        REIT_KEEP, default=None, return_dtype=pl.Date
    )
    return stats.with_columns(
        ((rule | listed.fill_null(False)) & ~kept.fill_null(False)).alias("reit")
    )


def adrs_before_typed(tmap: pl.DataFrame) -> pl.DataFrame:
    """Securities whose first ticker-details type from ``TYPE_RELIABLE_FROM`` on is an ADR.

    Before that month Massive types ADRs as common stock, so an ADR such as AstraZeneca
    ("ASTRAZENECA PLC") cannot be told apart from an ordinary share. Being an ADR is a
    property of the listing that was known at the time, so the first reliable type is applied
    to the earlier months. This is the one input of the universe taken from after the
    formation date."""
    obs = (
        details.scan_monthly()
        .filter(
            pl.col("found") & (pl.col("date") >= TYPE_RELIABLE_FROM) & pl.col("type").is_not_null()
        )
        .select("ticker", "date", "type")
        .collect()
    )
    return (
        obs.join(tmap.select("security_id", "ticker", "start_date", "end_date"), on="ticker")
        .filter(pl.col("date").is_between("start_date", "end_date"))
        .sort("security_id", "date")
        .group_by("security_id", maintain_order=True)
        .agg(pl.col("type").first())
        .filter(pl.col("type").str.starts_with("ADR"))
        .select("security_id", pl.lit(True).alias("adr_before_typed"))
    )


def flag_partnerships(stats: pl.DataFrame) -> pl.DataFrame:
    """Add ``partnership``: the name as of the formation date marks a partnership, or an
    earlier one did and no name since has marked a corporation. Uses only names up to each
    formation date."""
    lp = pl.col("pit_name").str.contains(PARTNERSHIP_NAME).fill_null(False)
    corp = pl.col("details_name").str.contains(CORPORATION_NAME).fill_null(False)
    state = pl.when(lp).then(True).when(corp).then(False).otherwise(None)
    return stats.with_columns(
        state.forward_fill()
        .over("security_id", order_by="formation_date")
        .fill_null(False)
        .alias("partnership")
    )


# Exclusions that read ticker details or a name: new details can lift (or add) them.
DETAILS_REASONS = ("adr", "not_common", "fund", "bdc", "reit", "partnership")


def details_scope(ranked: pl.DataFrame, limit: int) -> pl.DataFrame:
    """(formation_date, security_id, ticker) of the ``rank`` output rows whose ticker details
    can matter for membership: rows that pass every bar rule (ticker, price, history, trading,
    returns), are eligible or excluded only by a rule in ``DETAILS_REASONS``, and have an ADV
    at least that of the eligible row ranked ``limit`` on their formation date (every such row
    where fewer are eligible). A ``limit`` above ``BUFFER`` leaves room for the names that
    the new details exclude, which pull lower-ranked names up."""
    bars_ok = (
        ~pl.col("ticker").str.contains(NON_COMMON_TICKER)
        & (pl.col("close") >= MIN_PRICE)
        & (pl.col("history_bars") >= HISTORY_MIN_BARS)
        & (pl.col("adv_bars") >= ADV_MIN_BARS)
        & ~pl.col("suspect_recent")
        & (pl.col("adv") > 0)
    ).fill_null(False)
    floor = ranked.filter(pl.col("rank") == limit).select(
        "formation_date", pl.col("adv").alias("_floor")
    )
    return (
        ranked.filter(
            bars_ok & (pl.col("reason").is_null() | pl.col("reason").is_in(DETAILS_REASONS))
        )
        .join(floor, on="formation_date", how="left")
        .filter(pl.col("adv") >= pl.col("_floor").fill_null(0.0))
        .select("formation_date", "security_id", "ticker")
    )


def rank(stats: pl.DataFrame) -> pl.DataFrame:
    """Add ``reason`` and ``rank`` (1 = highest ADV among eligible rows of a formation date)."""
    return (
        stats.with_columns(exclusion_reason().alias("reason"))
        .with_columns(pl.col("reason").is_null().alias("eligible"))
        .sort(
            "formation_date",
            "eligible",
            "adv",
            "security_id",
            descending=[False, True, True, False],
        )
        .with_columns(
            pl.when(pl.col("eligible"))
            .then(pl.int_range(1, pl.len() + 1).over("formation_date"))
            .cast(pl.Int32)
            .alias("rank")
        )
    )


# --------------------------------------------------------------------------- selection


def select_members(ranked: pl.DataFrame, size: int = SIZE, buffer: int = BUFFER) -> pl.DataFrame:
    """Add ``member`` and ``new_member``, walking formation dates in order.

    Members of the previous month that rank within ``buffer`` keep their seat (the best
    ``size`` of them if there are more); the rest of the ``size`` seats go to the best-ranked
    eligible non-members."""
    keys = ranked.filter(pl.col("eligible")).select("formation_date", "security_id", "rank")
    prev: set[str] = set()
    out_f, out_s, out_new = [], [], []
    for (f,), grp in keys.sort("formation_date", "rank").group_by(
        "formation_date", maintain_order=True
    ):
        ids = grp["security_id"].to_list()
        ranks = grp["rank"].to_list()
        kept = [s for s, r in zip(ids, ranks, strict=True) if s in prev and r <= buffer][:size]
        kept_set = set(kept)
        fill = [s for s in ids if s not in kept_set][: size - len(kept)]
        members = kept_set | set(fill)
        out_f += [f] * len(members)
        out_s += list(members)
        out_new += [s not in prev for s in members]
        prev = members
    sel = pl.DataFrame(
        {"formation_date": out_f, "security_id": out_s, "new_member": out_new},
        schema={"formation_date": pl.Date, "security_id": pl.String, "new_member": pl.Boolean},
    )
    return ranked.join(sel, on=["formation_date", "security_id"], how="left").with_columns(
        pl.col("new_member").is_not_null().alias("member"),
        pl.col("new_member").fill_null(False),
    )


# --------------------------------------------------------------------------- build / load

OUT_COLS = [
    "formation_date",
    "effective_start",
    "effective_end",
    "security_id",
    "ticker",
    "cik",
    "name",
    "sic_code",
    "investco",
    "pit_type",
    "pit_name",
    "close",
    "adv",
    "adv_bars",
    "history_bars",
    "suspect_recent",
    "reason",
    "eligible",
    "rank",
    "member",
    "new_member",
]


def compute(
    size: int = SIZE, buffer: int = BUFFER, end: date | None = None, first: date | None = None
) -> pl.DataFrame:
    """The universe table, from bars up to ``end`` (default: all). It starts at ``first``
    (default: the first month with ``size`` eligible names; 2004 lacks a year of history)."""
    cal = identity.load_calendar()
    if end is not None:
        cal = cal.filter(pl.col("date") <= end)
    forms = formation_dates(cal)
    log.info("universe: ranking %d formation dates", forms.height)
    ranked = candidates(cal, forms, identity.load_master(), end)
    if first is None:
        n_elig = ranked.group_by("formation_date").agg(pl.col("eligible").sum())
        first = n_elig.filter(pl.col("eligible") >= size)["formation_date"].min()
        if first is None:
            raise ValueError(f"no formation date has {size} eligible securities")
    forms = forms.filter(pl.col("formation_date") >= first)
    ranked = ranked.filter(pl.col("formation_date") >= first)
    return (
        select_members(ranked, size, buffer)
        .join(forms.drop("di"), on="formation_date")
        .select(OUT_COLS)
        .sort("formation_date", pl.col("rank").fill_null(1 << 30), "security_id")
    )


CHECK_CUTOFFS = (date(2008, 9, 17), date(2016, 3, 15), date(2024, 11, 20))


def check_point_in_time(
    size: int = SIZE, buffer: int = BUFFER, cutoffs: tuple[date, ...] = CHECK_CUTOFFS
) -> dict:
    """Rebuild the universe from bars up to each cutoff and compare it with the stored one
    (built with the same size and buffer): every month formed before the cutoff must come
    out identical, i.e. no future data was used."""
    full = load(size)
    k = ["formation_date", "security_id", "rank", "member", "new_member", "reason"]
    out = {}
    for cut in cutoffs:
        part = compute(size, buffer, end=cut, first=full["formation_date"].min()).select(k)
        ref = full.filter(pl.col("formation_date") <= part["formation_date"].max()).select(k)
        diff = (
            part.join(ref, on=k, how="anti", nulls_equal=True).height
            + ref.join(part, on=k, how="anti", nulls_equal=True).height
        )
        out[str(cut)] = {"formations": part["formation_date"].n_unique(), "differences": diff}
    return out


def build(size: int = SIZE, buffer: int = BUFFER) -> dict:
    out = compute(size, buffer)
    write_parquet_atomic(out, path(size))
    per = (
        out.filter("member")
        .group_by("formation_date")
        .agg(pl.len().alias("n"), pl.col("new_member").sum().alias("new"))
    )
    return {
        "path": str(path(size)),
        "formation_dates": per.height,
        "first": str(per["formation_date"].min()),
        "last": str(per["formation_date"].max()),
        "securities_ever_member": out.filter("member")["security_id"].n_unique(),
        "min_members": per["n"].min(),
        "mean_monthly_new": round(per.sort("formation_date")["new"][1:].mean(), 1),
    }


def load(size: int = SIZE) -> pl.DataFrame:
    """All candidates of every formation date; filter on ``member`` for the universe."""
    return pl.read_parquet(path(size))


def members(on: date, size: int = SIZE) -> pl.DataFrame:
    """Members tradable on session ``on``: those of the latest formation date before it."""
    u = load(size).filter(pl.col("member"))
    f = u.filter(pl.col("formation_date") < on)["formation_date"].max()
    if f is None:
        return u.clear()
    out = u.filter(pl.col("formation_date") == f)
    if on > out["effective_end"][0]:
        log.warning("universe: %s is past the last formation's month (%s)", on, f)
    return out


def daily(size: int = SIZE) -> pl.DataFrame:
    """(date, security_id, formation_date) for every data session a security is a member."""
    cal = identity.load_calendar().select("date")
    u = (
        load(size)
        .filter(pl.col("member"))
        .select("formation_date", "effective_start", "effective_end", "security_id")
    )
    forms = u.select("formation_date", "effective_start", "effective_end").unique()
    days = (
        cal.sort("date")
        .join_asof(forms.sort("effective_start"), left_on="date", right_on="effective_start")
        .filter(pl.col("date") <= pl.col("effective_end"))
        .select("date", "formation_date")
    )
    return days.join(u.select("formation_date", "security_id"), on="formation_date").sort(
        "date", "security_id"
    )
