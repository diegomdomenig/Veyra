"""The texts of the news: every version kept with the time of its first sight, and nothing that goes wrong there reaches the feed."""

import json
import os
import shutil
import sqlite3
import sys
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from test_feeds import until  # noqa: E402
from test_news import DAY, World, feed, refs, stamp  # noqa: E402
from test_news import raw as bare  # noqa: E402
from veyra_live import edgar, news  # noqa: E402
from veyra_live import newstext as T  # noqa: E402
from veyra_live.newstext import check, start, stop  # noqa: E402 - before ``conftest`` takes them away

LATER = DAY + timedelta(days=30)


def raw(i, minutes=0.0, body="<p>Words</p>", **kw):
    return bare(i, minutes, **kw) | {"body": body, "teaser": "Short", "author": "Somebody", "url": f"https://x/{i}", "tags": ["a tag"]}


@pytest.fixture
def w(monkeypatch, tmp_path):
    """Massive with a clock of its own, the feed on it, and the thread that keeps the texts."""
    w = World()
    w.articles, w.path, w.said = [raw(1, -600), raw(2, -5)], tmp_path / "text.sqlite", []
    for m in (news, edgar, T):
        monkeypatch.setattr(m, "now", lambda: w.now)
    monkeypatch.setattr(edgar.time, "sleep", lambda s: None)
    monkeypatch.setattr(T, "AGAIN", 0.05)
    monkeypatch.setattr(T, "TICK", 0.05)
    monkeypatch.setattr(T, "PATIENCE", 0.05)
    monkeypatch.setattr(T, "alert", lambda text, critical=None: w.said.append((text, critical)))
    monkeypatch.setattr(news, "ANSWERS", [])
    w.k = T.Keeper(w.path)
    w.k.start()
    news.ANSWERS.append(w.k.take)
    with feed(w, tmp_path) as w.feed:
        yield w
    w.k.leave()


def go(w, *articles, settle=True, **by):
    """The next poll, ``by`` so much later, with these articles more."""
    w.now += timedelta(**by)
    w.articles += articles
    began = time.monotonic()
    new = w.feed.poll()
    assert time.monotonic() - began < 1 and "articles" not in w.feed.health().failing
    if settle:
        until(lambda: w.k._looks and w.k._looks[-1][0] == w.now and not w.k._waiting)
    return refs(new)


def rows(w, **kw):
    return T.known(LATER, every=True, path=w.path, **kw)


def seen(w, i):
    """(got, absent, live) of the versions of an article, in minutes after ``DAY``."""
    m = lambda t: t and (t - DAY).total_seconds() / 60  # noqa: E731
    return [(m(g), m(a), v) for j, g, a, v in rows(w).select("id", "got", "absent", "live").iter_rows() if j == i]


# ---- what is kept


def test_what_was_there_at_the_start_was_not_seen_live_and_the_rest_was(w):
    go(w)
    go(w, raw(3, 0.5), minutes=1)
    assert seen(w, 1) == seen(w, 2) == [(0, None, False)] and seen(w, 3) == [(1, 0, True)]
    x = rows(w).filter(id=3).row(0, named=True)
    assert (x["title"], x["teaser"], x["body"], x["author"], x["tickers"], x["tags"]) == (
        "Something", "Short", "<p>Words</p>", "Somebody", ["AAA"], ["a tag"])  # fmt: skip
    assert x["published"] == DAY + timedelta(seconds=30) and x["seen"] == x["got"] == w.now
    assert rows(w).filter(id=1)["seen"].to_list() == [None]


def test_every_version_stays_beside_the_first(w):
    go(w)
    go(w, raw(3, 0.5), minutes=1)
    w.articles[-1] = raw(3, 0.5, body="<p>Other words</p>", revised=0.7)
    go(w, minutes=1)
    w.articles[-1] = raw(3, 0.5, body="<p>Other words</p>", revised=0.7) | {"tags": []}  # changed without saying so
    go(w, minutes=1)
    for _ in range(3):
        go(w, seconds=5)
    assert seen(w, 3) == [(1, 0, True), (2, 1, True), (3, 2, True)]
    assert rows(w).filter(id=3)["body"].to_list() == ["<p>Words</p>"] + 2 * ["<p>Other words</p>"]
    assert rows(w).filter(id=3)["version"].to_list() == [1, 2, 3]


def test_two_records_of_one_article_in_the_same_answer_are_both_kept(w):
    """Massive's list has such pairs: the earlier text a few seconds later in ``published``."""
    go(w, raw(3, -2, body="new", revised=1), raw(3, -1.9, body="old"))
    for _ in range(3):
        go(w, seconds=5)
    assert rows(w).filter(id=3)["body"].to_list() == ["old", "new"]
    assert T.known(LATER, path=w.path).filter(id=3)["body"].to_list() == ["new"]  # the latest by ``last_updated``, as in the history


def bodies(w, i, *minutes):
    """What the article said so many minutes after ``DAY``, as far as known then."""
    return [T.known(DAY + timedelta(minutes=m), path=w.path).filter(id=i)["body"].to_list() for m in minutes]


def returns(w):
    with sqlite3.connect(w.path) as db:
        x = db.execute("SELECT id, at, live FROM returns ORDER BY at").fetchall()
    db.close()
    return [(i, (datetime.fromisoformat(at) - DAY).total_seconds() / 60, live) for i, at, live in x]


def test_contents_that_come_back_count_again_and_not_before(w):
    """One faulty answer under the same ``last_updated``, or an article that is put back to what it was."""
    go(w, raw(3, -2, body="A"))
    for body in "BBAAB":
        w.articles[-1] = raw(3, -2, body=body, tickers=("AAA",) if body == "A" else ())
        go(w, minutes=1)
    assert bodies(w, 3, 0, 0.99, 1, 2, 2.99, 3, 4.99, 5, 60) == [["A"], ["A"], ["B"], ["B"], ["B"], ["A"], ["A"], ["B"], ["B"]]
    assert seen(w, 3) == [(0, None, False), (1, 0, True)] and returns(w) == [(3, 3, 1), (3, 5, 1)]
    assert rows(w).filter(id=3)["current"].to_list() == [False, True]
    assert T.known(DAY + timedelta(minutes=4), every=True, path=w.path).filter(id=3)["current"].to_list() == [True, False]


def test_an_answer_that_the_feed_refuses_is_not_kept(w):
    go(w, *(raw(i, -i / 10) for i in range(3, 203)))
    good, w.articles = w.articles, [r | {"tickers": []} for r in w.articles]
    w.now += timedelta(minutes=1)
    w.feed.poll()
    assert "have tickers" in w.feed.health().failing["articles"]
    w.articles = good
    go(w, raw(900, 1.5), minutes=1)
    assert len(rows(w)) == 203 and not returns(w) and rows(w)["n_tickers"].min() == 1
    assert seen(w, 900) == [(2, 0, True)]  # and it is no look


def test_contents_that_come_back_while_the_disk_is_full(w, monkeypatch):
    go(w, raw(3, -2, body="A"))
    with monkeypatch.context() as m:
        m.setattr(w.k._store, "add", lambda *a: 1 / 0)
        for body in "BA":
            w.articles[-1] = raw(3, -2, body=body)
            go(w, minutes=1, settle=False)
        until(lambda: w.k.failures and w.k._queue.empty())
    go(w, minutes=1)
    assert bodies(w, 3, 0, 1, 2, 3) == [["A"], ["B"], ["A"], ["A"]] and returns(w) == [(3, 2, 1)]


@pytest.mark.parametrize("by", ["the next start", "a catch-up"])
def test_contents_that_came_back_while_nobody_watched(w, monkeypatch, by):
    go(w, raw(3, -2, body="A"))
    w.articles[-1] = raw(3, -2, body="B")
    go(w, minutes=1)
    w.articles[-1] = raw(3, -2, body="A")
    w.k.leave()
    w.now += timedelta(hours=10)
    if by == "a catch-up":
        monkeypatch.setattr(T, "FIRST", DAY - timedelta(days=3))
        T.catch_up(w.path, Massive(w))
        T.catch_up(w.path, Massive(w))
    else:
        w.k = T.Keeper(w.path)
        w.k.start()
        news.ANSWERS[:] = [w.k.take]
        go(w)
    assert returns(w) == [(3, 601, 0)] and bodies(w, 3, 600, 601) == [["B"], ["A"]]


def test_a_list_that_swings_to_and_fro_does_not_fill_the_disk(w, monkeypatch, caplog):
    monkeypatch.setattr(T, "FLIPS", 4)
    go(w, raw(3, -2, body="A"))
    for i in range(12):
        w.articles[-1] = raw(3, -2, body="AB"[i % 2])
        go(w, seconds=5)
    assert len(returns(w)) == 3 and caplog.text.count("swings") == 1


def test_an_old_article_found_when_everything_is_read_again_was_seen_live(w):
    go(w)
    for _ in range(4):
        go(w, minutes=1)
    w.articles.append(raw(4, -300))
    assert go(w, seconds=30) == [] and not seen(w, 4)  # the two hours do not have it
    assert go(w, seconds=30) == ["4"]
    assert seen(w, 4) == [(5, 0, True)]  # the looks between did not reach so far back


def test_an_old_article_that_no_look_could_have_shown_for_long_was_not_seen_live(w, monkeypatch):
    """The short answers go on, those with everything do not."""
    monkeypatch.setattr(news, "WHOLE", timedelta(minutes=16))
    go(w)
    for _ in range(15):
        go(w, raw(100 + len(w.articles), (w.now - DAY).total_seconds() / 60), minutes=1)
    w.articles.append(raw(4, -300))
    assert go(w, minutes=1) == ["4"]
    assert seen(w, 4) == [(16, None, False)]


def test_an_answer_says_what_was_there_when_it_was_asked_for(w, monkeypatch):
    """Not when it came: what appeared on its way is not in it."""
    fetch = w.fetch

    def slow(path, params):
        x = fetch(path, params)
        if "news" in path:
            w.now += timedelta(seconds=6)
        return x

    monkeypatch.setattr(w.feed, "_fetch", slow)
    go(w, settle=False)
    until(lambda: w.k._looks and not w.k._waiting)
    w.articles.append(raw(3, 0.05))
    w.now += timedelta(seconds=54)
    w.feed.poll()
    until(lambda: len(w.k._sights) == 3 and not w.k._waiting)
    assert seen(w, 3) == [(pytest.approx(66 / 60), 0, True)]  # asked at 0 and 60 seconds, answered at 6 and 66


def test_after_a_break_nothing_counts_as_seen_live(w):
    go(w)
    w.down = {"/benzinga/v2/news"}
    w.now += timedelta(minutes=2)
    w.feed.poll()
    w.down = set()
    go(w, raw(3, 1), seconds=30)
    go(w, raw(4, 3), minutes=1)
    assert seen(w, 3) == [(2.5, None, False)] and seen(w, 4) == [(3.5, 2.5, True)]


def test_a_new_feed_in_the_same_program_leaves_no_gap(w, tmp_path):
    """New norms at 09:15 make the strategy and its feeds begin anew."""
    go(w)
    w.feed.drop()
    with feed(w, tmp_path) as w.feed:
        go(w, raw(3, 0.2), seconds=20)
    assert seen(w, 3) == [(pytest.approx(1 / 3), 0, True)] and seen(w, 1) == [(0, None, False)]


def test_a_restart_changes_no_time(w, tmp_path):
    go(w)
    go(w, raw(3, 0.5), minutes=1)
    w.k.leave()
    news.ANSWERS[:] = [(again := T.Keeper(w.path)).take]
    again.start()
    w.k = again
    with feed(w, tmp_path) as w.feed:
        go(w, raw(4, 1.5), minutes=1)
    assert seen(w, 3) == [(1, 0, True)] and seen(w, 4) == [(2, None, False)]


def test_odd_records_are_kept_or_cost_only_themselves(w, caplog):
    half = "half of a pair \ud83d"
    go(w, raw(3, -1, body=half, title=half, channels=[half]), raw(4, -1) | {"body": {"new": "layout"}, "tags": "one", "tickers": None},
       raw(5, -1) | {"published": "yesterday"}, raw(6, -1) | {"author": None, "channels": [None, 7]})  # fmt: skip
    x = {r["id"]: r for r in rows(w).iter_rows(named=True)}
    assert x.keys() == {1, 2, 3, 4, 6} and x[3]["title"] == x[3]["body"] == x[3]["channels"][0] == "half of a pair ?"
    assert json.loads(x[4]["body"]) == {"new": "layout"} and x[4]["tags"] == ["one"] and x[4]["tickers"] == []
    assert x[6]["author"] is None and x[6]["channels"] == ["7"]
    go(w, seconds=5)
    assert caplog.text.count("1 records not understood") == 1


# ---- what goes wrong. In all of it ``go`` sees that the feed answers at once and has its articles


def holding(w):
    return lambda: w.k._why and w.k._waiting


def test_a_locked_file_costs_nothing_but_time(w, monkeypatch, caplog):
    go(w)
    other = sqlite3.connect(w.path)
    other.execute("BEGIN EXCLUSIVE")
    assert go(w, raw(3, 0.5), minutes=1, settle=False) == ["3"]
    until(holding(w))
    w.articles[-1] = raw(3, 0.5, body="later", revised=1)
    go(w, minutes=1, settle=False)
    assert go(w, raw(4, 2.5), minutes=1, settle=False) == ["4"]
    until(lambda: len(w.k._waiting) >= 3)
    other.rollback()
    other.close()
    go(w, minutes=1)
    assert seen(w, 3) == [(1, 0, True), (2, 1, True)] and seen(w, 4) == [(3, 2, True)]  # also the version that is no more on the list
    assert caplog.text.count("not written") == 1 and "locked" in caplog.text and "written again" in caplog.text
    assert w.k.failures and "Words" not in caplog.text and "Something" not in caplog.text


def test_a_full_disk(w, monkeypatch):
    go(w)
    free = [0]
    monkeypatch.setattr(T.shutil, "disk_usage", lambda p: SimpleNamespace(free=free[0]))
    assert go(w, raw(3, 0.5), minutes=1, settle=False) == ["3"]
    until(holding(w))
    assert "GB left" in w.k._why and not seen(w, 3)  # a little is left for the journal
    free[0] = 10**12
    go(w, minutes=1)
    assert seen(w, 3) == [(1, 0, True)]


def test_a_disk_that_is_full_in_the_middle_of_a_write(w, monkeypatch):
    go(w)
    real = w.k._store._open

    def small():
        monkeypatch.undo()
        db = real()
        db.execute("PRAGMA max_page_count = 1")  # as many as there are
        return db

    with monkeypatch.context() as monkeypatch:
        monkeypatch.setattr(w.k._store, "_open", small)
        full = go(w, *(raw(i, 0.5, body="long " * 3000) for i in range(3, 9)), minutes=1, settle=False)
        until(lambda: w.k._why)  # set a moment after the failure is counted
    assert full and "full" in w.k._why
    go(w, minutes=1)  # the connection made after it has no such limit
    assert all(seen(w, i) == [(1, 0, True)] for i in range(3, 9))


@pytest.mark.parametrize("when", ["before", "during"])
def test_a_damaged_file_is_put_aside_and_what_we_know_goes_into_a_new_one(w, when):
    store = w.k._store

    def broken(*a):
        """In the thread that has the file open."""
        store.close()
        w.path.write_bytes(b"this is no database " * 1000)
        del store.add
        return store.add(*a)

    if when == "during":
        go(w)
    store.add = broken
    assert go(w, raw(3, 0.5), minutes=1, settle=False)[-1] == "3"
    until(lambda: w.k.failures)
    go(w, minutes=1, settle=False)
    go(w, minutes=5)
    assert len(list(w.path.parent.glob("text-damaged-*.sqlite"))) == 1 and "damaged" in w.said[0][0]
    assert [c for _, c in w.said] == [False]  # the word "disk" in a reason would make it urgent
    first = [(0, None, False)] if when == "during" else [(1, None, False)]
    assert seen(w, 1) == seen(w, 2) == first and seen(w, 3) == ([(1, 0, True)] if when == "during" else first)


def test_a_slow_disk_makes_the_feed_wait_for_nothing(w, monkeypatch, caplog):
    go(w)
    monkeypatch.setattr(w.k._queue, "maxsize", 3)
    real, free = w.k._store.add, threading.Event()
    monkeypatch.setattr(w.k._store, "add", lambda *a: free.wait(10) and real(*a))
    assert go(w, raw(3, 0.05), seconds=5, settle=False) == ["3"]
    until(w.k._queue.empty)
    for i in range(6):
        assert go(w, raw(4 + i, 0.1 + i / 12), seconds=5, settle=False) == [str(4 + i)]
    assert w.k.dropped == 3
    free.set()
    until(w.k._queue.empty)
    go(w, seconds=5)
    assert [x[0][0] * 60 for i in range(3, 10) if (x := seen(w, i))] == pytest.approx([5, 10, 15, 20, 40, 40, 40])
    assert seen(w, 9) == [(pytest.approx(40 / 60), pytest.approx(20 / 60), True)]  # somewhere between: what was left out is no look
    assert "3 answers were left out" in caplog.text


def test_any_exception_in_the_thread_is_its_own_affair(w, monkeypatch):
    go(w)
    monkeypatch.setattr(T, "_read", lambda raw: 1 / 0)
    assert go(w, raw(3, 0.5), minutes=1, settle=False) == ["3"]
    until(lambda: w.k.failures)
    monkeypatch.undo()
    assert w.k.is_alive()


def test_a_dead_thread_does_not_hurt_the_feed(w):
    go(w)
    w.k.leave()
    for i in range(3, 3 + T.QUEUE + 5):
        assert go(w, raw(i, (i - 2) / 60), seconds=1, settle=False) == [str(i)]
    assert w.k.dropped == 5


def test_too_many_wait_for_the_disk(w, monkeypatch):
    monkeypatch.setattr(T, "MOST", 3)
    monkeypatch.setattr(w.k._store, "add", lambda *a: 1 / 0)
    go(w, *(raw(i, -1) for i in range(3, 9)), settle=False)
    until(lambda: w.k._why)  # set a moment after the failure is counted
    assert len(w.k._waiting) == 3 and len(w.k.lost) == 5


@pytest.fixture
def looked(w, monkeypatch):
    """The session's round looks every time."""
    monkeypatch.setattr(T, "_keeper", w.k)
    monkeypatch.setattr(T, "_looked", 0.0)
    monkeypatch.setattr(T, "_bad", False)
    monkeypatch.setattr(T, "_told", False)
    monkeypatch.setattr(T, "LOOK", 0.0)
    monkeypatch.setattr(T, "check", check)
    go(w)
    T.check()
    assert not w.said


def told(w, *words):
    for _ in range(3):
        T.check()
    ((text, critical),) = w.said
    assert critical is False and all(x in text for x in (*words, "Trades are not affected"))


def test_the_owner_hears_once_of_writes_that_fail(w, looked, monkeypatch):
    monkeypatch.setattr(w.k._store, "add", lambda *a: (_ for _ in ()).throw(OSError("the disk is gone")))
    go(w, raw(3, 0.5), minutes=1, settle=False)
    until(lambda: w.k.failures > 2)
    T.check()
    assert not w.said  # it may pass
    monkeypatch.setattr(T, "TOLD", 0.0)
    told(w, "no write has worked", "the disk is gone")


def test_the_owner_hears_once_of_a_write_that_never_returns(w, looked, monkeypatch):
    hang = threading.Event()
    monkeypatch.setattr(w.k._store, "add", lambda *a: hang.wait(10))
    go(w, raw(3, 0.5), minutes=1, settle=False)
    until(lambda: w.k._waiting)
    threading.Event().wait(0.06)  # ``time.sleep`` does nothing here
    T.check()
    assert not w.said
    monkeypatch.setattr(T, "HUNG", 0.02)
    began = time.monotonic()
    told(w, "stood still")
    assert time.monotonic() - began < 0.1
    hang.set()


def test_the_owner_hears_once_of_a_dead_thread(w, looked):
    w.k.leave()
    told(w, "has ended")


def test_a_sleep_of_the_pc_is_no_trouble(w, looked, monkeypatch):
    """Right after it the thread has given no sign of life for long; a minute later it has."""
    looks = iter(["stood still", "", "stood still", "", "stood still", "stood still"])
    monkeypatch.setattr(w.k, "trouble", lambda: next(looks))
    for _ in range(5):
        T.check()
    assert not w.said
    T.check()  # the second look in a row: still told, after the sleeps before
    assert len(w.said) == 1


def test_the_thread_gives_signs_of_life_without_news(w, looked):
    first = w.k._beat
    until(lambda: w.k._beat > first)
    assert w.k.trouble() == ""


def test_a_look_a_minute_is_enough(w, looked, monkeypatch):
    monkeypatch.setattr(T, "LOOK", 60.0)
    w.k.leave()
    T.check()
    assert not w.said
    monkeypatch.setattr(T, "_keeper", None)
    monkeypatch.setattr(T, "LOOK", 0.0)
    T.check()  # before the start and after the end
    assert not w.said


@pytest.mark.parametrize("how", ["well", "dead", "hangs"])
def test_the_end_always_says_what_became_of_it(w, monkeypatch, caplog, how):
    caplog.set_level("INFO")
    go(w)
    hang = threading.Event()
    if how == "dead":
        w.k._over.set()
        w.k.join(5)
    if how == "hangs":
        monkeypatch.setattr(w.k._store, "add", lambda *a: hang.wait(5))
        go(w, raw(3, 0.5), minutes=1, settle=False)
        until(lambda: w.k._waiting)
    w.k.leave(0.2)
    (x,) = [r for r in caplog.records if "new versions written" in r.message]
    assert "last write 08:00:00" in x.message and (x.levelname == "INFO") == (how == "well")
    assert {"well": "written", "dead": "had ended before", "hangs": "did not wait"}[how] in x.message
    hang.set()


def test_the_end_writes_what_waits(w, monkeypatch):
    go(w)
    monkeypatch.setattr(T, "AGAIN", 1e6)
    with monkeypatch.context() as m:
        m.setattr(w.k._store, "add", lambda *a: 1 / 0)
        go(w, raw(3, 0.5), minutes=1, settle=False)
        until(lambda: w.k._why)  # set a moment after the failure is counted
    go(w, raw(4, 1.5), minutes=1, settle=False)
    until(lambda: len(w.k._waiting) >= 2)
    assert not seen(w, 3)  # the next try would be much later
    w.k.leave()
    assert seen(w, 3) == [(1, 0, True)] and seen(w, 4) == [(2, 1, True)]


def test_the_end_waits_for_a_moment_only(w, monkeypatch):
    go(w)
    hang = threading.Event()
    monkeypatch.setattr(w.k._store, "add", lambda *a: hang.wait(5))
    go(w, raw(3, 0.5), minutes=1, settle=False)
    began = time.monotonic()
    w.k.leave(0.2)
    assert time.monotonic() - began < 1
    hang.set()


# ---- gaps


class Massive:
    """The list in pages of two."""

    def __init__(self, w):
        self.w, self.asked, self.bad = w, [], {}

    def __call__(self, path, params=None):
        self.asked.append(params)
        if e := self.bad.pop(len(self.asked), None):
            raise e
        if params:
            self.found = [r for r in self.w.articles if params["published.gte"] <= r["published"] <= params["published.lte"]]
        page, self.found = self.found[:2], self.found[2:]
        return {"status": "OK", "results": page} | ({"next_url": "https://more"} if self.found else {})


@pytest.fixture
def m(w, monkeypatch):
    monkeypatch.setattr(T, "FIRST", DAY - timedelta(days=3))
    w.now = DAY + timedelta(hours=3)  # 11:00
    return Massive(w)


def test_a_gap_is_filled_and_marked(w, m):
    w.articles += [raw(3, 30), raw(4, 60), raw(5, 170)]
    assert T.catch_up(w.path, m) == (4, 4)  # the fifth is of 10:50: the feed will see it
    assert seen(w, 3) == [(180, None, False)] and not seen(w, 5)
    assert rows(w)["seen"].null_count() == 4 and "0 of them seen live" in T.count(w.path)
    w.now += timedelta(days=9)
    w.articles += [raw(6, 60 * 24 * 8)]
    assert T.catch_up(w.path, m) == (6, 2)  # a week is read again, as far as the first day
    w.now += timedelta(days=1)
    w.articles += [raw(7, 60 * 24 * 3)]  # entered late
    assert T.catch_up(w.path, m) == (2, 1)
    assert [a["published.gte"] for a in m.asked if a] == [stamp(DAY - timedelta(days=3))] * 2 + [stamp(DAY + timedelta(days=2, minutes=165))]


def test_a_catch_up_does_not_touch_what_was_seen_live(w, m):
    w.now = DAY
    go(w)
    go(w, raw(3, 0.5), minutes=1)
    w.articles[-1] = raw(3, 0.5, body="later", revised=60)
    w.now += timedelta(hours=9)
    assert T.catch_up(w.path, m) == (3, 1)
    assert seen(w, 3) == [(1, 0, True), (541, None, False)]


def test_a_catch_up_that_breaks_off_keeps_what_it_has_and_goes_on_there(w, m, monkeypatch):
    monkeypatch.setattr(T, "BACK", timedelta(0))
    w.articles += [raw(i, i) for i in range(3, 9)]
    m.bad = {3: ConnectionError("Massive is down")}
    with pytest.raises(ConnectionError):
        T.catch_up(w.path, m)
    assert rows(w)["id"].to_list() == [1, 2, 3, 4]
    assert T.catch_up(w.path, m) == (5, 4)


def test_an_answer_that_cannot_be_right_moves_nothing(w, m):
    T.catch_up(w.path, m)
    w.now += timedelta(days=2)
    w.articles, kept = [], w.articles
    with pytest.raises(ValueError, match="cannot be right"):
        T.catch_up(w.path, m)
    w.articles = [{"id": 1}]
    with pytest.raises(ValueError, match="cannot be right"):
        T.catch_up(w.path, lambda *a: {"results": w.articles})
    w.articles = [*kept, raw(3, 10)]
    assert T.catch_up(w.path, m) == (3, 1)


def test_near_the_auctions_it_waits(w, m):
    w.now = datetime(2026, 11, 10, 9, 20, tzinfo=news.NY)
    waits = []

    class Over(threading.Event):
        def wait(self, s):
            waits.append(s)
            w.now += timedelta(minutes=5)

    assert T.catch_up(w.path, m, Over()) == (2, 2) and len(waits) == 5


@pytest.mark.parametrize("day, times", [
    ((2026, 11, 10), {(9, 9): False, (9, 10): True, (9, 44): True, (9, 45): False, (12, 50): False, (15, 34): False, (15, 35): True,
                      (16, 4): True, (16, 5): False}),
    ((2026, 11, 27), {(9, 20): True, (12, 34): False, (12, 35): True, (13, 4): True, (13, 5): False, (15, 50): False}),  # closes at 13:00
    ((2026, 11, 26), {(9, 20): False, (15, 50): False}), ((2026, 11, 14), {(9, 20): False, (15, 50): False})])  # fmt: skip
def test_the_hours_that_belong_to_the_orders(day, times):
    assert {t: T.busy(datetime(*day, *t, tzinfo=news.NY)) for t in times} == times


def test_it_tries_until_it_gets_through(monkeypatch, tmp_path):
    n = []
    monkeypatch.setattr(T, "RETRY", 0.01)
    monkeypatch.setattr(T, "catch_up", lambda *a, **k: n.append(1) or (len(n) < 3 and 1 / 0))
    T._catching(tmp_path / "x", threading.Event())
    assert len(n) == 3


def test_the_command(monkeypatch, tmp_path, w, m, capsys):
    monkeypatch.setattr(T.count, "__defaults__", (w.path,))
    copied = []
    monkeypatch.setattr(T, "copy", lambda: copied.append(1))  # the real one would copy the real file
    monkeypatch.setattr(T.time, "sleep", lambda s: None)
    phone = []
    monkeypatch.setattr(T.alerts, "start", phone.append)
    monkeypatch.setattr(T, "catch_up", lambda: 1 / 0)
    assert T.main([]) == 1
    real = T.Store(w.path, 1)
    real.add([(T.read(raw(1)), T.Sight(DAY, None, False))])
    real.close()
    monkeypatch.setattr(T, "catch_up", lambda: None)
    assert T.main([]) == 0 and T.main(["--count"]) == 0
    said = capsys.readouterr().out
    assert len(phone) == 2  # not for ``--count``
    assert len(copied) == 1  # nor after a failure
    assert "1 articles in 1 versions" in said and "Something" not in said


def test_a_copy_a_week(tmp_path, monkeypatch):
    path, at = tmp_path / "news" / "text.sqlite", [DAY]
    monkeypatch.setattr(T, "now", lambda: at[0])
    assert T.copy(path) is None  # nothing to copy yet
    path.parent.mkdir(exist_ok=True)
    made = []
    for i in range(1, 5):
        s = T.Store(path, 1)
        s.add([(T.read(raw(i)), T.Sight(DAY, DAY, False))])
        s.close()
        made.append(T.copy(path))
        os.utime(made[-1], (at[0].timestamp(),) * 2)
        at[0] += timedelta(days=6)
        assert T.copy(path) is None
        at[0] += timedelta(days=1, minutes=1)
    assert T.copies(path) == made[:1:-1] and sorted(x.name for x in made[0].parent.iterdir()) == [x.name for x in made[2:]]
    assert set(T.known(at[0], path=made[3])["id"]) == {1, 2, 3, 4} and set(T.known(at[0], path=made[2])["id"]) == {1, 2, 3}


def test_a_copy_that_fails_leaves_the_old_one_and_is_told(w, tmp_path, monkeypatch, capsys):
    path = tmp_path / "news" / "text.sqlite"
    path.parent.mkdir(exist_ok=True)
    s = T.Store(path, 1)
    s.add([(T.read(raw(1)), T.Sight(DAY, DAY, False))])
    s.close()
    old = T.copy(path)
    os.utime(old, (0, 0))
    path.write_bytes(b"no database at all" * 1000)
    with pytest.raises(sqlite3.DatabaseError):
        T.copy(path)
    assert list(old.parent.iterdir()) == [old]
    said = []
    monkeypatch.setattr(T, "alert", lambda text, critical=True: said.append((text, critical)))
    monkeypatch.setattr(T.alerts, "start", lambda topic: None)
    monkeypatch.setattr(T, "catch_up", lambda: None)
    monkeypatch.setattr(T, "count", lambda: "")
    monkeypatch.setattr(T, "copy", lambda: T.shutil.disk_usage(tmp_path / "nowhere"))
    assert T.main([]) == 0  # the texts are there: no failure of the evening
    assert len(said) == 1 and "no weekly copy" in said[0][0] and said[0][1] is False


# ---- the reader


def test_what_was_known_at_a_moment(w, m):
    w.now = DAY
    go(w)
    go(w, raw(3, 0.5, body="first"), minutes=1)
    w.articles[-1] = raw(3, 0.5, body="second", revised=2)
    go(w, minutes=2)
    w.articles += [raw(4, 60)]
    w.now = DAY + timedelta(hours=10)
    T.catch_up(w.path, m)

    def at(minutes, **kw):
        x = T.known(DAY + timedelta(minutes=minutes), path=w.path, **kw)
        return dict(x.select("id", "body").iter_rows())

    assert at(-1) == {} and at(0).keys() == {1, 2}
    assert at(1)[3] == at(2.99)[3] == "first" and at(3)[3] == "second"
    assert 4 not in at(599) and 4 in at(600)  # an hour after the start it was out, but we had it only after ten
    assert at(600, since=DAY).keys() == {3, 4}
    with pytest.raises(ValueError, match="time zone"):
        T.known(datetime(2026, 11, 10), path=w.path)


def test_columns_are_those_of_the_history(w):
    """The same records through research's own reader."""
    history = pytest.importorskip("veyra.benzinga.news")
    r = [raw(1), raw(2) | {"teaser": None, "body": None, "tags": None}, raw(3) | {"body": "é" * 9, "last_updated": None}, raw(4, channels=["m&amp;a"])]
    s = T.Store(w.path, 1)
    s.add([(T.read(x), T.Sight(DAY, None, False)) for x in r])
    s.close()
    theirs, ours = history.parse_rows(r).sort("id"), rows(w).sort("id")
    assert set(theirs.columns) <= set(ours.columns)
    assert ours.select(theirs.columns).equals(theirs) and ours.select(theirs.columns).schema == theirs.schema
    lacks = set(history.INDEX_COLS) - set(ours.columns)
    assert lacks == {"known", "id_lag_days"}


def test_a_reader_and_the_writer_do_not_wait_for_each_other(w):
    go(w)
    other = sqlite3.connect(w.path)
    other.execute("BEGIN")
    other.execute("SELECT count(*) FROM versions").fetchone()
    go(w, raw(3, 0.5), minutes=1)
    assert w.k.failures == 0 and len(rows(w)) == 3
    other.close()


# ---- the session


def test_start_and_stop(monkeypatch, tmp_path, w):
    asked = []
    monkeypatch.setattr(T, "PATH", tmp_path / "mine" / "text.sqlite")
    monkeypatch.setattr(T, "catch_up", lambda path, over: asked.append(path))
    news.ANSWERS.clear()
    start()
    start()
    w.k.leave()
    w.k = T._keeper
    assert len(news.ANSWERS) == 1
    go(w)
    until(lambda: asked == [T.PATH])
    stop()
    stop()
    assert not news.ANSWERS and not w.k.is_alive() and len(T.known(LATER, path=T.PATH)) == 2
    shutil.rmtree(tmp_path / "mine")  # nobody holds it any more
