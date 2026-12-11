"""Project paths and settings."""

from __future__ import annotations

import os
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

DATA_DIR = Path(os.environ.get("VEYRA_DATA_DIR", PROJECT_ROOT / "data"))
RAW_DIR = DATA_DIR / "raw"
REPORTS_DIR = PROJECT_ROOT / "reports"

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
