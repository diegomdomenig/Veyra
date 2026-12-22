"""Numbers and keyword flags from filings on disk, for the round-4 supply rules (F216). No text is kept.

- ``r4/offer_prices.parquet``: per 424B prospectus (its first 60 kB), ``price``: the public offering price a
  share on the cover, ``atm`` (sales into the market over time: no fixed price), ``option`` (the underwriters'
  30-day option);
- ``r4/eightk_flags.parquet``: per 8-K, ``asr`` (an accelerated share repurchase), ``asr_usd`` (the first
  dollar amount near it), ``asr_end`` (its final delivery or settlement), ``conv`` (convertible notes),
  ``conv_plan`` (their offering is proposed), ``conv_priced`` (their pricing).

A filing is known one minute after ``accepted`` (Eastern wall clock); rules join on the accession number to the
events, which carry that time.
"""

from __future__ import annotations

import gzip
import html
import json
import logging
import re
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)
RAW = config.RAW_DIR / "sec"
OUT = config.DATA_DIR / "research" / "intraday" / "r4"
TAG, SPACE = re.compile(r"<[^>]*>"), re.compile(r"\s+")
NUM = r"\$\s*(\d{1,3}(?:,\d{3})*(?:\.\d{1,4})?|\d+(?:\.\d{1,4})?)"
OFFER = re.compile(r"(?:public offering price|price to (?:the )?public|offering price|purchase price)[^$]{0,120}" + NUM, re.I)
AT = re.compile(r"at (?:a|an) (?:public offering |offering )?price (?:to the public )?of " + NUM + r" per share", re.I)
ATM = re.compile(r"at[- ]the[- ]market|equity distribution agreement|sales agent|from time to time through", re.I)
OPTION = re.compile(r"(?:30|thirty)[- ]days?|option to purchase up to an? additional", re.I)
ASR = re.compile(r"accelerated (?:share|stock) (?:re-?purchase|buy-?back)", re.I)
END = re.compile(r"final (?:settlement|delivery|number|share)|complet|conclu|terminat", re.I)
USD = re.compile(r"\$\s*([\d.,]+)\s*(million|billion)", re.I)
CONV = re.compile(r"convertible (?:senior |subordinated |senior subordinated |unsecured )*(?:notes|debentures)", re.I)
PLAN = re.compile(r"propos|intends? to offer|intention to offer|plans? to offer|commence", re.I)
PRICED = re.compile(r"pric(?:ed|ing) of", re.I)


def read(f) -> bytes:
    try:
        with gzip.open(f) as h:
            return h.read()
    except (OSError, EOFError):
        return b""


def plain(r: dict, n: int) -> str:
    t = " ".join((d.get("body") or "")[: 4 * n] for d in r["docs"])
    return SPACE.sub(" ", html.unescape(TAG.sub(" ", t)))[:n]


def offers() -> None:
    out = []
    for f in sorted((RAW / "eightk_overnight" / "offer").rglob("*.json.gz")):
        if int(f.parent.name) > 2021:
            continue
        b = read(f)
        if not b:
            continue
        r = json.loads(b)
        t = plain(r, 25_000)
        m = AT.search(t) or OFFER.search(t)
        p = float(m.group(1).replace(",", "")) if m else None
        out.append((r["accn"], p, bool(ATM.search(t[:12_000])), bool(OPTION.search(t))))
    x = pl.DataFrame(out, schema=["accn", "price", "atm", "option"], orient="row")
    write_parquet_atomic(x, OUT / "offer_prices.parquet")
    log.info("offers %d, with a price %d, at the market %d", x.height, x["price"].count(), x["atm"].sum())


def flags(t: str) -> tuple:
    a, c = ASR.search(t), CONV.search(t)
    usd = None
    if a:
        near = t[max(a.start() - 500, 0) : a.end() + 700]
        m = USD.search(near)
        if m:
            v = m.group(1).replace(",", "").rstrip(".")
            usd = float(v) * (1e9 if m.group(2).lower() == "billion" else 1e6) if v.count(".") < 2 and v else None
    end = bool(a and END.search(t[max(a.start() - 200, 0) : a.end() + 300]))
    w = t[max(c.start() - 600, 0) : c.end() + 600] if c else ""
    return bool(a), usd, end, bool(c), bool(c and PLAN.search(w)), bool(c and PRICED.search(w))


def eightks() -> None:
    out, n = [], 0
    for root in (RAW / "eightk", RAW / "eightk_overnight" / "8k"):
        for y in range(2012, 2022):
            for f in sorted(Path(root / str(y)).rglob("*.json.gz")):
                n += 1
                b = read(f)
                low = b.lower()
                if b"accelerated s" not in low and b"convertible" not in low:
                    continue
                r = json.loads(b)
                k = flags(plain(r, 60_000))
                if k[0] or k[3]:
                    out.append((r["accn"], *k))
            log.info("%s %d: %d read, %d kept", root.name, y, n, len(out))
    x = pl.DataFrame(out, schema={"accn": pl.String, "asr": pl.Boolean, "asr_usd": pl.Float64, "asr_end": pl.Boolean,
                                  "conv": pl.Boolean, "conv_plan": pl.Boolean, "conv_priced": pl.Boolean}, orient="row")  # fmt: skip
    write_parquet_atomic(x.unique("accn", keep="first", maintain_order=True), OUT / "eightk_flags.parquet")
    log.info("8-Ks %d read, asr %d (end %d), convertible %d", n, x["asr"].sum(), x["asr_end"].sum(), x["conv"].sum())


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    OUT.mkdir(parents=True, exist_ok=True)
    offers()
    eightks()
