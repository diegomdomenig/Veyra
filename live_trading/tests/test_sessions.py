"""Our own calendar, and what is done when the broker's says something else."""

from datetime import date, timedelta

import pytest
from veyra_live import sessions as S
from world import ny

MON = date(2026, 12, 28)
A, Z = MON - timedelta(days=45), MON + timedelta(days=20)


def test_the_table_is_researchs():
    cal = pytest.importorskip("veyra.qa.nyse_calendar")
    d = date(S.YEARS[0], 1, 1)
    early = cal.early_closes(*S.YEARS)
    while d <= date(S.YEARS[1], 12, 31):
        c = S.close(d)
        assert (c is not None) == cal.is_session(d), d
        assert c is None or (c.hour == 13) == (d in early), d
        d += timedelta(days=1)


def test_an_answer_like_ours_is_quiet():
    cal, why = S.settle(MON, S.ours(A, Z), A, Z)
    assert cal == S.ours(A, Z) and not why


def test_no_answer_leaves_ours():
    cal, why = S.settle(MON, {}, A, Z)
    assert cal == S.ours(A, Z) and len(why) == 1 + 1 and "ours is used" in why[0]


def test_a_closure_nobody_planned():
    past = date(2026, 12, 9)
    theirs = {d: c for d, c in S.ours(A, Z).items() if d != past}
    cal, why = S.settle(MON, theirs, A, Z)
    assert past not in cal and MON in cal and f"{past}" in why[0]


def test_today_is_a_session_if_either_says_so():
    theirs = {d: c for d, c in S.ours(A, Z).items() if d != MON}
    cal, why = S.settle(MON, theirs, A, Z)
    assert MON in cal and any("running" in x for x in why)
    sat = date(2026, 12, 26)
    cal, why = S.settle(sat, S.ours(A, Z) | {sat: ny(sat, 16, 0)}, A, Z)
    assert sat in cal and any("not by our calendar" in x for x in why)


def test_the_earlier_close_counts():
    for theirs, want in ((ny(MON, 13, 0), 13), (ny(MON, 17, 0), 16)):
        cal, why = S.settle(MON, S.ours(A, Z) | {MON: theirs}, A, Z)
        assert cal[MON].hour == want and why


def test_a_calendar_that_has_ended_says_so():
    d = date(2029, 1, 3)
    theirs = {d: ny(d, 16, 0)}
    cal, why = S.settle(d, theirs, d - timedelta(days=45), d + timedelta(days=20))
    assert cal == theirs and "extended" in why[0]


def test_hours_believe_an_earlier_close_the_second_time():
    answers = [ny(MON, 13, 0), ny(MON, 16, 0), None, ny(MON, 13, 0), ny(MON, 13, 0), ny(MON, 16, 0)]
    h = S.Hours(lambda a, b: {MON: x} if (x := answers.pop(0)) else {}, ny(MON, 16, 0), every=3600, confirm=0)
    h.look()
    assert h.close.hour == 16
    h.look()
    assert h.problem
    h.look()
    assert h.close.hour == 13
    h.look()  # not back again: what was sold is sold
    assert h.close.hour == 13 and not answers
    h.stop()


def test_hours_survive_a_broker_without_an_answer():
    def down(a, b):
        raise ConnectionError

    h = S.Hours(down, ny(MON, 16, 0), every=3600, confirm=0)
    h.look()
    assert h.close.hour == 16
    h.stop()
