"""FB6 (``reporting_opacity``) per-filing measures for the EV2 group (``dx/ev2_filing.py``).

Source: the SEC XBRL company facts kept raw at ``data/raw/sec/companyfacts/CIK*.json.gz``
(``veyra.sec.facts``): every non-dimensional fact in a standard taxonomy, listed once per
filing that reported it (with that filing's accession number, form and filing date). For
every original 10-K and 10-Q filed up to ``LAST_YEAR`` (the panel's last year):

- ``n_tags``: distinct standard tags the filing reports (us-gaap, srt, ifrs, ...; ``dei``
  cover-page tags left out), a reporting-complexity count in the spirit of Hoitash & Hoitash
  (2018). Company-specific extension tags are not in company facts, so the catalogue's
  custom-tag share cannot be built from disk (the notes data sets were extracted with a tag
  filter and their zips deleted);
- ``benford``: the first-digit deviation from Benford's law of the filing's USD values (each
  (tag, period) once, |value| > 0, at least ``MIN_VALUES`` values): the mean absolute
  deviation over the nine digits divided by its expected value under Benford for that many
  values, so it does not just fall with the count (Amiram, Bozanic & Rouen 2015 use the same
  first-digit idea).

Point in time: a filing's measures are known at its acceptance (15:30 ET rule via
``filings.parquet``; the day after the filing date without one).
"""

from __future__ import annotations

import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P

CACHE = config.DATA_DIR / "research" / "dx_ev2"
FACTS_DIR = config.RAW_DIR / "sec" / "companyfacts"
LAST_YEAR = P.DEV_END.year  # nothing filed after the panel's last year is read


def measures_path() -> Path:
    """File of ``measures()``: named by its inputs (the company-facts manifest, the filings
    table) and this module's code, so a refetch or a code change builds it again."""
    from veyra.research.alphas.dx import _cache as K

    tag = K.stamp(("raw/sec/companyfacts_manifest.parquet", "clean/sec/filings.parquet"),
                  (__name__,))  # fmt: skip
    return CACHE / f"fb6_measures_v1_{LAST_YEAR}_{tag}.parquet"


FORMS = ("10-K", "10-Q")
MIN_VALUES = 50

BENFORD = np.log10(1.0 + 1.0 / np.arange(1, 10))


def first_digits(v: np.ndarray) -> np.ndarray:
    """First significant digit (1-9) of each non-zero finite value."""
    a = np.abs(np.asarray(v, dtype=np.float64))
    a = a[np.isfinite(a) & (a > 0)]
    if a.size == 0:
        return np.zeros(0, dtype=np.int64)
    e = np.floor(np.log10(a))
    d = np.floor(a / 10.0**e + 1e-9).astype(np.int64)
    return np.clip(d, 1, 9)


def benford_excess(v: np.ndarray) -> tuple[float, int]:
    """(MAD of the first-digit shares from Benford / its expectation under Benford, n). The
    expectation of |share_d - p_d| for n draws is about sqrt(2 p_d (1 - p_d) / (pi n))."""
    d = first_digits(v)
    n = d.size
    if n < MIN_VALUES:
        return float("nan"), n
    share = np.bincount(d, minlength=10)[1:10] / n
    mad = np.abs(share - BENFORD).mean()
    exp = np.sqrt(2.0 * BENFORD * (1.0 - BENFORD) / (np.pi * n)).mean()
    return float(mad / exp), n


def _one(path: str) -> list[tuple]:
    """Per-filing measures of one company-facts document."""
    try:
        with gzip.open(path) as fh:
            doc = json.loads(fh.read())
    except (OSError, ValueError):
        return []
    cik = str(doc.get("cik", "")).zfill(10)
    tags: dict[str, set] = {}
    vals: dict[str, dict] = {}
    meta: dict[str, tuple] = {}
    for tax, block in (doc.get("facts") or {}).items():
        if tax == "dei":
            continue
        for tag, body in block.items():
            for unit, facts in (body.get("units") or {}).items():
                for f in facts:
                    form = f.get("form")
                    if form not in FORMS:
                        continue
                    filed = f.get("filed") or ""
                    if not filed or int(filed[:4]) > LAST_YEAR:
                        continue
                    accn = f.get("accn")
                    tags.setdefault(accn, set()).add(f"{tax}:{tag}")
                    meta.setdefault(accn, (form, filed))
                    if unit == "USD":
                        vals.setdefault(accn, {})[(tag, f.get("start"), f.get("end"))] = f.get(
                            "val"
                        )
    out = []
    for accn, ts in tags.items():
        v = np.array([x for x in vals.get(accn, {}).values() if x is not None], dtype=np.float64)
        b, n = benford_excess(v)
        out.append((cik, accn, meta[accn][0], meta[accn][1], len(ts), n, b))
    return out


def measures(rebuild: bool = False, workers: int = 2) -> pl.DataFrame:
    """Per original 10-K / 10-Q filed up to ``LAST_YEAR``: cik, accn, form, filed, n_tags,
    n_usd, benford, known. Cached in ``measures_path()``."""
    path = measures_path()
    if path.exists() and not rebuild:
        return pl.read_parquet(path)
    files = sorted(str(p) for p in Path(FACTS_DIR).glob("CIK*.json.gz"))
    rows: list[tuple] = []
    with ProcessPoolExecutor(workers) as ex:
        for r in ex.map(_one, files, chunksize=16):
            rows.extend(r)
    df = pl.DataFrame(
        rows,
        schema={
            "cik": pl.String,
            "accn": pl.String,
            "form": pl.String,
            "filed": pl.String,
            "n_tags": pl.Int64,
            "n_usd": pl.Int64,
            "benford": pl.Float64,
        },  # fmt: skip
        orient="row",
    ).with_columns(pl.col("filed").str.to_date())
    # one row per filing (a filing listed under two CIKs keeps the first)
    df = df.sort("cik", "accn").unique("accn", keep="first", maintain_order=True)
    df = add_known(df)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    return df


def add_known(df: pl.DataFrame) -> pl.DataFrame:
    """``known`` from the filing's EDGAR acceptance (``_ev_filing.known_expr``)."""
    from veyra.research.alphas.dx import _ev_filing as F

    acc = pl.read_parquet(F.FILINGS_PATH, columns=["accn", "accepted"]).unique("accn")
    return df.join(acc, on="accn", how="left").with_columns(F.known_expr().alias("known"))
