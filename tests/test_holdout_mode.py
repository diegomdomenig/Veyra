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


# --------------------------------------------------------------------------- delistings

DELIST_PROBE = """
from datetime import date
from veyra import config
from veyra.clean import delistings as D
root = config.DATA_DIR
print(D.PATH.relative_to(root).as_posix(), D.END, D.check_target(D.END) == D.PATH)
try:
    print("none" if D.load() is None else "table")
except FileNotFoundError:
    print("missing")
try:
    D.check_target(date(2024, 6, 28))
    print("allowed")
except PermissionError:
    print("refused")
"""


def _run_delist(env_extra: dict) -> list[str]:
    env = {k: v for k, v in os.environ.items() if k not in ("VEYRA_HOLDOUT", "VEYRA_DATA_DIR")}
    r = subprocess.run([sys.executable, "-c", DELIST_PROBE], env=env | env_extra,
                       capture_output=True, text=True)  # fmt: skip
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


def test_sealed_delistings_stop_at_the_sealed_end(tmp_path):
    out = _run_delist({"VEYRA_DATA_DIR": str(tmp_path)})
    assert out == ["clean/delistings.parquet", "2023-12-31", "True", "none", "refused"]


def test_open_delistings_run_to_the_holdout_end_under_the_holdout_root(tmp_path):
    out = _run_delist({"VEYRA_HOLDOUT": "open", "VEYRA_DATA_DIR": str(tmp_path)})
    assert out == ["holdout/delistings.parquet", "2026-12-31", "True", "missing", "allowed"]


def test_holdout_delistings_never_go_into_the_sealed_root(tmp_path):
    from datetime import date

    import pytest

    from veyra.clean import delistings as D

    sealed, root = tmp_path / "data", tmp_path / "holdout_root"
    (sealed / "clean").mkdir(parents=True)
    root.mkdir()
    end = date(2026, 12, 31)
    kw = {"holdout_open": True, "data_dir": root, "sealed_root": sealed}
    ok = root / "holdout" / "delistings.parquet"
    assert D.check_target(end, ok, **kw) == ok
    for bad in (sealed / "clean" / "delistings.parquet", tmp_path / "elsewhere" / "d.parquet"):
        with pytest.raises(PermissionError):
            D.check_target(end, bad, **kw)
    # the holdout root's clean/ is a link to the sealed clean/: writing through it is refused
    link = root / "clean"
    r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(sealed / "clean")],
                       capture_output=True, text=True) if os.name == "nt" else None  # fmt: skip
    if r is None or r.returncode != 0:
        try:
            link.symlink_to(sealed / "clean", target_is_directory=True)
        except OSError:
            pytest.skip("cannot make a directory link here")
    with pytest.raises(PermissionError):
        D.check_target(end, link / "delistings.parquet", **kw)
    with pytest.raises(PermissionError):  # the link's target is a sealed root, even unnamed
        D.check_target(end, link / "delistings.parquet", holdout_open=True, data_dir=root,
                       sealed_root=tmp_path / "unrelated")  # fmt: skip
    assert D.check_target(end, ok, **kw) == ok


def test_holdout_root_inside_the_sealed_root(tmp_path):
    """The project's layout: data/ho_root inside data/, its clean/ a link to data/clean. A
    file under the holdout root itself is allowed; one through the clean/ link is refused."""
    from datetime import date

    import pytest

    from veyra.clean import delistings as D

    sealed = tmp_path / "data"
    root = sealed / "ho_root"
    (sealed / "clean").mkdir(parents=True)
    root.mkdir()
    end = date(2026, 12, 31)
    kw = {"holdout_open": True, "data_dir": root, "sealed_root": sealed}
    ok = root / "holdout" / "delistings.parquet"
    assert D.check_target(end, ok, **kw) == ok
    for bad in (sealed / "clean" / "delistings.parquet", sealed / "d.parquet"):
        with pytest.raises(PermissionError):
            D.check_target(end, bad, **kw)
    link = root / "clean"
    r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(sealed / "clean")],
                       capture_output=True, text=True) if os.name == "nt" else None  # fmt: skip
    if r is None or r.returncode != 0:
        try:
            link.symlink_to(sealed / "clean", target_is_directory=True)
        except OSError:
            pytest.skip("cannot make a directory link here")
    with pytest.raises(PermissionError):
        D.check_target(end, link / "delistings.parquet", **kw)
    assert D.check_target(end, ok, **kw) == ok


def test_sealed_load_drops_holdout_rows(tmp_path):
    from datetime import date

    import polars as pl

    from veyra.clean import delistings as D

    f = tmp_path / "d.parquet"
    pl.DataFrame({"security_id": ["A", "B", "C"],
                  "first_missing": [date(2023, 12, 27), date(2024, 3, 1), None],
                  "dlret": [0.0, -0.3, 0.0]}).write_parquet(f)  # fmt: skip
    assert D.load(f)["security_id"].to_list() == ["A", "C"]
    assert D.load(tmp_path / "missing.parquet") is None
