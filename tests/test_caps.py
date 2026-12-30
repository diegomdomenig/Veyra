"""The credibility test of share counts (``veyra.sec.caps``) on small made-up lines, each after a
real case."""

from __future__ import annotations

import numpy as np
import pytest

from veyra.sec import caps as C

T = 200
DAYS = np.datetime64("2015-01-02", "D") + np.arange(T)
PX = 50.0
M = 1e6


def _known(*steps):
    """(count known per session, row since when) from (row, count) steps."""
    v, s = np.full((T, 1), np.nan), np.full((T, 1), -1)
    for r, x in steps:
        v[r:], s[r:] = x, r
    return v, s


def _run(cover=(), sheet=(), avg=(), classes=None, turnover=0.008, shares=100 * M, close=PX,
         split=None):  # fmt: skip
    """Share counts ``settle`` accepts, (T,) each: reported, classes, carried. ``shares``: the
    right count, for the dollar volume."""
    close = np.broadcast_to(np.asarray(close, float).reshape(-1, 1), (T, 1)).copy()
    dv = np.full((T, 1), turnover) * np.asarray(shares, float).reshape(-1, 1) * close
    sp = np.ones((T, 1)) if split is None else split
    out = C.settle(DAYS, close, dv, sp, [_known(*x) for x in (cover, sheet, avg)], classes)
    return [(a / close)[:, 0] for a in out]


def _classes(row, counts):
    """The sum over classes known from ``row``, all at one price."""
    v, s = _known((row, sum(counts) * PX))
    return v, s, [[(row, list(counts))]]


# ------------------------------------------------------------------ impossible counts


@pytest.mark.parametrize("wrong", [100e9, 0.1 * M, 10 * M, 1000 * M])
def test_a_slip_on_the_cover_gives_the_balance_sheet_count(wrong):
    """In thousands, in units for thousands, a digit short or over (Carnival, NetApp)."""
    r, _, _ = _run([(5, 99 * M), (100, wrong)], [(5, 98 * M), (100, 101 * M)], [(5, 97 * M)])
    assert np.isnan(r[:5]).all()
    assert (r[5:100] == 99 * M).all() and (r[100:] == 101 * M).all()


def test_every_count_wrong_gives_the_last_credible_one():
    r, _, c = _run([(5, 100 * M), (60, 100e9)], [(60, 101e9)])
    assert np.isnan(r[60:]).all()
    assert c[60:] == pytest.approx(100 * M)


def test_reports_that_agree_are_not_dropped_for_an_old_count():
    """Cortexyme 2026, EnteroMedics 2017: far fewer shares after a crash and a reverse split not
    on record; the old count speaks better for turnover, but it is not to be used."""
    r, _, c = _run([(5, 160 * M), (60, 16 * 0.7 * M)], [(60, 13 * M)], [(60, 9 * M)],
                   shares=np.where(np.arange(T) < 60, 160 * M, 600 * M))  # fmt: skip
    assert (r[60:] == 16 * 0.7 * M).all() and np.isnan(c[60:]).all()


def test_a_wrong_count_alone_is_not_used_outside_the_band():
    r, _, c = _run([(5, 100e9)])
    assert np.isnan(r).all() and np.isnan(c).all()


def test_the_verdict_does_not_change_between_reports():
    """Dollar volume moves daily: a count is judged when a count becomes known, not each day."""
    dv = np.full(T, 100 * M)
    dv[120:] *= 12  # a surge that would speak for a count 10 times as high
    r, _, _ = _run([(5, 100 * M)], [(5, 1000 * M)], shares=dv)
    assert (r[5:] == 100 * M).all()


# ------------------------------------------------------------------ real changes stay


@pytest.mark.parametrize("after", [60 * M, 130 * M, 240 * M])
def test_an_offering_merger_or_buyback_passes_on_the_cover(after):
    r, _, _ = _run([(5, 100 * M), (100, after)], [(5, 100 * M)], [(5, 100 * M)])
    assert (r[100:] == after).all()


def test_a_merger_of_more_passes_when_turnover_speaks_for_it():
    n = np.where(np.arange(T) < 90, 100 * M, 900 * M)
    r, _, _ = _run([(5, 100 * M), (100, 900 * M)], [(5, 100 * M)], shares=n)
    assert (r[100:] == 900 * M).all()


def test_new_shares_for_many_old_ones_pass_when_the_price_moved_as_much():
    """Wolfspeed 2025: one new share for about 120 old ones, no split on record."""
    close = np.where(np.arange(T) < 90, 1.0, 100.0)
    n = np.where(np.arange(T) < 90, 100 * M, 1 * M)
    r, _, _ = _run([(5, 100 * M), (100, 1 * M)], [(5, 100 * M), (100, 100 * M)],
                   [(5, 100 * M), (100, 100 * M)], close=close, shares=n)  # fmt: skip
    assert (r[100:] == 1 * M).all()


# ------------------------------------------------------------------ classes


def test_the_count_of_one_class_is_no_count_of_the_company():
    """Rocket: the balance sheet and the average count the listed class only."""
    r, c, _ = _run((), [(5, 10 * M)], [(5, 10.05 * M)], _classes(5, [10 * M, 90 * M]))
    assert np.isnan(r[5:]).all() and c[5:] == pytest.approx(100 * M)


def test_one_class_beside_a_total_is_kept_where_the_classes_add_up_to_it():
    r, c, _ = _run([(20, 100 * M)], (), (), _classes(5, [98 * M, 2 * M]))
    assert (r[20:] == 100 * M).all() and np.isnan(c[20:]).all()  # the later cover
    # IAC, Liberty Media: an average nearer to the sum than to the large class is no class's
    ok = C.judge({C.WEIGHTED: np.log(119 * M)}, np.log(100 * M * 0.008),
                 [np.log(111.7 * M), np.log(9.9 * M)], np.log(121.6 * M))  # fmt: skip
    assert ok == {C.WEIGHTED}


def test_the_sum_over_classes_is_used_before_a_count_of_one_class():
    """Coca-Cola Consolidated: 7.1 million common shares and 2.2 million of Class B; the sum is
    under 1.5 times the count of the listed class."""
    r, c, _ = _run([(5, 7.14 * M)], (), [(5, 9.3 * M)], _classes(5, [7.14 * M, 2.2 * M]),
                   shares=9.3 * M)  # fmt: skip
    assert np.isnan(r[5:]).all() and c[5:] == pytest.approx(9.34 * M)


def test_a_count_that_fell_while_the_others_stayed_is_refused():
    """Wells Fargo, August 2023: 1,823 million on the cover for 3,659 million."""
    same = [(5, 100 * M), (100, 99 * M)]
    r, _, _ = _run([(5, 100 * M), (100, 50 * M)], same, same)
    assert (r[100:] == 99 * M).all()
    fell = [(5, 100 * M), (100, 55 * M)]  # the others fell too
    assert (_run([(5, 100 * M), (100, 50 * M)], fell, fell)[0][100:] == 50 * M).all()
    close = np.where(np.arange(T) < 100, PX, 2 * PX)  # the price rose for it
    assert (_run([(5, 100 * M), (100, 50 * M)], same, same, close=close)[0][100:] == 50 * M).all()


def test_one_class_typed_wrong_leaves_the_last_sum():
    """Triple-S, March 2012: 432,179,582 class B shares on the cover for about 19 million."""
    v, s = np.full((T, 1), np.nan), np.full((T, 1), -1)
    counts = [(5, [9 * M, 20 * M]), (60, [9 * M, 432 * M]), (120, [9 * M, 19.5 * M])]
    for r, c in counts:
        v[r:], s[r:] = sum(c) * PX, r
    _, c, old = _run(classes=(v, s, [counts]), shares=29 * M)
    assert c[5:60] == pytest.approx(29 * M) and c[120:] == pytest.approx(28.5 * M)
    assert np.isnan(c[60:120]).all() and old[60:120] == pytest.approx(29 * M)
    # William Lyon, August 2019: beside such a page the total on the cover stays
    r, _, _ = _run([(62, 28.6 * M)], classes=(v, s, [counts]), shares=29 * M)
    assert (r[62:120] == 28.6 * M).all()


@pytest.mark.parametrize(
    ("now", "wrong"),
    [
        ([9.04, 432.2], True),  # Triple-S: one class
        ([33.0, 4817.4], True),  # William Lyon: the small class becomes the large one
        ([33000.0, 4830.0], True),  # Casella: both
        ([33.2, 4.9], False),
        ([80.0, 4.8], False),  # an offering
        ([33.0, 120.0], False),  # Ares, Landcadia: a merger paid in the other class
        ([90.0, 60.0], False),  # a merger
        ([33.0, 4.8, 900.0], False),  # a new class
    ],
)
def test_misprinted_class_pages(now, wrong):
    before = [9.04, 19.5] if now[0] == 9.04 else [33.0, 4.8]
    assert C._misprint([x * M for x in now], [x * M for x in before]) is wrong


def test_the_page_after_a_misprint_is_good_and_a_misprint_repeated_is_right():
    a, b = [9 * M, 20 * M], [9 * M, 432 * M]
    assert C._good_pages({5: a, 60: b, 120: a}) == [5, 120]
    assert C._good_pages({5: a, 60: b, 120: b, 180: b}) == [5, 120, 180]
    assert C._good_pages({5: a}) == [5] and C._good_pages({}) == []


# ------------------------------------------------------------------ splits


def _split(at, f):
    s = np.ones((T, 1))
    s[at] = f
    return s


def test_whole_ratios_are_splits_and_others_spin_offs():
    f = np.array([[2.0, 1.5, 0.1, 1.05, 1.08, 1.2847, 3.7311, 1.0, np.nan, 7.0, 1.25]])
    got = C.share_splits(f)[0]
    assert got.tolist() == [2.0, 1.5, 0.1, 1.05, 1.08, 1.0, 1.0, 1.0, 1.0, 7.0, 1.25]


def test_a_count_goes_through_a_split_but_not_through_a_spin_off():
    n = np.where(np.arange(T) < 80, 100 * M, 200 * M)
    r, _, _ = _run([(5, 100 * M)], split=_split(80, 2.0), shares=n)
    assert (r[5:80] == 100 * M).all() and (r[80:] == 200 * M).all()
    r, _, _ = _run([(5, 100 * M)], split=C.share_splits(_split(80, 1.2847)))
    assert (r[5:] == 100 * M).all()


def test_dated_splits_go_before_the_rule():
    days = np.array(["2015-08-14", "2015-08-17", "2015-08-18"], dtype="datetime64[D]")
    f = np.array([[1.0, 1.0], [2.8, 2.8], [2.0, 2.0]])
    got = C.share_splits(f, days, ["Z@2011-07-20", "X@2011-07-20"])
    assert got[:, 0].tolist() == [1.0, 3.0, 2.0] and got[:, 1].tolist() == [1.0, 1.0, 2.0]
    tyco = C.share_splits(np.full((1, 1), 2.0), np.array(["2012-10-01"], dtype="datetime64[D]"),
                          ["TYC@2004-01-02"])  # fmt: skip
    assert tyco[0, 0] == 1.0


def test_a_cover_count_of_the_split_day_is_in_the_old_shares():
    """U-Haul, 2022-11-10: 19.6 million shares in the whole report, ten for one that day."""
    n = np.where(np.arange(T) < 80, 20 * M, 200 * M)
    steps = [(5, 20 * M), (80, 20 * M)]
    r, _, _ = _run(steps, (), steps, split=_split(80, 10.0), shares=n)
    assert r[80:] == pytest.approx(200 * M)


def test_a_count_reported_in_the_new_shares_is_not_split_again():
    """AZZ 2012: 25.3 million on the cover of early July, the 2:1 ex-date at the month's end."""
    n = np.where(np.arange(T) < 60, 100 * M, 200 * M)
    r, _, _ = _run([(5, 100 * M), (60, 200 * M)], split=_split(80, 2.0), shares=n)
    assert (r[60:] == 200 * M).all()


def test_a_merger_that_doubled_the_count_is_no_split_made_ahead():
    """Holly 2011: 105 million after the merger, 53 million on average, then a 2:1 split."""
    n = np.where(np.arange(T) < 60, 100 * M, np.where(np.arange(T) < 80, 200 * M, 400 * M))
    r, _, _ = _run([(5, 100 * M), (60, 200 * M)], (), [(5, 100 * M), (60, 101 * M)],
                   split=_split(80, 2.0), shares=n)  # fmt: skip
    assert r[80:] == pytest.approx(400 * M)


# ------------------------------------------------------------------ point in time


def test_nothing_known_later_changes_an_earlier_verdict():
    rng = np.random.default_rng(3)
    steps = [(int(r), float(100 * M * 1000 ** int(rng.integers(-1, 2)))) for r in range(5, 190, 9)]
    kw = dict(sheet=[(r + 2, 100 * M) for r, _ in steps[::3]], split=_split(110, 2.0))
    full = _run(steps, **kw)
    for cut in (60, 111, 150):
        early = _run([s for s in steps if s[0] < cut],
                     sheet=[s for s in kw["sheet"] if s[0] < cut],
                     split=np.where(np.arange(T)[:, None] < cut, kw["split"], 1.0))  # fmt: skip
        for a, b in zip(full, early, strict=True):
            np.testing.assert_array_equal(a[:cut], b[:cut])


def test_a_spin_off_is_no_issuance():
    """Hewlett-Packard, 2015-11-02: the price fell by the factor 2.2 and the share count stayed."""
    from types import SimpleNamespace

    from veyra.research.alphas.fundamental import net_issuance

    n = 300
    close = np.where(np.arange(n) < 280, 22.0, 10.0)[:, None] * np.ones((1, 2))
    split = np.ones((n, 2))
    split[280] = [2.2, 2.0]  # the second line: a split, two shares for one
    count = np.where(np.arange(n)[:, None] < 280, 1e9, np.array([[1e9, 2e9]]))
    p = SimpleNamespace(close=close, split=split, ret=close, ids=["HPQ@1", "X@1"],
                        dates=np.datetime64("2014-10-01", "D") + np.arange(n))  # fmt: skip
    got = net_issuance(p, SimpleNamespace(fund=lambda _: count * close))
    np.testing.assert_allclose(got[-1], 0.0, atol=1e-9)
