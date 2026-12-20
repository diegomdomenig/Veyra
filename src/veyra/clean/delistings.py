"""Delisting returns for universe members whose bars stop for good (decision 10, 2026-12-16).

A held stock whose bars stop used to earn 0 forever. Here every security that was a top-N
member on its last bar, and has no bar after it through ``end`` (``config.SEALED_END``), gets
a delisting return on its first missing session, which ``research.panel`` puts in ``ret`` so
the backtest books it for whoever held the stock at the last close. A security that only left
the universe keeps its bars and is not a stop; one whose company traded on at once under
another security id (same CIK, first bar within ``CONTINUE_DAYS``: a ticker change the
identity layer did not link) is class ``continued`` and gets 0.

Each stop is classified from the SEC filings of its CIKs (``sec.ciks``, ``security_ciks``
over the stop, and the master's CIK), filed by ``end``, in this order:

1. ``performance``, bankruptcy: an 8-K item 1.03 from ``BANKRUPTCY_BEFORE`` days before the
   last bar to ``AFTER`` days after, with the price in ``distress`` (a close under $5, or
   down more than 30% over the last 5 bars or 50% over the last 60).
2. ``merger``: an 8-K item 2.01 (completed acquisition or disposition) within ``AROUND``
   days of the last bar; or a merger proxy, S-4, tender offer or 425 on the CIK from
   ``DEAL_BEFORE`` days before to ``AFTER`` after; or a merger agreement naming the security
   as target in ``merger_terms`` in the ``DEAL_BEFORE`` days before. Return 0: the last close
   is close to the deal value.
3. ``performance``, exchange delisting: Form 25 / 25-NSE or an 8-K item 3.01 from
   ``DELIST_BEFORE`` days before to ``AFTER`` after, no merger evidence, and ``distress``.
4. ``performance``, collapse: the last close is more than ``COLLAPSE`` below the close five
   bars earlier (Signature Bank, seized over a weekend, files nothing first).
5. ``unclassified``: none of these. Return 0, listed for review. ``by_name`` then looks for
   the same evidence (merger forms; Form 25 with distress) under filers whose name matches,
   in the SEC full-index, because the CIK we map an old name to is sometimes another
   company's.

Then the hand review wins: ``DELISTING_OVERRIDES`` sets the class (``voluntary`` for ADR and
fund delistings, SPAC and trust liquidations, moves abroad), return and reason of each stop
it lists.

Distress is required for the filings in 1 and 3 (a departure from the plain rule of decision
10): Form 25 is also filed at every completed merger, and in the first build 60 of 64
"exchange delistings" were foreign-company mergers and schemes (Agrium, Goldcorp, SodaStream,
Yamana), voluntary delistings of ADRs (Daimler, TDK) or SPAC liquidations (PSTH) at a stable
price, and a few 1.03 tags sat on merger-closing 8-Ks (ClubCorp, Ping Identity). Without
distress such stops are ``unclassified`` (0) with reason "delisting filing, no distress".

Performance stops get the standard academic estimates (Shumway 1997; Shumway and Warther
1999): ``PERF_NYSE`` for NYSE, NYSE American and NYSE Arca listings, ``PERF_NASDAQ`` for
Nasdaq, by the master's ``primary_exchange`` (unknown, names delisted before about 2007: a
plain ticker of four or five letters is taken as Nasdaq, else ``PERF_NYSE``).

Built on top-2000 members through 2023-12-31 (2026-12-16, after the clean rebuild of the same
night): 1,725 stops (2005-2023; 1,036 from 2012); 1,620 merger (169 of them found by name),
11 performance (4 bankruptcy: LEH, GTAT, REV, SIVB; 2 exchange delisting: NWACQ, RINO;
5 collapse: LFG, PUDA, YNDX, SBNY, FRC), 11 continued, 83 unclassified (50 with a delisting
filing but no distress, 33 with no evidence). SIVB and SBNY are performance (Nasdaq, -55%).
The review of the 83 (2026-12-17, ``DELISTING_OVERRIDES``) makes 5 of them performance
(CAGC, WATG: Nasdaq, -55%) and leaves the rest at 0; MERQ, AH and HGR, forced off their
exchange for missed filings at a stable price, are ``forced_stable`` (0; user, 2026-12-17). See
``build`` for the counts of a run.

Point in time: only bars and filings dated by ``end`` are read; a stock whose bars stop in
the last weeks before ``end`` may be classified on filings made before its stop only. The
classification itself uses filings after the last bar (up to ``AFTER`` days): it sets the
return booked on the first missing session, which no strategy can trade on.

Table: ``data/clean/delistings.parquet``, one row per stop: security_id, ticker, cik,
exchange, last_date, first_missing, last_close, ret_5, class, reason, evidence, dlret.

Holdout (``config.HOLDOUT_OPEN``): the sealed table stops at ``SEALED_END``, so a holdout
panel reading it would book 0 for every 2024-2026 stop. In open mode ``PATH`` is
``HOLDOUT_PATH``, a table through ``HOLDOUT_END`` under the holdout data root itself
(``<VEYRA_DATA_DIR>/holdout/``; its ``clean/`` links to the sealed ``data/clean``, so it cannot
go there), and ``build`` defaults to ``HOLDOUT_END``. Sealed research never sees a 2024+
row: ``build`` refuses an end past ``SEALED_END`` and ``load`` drops later rows.
"""

from __future__ import annotations

import logging
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config, universe
from veyra.clean import identity, prices
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

SEALED_PATH = identity.CLEAN_DIR / "delistings.parquet"
# The open holdout's table, under the holdout data root (never written in sealed mode)
HOLDOUT_PATH = config.DATA_DIR / "holdout" / "delistings.parquet"
PATH = HOLDOUT_PATH if config.HOLDOUT_OPEN else SEALED_PATH  # the table research reads
END = config.HOLDOUT_END if config.HOLDOUT_OPEN else config.SEALED_END  # ``build``'s default
FILINGS_PATH = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
FILING_CIKS_PATH = config.DATA_DIR / "clean" / "sec" / "filing_ciks.parquet"
CIKS_PATH = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
MERGER_TERMS_PATH = config.DATA_DIR / "clean" / "sec" / "merger_terms.parquet"
INDEX_DIR = config.RAW_DIR / "sec" / "full-index"  # sec.events.INDEX_DIR

PERF_NYSE = -0.30
PERF_NASDAQ = -0.55
NYSE_GROUP = frozenset({"XNYS", "XASE", "ARCX"})
COLLAPSE = 0.30  # last close this far below the close five bars before
DISTRESS_PRICE = 5.0  # a delisting or bankruptcy filing counts only with distress: a close
DISTRESS_60 = 0.50  # under $5, a COLLAPSE, or this fall over the last 60 bars
CONTINUE_DAYS = 15  # calendar days to a same-CIK security's first bar
AROUND = 15  # days either side of the last bar for an 8-K item 2.01
BANKRUPTCY_BEFORE = 400
DEAL_BEFORE = 450
DELIST_BEFORE = 200
AFTER = 60
MERGER_FORMS = frozenset(
    {
        "DEFM14A", "DEFM14C", "PREM14A", "PREM14C", "S-4", "S-4/A", "F-4", "F-4/A", "425",
        "SC TO-T", "SC TO-T/A", "SC 14D9", "SC 14D9/A", "SC 13E3", "SC 13E3/A",
    }
)  # fmt: skip
DELIST_FORMS = frozenset({"25", "25-NSE", "25/A", "25-NSE/A"})
CLASSES = ("merger", "performance", "continued", "voluntary", "forced_stable", "unclassified")

# Stops reviewed by hand (2026-12-17): the 83 left ``unclassified`` by the first build (50 with
# a delisting filing but no distress, 33 with no evidence), judged from the price path before
# the stop, the filings of the security's CIKs and of name-matched filers in the SEC
# full-index, and the CIKs corrected in ``clean.cik_overrides``. A takeover, a voluntary
# delisting (ADRs, funds, SPAC and trust liquidations, a move to a foreign exchange) or a
# conversion of the line keeps 0; a clear failure (fraud, a forced delisting in distress) gets
# the performance return of its exchange; a forced delisting for missed filings at a stable
# price, trading on OTC, is ``forced_stable`` (0; user, 2026-12-17). 58 merger, 13 voluntary,
# 6 continued, 3 forced_stable, 2 performance, 1 left inconclusive (0). Two of the continued,
# TSAI -> ACIW (2007-07-24) and QSII -> NXGN (2018-09-07), are no longer listed: the identity
# rebuild joins them (``identity.MANUAL_LINKS``), so they are not stops and an override would
# match nothing (81 rows, 4 continued). Review:
# ``docs/alpha_research/data_fixes/delistings_review.csv``. Applied after ``classify`` and
# ``by_name``, matched on (security_id, last_date) through ``identity.resolve_ids``; they win.
# (security_id, ticker, last bar, class, dlret, reason).
DELISTING_OVERRIDES: tuple[tuple[str, str, str, str, float, str], ...] = (
    ("TCR@2004-01-02", "TCR", "2005-04-01", "merger", 0.0, "Cornerstone Realty Income Trust into Colonial Properties (425s, Colonial S-4)"),
    ("USFC@2004-01-02", "USFC", "2005-05-24", "merger", 0.0, "USF Corp bought by Yellow Roadway (8-K 1.01, 15-12G at the stop)"),
    ("CREO@2004-01-02", "CREO", "2005-06-15", "merger", 0.0, "Creo bought by Kodak for cash; price pinned at 16.4-16.5"),
    ("SC@2004-01-02", "SC", "2005-07-19", "merger", 0.0, "Shell Transport unified into Royal Dutch Shell (exchange offer: SC TO-T, 425)"),
    ("TIWI@2004-01-02", "TIWI", "2005-09-27", "voluntary", 0.0, "Telesystem International Wireless sold its operations and liquidated"),
    ("SBTV@2004-01-02", "SBTV", "2005-10-13", "merger", 0.0, "SBS Broadcasting bought by KKR and Permira (Permira SC 13D 2005-07; stable price); review 2026-12-17"),
    ("PKZ@2004-01-02", "PKZ", "2005-10-26", "merger", 0.0, "PetroKazakhstan bought by CNPC for $55 cash; closed 54.93"),
    ("IDBE@2004-01-02", "IDBE", "2005-12-08", "merger", 0.0, "ID Biomedical bought by GlaxoSmithKline for cash; price flat"),
    ("TEU@2004-01-02", "TEU", "2005-12-19", "merger", 0.0, "CP Ships bought by TUI for cash; price flat"),
    ("MERQ@2004-01-02", "MERQE", "2006-01-03", "forced_stable", 0.0, "Mercury Interactive delisted by Nasdaq for late filings (options backdating) at a stable price; traded OTC, bought by HP at a premium in 2006"),
    ("PP@2004-01-02", "PP", "2006-01-05", "merger", 0.0, "Prentiss Properties into Brandywine Realty (425s, Brandywine S-4)"),
    ("WTZ@2004-01-02", "WTZ", "2006-05-03", "merger", 0.0, "Western Silver bought by Glamis Gold"),
    ("ATYT@2004-01-02", "ATYT", "2006-10-24", "merger", 0.0, "ATI Technologies bought by AMD"),
    ("IDR@2004-01-02", "IDR", "2006-10-26", "merger", 0.0, "Intrawest bought by Fortress for cash; price flat"),
    ("GLG@2004-01-02", "GLG", "2006-11-03", "merger", 0.0, "Glamis Gold bought by Goldcorp"),
    ("TRBS@2004-01-02", "TRBS", "2006-11-10", "merger", 0.0, "Texas Regional Bancshares bought by BBVA for cash; price pinned"),
    ("TARO@2004-01-02", "TARO", "2006-12-13", "forced_stable", 0.0, "Taro delisted by Nasdaq for missed filings during a restatement at a stable price; traded OTC (review 2026-12-17)"),
    ("BGO@2004-01-02", "BGO", "2007-02-27", "merger", 0.0, "Bema Gold bought by Kinross"),
    ("PQE@2004-01-02", "PQE", "2007-03-27", "forced_stable", 0.0, "ProQuest delisted by NYSE for missed filings (accounting restatement) at a stable price; traded OTC (review 2026-12-17)"),
    ("AGR.A@2004-01-02", "AGR", "2007-03-30", "merger", 0.0, "Agere Systems merged into LSI"),
    ("PBCT@2004-01-02", "PBCT", "2007-04-13", "continued", 0.0, "People's Bank second-step conversion into People's United Financial (CIK 1378946)"),
    ("HYSL@2004-01-02", "HYSL", "2007-04-19", "merger", 0.0, "Hyperion Solutions bought by Oracle for cash; price pinned at 52"),
    ("NAB@2004-01-02", "NAB", "2007-06-15", "voluntary", 0.0, "National Australia Bank ADR left the NYSE voluntarily (review 2026-12-17)"),
    ("FRC@2004-01-02", "FRC", "2007-09-21", "merger", 0.0, "First Republic Bank bought by Merrill Lynch (review 2026-12-17)"),
    ("ASPV@2005-03-04", "ASPV", "2008-01-03", "merger", 0.0, "Aspreva bought by Galenica for cash; price flat"),
    ("AXCA@2004-01-02", "AXCA", "2008-02-25", "merger", 0.0, "Axcan Pharma bought by TPG for cash; price flat"),
    ("BFAM@2004-01-02", "BFAM", "2008-05-28", "merger", 0.0, "Bright Horizons bought by Bain Capital for cash; price flat"),
    ("UCR@2006-11-30", "UCR", "2008-06-25", "voluntary", 0.0, "MacroShares Oil Up tradeable trust terminated at its underlying value"),
    ("CN@2004-11-16", "CN", "2008-10-06", "merger", 0.0, "China Netcom merged into China Unicom (share exchange)"),
    ("MWA.B@2006-12-15", "MWA.B", "2009-01-28", "continued", 0.0, "Mueller Water class B converted into class A"),
    ("ALDN@2004-01-02", "ALDN", "2009-03-24", "merger", 0.0, "Aladdin Knowledge bought by Vector Capital for cash"),
    ("TDK@2004-01-02", "TDK", "2009-04-24", "voluntary", 0.0, "TDK delisted its ADRs from NYSE at a stable price"),
    ("NCX@2004-01-02", "NCX", "2009-07-06", "merger", 0.0, "NOVA Chemicals bought by IPIC for cash; price pinned"),
    ("CHIC@2004-01-02", "CHIC", "2009-10-13", "merger", 0.0, "Charlotte Russe bought by Advent for cash; price pinned"),
    ("NWSB@2004-01-02", "NWSB", "2009-12-17", "continued", 0.0, "Northwest Bancorp second-step conversion into Northwest Bancshares (S-1, 425)"),
    ("CMG.B@2006-10-13", "CMG.B", "2009-12-21", "continued", 0.0, "Chipotle class B converted into class A"),
    ("ROS@2004-01-02", "ROS", "2009-12-31", "voluntary", 0.0, "Rostelecom delisted its ADRs from NYSE (Form 25) at a stable price"),
    ("DCX@2004-01-02", "DAI", "2010-06-04", "voluntary", 0.0, "Daimler delisted from NYSE (Form 25) at a stable price"),
    ("CAGC@2009-09-21", "CAGC", "2011-03-11", "performance", -0.55, "China Agritech: accounting fraud; auditor resigned, NT 10-K, Nasdaq 3.01 and 25-NSE; down 39% over 60 bars"),
    ("FRG@2005-06-29", "FRG", "2011-04-06", "merger", 0.0, "Fronteer Gold bought by Newmont"),
    ("WATG@2007-08-09", "WATG", "2011-05-06", "performance", -0.55, "Wonder Auto: non-reliance (4.02), NT 10-K, three Nasdaq 3.01 notices before delisting"),
    ("MICC@2004-01-02", "MICC", "2011-05-27", "voluntary", 0.0, "Millicom moved its listing from Nasdaq to Stockholm"),
    ("AMMD@2004-01-02", "AMMD", "2011-06-17", "merger", 0.0, "American Medical Systems bought by Endo; price pinned"),
    ("VSEA@2004-01-02", "VSEA", "2011-11-09", "merger", 0.0, "Varian Semiconductor bought by Applied Materials for cash; price pinned"),
    ("MFN@2004-01-02", "MFN", "2012-03-30", "merger", 0.0, "Minefinders bought by Pan American Silver"),
    ("PVX@2004-01-02", "PVX", "2012-03-30", "merger", 0.0, "Provident Energy bought by Pembina Pipeline"),
    ("ERES@2004-01-02", "ERT", "2012-07-03", "merger", 0.0, "eResearchTechnology bought by Genstar for cash; price pinned at 7.98"),
    ("NXY@2004-01-02", "NXY", "2013-02-25", "merger", 0.0, "Nexen bought by CNOOC for cash; price pinned"),
    ("BKI@2004-01-02", "BKI", "2013-08-23", "merger", 0.0, "Buckeye Technologies bought by Georgia-Pacific for cash; price pinned"),
    ("VLTR@2004-07-29", "VLTR", "2013-10-01", "merger", 0.0, "Volterra bought by Maxim for cash; price pinned"),
    ("AH@2010-05-20", "AH", "2014-03-14", "forced_stable", 0.0, "Accretive Health delisted by NYSE for missed filings at a stable price; traded OTC"),
    ("XRTX@2004-06-24", "XRTX", "2014-03-31", "merger", 0.0, "Xyratex bought by Seagate for cash (review 2026-12-17)"),
    ("VE@2004-01-02", "VE", "2014-12-22", "voluntary", 0.0, "Veolia delisted its ADRs from NYSE (Form 25) at a stable price"),
    ("UBS@2004-01-02", "OUBS", "2015-01-16", "merger", 0.0, "UBS AG shares exchanged into UBS Group AG (exchange offer); remaining OUBS line delisted"),
    ("TLM@2004-01-02", "TLM", "2015-05-07", "merger", 0.0, "Talisman Energy bought by Repsol for cash; price pinned"),
    ("HCC@2004-01-02", "HCC", "2015-10-27", "merger", 0.0, "HCC Insurance bought by Tokio Marine for cash; price pinned at 78"),
    ("KING@2014-03-26", "KING", "2016-02-22", "merger", 0.0, "King Digital bought by Activision Blizzard for $18 cash; closed 18.00"),
    ("LNOP@2004-01-02", "EZCH", "2016-02-22", "merger", 0.0, "EZchip bought by Mellanox for cash; price pinned"),
    ("HGR@2004-01-02", "HGR", "2016-02-26", "forced_stable", 0.0, "Hanger delisted by NYSE for missed filings during a restatement at a stable price; traded OTC, relisted later"),
    ("IOC@2004-09-08", "IOC", "2017-02-22", "merger", 0.0, "InterOil bought by ExxonMobil"),
    ("CAB@2004-06-25", "CAB", "2017-09-25", "merger", 0.0, "Cabela's bought by Bass Pro for cash; price pinned"),
    ("SGBK@2014-05-28", "SGBK", "2017-09-26", "merger", 0.0, "Stonegate Bank bought by Home BancShares (Home S-4, 425)"),
    ("NDRM@2014-11-14", "NDRM", "2017-10-17", "merger", 0.0, "NeuroDerm bought by Mitsubishi Tanabe for cash; price pinned"),
    ("ABER@2004-01-02", "DDC", "2017-11-01", "merger", 0.0, "Dominion Diamond bought by the Washington Companies for cash; price pinned"),
    ("AGU@2004-01-02", "AGU", "2017-12-29", "merger", 0.0, "Agrium merged with PotashCorp into Nutrien"),
    ("SODA@2010-11-03", "SODA", "2018-12-04", "merger", 0.0, "SodaStream bought by PepsiCo for $144 cash; closed 143.68"),
    ("GG@2004-01-02", "GG", "2019-04-17", "merger", 0.0, "Goldcorp bought by Newmont (8-K 2.01 under Newmont)"),
    ("ATTU@2012-07-26", "ATTU", "2019-05-03", "merger", 0.0, "Attunity bought by Qlik for cash; price pinned"),
    ("LXFT@2013-06-26", "LXFT", "2019-06-13", "merger", 0.0, "Luxoft bought by DXC for $59 cash; closed 58.99"),
    ("AYA@2015-06-08", "TSG", "2020-05-04", "merger", 0.0, "The Stars Group merged into Flutter"),
    ("UN@2004-01-02", "UN", "2020-11-27", "merger", 0.0, "Unilever N.V. unified into Unilever PLC (25-NSE, 15-12B)"),
    ("OSB@2016-02-19", "OSB", "2021-01-29", "merger", 0.0, "Norbord bought by West Fraser"),
    ("APHA@2018-11-02", "APHA", "2021-04-30", "merger", 0.0, "Aphria merged with Tilray"),
    ("KL@2017-08-16", "KL", "2022-02-08", "merger", 0.0, "Kirkland Lake Gold merged with Agnico Eagle"),
    ("PVG@2012-01-12", "PVG", "2022-03-08", "merger", 0.0, "Pretium Resources bought by Newcrest"),
    ("PSTH@2020-09-11", "PSTH", "2022-07-25", "voluntary", 0.0, "Pershing Square Tontine (SPAC) liquidated at trust value"),
    ("ATC@2021-02-04", "ATC", "2022-08-16", "merger", 0.0, "Atotech bought by MKS Instruments"),
    ("IPOF@2020-11-30", "IPOF", "2022-10-14", "voluntary", 0.0, "Social Capital Hedosophia VI (SPAC) liquidated at trust value"),
    ("SWIR@2004-01-02", "SWIR", "2023-01-12", "merger", 0.0, "Sierra Wireless bought by Semtech for $31 cash; closed 30.99"),
    ("AUY@2004-01-02", "AUY", "2023-03-31", "merger", 0.0, "Yamana Gold bought by Agnico Eagle and Pan American Silver"),
    ("SJR@2004-01-02", "SJR", "2023-04-03", "merger", 0.0, "Shaw Communications bought by Rogers"),
    ("BLU@2019-09-05", "BLU", "2023-06-28", "merger", 0.0, "BELLUS Health bought by GSK for cash; price pinned"),
)  # fmt: skip


def stops(bars: pl.DataFrame, cal: pl.DataFrame, members: pl.DataFrame) -> pl.DataFrame:
    """Securities whose bars stop before the last calendar session, member on their last bar.

    ``bars``: (security_id, date, ticker, close_clean, tr_index); ``cal``: (date) sessions through the
    end; ``members``: (date, security_id) member sessions. Returns one row per stop with
    last_date, first_missing (the next session), last_close, ret_5 and ret_60 (total return
    over the last 5 and 60 bars, from ``tr_index``, so splits, dividends and unvalued actions
    do not count as falls)."""
    end = cal["date"].max()
    if "tr_index" not in bars.columns:
        bars = bars.with_columns(pl.col("close_clean").alias("tr_index"))
    last = (
        bars.sort("security_id", "date")
        .group_by("security_id", maintain_order=True)
        .agg(
            pl.col("date").last().alias("last_date"),
            pl.col("ticker").last().alias("ticker"),
            pl.col("close_clean").last().alias("last_close"),
            (pl.col("tr_index").last() / pl.col("tr_index").tail(6).first() - 1).alias("ret_5"),
            (pl.col("tr_index").last() / pl.col("tr_index").tail(61).first() - 1).alias("ret_60"),
        )
        .filter(pl.col("last_date") < end)
    )
    nxt = cal.sort("date").select(
        pl.col("date").alias("last_date"), pl.col("date").shift(-1).alias("first_missing")
    )
    return (
        last.join(nxt, on="last_date", how="left")
        .join(
            members.select(pl.col("date").alias("last_date"), "security_id").unique(),
            on=["security_id", "last_date"],
            how="semi",
        )
        .sort("security_id")
    )


def classify(
    st: pl.DataFrame,
    ciks: pl.DataFrame,
    filings: pl.DataFrame,
    master: pl.DataFrame,
    deals: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Add cik, exchange, class, reason, evidence and dlret to ``stops``.

    ``ciks``: (security_id, cik) every CIK a security had around its stop; ``filings``:
    (cik, filed, form, items); ``master``: (security_id, cik, primary_exchange, first_date);
    ``deals``: (security_id, known) merger agreements naming the security as target."""
    st = st.join(
        master.select("security_id", "cik", pl.col("primary_exchange").alias("exchange")),
        on="security_id",
        how="left",
    )
    sec_ciks = (
        pl.concat(
            [
                ciks.select("security_id", "cik"),
                st.select("security_id", "cik").drop_nulls(),
            ]
        )
        .unique()
        .join(st.select("security_id", "last_date"), on="security_id")
    )
    days = (pl.col("filed") - pl.col("last_date")).dt.total_days()
    f = sec_ciks.join(filings, on="cik").with_columns(days.alias("_d"))
    items = pl.col("items").fill_null("")
    is_8k = pl.col("form").is_in(["8-K", "8-K/A"])
    flags = f.with_columns(
        (is_8k & items.str.contains(r"\b1\.03\b") & pl.col("_d").is_between(-BANKRUPTCY_BEFORE, AFTER)).alias("bk"),
        (is_8k & items.str.contains(r"\b2\.01\b") & pl.col("_d").is_between(-AROUND, AROUND)).alias("m201"),
        (pl.col("form").is_in(list(MERGER_FORMS)) & pl.col("_d").is_between(-DEAL_BEFORE, AFTER)).alias("mform"),
        (pl.col("form").is_in(list(DELIST_FORMS)) & pl.col("_d").is_between(-DELIST_BEFORE, AFTER)).alias("f25"),
        (is_8k & items.str.contains(r"\b3\.01\b") & pl.col("_d").is_between(-DELIST_BEFORE, AFTER)).alias("i301"),
    )  # fmt: skip

    def ev(flag: str, label: str) -> pl.Expr:
        txt = pl.lit(label) + " " + pl.col("form") + " " + pl.col("filed").cast(pl.String)
        return txt.filter(pl.col(flag)).sort().first().alias(flag)

    agg = flags.group_by("security_id").agg(
        *[ev(c, lbl) for c, lbl in (("bk", "1.03"), ("m201", "2.01"), ("mform", "deal"),
                                    ("f25", "delist"), ("i301", "3.01"))]
    )  # fmt: skip
    st = st.join(agg, on="security_id", how="left")
    if deals is not None and deals.height:
        d = (
            deals.join(st.select("security_id", "last_date"), on="security_id")
            .filter((pl.col("last_date") - pl.col("known")).dt.total_days().is_between(0, DEAL_BEFORE))
            .group_by("security_id")
            .agg(("merger agreement " + pl.col("known").cast(pl.String)).sort().last().alias("deal"))
        )  # fmt: skip
        st = st.join(d, on="security_id", how="left")
    else:
        st = st.with_columns(pl.lit(None, dtype=pl.String).alias("deal"))
    succ = (
        st.select("security_id", "cik", "last_date")
        .drop_nulls("cik")
        .join(
            master.select(pl.col("security_id").alias("succ"), "cik", "first_date"),
            on="cik",
        )
        .filter(
            (pl.col("succ") != pl.col("security_id"))
            & (pl.col("first_date") > pl.col("last_date"))
            & ((pl.col("first_date") - pl.col("last_date")).dt.total_days() <= CONTINUE_DAYS)
        )
        .group_by("security_id")
        .agg(("successor " + pl.col("succ")).sort().first().alias("cont"))
    )
    st = st.join(succ, on="security_id", how="left")
    merger_ev = pl.coalesce("m201", "mform", "deal")
    delist_ev = pl.coalesce("f25", "i301")
    collapse = (pl.col("ret_5") < -COLLAPSE).fill_null(False)
    bk = pl.col("bk").is_not_null() & distress()
    dl = delist_ev.is_not_null() & distress()
    cls = (
        pl.when(pl.col("cont").is_not_null())
        .then(pl.lit("continued"))
        .when(bk)
        .then(pl.lit("performance"))
        .when(merger_ev.is_not_null())
        .then(pl.lit("merger"))
        .when(dl | collapse)
        .then(pl.lit("performance"))
        .otherwise(pl.lit("unclassified"))
    )
    reason = (
        pl.when(pl.col("cont").is_not_null())
        .then(pl.lit("same CIK trades on"))
        .when(bk)
        .then(pl.lit("bankruptcy"))
        .when(merger_ev.is_not_null())
        .then(pl.lit("merger"))
        .when(dl)
        .then(pl.lit("exchange delisting"))
        .when(collapse)
        .then(pl.lit("collapse"))
        .when(delist_ev.is_not_null() | pl.col("bk").is_not_null())
        .then(pl.lit("delisting filing, no distress"))
        .otherwise(pl.lit("no evidence"))
    )
    evidence = pl.concat_str(
        [pl.col(c) for c in ("cont", "bk", "m201", "mform", "deal", "f25", "i301")]
        + [
            pl.format("ret_5 {}", pl.col("ret_5").round(3)),
            pl.format("ret_60 {}", pl.col("ret_60").round(3)),
            pl.format("close {}", pl.col("last_close").round(2)),
        ],
        separator="; ",
        ignore_nulls=True,
    )
    perf = _perf_return()
    return (
        st.with_columns(cls.alias("class"), reason.alias("reason"), evidence.alias("evidence"))
        .with_columns(
            pl.when(pl.col("class") == "performance").then(perf).otherwise(0.0).alias("dlret")
        )
        .select(
            "security_id",
            "ticker",
            "cik",
            "exchange",
            "last_date",
            "first_missing",
            "last_close",
            "ret_5",
            "ret_60",
            "class",
            "reason",
            "evidence",
            "dlret",
        )  # fmt: skip
        .sort("last_date", "security_id")
    )


def by_name(out: pl.DataFrame, index: pl.DataFrame, names: pl.DataFrame) -> pl.DataFrame:
    """Second pass for ``unclassified`` stops: the CIK we map a security to is sometimes wrong
    for names delisted long ago (Aetna's points at an Aetna of the 1990s), so look in the SEC
    full-index (``index``: cik, company, form, filed; merger and delisting forms only) for
    filers whose company name is similar (``names.names_similar``) to one of the security's
    names (``names``: security_id, name). Merger forms from ``DEAL_BEFORE`` days before to
    ``AFTER`` after make it a merger; otherwise a Form 25 from ``DELIST_BEFORE`` days before
    to ``AFTER`` after makes it a performance delisting (the full-index has no 8-K items)."""
    from veyra.clean.names import name_tokens

    todo = out.filter(pl.col("class") == "unclassified").with_columns(distress().alias("_dis"))
    if todo.height == 0 or index.height == 0:
        return out
    tok = {c: name_tokens(c) for c in index["company"].unique().to_list()}
    sec_names: dict[str, set[frozenset[str]]] = {}
    for s, n in names.drop_nulls().unique().iter_rows():
        t = name_tokens(n)
        if t:
            sec_names.setdefault(s, set()).add(t)
    rows = []
    for s, last, dis in todo.select("security_id", "last_date", "_dis").iter_rows():
        mine = sec_names.get(s)
        if not mine:
            continue
        lo = last.toordinal() - DEAL_BEFORE
        hi = last.toordinal() + AFTER
        win = index.filter(pl.col("filed").is_between(date.fromordinal(lo), date.fromordinal(hi)))
        hits = [
            c
            for c in win["company"].unique().to_list()
            if tok[c] and any(len(tok[c] & t) / len(tok[c] | t) >= 0.5 for t in mine)
        ]
        if not hits:
            continue
        h = win.filter(pl.col("company").is_in(hits)).with_columns(
            (pl.col("filed") - pl.lit(last)).dt.total_days().alias("_d")
        )
        m = h.filter(pl.col("form").is_in(list(MERGER_FORMS))).sort("filed")
        d = h.filter(
            pl.col("form").is_in(list(DELIST_FORMS)) & (pl.col("_d") >= -DELIST_BEFORE)
        ).sort("filed")
        if m.height:
            r = m.row(-1, named=True)
            rows.append(
                (s, "merger", "merger (by name)", f"{r['company']}: {r['form']} {r['filed']}")
            )
        elif d.height and dis:
            r = d.row(0, named=True)
            rows.append((s, "performance", "exchange delisting (by name)",
                         f"{r['company']}: {r['form']} {r['filed']}"))  # fmt: skip
    if not rows:
        return out
    upd = pl.DataFrame(rows, schema=["security_id", "_class", "_reason", "_ev"], orient="row")
    perf = _perf_return()
    return (
        out.join(upd, on="security_id", how="left")
        .with_columns(
            pl.coalesce("_class", "class").alias("class"),
            pl.coalesce("_reason", "reason").alias("reason"),
            pl.when(pl.col("_ev").is_not_null())
            .then(pl.col("_ev") + "; " + pl.col("evidence"))
            .otherwise(pl.col("evidence"))
            .alias("evidence"),
        )
        .with_columns(
            pl.when(pl.col("class") == "performance").then(perf).otherwise(0.0).alias("dlret")
        )
        .drop("_class", "_reason", "_ev")
    )


def overrides_table() -> pl.DataFrame:
    """``DELISTING_OVERRIDES`` as (security_id, last_date, class, dlret, reason)."""
    return pl.DataFrame(
        [(r[0], date.fromisoformat(r[2]), r[3], float(r[4]), r[5]) for r in DELISTING_OVERRIDES],
        schema={
            "security_id": pl.String,
            "last_date": pl.Date,
            "class": pl.String,
            "dlret": pl.Float64,
            "reason": pl.String,
        },
        orient="row",
    )


def apply_overrides(
    out: pl.DataFrame, tmap: pl.DataFrame | None = None
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(``out`` with the reviewed class, dlret and reason of every stop in
    ``DELISTING_OVERRIDES``, the override rows that match no stop). ``tmap``: the ticker map,
    to follow identity re-cuts (``identity.resolve_ids``)."""
    t = overrides_table()
    if tmap is not None:
        t = identity.resolve_ids(t, tmap, on="last_date")
    t = t.rename({"class": "_class", "dlret": "_dlret", "reason": "_reason"})
    keys = ["security_id", "last_date"]
    miss = t.join(out.select(keys), on=keys, how="anti")
    hit = pl.col("_class").is_not_null()
    res = (
        out.join(t, on=keys, how="left")
        .with_columns(
            pl.when(hit).then(pl.col("_class")).otherwise(pl.col("class")).alias("class"),
            pl.when(hit)
            .then("review: " + pl.col("_reason"))
            .otherwise(pl.col("reason"))
            .alias("reason"),
            pl.when(hit).then(pl.col("_dlret")).otherwise(pl.col("dlret")).alias("dlret"),
        )
        .drop("_class", "_dlret", "_reason")
    )
    return res, miss


def distress() -> pl.Expr:
    """The price looks like a failing company: last close under DISTRESS_PRICE, or down more
    than COLLAPSE over the last 5 bars or more than DISTRESS_60 over the last 60."""
    return (
        (pl.col("last_close") < DISTRESS_PRICE)
        | (pl.col("ret_5") < -COLLAPSE)
        | (pl.col("ret_60") < -DISTRESS_60)
    ).fill_null(False)


def _perf_return() -> pl.Expr:
    """PERF_NASDAQ for Nasdaq listings, else PERF_NYSE. Where the master has no exchange (names
    delisted before about 2007), a plain ticker of four or more letters is taken as Nasdaq."""
    nasdaq = (pl.col("exchange") == "XNAS") | (
        pl.col("exchange").is_null() & pl.col("ticker").str.contains(r"^[A-Z]{4,5}$")
    )
    return pl.when(nasdaq).then(PERF_NASDAQ).otherwise(PERF_NYSE)


def check_target(
    end: date,
    path: Path | None = None,
    holdout_open: bool | None = None,
    data_dir: Path | None = None,
    sealed_root: Path | None = None,
) -> Path:
    """The file a table through ``end`` is written to (``PATH``), after the holdout checks: in
    sealed mode ``end`` may not pass ``SEALED_END``; in open mode the file must sit under the
    holdout data root itself, not reached through one of its links, and not under the sealed
    data root (``data/`` of the project, and wherever the root's ``clean/`` link points). The
    arguments default to the settings (tests pass their own)."""
    path = Path(PATH if path is None else path)
    holdout_open = config.HOLDOUT_OPEN if holdout_open is None else holdout_open
    if not holdout_open:
        if end > config.SEALED_END:
            raise PermissionError(
                f"delistings through {end} read the holdout: run with VEYRA_HOLDOUT=open"
            )
        return path
    root = Path(config.DATA_DIR if data_dir is None else data_dir).resolve()
    sealed = {Path(config.PROJECT_ROOT / "data" if sealed_root is None else sealed_root).resolve()}
    linked = (root / "clean").resolve().parent  # the sealed root when clean/ is a link
    if linked != root:
        sealed.add(linked)
    where = path.parent.resolve()
    # Paths are resolved, so a write through one of the root's links lands outside the root
    # and is refused. The holdout root may itself sit inside the sealed root (data/ho_root):
    # what counts is that the resolved file is under the holdout root.
    if not where.is_relative_to(root) or any(
        where.is_relative_to(s) and not root.is_relative_to(s) for s in sealed
    ):
        raise PermissionError(
            f"the holdout delisting table must be written under the holdout data root {root} "
            f"and outside the sealed data root ({', '.join(map(str, sorted(sealed)))}); "
            f"{path} resolves to {where}"
        )
    return path


def build(end: date | None = None, size: int = universe.SIZE) -> dict:
    """Classify the stops of top-``size`` members through ``end`` (default ``END``:
    ``SEALED_END``, or ``HOLDOUT_END`` when the holdout is open) and write ``PATH``."""
    end = END if end is None else end
    path = check_target(end)
    cal = identity.load_calendar().filter(pl.col("date") <= end).select("date")
    members = universe.daily(size).filter(pl.col("date") <= end).select("date", "security_id")
    ids = members["security_id"].unique().implode()
    bars = (
        prices.scan()
        .filter((pl.col("date") <= end) & pl.col("security_id").is_in(ids))
        .select("security_id", "date", "ticker", "close_clean", "tr_index")
        .collect()
    )
    st = stops(bars, cal, members)
    del bars
    ciks = pl.read_parquet(CIKS_PATH, columns=["security_id", "cik", "first", "last"])
    ciks = (
        ciks.join(st.select("security_id", "last_date"), on="security_id")
        .filter(
            (pl.col("first") <= pl.col("last_date") + pl.duration(days=62))
            & (pl.col("last") >= pl.col("last_date") - pl.duration(days=62))
        )
        .select("security_id", "cik")
    )
    master = identity.load_master().select("security_id", "cik", "primary_exchange", "first_date")
    want = pl.concat([ciks["cik"], st.join(master, on="security_id")["cik"].drop_nulls()])
    filings = pl.scan_parquet(FILINGS_PATH).select("accn", "cik", "filed", "form", "items")
    if FILING_CIKS_PATH.exists():  # every CIK listing the accession, not only its owner
        filings = filings.drop("cik").join(pl.scan_parquet(FILING_CIKS_PATH), on="accn")
    filings = (
        filings.filter(pl.col("cik").is_in(want.unique().implode()) & (pl.col("filed") <= end))
        .select("cik", "filed", "form", "items")
        .collect()
    )
    deals = None
    if MERGER_TERMS_PATH.exists():
        deals = (
            pl.read_parquet(
                MERGER_TERMS_PATH,
                columns=["security_id", "known", "is_merger_agreement", "filer_role"],
            )
            .filter(
                pl.col("is_merger_agreement").fill_null(False)
                & (pl.col("filer_role") == "target")
                & (pl.col("known") <= end)
            )
            .select("security_id", "known")
        )
    out = classify(st, ciks, filings, master, deals)
    forms = sorted(MERGER_FORMS | DELIST_FORMS)
    index = (
        pl.scan_parquet(INDEX_DIR / "*Q*.parquet")
        .filter(pl.col("form").is_in(forms) & (pl.col("filed") <= end))
        .select("cik", "company", "form", "filed")
        .collect()
    )
    names = pl.concat(
        [
            master.join(
                identity.load_master().select("security_id", "name"), on="security_id"
            ).select("security_id", "name"),
            identity.load_ticker_map().select("security_id", "name"),
            pl.read_parquet(CIKS_PATH, columns=["security_id", "names"])
            .explode("names")
            .rename({"names": "name"}),
        ]
    ).join(st.select("security_id"), on="security_id")
    out = by_name(out, index, names)
    out, miss = apply_overrides(out, identity.load_ticker_map())
    if miss.height:
        log.warning("delistings: reviewed stops not found: %s", miss.rows())
    path.parent.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(out, path)
    counts = dict(out.group_by("class").len().iter_rows())
    stats = {"path": str(path), "end": end.isoformat(), "stops": out.height}
    stats |= {c: counts.get(c, 0) for c in CLASSES}
    stats |= {
        "reviewed": len(DELISTING_OVERRIDES) - miss.height,
        "reviewed_not_found": miss.height,
    }
    stats |= {
        f"performance_{r}": n
        for r, n in out.filter(pl.col("class") == "performance")
        .group_by("reason")
        .len()
        .iter_rows()
    }
    log.info("delistings: %s", stats)
    return stats


def load(path=None) -> pl.DataFrame | None:
    """The delisting table (``PATH``: the holdout table when the holdout is open), or None
    before it is built. In sealed mode rows after ``SEALED_END`` are dropped, whatever the
    file holds. With the holdout open a missing table is an error: the holdout panel would
    book 0 for every stop."""
    p = Path(PATH if path is None else path)
    if not p.exists():
        if config.HOLDOUT_OPEN and path is None:
            raise FileNotFoundError(
                f"no holdout delisting table at {p}: run `veyra build delistings` with "
                "VEYRA_HOLDOUT=open first"
            )
        return None
    t = pl.read_parquet(p)
    if not config.HOLDOUT_OPEN:
        t = t.filter(
            pl.col("first_missing").is_null() | (pl.col("first_missing") <= config.SEALED_END)
        )
    return t
