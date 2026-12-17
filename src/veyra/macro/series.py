"""The curated macro series list: FRED ids, themes and the kind of known-date rule.

``kind`` is ``"release"`` for statistical releases (the value is known from its publication
date, from ALFRED's ``realtime_start``) and ``"close"`` for daily market observations (a
close, fixing or end-of-day rate for day *d* is never usable before the session after *d*,
whatever ``realtime_start`` says). The time of day of each release comes from its FRED release
(``veyra.macro.calendar.RELEASE_TIMES``); see ``veyra.macro.known`` for the rules.

Ids were checked against the FRED API on 2026-12-10; ``note`` records truncated histories,
discontinuations and other caveats found then.
"""

from __future__ import annotations

from typing import NamedTuple


class Series(NamedTuple):
    id: str
    theme: str
    kind: str  # "release" | "close"
    note: str = ""


def _s(theme: str, kind: str, *items: str | tuple[str, str]) -> list[Series]:
    out = []
    for it in items:
        sid, note = (it, "") if isinstance(it, str) else it
        out.append(Series(sid, theme, kind, note))
    return out


SERIES: list[Series] = [
    *_s(
        "inflation",
        "release",
        "CPIAUCSL",  # CPI-U all items, SA
        "CPIAUCNS",  # CPI-U all items, NSA (never revised except seasonal factors: none)
        "CPILFESL",  # core CPI
        "CPIENGSL",  # CPI energy
        "CPIUFDSL",  # CPI food
        "CUSR0000SAH1",  # CPI shelter
        "CUSR0000SASLE",  # CPI services less energy
        "MEDCPIM158SFRBCLE",  # Cleveland Fed median CPI
        "CORESTICKM159SFRBATL",  # Atlanta Fed sticky-price core CPI
        "PCEPI",
        "PCEPILFE",  # core PCE
        "PCETRIM12M159SFRBDAL",  # Dallas Fed trimmed-mean PCE, 12m
        "PPIFIS",  # PPI final demand (from 2009-11 under this id)
        "PPIACO",  # PPI all commodities
        "IR",  # import price index
        "CES0500000003",  # average hourly earnings, private
        "ECIALLCIV",  # employment cost index (quarterly)
        "GDPDEF",  # GDP deflator
    ),
    *_s(
        "inflation_expectations",
        "release",
        ("MICH", "UMich 1y expected inflation; FRED posts UMich with a delay (see realtime_start)"),
        "EXPINF1YR",  # Cleveland Fed model
        "EXPINF2YR",
        "EXPINF5YR",
        "EXPINF10YR",
        "EXPINF30YR",
    ),
    *_s(
        "inflation_expectations",
        "close",
        "T5YIE",  # 5y breakeven
        "T10YIE",
        "T5YIFR",  # 5y5y forward inflation expectation
    ),
    *_s(
        "rates",
        "close",
        "DGS1MO",
        "DGS3MO",
        "DGS6MO",
        "DGS1",
        "DGS2",
        "DGS3",
        "DGS5",
        "DGS7",
        "DGS10",
        "DGS20",
        "DGS30",
        "DFII5",  # real (TIPS) yields
        "DFII7",
        "DFII10",
        "DFII20",
        "DFII30",
        "DTB4WK",
        "DTB3",  # secondary-market bills
        "DTB6",
        "DTB1YR",
        "T10Y2Y",
        "T10Y3M",
        "DFF",  # effective fed funds (published next morning by NY Fed)
        ("SOFR", "starts 2018-04-03"),
        ("DFEDTARU", "target range upper bound, from 2008-12-16"),
        ("DFEDTARL", "target range lower bound, from 2008-12-16"),
        ("DFEDTAR", "single target, discontinued 2008-12-15"),
        ("IORB", "interest on reserve balances, from 2021-07-29"),
        "DPRIME",
        "DCPN3M",  # 3m AA nonfinancial commercial paper
        "DCPF3M",  # 3m AA financial commercial paper
        ("TEDRATE", "discontinued 2022-01 with LIBOR"),
    ),
    *_s(
        "rates",
        "release",
        "MORTGAGE30US",  # Freddie Mac PMMS, Thursdays 12:00 ET
        "MORTGAGE15US",
        "FEDFUNDS",  # monthly average
        "TB3MS",
        "GS10",
    ),
    *_s(
        "activity",
        "release",
        "GDPC1",  # real GDP
        "GDP",
        "A191RL1Q225SBEA",  # real GDP growth, SAAR
        "INDPRO",
        "IPMAN",
        "TCU",  # capacity utilisation
        "RSAFS",  # retail sales
        "RSXFS",  # retail sales ex food services
        "RRSFS",  # real retail sales
        "PCE",
        "PCEC96",  # real PCE
        "PI",
        "DSPIC96",
        "PSAVERT",
        "DGORDER",  # durable goods orders
        "NEWORDER",  # core capital goods orders
        "AMTMNO",  # manufacturers' new orders, total
        "HOUST",
        "PERMIT",
        "HSN1F",  # new home sales
        "TTLCONS",
        "BUSINV",
        "ISRATIO",
        "TOTALSA",  # light vehicle sales
        "UMCSENT",  # UMich sentiment (FRED delays it by about a month)
        "CFNAI",
        "CFNAIMA3",
        "USPHCI",  # Philadelphia Fed coincident index
        ("WEI", "NY Fed Weekly Economic Index, from 2008"),
        ("GDPNOW", "Atlanta Fed GDPNow; vintages only since FRED added it"),
        "PCENOW",
        ("USSLIND", "Philadelphia Fed leading index, discontinued 2020-02"),
        ("USALOLITONOSTSAM", "OECD CLI (normalised); FRED copy stops at 2024-01"),
        ("RECPROUSM156N", "smoothed recession probability (Chauvet-Piger)"),
        ("SAHMREALTIME", "real-time Sahm rule indicator"),
        ("USREC", "NBER recession dummy: dated long after the fact, use only as known"),
        "M2SL",
    ),
    *_s(
        "surveys",
        "release",
        # Philadelphia Fed Manufacturing Business Outlook Survey (third Thursday, 08:30 ET)
        "GACDFSA066MSFRBPHI",  # current general activity
        "NOCDFSA066MSFRBPHI",  # current new orders
        "GAFDFSA066MSFRBPHI",  # future general activity
        "PPCDFSA066MSFRBPHI",  # prices paid
        # NY Fed Empire State Manufacturing Survey (mid-month, 08:30 ET)
        "GACDISA066MSFRBNY",
        "NOCDISA066MSFRBNY",
        "GAFDISA066MSFRBNY",
        "PPCDISA066MSFRBNY",
        # Dallas Fed Texas Manufacturing Outlook Survey (last Monday, 10:30 ET), from 2004-06
        "BACTSAMFRBDAL",
        "VNWOSAMFRBDAL",
        "FBACTSAMFRBDAL",
        "PRMSAMFRBDAL",
    ),
    *_s(
        "labour",
        "release",
        "PAYEMS",
        "USPRIV",
        "MANEMP",
        "TEMPHELPS",
        "UNRATE",
        "U6RATE",
        "CIVPART",
        "EMRATIO",
        "AWHMAN",  # average weekly hours, manufacturing
        "ICSA",  # initial claims
        "CCSA",  # continuing claims
        "IC4WSA",
        "JTSJOL",  # JOLTS openings, from 2000-12
        "JTSQUR",
        ("ADPMNUSNERSA", "ADP private payrolls (new series), from 2010"),
    ),
    *_s(
        "credit",
        "close",
        ("BAMLH0A0HYM2", "ICE BofA HY OAS: FRED keeps only ~3 years (from 2023-12), vintages too"),
        ("BAMLC0A0CM", "ICE BofA IG OAS: truncated like the HY series"),
        ("BAMLC0A4CBBB", "ICE BofA BBB OAS: truncated"),
        ("BAMLH0A3HYC", "ICE BofA CCC OAS: truncated"),
        "DBAA",  # Moody's seasoned Baa yield: full history, the long credit proxy
        "DAAA",
        "BAA10Y",  # Baa minus 10y Treasury
        "AAA10Y",
    ),
    *_s(
        "credit",
        "release",
        "BAA",  # monthly averages
        "AAA",
        "DRTSCILM",  # SLOOS: net % tightening C&I loans to large firms (quarterly)
        "BUSLOANS",  # H.8 C&I loans
        "TOTCI",
    ),
    *_s(
        "financial_conditions",
        "release",
        "NFCI",  # Chicago Fed, Wednesdays 08:30 ET; revised every week
        "ANFCI",
        "NFCIRISK",
        "NFCICREDIT",
        "NFCILEVERAGE",
        ("STLFSI4", "St. Louis Fed Financial Stress Index v4 (history recomputed at each version)"),
        "KCFSI",  # Kansas City Fed financial stress (monthly)
        "WALCL",  # Fed total assets, H.4.1, Thursdays 16:30 ET
        "WRESBAL",
        "WTREGEN",  # Treasury General Account
        "RRPONTSYD",  # ON RRP take-up
        ("USEPUINDXD", "Baker-Bloom-Davis daily economic policy uncertainty"),
    ),
    *_s(
        "volatility",
        "close",
        "VIXCLS",
        "VXVCLS",  # 3m VIX
        ("VXNCLS", "Nasdaq-100 vol"),
        ("RVXCLS", "Russell 2000 vol"),
        "OVXCLS",  # crude oil ETF vol
        "GVZCLS",  # gold ETF vol
        ("EVZCLS", "EuroCurrency ETF vol"),
    ),
    *_s(
        "commodities",
        "close",
        "DCOILWTICO",
        "DCOILBRENTEU",
        "DHHNGSP",  # Henry Hub natural gas
        "DJFUELUSGULF",  # jet fuel
        "DGASNYH",  # NY Harbor gasoline
    ),
    *_s(
        "commodities",
        "release",
        "GASREGW",  # EIA retail gasoline, weekly (Mondays)
        "PCOPPUSDM",  # IMF copper, monthly
        "PALLFNFINDEXM",  # IMF all commodities index
        "PWHEAMTUSDM",
        "PNGASEUUSDM",  # European gas
        "WPU057303",  # PPI #2 diesel
    ),
    *_s(
        "fx",
        "close",
        # H.10 noon buying rates: published weekly (Mondays 16:15 ET), so realtime_start rules.
        ("DTWEXBGS", "broad trade-weighted dollar, from 2006"),
        "DTWEXAFEGS",
        "DTWEXEMEGS",
        ("DTWEXM", "major-currency dollar index, discontinued 2019-12"),
        "DEXUSEU",
        "DEXJPUS",
        "DEXUSUK",
        "DEXCAUS",
        "DEXSZUS",
        "DEXCHUS",
        "DEXMXUS",
        "DEXKOUS",
        "DEXBZUS",
        "DEXUSAL",
        # Added 2026-12-17 for converting NOK/SEK dividend records (veyra.clean.fx).
        "DEXNOUS",
        "DEXSDUS",
    ),
    *_s("fx", "release", "RBUSBIS", "NBUSBIS"),
]

BY_ID: dict[str, Series] = {s.id: s for s in SERIES}
assert len(BY_ID) == len(SERIES), "duplicate series id"
