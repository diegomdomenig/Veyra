"""Company-name normalisation and name-based heuristics."""

from __future__ import annotations

import re

# Words that carry no identity: legal forms, share-class words, listing noise.
_STOP = {
    "INC",
    "INCORPORATED",
    "CORP",
    "CORPORATION",
    "CO",
    "COMPANY",
    "LTD",
    "LIMITED",
    "PLC",
    "LLC",
    "LP",
    "L",
    "P",
    "SA",
    "NV",
    "AG",
    "SE",
    "HOLDINGS",
    "HOLDING",
    "HLDGS",
    "HLDG",
    "GROUP",
    "GRP",
    "THE",
    "CL",
    "CLASS",
    "COM",
    "COMMON",
    "STK",
    "STOCK",
    "SHS",
    "SHARES",
    "SH",
    "ORD",
    "ORDINARY",
    "NEW",
    "DE",
    "DEL",
    "DELAWARE",
    "A",
    "B",
    "C",
    "CAP",
    "CAPITAL",
    "PAR",
    "VALUE",
    "USD",
    "REIT",
    "TR",
    "TRUST",
    "FUND",
    "FD",
    "ETF",
    "SPON",
    "SPONSORED",
    "ADR",
    "ADS",
    "AMERICAN",
    "DEPOSITARY",
    "DEPOSITORY",
    "RECEIPTS",
    "REPRESENTING",
    "RPTNG",
    "INTL",
    "INTERNATIONAL",
    "N",
    "V",
    "AND",
    "OF",
    "&",
}
_NON_WORD = re.compile(r"[^A-Z0-9 ]+")


def name_tokens(name: str | None) -> frozenset[str]:
    if not name:
        return frozenset()
    words = _NON_WORD.sub(" ", name.upper()).split()
    return frozenset(w for w in words if w not in _STOP and not w.isdigit())


def names_similar(a: str | None, b: str | None) -> bool | None:
    """True/False if both names are usable, None if either is missing."""
    ta, tb = name_tokens(a), name_tokens(b)
    if not ta or not tb:
        return None
    # Jaccard overlap of significant words. Deliberately no "same first word" rule: it would
    # match FIRST BANCORP with FIRST SOLAR.
    return len(ta & tb) / len(ta | tb) >= 0.5


# Name patterns used only when no reliable type is available (pre-2016 records).
_TYPE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("ETN", re.compile(r"\bETN\b|\bEXCHANGE TRADED NOTE|\bIPATH\b")),
    (
        "ETF",
        re.compile(
            r"\bETF\b|\bSPDR\b|\bISHARES\b|\bPROSHARES\b|\bPOWERSHARES\b|\bWISDOMTREE\b"
            r"|\bDIREXION\b|\bMARKET VECTORS\b|\bSELECT SECTOR\b|\bINDEX F(UN)?D\b"
            r"|\bUNIT SER\b|\bVANGUARD\b.*\bINDEX\b|\bNASDAQ-100 SHARES\b|\bDIAMONDS TR\b"
            r"|\bFIRST TRUST\b.*\bFUND\b|\bGUGGENHEIM\b.*\bETF|\bUNITED STATES (OIL|NATURAL GAS)\b"
        ),
    ),
    ("ADRC", re.compile(r"\bADR\b|\bADS\b(?!-)|\bAMERICAN DEPOSIT(A|O)RY\b|\bSPON(SORED)? ADR")),
    ("PFD", re.compile(r"\bPFD\b|\bPREFERRED\b|\bPREF\b|\bDEP(OSITARY)? SH(ARE)?S?\b.*%|%")),
    ("WARRANT", re.compile(r"\bWARRANTS?\b|\bWTS?\b")),
    ("RIGHT", re.compile(r"\bRIGHTS?\b")),
    ("UNIT", re.compile(r"\bUNITS?\b")),
    ("FUND", re.compile(r"\bFUND\b|\bFD\b|\bMUNI(CIPAL)?\b.*\bINCOME\b|\bCLOSED[- ]END\b")),
]


def type_from_name(name: str | None) -> str | None:
    if not name:
        return None
    up = name.upper()
    for typ, pat in _TYPE_PATTERNS:
        if pat.search(up):
            return typ
    return None


_TEST_TICKER = re.compile(r"(ZZT|ZST)$|^ZVZZ|^ZXZZ|^ZYSZ|^ZWZZ|^ZJZZ|^ZBZZ|^NTEST|^ZTEST")


def is_test_ticker(ticker: str) -> bool:
    return bool(_TEST_TICKER.search(ticker))


def has_class_suffix(ticker: str) -> bool:
    """Lower-case letters mark non-common lines: pA (preferred), w (when-issued), r (rights)."""
    return any(c.islower() for c in ticker)
