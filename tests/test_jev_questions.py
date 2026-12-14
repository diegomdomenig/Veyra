"""``jev.run`` with a custom question set: own cache folder, default paths unchanged. No
network: ``decide`` is mocked."""

from datetime import UTC, datetime

import polars as pl
import pytest

from veyra.news import jev


def test_default_cache_paths_are_unchanged(tmp_path, monkeypatch):
    monkeypatch.setattr(jev, "CACHE", tmp_path)
    assert jev.cache_dir() == tmp_path / "v1" / "anon"
    assert jev.cache_dir(True) == tmp_path / "v1" / "named"
    assert jev.cache_dir(False, "8k") == tmp_path / "v1" / "8k" / "anon"
    assert jev.cache_dir(False, "8k", jev.QUESTIONS) == tmp_path / "v1" / "8k" / "anon"
    assert jev.qset_tag(None) is None and jev.qset_tag(dict(jev.QUESTIONS)) is None


def test_custom_question_sets_get_their_own_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(jev, "CACHE", tmp_path)
    q1 = {"driver": {"type": "choice", "instructions": "x", "criteria": {"a": "A", "b": "B"}}}
    q2 = {"driver": {"type": "choice", "instructions": "y", "criteria": {"a": "A", "b": "B"}}}
    t1, t2 = jev.qset_tag(q1), jev.qset_tag(q2)
    assert t1 != t2 and t1.startswith("q-") and len(t1) == 14
    assert jev.qset_tag(q1, "drivers") == f"q-drivers-{t1[2:]}"
    assert jev.cache_dir(False, "8k", q1) == tmp_path / "v1" / "8k" / t1 / "anon"
    with pytest.raises(ValueError):
        jev.qset_tag(q1, "bad label")


def test_run_sends_the_question_set_and_caches_apart(tmp_path, monkeypatch):
    monkeypatch.setattr(jev, "CACHE", tmp_path)
    sent = []

    def fake_decide(text, questions=jev.QUESTIONS, retries=5):
        sent.append(questions)
        q = next(iter(questions))
        return {"answers": {q: {"type": "choice", "choice": "a", "confidence": 0.9,
                                "probabilities": {"a": 0.9, "b": 0.1}}},
                "usage": {"input_tokens": 10, "cost": 0.001}, "model": "m"}  # fmt: skip

    monkeypatch.setattr(jev, "decide", fake_decide)
    q = {"driver": {"type": "choice", "instructions": "x", "criteria": {"a": "A", "b": "B"}}}
    u = pl.DataFrame({"id": [1, 2], "security_id": ["S1", "S2"], "text": ["t1", "t2"],
                      "published": [datetime(2015, 3, 2, tzinfo=UTC)] * 2})  # fmt: skip
    out = jev.run(u, source="8k", questions=q, label="drv", workers=1)
    assert out.height == 2 and set(out["driver"]) == {"a"} and all(s is q for s in sent)
    d = jev.cache_dir(False, "8k", q, "drv")
    assert len(list(d.glob("part-*.parquet"))) == 1 and (d.parent / "questions.json").exists()
    assert jev.cached(False, "8k").is_empty()  # the default cache is untouched
    # a rerun skips cached units; the default set goes to the default folder
    sent.clear()
    assert jev.run(u, source="8k", questions=q, label="drv").height == 2 and not sent
    jev.run(u.head(1), source="8k", workers=1)
    assert sent == [jev.QUESTIONS] and jev.cached(False, "8k").height == 1
    assert not (jev.cache_dir(False, "8k").parent / "questions.json").exists()
