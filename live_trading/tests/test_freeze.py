"""The version of research that the norms are built with."""

import subprocess
from datetime import UTC, datetime
from pathlib import Path

import pytest
from veyra_live import freeze as F

pl = pytest.importorskip("polars")


@pytest.fixture
def home(tmp_path, monkeypatch):
    """Freezing with a commit and tables of a few bytes. ``home.tables``: by version, what the build gives."""
    monkeypatch.setattr(F, "LIVE", tmp_path)

    class Home:
        broken, tables, made = {}, {}, tmp_path / "research"

    def copy(v):
        (v / "src").mkdir(parents=True)
        return {"commit": "0123456789", "tables": {"a": [1, ""]}}

    def python(v, what, day, path, cwd=None):
        t = Home.tables.get(v.name if v else None, Home.tables[None])
        t.write_parquet(path)
        return subprocess.CompletedProcess([], 0, "", "")

    monkeypatch.setattr(F, "_copy", copy)
    monkeypatch.setattr(F, "_python", python)
    monkeypatch.setattr(F, "broken", lambda v, cwd=None: Home.broken.get(v.name, "") if v else "")
    Home.tables[None] = pl.DataFrame({"security_id": ["a", "b"], "ticker": ["A", "B"], "member": [True, True], "beta": [1.0, None]})
    return Home


def test_a_version_that_gives_the_same_is_used(home, capsys):
    assert F.usable()[0] is None and "not frozen" in F.usable()[1]
    assert F.run() == 0
    v, why = F.usable()
    assert v.parent == home.made and not why and "no difference" in capsys.readouterr().out
    e = F.env(v)
    assert e["PYTHONPATH"] == str(v / "src") and e["VEYRA_DATA_DIR"] == str(v / "data")


def test_a_version_that_gives_something_else_is_not(home, monkeypatch):
    F.run()
    old = F.current()
    other = home.tables[None].with_columns(pl.col("beta") * 1.1)
    home.tables[old.name] = home.tables[None]
    home.tables[None] = other
    monkeypatch.setattr(F, "now", lambda: datetime(2030, 1, 1, tzinfo=UTC))
    assert F.run() == 1 and F.current() == old
    F.shutil.rmtree(home.made / "20291231-190000")
    assert F.run(accept=True) == 0 and F.current().name == "20291231-190000"


def test_a_version_that_no_longer_loads(home):
    F.run()
    v = F.current()
    home.broken[v.name] = "ImportError"
    assert F.usable()[0] is None and "does not load" in F.usable()[1]


def test_differences():
    a = pl.DataFrame({"security_id": ["a", "b"], "ticker": ["A", "B"], "x": [1.0, None], "s": ["p", "q"]})
    assert F.differences(a, a.with_columns(pl.col("x") * (1 + 1e-9))) == []
    d = F.differences(a, a.with_columns(pl.lit("p").alias("s"), pl.lit(1.0).alias("x")))
    assert [x.split(":")[0] for x in d] == ["x", "s"]
    assert "one only" in F.differences(a, a.head(1))[0]


def test_the_environment_leaves_nothing_of_research_behind(monkeypatch):
    for k in ("VEYRA_HOLDOUT", "PYTHONPATH", "VEYRA_DATA_DIR"):
        monkeypatch.setenv(k, "1")
    assert not {"VEYRA_HOLDOUT", "PYTHONPATH", "VEYRA_DATA_DIR"} & set(F.env(None))


def test_a_folder_that_is_gone(tmp_path):
    assert F.broken(Path(tmp_path / "none")) == "its folder is missing"


def test_the_other_builds_keep_the_tables_that_research_exchanges(tmp_path, monkeypatch):
    root = tmp_path / "root"
    for name in ("clean/sec/a.parquet", "clean/sec/b.parquet", "clean/sec/c.jsonl", "clean/bars/1.parquet", "raw/x", "live/y", "fix47/z"):
        (root / "data" / name).parent.mkdir(parents=True, exist_ok=True)
        (root / "data" / name).write_text("old")
    (root / "src/veyra").mkdir(parents=True)
    (root / "src/veyra/m.py").write_text("x = 1")
    for a in (["init", "-q"], ["add", "src"], ["-c", "user.name=t", "-c", "user.email=t", "commit", "-qm", "t"]):
        subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)
    monkeypatch.setattr(F, "ROOT", root)
    monkeypatch.setattr(F, "LIVE", root / "data" / "live")
    assert "VEYRA_DATA_DIR" not in F.extras_env()
    v = F.keep({"clean/sec/a.parquet", "clean/sec/new.parquet"})
    assert "VEYRA_DATA_DIR" not in F.extras_env()  # not before somebody has looked at it
    (v / "READY").touch()
    e = F.extras_env()
    assert e["VEYRA_DATA_DIR"] == str(v / "data") and e["PYTHONPATH"] == str(v / "src")
    assert (v / "src/veyra/m.py").read_text() == "x = 1" and sorted(p.name for p in (v / "data").iterdir()) == ["clean", "raw"]
    sec, kept = root / "data/clean/sec", v / "data/clean/sec"
    for f in ("a.parquet", "b.parquet"):
        (sec / f).rename(sec / f"{f}.old")
        (sec / f).write_text("new")
    with (sec / "c.jsonl").open("a") as f:
        f.write(" and more")
    (root / "data/clean/bars/2.parquet").write_text("tomorrow")
    assert {p.name: p.read_text() for p in kept.iterdir()} == {"a.parquet": "old", "b.parquet": "old", "c.jsonl": "old"}
    assert (v / "data/clean/bars/2.parquet").read_text() == "tomorrow"
    with pytest.raises(SystemExit, match="already"):
        F.keep(set())


@pytest.mark.parametrize("name", ["build_links", "build_facts", "build_flow"])
def test_a_build_from_the_kept_copy_finds_the_keys(monkeypatch, tmp_path, name):
    """The kept copy has no ``.env``: research's fetchers must get the main folder's (2026-12-30: the trades would have failed)."""
    import importlib
    import os

    from veyra_live import settings

    module = importlib.import_module(f"veyra_live.{name}")  # before the key is taken away: research reads the real ``.env`` when it is imported
    (tmp_path / ".env").write_text("MASSIVE_S3_ACCESS_KEY_ID=made-up\n", encoding="utf-8")
    monkeypatch.setattr(settings, "ROOT", tmp_path)
    monkeypatch.setenv("MASSIVE_S3_ACCESS_KEY_ID", "")  # so that it is put back afterwards
    monkeypatch.delenv("MASSIVE_S3_ACCESS_KEY_ID")
    monkeypatch.setattr("sys.argv", [name, "--session", "2020-01-02"])
    with pytest.raises(SystemExit, match="past sessions"):
        module.main()
    found = os.environ["MASSIVE_S3_ACCESS_KEY_ID"] == "made-up"
    assert found  # not the comparison itself: a failure would print the real key
