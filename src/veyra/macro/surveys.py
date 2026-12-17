"""Survey and nowcast histories outside FRED, point in time by construction.

- **Philadelphia Fed Survey of Professional Forecasters** (``medianLevel.xlsx`` and
  ``medianGrowth.xlsx``, every variable and horizon). Each survey's forecasts never change
  after publication; the news release date comes from ``spf-release-dates.txt`` (10:00 ET).
  Release dates before the 1990:Q2 survey are unknown: estimated as the 15th of the survey
  quarter's second month plus one month (``release_estimated``), well after the usual date.
  The 1990:Q2 survey was collected after the fact (released 1990-08-31).
- **NY Fed Survey of Consumer Expectations** (``frbny-sce-data.xlsx``, every non-demographic
  sheet). Monthly from 2013-06; the survey went public in 2014, so earlier months were never
  available in real time. Release dates are not in the file: estimated as the 15th of the
  following month (releases usually fall on the 2nd Monday, 11:00 ET), and nothing before the
  first public release (``SCE_PUBLIC``). The NY Fed has revised history (see the file's Notes
  sheet), so old months are the current vintage.
- **Atlanta Fed GDPNow** (``GDPTrackingModelDataAndForecasts.xlsx``, sheets
  ``TrackingArchives`` and ``TrackingDeepArchives``): every nowcast with its forecast date and
  the quarter forecast, for GDP and components. GDPNow went public on 2014-07-31; the earlier
  "deep archive" (2011-2014) was produced later, so it is not point in time
  (``release_estimated``), and nothing in it is usable before 2014-07-31. Update times vary,
  so a nowcast is known the session after its forecast date.

-> ``data/clean/macro/surveys.parquet``: source, series, period, value, released, time_et,
known, release_estimated. ``period`` is the survey quarter/month (SPF, SCE) or the quarter
being forecast (GDPNow).
"""

from __future__ import annotations

import logging
import re
from datetime import date, datetime, timedelta
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.macro import known as K
from veyra.macro.xlsx import read_sheets

log = logging.getLogger(__name__)

RAW_DIR = config.RAW_DIR / "macro" / "surveys"
SURVEYS_PATH = config.DATA_DIR / "clean" / "macro" / "surveys.parquet"
UA = "Mozilla/5.0 (compatible; veyra-research)"

SPF_BASE = (
    "https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/"
    "survey-of-professional-forecasters"
)
FILES = {
    "spf_median_level.xlsx": f"{SPF_BASE}/historical-data/medianlevel.xlsx",
    "spf_median_growth.xlsx": f"{SPF_BASE}/historical-data/mediangrowth.xlsx",
    "spf_release_dates.txt": f"{SPF_BASE}/spf-release-dates.txt",
    "frbny_sce_data.xlsx": (
        "https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/"
        "frbny-sce-data.xlsx"
    ),
    "gdpnow_tracking.xlsx": (
        "https://www.atlantafed.org/-/media/Project/Atlanta/FRBA/Documents/research-and-data/"
        "data/gdpnow/GDPTrackingModelDataAndForecasts.xlsx"
    ),
}
SCE_PUBLIC = date(2014, 6, 23)  # first public SCE release (conservative)
GDPNOW_PUBLIC = date(2014, 7, 31)
EXCEL_EPOCH = date(1899, 12, 30)


def download(refresh: bool = False) -> None:
    """Fetch each file once (``refresh`` to update), raw, under data/raw/macro/surveys/."""
    for name, url in FILES.items():
        path = RAW_DIR / name
        if path.exists() and not refresh:
            continue
        r = httpx.get(url, headers={"User-Agent": UA}, timeout=120, follow_redirects=True)
        r.raise_for_status()
        if name.endswith(".xlsx") and not r.content.startswith(b"PK"):
            raise RuntimeError(f"{name}: not an xlsx (the URL may have moved): {url}")
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f".{path.name}.tmp")
        tmp.write_bytes(r.content)
        tmp.replace(path)


def _num(x) -> float | None:
    if isinstance(x, float):
        return x
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# --------------------------------------------------------------------------- SPF


def parse_spf_release_dates(text: str) -> dict[tuple[int, int], date]:
    """(year, quarter) -> news release date."""
    out = {}
    year = None
    for line in text.splitlines():
        m = re.match(r"\s*(\d{4})?\s*Q([1-4])\s+([\d/]+)\**\s+([\d/]+)", line)
        if not m:
            continue
        if m.group(1):
            year = int(m.group(1))
        if year is None:
            continue
        mo, d, y = (int(x) for x in m.group(4).split("/"))
        out[(year, int(m.group(2)))] = date(y + (1900 if y >= 50 else 2000), mo, d)
    return out


def spf(path_level: Path, path_growth: Path, release_dates: dict) -> pl.DataFrame:
    rows = []
    for tag, path in (("level", path_level), ("growth", path_growth)):
        for data in read_sheets(path).values():
            if not data or not data[0] or data[0][0] != "YEAR":
                continue
            header = data[0]
            for r in data[1:]:
                y, q = _num(r[0] if r else None), _num(r[1] if len(r) > 1 else None)
                if y is None or q is None:
                    continue
                y, q = int(y), int(q)
                rel = release_dates.get((y, q))
                est = rel is None
                if est:
                    rel = date(y, 3 * q - 1, 15) + timedelta(days=31)
                for col, v in zip(header[2:], r[2:], strict=False):
                    val = _num(v)
                    if col is None or val is None:
                        continue
                    rows.append(("SPF", f"{tag}:{col}", date(y, 3 * q - 2, 1), val, rel,
                                 "10:00", est))  # fmt: skip
    return _frame(rows)


# --------------------------------------------------------------------------- SCE

SCE_SKIP = {"Disclaimer", "License", "Notes"}


def sce(path: Path) -> pl.DataFrame:
    rows = []
    for sheet, data in read_sheets(path).items():
        if sheet in SCE_SKIP or sheet.endswith("Demo"):
            continue
        header = None
        for r in data:
            first = _num(r[0]) if r else None
            if first is None:
                if len(r) > 1 and any(isinstance(x, str) for x in r[1:]):
                    header = r
                continue
            if header is None or not (190001 <= first <= 210012):
                continue
            y, m = divmod(int(first), 100)
            period = date(y, m, 1)
            nxt = date(y + m // 12, m % 12 + 1, 15)
            rel = max(nxt, SCE_PUBLIC)
            for col, v in zip(header[1:], r[1:], strict=False):
                val = _num(v)
                if col is None or val is None:
                    continue
                rows.append(("SCE", f"{sheet}: {str(col).strip()}", period, val, rel, "11:00",
                             True))  # fmt: skip
    return _frame(rows)


# --------------------------------------------------------------------------- GDPNow


CURRENT_ROWS = ("GDP Nowcast", "Final Sales", "Final Sales to Domestic Purchasers",
                "Final Sales to Private Domestic Purchasers")  # fmt: skip


def gdpnow(path: Path) -> pl.DataFrame:
    """Archived nowcasts of completed quarters, plus the current quarter's evolution
    (sheet ``TrackingHistory``: dates across columns; only the GDP and final-sales rows,
    for the quarter after the last archived one)."""
    rows = []
    sheets = read_sheets(path, ["TrackingDeepArchives", "TrackingArchives", "TrackingHistory"])
    hist = sheets.pop("TrackingHistory", [])
    for sheet, data in sheets.items():
        header = data[0]
        keep = {i: h for i, h in enumerate(header) if isinstance(h, str) and i >= 2}
        keep = {i: h for i, h in keep.items()
                if not h.startswith(("Publication Date", "Days until", "Data releases"))}  # fmt: skip
        deep = sheet == "TrackingDeepArchives"
        for r in data[1:]:
            fd, qd = _num(r[0] if r else None), _num(r[1] if len(r) > 1 else None)
            if fd is None or qd is None:
                continue
            forecast = EXCEL_EPOCH + timedelta(days=int(fd))
            qend = EXCEL_EPOCH + timedelta(days=int(qd))
            period = date(qend.year, (qend.month - 1) // 3 * 3 + 1, 1)
            rel = max(forecast, GDPNOW_PUBLIC) if deep else forecast
            for i, h in keep.items():
                val = _num(r[i]) if i < len(r) else None
                if val is None:
                    continue
                rows.append(("GDPNow", h.strip(), period, val, rel, None, deep))
    if hist and rows:
        last_q = max(r[2] for r in rows)
        cur_q = date(last_q.year + last_q.month // 10, (last_q.month + 2) % 12 + 1, 1)
        dates = [_num(x) for x in hist[0]]
        for r in hist[1:]:
            label = str(r[1]).strip() if len(r) > 1 and r[1] is not None else ""
            if label not in CURRENT_ROWS:
                continue
            for j in range(2, len(r)):
                val = _num(r[j])
                if val is None or j >= len(dates) or dates[j] is None:
                    continue
                forecast = EXCEL_EPOCH + timedelta(days=int(dates[j]))
                rows.append(("GDPNow", label, cur_q, val, forecast, None, False))
    return _frame(rows)


def _frame(rows: list[tuple]) -> pl.DataFrame:
    schema = {"source": pl.String, "series": pl.String, "period": pl.Date, "value": pl.Float64,
              "released": pl.Date, "time_et": pl.String, "release_estimated": pl.Boolean}  # fmt: skip
    return pl.DataFrame(rows, schema=schema, orient="row")


def build() -> pl.DataFrame:
    parts = []
    rel_txt = RAW_DIR / "spf_release_dates.txt"
    if rel_txt.exists():
        rd = parse_spf_release_dates(rel_txt.read_text(encoding="utf-8", errors="replace"))
        parts.append(spf(RAW_DIR / "spf_median_level.xlsx", RAW_DIR / "spf_median_growth.xlsx",
                         rd))  # fmt: skip
    if (RAW_DIR / "frbny_sce_data.xlsx").exists():
        parts.append(sce(RAW_DIR / "frbny_sce_data.xlsx"))
    if (RAW_DIR / "gdpnow_tracking.xlsx").exists():
        parts.append(gdpnow(RAW_DIR / "gdpnow_tracking.xlsx"))
    df = pl.concat(parts)
    late = pl.Series(
        [K.after_cutoff(t, d) for t, d in zip(df["time_et"], df["released"], strict=True)]
    )
    on = K.session_on_or_after(df["released"])
    after = K.session_on_or_after(df["released"], strict=True)
    df = df.with_columns(pl.when(late).then(after).otherwise(on).alias("known"))
    # A forecast revised the same day (GDPNow sometimes updates twice): keep the last.
    df = df.unique(["source", "series", "period", "released"], keep="last").sort(
        "source", "series", "period", "released"
    )
    write_parquet_atomic(df, SURVEYS_PATH)
    log.info("surveys: %d rows, %d series (%s)", df.height, df["series"].n_unique(),
             datetime.now().isoformat(timespec="seconds"))  # fmt: skip
    return df
