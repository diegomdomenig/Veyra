"""Security master: permanent security IDs that survive ticker changes and keep reused tickers
apart.

Raw bars are keyed by ticker, which is not a security identifier:
- a ticker can be reused (WM = Washington Mutual, later Waste Management; COIN, BL, Q, ...);
- a security can change ticker (FB -> META).

Pipeline
1. **Segments.** Cut each ticker's bar history where a different security takes over the
   symbol. A cut needs evidence at a gap in trading:
     - ownership changed between snapshots (different FIGI, or different CIK with a
       dissimilar name), cut at the largest gap in that transition window; or
     - a long gap (>= LONG_GAP trading days) across which nothing hard shows one security:
       neither the same composite FIGI nor the same CIK (a similar name is not enough:
       Allergan Inc and Allergan plc, Dow Chemical and Dow Inc); or
     - a gap (>= PRICE_GAP_MIN days) across which the price jumps more than PRICE_JUMP x with
       no split recorded (e.g. old equity cancelled in bankruptcy, new equity listed).
   A change of company with no gap at all (e.g. Google -> Alphabet) is a reorganisation,
   not a cut.
2. **Links.** Join a segment that ends to one that starts 1..LINK_MAX_GAP trading days later
   under another ticker, when there is evidence: FIGI ticker-change events, the same FIGI,
   the same CIK, or a matching name. One-to-one, highest score first. Never between a common
   stock and another security type (``type_conflict``: a preferred, a fund, an ADR) unless
   the composite FIGI says they are one.
3. **Master.** One row per security with identifiers, names, tickers and an inferred type.

Hand lists reviewed against our own data: ``IDENTITY_BREAKS`` cut a line where another company
takes it over without a gap (or where a link joined two companies), ``MANUAL_LINKS`` join
renames the linker misses, ``PARENT_LINKS`` carry a spinoff's parent on under its new ticker
where the spinoff took the old one, and ``clean.cik_overrides`` corrects the master's CIK.
"""

from __future__ import annotations

import logging
import math
import re
from datetime import date

import polars as pl

from veyra import config
from veyra.clean import cik_overrides, names
from veyra.ingest import bulk, events, grouped_daily, tickers
from veyra.ingest.storage import read_columns, write_parquet_atomic

log = logging.getLogger(__name__)

CLEAN_DIR = config.DATA_DIR / "clean"
MASTER_PATH = CLEAN_DIR / "security_master.parquet"
TICKER_MAP_PATH = CLEAN_DIR / "ticker_map.parquet"
ADJUSTMENTS_PATH = CLEAN_DIR / "derived_adjustments.parquet"

LONG_GAP = 60  # trading days
PRICE_GAP_MIN = 5  # trading days
PRICE_JUMP = 3.0  # x
LINK_MAX_GAP = 5  # trading days
SIDELINE_BARS = 40  # segments shorter than this are side lines (when-issued, units, ...)
PRICE_CONT_TOL = 0.08  # next-day open within 8% of last close
PRICE_CONT_DV = 4.0  # dollar volume within 4x
NEW_LISTING_DAYS = 7  # a list_date this close to a segment's first bar marks a new listing
SPINOFF_MIN, SPINOFF_MAX = 1.01, 10.0  # sane range for parent / ex-distribution price
# The parent's own drop on the effective day, prev_close / close, must agree with the factor
# within this log distance, or the pairing or the date is wrong.
SPINOFF_PRICE_TOL = 0.15
SPINOFF_WINDOW = 5  # bars after the line's last day in which the parent's drop is looked for
# A factor this large is a drop that market noise does not produce: needed to place a factor
# after the first bar, and, with a close match, to accept a pair found only by ticker prefix
# (PNK and PNKZV).
SPINOFF_CLEAR_MIN = 1.2
SPINOFF_PREFIX_TOL = 0.05
RELIABLE_TYPE_FROM = date(2016, 1, 1)  # snapshot `type` is unreliable before this

# Identity breaks (audit of 2026-12-16, re-cut 2026-12-17): from this bar on the line is another
# company. Two kinds:
#
# - No trading gap: the line keeps its ticker but a spinoff took the parent's ticker while the
#   parent traded on under a new one (MSG 2015: the old Madison Square Garden became MSG
#   Networks, MSGN), or a company bought for cash handed its ticker on. ``find_breaks`` cuts
#   only at gaps in trading, so these went through as one security.
# - A false link: ``find_links`` joined a company that stopped trading (usually bought for
#   cash) to an unrelated listing that opened the next day near the same price (O'Charley's
#   into WageWorks' IPO, 2012; Mellon into Covidien, 2007).
#
# ``build`` re-cuts every one into a new security id from the break bar (``ticker@date``): the
# break bar starts a new segment (``break_reason`` "identity_break"), which gets no
# predecessor, and the old line's last segment (ticker ``prev_ticker``, ending in the
# ``LINK_MAX_GAP`` sessions before) gets no successor from the linker. Where the old company
# runs on under another ticker (the parent of a spinoff that took its ticker) ``PARENT_LINKS``
# joins it there; otherwise its id stops at its last
# bar (a stop for ``clean.delistings``); the later company starts afresh, with its own
# membership history and CIK. Until the identity layer is rebuilt the clean layer also leaves
# the break bar's return unknown (``prices``: ``identity_break``, ``ret`` null) and the panel
# ends the membership there; once the ids are re-cut the bar is the new security's first and
# needs no flag (``recut``). Hand-list rows keyed to the old id after a break move to the new
# one through ``resolve_ids``.
#
# Found on top-2000 member sessions 2004-2023 from systematic lists, judged by hand: moves
# beyond 2x with no corporate action recorded; changes of CIK in ``sec.ciks`` whose window
# holds a move beyond 20%; and links made on price continuity alone between names that share
# no word and no CIK (146 member links, 46 of them false through 2023; 9 more in 2024-2026,
# in the holdout, applied as data-only corrections with the user's approval on 2026-12-17). Share exchanges where holders kept the line's shares (Valeant into Biovail,
# Wendy's into Triarc) are ``prices.UNVALUED_ACTIONS`` instead.
# (security_id holding the bar before the re-cut, first bar of the other company, its ticker,
# ticker of the old line's last bar, note).
IDENTITY_BREAKS: tuple[tuple[str, str, str, str, str], ...] = (
    ("POG@2004-01-02", "2005-05-17", "AEZ", "POG", "Patina bought by Noble Energy; continues as AEZ"),
    ("VIA@2004-01-02", "2006-01-03", "VIA", "VIA", "Viacom became CBS; VIA is the new Viacom"),
    ("VIA.B@2004-01-02", "2006-01-03", "VIA.B", "VIA.B", "Viacom became CBS; VIA.B is the new Viacom"),
    ("L@2004-01-02", "2006-05-10", "LCAPA", "L", "Liberty Media into Interactive and Capital tracking stocks"),
    ("FNF@2004-01-02", "2006-10-25", "FNF", "FNF", "old FNF merged into FIS; FNF is the former FNT"),
    ("ACV@2004-01-02", "2006-11-17", "ACV", "ACV", "Alberto-Culver became Sally Beauty; ACV is the spinoff"),
    ("NX@2004-01-02", "2008-04-24", "NX", "NX", "Quanex bought by Gerdau for cash; NX is the spinoff"),
    ("FAF@2004-01-02", "2010-06-02", "FAF", "FAF", "First American became CoreLogic; FAF is the spinoff"),
    ("CCE@2004-01-02", "2010-10-04", "CCE", "CCE", "Coca-Cola bought the old CCE's US business; new CCE"),
    ("UHCO@2004-01-02", "2011-05-02", "UAM", "UAM", "CVS bought Universal American; UAM is the spinoff"),
    ("ALEX@2004-01-02", "2012-07-02", "ALEX", "ALEX", "Alexander & Baldwin became Matson; ALEX is the spinoff"),
    ("NWS@2004-01-02", "2013-07-01", "NWS", "NWS", "News Corp became 21st Century Fox; NWS is the spinoff"),
    ("NWS.A@2004-11-12", "2013-07-01", "NWSA", "NWSA", "News Corp became 21st Century Fox; NWSA is the spinoff"),
    ("GCI@2004-01-02", "2015-06-29", "GCI", "GCI", "Gannett became TEGNA; GCI is the spinoff"),
    ("ENR@2004-01-02", "2015-07-01", "ENR", "ENR", "Energizer became Edgewell; ENR is the spinoff"),
    ("MSG@2010-02-10", "2015-10-01", "MSG", "MSG", "MSG became MSG Networks (MSGN); MSG is the spinoff"),
    ("FGL@2013-12-13", "2017-12-01", "FG", "FGL", "FGL bought for cash by CF Corp, which continues as FG"),
    ("DLPH@2011-11-17", "2017-12-05", "DLPH", "DLPH", "Delphi became Aptiv; DLPH is the spinoff"),
    ("GCI@2004-01-02", "2019-11-20", "GCI", "GCI", "New Media bought Gannett for cash and shares, took GCI"),
    ("IR@2004-01-02", "2020-03-02", "IR", "IR", "Ingersoll-Rand became Trane; IR is Gardner Denver"),
    ("ARNC@2016-11-01", "2020-04-01", "ARNC", "ARNC", "Arconic Inc. became Howmet; ARNC is the spinoff"),
    ("IACI@2004-01-02", "2020-07-01", "IAC", "IAC", "old IAC became Match Group; IAC is the new IAC"),
    ("CZR@2004-01-06", "2020-07-21", "CZR", "CZR", "Eldorado bought Caesars for cash and shares, took CZR"),
    ("RNT@2004-01-02", "2020-12-01", "AAN", "AAN", "Aaron's became PROG Holdings; AAN is the spinoff"),
    ("GCP@2016-02-04", "2022-09-27", "AMV", "GCP", "GCP bought for cash by Saint-Gobain; continues as AMV"),
    ("BHVN@2017-05-04", "2022-10-04", "BHVN", "BHVN", "Pfizer bought Biohaven for cash; BHVN is the spinoff"),
    ("BNN@2004-01-02", "2022-12-12", "BAM", "BAM", "Brookfield became Brookfield Corp; BAM is the spinoff"),
    ("MSGE@2020-04-20", "2023-04-21", "MSGE", "MSGE", "MSG Entertainment became Sphere; MSGE is the spinoff"),
    ("LAC@2018-01-25", "2023-10-04", "LAC", "LAC", "Lithium Americas split; LAC is the new company"),
    # Old Jefferies Group stopped trading in 2013 (bought by Leucadia); JEF from 2018-05-24 is
    # Leucadia renamed, which MANUAL_LINKS joins to LUK.
    ("JEF@2004-01-02", "2018-05-24", "JEF", "JEF", "old Jefferies Group (2013); JEF is Leucadia renamed"),
    # Liberty Ventures (LVNTA) was redeemed one for one into GCI Liberty (GLIBA, the renamed
    # General Communication, GNCMA's line) on 2018-03-09; QRTEA is the QVC Group tracking stock
    # (QVCA, 27.93 -> 27.93), which MANUAL_LINKS joins. The linker had LVNTA run on as QRTEA
    # on the shared CIK (53.42 -> 27.39, -48.7%). 2026-12-18.
    ("LVNTA@2012-08-10", "2018-03-12", "QRTEA", "LVNTA", "Liberty Ventures redeemed into GCI Liberty; QRTEA is QVCA renamed"),
    # Mergers in which the legal acquirer took the target's ticker the day after the target's
    # last bar, while the target's holders were paid in acquirer shares at a ratio far from 1
    # (2026-12-18, the fix-9 scan: TCF's +92.6% and AM's -47.4% were the exchange ratio, not
    # returns). The target stops (a merger delisting); ``MANUAL_LINKS`` runs the acquirer on.
    ("TCB@2004-01-02", "2019-08-01", "TCF", "TCF", "old TCF Financial merged into Chemical Financial (0.5081 per share); TCF is Chemical renamed"),
    ("AM@2014-11-05", "2019-03-13", "AM", "AM", "Antero Midstream Partners LP bought by AMGP (1.635 shares + $3.415); AM is AMGP renamed"),
    # The same, found by the point-in-time company review (2026-12-19): the line's CIK
    # switches to that of a line whose last bar is the day before, and the line's own return
    # on that bar is the exchange ratio (CB -14.0%, STL -20.2%, T +24.3%, DCOM +59.8%, UBNK
    # -22.4%) while the acquirer's close runs on within 2%.
    ("T@2004-01-02", "2005-12-01", "T", "T", "AT&T Corp bought by SBC (0.77942 per share); T is SBC renamed AT&T Inc"),
    ("STL@2004-01-02", "2013-11-01", "STL", "STL", "old Sterling Bancorp merged into Provident New York (1.2625 per share); STL is Provident renamed"),
    ("UBNK@2005-07-13", "2014-05-01", "UBNK", "UBNK", "old United Financial merged into Rockville Financial (1.3472 per share); UBNK is Rockville renamed"),
    ("CB@2004-01-02", "2016-01-15", "CB", "CB", "Chubb Corp bought by ACE ($62.93 + 0.6019 shares); CB is ACE renamed Chubb Ltd"),
    ("UARM@2005-11-18", "2016-12-07", "UA", "UA", "Under Armour class A became UAA; UA is class C (was UA.C)"),
    ("CR@2004-01-02", "2023-04-04", "CR", "CR", "Crane Holdings became Crane NXT (CXT); CR is the spun-off Crane Company"),
    ("DCOM@2004-01-02", "2021-02-01", "DCOM", "DCOM", "old Dime Community merged into Bridge Bancorp (0.648 per share); DCOM is Bridge renamed"),
    # False links on price continuity (2026-12-17).
    ("DTHK@2004-01-02", "2004-05-04", "ADSX", "DTHK", "DigitalThink bought by Convergys; ADSX is Applied Digital"),
    ("VANS@2004-01-02", "2004-07-01", "WCG", "VANS", "Vans bought by VF for cash; WCG is WellCare's IPO"),
    ("MRBA@2004-01-02", "2004-07-15", "PFWD", "MRBA", "Marimba bought by BMC for cash; PFWD is Phase Forward's IPO"),
    ("CKC@2004-01-02", "2005-05-12", "TRE", "CKC", "Collins & Aikman went bankrupt; TRE is Tanzanian Royalty"),
    ("ABH@2005-01-25", "2005-07-27", "FTK", "ABH", "Morgan Stanley note on Abercrombie matured; FTK is Flotek"),
    ("AWA@2004-01-02", "2005-09-27", "TRXI", "AWA", "America West merged into US Airways Group; TRXI is TRX's IPO"),
    ("KRB@2004-01-02", "2006-01-03", "CBS", "KRB", "MBNA bought by Bank of America; CBS is Viacom renamed"),
    ("EF@2004-01-02", "2006-10-26", "ACHN", "EF", "Europe Fund (closed-end fund); ACHN is Achillion's IPO"),
    ("CKCM@2004-01-02", "2006-10-27", "OPTM", "CKCM", "Click Commerce bought by ITW for cash; OPTM is Optium's IPO"),
    ("STAR@2004-01-02", "2006-12-14", "SEw", "STAR", "Lone Star Steakhouse taken private; SEw is Spectra Energy w.i."),
    ("TARO@2004-01-02", "2006-12-14", "OMPI", "TARO", "Taro left Nasdaq; OMPI is Obagi Medical's IPO"),
    ("RRA@2004-01-02", "2007-02-15", "OPXT", "RRA", "RailAmerica taken private by Fortress; OPXT is Opnext's IPO"),
    ("PQE@2004-01-02", "2007-03-28", "MEJ.U", "PQE", "ProQuest sold its businesses; MEJ.U is Santa Monica Media"),
    ("MEL@2004-01-02", "2007-07-02", "COV", "MEL", "Mellon merged into Bank of New York Mellon; COV is Covidien"),
    ("AGIL@2004-01-02", "2007-07-16", "CFSG", "AGIL", "Agile Software bought by Oracle; CFSG is China Fire & Security"),
    ("SEO@2004-01-02", "2007-12-31", "GFG", "SEO", "Stora Enso ADR delisted; GFG is Guaranty Financial (spinoff)"),
    ("NEXT@2006-03-22", "2008-01-25", "IPCM", "NEXT", "Nextest bought by Teradyne; IPCM is IPC The Hospitalist's IPO"),
    ("GYI@2004-01-02", "2008-07-03", "LPS", "GYI", "Getty Images taken private; LPS is Lender Processing (spinoff)"),
    ("NAHC@2005-04-21", "2008-08-01", "HOLI", "NAHC", "National Atlantic bought by Palisades; HOLI is Hollysys"),
    ("CPS@2004-01-02", "2008-09-19", "RGA.B", "CPS", "ChoicePoint bought by Reed Elsevier; RGA.B is RGA's class B"),
    ("TOO@2004-01-02", "2009-11-27", "CXDC", "TWB", "Tween Brands bought by Dress Barn; CXDC is China XD Plastics"),
    ("BARE@2006-09-29", "2010-03-12", "CRU", "BARE", "Bare Escentuals bought by Shiseido; CRU is Crude Carriers' IPO"),
    ("UMPQP@2010-02-08", "2010-04-22", "SPSC", "UMPQP", "Umpqua depositary shares; SPSC is SPS Commerce's IPO"),
    ("POG@2004-01-02", "2010-12-20", "AAC", "AEZ", "American Oil & Gas bought by Hess; AAC is Australia Acquisition"),
    ("BHS@2004-01-02", "2011-04-01", "APTS", "BHS", "Brookfield Homes into Brookfield Residential; APTS is an IPO"),
    ("CLDA@2004-01-02", "2011-04-14", "ZIP", "CLDA", "Clinical Data bought by Forest Labs; ZIP is Zipcar's IPO"),
    ("CHUX@2004-01-02", "2012-05-10", "WAGE", "CHUX", "O'Charley's bought by Fidelity National; WAGE is WageWorks' IPO"),
    ("KH@2010-08-11", "2012-11-01", "CNSI", "KH", "China Kanghui bought by Medtronic; CNSI is Comverse Inc (spinoff)"),
    ("AM@2004-01-02", "2013-08-09", "WPT", "AM", "American Greetings taken private; WPT is World Point Terminals"),
    ("ASCA@2004-01-02", "2013-08-14", "EVHC", "ASCA", "Ameristar bought by Penn National; EVHC is Envision's IPO"),
    ("VSBN@2007-03-16", "2013-12-23", "TGLS", "VSBN", "VSB Bancorp; TGLS is Tecnoglass (via Andina Acquisition)"),
    ("PVR@2004-01-02", "2014-03-21", "VSAR", "PVR", "PVR Partners merged into Regency Energy; VSAR is Versartis' IPO"),
    ("UDNT@2011-05-24", "2015-02-25", "BLBD", "UDNT", "Deutsche Bank note; BLBD is Blue Bird (via Hennessy Capital)"),
    ("SUSQ@2004-01-02", "2015-08-03", "BNED", "SUSQ", "Susquehanna bought by BB&T; BNED is Barnes & Noble Education"),
    ("LUK@2004-01-02", "2018-05-24", "PRSPw", "LUK", "Leucadia became Jefferies Financial (JEF); PRSPw is Perspecta w.i."),
    ("BNCL@2007-07-16", "2019-03-01", "MR", "BNCL", "Beneficial Bancorp bought by WSFS; MR is Montage Resources"),
    ("IIJIE@2004-01-02", "2019-04-22", "SHLL", "IIJI", "IIJ ADR left Nasdaq; SHLL is Tortoise Acquisition's IPO"),
    ("INXX@2010-08-11", "2019-06-17", "FLNG", "INXX", "Columbia India Infrastructure ETF closed; FLNG is FLEX LNG"),
    ("CCXX.U@2020-02-14", "2020-10-09", "CLA", "CCXX.U", "Churchill Capital III units; CLA is Colonnade Acquisition"),
    ("HCCHW@2018-07-18", "2020-12-10", "SGAM", "HCCHW", "HL Acquisitions warrants; SGAM is Seaport Global Acquisition"),
    ("CCH.WS@2018-11-26", "2021-01-14", "GNPK", "UTZ.WS", "Utz warrants; GNPK is Genesis Park Acquisition (Redwire)"),
    ("ZAGG@2009-11-10", "2021-02-23", "NVOS", "ZAGG", "ZAGG taken private; NVOS is Novo Integrated Sciences"),
    ("ACTCU@2020-09-23", "2021-06-15", "ERO", "ACTCU", "ArcLight Clean Transition units; ERO is Ero Copper"),
    ("ORBC@2006-11-03", "2021-09-01", "LWLG", "ORBC", "ORBCOMM taken private by GI Partners; LWLG is Lightwave Logic"),
    ("ALPpQ@2017-09-12", "2022-10-14", "SDRL", "ALPpQ", "Alabama Power preferred; SDRL is Seadrill's new listing"),
    # Seen in the top-2000 CIK review, checked on the bars and the ticker map (2026-12-17): a
    # gap of months to years, or a preferred running into warrants, then another company.
    # SPACs that reused a ticker trade near their $10 trust value on both sides of the gap.
    ("CLAC@2013-07-05", "2015-12-07", "CLAC", "CLAC", "Capitol Acquisition II became Lindblad (LIND); CLAC is Capitol III"),
    ("EAGL@2011-07-14", "2013-09-19", "EAGL", "EAGL", "Global Eagle Acquisition became Global Eagle Ent.; EAGL is Silver Eagle"),
    ("HCAC@2014-03-20", "2015-10-12", "HCAC", "HCAC", "Hennessy Capital I became Blue Bird; HCAC is Hennessy Capital II"),
    ("HCAC@2014-03-20", "2017-08-01", "HCAC", "HCAC", "Hennessy Capital II became Daseke; HCAC is Hennessy Capital III"),
    ("EAGL@2015-11-05", "2018-03-08", "EAGL", "EAGL", "Double Eagle Acquisition became WillScot; EAGL is Platinum Eagle"),
    ("FMCI@2017-05-02", "2018-09-12", "FMCI", "FMCI", "Forum Merger I became ConvergeOne; FMCI is Forum Merger II"),
    ("HCACU@2015-07-23", "2019-03-01", "HCACU", "HCACU", "Hennessy Capital II units (Daseke); HCACU is Hennessy Capital IV units"),
    ("HCAC@2014-03-20", "2019-04-16", "HCAC", "HCAC", "Hennessy Capital III became NRC Group; HCAC is Hennessy Capital IV"),
    ("LCA@2016-08-18", "2019-06-06", "LCA", "LCA", "Landcadia I became Waitr; LCA is Landcadia II"),
    ("GSAH@2018-07-30", "2020-08-20", "GSAH", "GSAH", "GS Acquisition Holdings I became Vertiv; GSAH is GS Acquisition II"),
    ("CBLpC@2004-01-02", "2020-11-03", "NSH.WS", "CBLpE", "CBL preferred (bankrupt); NSH.WS is NavSight warrants (Spire Global)"),
    ("MOTV@2004-06-25", "2021-02-01", "MOTV", "MOTV", "Motive Inc (to 2005); MOTV is Motive Capital Corp (Forge Global)"),
    ("KGS@2007-08-07", "2023-06-29", "KGS", "KGS", "Quicksilver Gas Services (to 2010, then Crestwood); KGS is Kodiak Gas's IPO"),
    # Spinoffs that took the parent's ticker with no gap, found checking the parent links
    # (``PARENT_LINKS``, 2026-12-17): AA fell 28.72 -> 23.00 and FOXA 51.36 -> 40.34 overnight.
    ("AA@2004-01-02", "2016-11-01", "AA", "AA", "Alcoa Inc became Arconic (ARNC); AA is the Alcoa Corp spinoff"),
    ("FOXA@2013-07-01", "2019-03-19", "FOXA", "FOXA", "Disney bought 21st Century Fox; FOXA is the Fox Corp spinoff"),
    ("FOX@2013-07-01", "2019-03-19", "FOX", "FOX", "Disney bought 21st Century Fox; FOX is the Fox Corp spinoff"),
    # Buyouts re-listed under the same CIK years later (2026-12-17): the old shares were paid
    # out in cash, the re-IPO is new equity. The long-gap rule keeps a line with one CIK
    # together (a company delisted for late filings and listed again is one security), so
    # these are cut by hand. Re-IPOs under a new CIK (HCA, BJ, PFGC, JILL, DELL) need no entry.
    ("EDMC@2004-01-02", "2009-10-02", "EDMC", "EDMC", "Education Management taken private 2006; EDMC is the 2009 re-IPO"),
    ("DG@2004-01-02", "2009-11-13", "DG", "DG", "Dollar General taken private by KKR 2007; DG is the 2009 re-IPO"),
    ("FDC@2004-01-02", "2015-10-15", "FDC", "FDC", "First Data taken private by KKR 2007; FDC is the 2015 re-IPO"),
    ("BXG@2004-01-02", "2017-11-17", "BXG", "BXG", "Bluegreen taken private by BFC 2013; BXG is Bluegreen Vacations' 2017 IPO"),
    ("SFD@2004-01-02", "2025-01-28", "SFD", "SFD", "Smithfield bought by WH Group 2013; SFD is the 2025 re-IPO"),
    ("AHL@2004-01-02", "2025-05-08", "AHL", "AHL", "Aspen Insurance taken private by Apollo 2019; AHL is the 2025 re-IPO"),
    # False links on price continuity that the long-gap rule exposed: the old line used to run
    # on across the gap into a later company, and now ends where an unrelated listing opens.
    ("ADRX@2004-01-02", "2006-11-06", "IARw", "ADRX", "Andrx bought by Watson for cash; IARw is Idearc when-issued"),
    ("ASD@2004-01-02", "2008-06-06", "FNA", "TT", "Trane Inc bought by Ingersoll-Rand; FNA is a Fannie Mae preferred"),
    # 2024-2026 (holdout years): data-only corrections approved by the user 2026-12-17, logged
    # in docs/alpha_research/holdout_log.md; no returns or results were looked at
    ("ESMT@2021-09-23", "2024-01-26", "AVBP", "ESMT", "EngageSmart taken private by Vista; AVBP is ArriVent's IPO"),
    ("HRT@2021-10-29", "2024-06-28", "ALMS", "HRT", "HireRight taken private; ALMS is Alumis' IPO"),
    ("OSG@2004-01-02", "2024-07-10", "SUNS", "OSG", "Overseas Shipholding bought by Saltchuk; SUNS is Sunrise Realty"),
    ("LOAK@2020-05-28", "2024-12-31", "ONEG", "DNMR", "Danimer Scientific (bankrupt); ONEG is OneConstruction's IPO"),
    ("MUI@2004-01-02", "2025-02-18", "TIC", "MUI", "BlackRock Municipal Income Fund; TIC is TIC Solutions"),
    ("EGF@2005-10-27", "2025-03-24", "SVCC", "EGF", "BlackRock Enhanced Government Fund; SVCC is Stellar V Capital"),
    ("YMAB@2018-09-21", "2025-09-16", "CHOW", "YMAB", "Y-mAbs bought by SERB; CHOW is ChowChow Cloud"),
    ("MHN@2004-01-02", "2026-02-09", "ADAC", "MHN", "BlackRock MuniHoldings NY fund; ADAC is American Drive Acquisition"),
    ("RMAX@2013-10-02", "2026-08-25", "ADBT", "RMAX", "RE/MAX; ADBT is Advasa Holdings"),
)  # fmt: skip

# Links ``find_links`` misses, checked by hand: (ticker of the old line, its last bar, ticker of
# the new line, its first bar, note). Made whatever the evidence and whatever the cuts say.
MANUAL_LINKS: tuple[tuple[str, str, str, str, str], ...] = (
    ("TSAI", "2007-07-24", "ACIW", "2007-07-25", "Transaction Systems Architects renamed ACI Worldwide"),
    ("LUK", "2018-05-23", "JEF", "2018-05-24", "Leucadia renamed Jefferies Financial Group"),
    ("QSII", "2018-09-07", "NXGN", "2018-09-10", "Quality Systems renamed NextGen Healthcare"),
    ("ECR", "2019-02-28", "MR", "2019-03-01", "Eclipse Resources renamed Montage Resources, 1-for-15 reverse split (prices.SPLIT_OVERRIDES)"),
    # An acquirer that took the target's ticker, renamed under its own CIK, share for share
    # (2026-12-17): the cut at the target's ticker (``IDENTITY_BREAKS``) left it no predecessor.
    ("GDI", "2020-02-28", "IR", "2020-03-02", "Gardner Denver Holdings renamed Ingersoll Rand Inc (CIK 1699150)"),
    ("NEWM", "2019-11-19", "GCI", "2019-11-20", "New Media Investment renamed Gannett Co (CIK 1579684)"),
    ("ERI", "2020-07-20", "CZR", "2020-07-21", "Eldorado Resorts renamed Caesars Entertainment Inc (CIK 1590895)"),
    ("CFCO", "2017-11-30", "FG", "2017-12-01", "CF Corp renamed FGL Holdings (CIK 1668428)"),
    ("CHFC", "2019-07-31", "TCF", "2019-08-01", "Chemical Financial renamed TCF Financial Corp (CIK 19612; 42.04 -> 41.18)"),
    ("AMGP", "2019-03-12", "AM", "2019-03-13", "Antero Midstream GP renamed Antero Midstream Corp (CIK 1623925; 12.54 -> 12.54)"),
    ("SBC", "2005-11-30", "T", "2005-12-01", "SBC Communications renamed AT&T Inc (CIK 732717; 24.91 -> 25.30)"),
    ("PBNY", "2013-10-31", "STL", "2013-11-01", "Provident New York Bancorp renamed Sterling Bancorp (CIK 1070154; 11.72 -> 11.77)"),
    ("RCKB", "2014-04-30", "UBNK", "2014-05-01", "Rockville Financial renamed United Financial Bancorp (CIK 1501364)"),
    ("ACE", "2016-01-14", "CB", "2016-01-15", "ACE Ltd renamed Chubb Ltd (CIK 896159; 111.02 -> 109.38)"),
    # Under Armour's ticker swap (2016-12-07): class A UA became UAA and class C UA.C took UA;
    # the UA line ran from class A into class C. Each class keeps its own line.
    ("UA", "2016-12-06", "UAA", "2016-12-07", "Under Armour class A renamed UAA (CIK 1336917; 30.94 -> 32.27)"),
    ("UA.C", "2016-12-06", "UA", "2016-12-07", "Under Armour class C renamed UA (CIK 1336917; 25.41 -> 27.03)"),
    ("BDGE", "2021-01-29", "DCOM", "2021-02-01", "Bridge Bancorp renamed Dime Community Bancshares (CIK 846617)"),
    # The long-gap rule cuts a line no FIGI or CIK bridges; this one is one company.
    ("DNJR", "2019-11-04", "DNJR", "2020-03-25", "Golden Bull Limited, halted Nov 2019 to Mar 2020 (later Bit Digital)"),
    # SPACs whose lines the long-gap rule ends at the merger: on the CIK alone the linker can
    # pair the warrants with the common stock (MUDSW 1.19 -> HYMC 13.92). Each line to its own.
    ("PAX", "2009-11-16", "KWIC", "2009-11-17", "Prospect Acquisition became Kennedy-Wilson Holdings"),
    ("PAX.WS", "2009-11-13", "KWIC.WS", "2009-11-17", "Prospect Acquisition warrants became Kennedy-Wilson warrants"),
    ("EAGL", "2013-01-31", "ENT", "2013-02-01", "Global Eagle Acquisition became Global Eagle Entertainment"),
    ("EAGLW", "2013-01-31", "ENTWW", "2013-02-01", "Global Eagle Acquisition warrants became Global Eagle Entertainment warrants"),
    ("MUDS", "2020-05-29", "HYMC", "2020-06-01", "Mudrick Capital Acquisition became Hycroft Mining"),
    ("MUDSW", "2020-05-29", "HYMCW", "2020-06-01", "Mudrick Capital Acquisition warrants became Hycroft Mining warrants"),
    # The QVC Group tracking stock under its new ticker once Liberty Ventures was split off
    # (2026-12-18; IDENTITY_BREAKS cuts LVNTA's false link into QRTEA).
    ("QVCA", "2018-03-09", "QRTEA", "2018-03-12", "Liberty Interactive QVC Group Series A became Qurate Retail Series A (27.93 -> 27.93)"),
    ("AVZ", "2007-05-23", "IVZ", "2007-05-24", "Amvescap ADS became Invesco Ltd common on the redomicile (24.28 -> 23.85)"),
)  # fmt: skip

# The parent's continuation at a spinoff-type re-cut (``IDENTITY_BREAKS`` with no trading gap:
# the spinoff took the parent's ticker): the old line runs on under the parent's new ticker,
# the legal continuation, with the same CIK unless noted. Without the link the parent restarted
# as a new security with no history (out of the universe for a year, no lookback). The link
# bar's return is not valued (``prices``: ``ret_unknown``) unless a spinoff factor lands on it:
# the old close carries the spun-off shares, the new one does not. The spinoff itself stays
# unlinked. Checked on our own bars and CIKs, 2026-12-17. Parents renamed at a spinoff that
# kept its own ticker are listed too where the linker joins them anyway (2026-12-18, HB, JDSU,
# NCR): the link is the same, and the link bar is unvalued like the others. (``prices`` also
# leaves any other linker link bar beyond ``prices.LINK_JUMP`` unvalued.) (ticker of the old
# line, its last bar, the parent's new ticker, its first bar, note).
PARENT_LINKS: tuple[tuple[str, str, str, str, str], ...] = (
    ("VIA.B", "2005-12-30", "CBS", "2006-01-03", "Viacom became CBS (CIK 813828), half a CBS and half a new Viacom per share"),
    ("VIA", "2005-12-30", "CBS.A", "2006-01-03", "Viacom class A became CBS class A (CIK 813828)"),
    ("ACV", "2006-11-16", "SBH", "2006-11-17", "old Alberto-Culver became a subsidiary of Sally Beauty, plus $25 cash and a new ACV share; its CIK 3327 stops filing"),
    ("FAF", "2010-06-01", "CLGX", "2010-06-02", "First American Corp became CoreLogic (CIK 36047)"),
    ("HB", "2008-03-31", "HRC", "2008-04-01", "Hillenbrand Industries became Hill-Rom Holdings (CIK 47518) at the Hillenbrand Inc (HI) spinoff"),
    ("ALEX", "2012-06-29", "MATX", "2012-07-02", "Alexander & Baldwin Holdings became Matson (CIK 3453)"),
    ("NWS", "2013-06-28", "FOX", "2013-07-01", "News Corp class B became 21st Century Fox class B (CIK 1308161)"),
    ("NWSA", "2013-06-28", "FOXA", "2013-07-01", "News Corp class A became 21st Century Fox class A (CIK 1308161)"),
    ("GCI", "2015-06-26", "TGNA", "2015-06-29", "Gannett became TEGNA (CIK 39899)"),
    ("ENR", "2015-06-30", "EPC", "2015-07-01", "Energizer Holdings became Edgewell Personal Care (CIK 1096752)"),
    ("JDSU", "2015-08-03", "VIAV", "2015-08-04", "JDS Uniphase became Viavi Solutions (CIK 912093) at the Lumentum (LITE) spinoff"),
    ("MSG", "2015-09-30", "MSGN", "2015-10-01", "Madison Square Garden Co became MSG Networks (CIK 1469372)"),
    ("AA", "2016-10-31", "ARNC", "2016-11-01", "Alcoa Inc became Arconic Inc (CIK 4281)"),
    ("DLPH", "2017-12-04", "APTV", "2017-12-05", "Delphi Automotive became Aptiv (CIK 1521332)"),
    ("IR", "2020-02-28", "TT", "2020-03-02", "Ingersoll-Rand plc became Trane Technologies (CIK 1466258)"),
    ("ARNC", "2020-03-31", "HWM", "2020-04-01", "Arconic Inc became Howmet Aerospace (CIK 4281)"),
    ("AAN", "2020-11-30", "PRG", "2020-12-01", "Aaron's Holdings Company became PROG Holdings (CIK 1808834)"),
    ("BAM", "2022-12-09", "BN", "2022-12-12", "Brookfield Asset Management Inc renamed Brookfield Corp; BAM is the manager spinoff"),
    ("MSGE", "2023-04-20", "SPHR", "2023-04-21", "MSG Entertainment became Sphere Entertainment (CIK 1795250)"),
    ("LAC", "2023-10-03", "LAAC", "2023-10-04", "Lithium Americas became Lithium Americas (Argentina) (CIK 1440972)"),
    ("CR", "2023-04-03", "CXT", "2023-04-04", "Crane Holdings became Crane NXT (CIK 25445) at the Crane Company (CR, CIK 1944013) spinoff; valued by prices.MANUAL_FACTORS"),
    ("LB", "2021-08-02", "BBWI", "2021-08-03", "L Brands became Bath & Body Works (CIK 701985) at the Victoria's Secret (VSCO) spinoff; valued by prices.MANUAL_FACTORS"),
    ("NCR", "2023-10-16", "VYX", "2023-10-17", "NCR Corp became NCR Voyix (CIK 70866) at the NCR Atleos (NATL) spinoff"),
)  # fmt: skip


def breaks_table() -> pl.DataFrame:
    """``IDENTITY_BREAKS`` as (security_id, date, ticker, prev_ticker)."""
    return pl.DataFrame(
        [(r[0], date.fromisoformat(r[1]), r[2], r[3]) for r in IDENTITY_BREAKS],
        schema={
            "security_id": pl.String,
            "date": pl.Date,
            "ticker": pl.String,
            "prev_ticker": pl.String,
        },
        orient="row",
    )


def _break_holders(tmap: pl.DataFrame) -> pl.DataFrame:
    """(security_id, date, holder): the security that holds each break bar in ``tmap``."""
    return (
        breaks_table()
        .join(
            tmap.select(pl.col("security_id").alias("holder"), "ticker", "start_date", "end_date"),
            on="ticker",
        )
        .filter(pl.col("date").is_between(pl.col("start_date"), pl.col("end_date")))
        .select("security_id", "date", "holder")
        .unique(["security_id", "date"])
    )


def recut(tmap: pl.DataFrame) -> pl.DataFrame:
    """(security_id, date) of the ``IDENTITY_BREAKS`` that ``tmap`` already re-cuts: the break
    bar belongs to another security than the one listed."""
    return (
        _break_holders(tmap)
        .filter(pl.col("holder") != pl.col("security_id"))
        .select("security_id", "date")
    )


def resolve_ids(df: pl.DataFrame, tmap: pl.DataFrame, on: str = "date") -> pl.DataFrame:
    """Move hand-list rows (security_id, ``on``) keyed to a security id from before a re-cut
    to the security that holds the bar now: a row dated on or after a break of its security
    goes to the holder of the latest such break bar, except a row on the break date itself
    while the listed security still has a bar that day under another ticker (the parent's
    link bar of ``PARENT_LINKS``: Crane NXT's first CXT bar on the day the new Crane took
    CR). Rows are unchanged before the identity rebuild (the listed security still holds the
    break bar) and for securities without breaks."""
    h = _break_holders(tmap).filter(pl.col("holder") != pl.col("security_id"))
    if df.is_empty() or h.is_empty():
        return df
    h = h.select("security_id", pl.col("date").alias("_bd"), pl.col("holder").alias("_new"))
    own = (
        tmap.select("security_id", pl.col("start_date").alias("_s"), pl.col("end_date").alias("_e"))
        .join(h.select("security_id", "_bd").unique(), on="security_id")
        .filter((pl.col("_s") <= pl.col("_bd")) & (pl.col("_bd") <= pl.col("_e")))
        .select("security_id", "_bd", pl.lit(True).alias("_own"))
        .unique()
    )  # the listed security's own bar on a break date (a parent link)
    out = (
        df.with_row_index("_i")
        .sort(on)
        .join_asof(
            h.sort("_bd"),
            left_on=on,
            right_on="_bd",
            by="security_id",
            strategy="backward",
            check_sortedness=False,
        )
        .join(own, on=["security_id", "_bd"], how="left")
    )
    stay = pl.col("_own").fill_null(False) & (pl.col(on) == pl.col("_bd"))
    return (
        out.with_columns(
            pl.when(stay)
            .then(pl.col("security_id"))
            .otherwise(pl.coalesce("_new", "security_id"))
            .alias("security_id")
        )
        .sort("_i")
        .drop("_i", "_bd", "_new", "_own")
    )


def remap_ids(
    df: pl.DataFrame, old_tmap: pl.DataFrame, new_tmap: pl.DataFrame, on: str = "date"
) -> pl.DataFrame:
    """Re-key a table built on an old ticker map (security_id, ``on``, ...) to a new one, so a
    cache need not be rebuilt from raw data after an identity rebuild: each row of a security
    whose segments changed goes to the security that holds, in ``new_tmap``, the ticker it had
    on that date in ``old_tmap``. Rows of unchanged securities, and rows no segment covers,
    keep their id. Run it a year or a month at a time on large tables."""
    cols = ["security_id", "ticker", "start_date", "end_date"]
    old, new = old_tmap.select(cols), new_tmap.select(cols)
    changed = old.join(new, on=cols, how="anti")["security_id"].unique()
    hit = (
        pl.col("security_id").is_in(changed.implode()).fill_null(False)
    )  # null ids stay as they are
    todo = df.with_row_index("_i").filter(hit)
    if todo.is_empty():
        return df
    o = old.select(
        "security_id",
        pl.col("ticker").alias("_t"),
        pl.col("start_date").alias("_s"),
        pl.col("end_date").alias("_e"),
    )
    n = new.select(
        pl.col("security_id").alias("_new"),
        pl.col("ticker").alias("_t"),
        pl.col("start_date").alias("_s2"),
        pl.col("end_date").alias("_e2"),
    )
    asof = {"strategy": "backward", "check_sortedness": False}
    moved = (
        todo.sort(on)
        .join_asof(o.sort("_s"), left_on=on, right_on="_s", by="security_id", **asof)
        .with_columns(pl.when(pl.col(on) <= pl.col("_e")).then(pl.col("_t")).alias("_t"))
        .join_asof(n.sort("_s2"), left_on=on, right_on="_s2", by="_t", **asof)
        .with_columns(
            pl.when(pl.col(on) <= pl.col("_e2"))
            .then(pl.col("_new"))
            .otherwise(pl.col("security_id"))
            .alias("security_id")
        )
        .select(todo.columns)
    )
    # A row whose date no old segment covers keeps its id; if that id no longer exists, it goes
    # to the security holding the old id's last ticker at the old id's last date (else its first
    # ticker at its first date), so no row is left on an id the new map does not know.
    new_ids = new.get_column("security_id").unique().implode()
    gone = ~pl.col("security_id").is_in(new_ids)
    if moved.select(gone.any()).item():
        span = old.sort("start_date").group_by("security_id").agg(
            pl.col("ticker").last().alias("_tl"), pl.col("end_date").max().alias("_dl"),
            pl.col("ticker").first().alias("_tf"), pl.col("start_date").min().alias("_df"))  # fmt: skip

        def holder(t: str, d: str) -> pl.DataFrame:
            q = span.select("security_id", pl.col(t).alias("ticker"), pl.col(d).alias("d"))
            m = q.join(new, on="ticker").filter(pl.col("d").is_between("start_date", "end_date"))
            return m.group_by("security_id").agg(pl.col("security_id_right").first().alias("_to"))

        to = holder("_tl", "_dl").join(holder("_tf", "_df"), on="security_id", how="full",
                                       coalesce=True, suffix="_f")  # fmt: skip
        to = to.select("security_id", pl.coalesce("_to", "_to_f").alias("_to"))
        moved = (
            moved.join(to, on="security_id", how="left")
            .with_columns(
                pl.when(gone)
                .then(pl.coalesce("_to", "security_id"))
                .otherwise(pl.col("security_id"))
                .alias("security_id")
            )  # fmt: skip
            .select(todo.columns)
        )
    return pl.concat([df.with_row_index("_i").filter(~hit), moved]).sort("_i").drop("_i")


OBS_COLS = [
    "ticker",
    "name",
    "type",
    "cik",
    "composite_figi",
    "share_class_figi",
    "primary_exchange",
]
ID_COLS = ["name", "cik", "composite_figi", "share_class_figi"]


# --------------------------------------------------------------------------- inputs


def load_calendar() -> pl.DataFrame:
    days = grouped_daily.trading_days()
    return pl.DataFrame({"date": days}).with_row_index("di")


def load_bar_keys(cal: pl.DataFrame) -> pl.DataFrame:
    """(ticker, date, di, open, close, dv) for every bar; dv = dollar volume."""
    return (
        pl.scan_parquet(grouped_daily.DIR / "*" / "*.parquet")
        .select(
            "ticker",
            "date",
            "open",
            "close",
            (pl.coalesce("vwap", "close") * pl.col("volume")).alias("dv"),
        )
        .join(cal.lazy(), on="date")
        .sort("ticker", "date")
        .collect()
    )


def _blank_to_null(df: pl.DataFrame, cols: list[str]) -> pl.DataFrame:
    return df.with_columns(
        [
            pl.when(pl.col(c).str.strip_chars() == "").then(None).otherwise(pl.col(c)).alias(c)
            for c in cols
        ]
    )


def load_observations(data_end: date) -> pl.DataFrame:
    """Every (ticker, date) -> identity record we have: month-end snapshots plus the current
    master (active names observed at the data end, inactive names at their delisting date)."""
    snaps = read_columns(sorted(tickers.SNAP_DIR.glob("*.parquet")), ["snapshot_date", *OBS_COLS])
    snaps = snaps.with_columns(
        pl.col("snapshot_date").str.to_date().alias("obs_date"), pl.lit("snapshot").alias("source")
    ).drop("snapshot_date")

    mdir = tickers.latest_master_dir()
    active = read_columns([mdir / "active.parquet"], OBS_COLS).with_columns(
        pl.lit(data_end).alias("obs_date"), pl.lit("master_active").alias("source")
    )
    inactive = (
        read_columns([mdir / "inactive.parquet"], [*OBS_COLS, "delisted_utc"])
        .with_columns(
            pl.col("delisted_utc").str.slice(0, 10).str.to_date(strict=False).alias("obs_date"),
            pl.lit("master_inactive").alias("source"),
        )
        .drop("delisted_utc")
        .filter(pl.col("obs_date").is_not_null())
    )
    obs = pl.concat([snaps, active, inactive], how="diagonal_relaxed")
    obs = _blank_to_null(obs, OBS_COLS)
    # One record per (ticker, date); snapshots win over master records.
    order = pl.col("source").replace_strict(
        {"snapshot": 0, "master_active": 1, "master_inactive": 2}, return_dtype=pl.Int8
    )
    return (
        obs.with_columns(order.alias("_o"))
        .sort("ticker", "obs_date", "_o")
        .unique(["ticker", "obs_date"], keep="first", maintain_order=True)
        .drop("_o")
    )


def load_split_days() -> pl.DataFrame:
    s = pl.read_parquet(bulk.path_for("splits"), columns=["ticker", "execution_date"])
    return (
        s.with_columns(pl.col("execution_date").str.to_date(strict=False).alias("date"))
        .select("ticker", "date")
        .drop_nulls()
        .unique()
    )


# --------------------------------------------------------------------------- identity compare


def _compare(df: pl.DataFrame, a: str, b: str) -> pl.DataFrame:
    """Add `verdict` in {same, different, unknown} comparing identity columns suffixed a/b."""
    sim_cache: dict[tuple[str | None, str | None], bool | None] = {}
    pairs = df.select(f"name{a}", f"name{b}").unique().rows()
    for na, nb in pairs:
        sim_cache[(na, nb)] = names.names_similar(na, nb)
    sim = pl.Series(
        "name_sim",
        [sim_cache[(na, nb)] for na, nb in df.select(f"name{a}", f"name{b}").rows()],
        dtype=pl.Boolean,
    )
    df = df.with_columns(sim)

    def both(c: str) -> pl.Expr:
        return pl.col(f"{c}{a}").is_not_null() & pl.col(f"{c}{b}").is_not_null()

    def eq(c: str) -> pl.Expr:
        return both(c) & (pl.col(f"{c}{a}") == pl.col(f"{c}{b}"))

    def ne(c: str) -> pl.Expr:
        return both(c) & (pl.col(f"{c}{a}") != pl.col(f"{c}{b}"))

    missing = pl.col(f"obs_date{a}").is_null() | pl.col(f"obs_date{b}").is_null()
    verdict = (
        pl.when(missing)
        .then(pl.lit("unknown"))
        .when(eq("composite_figi"))
        .then(pl.lit("same"))
        .when(ne("composite_figi") & eq("cik") & pl.col("name_sim").fill_null(False))
        .then(pl.lit("same"))
        .when(ne("composite_figi"))
        .then(pl.lit("different"))
        .when(eq("cik"))
        .then(pl.lit("same"))
        .when(ne("cik"))
        .then(
            pl.when(pl.col("name_sim").fill_null(False))
            .then(pl.lit("same"))
            .otherwise(pl.lit("different"))
        )
        .when(pl.col("name_sim") == True)  # noqa: E712
        .then(pl.lit("same"))
        .when(pl.col("name_sim") == False)  # noqa: E712
        .then(pl.lit("different"))
        .otherwise(pl.lit("unknown"))
    )
    return df.with_columns(verdict.alias("verdict"))


def _hard_same(a: str, b: str) -> pl.Expr:
    """Hard evidence that two identity records (columns suffixed a/b) are one security: the
    same composite FIGI, or the same CIK with no FIGI conflict. A name match is not: across a
    long gap a reused ticker often goes to a company with a similar name (Allergan Inc and
    Allergan plc, American Standard's TT and Trane Technologies, Dow Chemical and Dow Inc).
    A FIGI conflict under one CIK is new equity: emerging from bankruptcy (Cumulus 2018, Hertz
    2021) or another class or a preferred of the same issuer."""

    def cmp(c: str, op: str) -> pl.Expr:
        x, y = pl.col(f"{c}{a}"), pl.col(f"{c}{b}")
        return (x == y if op == "eq" else x != y).fill_null(False)

    return cmp("composite_figi", "eq") | (cmp("cik", "eq") & ~cmp("composite_figi", "ne"))


# --------------------------------------------------------------------------- step 1: segments


def find_breaks(bars: pl.DataFrame, obs: pl.DataFrame, split_days: pl.DataFrame) -> pl.DataFrame:
    """Return (ticker, date, break_reason): the first bar of each new segment."""
    gaps = (
        bars.with_columns(
            pl.col("date").shift(1).over("ticker").alias("prev_date"),
            pl.col("di").shift(1).over("ticker").alias("prev_di"),
            pl.col("close").shift(1).over("ticker").alias("prev_close"),
        )
        .filter(pl.col("prev_di").is_not_null() & (pl.col("di") - pl.col("prev_di") > 1))
        .with_columns((pl.col("di") - pl.col("prev_di")).cast(pl.Int64).alias("gap"))
        .select("ticker", "prev_date", "date", "gap", "prev_close", "close")
    )
    log.info("identity: %d gaps in ticker histories", gaps.height)

    o = obs.select("ticker", "obs_date", *ID_COLS)
    before = gaps.sort("prev_date").join_asof(
        o.rename({c: f"{c}_b" for c in [*ID_COLS, "obs_date"]}).sort("obs_date_b"),
        left_on="prev_date",
        right_on="obs_date_b",
        by="ticker",
        strategy="backward",
        check_sortedness=False,
    )
    both = before.sort("date").join_asof(
        o.rename({c: f"{c}_a" for c in [*ID_COLS, "obs_date"]}).sort("obs_date_a"),
        left_on="date",
        right_on="obs_date_a",
        by="ticker",
        strategy="forward",
        check_sortedness=False,
    )
    both = _compare(both, "_b", "_a")

    # (a) Ownership changed: cut once per transition, at its largest gap.
    owner = (
        both.filter(pl.col("verdict") == "different")
        .sort("gap", "date", descending=[True, False])  # the earliest of equal gaps
        .unique(["ticker", "obs_date_b", "obs_date_a"], keep="first", maintain_order=True)
        .select("ticker", "date", pl.lit("owner_change").alias("break_reason"))
    )
    # (b) Long gap that no FIGI or CIK bridges (ownership unknown, or "same" on a name only).
    # A company that keeps its CIK across a long pause (delisted for late filings and listed
    # again) stays one line; ``prices`` leaves the return across the pause unvalued. A buyout
    # re-listed under the same CIK is cut by hand (``IDENTITY_BREAKS``).
    long_gap = both.filter((pl.col("gap") >= LONG_GAP) & ~_hard_same("_b", "_a")).select(
        "ticker", "date", pl.lit("long_gap").alias("break_reason")
    )
    # (c) Price discontinuity across a gap with no split recorded inside the gap.
    jump = both.filter(
        (pl.col("verdict") != "different")
        & (pl.col("gap") >= PRICE_GAP_MIN)
        & ((pl.col("close") / pl.col("prev_close")).log().abs() > math.log(PRICE_JUMP))
    ).select("ticker", "prev_date", "date")
    if jump.height:
        has_split = (
            jump.join(split_days.rename({"date": "split_date"}), on="ticker", how="inner")
            .filter(
                (pl.col("split_date") > pl.col("prev_date"))
                & (pl.col("split_date") <= pl.col("date"))
            )
            .select("ticker", "date")
            .unique()
        )
        jump = jump.join(has_split, on=["ticker", "date"], how="anti")
    jump = jump.select("ticker", "date", pl.lit("price_jump").alias("break_reason"))

    breaks = (
        pl.concat([owner, long_gap, jump])
        .group_by("ticker", "date")
        .agg(pl.col("break_reason").sort().str.join("+"))
    )
    stats = breaks.group_by("break_reason").len().sort("len", descending=True)
    log.info("identity: breaks by reason\n%s", stats)
    return breaks


def build_segments(bars: pl.DataFrame, breaks: pl.DataFrame) -> pl.DataFrame:
    seg = (
        bars.join(breaks, on=["ticker", "date"], how="left")
        .sort("ticker", "date")  # joins do not guarantee row order
        .with_columns(
            pl.col("break_reason")
            .is_not_null()
            .cast(pl.Int32)
            .cum_sum()
            .over("ticker")
            .alias("seg_no")
        )
        .group_by("ticker", "seg_no")
        .agg(
            pl.col("date").min().alias("start_date"),
            pl.col("date").max().alias("end_date"),
            pl.col("di").min().alias("start_di"),
            pl.col("di").max().alias("end_di"),
            pl.len().alias("n_bars"),
            pl.col("break_reason").first().alias("break_reason"),
            # Bars are sorted by date within ticker, so first/last/head/tail are by date.
            pl.col("open").first().alias("first_open"),
            pl.col("close").last().alias("last_close"),
            pl.col("dv").head(5).median().alias("head_dv"),
            pl.col("dv").tail(20).median().alias("tail_dv"),
        )
        .sort("ticker", "seg_no")
        .with_row_index("seg_id")
    )
    log.info("identity: %d segments from %d tickers", seg.height, seg["ticker"].n_unique())
    return seg


def segment_identity(seg: pl.DataFrame, obs: pl.DataFrame) -> pl.DataFrame:
    """Attach identity fields to each segment from the observations that fall inside it."""
    j = seg.select("seg_id", "ticker", "start_date", "end_date").join(obs, on="ticker", how="inner")
    inside_snap = (pl.col("source") == "snapshot") & pl.col("obs_date").is_between(
        pl.col("start_date"), pl.col("end_date")
    )
    near_master = (pl.col("source") != "snapshot") & (
        (pl.col("obs_date") - pl.col("end_date")).dt.total_days().abs() <= 10
    )
    j = j.filter(inside_snap | near_master).sort("seg_id", "obs_date")
    reliable = pl.col("type").filter(
        pl.col("type").is_not_null() & (pl.col("obs_date") >= RELIABLE_TYPE_FROM)
    )
    agg = j.group_by("seg_id").agg(
        *[
            pl.col(c).drop_nulls().last().alias(c)
            for c in ["name", "cik", "composite_figi", "share_class_figi", "primary_exchange"]
        ],
        reliable.last().alias("type_reliable"),
        pl.col("type").drop_nulls().last().alias("type_any"),
        pl.len().alias("n_obs"),
    )
    return seg.join(agg, on="seg_id", how="left")


# --------------------------------------------------------------------------- step 2: links


def event_changes() -> pl.DataFrame:
    """(old_ticker, new_ticker, change_date, figi) from FIGI ticker-change histories."""
    if not events.PATH.exists():
        return pl.DataFrame(
            schema={
                "old_ticker": pl.String,
                "new_ticker": pl.String,
                "change_date": pl.Date,
                "composite_figi": pl.String,
            }
        )
    ev = (
        pl.read_parquet(events.PATH)
        .filter(pl.col("event_type") == "ticker_change")
        .with_columns(pl.col("event_date").str.to_date(strict=False))
        .sort("composite_figi", "event_date")
    )
    return (
        ev.with_columns(pl.col("ticker").shift(1).over("composite_figi").alias("old_ticker"))
        .filter(pl.col("old_ticker").is_not_null() & (pl.col("old_ticker") != pl.col("ticker")))
        .select(
            "old_ticker",
            pl.col("ticker").alias("new_ticker"),
            pl.col("event_date").alias("change_date"),
            "composite_figi",
        )
    )


def find_interleaved(bars: pl.DataFrame, seg: pl.DataFrame) -> pl.DataFrame:
    """Holes in a ticker's history filled by another ticker of the same security.

    FISV traded as FI from 2023-06 to 2025-11 and then as FISV again; Nasdaq's temporary fifth
    letters do the same for a few weeks (AGEN -> AGEND after a reverse split -> AGEN). Both
    sides look like one continuous FISV segment with a hole, plus a separate FI. Returns
    (ticker, date, t2, gap_lo, gap_hi, s2, e2): cut ``ticker`` at ``date`` (the first bar after
    the hole) and chain it through ``t2``'s segment [s2, e2].

    Same security means the same composite FIGI, or the same CIK when one ticker extends the
    other (CIK alone also matches a company's preferreds and other classes)."""
    schema = {
        "ticker": pl.String,
        "date": pl.Date,
        "t2": pl.String,
        "gap_lo": pl.UInt32,
        "gap_hi": pl.UInt32,
        "s2": pl.UInt32,
        "e2": pl.UInt32,
        "via": pl.String,
        "n2": pl.UInt32,
    }
    holes = (
        bars.select("ticker", "date", "di")
        .with_columns(pl.col("di").shift(1).over("ticker").alias("gap_lo"))
        .filter((pl.col("di") - pl.col("gap_lo")) > 2)
        .rename({"di": "gap_hi"})
        .join(seg.select("ticker", "start_di", "end_di", "composite_figi", "cik"), on="ticker")
        .filter((pl.col("start_di") <= pl.col("gap_lo")) & (pl.col("end_di") >= pl.col("gap_hi")))
        .drop("start_di", "end_di")
    )
    fill = seg.select(
        pl.col("ticker").alias("t2"),
        pl.col("start_di").alias("s2"),
        pl.col("end_di").alias("e2"),
        pl.col("n_bars").alias("n2"),
        "composite_figi",
        "cik",
    )
    tight = (
        (pl.col("t2") != pl.col("ticker"))
        & (pl.col("s2") > pl.col("gap_lo"))
        & (pl.col("e2") < pl.col("gap_hi"))
        & (pl.col("s2") - pl.col("gap_lo") <= LINK_MAX_GAP)
        & (pl.col("gap_hi") - pl.col("e2") <= LINK_MAX_GAP)
    )
    prefix = pl.col("t2").str.starts_with(pl.col("ticker")) | pl.col("ticker").str.starts_with(
        pl.col("t2")
    )
    by_figi = (
        holes.filter(pl.col("composite_figi").is_not_null())
        .join(fill.drop("cik").filter(pl.col("composite_figi").is_not_null()), on="composite_figi")
        .filter(tight)
        .with_columns(pl.lit("figi").alias("via"))
    )
    by_cik = (
        holes.filter(pl.col("cik").is_not_null())
        .join(fill.drop("composite_figi").filter(pl.col("cik").is_not_null()), on="cik")
        .filter(tight & prefix)
        .with_columns(pl.lit("cik").alias("via"))
    )
    cols = list(schema)
    out = (
        pl.concat([by_figi.select(cols), by_cik.select(cols)])
        # One filler per hole: FIGI evidence first, then the longest line.
        .sort(["ticker", "date", "via", "n2", "t2"], descending=[False, False, True, True, False])
        .unique(["ticker", "date"], keep="first", maintain_order=True)
    )
    log.info("identity: %d ticker histories interleaved with another ticker", out.height)
    return out.cast(schema)


def interleaved_links(seg: pl.DataFrame, inter: pl.DataFrame) -> pl.DataFrame:
    """Forced links before -> filler -> after, as segment ids, for ``find_interleaved`` rows
    once the holes have been cut."""
    schema = {"seg_id_a": pl.UInt32, "seg_id_b": pl.UInt32}
    if inter.is_empty():
        return pl.DataFrame(schema=schema)
    k = seg.select("seg_id", "ticker", "start_di", "end_di")
    before = inter.join(
        k.rename({"seg_id": "a", "end_di": "gap_lo"}).drop("start_di"), on=["ticker", "gap_lo"]
    )
    mid = before.join(
        k.rename({"seg_id": "m", "ticker": "t2", "start_di": "s2", "end_di": "e2"}),
        on=["t2", "s2", "e2"],
    )
    full = mid.join(
        k.rename({"seg_id": "b", "start_di": "gap_hi"}).drop("end_di"), on=["ticker", "gap_hi"]
    )
    return (
        pl.concat(
            [
                full.select(pl.col("a").alias("seg_id_a"), pl.col("m").alias("seg_id_b")),
                full.select(pl.col("m").alias("seg_id_a"), pl.col("b").alias("seg_id_b")),
            ]
        )
        .unique()
        .sort("seg_id_a", "seg_id_b")
        .cast(schema)
    )


def _link_candidates(seg: pl.DataFrame, max_di: int) -> pl.DataFrame:
    """Every (a, b) pair where segment b starts 1..LINK_MAX_GAP sessions after a ends, with
    the identity comparison of the two and whether a FIGI ticker-change event connects them."""
    ends = seg.filter(pl.col("end_di") < max_di)
    starts = seg.filter(pl.col("start_di") > 0)
    cols = [
        "seg_id",
        "ticker",
        "start_date",
        "end_date",
        "start_di",
        "end_di",
        "n_bars",
        "first_open",
        "last_close",
        "head_dv",
        "tail_dv",
        *ID_COLS,
    ]
    a = ends.select(cols).rename({c: f"{c}_a" for c in cols})
    b = starts.select(cols).rename({c: f"{c}_b" for c in cols})
    cand = pl.concat(
        [
            a.with_columns((pl.col("end_di_a") + k).alias("join_di"))
            .join(b, left_on="join_di", right_on="start_di_b")
            .with_columns(pl.lit(k).alias("gap"))
            for k in range(1, LINK_MAX_GAP + 1)
        ]
    ).filter(pl.col("ticker_a") != pl.col("ticker_b"))

    ev = event_changes()
    cand = cand.join(
        ev.select("old_ticker", "new_ticker", "change_date"),
        left_on=["ticker_a", "ticker_b"],
        right_on=["old_ticker", "new_ticker"],
        how="left",
    ).with_columns(
        (
            pl.col("change_date").is_not_null()
            & ((pl.col("change_date") - pl.col("start_date_b")).dt.total_days().abs() <= 7)
        ).alias("ev_match")
    )
    cand = cand.group_by([c for c in cand.columns if c not in ("change_date", "ev_match")]).agg(
        pl.col("ev_match").any()
    )
    cand = _compare(
        cand.with_columns(
            pl.col("start_date_a").alias("obs_date_a"), pl.col("start_date_b").alias("obs_date_b")
        ),
        "_a",
        "_b",
    )

    return cand


def _price_ok() -> pl.Expr:
    """The new line opens near the old line's last close with similar dollar volume, on the
    very next trading day."""
    return (
        (pl.col("gap") == 1)
        & (
            (pl.col("first_open_b") / pl.col("last_close_a")).log().abs()
            < math.log(1 + PRICE_CONT_TOL)
        )
        & ((pl.col("head_dv_b") / pl.col("tail_dv_a")).log().abs() < math.log(PRICE_CONT_DV))
        & (pl.col("n_bars_a") >= SIDELINE_BARS)
        & (pl.col("n_bars_b") >= 5)
    ).fill_null(False)


def price_continuity_starts(seg: pl.DataFrame, max_di: int) -> pl.DataFrame:
    """(ticker, date) of every segment start that price continuity could link into: the
    listings whose ticker details ``find_links`` needs."""
    return (
        _link_candidates(seg, max_di)
        .filter(_price_ok())
        .select(pl.col("ticker_b").alias("ticker"), pl.col("start_date_b").alias("date"))
        .unique()
        .sort("ticker", "date")
    )


def find_links(
    seg: pl.DataFrame,
    max_di: int,
    exd_pairs: pl.DataFrame,
    interleaved: pl.DataFrame | None = None,
    listings: pl.DataFrame | None = None,
    cuts: pl.DataFrame | None = None,
    manual: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Link segments into chains. ``exd_pairs`` (exd_seg_id, parent_seg_id) are ex-distribution
    lines and their parents: the parent continues wherever the ex-distribution line continues
    (KFT -> MDLZ, via MDLZV), and the ex-distribution line itself gets no successor.
    ``interleaved`` (seg_id_a, seg_id_b) are links that must be made (see
    ``interleaved_links``). ``listings`` (ticker, date, list_date) from Massive's ticker
    details tell a new listing from a renamed company: price continuity never links into a
    new listing (Bankrate was taken private the day before Apellis listed at the same
    price). ``cuts`` (ticker, date, prev_ticker; ``breaks_table``) are identity breaks: no
    link into the segment starting there, none out of the old line's segment that ends just
    before. No link joins a common stock to a segment of another security type (a preferred,
    a fund, a unit, an ADR: ``type_conflict``) on any evidence but the FIGI. ``manual``
    (seg_id_a, seg_id_b; ``manual_links``) are made whatever the rest says."""
    cand = _link_candidates(seg, max_di)

    def eq(c: str) -> pl.Expr:
        return (pl.col(f"{c}_a") == pl.col(f"{c}_b")).fill_null(False)

    def ne(c: str) -> pl.Expr:
        return (pl.col(f"{c}_a") != pl.col(f"{c}_b")).fill_null(False)

    # Price continuity: only trusted when the pair is unambiguous, and never into a new listing.
    price_ok = _price_ok()
    if listings is not None and listings.height:
        cand = cand.join(
            listings.select(
                pl.col("ticker").alias("ticker_b"),
                pl.col("date").alias("start_date_b"),
                "list_date",
            ),
            on=["ticker_b", "start_date_b"],
            how="left",
        )
        new_listing = (
            (pl.col("list_date") - pl.col("start_date_b")).dt.total_days().abs() <= NEW_LISTING_DAYS
        ).fill_null(False)
        price_ok = price_ok & ~new_listing
    cand = cand.with_columns(price_ok.alias("price_ok")).with_columns(
        (
            pl.col("price_ok")
            & (pl.col("price_ok").sum().over("seg_id_a") == 1)
            & (pl.col("price_ok").sum().over("seg_id_b") == 1)
        ).alias("price_cont")
    )
    conflict = ne("composite_figi") | (ne("cik") & ~pl.col("name_sim").fill_null(False))
    evidence = (
        pl.col("ev_match").cast(pl.Int32) * 8
        + eq("composite_figi").cast(pl.Int32) * 8
        + eq("cik").cast(pl.Int32) * 6
        + pl.col("name_sim").fill_null(False).cast(pl.Int32) * 2
        + pl.col("price_cont").cast(pl.Int32) * 3
        - pl.col("gap") * 0.5
    )
    # A short side line (when-issued, ex-distribution, units) loses to a real history.
    score = evidence - (pl.col("n_bars_a") < SIDELINE_BARS).cast(pl.Int32) * 12
    reason = (
        pl.when(pl.col("ev_match"))
        .then(pl.lit("figi_event"))
        .when(eq("composite_figi"))
        .then(pl.lit("same_figi"))
        .when(eq("cik"))
        .then(pl.lit("same_cik"))
        .when(pl.col("name_sim").fill_null(False))
        .then(pl.lit("name_match"))
        .otherwise(pl.lit("price_continuity"))
    )
    cand = cand.with_columns(
        evidence.alias("evidence"),
        score.alias("score"),
        reason.alias("link_reason"),
        conflict.alias("conflict"),
    )

    # Ex-distribution lines: the parent inherits the line's best successor; the line gets none.
    forced = (
        cand.filter((pl.col("evidence") >= 1.5) & ~pl.col("conflict"))
        .join(exd_pairs, left_on="seg_id_a", right_on="exd_seg_id")
        .sort(["evidence", "seg_id_b"], descending=[True, False])
        .unique("seg_id_a", keep="first", maintain_order=True)
        .join(
            seg.select(pl.col("seg_id").alias("parent_seg_id"), pl.col("end_di").alias("p_end_di")),
            on="parent_seg_id",
        )
        # Only when the parent itself stops trading right before the successor starts.
        # (join_di is segment b's start_di; the join consumed start_di_b.)
        .filter((pl.col("join_di") - pl.col("p_end_di")).is_between(1, LINK_MAX_GAP))
        .select(
            pl.col("parent_seg_id").alias("seg_id_a"),
            "seg_id_b",
            pl.lit(1000.0).alias("score"),
            pl.lit(float("inf")).alias("tail_dv_a"),
            pl.lit("ex_distribution").alias("link_reason"),
        )
    )
    cand = cand.filter(
        (pl.col("score") >= 1.5)
        # A hard identity conflict needs an event or unambiguous price continuity.
        & (pl.col("ev_match") | pl.col("price_cont") | ~pl.col("conflict"))
        & ~pl.col("seg_id_a").is_in(exd_pairs["exd_seg_id"].implode())
    ).select(
        "seg_id_a",
        "seg_id_b",
        pl.col("score").cast(pl.Float64),
        pl.col("tail_dv_a").cast(pl.Float64).fill_null(0.0),
        "link_reason",
    )
    # A total order, so equal scores resolve the same way on every run: the busier
    # predecessor wins (a stock over its own warrant or unit line), then segment order.
    if interleaved is not None and interleaved.height:
        forced = pl.concat(
            [
                forced.cast(cand.schema),
                interleaved.select(
                    "seg_id_a",
                    "seg_id_b",
                    pl.lit(1000.0).alias("score"),
                    pl.lit(float("inf")).alias("tail_dv_a"),
                    pl.lit("interleaved").alias("link_reason"),
                ).cast(cand.schema),
            ]
        )
    cand = pl.concat([forced.cast(cand.schema), cand])
    # No link between a common stock and a fund, preferred, unit, warrant, right or ADR,
    # whatever the evidence but the FIGI (a preferred has the common's CIK); hand links are
    # made anyway.
    types = segment_types(seg).select("seg_id", "seg_type", "seg_type_source")
    cand = cand.join(
        types.rename({c: f"{c}_a" for c in types.columns}), on="seg_id_a", how="left"
    ).join(types.rename({c: f"{c}_b" for c in types.columns}), on="seg_id_b", how="left")
    refuse = type_conflict() & ~pl.col("link_reason").is_in(FIGI_LINKS)
    mixed = cand.filter(refuse)
    if mixed.height:
        log.info("identity: %d link candidates between a common stock and another type "
                 "dropped (%d segments)", mixed.height, mixed["seg_id_a"].n_unique())  # fmt: skip
    cand = cand.filter(~refuse).drop(
        "seg_type_a", "seg_type_source_a", "seg_type_b", "seg_type_source_b"
    )
    if cuts is not None and cuts.height:
        no_in, no_out = cut_segments(seg, cuts)
        cand = cand.filter(
            ~pl.col("seg_id_b").is_in(no_in.implode()) & ~pl.col("seg_id_a").is_in(no_out.implode())
        )
    if manual is not None and manual.height:
        cand = pl.concat(
            [
                manual.select(
                    "seg_id_a",
                    "seg_id_b",
                    pl.lit(2000.0).alias("score"),
                    pl.lit(float("inf")).alias("tail_dv_a"),
                    pl.col("link_reason")
                    if "link_reason" in manual.columns
                    else pl.lit("manual").alias("link_reason"),
                ).cast(cand.schema),
                cand,
            ]
        )
    cand = cand.sort(
        ["score", "tail_dv_a", "seg_id_a", "seg_id_b"], descending=[True, True, False, False]
    )

    used_a: set[int] = set()
    used_b: set[int] = set()
    picked = []
    for sa, sb, why in cand.select("seg_id_a", "seg_id_b", "link_reason").iter_rows():
        if sa in used_a or sb in used_b:
            continue
        used_a.add(sa)
        used_b.add(sb)
        picked.append((sa, sb, why))
    links = pl.DataFrame(
        picked,
        schema={"prev_seg": pl.UInt32, "seg_id": pl.UInt32, "link_reason": pl.String},
        orient="row",
    )
    log.info(
        "identity: %d links\n%s",
        links.height,
        links.group_by("link_reason").len().sort("len", descending=True),
    )
    return links


def cut_segments(seg: pl.DataFrame, cuts: pl.DataFrame) -> tuple[pl.Series, pl.Series]:
    """(segments that start at a cut: no predecessor, segments of the old line that end in
    the ``LINK_MAX_GAP`` sessions before it: no successor) for ``cuts`` (ticker, date,
    prev_ticker). Hand links (``MANUAL_LINKS``, ``PARENT_LINKS``) are made regardless."""
    into = seg.join(
        cuts.select("ticker", pl.col("date").alias("start_date"), "prev_ticker"),
        on=["ticker", "start_date"],
    ).select("seg_id", pl.col("start_di").cast(pl.Int64).alias("cut_di"), "prev_ticker")
    out = (
        seg.select("seg_id", pl.col("ticker").alias("prev_ticker"), pl.col("end_di").cast(pl.Int64))
        .join(into.select("cut_di", "prev_ticker"), on="prev_ticker")
        .filter((pl.col("cut_di") - pl.col("end_di")).is_between(1, LINK_MAX_GAP))
    )
    return into["seg_id"].unique(), out["seg_id"].unique()


def manual_links(seg: pl.DataFrame) -> pl.DataFrame:
    """``MANUAL_LINKS`` and ``PARENT_LINKS`` as (seg_id_a, seg_id_b, link_reason): "manual"
    or "spinoff_parent" (whose link bar ``prices`` leaves unvalued)."""
    rows = [(*r[:4], "manual") for r in MANUAL_LINKS] + [
        (*r[:4], "spinoff_parent") for r in PARENT_LINKS
    ]
    m = pl.DataFrame(
        [(a, date.fromisoformat(da), b, date.fromisoformat(db), why) for a, da, b, db, why in rows],
        schema={
            "ticker_a": pl.String,
            "end_a": pl.Date,
            "ticker_b": pl.String,
            "start_b": pl.Date,
            "link_reason": pl.String,
        },
        orient="row",
    )
    k = seg.select("seg_id", "ticker", "start_date", "end_date")
    out = m.join(
        k.select(pl.col("seg_id").alias("seg_id_a"), pl.col("ticker").alias("ticker_a"),
                 pl.col("end_date").alias("end_a")),
        on=["ticker_a", "end_a"],
    ).join(
        k.select(pl.col("seg_id").alias("seg_id_b"), pl.col("ticker").alias("ticker_b"),
                 pl.col("start_date").alias("start_b")),
        on=["ticker_b", "start_b"],
    )  # fmt: skip
    if out.height < m.height:
        miss = m.join(out, on=["ticker_a", "end_a", "ticker_b", "start_b"], how="anti")
        log.warning("identity: manual links without matching segments: %s", miss.rows())
    return out.select("seg_id_a", "seg_id_b", "link_reason")


# --------------------------------------------------------------------------- step 3: master


def assign_securities(seg: pl.DataFrame, links: pl.DataFrame) -> pl.DataFrame:
    nxt = dict(zip(links["prev_seg"].to_list(), links["seg_id"].to_list(), strict=True))
    has_prev = set(links["seg_id"].to_list())
    info = {r[0]: (r[1], r[2]) for r in seg.select("seg_id", "ticker", "start_date").iter_rows()}
    sec_of: dict[int, str] = {}
    order_of: dict[int, int] = {}
    for head in info:
        if head in has_prev:
            continue
        t, d = info[head]
        sid = f"{t}@{d.isoformat()}"
        cur, k = head, 0
        while cur is not None:
            sec_of[cur] = sid
            order_of[cur] = k
            cur, k = nxt.get(cur), k + 1
    assert len(sec_of) == seg.height, "every segment must belong to exactly one security"
    m = pl.DataFrame(
        {
            "seg_id": list(sec_of),
            "security_id": list(sec_of.values()),
            "seg_order": [order_of[s] for s in sec_of],
        },
        schema={"seg_id": pl.UInt32, "security_id": pl.String, "seg_order": pl.Int32},
    )
    return seg.join(m, on="seg_id").join(
        links.select("seg_id", "link_reason"), on="seg_id", how="left"
    )


EX_DISTRIBUTION = r"(?i)EX[- ]?DISTRIB"
# Words that mark the line itself, dropped before comparing its name with the parent's.
_EXD_WORDS = re.compile(
    r"(?i)\bEX[- ]?DIST\w*|\bW\.?\s?I\.?(?=\W|$)|\bWHEN[- ]?ISSUED\b|\bSPIN[- ]?OFF\b"
    r"|\bCOM(?:MON)?\b|\bSTK\b|\bSTOCK\b|\bSHARES\b"
)


def exdist_parents(bars: pl.DataFrame, seg: pl.DataFrame) -> pl.DataFrame:
    """Pair each ex-distribution line with its regular-way parent.

    Before a spinoff, the parent can trade both regular-way (with the right to the spun-off
    shares) and "ex-distribution" (without it) under a separate symbol, e.g. KFT and MDLZV in
    2012. On their last common day e, parent_close / ex_distribution_close is the value of the
    distribution per parent share, expressed as a price factor.

    A parent qualifies by CIK, by name, by ticker (the line's ticker is the parent's plus a
    ``V``/``w``/``VV``/``IV`` suffix: DISw for DIS, ADPVV for ADP, HONIV for HON), or weakly
    by a ticker prefix (PNKZV for PNK). Weak pairs need stronger price confirmation in
    ``spinoff_adjustments``. A bare prefix is not enough: unnamed ``...V`` lines are often the
    spun-off company's own when-issued shares (LITEV, SNDKV), and one-letter parents (C, L, T)
    prefix everything.

    Returns (exd_seg_id, parent_seg_id, e, factor, exd_ticker, p_ticker, strong).
    """
    schema = {
        "exd_seg_id": pl.UInt32,
        "parent_seg_id": pl.UInt32,
        "e": pl.Date,
        "factor": pl.Float64,
        "exd_ticker": pl.String,
        "p_ticker": pl.String,
        "strong": pl.Boolean,
    }
    is_exd = (pl.col("n_bars") < SIDELINE_BARS) & (
        pl.col("name").str.contains(EX_DISTRIBUTION).fill_null(False)
        # Unnamed lines: NYSE marks ex-distribution trading with a trailing V (MIDDV, HONIV).
        | (pl.col("name").is_null() & pl.col("ticker").str.contains(r"^[A-Z]{3,5}V$"))
    )
    exd = seg.filter(is_exd).select(
        pl.col("seg_id").alias("exd_seg_id"),
        pl.col("ticker").alias("exd_ticker"),
        pl.col("end_date").alias("e"),
        pl.col("last_close").alias("exd_close"),
        pl.col("cik").alias("exd_cik"),
        pl.col("name").alias("exd_name"),
    )
    if exd.is_empty():
        return pl.DataFrame(schema=schema)
    parents = seg.filter(pl.col("n_bars") >= SIDELINE_BARS).select(
        pl.col("seg_id").alias("parent_seg_id"),
        pl.col("ticker").alias("p_ticker"),
        "start_date",
        "end_date",
        pl.col("cik").alias("p_cik"),
        pl.col("name").alias("p_name"),
    )
    cand = exd.join(parents, how="cross").filter(
        (pl.col("start_date") <= pl.col("e"))
        & (pl.col("end_date") >= pl.col("e"))
        & (pl.col("p_ticker") != pl.col("exd_ticker"))
    )
    tok = {
        n: names.name_tokens(_EXD_WORDS.sub(" ", n) if n else n)
        for n in set(cand["exd_name"].to_list() + cand["p_name"].to_list())
    }

    def jacc(a: str | None, b: str | None) -> float:
        ta, tb = tok.get(a, frozenset()), tok.get(b, frozenset())
        return len(ta & tb) / len(ta | tb) if ta and tb else 0.0

    cand = (
        cand.with_columns(
            pl.Series(
                "name_score",
                [jacc(a, b) for a, b in cand.select("exd_name", "p_name").rows()],
                dtype=pl.Float64,
            ),
            (pl.col("exd_cik") == pl.col("p_cik")).fill_null(False).alias("cik_eq"),
            (
                (pl.col("exd_ticker").str.replace(r"(?:V|w)$", "") == pl.col("p_ticker"))
                | (pl.col("exd_ticker").str.replace(r"(?:VV|IV)$", "") == pl.col("p_ticker"))
            ).alias("base_eq"),
            pl.col("exd_ticker").str.starts_with(pl.col("p_ticker")).alias("prefix"),
        )
        .with_columns(
            (pl.col("cik_eq") | pl.col("base_eq") | (pl.col("name_score") >= 0.5)).alias("strong")
        )
        .filter(pl.col("strong") | pl.col("prefix"))
    )
    pclose = bars.select(
        pl.col("ticker").alias("p_ticker"),
        pl.col("date").alias("e"),
        pl.col("close").alias("p_close"),
    )
    cand = (
        cand.join(pclose, on=["p_ticker", "e"], how="inner")
        .with_columns((pl.col("p_close") / pl.col("exd_close")).alias("factor"))
        .filter(pl.col("factor").is_between(SPINOFF_MIN, SPINOFF_MAX))
    )
    best = cand.sort(
        ["strong", "cik_eq", "base_eq", "name_score", "factor", "parent_seg_id"],
        descending=[True, True, True, True, False, False],
    ).unique("exd_seg_id", keep="first", maintain_order=True)
    log.info("identity: %d ex-distribution lines, %d paired with a parent", exd.height, best.height)
    return best.select(list(schema)).cast(schema)


def spinoff_adjustments(
    bars: pl.DataFrame, segs: pl.DataFrame, exd_pairs: pl.DataFrame, split_days: pl.DataFrame
) -> pl.DataFrame:
    """Turn ex-distribution pairs into price factors on the parent security, unless Massive
    already records a split/spinoff there.

    The factor goes on the parent's first bar after e whose own drop, prev_close / close,
    agrees with it (``SPINOFF_PRICE_TOL``). A large factor may land up to ``SPINOFF_WINDOW``
    bars later: the ex-distribution line sometimes stops a few sessions before the parent goes
    ex (TXI in 2005, MIDD in 2026). A pair whose
    factor matches no drop is dropped: either the pairing or the line's prices are wrong, and
    a factor where the price did not move would invent a return."""
    schema = {
        "security_id": pl.String,
        "date": pl.Date,
        "factor": pl.Float64,
        "source": pl.String,
        "detail": pl.String,
    }
    if exd_pairs.is_empty():
        return pl.DataFrame(schema=schema)
    best = exd_pairs.join(
        segs.select(pl.col("seg_id").alias("parent_seg_id"), "security_id"), on="parent_seg_id"
    )
    sec_bars = (
        segs.filter(pl.col("security_id").is_in(best["security_id"].implode()))
        .select("security_id", "ticker", "start_date", "end_date")
        .join(bars.select("ticker", "date", "close"), on="ticker")
        .filter(pl.col("date").is_between(pl.col("start_date"), pl.col("end_date")))
        .sort("security_id", "date")
        .with_columns(pl.col("close").shift(1).over("security_id").alias("prev_close"))
        .select("security_id", "ticker", "date", "close", "prev_close")
    )
    cand = (
        best.select("security_id", "e", "factor", "exd_ticker", "p_ticker", "strong")
        .join(sec_bars, on="security_id")
        .filter(pl.col("date") > pl.col("e"))
        .sort("security_id", "e", "exd_ticker", "date")
        .with_columns(pl.int_range(pl.len()).over("security_id", "e", "exd_ticker").alias("k"))
        .filter(pl.col("k") < SPINOFF_WINDOW)
        .with_columns(
            (pl.col("prev_close") / pl.col("close") / pl.col("factor")).log().abs().alias("dev")
        )
    )
    clear = pl.col("factor") >= SPINOFF_CLEAR_MIN
    confirmed = (
        pl.when(pl.col("strong"))
        .then((pl.col("dev") <= SPINOFF_PRICE_TOL) & ((pl.col("k") == 0) | clear))
        # A prefix pair must match closely, on the first bar.
        .otherwise((pl.col("k") == 0) & (pl.col("dev") <= SPINOFF_PREFIX_TOL) & clear)
    )
    # Two ex-distribution lines for one parent and day: the first by ticker that is confirmed.
    eff = (
        cand.filter(confirmed.fill_null(False))
        .group_by("security_id", "e", maintain_order=True)
        .first()
    )
    rejected = (
        cand.join(eff.select("security_id", "e"), on=["security_id", "e"], how="anti")
        .group_by("security_id", "e", "exd_ticker", "p_ticker", "factor")
        .agg(pl.col("dev").min())
        .sort("e", "security_id", "exd_ticker")
    )
    for r in rejected.iter_rows(named=True):
        log.debug(
            "identity: spinoff %s / %s on %s rejected: factor %.3f, closest price drop off by %.3f",
            r["p_ticker"], r["exd_ticker"], r["e"], r["factor"], r["dev"] or float("nan"),
        )  # fmt: skip
    # Skip when Massive already has a split/spinoff record near the effective bar.
    near_split = (
        eff.join(split_days.rename({"date": "split_date"}), on="ticker")
        .filter((pl.col("split_date") - pl.col("date")).dt.total_days().abs() <= 3)
        .select("security_id", "date")
        .unique()
    )
    eff = eff.join(near_split, on=["security_id", "date"], how="anti")
    out = eff.select(
        "security_id",
        "date",
        "factor",
        pl.lit("ex_distribution").alias("source"),
        pl.format("{} / {} on {}", "p_ticker", "exd_ticker", "e").alias("detail"),
    )
    log.info(
        "identity: %d spinoff factors from ex-distribution lines (%d rejected on price)",
        out.height,
        rejected.height,
    )
    return out.cast(schema)


def _infer_type(row: dict) -> tuple[str, str]:
    t_rel, t_any, name, ticker = row["type_reliable"], row["type_any"], row["name"], row["ticker"]
    if names.is_test_ticker(ticker):
        return "TEST", "ticker_pattern"
    from_name = names.type_from_name(name)
    if t_rel:
        # A few delisted ADRs carry a CS label in the 2016 snapshots; an explicit
        # "ADR"/"ADS" in the name wins.
        if t_rel == "CS" and from_name == "ADRC":
            return "ADRC", "name_pattern_over_cs"
        return t_rel, "snapshot_2016+"
    if t_any and t_any != "INDEX":
        # Old CS labels are fine, but old records label many funds/ADRs poorly.
        if t_any == "CS" and from_name in ("ETF", "ETN", "ADRC"):
            return from_name, "name_pattern"
        return t_any, "snapshot_pre2016"
    if t_any == "INDEX":
        return "ETF", "snapshot_index_label"
    if from_name:
        return from_name, "name_pattern"
    if name:
        return "CS", "default_named"
    return "UNKNOWN", "none"


# Security types that are never the same line as a common stock: a preferred, unit, warrant,
# right or note is at best another security of the same issuer (a preferred shares the
# common's CIK), a fund or an ETF is not a company, and an ADR is a receipt for a foreign
# company's shares, not a US common. ``find_links`` makes no link between a CS segment and one
# of these (``type_conflict``) unless the composite FIGI says they are one security
# (``FIGI_LINKS``: Massive's type flips on a FIGI, TOTAL's ADR typed CS as TotalEnergies).
# Before 2026-12-18 it made such links, which typed real stocks by their successor's type and
# kept them out of the universe for their whole history (BancorpSouth into a Cadence
# preferred, Nielsen into Rentokil's ADR, Harsco into an ETF that took NVRI's ticker in 2026).
HARD_NOT_COMMON = ("PFD", "SP", "WARRANT", "RIGHT", "UNIT", "BOND", "LT", "TEST")
# Types Massive's labels before ``RELIABLE_TYPE_FROM`` confuse with common stock, both ways:
# ADRs and closed-end funds labelled CS (Matsushita's ADR, CS until 2008, ran on as
# Panasonic's; Nuveen funds typed CS until 2014 and FUND after a merger), and companies
# labelled ETF (R&B Inc, renamed Dorman Products in 2006; Astrotech). Between CS and these,
# only a type from 2016 on, or from the name, is evidence (``SOFT_EVIDENCE``).
SOFT_NOT_COMMON = (
    "ADRC", "ADRP", "ADRR", "ADRW", "GDR", "NYRS", "FUND", "ETF", "ETN", "ETV", "ETS", "INDEX",
    "BASKET",
)  # fmt: skip
NOT_COMMON_TYPES = HARD_NOT_COMMON + SOFT_NOT_COMMON
# ``_infer_type`` sources that are a guess, not evidence: no type and no telling name.
WEAK_TYPE_SOURCES = ("default_named", "none")
RELIABLE_TYPE_SOURCE = "snapshot_2016+"
SOFT_EVIDENCE = (RELIABLE_TYPE_SOURCE, "name_pattern", "name_pattern_over_cs")
# Links made on the composite FIGI: one security by Massive's own key, whatever its types say.
FIGI_LINKS = ("same_figi", "figi_event")


def segment_types(seg: pl.DataFrame) -> pl.DataFrame:
    """``seg`` with ``seg_type`` and ``seg_type_source``: ``_infer_type`` of each segment from
    its own observations (``type_reliable``, ``type_any``, ``name``; a column ``seg`` lacks
    counts as null), not the line's last one as in the master."""
    cols = ["type_reliable", "type_any", "name", "ticker"]
    s = seg.with_columns(
        [pl.lit(None, dtype=pl.String).alias(c) for c in cols if c not in seg.columns]
    )
    keys = s.select(cols).unique()
    inferred = [_infer_type(r) for r in keys.iter_rows(named=True)]
    keys = keys.with_columns(
        pl.Series("seg_type", [t for t, _ in inferred], dtype=pl.String),
        pl.Series("seg_type_source", [w for _, w in inferred], dtype=pl.String),
    )
    out = s.join(keys, on=cols, how="left", nulls_equal=True)
    return out.drop([c for c in cols if c not in seg.columns])


def type_conflict(a: str = "_a", b: str = "_b") -> pl.Expr:
    """Two segments (``seg_type{a}``/``seg_type_source{a}`` and the same with ``b``) cannot be
    one security: one is a common stock and the other a type in ``HARD_NOT_COMMON``, both
    typed on evidence (not ``WEAK_TYPE_SOURCES``), or in ``SOFT_NOT_COMMON``, the common
    stock typed from 2016 on (``RELIABLE_TYPE_SOURCE``) and the other from 2016 on or by its
    name (``SOFT_EVIDENCE``). The caller exempts ``FIGI_LINKS``."""

    def one_way(c: str, o: str) -> pl.Expr:
        cs = pl.col(f"seg_type{c}") == "CS"
        other = pl.col(f"seg_type{o}")
        soft = (
            other.is_in(SOFT_NOT_COMMON)
            & (pl.col(f"seg_type_source{c}") == RELIABLE_TYPE_SOURCE)
            & pl.col(f"seg_type_source{o}").is_in(SOFT_EVIDENCE)
        )
        return cs & (other.is_in(HARD_NOT_COMMON) | soft)

    known = ~pl.col(f"seg_type_source{a}").is_in(WEAK_TYPE_SOURCES) & ~pl.col(
        f"seg_type_source{b}"
    ).is_in(WEAK_TYPE_SOURCES)
    return (known & (one_way(a, b) | one_way(b, a))).fill_null(False)


def pit_types(tmap: pl.DataFrame, master: pl.DataFrame | None = None) -> pl.DataFrame:
    """(security_id, ticker, start_date, end_date, seg_type): the type of each segment of the
    ticker map, the point-in-time type of the line while that segment trades (the universe's
    type rule). A segment typed on no evidence at all (``_infer_type`` source "none": no
    observation, as in a few weeks under a temporary ticker) takes the type of the line's
    previous segment, else of its next one, else the master's. A segment whose CS or
    ``SOFT_NOT_COMMON`` type is not ``SOFT_EVIDENCE`` (a label from before 2016, or a guess)
    takes the master's type where that is CS or soft too, as all segments did before
    (2026-12-18): Matsushita's ADR, labelled CS until 2008, stays an ADR like Panasonic's;
    R&B, labelled ETF until 2006, a common stock like Dorman. ``find_links`` keeps such lines
    whole."""
    order = "seg_order" if "seg_order" in tmap.columns else "start_date"
    t = segment_types(tmap).sort("security_id", order)
    t = t.with_columns(
        pl.when(pl.col("seg_type_source") == "none").then(None).otherwise(pl.col("seg_type"))
        .alias("seg_type")
    ).with_columns(
        pl.col("seg_type").forward_fill().backward_fill().over("security_id")
    )  # fmt: skip
    if master is not None:
        mt = pl.col("_mt")
        soft = ("CS", *SOFT_NOT_COMMON)
        unreliable = pl.col("seg_type").is_in(soft) & ~pl.col("seg_type_source").is_in(
            SOFT_EVIDENCE
        )
        t = t.join(
            master.select("security_id", pl.col("type").alias("_mt")), on="security_id", how="left"
        ).with_columns(
            pl.when(unreliable.fill_null(False) & mt.is_in(soft).fill_null(False))
            .then(mt)
            .otherwise(pl.coalesce("seg_type", "_mt"))
            .alias("seg_type")
        )
    return t.select(
        "security_id", "ticker", "start_date", "end_date", pl.col("seg_type").fill_null("UNKNOWN")
    )


def build_master(segs: pl.DataFrame, data_end: date) -> pl.DataFrame:
    s = segs.sort("security_id", "seg_order")
    master = s.group_by("security_id", maintain_order=True).agg(
        pl.col("ticker").last().alias("ticker"),
        pl.col("ticker").alias("tickers"),
        pl.col("start_date").min().alias("first_date"),
        pl.col("end_date").max().alias("last_date"),
        pl.col("n_bars").sum().alias("n_bars"),
        *[
            pl.col(c).drop_nulls().last().alias(c)
            for c in [
                "name",
                "cik",
                "composite_figi",
                "share_class_figi",
                "primary_exchange",
                "type_reliable",
                "type_any",
            ]
        ],
    )
    inferred = [
        _infer_type(r)
        for r in master.select("type_reliable", "type_any", "name", "ticker").iter_rows(named=True)
    ]
    master = master.with_columns(
        pl.Series("type", [t for t, _ in inferred]),
        pl.Series("type_source", [s for _, s in inferred]),
        (pl.col("last_date") == data_end).alias("active"),
        pl.col("tickers")
        .list.eval(pl.element().str.contains(r"[a-z]"))
        .list.any()
        .alias("class_suffix"),
    ).drop("type_reliable", "type_any")
    return cik_overrides.apply(master)


def _add_breaks(breaks: pl.DataFrame, new: pl.DataFrame, reason: str) -> pl.DataFrame:
    return (
        pl.concat([breaks, new.select("ticker", "date", pl.lit(reason).alias("break_reason"))])
        .group_by("ticker", "date")
        .agg(pl.col("break_reason").sort().str.join("+"))
    )


def _segments(
    bars: pl.DataFrame,
    obs: pl.DataFrame,
    splits: pl.DataFrame,
    cuts: pl.DataFrame | None = None,
) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """(breaks, segments with identity, interleaved holes). ``cuts`` (ticker, date;
    ``breaks_table``) start a segment wherever they fall."""
    breaks = find_breaks(bars, obs, splits)
    if cuts is not None and cuts.height:
        miss = cuts.join(bars.select("ticker", "date"), on=["ticker", "date"], how="anti")
        if miss.height:
            log.warning("identity: breaks without a bar: %s", miss.rows())
        breaks = _add_breaks(breaks, cuts, "identity_break")
    seg = segment_identity(build_segments(bars, breaks), obs)
    inter = find_interleaved(bars, seg)
    if inter.height:
        breaks = _add_breaks(breaks, inter, "interleaved")
        seg = segment_identity(build_segments(bars, breaks), obs)
    return breaks, seg, inter


def _inputs() -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    cal = load_calendar()
    log.info("identity: loading bars")
    return cal, load_bar_keys(cal), load_observations(cal["date"].max()), load_split_days()


def listing_requests() -> pl.DataFrame:
    """(ticker, date) segment starts whose ticker details ``build`` uses (see find_links)."""
    cal, bars, obs, splits = _inputs()
    _, seg, _ = _segments(bars, obs, splits, breaks_table())
    return price_continuity_starts(seg, cal.height - 1)


def build() -> dict[str, int]:
    from veyra.ingest import details

    cal, bars, obs, splits = _inputs()
    data_end = cal["date"].max()
    max_di = cal.height - 1
    cuts = breaks_table()
    breaks, seg, inter = _segments(bars, obs, splits, cuts)
    listings = details.load_listings()
    if listings is None:
        log.warning("identity: no listing details; run `veyra ingest ticker-details`")
    exd_pairs = exdist_parents(bars, seg)
    links = find_links(
        seg, max_di, exd_pairs, interleaved_links(seg, inter), listings, cuts, manual_links(seg)
    )
    segs = assign_securities(seg, links)
    adjustments = spinoff_adjustments(bars, segs, exd_pairs, splits)
    del bars
    master = build_master(segs, data_end)

    tmap = segs.select(
        "security_id",
        "ticker",
        "start_date",
        "end_date",
        "n_bars",
        "seg_order",
        "break_reason",
        "link_reason",
        "name",
        "cik",
        "composite_figi",
        "type_reliable",
        "type_any",
        "n_obs",
    ).sort("security_id", "seg_order")
    write_parquet_atomic(tmap, TICKER_MAP_PATH)
    write_parquet_atomic(master, MASTER_PATH)
    write_parquet_atomic(adjustments, ADJUSTMENTS_PATH)
    return {
        "segments": tmap.height,
        "securities": master.height,
        "links": links.height,
        "breaks": breaks.height,
        "spinoff_factors": adjustments.height,
    }


def load_ticker_map() -> pl.DataFrame:
    return pl.read_parquet(TICKER_MAP_PATH)


def load_master() -> pl.DataFrame:
    return pl.read_parquet(MASTER_PATH)
