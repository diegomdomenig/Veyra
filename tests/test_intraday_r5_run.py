"""The two-step runner of round 5: statistics, and the refusal to judge uncommitted rules."""

from __future__ import annotations

from datetime import date
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import r3, r5_run


def _trades(rng, n, days, shift):
    d = rng.integers(0, days, n)
    return pl.DataFrame({
        "session": [date.fromordinal(date(2015, 1, 1).toordinal() + int(i)) for i in d],
        "gross": rng.normal(shift, 0.01, n), "weight": np.ones(n), "frac": np.full(n, 0.5),
    })  # fmt: skip


def _sessions(days):
    return np.datetime64("2015-01-01") + np.arange(days)


def test_t_matches_the_engine():
    rng = np.random.default_rng(1)
    t, ses = _trades(rng, 4000, 300, 0.001), _sessions(300)
    s, w, g = r5_run._sums(t, ses)
    ref = r3.cut_stats(g / 1e4, g / 1e4, w, s, ses.size, 2)
    assert r5_run.mean(t) == pytest.approx(ref["bps"], abs=0.06)
    assert r5_run.tstat(t, ses, 2) == pytest.approx(ref["t"], abs=0.1)


def test_difference_uses_the_common_days():
    rng, ses = np.random.default_rng(2), _sessions(200)
    a = _trades(rng, 5000, 200, 0.0)
    day = {d: x for d, x in zip(sorted(set(a["session"])), rng.normal(0, 0.05, 200), strict=False)}
    shock = pl.col("session").replace_strict(day, return_dtype=pl.Float64)
    a = a.with_columns(pl.col("gross") + shock)
    b = a.with_columns(pl.col("gross") - 0.0005)
    r = r5_run.difference(a, b, ses, 0)
    assert r["diff"] == pytest.approx(5.0) and (r["t"] is None or r["t"] > 1e3)
    assert abs(r5_run.tstat(a, ses, 0)) < 5  # the shock is common, so it cancels only above
    assert r5_run.difference(a.head(0), b, ses, 0) == {"diff": None, "t": None}


def test_judge_needs_committed_rules(monkeypatch):
    fake = SimpleNamespace(VARIANTS=[])
    monkeypatch.setattr(r5_run, "_module", lambda name: fake)
    monkeypatch.setattr(r5_run, "uncommitted", lambda: ["rules/f999_x.py"])
    with pytest.raises(PermissionError, match="f999"):
        r5_run.run("f999_x", (2012,), ledger=True)


def test_uncommitted_sees_a_new_module(monkeypatch):
    here = r5_run.Path(r5_run.__file__).resolve().parent
    f = here / "rules" / "_test_only_not_committed.py"
    f.write_text("x = 1\n", encoding="utf-8")
    try:
        monkeypatch.setitem(r5_run.sys.modules, "zz_new", SimpleNamespace(__file__=str(f)))
        assert any(b.endswith(f.name) for b in r5_run.uncommitted())
    finally:
        f.unlink()
