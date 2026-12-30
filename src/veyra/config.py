"""Project paths and settings."""

from __future__ import annotations

import os
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def spelled(path: str | Path) -> Path:
    """``path`` as the disk writes it: the stamps of the panel and other caches hold paths, and
    ``c:\\users`` must not give another one than ``C:\\Users``. A folder that is a link keeps the
    name it was given."""
    p = Path(os.path.abspath(path))
    real = Path(os.path.realpath(p))
    if os.path.normcase(real) == os.path.normcase(p):
        return real
    return Path(p.drive.upper() + str(p)[len(p.drive) :])


DATA_DIR = spelled(os.environ.get("VEYRA_DATA_DIR") or PROJECT_ROOT / "data")
RAW_DIR = DATA_DIR / "raw"
REPORTS_DIR = PROJECT_ROOT / "reports"

# Research universe: the point-in-time top-N US common stocks by dollar volume (top 1000 until
# 2026-12-16, then top 2000). Every fetcher and builder scoped to "universe members" reads the
# file for this size; the 1000 file is kept for the earlier work (git tag u1000-final).
UNIVERSE_SIZE = int(os.environ.get("VEYRA_UNIVERSE_SIZE", "2000"))


def universe_path(size: int | None = None) -> Path:
    return DATA_DIR / "universe" / f"top{size or UNIVERSE_SIZE}.parquet"


# Research windows (decided 2026-12-16): in-sample 2012 to the end of 2023, with walk-forward
# validation inside it; 2024 onwards is the holdout. (The top-1000 work, git tag u1000-final,
# sealed 2022 onwards and used 2020-2021 as a pseudo-holdout.)
SEALED_END = date(2023, 12, 31)  # last date research may read
HOLDOUT_START = date(2024, 1, 2)  # first session of the holdout
# The holdout is sealed unless VEYRA_HOLDOUT=open. Open mode extends the research panel to
# HOLDOUT_END and must run on its own data root (VEYRA_DATA_DIR, whose raw/clean/universe link
# to data/), so no cache, score or registry built on the longer panel can mix with the sealed
# ones; its reports go to reports/holdout/.
HOLDOUT_OPEN = os.environ.get("VEYRA_HOLDOUT", "") == "open"
HOLDOUT_END = date(2026, 12, 31)
RESEARCH_END = HOLDOUT_END if HOLDOUT_OPEN else SEALED_END  # the last date builders and rules may read
if HOLDOUT_OPEN:
    if DATA_DIR.resolve() == (PROJECT_ROOT / "data").resolve():
        raise RuntimeError("VEYRA_HOLDOUT=open needs VEYRA_DATA_DIR set to a separate data root")
    REPORTS_DIR = PROJECT_ROOT / "reports" / "holdout"

MASSIVE_BASE_URL = "https://api.massive.com"

# Earliest date with daily bars on Massive (verified: 2003 returns nothing, 2004-01-02 does).
HISTORY_START = date(2004, 1, 1)

NY = ZoneInfo("America/New_York")


def api_key() -> str:
    key = os.environ.get("MASSIVE_API_KEY", "").strip()
    if not key:
        raise RuntimeError("MASSIVE_API_KEY is not set (expected in .env at the project root)")
    return key


def sec_user_agent() -> str:
    """The User-Agent SEC requires on automated EDGAR requests: a name and a contact email.
    Set by the user in .env as SEC_USER_AGENT; never hard-coded or logged."""
    ua = os.environ.get("SEC_USER_AGENT", "").strip()
    if not ua or "@" not in ua:
        raise RuntimeError(
            "SEC_USER_AGENT is not set: add a line like 'SEC_USER_AGENT=Veyra research "
            "you@example.com' to .env (SEC asks automated clients for a contact email)"
        )
    return ua


FLATFILES_ENDPOINT = "https://files.massive.com"
FLATFILES_BUCKET = "flatfiles"


def flatfiles_credentials() -> tuple[str, str]:
    """Massive flat-file (S3) access key id and secret, from .env; never logged."""
    kid = os.environ.get("MASSIVE_S3_ACCESS_KEY_ID", "").strip()
    secret = os.environ.get("MASSIVE_S3_SECRET_ACCESS_KEY", "").strip()
    if not kid or not secret:
        raise RuntimeError(
            "MASSIVE_S3_ACCESS_KEY_ID and MASSIVE_S3_SECRET_ACCESS_KEY must be set in .env "
            "(Massive dashboard, Flat Files)"
        )
    return kid, secret


def last_complete_session() -> date:
    """Latest date whose daily bars are final.

    Massive marks daily files final around 11:00 ET the next day, so before 11:00 ET we step
    back two days, otherwise one.
    """
    now = datetime.now(NY)
    back = 1 if now.hour >= 11 else 2
    return now.date() - timedelta(days=back)
