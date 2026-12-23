"""Copies of the journal, and the disk."""

import sqlite3
from datetime import UTC, date, datetime, timedelta

import pytest
from veyra_live import backup as B
from veyra_live.journal import Journal
from world import trade

DAY = date(2021, 3, 2)


@pytest.fixture
def j(tmp_path, monkeypatch):
    """A journal with one decision; the clock moves a second with every look."""
    t = [datetime(2026, 12, 28, 14, 0, tzinfo=UTC)]

    def now():
        t[0] += timedelta(seconds=1)
        return t[0]

    monkeypatch.setattr(B, "LIVE", tmp_path)
    monkeypatch.setattr(B, "now", now)
    j = Journal(tmp_path / "paper" / "journal.sqlite")
    j.decide(trade(), "traded", "", [DAY], [50], datetime(2021, 3, 2, 15, tzinfo=UTC), [1.0])
    j.path = tmp_path / "paper" / "journal.sqlite"
    yield j
    j.db.close()


def decisions(path):
    db = sqlite3.connect(path)
    n = db.execute("select count(*) from decisions").fetchone()[0]
    db.close()
    return n


def test_a_copy_while_the_journal_is_open(j):
    c = B.save(j.path)
    assert decisions(c) == 1 and B.problem(c) == "" and [x.name for x in B._folder().iterdir()] == [c.name]


def test_only_so_many_are_kept(j, monkeypatch):
    monkeypatch.setattr(B, "KEEP", 3)
    monkeypatch.setattr(B, "NEWEST", 2)
    for d in (1, 2, 3, 4, 5):
        for h in ("080000", "163000"):
            (B._folder()).mkdir(exist_ok=True)
            (B._folder() / f"paper-202612{d:02d}-{h}.sqlite").write_bytes(b"x")
    made = [B.save(j.path) for _ in range(6)]  # a program that ends and starts all day
    days = [B._folder() / f"paper-202612{d:02d}-163000.sqlite" for d in (5, 4)]
    assert B.copies(j.path) == [made[5], made[4], *days]


def test_paper_and_shadow_do_not_mix(j, tmp_path):
    B.save(j.path)
    assert B.copies(tmp_path / "shadow" / "journal.sqlite") == []


@pytest.mark.parametrize("how", ["zeros", "text", "empty", "cut"])
def test_a_damaged_journal_is_put_aside(j, how, monkeypatch):
    monkeypatch.setattr(B.time, "sleep", lambda s: None)
    B.save(j.path)
    j.log("info", "x" * 200_000)
    j.db.close()
    raw = j.path.read_bytes()
    j.path.write_bytes({"zeros": b"\0" * 9000, "text": b"hello " * 100, "empty": b"", "cut": raw[: len(raw) // 2 // 4096 * 4096]}[how])
    said = B.mend(j.path)
    assert "damaged" in said and decisions(j.path) == 1 and B.problem(j.path) == ""
    assert len(list((j.path.parent / "damaged").glob("*/journal.sqlite"))) == 1


def test_a_damaged_copy_is_passed_over(j):
    good, bad = B.save(j.path), B.save(j.path)
    bad.write_bytes(b"\0" * 9000)
    j.db.close()
    j.path.write_bytes(b"\0" * 9000)
    assert good.name in B.mend(j.path)


def test_without_a_good_copy_it_begins_anew(j):
    j.db.close()
    j.path.write_bytes(b"\0" * 9000)
    assert "no good copy" in B.mend(j.path) and not j.path.exists()


def test_a_good_or_a_new_journal_is_left_alone(j, tmp_path):
    assert B.mend(j.path) == "" and B.mend(tmp_path / "shadow" / "journal.sqlite") == ""


def test_a_journal_that_vanished_is_named(j):
    B.save(j.path)
    j.db.close()
    for x in j.path.parent.iterdir():
        x.unlink()
    assert "there was one" in B.mend(j.path)


def test_a_journal_somebody_else_uses_is_not_damaged(j, monkeypatch):
    def busy(*a, **k):
        raise sqlite3.OperationalError("database is locked")

    monkeypatch.setattr(B.sqlite3, "connect", busy)
    assert B.problem(j.path) == ""


def test_room(monkeypatch, tmp_path):
    monkeypatch.setattr(B, "LIVE", tmp_path)
    monkeypatch.setattr(B.shutil, "disk_usage", lambda p: type("", (), {"free": 10**9}))
    assert "1.0 GB" in B.room()
    monkeypatch.setattr(B.shutil, "disk_usage", lambda p: type("", (), {"free": 10**11}))
    assert B.room() == ""


def test_only_our_old_copies_go(monkeypatch, tmp_path):
    monkeypatch.setattr(B, "LIVE", tmp_path)
    monkeypatch.setattr(B, "now", lambda: datetime(2026, 12, 28, 14, 0, tzinfo=UTC))
    old, new = [f"202610{d:02d}-070500" for d in range(1, 9)], [f"202612{d:02d}-070500" for d in (22, 23)]
    for name in (*old, *new, "notes", "20261001"):
        (tmp_path / "code" / name).mkdir(parents=True)
        (tmp_path / "code" / name / "x.py").write_text("")
    gone = B.tidy(using=tmp_path / "code" / old[0])
    left = {x.name for x in (tmp_path / "code").iterdir()}
    assert sorted(gone) == old[1:5] and left == {*new, "notes", "20261001", old[0], *old[5:]}
