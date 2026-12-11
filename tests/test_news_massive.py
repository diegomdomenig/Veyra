"""Massive news: month windows and pagination, resumable raw store, known dates, ticker mapping."""

from __future__ import annotations

import gzip
import json
from datetime import UTC, date, datetime, timedelta
from urllib.parse import parse_qs, urlparse

import httpx
import polars as pl

from veyra.massive import MassiveClient
from veyra.news import massive_news as N

BASE = "https://api.massive.com"


def _art(i: str, published: str, tickers=("AAA",), insights=None) -> dict:
    r = {
        "id": i,
        "publisher": {"name": "Wire"},
        "title": f"t{i}",
        "author": "a",
        "published_utc": published,
        "article_url": f"https://x/{i}",
        "tickers": list(tickers),
        "description": "d",
    }
    if insights is not None:
        r["insights"] = insights
    return r


class FakeNews:
    """Serves ``articles`` filtered by published_utc.gte/lt, ``page`` at a time via cursors."""

    def __init__(self, articles: list[dict], page: int = 2):
        self.articles = sorted(articles, key=lambda r: r["published_utc"])
        self.page = page
        self.requests: list[dict] = []

    def __call__(self, req: httpx.Request) -> httpx.Response:
        q = {k: v[0] for k, v in parse_qs(urlparse(str(req.url)).query).items()}
        self.requests.append(q)
        if "cursor" in q:
            gte, lt, off = q["cursor"].split("|")
            off = int(off)
        else:
            assert req.url.path == N.ENDPOINT
            assert q["sort"] == "published_utc" and q["order"] == "asc"
            gte, lt, off = q["published_utc.gte"], q["published_utc.lt"], 0
        hits = [r for r in self.articles if gte <= r["published_utc"] < lt]
        body = {"status": "OK", "results": hits[off : off + self.page]}
        if off + self.page < len(hits):
            body["next_url"] = f"{BASE}{N.ENDPOINT}?cursor={gte}|{lt}|{off + self.page}"
        return httpx.Response(200, json=body)


def _client(handler) -> MassiveClient:
    return MassiveClient(api_key="k", transport=httpx.MockTransport(handler), max_retries=0)


def test_month_windows():
    ms = N.month_starts(date(2021, 11, 15), date(2022, 2, 3))
    assert ms == [date(2021, 11, 1), date(2021, 12, 1), date(2022, 1, 1), date(2022, 2, 1)]
    assert N.window(date(2021, 12, 1)) == ("2021-12-01T00:00:00Z", "2022-01-01T00:00:00Z")


def test_fetch_window_follows_pages_and_dedupes():
    arts = [_art(str(i), f"2021-05-0{i}T12:00:00Z") for i in range(1, 6)]
    arts.append(_art("x", "2021-06-01T00:00:00Z"))  # next month: excluded (lt bound)
    fake = FakeNews(arts + [arts[0]], page=2)  # a duplicate id across pages is dropped
    with _client(fake) as c:
        rows, pages = N.fetch_window(c, *N.window(date(2021, 5, 1)))
    assert sorted(r["id"] for r in rows) == ["1", "2", "3", "4", "5"]
    assert pages == 3  # 6 hits in pages of 2
    assert fake.requests[0]["limit"] == str(N.PAGE_LIMIT)


def test_download_is_resumable(tmp_path):
    this_month = date.today().replace(day=1)
    arts = [
        _art("a", "2021-04-30T23:59:59Z"),
        _art("b", "2021-05-10T10:00:00Z"),
        _art("c", "2021-05-20T10:00:00Z"),
        _art("d", f"{this_month:%Y-%m}-01T01:00:00Z"),
    ]
    fake = FakeNews(arts, page=1)
    with _client(fake) as c:
        got = N.download(date(2021, 4, 1), date(2021, 5, 31), workers=2, client=c, raw_dir=tmp_path)
        assert got == {"2021-04": 1, "2021-05": 2}
        with gzip.open(N.raw_path(date(2021, 5, 1), tmp_path), "rt") as fh:
            assert [json.loads(line)["id"] for line in fh] == ["b", "c"]
        meta = json.loads(N.meta_path(date(2021, 5, 1), tmp_path).read_text())
        assert meta["n"] == 2 and meta["pages"] == 2

        # finished months fetched long after they ended are complete: nothing to do
        n = len(fake.requests)
        assert N.download(date(2021, 4, 1), date(2021, 5, 31), client=c, raw_dir=tmp_path) == {}
        assert len(fake.requests) == n

        # the current month is never complete, so it is fetched again on every run
        for _ in range(2):
            got = N.download(this_month, this_month, client=c, raw_dir=tmp_path)
            assert got == {f"{this_month:%Y-%m}": 1}
        assert not N.is_complete(this_month, tmp_path)

        # a crash between the article file and the sidecar leaves the month incomplete
        N.meta_path(date(2021, 4, 1), tmp_path).unlink()
        assert N.download(date(2021, 4, 1), date(2021, 5, 31), client=c, raw_dir=tmp_path) == {
            "2021-04": 1
        }


def test_is_complete_needs_grace_after_month_end(tmp_path):
    m = date(2021, 5, 1)
    N.raw_path(m, tmp_path).write_bytes(gzip.compress(b""))
    fetched = datetime(2021, 6, 1, tzinfo=UTC) + N.GRACE - timedelta(seconds=1)
    N.meta_path(m, tmp_path).write_text(json.dumps({"fetched_at": fetched.isoformat()}))
    assert not N.is_complete(m, tmp_path)
    fetched += timedelta(seconds=1)
    N.meta_path(m, tmp_path).write_text(json.dumps({"fetched_at": fetched.isoformat()}))
    assert N.is_complete(m, tmp_path)


def test_known_date_rule_cutoff_and_dst():
    arts = [
        _art("w1", "2024-01-16T20:29:00Z"),  # 15:29 EST -> same day
        _art("w2", "2024-01-16T20:30:00Z"),  # 15:30 EST -> next day
        _art("s1", "2024-07-16T19:29:59Z"),  # 15:29:59 EDT -> same day
        _art("s2", "2024-07-16T19:31:00Z"),  # 15:31 EDT -> next day
        _art("n1", "2024-07-17T02:00:00Z"),  # 22:00 EDT on the 16th -> the 17th
        _art("f1", "2024-07-19T21:00:00Z"),  # Friday 17:00 EDT -> Saturday (align downstream)
    ]
    df = N.parse_articles(arts, batch=None, slack=timedelta(0))
    known = dict(zip(df["id"], df["known"], strict=True))
    assert df["known"].to_list() == df["known_published"].to_list()
    assert known["w1"] == date(2024, 1, 16)
    assert known["w2"] == date(2024, 1, 17)
    assert known["s1"] == date(2024, 7, 16)
    assert known["s2"] == date(2024, 7, 17)
    assert known["n1"] == date(2024, 7, 17)
    assert known["f1"] == date(2024, 7, 20)
    # an ingestion delay pushes an article over the cutoff
    late = N.parse_articles([arts[0]], batch=None, slack=timedelta(minutes=5))
    assert late["known"][0] == date(2024, 1, 17)
    assert df.schema["published_utc"] == pl.Datetime("us", "UTC")


def test_hourly_batches_move_the_cutoff_to_15_00():
    arts = [
        _art("a", "2024-01-16T19:59:59Z"),  # 14:59:59 EST: in the 14:00 batch, live ~15:10
        _art("b", "2024-01-16T20:00:00Z"),  # 15:00 EST: lands ~16:10 -> next day
        _art("c", "2024-07-16T19:20:00Z"),  # 15:20 EDT: plain rule says today, batch says not
        _art("d", "2024-07-16T03:59:00Z"),  # overnight: lands 05:10 UTC, same date
    ]
    df = N.parse_articles(arts)  # defaults: 1h batch + 10 min slack
    avail = dict(zip(df["id"], df["available_utc"], strict=True))
    assert avail["a"] == datetime(2024, 1, 16, 20, 10, tzinfo=UTC)
    assert avail["b"] == datetime(2024, 1, 16, 21, 10, tzinfo=UTC)
    known = dict(zip(df["id"], df["known"], strict=True))
    assert known == {
        "a": date(2024, 1, 16),
        "b": date(2024, 1, 17),
        "c": date(2024, 7, 17),
        "d": date(2024, 7, 16),
    }
    assert df.filter(pl.col("id") == "c")["known_published"][0] == date(2024, 7, 16)


def _ticker_map() -> pl.DataFrame:
    return pl.DataFrame(
        {
            "security_id": ["WM@2004", "WMI@2004", "WMI@2004", "XYZ@2010"],
            "ticker": ["WM", "WMI", "WM", "XYZ"],
            "start_date": [date(2004, 1, 2), date(2004, 1, 2), date(2009, 8, 5), date(2010, 1, 4)],
            "end_date": [date(2008, 9, 26), date(2009, 8, 4), date(2026, 12, 8), date(2020, 1, 1)],
        }
    )


def test_ticker_mapping_reused_symbol():
    arts = [
        _art("old", "2008-03-03T15:00:00Z", tickers=["WM"]),  # Washington Mutual
        _art("wamu", "2009-01-05T15:00:00Z", tickers=["WM"]),  # delisted 101 days ago: stale
        _art("gap", "2009-06-01T15:00:00Z", tickers=["WM"]),  # too late for stale, too early
        _art("eve", "2009-08-05T03:00:00Z", tickers=["WM"]),  # 23:00 ET on the 4th: pre
        _art("new", "2015-06-01T15:00:00Z", tickers=["WM", "WMI", "ZZZ"]),
        _art("late", "2027-03-01T15:00:00Z", tickers=["WM", "XYZ"]),  # past the map's last date
    ]
    t = N.article_tickers(N.parse_articles(arts), _ticker_map())
    got = {
        (r["id"], r["ticker"]): (r["security_id"], r["map_rule"]) for r in t.iter_rows(named=True)
    }
    assert got[("old", "WM")] == ("WM@2004", "exact")
    assert got[("wamu", "WM")] == ("WM@2004", "stale")
    assert got[("gap", "WM")] == (None, None)
    assert got[("eve", "WM")] == ("WMI@2004", "pre")
    assert got[("new", "WM")] == ("WMI@2004", "exact")
    assert got[("new", "WMI")] == (None, None)  # WMI segment ended 2009
    assert got[("new", "ZZZ")] == (None, None)
    assert got[("late", "WM")] == ("WMI@2004", "exact")  # still-trading segment is open-ended
    assert got[("late", "XYZ")] == (None, None)  # ended segment is not
    assert t.filter(pl.col("id") == "new")["n_tickers"].to_list() == [3, 3, 3]


def test_mapping_prefers_exact_over_fallbacks():
    # symbol XX: A ends 2020-01-10, B starts 2020-01-14; on the 12th B (pre, 2 days) beats
    # A (stale, 2 days); on the 14th B is exact.
    tm = pl.DataFrame(
        {
            "security_id": ["A", "B", "C"],
            "ticker": ["XX", "XX", "YY"],
            "start_date": [date(2010, 1, 4), date(2020, 1, 14), date(2010, 1, 4)],
            "end_date": [date(2020, 1, 10), date(2026, 12, 8), date(2026, 12, 8)],
        }
    )
    pairs = pl.DataFrame(
        {
            "ticker": ["XX", "XX", "XX", "YY"],
            "date": [date(2020, 1, 12), date(2020, 1, 14), date(2020, 1, 10), date(2009, 1, 1)],
        }
    )
    m = N.map_security(pairs, tm)
    assert m["security_id"].to_list() == ["B", "B", "A", None]
    assert m["map_rule"].to_list() == ["pre", "exact", "exact", None]


def test_insights_become_per_ticker_sentiment():
    ins = [
        {"ticker": "AAA", "sentiment": "positive", "sentiment_reasoning": "good"},
        {"ticker": "BBB", "sentiment": "negative", "sentiment_reasoning": "bad"},
    ]
    arts = [
        _art("1", "2025-01-02T15:00:00Z", tickers=["AAA", "BBB", "AAA"], insights=ins),
        _art("2", "2025-01-02T16:00:00Z", tickers=[]),
    ]
    a = N.parse_articles(arts)
    assert a["n_insights"].to_list() == [2, 0]
    assert a["n_tickers"].to_list() == [3, 0]
    assert a.schema["insights"] == N.INSIGHT_DTYPE
    tm = pl.DataFrame(
        {
            "security_id": ["A", "B"],
            "ticker": ["AAA", "BBB"],
            "start_date": [date(2020, 1, 1)] * 2,
            "end_date": [date(2026, 1, 1)] * 2,
        }
    )
    t = N.article_tickers(a, tm)
    assert t.height == 2  # repeated tag de-duplicated; untagged article has no rows
    assert dict(zip(t["ticker"], t["sentiment"], strict=True)) == {
        "AAA": "positive",
        "BBB": "negative",
    }
    assert t["security_id"].to_list() == ["A", "B"]


def test_build_end_to_end(tmp_path):
    raw = tmp_path / "raw"
    raw.mkdir()
    rows = [_art("1", "2025-01-02T15:00:00Z"), _art("2", "2025-01-03T21:00:00Z")]
    for m, rs in [("2025-01", rows), ("2025-02", [rows[1]])]:  # id 2 stored twice
        lines = "".join(json.dumps(r) + "\n" for r in rs)
        (raw / f"{m}.jsonl.gz").write_bytes(gzip.compress(lines.encode()))
    tm = pl.DataFrame(
        {
            "security_id": ["A"],
            "ticker": ["AAA"],
            "start_date": [date(2020, 1, 1)],
            "end_date": [date(2026, 1, 1)],
        }
    )
    stats = N.build(
        raw_dir=raw,
        articles_path=tmp_path / "a.parquet",
        tickers_path=tmp_path / "t.parquet",
        ticker_map=tm,
    )
    assert stats == {"articles": 2, "article_tickers": 2, "mapped": 2}
    a = pl.read_parquet(tmp_path / "a.parquet")
    assert a["known"].to_list() == [date(2025, 1, 2), date(2025, 1, 4)]
