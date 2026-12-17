"""The 2024+ holdout switch (VEYRA_HOLDOUT=open): checked in fresh interpreters, since the
settings are read once at import."""

import os
import subprocess
import sys

PROBE = """
from veyra import config
from veyra.research import panel as P, ph
from veyra.intraday import trades
print(config.HOLDOUT_OPEN, P.DEV_END, P.LAST_MONTH_END, ph.HARD_STOP, sorted(P.WINDOWS),
      config.REPORTS_DIR.name, trades.HOLDOUT_START_YEAR, trades.parts_dir(2022).parent.name,
      config.UNIVERSE_SIZE)
"""


def _run(env_extra: dict) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k not in ("VEYRA_HOLDOUT", "VEYRA_DATA_DIR")}
    return subprocess.run([sys.executable, "-c", PROBE], env=env | env_extra,
                          capture_output=True, text=True)  # fmt: skip


def test_sealed_by_default():
    r = _run({})
    assert r.returncode == 0, r.stderr
    assert r.stdout.split() == ["False", "2023-12-31", "2023-11-30", "2024-01-01", "['cf',", "'ex',", "'is']",
                                "reports", "2024", "parts_holdout", "2000"]  # fmt: skip


def test_open_needs_its_own_data_root():
    r = _run({"VEYRA_HOLDOUT": "open"})
    assert r.returncode != 0 and "separate data root" in r.stderr


def test_open_moves_the_panel_end_the_guard_and_the_reports(tmp_path):
    r = _run({"VEYRA_HOLDOUT": "open", "VEYRA_DATA_DIR": str(tmp_path)})
    assert r.returncode == 0, r.stderr
    assert r.stdout.split() == ["True", "2026-12-31", "2026-11-30", "2027-01-01", "['cf',",
                                "'ex',", "'ho',", "'is']", "holdout", "2024", "parts_holdout", "2000"]  # fmt: skip
