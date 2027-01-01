"""Word list and signals of ``veyra.research.intraday.sentiment``, on made-up data."""

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import sentiment as X
from veyra.research.intraday import sentiment_test as Q
from veyra.research.intraday import sentiment_text as T


@pytest.mark.parametrize(
    ("headline", "sign"),
    [
        ("Acme raises full-year outlook", 1),
        ("Acme cuts full-year outlook", -1),
        ("Acme wins approval for its new drug", 1),
        ("Acme profit falls 20%", -1),
        ("Acme costs fall 20%", 1),
        ("Acme Q2 EPS $1.10 vs $1.00 Est", 1),
        ("Acme Q2 EPS $0.90 vs $1.00 Est", -1),
        ("Acme to present at conference", 0),
    ],
)
def test_headline_sign(headline, sign):
    s = T.scores(headline, None)
    assert np.sign(s["hp"] - s["hn"]) == sign


def _articles(rows):
    """(security, session number, minute, tone, late)"""
    x = pl.DataFrame(rows, schema=["security_id", "s", "t", "a", "late"], orient="row")
    return x.with_columns(
        pl.col("s").cast(pl.Int32), pl.col("a").cast(pl.Float64), topic=pl.lit("other"), id=pl.int_range(pl.len()),
        session=pl.lit(date(2015, 1, 1)) + pl.duration(days=pl.col("s") - 100),
    ).sort("security_id", "s", "t", "id")  # fmt: skip


def _sector(ids, sessions):
    return pl.DataFrame({"security_id": ids}).join(pl.DataFrame({"s": sessions}, schema={"s": pl.Int32}), how="cross").with_columns(
        sector=pl.lit("XLK"), beta=pl.lit(1.0), beta_sec=pl.lit(1.0))  # fmt: skip


def test_signals_use_only_the_past():
    rows = [("A", 100, 50, 1.0, False), ("A", 103, 60, -1.0, False), ("A", 105, -60, 2.0, False), ("A", 105, 100, -3.0, False),
            ("A", 105, 360, 3.0, True), ("A", 106, -30, 3.0, False)]  # fmt: skip
    x, sec = _articles(rows), _sector(["A"], [105])
    o, d, c = (X.signals(x, w, sec).row(0, named=True) for w in ("open", "day", "close"))
    assert (o["L0"], o["b20"], o["C20"], o["prev"], o["t"]) == (2.0, 0.0, 2.0, -1.0, X.LAST_OPEN)
    assert (d["L0"], d["Lm"], d["b20"], d["t"]) == (-3.0, -3.0, 0.0, 105)
    # the article revised late never triggers
    assert (c["L0"], c["t_news"], c["b20"]) == (-3.0, 100, 0.0)


def test_later_articles_change_nothing():
    rng = np.random.default_rng(1)
    rows = [("AB"[i % 2], int(s), int(t), float(a), False) for i, (s, t, a) in
            enumerate(zip(rng.integers(100, 160, 400), rng.integers(-300, 380, 400), rng.normal(size=400), strict=True))]  # fmt: skip
    x, sec = _articles(rows), _sector(["A", "B"], list(range(100, 160)))
    for w in X.TIMES:
        full = X.signals(x, w, sec).filter(pl.col("s") < 140).drop("i").sort("security_id", "s")
        cut = X.signals(x.filter(pl.col("s") < 140), w, sec).drop("i").sort("security_id", "s")
        assert full.height > 20
        assert full.select(pl.exclude("DIS", "d5", "d55", "sd60", "Z60")).equals(cut.select(pl.exclude("DIS", "d5", "d55", "sd60", "Z60")))


def test_average_of_zeros_is_no_turn():
    a = [0.3, 0.1, -0.4, 0.0, 0.0, 0.0]
    R = X._Runs(np.array([0, 0, 0, 1, 1, 1]), np.arange(6), np.array(a))
    assert R.stats(np.array([3]), np.array([6]), 1)[1][0] == 0.0


def test_turn_confirm_and_cutoffs():
    e = pl.DataFrame({"L0": [1.0, 1.0, -1.0, -1.0, 1.0, 0.1], "b20": [-1.0, 1.0, 1.0, -1.0, None, -1.0], "b5": 0.0, "b60": 0.0, "prev": 0.0, "n60": [3, 3, 3, 3, 0, 3]})
    v = e.select(**{k: q for k, q in Q.turns(e).items() if k in ("turn", "confirm", "not confirmed", "first in 60 sessions")})
    assert v["turn"].to_list() == [1, 0, -1, 0, 0, 0]
    assert v["confirm"].to_list() == [0, 1, 0, -1, 0, 0]
    assert v["not confirmed"].to_list() == [1, 0, -1, 0, 1, 0]
    assert v["first in 60 sessions"].to_list() == [0, 0, 0, 0, 1, 0]
    # the thresholds of a year come from the year before
    e = pl.DataFrame({"session": [date(2014, 1, 1)] * 11 + [date(2015, 1, 1)] * 3, "L0": [float(i) for i in range(11)] + [9.0, 5.0, 1.0]})
    assert e.select(q=Q.tails(e, "L0"))["q"].to_list()[-3:] == [1, 0, -1]
