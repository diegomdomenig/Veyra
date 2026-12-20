"""Round-2 alphas follow the panel end, so they run through the holdout when it is open
(``VEYRA_HOLDOUT=open``) and are unchanged while it is sealed.

- the six end constants of the r2 modules are ``panel.DEV_END`` (or its next New Year): the
  sealed values (2023-12-31, (2024, 1, 1)) by default, the holdout end when open (checked in
  fresh interpreters, since the settings are read once at import);
- no r2, dx or rx alpha module holds a literal end date in its code (a year 2023-2030, or an
  ISO date from December 2023 on), nor a symbolic sealed end (``IS_END``, ``SEALED_END`` ...)
  in the r2 modules: an end must come from ``panel.DEV_END`` or the panel itself;
- FL34's loader, with the open value, reads every notice up to the panel's last session and
  none after it; with the sealed value it stops at 2023-12-31.
"""

from __future__ import annotations

import ast
import os
import re
import subprocess
import sys
from datetime import UTC, date, datetime
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import polars as pl

ALPHAS = Path(__file__).resolve().parents[1] / "src" / "veyra" / "research" / "alphas"

PROBE = """
from veyra.research.alphas.r2 import (alternative, analyst_actions, cross_source,
                                      filings_events, insider_trades, institutional_holdings)
print(alternative.LAST_KNOWN, insider_trades.LAST_KNOWN, institutional_holdings.LAST_KNOWN,
      cross_source._LAST, filings_events._LAST, "%d-%d-%d" % analyst_actions._HI)
"""


def _run(env_extra: dict) -> list[str]:
    env = {k: v for k, v in os.environ.items() if k not in ("VEYRA_HOLDOUT", "VEYRA_DATA_DIR")}
    r = subprocess.run([sys.executable, "-c", PROBE], env=env | env_extra, capture_output=True,
                       text=True)  # fmt: skip
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


def test_sealed_ends_are_unchanged(tmp_path):
    out = _run({"VEYRA_DATA_DIR": str(tmp_path)})
    assert out == ["2023-12-31"] * 5 + ["2024-1-1"]


def test_open_ends_follow_the_holdout_end(tmp_path):
    out = _run({"VEYRA_HOLDOUT": "open", "VEYRA_DATA_DIR": str(tmp_path)})
    assert out == ["2026-12-31"] * 5 + ["2027-1-1"]


# --------------------------------------------------------------------------- static checks

_ISO = re.compile(r"(20[2-3]\d)-(\d\d)-(\d\d)")
# ISO dates in alpha descriptions that are not ends (the date of a code change), by module
_ALLOWED_ISO = {("alternative.py", "2026-12-18")}
_SEALED_NAMES = {"IS_END", "SEALED_END", "EX_END", "PH_END", "HOLDOUT_START", "HARD_STOP",
                 "CF_START"}  # fmt: skip


def _docstrings(tree: ast.AST) -> set[int]:
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            b = n.body[0] if n.body else None
            if isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant):
                out.add(id(b.value))
    return out


def _literal_ends(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    skip = _docstrings(tree)
    bad = []
    for n in ast.walk(tree):
        if not isinstance(n, ast.Constant) or id(n) in skip:
            continue
        v = n.value
        if isinstance(v, int) and not isinstance(v, bool) and 2023 <= v <= 2030:
            bad.append(f"{path.name}:{n.lineno} {v}")
        elif isinstance(v, str):
            for m in _ISO.finditer(v):
                if (int(m.group(1)), int(m.group(2))) >= (2023, 12) and (
                    path.name, m.group(0)) not in _ALLOWED_ISO:  # fmt: skip
                    bad.append(f"{path.name}:{n.lineno} {m.group(0)!r}")
    return bad


def test_no_literal_end_dates_in_alpha_code():
    bad = []
    for sub in ("r2", "dx", "rx"):
        for f in sorted((ALPHAS / sub).glob("*.py")):
            bad += _literal_ends(f)
    assert not bad, "literal end dates (use panel.DEV_END or the panel's own end): " + ", ".join(
        bad
    )


def test_no_sealed_window_names_in_r2_code():
    bad = []
    for f in sorted((ALPHAS / "r2").glob("*.py")):
        for n in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
            name = n.attr if isinstance(n, ast.Attribute) else n.id if isinstance(n, ast.Name) else (
                n.name if isinstance(n, ast.alias) else None)  # fmt: skip
            if name in _SEALED_NAMES:
                bad.append(f"{f.name}:{n.lineno} {name}")
    assert not bad, "sealed window ends in r2 code: " + ", ".join(bad)


# --------------------------------------------------------------------------- FL34's loader


def _bdays(a: str, b: str) -> np.ndarray:
    d = np.arange(np.datetime64(a, "D"), np.datetime64(b, "D") + np.timedelta64(1, "D"))
    return d[np.is_busday(d)].astype("datetime64[ns]")


def test_fl34_reads_to_the_panel_end_and_not_past_it(tmp_path, monkeypatch):
    from veyra.research.alphas.r2 import filings_events as F

    dates = _bdays("2023-12-01", "2026-12-04")
    T, N = len(dates), 2
    p = SimpleNamespace(dates=dates, T=T, N=N, ids=["S1", "S2"],
                        close=np.ones((T, N)), ret=np.zeros((T, N)))  # fmt: skip
    known = [date(2023, 12, 28), date(2024, 3, 15), date(2026, 12, 4), date(2026, 12, 10)]
    ev = pl.DataFrame({
        "security_id": ["S1", "S2", "S1", "S2"],
        "event_type": ["late_filing"] * 4,
        "form": ["NT 10-Q", "NT 10-K", "NT 10-Q", "NT 10-K"],
        "amendment": [False] * 4,
        "accn": ["a1", "a2", "a3", "a4"],
        "accepted": [datetime(d.year, d.month, d.day, 14, 0, tzinfo=UTC) for d in known],
        "known": known,
    })  # fmt: skip
    path = tmp_path / "events.parquet"
    ev.write_parquet(path)
    monkeypatch.setattr(F, "_EVENTS", path)

    def placed(last: date) -> list[tuple[str, int]]:
        monkeypatch.setattr(F, "_LAST", last)
        F._FL34_DATA.clear()
        out = F._fl34_load(p)
        r, c = np.nonzero(out)
        return sorted((str(dates[i])[:10], int(out[i, j])) for i, j in zip(r, c, strict=True))

    # open: every notice known by the panel's last session; the one after it is not read
    assert placed(date(2026, 12, 31)) == [("2023-12-28", 2), ("2024-03-15", 1),
                                          ("2026-12-04", 2)]  # fmt: skip
    # sealed: nothing after 2023-12-31, whatever the panel holds
    assert placed(date(2023, 12, 31)) == [("2023-12-28", 2)]
    F._FL34_DATA.clear()
