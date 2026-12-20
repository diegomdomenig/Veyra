"""Clean daily bars keyed by security, with split/dividend-adjusted total returns.

For each bar (security, date):
- ``close`` and the other OHLCV fields are the raw, unadjusted values.
- ``close_clean`` is ``close`` with bad prints repaired (see ``_repair_bad_closes``) and, from
  2010 where the tick-trade features have a closing-auction print, set to that print when the
  daily close is more than 1% away from it (``close_from_auction``; see ``_auction_closes``).
- ``split_factor`` is the number of new shares per old share taking effect on this bar:
  Massive splits (spinoffs appear there as fractional splits), derived spinoff factors from
  ex-distribution lines, and inferred splits Massive is missing (e.g. GOOG on 2014-04-03).
- ``dividend`` is the USD cash per share going ex on this bar (records Massive has only in
  another currency, e.g. CAD for most Canadian banks, converted at the ex-date FX rate).
- ``ret = (close_clean * split_factor + dividend) / prev_close_clean - 1``: the total return
  from the previous bar of the same security. ``ret_price`` excludes the dividend.
- ``tr_index`` = cumulative product of (1 + ret), starting at 1 on the first bar: its value on
  a bar uses only returns up to that bar. The cleaning itself looks one bar ahead: a bad close
  is recognised by the next close reverting, and an inferred split needs the next bar not to
  undo it, so ``close_clean`` (and ``ret``) on such a bar uses the next session's close.
- ``ret_suspect`` flags moves beyond 5x either way that no corporate action explains: real
  (biotech, meme spikes, collapses) or an unrecorded share exchange (bankruptcy emergence).
  Downstream code should not hold positions across them.
- ``ret_unknown``: the bar exists but its return cannot be valued, so ``ret`` and
  ``ret_price`` are null (NaN in the panel) instead of a fake move: a corporate action whose
  other legs we have no price for (a reverse split with a spinoff or cash, a share exchange),
  an identity break (``identity_break``, see ``identity.IDENTITY_BREAKS``), the first bar of
  a spinoff's parent under its new ticker (``identity.PARENT_LINKS``) unless a spinoff factor
  values it, the first bar of any other segment the linker joined under a new ticker whose
  return is still beyond ``LINK_JUMP`` either way (a renamed spinoff parent or a share
  exchange the linker followed: JDSU -> VIAV 2015, -42.6%), or the first bar after a pause
  of more than ``MAX_GAP_SESSIONS`` sessions (a move over months is not a daily return: a
  halt, a delisting and re-listing, a buyout and re-IPO under one CIK). ``tr_index`` (and the
  panel's ``logp``) stays flat on such a bar: the unknown move counts as zero, so no
  multi-day return built from it holds the fake move.

Split records are checked against the raw prices (audit of 2026-12-16, ``_validate_splits``):
a record dated a few bars away from the price change it describes is moved to that bar (BMI
2016-09-15, a 2:1 split one bar early; HEI 2018-01-02, a 5:4 split 11 bars early); a forward
split on a day the price did not move is dropped (Weight Watchers carrying Willis Towers
Watson's 0.3775 exchange factor is dropped by hand); and any bar with a split factor whose
return is still beyond +-25% is ``ret_unknown``, unless the factor was checked by hand
(``SPLIT_OVERRIDES``, ``MANUAL_FACTORS``). Before the fix, 44 of the 1,070 split days on
top-2000 member sessions in 2004-2023 had a return beyond 10% and 24 beyond 30%, none flagged;
after it, 8 of 1,062 are beyond 10% (each checked as a real move) and none beyond 30%
(``ret_unknown`` instead), and every changed split day is reviewed one by one
(``docs/alpha_research/data_fixes/split_review.csv``).

Raw dollar volume (``dollar_volume = vwap * volume``) needs no adjustment.
Layout: ``data/clean/bars/YYYY/part-N.parquet``; read with ``scan()``.
"""

from __future__ import annotations

import logging
import math
from datetime import date

import polars as pl

from veyra.clean import fx, identity
from veyra.ingest import bulk, grouped_daily
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

BARS_DIR = identity.CLEAN_DIR / "bars"
EVENTS_PATH = identity.CLEAN_DIR / "price_events.parquet"

ASOF_DAYS = 7  # a corporate action dated on a non-trading day applies to the next bar
ASOF_GAP_DAYS = 60  # ... or, if the stock traded just before it and then paused, the next bar
USD_NEAR_DAYS = 15  # a non-USD dividend this close to a USD one is the same payment
MISLABEL_DAYS = 120  # ... and one equal in amount to a USD one this close is a USD payment
SPIKE = math.log(1.75)  # a reverting move this large is a bad print
SPIKE_NET = math.log(1.25)  # ... if it nets out to less than this over two days
VWAP_BAD = math.log(2.0)  # close this far from VWAP, contradicted by the next close
REPAIR_VWAP_OK = math.log(1.5)
INFER_MIN = math.log(1.8)  # smallest move considered for an inferred split
INFER_TOL = math.log(1.015)  # ratio must be within 1.5% of a round split ratio
INFER_REVERT = math.log(1.4)  # ... and the next bar must not undo it
INFER_DV_MAX = 3.0  # ... and dollar volume must look normal (a crash spikes it)
INFER_MIN_PRICE = 0.10  # ... and both prices above a dime (penny warrants move a tick at a time)
DIV_CHECK_YIELD = 0.25  # dividends above 25% of the price must be confirmed by the price ...
DIV_REJECT_WITH = math.log(1.5)  # ... i.e. not turn the day into a >1.5x move
SPLIT_REJECT_WITH = math.log(3.0)  # a split record that creates a >3x move ...
SPLIT_REJECT_WITHOUT = math.log(1.5)  # ... on a day that is normal (<1.5x) without it is wrong
AUCTION_FIX = math.log(1.01)  # daily close this far from the closing-auction print is replaced
AUCTION_FROM_YEAR = 2010  # auction prints are identified on >99% of sessions from 2010
SUSPECT = math.log(5.0)  # unexplained moves beyond 5x either way are flagged ret_suspect
MAX_GAP_SESSIONS = 30  # a bar more sessions than this after the previous one is ret_unknown
# The first bar of a segment the linker joined under a new ticker (not a hand link) whose
# return is beyond this either way is ret_unknown: renamed spinoff parents (JDSU -> VIAV
# 2015, NCR -> VYX 2023) and share exchanges the linker follows, which no record values.
LINK_JUMP = math.log(1.35)
# Hand links (``identity.manual_links``): checked one by one, their bars are not re-judged.
HAND_LINKS = ("manual", "spinoff_parent")
# Split-record checks (``_validate_splits``). A Massive factor that leaves the day's move
# beyond SPLIT_CHECK is looked for on a nearby bar (MOVE_BACK bars before to MOVE_AHEAD after)
# whose raw move it cancels to within MOVE_TOL, that bar's raw move being at least MOVE_MIN;
# failing that, a forward split on a day whose raw move is under FLAT is dropped. Any bar with
# a split factor whose return is still beyond CA_MOVE gets ``ret_unknown``.
SPLIT_CHECK = math.log(1.2)
CA_MOVE = math.log(1.25)
FLAT = math.log(1.15)
MOVE_TOL = math.log(1.03)
MOVE_MIN = math.log(1.1)
MOVE_BACK, MOVE_AHEAD = 3, 15

# Corporate actions that neither Massive nor the derived spinoff factors record, checked by hand
# against our own prices. ``factor`` multiplies the bar's split factor (new shares per old, a
# spinoff as (ex price + value distributed) / ex price). (security_id, bar date, factor, note).
# DowDuPont's bars belong to DOW@2004-01-02 once the identity layer is rebuilt with the long-gap
# rule (2026-12-17): Dow Chemical no longer runs on into Dow Inc's 2019 listing, so it links
# into DowDuPont (one DWDP per Dow share, the price continuous) and on to DuPont (DD).
MANUAL_FACTORS: tuple[tuple[str, str, float, str], ...] = (
    ("DOW@2004-01-02", "2019-04-02", (36.49 + 56.25 / 3) / 36.49,
     "Dow Inc. spinoff, 1 DOW per 3 DWDP (DOW closed 56.25)"),
    ("DOW@2004-01-02", "2019-06-03", 1 + 24.81 / 76.1,
     "Corteva spinoff, 1 CTVA per 3 DWDP (CTVA closed 24.81), on top of the 1:3 reverse split"),
    ("ASCA@2004-01-02", "2016-12-02", 0.334,
     "Envision Healthcare Holdings into AmSurg (Envision Healthcare Corp), 0.334 per share"),
    ("UCO@2004-01-02", "2015-11-04", (12.60 + 0.5 * 15.37) / 12.60,
     "Exterran Corp spinoff, 1 EXTN per 2 EXH (EXTN closed 15.37); EXH became Archrock (AROC)"),
)  # fmt: skip


def manual_factors(tmap: pl.DataFrame | None = None) -> pl.DataFrame:
    """``MANUAL_FACTORS`` as rows of the derived-factor table; with ``tmap``, rows keyed to an
    id from before an identity re-cut move to the current one (``identity.resolve_ids``)."""
    df = pl.DataFrame(
        {
            "security_id": [r[0] for r in MANUAL_FACTORS],
            "bar_date": [date.fromisoformat(r[1]) for r in MANUAL_FACTORS],
            "k_derived": [float(r[2]) for r in MANUAL_FACTORS],
        }
    )
    return df if tmap is None else identity.resolve_ids(df, tmap, on="bar_date")


# The bar's whole split factor, replacing Massive's record and any derived factor, where the
# right one is clear from our own prices (audit of 2026-12-16). 1.0 drops a wrong record.
# Exempt from ``_validate_splits``. (security_id, bar date, factor, note).
SPLIT_OVERRIDES: tuple[tuple[str, str, float, str], ...] = (
    ("ECR@2014-06-20", "2019-03-01", 1 / 15,
     "Eclipse Resources renamed Montage Resources (identity.MANUAL_LINKS), 1-for-15 reverse "
     "split: ECR closed 1.17, MR opened 17.34 and closed 16.02 (1.17 * 15 = 17.55: -1.2% at "
     "the open, -8.7% on the day); Massive files it under ECR"),
    ("JNS@2004-01-02", "2017-05-30", 0.4719,
     "Janus into Janus Henderson, 0.4719 JHG per JNS (30.60 * 0.4719 / 14.17: +1.9%); Massive "
     "has 0.1, Henderson's own 10:1 consolidation"),
    ("WTW@2004-01-02", "2016-01-05", 1.0,
     "Weight Watchers carries Willis Towers Watson's 0.3775 exchange factor; price flat"),
    ("AIG@2004-01-02", "2011-01-20", 1 + 0.533933 * 15.77 / 43.18,
     "0.533933 warrants per share (Massive's ratio, booked as shares) at the AIG.WS close"),
    ("LVNTA@2012-08-10", "2020-09-15", 1 + 0.03 * 99.90 / 6.16,
     "Qurate: 0.03 QRTEP preferred per share (closed 99.90) besides the $1.50 cash; Massive "
     "books the preferred as shares"),
    ("GNCMA@2004-01-02", "2018-03-12", 0.63 + 0.2 * 22.75 / 54.73,
     "General Communication into GCI Liberty: 0.63 GLIBA (closed 54.73) and 0.2 GLIBP "
     "preferred (closed 22.75) per GNCMA share (36.28 on 2018-03-08 -> +7.6%)"),
    ("FMC@2004-01-02", "2008-08-04", 1.0,
     "the JBT spinoff factor belongs to FMC Technologies (FTI), not FMC Corp"),
    ("CGI@2004-01-02", "2006-06-12", 2.0, "2:1 split missing (open 30.48 against 60.81)"),
    ("HANS@2004-01-02", "2006-07-10", 4.0, "4:1 split missing (open 50.26 against 203.80)"),
    ("IVGN@2004-01-02", "2008-05-28", 2.0, "2:1 split missing (open 46.02 against 91.63)"),
)  # fmt: skip

# Bars whose return cannot be valued from our data: a corporate action that is in no record
# (a spinoff, a share exchange, a cash leg) moved the price by more than 2x on a member
# session. ``ret`` is null there instead of a fake move. Split days need no entry: the
# ``CA_MOVE`` rule catches them. Identity breaks are in ``identity.IDENTITY_BREAKS``. Rows
# keyed to a security id from before an identity re-cut follow ``identity.resolve_ids``.
# (security_id, bar date, note).
UNVALUED_ACTIONS: tuple[tuple[str, str, str], ...] = (
    ("NTLI@2004-01-02", "2006-03-06", "NTL into Telewest, renamed NTL; share exchange"),
    ("TYC@2004-01-02", "2007-07-02", "Covidien and TE spinoffs with a 1-for-4 reverse split"),
    ("NCR@2004-01-02", "2007-10-01", "Teradata spinoff"),
    ("SNV@2004-01-02", "2008-01-02", "TSYS spinoff"),
    ("L@2004-01-02", "2008-03-04", "Liberty Capital split into Capital and Entertainment"),
    ("SSP@2004-01-02", "2008-07-01", "Scripps Networks spinoff with a 1-for-3 reverse split"),
    ("DISCA@2005-07-21", "2008-09-18", "Discovery Holding into Discovery Communications"),
    ("CY@2004-01-02", "2008-09-30", "SunPower class B shares distributed"),
    ("WEN@2004-01-02", "2008-09-30", "Wendy's into Triarc, which took the WEN ticker"),
    ("VRX@2004-01-02", "2010-09-28", "Valeant into Biovail, shares plus a special dividend"),
    ("CFFN@2004-01-02", "2010-12-22", "Capitol Federal second-step conversion, share exchange"),
    ("NC@2004-01-02", "2012-10-01", "Hyster-Yale spinoff"),
    ("ABT@2004-01-02", "2013-01-02", "AbbVie spinoff"),
    ("ISBC@2005-10-12", "2014-05-08", "Investors Bancorp second-step conversion"),
    ("LMC.B@2004-01-02", "2014-07-24", "Liberty Media: two Series C shares per share"),
    ("PWN@2004-01-02", "2014-11-13", "Cash America: Enova spinoff"),
    ("HLSS@2012-02-29", "2015-04-28", "liquidating cash distribution"),
    ("NI@2004-01-02", "2015-07-02", "Columbia Pipeline spinoff"),
    ("CSC@2004-01-02", "2015-11-30", "CSRA spinoff and special dividend"),
    ("LMC.B@2004-01-02", "2016-04-18", "Liberty Media recapitalised into tracking stocks"),
    ("LMCK@2014-07-24", "2016-04-18", "Liberty Media recapitalised into tracking stocks"),
    ("IHS@2005-11-11", "2016-07-13", "IHS into Markit (IHS Markit), share exchange"),
    ("BHI@2004-01-02", "2017-07-05", "Baker Hughes into BHGE plus a special dividend"),
    ("WYNw@2006-07-19", "2018-06-01", "Wyndham Hotels spinoff"),
    ("KAR@2009-12-11", "2019-06-28", "IAA spinoff"),
    ("YHOO@2004-01-02", "2019-09-24", "Altaba liquidating distribution"),
    ("MIC@2004-12-16", "2021-10-08", "special dividend after the Atlantic Aviation sale"),
    ("CADE@2017-04-13", "2021-10-29", "Cadence into BancorpSouth, which took name and ticker"),
    # Split days in the 10-25% band, below the CA_MOVE rule, judged by hand.
    ("NRF@2004-10-26", "2015-11-02", "NorthStar Europe spinoff with a 1-for-2 reverse split"),
    ("XRX@2004-01-02", "2017-01-03", "Conduent spinoff; Massive's 1.518 is not the CNDT value"),
    ("OSTK@2004-01-02", "2020-02-21", "Series A-1 preferred dividend, not traded on our tape"),
    ("PTIE@2004-01-02", "2023-12-21", "Cassava warrant dividend, booked by Massive as shares"),
    # Distributions paid in a currency the dividend step skips (2026-12-17).
    ("TIWI@2004-01-02", "2005-09-06", "Telesystem International: CAD 17.01 return of capital"),
    ("TIWI@2004-01-02", "2005-09-19", "Telesystem International: CAD 1.79 return of capital"),
)  # fmt: skip


def _flag_table(rows, flag: str) -> pl.DataFrame:
    return pl.DataFrame(
        {
            "security_id": [r[0] for r in rows],
            "date": [date.fromisoformat(r[1]) for r in rows],
            flag: [True] * len(rows),
        },
        schema={"security_id": pl.String, "date": pl.Date, flag: pl.Boolean},
    )


def split_overrides(tmap: pl.DataFrame | None = None) -> pl.DataFrame:
    """``SPLIT_OVERRIDES`` as (security_id, date, k_override); ``tmap`` as in
    ``manual_factors``."""
    df = pl.DataFrame(
        {
            "security_id": [r[0] for r in SPLIT_OVERRIDES],
            "date": [date.fromisoformat(r[1]) for r in SPLIT_OVERRIDES],
            "k_override": [float(r[2]) for r in SPLIT_OVERRIDES],
        },
        schema={"security_id": pl.String, "date": pl.Date, "k_override": pl.Float64},
    )
    return df if tmap is None else identity.resolve_ids(df, tmap)


def linker_links(tmap: pl.DataFrame) -> pl.DataFrame:
    """(security_id, date) of the first bar of every segment the linker joined to its line
    under another ticker: ``link_reason`` set and not a hand link (``HAND_LINKS``)."""
    order = "seg_order" if "seg_order" in tmap.columns else "start_date"
    return (
        tmap.sort("security_id", order)
        .with_columns(pl.col("ticker").shift(1).over("security_id").alias("_prev_ticker"))
        .filter(
            pl.col("link_reason").is_not_null()
            & ~pl.col("link_reason").is_in(HAND_LINKS)
            & (pl.col("ticker") != pl.col("_prev_ticker")).fill_null(False)
        )
        .select("security_id", pl.col("start_date").alias("date"))
        .unique()
    )


def unvalued_actions(tmap: pl.DataFrame | None = None) -> pl.DataFrame:
    """``UNVALUED_ACTIONS``, ``identity.IDENTITY_BREAKS``, the parent-link and the linker-link
    bars as (security_id, date, _unvalued, _identity_break, _parent_link, _linker_link). With
    ``tmap``, unvalued rows keyed to an id from before an identity re-cut move to the current
    one, breaks the ticker map already re-cuts are dropped (the break bar is then the first
    bar of a new security), the first bar of each segment joined by ``identity.PARENT_LINKS``
    (``link_reason`` "spinoff_parent") is a parent-link bar, and that of each segment the
    linker joined under a new ticker is a linker-link bar (``linker_links``; ``_process``
    leaves it unvalued only beyond ``LINK_JUMP``)."""
    a = _flag_table(UNVALUED_ACTIONS, "_unvalued")
    b = _flag_table(identity.IDENTITY_BREAKS, "_identity_break")
    c = _flag_table((), "_parent_link")
    d = _flag_table((), "_linker_link")
    if tmap is not None:
        a = identity.resolve_ids(a, tmap)
        b = b.join(identity.recut(tmap), on=["security_id", "date"], how="anti")
        if "link_reason" in tmap.columns:
            c = tmap.filter(pl.col("link_reason") == "spinoff_parent").select(
                "security_id",
                pl.col("start_date").alias("date"),
                pl.lit(True).alias("_parent_link"),
            )
            d = linker_links(tmap).with_columns(pl.lit(True).alias("_linker_link"))
    flags = ["_unvalued", "_identity_break", "_parent_link", "_linker_link"]
    out = a.join(b, on=["security_id", "date"], how="full", coalesce=True)
    out = out.join(c, on=["security_id", "date"], how="full", coalesce=True)
    out = out.join(d, on=["security_id", "date"], how="full", coalesce=True)
    return out.with_columns([pl.col(f).fill_null(False) for f in flags])


# Integer ratios only: fractional ratios (3:2, 5:2) are too easily confused with real moves
# (ITCI 2016 fell to 1/2.5 of its price on trial results).
NICE_RATIOS = [
    float(n) for n in (2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50, 100, 200, 1000)
]


# --------------------------------------------------------------------------- inputs


def load_bars() -> pl.DataFrame:
    tmap = identity.load_ticker_map().select("security_id", "ticker", "start_date", "end_date")
    bars = (
        pl.scan_parquet(grouped_daily.DIR / "*" / "*.parquet")
        .select("date", "ticker", "open", "high", "low", "close", "volume", "vwap", "transactions")
        .collect()
        .sort("date")
    )
    bars = bars.join_asof(
        tmap.sort("start_date"),
        left_on="date",
        right_on="start_date",
        by="ticker",
        strategy="backward",
        check_sortedness=False,
    )
    missing = bars.filter(pl.col("security_id").is_null() | (pl.col("date") > pl.col("end_date")))
    if missing.height:
        raise RuntimeError(f"{missing.height} bars not covered by the ticker map; rebuild identity")
    # di: the session number, to measure pauses in trading (``MAX_GAP_SESSIONS``)
    return (
        bars.drop("start_date", "end_date")
        .join(identity.load_calendar(), on="date", how="left")
        .sort("security_id", "date")
    )


OWN_STREAM_DAYS = 100  # an own-ticker record this recent blocks a current-ticker record
IMPORT_MAX_YIELD = 1.0  # a current-ticker cash amount above the close: another company's
# Lines whose current ticker carries another company's history before a share exchange: no
# current-ticker record dated before it (reviewed 2026-12-18; the plausible-amount imports the
# two rules above cannot see)
NO_CURRENT_TICKER_BEFORE: tuple[tuple[str, str, str], ...] = (
    ("VRX@2004-01-02", "2010-09-28", "BHC's 2008-2010 records are Biovail's, before the exchange"),
)


def _resolve_security(
    events: pl.DataFrame,
    tmap: pl.DataFrame,
    current_ticker: bool = True,
    closes: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """(_eid, ticker, event_date[, value]) -> (_eid, security_id, via).

    Usually the ticker's own segment around the date (``via = "ticker"``; the nearest one when
    a reused symbol has two). Massive also files many historical actions under the company's
    *current* ticker (ArcBest's 2004-2013 dividends are under ARCB, though it traded as ABFS):
    those go to the security that later carries the ticker and was trading on the date
    (``via = "current_ticker"``), if exactly one did, unless the record looks imported (a
    reverse merger imports the other party's history: MCHB's 2012 dividends are the old
    Mechanics Bank's, not HomeStreet's, which became MCHB in 2025). Point in time
    (2026-12-18), for cash dividends (``closes`` given): a current-ticker record is dropped only
    if its security has a record of its
    own dated in the ``OWN_STREAM_DAYS`` up to it (a parallel stream of its own then), or if
    ``value`` (a cash amount) is above ``IMPORT_MAX_YIELD`` of the security's last close
    before the date (``closes``: security_id, date, close). The old guard (any own record in
    that ticker period, at any date) also dropped real history on both sides of it: CenturyLink's
    2011-2020 dividends (filed under LUMN, after CTL records to 2010) and Atlantica's 2015 ones
    (under AY, before ABY records from 2016). Splits keep the ticker-period guard: there the
    point-in-time rule would admit about 47 records in 2008-2023, most of them reverse-merger
    imports (DINO's 1-for-50 on HollyFrontier's line in 2020).
    ``current_ticker=False`` skips that fallback (records in another currency: a foreign
    issuer's symbol a US line takes years later, Newpark's OTC NPKI in 2024, is not its
    history)."""
    seg = tmap.select("security_id", "ticker", "start_date", "end_date")

    def near(lo: str, hi: str) -> pl.Expr:
        return (pl.col("event_date") >= pl.col(lo) - pl.duration(days=ASOF_DAYS)) & (
            pl.col("event_date") <= pl.col(hi) + pl.duration(days=ASOF_GAP_DAYS)
        )

    dist = (
        pl.when(pl.col("event_date") < pl.col("start_date"))
        .then((pl.col("start_date") - pl.col("event_date")).dt.total_days())
        .when(pl.col("event_date") > pl.col("end_date"))
        .then((pl.col("event_date") - pl.col("end_date")).dt.total_days())
        .otherwise(0)
    )
    own = (
        events.join(seg, on="ticker")
        .filter(near("start_date", "end_date"))
        .with_columns(dist.alias("_dist"))
        .sort("_eid", "_dist", "start_date")
        .unique("_eid", keep="first", maintain_order=True)
        .select("_eid", "security_id", "start_date", pl.lit("ticker").alias("via"))
    )
    if not current_ticker:
        return own.drop("start_date")
    rest = events.join(own, on="_eid", how="anti")
    holders = seg.select("ticker", "security_id").unique()
    if closes is None:  # splits: the ticker-period guard (a later own record also blocks)
        has_own = own.select("security_id", "start_date").unique()
        later = (
            rest.join(holders, on="ticker")
            .join(seg.drop("ticker"), on="security_id")
            .filter(near("start_date", "end_date"))
            .select("_eid", "security_id", "start_date")
            .unique()
            .filter(pl.len().over("_eid") == 1)
            .join(has_own, on=["security_id", "start_date"], how="anti")
            .with_columns(pl.lit("current_ticker").alias("via"))
        )
        return pl.concat([own, later]).drop("start_date")
    later = (
        rest.join(holders, on="ticker")
        .join(seg.drop("ticker"), on="security_id")
        .filter(near("start_date", "end_date"))
        .select("_eid", "security_id", "event_date", *(["value"] if "value" in rest.columns else []))
        .unique(["_eid", "security_id"])
        .filter(pl.len().over("_eid") == 1)
    )
    # point in time: only own records dated on or before the record (within OWN_STREAM_DAYS)
    own_dates = (
        own.join(events.select("_eid", "event_date"), on="_eid")
        .select("security_id", pl.col("event_date").alias("_own"))
        .unique()
        .sort("security_id", "_own")
    )
    later = later.sort("security_id", "event_date").join_asof(
        own_dates, left_on="event_date", right_on="_own", by="security_id",
        strategy="backward", check_sortedness=False,
    )  # fmt: skip
    stream = (pl.col("event_date") - pl.col("_own")).dt.total_days() <= OWN_STREAM_DAYS
    later = later.filter(~stream.fill_null(False))
    if "value" in later.columns:
        later = later.join_asof(
            closes.sort("security_id", "date").select(
                "security_id", (pl.col("date") + pl.duration(days=1)).alias("_after"), "close"
            ),
            left_on="event_date", right_on="_after", by="security_id",
            strategy="backward", check_sortedness=False,
        )  # fmt: skip
        later = later.filter(~(pl.col("value") > IMPORT_MAX_YIELD * pl.col("close")).fill_null(False))
    if NO_CURRENT_TICKER_BEFORE:
        cut = pl.DataFrame(
            [(sid, date.fromisoformat(d)) for sid, d, _ in NO_CURRENT_TICKER_BEFORE],
            schema={"security_id": pl.String, "_cut": pl.Date},
            orient="row",
        )
        later = later.join(cut, on="security_id", how="left").filter(
            pl.col("_cut").is_null() | (pl.col("event_date") >= pl.col("_cut"))
        )
    later = later.select("_eid", "security_id", pl.lit("current_ticker").alias("via"))
    return pl.concat([own.drop("start_date"), later])


def _asof_to_bars(
    events: pl.DataFrame,
    bars: pl.DataFrame,
    tmap: pl.DataFrame,
    value_cols: list[str],
    current_ticker: bool = True,
) -> tuple[pl.DataFrame, dict]:
    """Move (ticker, event_date, values...) onto a security's bar: its first bar on/after the
    date, within ASOF_DAYS, or within ASOF_GAP_DAYS when it traded in the ASOF_DAYS before the
    event and then paused (FNSR's 2009 reverse split fell in a month without bars). Matching
    goes through the security, so an action dated during a temporary ticker (AGEN's 2011
    reverse split, traded as AGEND) lands on that ticker's bar. ``current_ticker`` as in
    ``_resolve_security``."""
    ev = events.with_row_index("_eid")
    cash = "cash_amount" in ev.columns and "close" in bars.columns
    cols = ["_eid", "ticker", "event_date"]
    sec = _resolve_security(
        ev.select(*cols, pl.col("cash_amount").alias("value")) if cash else ev.select(cols),
        tmap,
        current_ticker,
        closes=bars.select("security_id", "date", "close") if cash else None,
    )
    keys = bars.select("security_id", pl.col("date").alias("bar_date")).sort("bar_date")
    prev = keys.select(
        "security_id",
        pl.col("bar_date").alias("prev_bar"),
        (pl.col("bar_date") + pl.duration(days=1)).alias("_after"),
    )
    out = (
        ev.join(sec, on="_eid")
        .sort("event_date")
        .join_asof(
            keys,
            left_on="event_date",
            right_on="bar_date",
            by="security_id",
            strategy="forward",
            check_sortedness=False,
            tolerance=f"{ASOF_GAP_DAYS}d",
        )
        .join_asof(  # the security's last bar strictly before the event date
            prev.sort("_after"),
            left_on="event_date",
            right_on="_after",
            by="security_id",
            strategy="backward",
            check_sortedness=False,
        )
    )
    near = (pl.col("bar_date") - pl.col("event_date")).dt.total_days() <= ASOF_DAYS
    paused = (pl.col("event_date") - pl.col("prev_bar")).dt.total_days() <= ASOF_DAYS
    out = out.filter((near | paused).fill_null(False) & pl.col("bar_date").is_not_null())
    stats = {
        "unmatched": ev.height - out.height,
        "via_current_ticker": out.filter(pl.col("via") == "current_ticker").height,
    }
    return out.select("security_id", "ticker", "event_date", "bar_date", *value_cols), stats


def load_split_events(bars: pl.DataFrame, tmap: pl.DataFrame) -> tuple[pl.DataFrame, dict]:
    """Per (security, bar_date): candidate split factors from Massive. Duplicates (also the
    same split filed under an old and a new ticker) are dropped; conflicting records on one
    day are resolved later against the observed price ratio."""
    s = (
        pl.read_parquet(
            bulk.path_for("splits"), columns=["ticker", "execution_date", "split_from", "split_to"]
        )
        .with_columns(
            pl.col("execution_date").str.to_date(strict=False).alias("event_date"),
            (pl.col("split_to") / pl.col("split_from")).alias("k"),
        )
        .filter(pl.col("k").is_finite() & (pl.col("k") > 0) & (pl.col("k") != 1))
        .select("ticker", "event_date", "k")
    )
    s, st = _asof_to_bars(s, bars, tmap, ["k"])
    s = s.unique(["security_id", "event_date", "k"])
    # Sorted, so the choice among unverifiable records (a first bar) is the same every run.
    cands = s.group_by("security_id", "bar_date").agg(pl.col("k").sort())
    return cands, {
        "split_records_unmatched": st["unmatched"],
        "split_records_via_current_ticker": st["via_current_ticker"],
    }


def load_dividend_events(
    bars: pl.DataFrame, tmap: pl.DataFrame, rates: pl.DataFrame | None = None
) -> tuple[pl.DataFrame, dict]:
    """Per (security, bar_date): the USD cash dividend going ex. Records in another currency
    are converted (``_dividends_to_usd``); ``rates`` defaults to ``fx.usd_rates()``."""
    d = pl.read_parquet(
        bulk.path_for("dividends"),
        columns=["ticker", "ex_dividend_date", "cash_amount", "currency", "distribution_type"],
    ).with_columns(pl.col("ex_dividend_date").str.to_date(strict=False).alias("event_date"))
    d = d.select("ticker", "event_date", "cash_amount", "currency", "distribution_type")
    cols = ["cash_amount", "currency", "distribution_type"]
    # USD and other records are matched to bars separately: a foreign record under a ticker
    # (a TSX symbol can be a US ticker: Russel Metals' RUS) must not count as that ticker
    # period's own record and keep out the USD records Massive files under the company's
    # current ticker (Russ Berrie's 2004 dividends, under KID).
    # A foreign record never goes to a line through the ticker it carries today (Newpark
    # Resources took the OTC symbol NPKI in 2024; Massive's JPY 7.5 records under NPKI are
    # another issuer's, which gave NR a 0.091 dividend in 2011).
    usd, su = _asof_to_bars(d.filter(pl.col("currency") == "USD"), bars, tmap, cols)
    other, so = _asof_to_bars(
        d.filter(pl.col("currency").ne_missing("USD")), bars, tmap, cols, current_ticker=False
    )
    d, dup_stats = _dedupe_dividends(pl.concat([usd, other]))
    adrs = (
        tmap.filter(pl.col("type_any") == "ADRC")["security_id"].unique()
        if "type_any" in tmap.columns
        else None
    )
    d, fx_stats = _dividends_to_usd(d, fx.usd_rates() if rates is None else rates, adrs)
    d = (
        # Different payments on one day are summed.
        d.group_by("security_id", "bar_date").agg(
            pl.col("cash_amount").sort().sum().alias("dividend")
        )  # sorted: exact same sum
    )
    return d, {
        **fx_stats,
        "dividend_records_unmatched": su["unmatched"] + so["unmatched"],
        "dividend_records_via_current_ticker": su["via_current_ticker"] + so["via_current_ticker"],
        **dup_stats,
    }


REGULAR, SPECIAL = "recurring", "special"


def _dedupe_dividends(d: pl.DataFrame) -> tuple[pl.DataFrame, dict]:
    """Dividend records (security_id, event_date, cash_amount, currency, distribution_type,
    ...) with copies of one payment dropped. Records of one security, ex-date, amount and
    currency are one payment (also when filed under an old and a new ticker), except a
    regular dividend and an equal special one: Massive files some payments twice under two
    types (352 such groups in 2008-2023, 2026-12-18 review), but companies also pay a special
    or variable dividend equal to the regular one (Freeport's 0.075 base and 0.075 variable
    each quarter of 2022-2023, Permian Resources 2023, Barrick's performance dividend 2022).
    So per group:

    - one record per type; an ``irregular``, ``unknown`` or untyped record is dropped where a
      ``recurring`` or ``special`` one exists (a preferred's 0.5 filed as both; HTpB 2013);
    - a ``recurring`` record and an equal ``special`` one are two payments when the
      recurring amount is that of the security's previous or next recurring dividend (a
      regular dividend), and one otherwise (Macerich's 2.00 special of 2015-11-09, also filed
      as recurring against a 0.65 regular dividend)."""
    keys = ["security_id", "event_date", "cash_amount", "currency"]
    typ = pl.col("distribution_type")
    named = typ.is_in([REGULAR, SPECIAL]).fill_null(False)
    d = (
        d.with_row_index("_i")
        .with_columns(pl.when(named).then(typ).otherwise(pl.lit("other")).alias("_t"))
        .sort([*keys, "_t", "_i"])
    )
    one = d.unique([*keys, "_t"], keep="first", maintain_order=True)
    one = one.filter((pl.col("_t") != "other") | ~named.any().over(keys))
    # recurring + special at one amount: a regular dividend and an equal special one?
    pair = one.filter(pl.col("_t").n_unique().over(keys) == 2)
    reg = (
        one.filter(pl.col("_t") == REGULAR)
        .select("security_id", "currency", pl.col("event_date").alias("_d"),
                pl.col("cash_amount").alias("_amt"))
        .unique()
        .sort("_d")
    )  # fmt: skip
    q = pair.filter(pl.col("_t") == REGULAR).select(keys).sort("event_date")
    asof = {"left_on": "event_date", "right_on": "_d", "by": ["security_id", "currency"],
            "check_sortedness": False, "allow_exact_matches": False}  # fmt: skip
    prev = q.join_asof(reg, strategy="backward", **asof).rename({"_amt": "_prev"}).drop("_d")
    nxt = q.join_asof(reg, strategy="forward", **asof).select(*keys, pl.col("_amt").alias("_next"))
    regular = (
        prev.join(nxt, on=keys, nulls_equal=True)
        .filter(
            ((pl.col("_prev") - pl.col("cash_amount")).abs() < 1e-9).fill_null(False)
            | ((pl.col("_next") - pl.col("cash_amount")).abs() < 1e-9).fill_null(False)
        )
        .select(keys)
        .with_columns(pl.lit(True).alias("_both"))
    )
    # of a group that is one payment keep one record: the first type ("other", "recurring")
    out = (
        one.join(regular, on=keys, how="left", nulls_equal=True)
        .with_columns(pl.col("_both").fill_null(False))
        .sort([*keys, "_t"])
        .filter(pl.col("_both") | (pl.int_range(pl.len()).over(keys) == 0))
    )
    stats = {
        "dividend_records_duplicate": d.height - out.height,
        "dividend_regular_plus_equal_special": regular.height,
    }
    return out.sort("_i").drop("_i", "_t", "_both"), stats


def _dividends_to_usd(
    d: pl.DataFrame, rates: pl.DataFrame, adrs: pl.Series | None = None
) -> tuple[pl.DataFrame, dict]:
    """Dividend records (security_id, event_date, bar_date, cash_amount, currency) -> the
    same with ``cash_amount`` in USD.

    Massive has most Canadian large caps' dividends only in CAD (RY and TD have no USD record
    in 2005-2008 or 2016-2023), and some European and Swiss ordinary shares' only in EUR or
    CHF. A record in another currency is, in order:

    - dropped when the security has a USD record within USD_NEAR_DAYS: the same payment (CNQ
      has both on the same ex-date in 2014-2024, Massive's USD amount being the CAD one at
      that day's rate; PT, TRLY and EDP have the USD record 1-11 days from the EUR one);
    - taken as USD when its amount equals that of a USD record of the security within
      MISLABEL_DAYS: a US payer's regular dividend labelled CAD (ALB 2004-03-15, SVBI
      2008-03-27, ATLO 2012-10-31 between USD records of the same amount);
    - dropped on an ADR (``adrs``): the amount is per ordinary share and the ratio unknown;
    - otherwise converted at the ex-date rate (``fx.to_usd``); left out (and counted) in a
      currency without a rate (ILS, PEN, LBP) or without a currency."""
    usd = d.filter(pl.col("currency") == "USD")
    other = d.filter(pl.col("currency").ne_missing("USD")).with_row_index("_r")
    pairs = (
        other.select("_r", "security_id", "event_date", "cash_amount")
        .join(
            usd.select(
                "security_id",
                pl.col("event_date").alias("_usd_date"),
                pl.col("cash_amount").alias("_usd_amount"),
            ),
            on="security_id",
        )
        .with_columns(
            (pl.col("event_date") - pl.col("_usd_date")).dt.total_days().abs().alias("gap")
        )
    )
    same = pairs.filter(pl.col("gap") <= USD_NEAR_DAYS).select("_r").unique()
    mislabel = (
        pairs.filter(
            (pl.col("gap") <= MISLABEL_DAYS)
            & ((pl.col("cash_amount") - pl.col("_usd_amount")).abs() < 1e-9)
        )
        .select("_r")
        .unique()
        .join(same, on="_r", how="anti")
    )
    rest = other.join(same, on="_r", how="anti").join(mislabel, on="_r", how="anti")
    adr = rest.filter(pl.col("security_id").is_in(adrs.implode())) if adrs is not None else None
    if adr is not None:
        rest = rest.join(adr.select("_r"), on="_r", how="anti")
    conv = fx.to_usd(rest, rates)
    no_rate = conv.filter(pl.col("amount_usd").is_null())
    converted = conv.filter(pl.col("amount_usd").is_not_null())
    if no_rate.height:
        by = no_rate.group_by("currency").len().sort("len", descending=True).rows()
        log.warning("prices: %d dividend records with no USD rate left out: %s", no_rate.height, by)
    log.info(
        "prices: dividends converted to USD by currency: %s",
        converted.group_by("currency").len().sort("len", descending=True).rows(),
    )
    out = pl.concat(
        [
            usd.select("security_id", "bar_date", "cash_amount"),
            other.join(mislabel, on="_r").select("security_id", "bar_date", "cash_amount"),
            converted.select("security_id", "bar_date", pl.col("amount_usd").alias("cash_amount")),
        ]
    )
    return out, {
        "dividends_foreign_records": other.height,
        "dividends_foreign_dropped_usd_record": same.height,
        "dividends_foreign_taken_as_usd": mislabel.height,
        "dividends_foreign_dropped_adr": 0 if adr is None else adr.height,
        "dividends_foreign_converted": converted.height,
        "dividends_foreign_no_rate": no_rate.height,
    }


# --------------------------------------------------------------------------- per-security logic


def _pick_split(ratio: float | None, cands: list[float] | None) -> float:
    """Among conflicting split records for one day, pick what best explains the price move."""
    if not cands:
        return 1.0
    if len(cands) == 1 or ratio is None or not ratio > 0:
        return cands[0]
    options = set(cands) | {math.prod(cands)}
    return min(options, key=lambda k: abs(math.log(ratio * k)))


def _nearest_nice(x: float) -> float | None:
    """x is old/new price; return the round split ratio within tolerance, else None."""
    for n in NICE_RATIOS:
        for k in (n, 1.0 / n):
            if abs(math.log(x / k)) < INFER_TOL:
                return k
    return None


N_PARTITIONS = 8  # securities are independent; process them in chunks to bound memory


def build() -> dict[str, int]:
    log.info("prices: loading bars")
    bars = load_bars()
    tmap = identity.load_ticker_map()
    split_cands, s_stats = load_split_events(bars, tmap)
    divs, d_stats = load_dividend_events(bars, tmap)
    auctions = _auction_closes()
    derived = pl.read_parquet(identity.ADJUSTMENTS_PATH).select(
        "security_id",
        pl.col("date").alias("bar_date"),
        pl.col("factor").alias("k_derived"),
        pl.lit(1.0).alias("k_manual"),
    )
    manual = manual_factors(tmap).with_columns(pl.col("k_derived").alias("k_manual"))
    derived = (
        pl.concat([derived, manual], how="vertical_relaxed")
        .group_by("security_id", "bar_date")
        .agg(pl.col("k_derived").product(), pl.col("k_manual").product())
    )

    parts = bars.with_columns(
        (pl.col("security_id").hash(seed=0) % N_PARTITIONS).alias("_p")
    ).partition_by("_p", include_key=False)
    del bars

    BARS_DIR.mkdir(parents=True, exist_ok=True)
    for old in BARS_DIR.glob("*/*.parquet"):
        old.unlink()
    stats: dict[str, int] = {**s_stats, **d_stats}
    event_logs = []
    overrides, unvalued = split_overrides(tmap), unvalued_actions(tmap)
    while parts:
        i = N_PARTITIONS - len(parts)
        part = parts.pop()
        log.info("prices: partition %d/%d (%d bars)", i + 1, N_PARTITIONS, part.height)
        df = _process(part, split_cands, divs, derived, auctions, overrides, unvalued)
        _write(df, part_no=i)
        event_logs.append(_event_log(df))
        for k, v in _stats(df).items():
            stats[k] = stats.get(k, 0) + v
        del df, part
    write_parquet_atomic(pl.concat(event_logs).sort("date"), EVENTS_PATH)
    ev = pl.read_parquet(EVENTS_PATH, columns=["security_id", "date"])
    stats["identity_breaks_recut"] = identity.recut(tmap).height
    for name, keys in (
        ("split_overrides", overrides.select("security_id", "date")),
        ("manual_factors", manual.select("security_id", pl.col("bar_date").alias("date"))),
        ("unvalued_actions", unvalued.filter("_unvalued").select("security_id", "date")),
        ("identity_breaks", unvalued.filter("_identity_break").select("security_id", "date")),
    ):
        miss = keys.join(ev, on=["security_id", "date"], how="anti")
        stats[f"{name}_without_bar"] = miss.height
        if miss.height:
            log.warning("prices: %s without a bar: %s", name, miss.rows())
    log.info("prices: %s", stats)
    return stats


def _stats(df: pl.DataFrame) -> dict[str, int]:
    return {
        "bars": df.height,
        "securities": df["security_id"].n_unique(),
        "massive_split_days": df.filter(pl.col("k_api") != 1).height,
        "massive_splits_rejected": df.filter(pl.col("split_rejected")).height,
        "massive_splits_moved": df.filter(pl.col("split_moved")).height,
        "split_overrides": df.filter(pl.col("split_override")).height,
        "ret_unknown": df.filter(pl.col("ret_unknown")).height,
        "identity_breaks": df.filter(pl.col("identity_break")).height,
        "gap_unvalued": df.filter(pl.col("gap_unvalued")).height,
        "parent_links": df.filter(pl.col("parent_link")).height,
        "parent_links_unvalued": df.filter(pl.col("parent_link") & pl.col("ret_unknown")).height,
        "linker_links": df.filter(pl.col("linker_link")).height,
        "linker_links_unvalued": df.filter(pl.col("linker_unvalued")).height,
        "ret_suspect": df.filter(pl.col("ret_suspect")).height,
        "derived_spinoff_days": df.filter(pl.col("k_derived") != 1).height,
        "inferred_splits": df.filter(pl.col("split_inferred")).height,
        "bad_closes_repaired": df.filter(pl.col("bad_close")).height,
        "closes_from_auction": df.filter(pl.col("close_from_auction")).height,
        "auction_prints_other_ticker": df.filter(pl.col("auction_other_ticker")).height,
        "dividend_days": df.filter(pl.col("dividend") > 0).height,
        "dividends_dropped": df.filter(pl.col("dividend_dropped")).height,
    }


def _process(
    bars: pl.DataFrame,
    split_cands: pl.DataFrame,
    divs: pl.DataFrame,
    derived: pl.DataFrame,
    auctions: pl.DataFrame | None = None,
    overrides: pl.DataFrame | None = None,
    unvalued: pl.DataFrame | None = None,
) -> pl.DataFrame:
    if overrides is None:
        overrides = split_overrides().clear()
    if unvalued is None:
        unvalued = unvalued_actions().clear()
    df = (
        bars.join(
            split_cands.rename({"bar_date": "date", "k": "k_cands"}),
            on=["security_id", "date"],
            how="left",
        )
        .join(divs.rename({"bar_date": "date"}), on=["security_id", "date"], how="left")
        .join(
            (
                derived if "k_manual" in derived.columns else derived.with_columns(k_manual=1.0)
            ).rename({"bar_date": "date"}),
            on=["security_id", "date"],
            how="left",
        )
        .sort("security_id", "date")
        .with_columns(
            pl.col("dividend").fill_null(0.0),
            pl.col("k_derived").fill_null(1.0),
            pl.col("k_manual").fill_null(1.0),
            pl.col("close").shift(1).over("security_id").alias("prev_close"),
        )
    )

    # 1) Massive splits. Conflicting records on one day (rare) are resolved against the
    #    observed price ratio, in Python, on those rows only.
    df = df.with_columns(
        pl.when(pl.col("k_cands").is_null())
        .then(1.0)
        .otherwise(pl.col("k_cands").list.first())
        .alias("k_api")
    )
    conflicts = df.filter(pl.col("k_cands").list.len() > 1).select(
        "security_id", "date", "close", "prev_close", "k_cands"
    )
    if conflicts.height:
        fixed = pl.DataFrame(
            {
                "security_id": conflicts["security_id"],
                "date": conflicts["date"],
                "k_fix": [
                    _pick_split(c / p if c and p else None, ks)
                    for c, p, ks in conflicts.select("close", "prev_close", "k_cands").iter_rows()
                ],
            }
        )
        df = (
            df.join(fixed, on=["security_id", "date"], how="left")
            .with_columns(pl.coalesce("k_fix", "k_api").alias("k_api"))
            .drop("k_fix")
        )
    # Reject split records the prices contradict: applying the factor would turn a normal day
    # into a huge move (e.g. TOT scrip dividends recorded as 1 -> 91.6 instead of 91.6 -> 92.6,
    # or a record dated weeks before the price actually changes).
    r_raw = (pl.col("close") / pl.col("prev_close")).log()
    reject = (
        (pl.col("k_api") != 1)
        & ((r_raw + pl.col("k_api").log()).abs() > SPLIT_REJECT_WITH)
        & (r_raw.abs() < SPLIT_REJECT_WITHOUT)
    ).fill_null(False)
    df = (
        df.sort("security_id", "date")
        .with_columns(reject.alias("split_rejected"))
        .with_columns(
            pl.when(pl.col("split_rejected")).then(1.0).otherwise(pl.col("k_api")).alias("k_api")
        )
        .drop("k_cands")
    )
    # Hand-checked factors replace the bar's whole factor and skip the checks below.
    df = (
        df.join(overrides, on=["security_id", "date"], how="left")
        .with_columns(pl.col("k_override").is_not_null().alias("split_override"))
        .with_columns(
            pl.coalesce("k_override", "k_api").alias("k_api"),
            pl.when(pl.col("split_override"))
            .then(1.0)
            .otherwise(pl.col("k_derived"))
            .alias("k_derived"),
        )
        .drop("k_override")
        .sort("security_id", "date")
    )
    df = _validate_splits(df)
    df = df.with_columns((pl.col("k_api") * pl.col("k_derived")).alias("k"))

    # 2) Bad closes, judged on split-adjusted moves around each bar.
    df = _repair_bad_closes(df)
    df = _fix_from_auction(df, auctions)

    # 3) Inferred splits on the repaired series.
    df = _infer_splits(df)

    # 4) Dividends: reject large amounts the price contradicts. A real special dividend shows
    #    up as an ex-date price drop of about the same size; a unit error does not.
    prev_clean = pl.col("close_clean").shift(1).over("security_id")
    df = df.with_columns(prev_clean.alias("prev_clean"))
    r_with = (
        (pl.col("close_clean") * pl.col("split_factor") + pl.col("dividend")) / pl.col("prev_clean")
    ).log()
    r_without = (pl.col("close_clean") * pl.col("split_factor") / pl.col("prev_clean")).log()
    div_bad = (
        (pl.col("dividend") > DIV_CHECK_YIELD * pl.col("prev_clean"))
        & (r_with.abs() > DIV_REJECT_WITH)
        & (r_without.abs() < r_with.abs())
    ).fill_null(False)
    df = df.with_columns(div_bad.alias("dividend_dropped")).with_columns(
        pl.when(pl.col("dividend_dropped"))
        .then(0.0)
        .otherwise(pl.col("dividend"))
        .alias("dividend")
    )

    # 5) Returns. A bar whose return cannot be valued gets none (``ret_unknown``): a split day
    #    still moving beyond CA_MOVE after the checks (a reverse split with an unrecorded
    #    spinoff or cash leg), unless its factor was checked by hand, the listed actions and
    #    identity breaks, a parent-link bar no spinoff factor values (the derived factors from
    #    ex-distribution lines are confirmed on the price drop), and the first bar after a
    #    pause of more than MAX_GAP_SESSIONS sessions.
    ret = (pl.col("close_clean") * pl.col("split_factor") + pl.col("dividend")) / pl.col(
        "prev_clean"
    ) - 1
    hand_checked = pl.col("split_override") | (pl.col("k_manual") != 1)
    ca_unknown = (
        (pl.col("split_factor") != 1) & ~hand_checked & ((1 + ret).log().abs() > CA_MOVE)
    ).fill_null(False)
    parent_unknown = (
        pl.col("_parent_link").fill_null(False)
        & (pl.col("k_derived") == 1)
        & ~pl.col("split_override")
    )
    linker_unknown = (
        pl.col("_linker_link").fill_null(False)
        & ~hand_checked
        & ((1 + ret).log().abs() > LINK_JUMP).fill_null(False)
    )
    if "di" in df.columns:
        gap = pl.col("di").cast(pl.Int64) - pl.col("di").cast(pl.Int64).shift(1).over("security_id")
        long_gap = (gap > MAX_GAP_SESSIONS).fill_null(False)
    else:  # synthetic bars without session numbers
        long_gap = pl.lit(False)
    for c in ("_parent_link", "_linker_link"):
        if c not in unvalued.columns:
            unvalued = unvalued.with_columns(pl.lit(False).alias(c))
    df = (
        df.join(unvalued, on=["security_id", "date"], how="left")
        .sort("security_id", "date")
        .with_columns(
            pl.col("_identity_break").fill_null(False).alias("identity_break"),
            pl.col("_parent_link").fill_null(False).alias("parent_link"),
            pl.col("_linker_link").fill_null(False).alias("linker_link"),
            linker_unknown.alias("linker_unvalued"),
            long_gap.alias("gap_unvalued"),
            (
                ca_unknown | pl.col("_unvalued").fill_null(False) | parent_unknown | linker_unknown
            ).alias("_unk"),
        )
        .with_columns(
            (pl.col("_unk") | pl.col("identity_break") | pl.col("gap_unvalued")).alias(
                "ret_unknown"
            )
        )
        .drop("_unvalued", "_identity_break", "_parent_link", "_linker_link", "_unk")
    )
    df = df.with_columns(
        pl.when(~pl.col("ret_unknown")).then(ret).alias("ret"),
        pl.when(~pl.col("ret_unknown"))
        .then(pl.col("close_clean") * pl.col("split_factor") / pl.col("prev_clean") - 1)
        .alias("ret_price"),
        (pl.col("date") - pl.col("date").shift(1).over("security_id"))
        .dt.total_days()
        .alias("gap_cal_days"),
        (pl.coalesce("vwap", "close_clean") * pl.col("volume")).alias("dollar_volume"),
    ).with_columns(
        # Moves this large with no corporate action to explain them are either real (biotech,
        # meme spikes, collapses) or unrecorded share exchanges (bankruptcy emergence: WLL
        # 2020, WOLF 2025). The data cannot tell which; downstream code decides.
        ((1 + pl.col("ret")).log().abs() > SUSPECT).fill_null(False).alias("ret_suspect"),
        (1 + pl.col("ret").fill_null(0.0)).cum_prod().over("security_id").alias("tr_index"),
        pl.col("split_factor").cum_prod().over("security_id").alias("split_cum"),
    )
    return df


def _validate_splits(df: pl.DataFrame) -> pl.DataFrame:
    """Check Massive split factors (``k_api``) against the raw closes. ``df`` is sorted by
    security and date. For a factor that leaves the day's move beyond SPLIT_CHECK:

    1. Misdated record: a bar from MOVE_BACK before to MOVE_AHEAD after, of the same security
       and with no factor of its own, whose raw move is at least MOVE_MIN and which the factor
       cancels to within MOVE_TOL takes the factor (the nearest such bar; ``split_moved``).
       BMI 2016-09-15 (2:1 one bar early, +102% then -50%), HEI 2018-01-02 (5:4, 11 bars early).
    2. Otherwise a forward split (factor > 1) on a day whose raw move is under FLAT is dropped
       (``split_rejected``): new shares always move the price.
    3. Otherwise the factor stays and the return is left to the CA_MOVE rule in ``_process``
       (``ret_unknown``): a reverse split with a spinoff or cash leg that no record values.

    Rows with ``split_override`` are left alone."""
    n = df.height
    if n == 0:
        return df.with_columns(pl.lit(False).alias("split_moved"))
    sec = df["security_id"].to_numpy()
    close = df["close"].cast(pl.Float64).to_numpy()
    prev = df["prev_close"].cast(pl.Float64).to_numpy()
    k = df["k_api"].to_numpy().copy()
    kd = df["k_derived"].to_numpy()
    override = df["split_override"].to_numpy()
    rejected = df["split_rejected"].to_numpy().copy()
    moved = [False] * n
    with_k = df.select(pl.arg_where((pl.col("k_api") != 1) & ~pl.col("split_override"))).to_series()

    def lr(i: int, f: float = 1.0) -> float:
        c, p = close[i], prev[i]
        return math.log(c * f / p) if c and p and c > 0 and p > 0 else math.nan

    for i in with_k.to_list():
        f = k[i]
        if not abs(lr(i, f)) > SPLIT_CHECK:  # explained (or no previous close)
            continue
        best = None
        for j in range(max(0, i - MOVE_BACK), min(n, i + MOVE_AHEAD + 1)):
            if j == i or sec[j] != sec[i] or k[j] != 1 or kd[j] != 1 or override[j]:
                continue
            fits = abs(lr(j)) >= MOVE_MIN and abs(lr(j, f)) < MOVE_TOL
            if fits and (best is None or abs(j - i) < abs(best - i)):
                best = j
        if best is not None:
            k[best], k[i] = f, 1.0
            moved[best], rejected[i] = True, True
        elif f > 1 and abs(lr(i)) < FLAT:
            k[i], rejected[i] = 1.0, True
    return df.with_columns(
        pl.Series("k_api", k),
        pl.Series("split_rejected", rejected),
        pl.Series("split_moved", moved),
    )


def _repair_bad_closes(df: pl.DataFrame) -> pl.DataFrame:
    k_next = pl.col("k").shift(-1).over("security_id")
    close_next = pl.col("close").shift(-1).over("security_id")
    a = (pl.col("close") * pl.col("k") / pl.col("prev_close")).log()  # move into this bar
    b = (close_next * k_next / pl.col("close")).log()  # move out of it
    vw_in = (pl.col("vwap") * pl.col("k") / pl.col("prev_close")).log()
    # A reverting spike is a bad print unless the day's VWAP went there too: one stray trade
    # does not move VWAP, a real crash-and-rebound does (UPL 2016-02-19).
    vwap_follows = (pl.col("close") / pl.col("vwap")).log().abs() < vw_in.abs() / 2
    spike = (
        (a.abs() > SPIKE)
        & (b.abs() > SPIKE)
        & (a.sign() != b.sign())
        & ((a + b).abs() < SPIKE_NET)
        & ~vwap_follows.fill_null(False)
    )
    # Close far from VWAP, and the next close sides with VWAP, not with the close.
    # Massive's daily VWAP includes extended hours, so after-hours news can drag VWAP far from
    # a correct 4pm close (ITCI 2016-09-28). Only distrust the close when it is the outlier
    # relative to the previous close, not the VWAP (WB 2008-09-29 printed $0.01).
    vwap_bad = (
        pl.col("vwap").is_not_null()
        & ((pl.col("close") / pl.col("vwap")).log().abs() > VWAP_BAD)
        & (a.abs() > vw_in.abs())
        & (
            pl.when(close_next.is_not_null())
            .then(
                (close_next * k_next / pl.col("vwap")).log().abs()
                < (close_next * k_next / pl.col("close")).log().abs()
            )
            .otherwise(vw_in.abs() < a.abs() / 2)
        )
    )
    bad = (spike | vwap_bad).fill_null(False) | (pl.col("close") <= 0)
    repaired = (
        pl.when(vwap_bad | (vw_in.abs() < REPAIR_VWAP_OK))
        .then(pl.col("vwap"))
        .otherwise(pl.col("prev_close") / pl.col("k"))
    )
    return df.with_columns(bad.alias("bad_close")).with_columns(
        pl.when(pl.col("bad_close")).then(repaired).otherwise(pl.col("close")).alias("close_clean")
    )


def _auction_closes() -> pl.DataFrame | None:
    """Closing-auction prints from the tick-trade features (``veyra.intraday.trades``), from
    ``AUCTION_FROM_YEAR``, with the ticker they were read under, or None when none have been
    built. The sealed holdout years are read too: the rule is fixed in advance and only
    cleans prices, so every year is cleaned alike."""
    from veyra.intraday import trades as T

    df = pl.concat(
        lf.filter(pl.col("close_auction_source") == "print")
        .select(
            "security_id", "ticker", pl.col("session_date").alias("date"), "close_auction_price"
        )
        .filter(pl.col("close_auction_price") > 0)
        .collect()
        for lf in (T.scan(range(AUCTION_FROM_YEAR, T.HOLDOUT_START_YEAR)), T.scan_holdout())
    )
    return (
        df.sort("security_id", "date", "ticker", "close_auction_price").unique(
            ["security_id", "date", "ticker"], keep="last", maintain_order=True
        )
        if df.height
        else None
    )


def _fix_from_auction(df: pl.DataFrame, auctions: pl.DataFrame | None) -> pl.DataFrame:
    """Replace the daily close with the closing-auction print where they differ by more than
    1%. Massive's daily close is occasionally some other print, typically on news days (HPQ
    2010-08-06 shows an after-hours price; PCG 2019-01-24 9.98 against a 13.95 auction that is
    also the last regular trade): about 15 bars a year in 2010-2016, none since 2020.

    A print counts only under the bar's own ticker: trade features keyed to a security id from
    before an identity re-cut carry another company's prints (in 2022 the old IR@2004-01-02
    features held Ingersoll Rand's IR prints against that line's TT bars, a -70% "close").
    Prints whose (security, date) has a bar under another ticker are left out and counted
    (``auction_other_ticker``)."""
    if auctions is None:
        return df.with_columns(
            pl.lit(False).alias("close_from_auction"), pl.lit(False).alias("auction_other_ticker")
        )
    keys = ["security_id", "date"]
    other = (
        auctions.join(df.select(*keys, "ticker"), on=[*keys, "ticker"], how="anti")
        .join(df.select(keys), on=keys, how="semi")
        .select(keys)
        .unique()
        .with_columns(pl.lit(True).alias("auction_other_ticker"))
    )
    if other.height:
        log.warning(
            "prices: %d closing-auction prints under another ticker than the bar's left out "
            "(re-key the trade features): %s",
            other.height,
            other.head(5).rows(),
        )
    df = (
        df.join(auctions, on=[*keys, "ticker"], how="left", maintain_order="left")
        .join(other, on=keys, how="left", maintain_order="left")
        .with_columns(pl.col("auction_other_ticker").fill_null(False))
    )
    fix = (
        pl.col("close_auction_price").is_not_null()
        & ((pl.col("close") / pl.col("close_auction_price")).log().abs() > AUCTION_FIX)
    ).fill_null(False)
    return (
        df.with_columns(fix.alias("close_from_auction"))
        .with_columns(
            pl.when(pl.col("close_from_auction"))
            .then(pl.col("close_auction_price"))
            .otherwise(pl.col("close_clean"))
            .alias("close_clean"),
            (pl.col("bad_close") | pl.col("close_from_auction")).alias("bad_close"),
        )
        .drop("close_auction_price")
    )


def _infer_splits(df: pl.DataFrame) -> pl.DataFrame:
    prev_clean = pl.col("close_clean").shift(1).over("security_id")
    next_clean = pl.col("close_clean").shift(-1).over("security_id")
    k_next = pl.col("k").shift(-1).over("security_id")
    dv = pl.coalesce("vwap", "close") * pl.col("volume")
    df = df.with_columns(
        (pl.col("close_clean") * pl.col("k") / prev_clean).alias("_ratio"),
        (dv / dv.shift(1).rolling_median(20, min_samples=5).over("security_id")).alias("_dv_rel"),
        (next_clean * k_next / pl.col("close_clean")).alias("_next_ratio"),
        (pl.col("vwap") * pl.col("k") / pl.col("vwap").shift(1).over("security_id")).alias(
            "_vw_ratio"
        ),
        # No Massive split or derived factor within 3 bars either side.
        (pl.col("k") != 1)
        .cast(pl.Int8)
        .rolling_max(7, center=True, min_samples=1)
        .over("security_id")
        .alias("_near_split"),
    )
    cand = (
        (pl.col("_ratio").log().abs() > INFER_MIN)
        & (pl.col("_near_split") == 0)
        & (pl.col("_next_ratio").log().abs() < INFER_REVERT).fill_null(True)
        & (pl.col("_dv_rel") < INFER_DV_MAX).fill_null(False)
        & (pl.min_horizontal(pl.col("close_clean"), prev_clean) >= INFER_MIN_PRICE)
        & ((pl.col("_vw_ratio") / pl.col("_ratio")).log().abs() < math.log(1.15)).fill_null(True)
    ).fill_null(False)
    df = df.with_columns(cand.alias("_cand"))
    picks = (
        df.filter(pl.col("_cand"))
        .select(
            "security_id",
            "date",
            pl.col("_ratio")
            .map_elements(
                lambda r: _nearest_nice(1.0 / r) if r and r > 0 else None, return_dtype=pl.Float64
            )
            .alias("k_inferred"),
        )
        .drop_nulls("k_inferred")
    )
    df = (
        df.join(picks, on=["security_id", "date"], how="left")
        .with_columns(
            pl.col("k_inferred").is_not_null().alias("split_inferred"),
            (pl.col("k") * pl.col("k_inferred").fill_null(1.0)).alias("split_factor"),
        )
        .drop("_ratio", "_dv_rel", "_next_ratio", "_vw_ratio", "_near_split", "_cand")
        .sort("security_id", "date")
    )
    return df


# --------------------------------------------------------------------------- output


OUT_COLS = [
    "date",
    "security_id",
    "ticker",
    "open",
    "high",
    "low",
    "close",
    "close_clean",
    "vwap",
    "volume",
    "transactions",
    "dollar_volume",
    "split_factor",
    "split_inferred",
    "dividend",
    "ret",
    "ret_price",
    "ret_suspect",
    "ret_unknown",
    "identity_break",
    "gap_cal_days",
    "bad_close",
    "close_from_auction",
    "tr_index",
    "split_cum",
]


def _write(df: pl.DataFrame, part_no: int) -> None:
    """Layout: data/clean/bars/YYYY/part-N.parquet (one part per security partition)."""
    out = df.select(OUT_COLS).with_columns(pl.col("date").dt.year().alias("_y"))
    for (year,), part in out.group_by("_y"):
        write_parquet_atomic(
            part.drop("_y").sort("date", "security_id"),
            BARS_DIR / f"{year}" / f"part-{part_no}.parquet",
        )


def _event_log(df: pl.DataFrame) -> pl.DataFrame:
    """Every non-routine adjustment, for review."""
    return (
        df.filter(
            pl.col("bad_close")
            | pl.col("split_inferred")
            | pl.col("dividend_dropped")
            | pl.col("split_rejected")
            | pl.col("split_moved")
            | pl.col("split_override")
            | pl.col("ret_unknown")
            | pl.col("ret_suspect")
            | (pl.col("k_derived") != 1)
            | (pl.col("k_api") != 1)
        )
        .select(
            "date",
            "security_id",
            "ticker",
            "prev_close",
            "close",
            "close_clean",
            "vwap",
            "k_api",
            "k_derived",
            "k_inferred",
            "split_factor",
            "bad_close",
            "close_from_auction",
            "split_inferred",
            "split_rejected",
            "split_moved",
            "split_override",
            "dividend_dropped",
            "ret_suspect",
            "ret_unknown",
            "identity_break",
            "ret",
            (pl.col("close") * pl.col("volume")).alias("raw_dv"),
        )
        .sort("date")
    )


def scan() -> pl.LazyFrame:
    """Lazy view over all clean bars, the holdout years included: for the cleaning and
    validation code, which must read every year. Research reads ``scan_research()``."""
    return pl.scan_parquet(BARS_DIR / "*" / "*.parquet")


def scan_research() -> pl.LazyFrame:
    """Lazy view over the clean bars research may read: through ``config.SEALED_END`` while
    the holdout is sealed (only the year folders before it are opened, and the rows are cut
    at the date too), every year when it is open (``config.HOLDOUT_OPEN``, its own data
    root)."""
    from veyra import config

    if config.HOLDOUT_OPEN:
        return scan()
    last = config.SEALED_END
    files = sorted(
        f
        for d in BARS_DIR.glob("*")
        if d.is_dir() and d.name.isdigit() and int(d.name) <= last.year
        for f in d.glob("*.parquet")
    )
    if not files:
        raise FileNotFoundError(f"no clean bars through {last} under {BARS_DIR}")
    return pl.scan_parquet(files).filter(pl.col("date") <= last)
