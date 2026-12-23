"""veyra.ingest.atomic: whole files or none, and logs whose last line was cut."""

from __future__ import annotations

import gzip
import json

import pytest

from veyra.ingest import atomic


def test_a_failed_write_keeps_the_old_file_and_leaves_no_rest(tmp_path, monkeypatch):
    p = tmp_path / "new" / "a.bin"
    atomic.write_bytes_atomic(p, b"old")
    assert p.read_bytes() == b"old"

    def broken(tmp, path):
        assert tmp.read_bytes() == b"new"  # written whole before the rename
        raise OSError("disk")

    monkeypatch.setattr(atomic, "_replace", broken)
    with pytest.raises(OSError):
        atomic.write_bytes_atomic(p, b"new")
    assert p.read_bytes() == b"old"
    assert [x.name for x in p.parent.iterdir()] == ["a.bin"]


def test_json_gz_roundtrip(tmp_path):
    p = tmp_path / "x" / "a.json.gz"
    atomic.write_json_gz(p, {"a": [1, "\u00e9"]})
    with gzip.open(p, "rt", encoding="utf-8") as f:
        assert json.load(f) == {"a": [1, "\u00e9"]}


def test_read_jsonl_leaves_out_a_line_cut_by_a_crash(tmp_path, caplog):
    p = tmp_path / "log.jsonl"
    assert atomic.read_jsonl(p) == []
    whole = json.dumps({"id": 1}) + "\n\n" + json.dumps({"id": 2}) + "\n"
    cut = '{"id": 3, "name": "\u00e9'.encode()[:-1]  # inside a character
    p.write_bytes(whole.encode() + cut)
    assert atomic.read_jsonl(p) == [{"id": 1}, {"id": 2}]
    assert "1 unreadable" in caplog.text
