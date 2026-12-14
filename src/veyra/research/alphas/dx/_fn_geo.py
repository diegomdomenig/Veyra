"""Geographic revenue exposures from XBRL segment notes (helper of ``fn_geo``; not
auto-imported). Hand-written dictionary and regex rules, no LLM.

**Source.** ``data/clean/sec/fsds/segments.parquet`` (``veyra.sec.fsds``): axis
``Geographical``, item ``revenue``, annual (``qtrs == 4``), one dimension (``axis2`` null),
no consolidation marker (eliminations and reconciling items dropped), forms 10-K / 10-K/A /
10-KT. Each fiscal year (cik, period end) is taken from the first filing that reported it
(``known``, the 15:30-ET acceptance rule), so recast comparatives never leak backwards.

**Mapping** (:func:`classify`), in order:

1. dropped: eliminations, totals, corporate, operating-segment and reconciling members;
2. ISO-2 country codes and country names -> the country;
3. domestic: the US and its regions (unless the name excludes it: "excluding", "other
   than", "outside", "non", "other"), and NorthAmerica / Americas / UnitedStatesAndCanada
   (dominated by the US for our universe);
4. regions: Europe/EMEA (``EU``), Asia-Pacific (``APAC``), Asia (``ASIA``), Latin America
   (``LATAM``), Middle East / Africa (``MEA``), emerging (``EM``), developed (``DEV``);
5. everything else that names no place (NonUs, International, Foreign, Other..., Rest of
   world, "SegmentGeographicalGroupsOfCountriesGroupOne") -> ``FOREIGN`` (unknown abroad).

**Overlap.** Filers sometimes report an aggregate and its parts (NonUs and China; Europe and
Germany). When a generic-foreign amount is at least the sum of the specific foreign members it
is taken as their superset and only the remainder counts; likewise a region and the countries
in it. Shares are amounts over the sum of what is left (domestic included).

**Instruments.** ``ETF`` maps each class to country/region ETF weights (SG1, returns in excess
of SPY); ``FX`` maps each class to FRED H.10 currency series (SG2; foreign currency per dollar
is inverted so that up = the foreign currency strengthened).
"""

from __future__ import annotations

import re
from collections import defaultdict

import numpy as np
import polars as pl

from veyra import config

SEGMENTS = config.DATA_DIR / "clean" / "sec" / "fsds" / "segments.parquet"

EUROZONE = {"DE", "FR", "IT", "ES", "NL", "IE", "BE", "AT", "FI", "LU", "PT", "GR", "SK", "SI"}
EUROPE = EUROZONE | {"GB", "CH", "SE", "NO", "DK", "PL", "CZ", "HU", "RO", "BG", "RU", "TR", "UA"}
ASIA = {"JP", "CN", "HK", "TW", "KR", "SG", "IN", "MY", "TH", "PH", "ID", "VN", "MO"}
PACIFIC = {"AU", "NZ"}
LATAM = {"MX", "BR", "AR", "CL", "CO", "PE", "VE", "UY", "PY", "CR", "PA", "DO", "TT", "GY", "SR"}
MEA = {"IL", "ZA", "AE", "SA", "QA", "EG", "NG", "AO", "GH", "KE", "UG", "MA", "TN", "LY", "IQ",
       "JO", "OM", "KZ", "GQ", "CM", "CG", "SN", "MR"}  # fmt: skip
REGION_OF = (
    {c: "EU" for c in EUROPE} | {c: "ASIA" for c in ASIA} | {c: "APAC" for c in PACIFIC}
    | {c: "LATAM" for c in LATAM} | {c: "MEA" for c in MEA} | {"CA": "CA_"}
)  # fmt: skip
# regions that contain other regions' countries (for the overlap rule)
REGION_COUNTRIES = {
    "EU": EUROPE | MEA, "APAC": ASIA | PACIFIC, "ASIA": ASIA, "LATAM": LATAM, "MEA": MEA,
    "EM": LATAM | MEA | (ASIA - {"JP", "HK", "SG", "TW", "KR"}) | {"RU", "TR", "PL", "HU", "CZ"},
    "DEV": EUROPE | {"JP", "AU", "NZ", "HK", "SG", "CA"},
}  # fmt: skip
ISO = EUROPE | ASIA | PACIFIC | LATAM | MEA | {"CA", "BM", "KY", "BS", "XX", "KP"}

NAMES = {
    "canada": "CA", "unitedkingdom": "GB", "uk": "GB", "greatbritain": "GB", "japan": "JP",
    "china": "CN", "prc": "CN", "greaterchina": "CN", "chinahongkong": "CN",
    "chinaincludinghongkong": "CN", "germany": "DE", "france": "FR", "italy": "IT",
    "spain": "ES", "netherlands": "NL", "brazil": "BR", "mexico": "MX", "korea": "KR",
    "southkorea": "KR", "krw": "KR", "kp": "KR", "taiwan": "TW", "australia": "AU",
    "singapore": "SG", "india": "IN", "malaysia": "MY", "hongkong": "HK", "switzerland": "CH",
    "ireland": "IE", "belgium": "BE", "norway": "NO", "sweden": "SE", "denmark": "DK",
    "finland": "FI", "russia": "RU", "thailand": "TH", "philippines": "PH", "argentina": "AR",
    "venezuela": "VE", "israel": "IL", "southafrica": "ZA", "hungary": "HU",
    "czechrepublic": "CZ", "austria": "AT", "luxembourg": "LU", "qatar": "QA", "angola": "AO",
    "vietnam": "VN", "poland": "PL", "turkey": "TR", "indonesia": "ID", "chile": "CL",
    "colombia": "CO", "peru": "PE", "newzealand": "NZ", "australianewzealand": "AU",
    "australiaandnewzealand": "AU", "unitedkingdomandireland": "GB",
}  # fmt: skip

DROP = re.compile(
    r"elimin|intersegment|intercompany|^total$|totalfrom|^corporate|corporateand|reportable|"
    r"operatingsegment|creditderiv|unallocated|^segments$|^global$|globalandother|domesticplan|"
    r"tire$|mills$|fabrication|recycling|marketinganddistribution|^mci$"
)
DOMESTIC = re.compile(
    r"^us$|^usa$|unitedstates(?!.*(other|excl))|^us(operations|government)|^domestic|"
    r"geographicdistributiondomestic|^pr$|lower48|^midwest$|^west$|^east$|^north$|^atlantic$|"
    r"^northamerica$|^totalnorthamerica$|^americas$|^americassegment$|^totalamericas$|^america$|"
    r"westernhemisphere"
)
NOT_DOMESTIC = re.compile(r"excl|otherthan|outside|^non|other")
REGIONS = [
    ("LATAM", re.compile(r"latin|southamerica|centralandsouth|southandcentral|caribbean|"
                         r"americasexcl|americasother|otheramerica|americasforeign|otherthanus|"
                         r"canadaandlatin|canadaandmexico|mexicoandlatin|northandsouthamerica")),
    ("CA_", re.compile(r"northamerica(excl|other)|othernorthamerica|canadian")),
    ("EU", re.compile(r"europe|emea|^eme$|^eu$|westerneurope")),
    ("MEA", re.compile(r"middleeast|africa")),
    ("APAC", re.compile(r"asiapac|^apac|pacific|oceania|australasia|asiaandaustralia|asiaaustralia|"
                        r"eastasiaandaustralia|japanasiapacific|asianpacific")),
    ("ASIA", re.compile(r"asia")),
    ("EM", re.compile(r"emerging|developing")),
    ("DEV", re.compile(r"developed")),
]  # fmt: skip


def classify(member: str) -> str | None:
    """Class of a geographic member: ISO-2 country, ``DOM``, a region code, ``FOREIGN``, or
    None (dropped)."""
    m = member.removesuffix("Member").removesuffix("Domain")
    low = m.lower()
    if DROP.search(low):
        return None
    if m in ISO:
        return m
    if m == "US" or (DOMESTIC.search(low) and not NOT_DOMESTIC.search(low)):
        return "DOM"
    if low in NAMES:
        return NAMES[low]
    for code, rx in REGIONS:
        if rx.search(low):
            return code
    return "FOREIGN"


# ETF weights per class (SG1). India uses EPI (INDA starts 2012-02); Denmark, Austria,
# Finland and small European markets use VGK; small Asian markets AAXJ.
ETF = {
    "CA": {"EWC": 1}, "CA_": {"EWC": 1}, "MX": {"EWW": 1}, "BR": {"EWZ": 1}, "GB": {"EWU": 1},
    "DE": {"EWG": 1}, "FR": {"EWQ": 1}, "IT": {"EWI": 1}, "ES": {"EWP": 1}, "NL": {"EWN": 1},
    "CH": {"EWL": 1}, "SE": {"EWD": 1}, "IE": {"EIRL": 1}, "BE": {"EWK": 1}, "NO": {"NORW": 1},
    "PL": {"EPOL": 1}, "RU": {"RSX": 1}, "TR": {"TUR": 1}, "JP": {"EWJ": 1}, "CN": {"FXI": 1},
    "HK": {"EWH": 1}, "TW": {"EWT": 1}, "KR": {"EWY": 1}, "SG": {"EWS": 1}, "AU": {"EWA": 1},
    "NZ": {"ENZL": 1}, "IN": {"EPI": 1}, "MY": {"EWM": 1}, "TH": {"THD": 1}, "PH": {"EPHE": 1},
    "IL": {"EIS": 1}, "ZA": {"EZA": 1}, "CL": {"ECH": 1}, "AR": {"ARGT": 1},
    "EU": {"VGK": 1}, "APAC": {"AAXJ": 0.5, "EWJ": 0.3, "EWA": 0.2}, "ASIA": {"AAXJ": 0.7, "EWJ": 0.3},
    "LATAM": {"ILF": 1}, "MEA": {"EEM": 1}, "EM": {"EEM": 1}, "DEV": {"EFA": 1},
    "FOREIGN": {"ACWX": 1},
}  # fmt: skip
ETF_FALLBACK = {
    "EU": "VGK",
    "ASIA": "AAXJ",
    "APAC": "AAXJ",
    "LATAM": "ILF",
    "MEA": "EEM",
    "CA_": "EWC",
}

# FRED series per currency: (series id, sign) with sign +1 when the series is dollars per unit
FX_SERIES = {
    "EUR": ("DEXUSEU", 1), "GBP": ("DEXUSUK", 1), "AUD": ("DEXUSAL", 1), "CAD": ("DEXCAUS", -1),
    "CNY": ("DEXCHUS", -1), "JPY": ("DEXJPUS", -1), "KRW": ("DEXKOUS", -1),
    "MXN": ("DEXMXUS", -1), "BRL": ("DEXBZUS", -1), "CHF": ("DEXSZUS", -1),
    "AFE": ("DTWEXAFEGS", -1), "EME": ("DTWEXEMEGS", -1), "BROAD": ("DTWEXBGS", -1),
}  # fmt: skip
FX = {
    "CA": {"CAD": 1}, "CA_": {"CAD": 1}, "MX": {"MXN": 1}, "BR": {"BRL": 1}, "GB": {"GBP": 1},
    "JP": {"JPY": 1}, "CN": {"CNY": 1}, "HK": {}, "KR": {"KRW": 1}, "AU": {"AUD": 1},
    "NZ": {"AUD": 1}, "CH": {"CHF": 1},
    "EU": {"EUR": 1}, "APAC": {"EME": 0.5, "JPY": 0.3, "AUD": 0.2}, "ASIA": {"EME": 0.7, "JPY": 0.3},
    "LATAM": {"BRL": 0.5, "MXN": 0.5}, "MEA": {"EME": 1}, "EM": {"EME": 1}, "DEV": {"AFE": 1},
    "FOREIGN": {"BROAD": 1},
}  # fmt: skip
FX_FALLBACK = {
    "EU": "EUR",
    "ASIA": "EME",
    "APAC": "EME",
    "LATAM": "EME",
    "MEA": "EME",
    "CA_": "CAD",
}


def instrument_weights(cls: str, table: dict, fallback: dict) -> dict[str, float]:
    """Instrument weights of a class: its own entry, else (countries without one) the Euro
    for euro-area members (FX only), else its region's, else the generic foreign one."""
    if cls in table:
        return table[cls]
    if table is FX and cls in EUROZONE | {"SE", "NO", "DK", "PL", "CZ", "HU", "RO", "BG"}:
        return {"EUR": 1}
    reg = REGION_OF.get(cls)
    if reg in fallback:
        return table[fallback[reg]] if fallback[reg] in table else {fallback[reg]: 1}
    return table["FOREIGN"]


def resolve(amounts: dict[str, float]) -> dict[str, float]:
    """Removes double counting between aggregates and their parts (see module docstring);
    returns non-negative amounts by class."""
    a = {k: v for k, v in amounts.items() if v is not None and np.isfinite(v) and v > 0}
    # region vs its countries
    for reg, members in REGION_COUNTRIES.items():
        if reg in a:
            parts = sum(v for k, v in a.items() if k in members)
            if parts > 0 and a[reg] >= parts * 0.999:
                a[reg] -= parts
    # generic foreign vs every specific foreign class
    if "FOREIGN" in a:
        parts = sum(v for k, v in a.items() if k not in ("FOREIGN", "DOM"))
        if parts > 0 and a["FOREIGN"] >= parts * 0.999:
            a["FOREIGN"] -= parts
    return {k: v for k, v in a.items() if v > 0}


def exposures() -> pl.DataFrame:
    """One row per (cik, end) fiscal year: ``known`` (first filing), ``foreign`` (share of
    revenue abroad) and ``classes``/``shares`` (lists, every class with its revenue share)."""
    s = (
        pl.scan_parquet(SEGMENTS)
        .filter(
            (pl.col("axis") == "Geographical")
            & (pl.col("item") == "revenue")
            & (pl.col("qtrs") == 4)
            & pl.col("axis2").is_null()
            & pl.col("consolidation").is_null()
            & pl.col("form").is_in(["10-K", "10-K/A", "10-KT"])
            & pl.col("value").is_not_null()
        )  # fmt: skip
        .select("cik", "accn", "end", "member", "value", "known")
        .collect()
    )
    # first filing that reported each fiscal year
    first = (
        s.group_by("cik", "end", "accn").agg(pl.col("known").min())
        .sort("known", "accn").unique(["cik", "end"], keep="first", maintain_order=True)
    )  # fmt: skip
    s = s.join(
        first.select("cik", "end", "accn", pl.col("known").alias("k0")), on=["cik", "end", "accn"]
    )
    members = s["member"].unique().to_list()
    cls = {m: classify(m) for m in members}
    rows = []
    for (cik, end), g in s.group_by("cik", "end"):
        amounts: dict[str, float] = defaultdict(float)
        seen = set()
        for m, v in zip(g["member"].to_list(), g["value"].to_list(), strict=True):
            c = cls.get(m)
            if c is None or m in seen:
                continue
            seen.add(m)
            amounts[c] += v
        a = resolve(amounts)
        tot = sum(a.values())
        if tot <= 0:
            continue
        ks = sorted(a)
        rows.append(
            (cik, end, g["k0"][0], 1.0 - a.get("DOM", 0.0) / tot, ks, [a[k] / tot for k in ks])
        )
    return pl.DataFrame(
        rows, schema=["cik", "end", "known", "foreign", "classes", "shares"], orient="row"
    ).sort("cik", "end")
