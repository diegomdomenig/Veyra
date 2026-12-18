"""Benzinga earnings and news: pagination, point-in-time dates (DST), split un-adjustment,
ticker mapping through reused symbols, SEC audit."""

from __future__ import annotations

import json
from datetime import UTC, date, datetime, timedelta

import httpx
import polars as pl
import pytest

from veyra.benzinga import common, earnings, news
from veyra.massive.client import MassiveClient

# Sessions of a tiny calendar: Fri 2021-01-15, Mon 2021-01-18 is MLK day (closed).
CAL = pl.Series(
    "date",
    [
        date(2021, 1, 14),
        date(2021, 1, 15),
        date(2021, 1, 19),
        date(2021, 7, 14),
        date(2021, 7, 15),
        date(2021, 7, 16),
        date(2021, 7, 19),
    ],
)


def _client(handler) -> MassiveClient:
    return MassiveClient(api_key="k", transport=httpx.MockTransport(handler), max_retries=0)


def _page(results, next_url=None) -> httpx.Response:
    doc = {"status": "OK", "results": results}
    if next_url:
        doc["next_url"] = next_url
    return httpx.Response(200, json=doc)


# ---------------------------------------------------------------- download


def test_earnings_download_paginates_then_updates(tmp_path):
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(dict(req.url.params))
        p = req.url.params
        if p.get("cursor") == "2":
            return _page([{"benzinga_id": "b", "last_updated": "2021-01-02T00:00:00Z"}])
        if "last_updated.gte" in p:
            # b changed while the snapshot was read: the update wins
            return _page([{"benzinga_id": "b", "last_updated": "2021-01-03T00:00:00Z"}])
        return _page(
            [{"benzinga_id": "a", "last_updated": "2021-01-01T00:00:00Z"}],
            next_url="https://api.massive.com/benzinga/v1/earnings?cursor=2",
        )

    n = earnings.download(_client(handler), raw_dir=tmp_path)
    assert n == 3
    assert seen[0]["sort"] == "date.asc" and seen[0]["limit"] == str(earnings.PAGE)
    assert seen[1] == {"cursor": "2"}
    assert seen[2]["sort"] == "last_updated.asc"
    names = sorted(p.name.split("_")[0] for p in tmp_path.glob("*.jsonl.gz"))
    assert names == ["snapshot", "update"]

    raw = earnings.load_raw(tmp_path)
    df = earnings.parse(raw.with_columns(pl.lit("2021-01-15").alias("date")), CAL)
    assert df.height == 2
    b = df.filter(pl.col("benzinga_id") == "b")
    assert b["last_updated"][0] == datetime(2021, 1, 3, tzinfo=UTC)

    # A second run only asks for records updated since the last file (minus a margin).
    seen.clear()
    earnings.download(_client(handler), raw_dir=tmp_path)
    assert len(seen) == 1 and "last_updated.gte" in seen[0]


def test_news_download_by_month_with_manifest(tmp_path):
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        p = dict(req.url.params)
        calls.append(p)
        if p.get("cursor"):
            return _page([{"benzinga_id": 3, "published": "2020-01-31T23:00:00Z"}])
        if p["published.gte"].startswith("2020-01"):
            return _page(
                [{"benzinga_id": 1}, {"benzinga_id": 2}],
                next_url="https://api.massive.com/benzinga/v2/news?cursor=x",
            )
        return _page([])

    done = news.download(
        _client(handler), start=date(2020, 1, 1), end=date(2020, 2, 10), raw_dir=tmp_path
    )
    assert done == {"2020-01": 3, "2020-02": 0}
    first = [c for c in calls if c.get("published.gte", "").startswith("2020-01")][0]
    assert first["published.lt"] == "2020-02-01T00:00:00Z"
    assert first["sort"] == "published.asc"
    rows = common.read_jsonl_gz(news.month_path(date(2020, 1, 1), tmp_path))
    assert [r["benzinga_id"] for r in rows] == [1, 2, 3]
    man = json.loads((tmp_path / news.MANIFEST).read_text())
    assert set(man) == {"2020-01", "2020-02"}

    # Fetched months that ended FINAL_AFTER before their fetch are not fetched again.
    man["2020-01"] = "2020-03-01T00:00:00+00:00"
    man["2020-02"] = "2020-02-12T00:00:00+00:00"  # fetched mid-month: not final
    (tmp_path / news.MANIFEST).write_text(json.dumps(man))
    calls.clear()
    done = news.download(
        _client(handler), start=date(2020, 1, 1), end=date(2020, 2, 10), raw_dir=tmp_path
    )
    assert done == {"2020-02": 0}


def test_months_and_finality():
    assert news.months(date(2019, 11, 20), date(2020, 2, 1)) == [
        date(2019, 11, 1),
        date(2019, 12, 1),
        date(2020, 1, 1),
        date(2020, 2, 1),
    ]
    assert not news.is_final(date(2020, 1, 1), "2020-02-05T00:00:00+00:00")
    assert news.is_final(date(2020, 1, 1), "2020-02-20T00:00:00+00:00")
    assert not news.is_final(date(2020, 1, 1), None)


# ---------------------------------------------------------------- known dates


def _earn(d: str, t: str, **kw) -> dict:
    return {
        "benzinga_id": f"{d}{t}{kw.get('ticker', '')}",
        "ticker": "X",
        "date": d,
        "time": t,
        "last_updated": "2022-01-01T00:00:00Z",
        **kw,
    }


def test_earnings_time_is_new_york_wall_clock_with_dst():
    raw = pl.DataFrame(
        [
            _earn("2021-07-15", "16:05:00"),  # summer, after the close
            _earn("2021-01-14", "16:05:00"),  # winter, after the close
            _earn("2021-07-15", "08:00:00"),  # before the open
            _earn("2021-07-15", "15:29:00"),  # just before the 15:30 cutoff
            _earn("2021-07-15", "15:30:00"),  # at the cutoff: next session
            _earn("2021-01-15", "16:00:00"),  # Friday before a Monday holiday
            _earn("2021-07-15", "00:00:00"),  # unknown time: assume after the close
        ]
    )
    df = earnings.parse(raw, CAL).sort("benzinga_id")
    got = {r["benzinga_id"]: r for r in df.iter_rows(named=True)}
    s = got["2021-07-1516:05:00"]
    assert s["announced_at"] == datetime(2021, 7, 15, 20, 5, tzinfo=UTC)  # EDT = UTC-4
    assert s["known"] == date(2021, 7, 16)
    w = got["2021-01-1416:05:00"]
    assert w["announced_at"] == datetime(2021, 1, 14, 21, 5, tzinfo=UTC)  # EST = UTC-5
    assert w["known"] == date(2021, 1, 15)
    assert got["2021-07-1508:00:00"]["known"] == date(2021, 7, 15)
    assert got["2021-07-1515:29:00"]["known"] == date(2021, 7, 15)
    assert got["2021-07-1515:30:00"]["known"] == date(2021, 7, 16)
    assert got["2021-01-1516:00:00"]["known"] == date(2021, 1, 19)  # skips weekend + MLK
    u = got["2021-07-1500:00:00"]
    assert not u["time_known"] and u["announced_at"] is None
    assert u["known"] == date(2021, 7, 16)


def test_known_session_rolls_past_calendar_end():
    df = pl.DataFrame(
        {
            "ts": [
                datetime(2021, 7, 16, 21, 0, tzinfo=UTC),  # Fri 17:00 EDT -> Mon
                datetime(2021, 7, 23, 21, 0, tzinfo=UTC),  # beyond the calendar: weekday roll
                datetime(2021, 7, 17, 3, 0, tzinfo=UTC),  # Fri 23:00 EDT -> Mon
            ]
        }
    )
    out = df.select(common.known_session(pl.col("ts"), CAL).alias("k"))["k"].to_list()
    assert out == [date(2021, 7, 19), date(2021, 7, 26), date(2021, 7, 19)]


# ---------------------------------------------------------------- ticker mapping

TMAP = pl.DataFrame(
    {
        "security_id": ["WM@2004", "WMI@2004", "WMI@2004", "META@2021", "FB@2012", "FB@2012"],
        "ticker": ["WM", "WMI", "WM", "META", "FB", "META"],
        "start_date": [
            date(2004, 1, 2),
            date(2004, 1, 2),
            date(2009, 8, 5),
            date(2021, 6, 30),
            date(2012, 5, 18),
            date(2022, 6, 9),
        ],
        "end_date": [
            date(2008, 9, 26),
            date(2009, 8, 4),
            date(2026, 12, 8),
            date(2022, 1, 28),
            date(2022, 6, 8),
            date(2026, 12, 8),
        ],
        "name": [
            "WASHINGTON MUTUAL,INC",
            "Waste Management, Inc.",
            "Waste Management, Inc.",
            "Roundhill Ball Metaverse ETF",
            "Meta Platforms, Inc. Class A Common Stock",
            "Meta Platforms, Inc. Class A Common Stock",
        ],
    }
)


def test_map_pit_reused_ticker():
    keys = pl.DataFrame(
        {
            "ticker": ["WM", "WM", "WM", "WM", "FB", "META", "META"],
            "date": [
                date(2008, 6, 1),  # Washington Mutual
                date(2008, 9, 28),  # weekend after its last bar: within grace
                date(2009, 1, 15),  # nobody held WM
                date(2012, 6, 1),  # Waste Management
                date(2015, 1, 5),
                date(2021, 10, 1),  # the ETF
                date(2023, 1, 5),  # Meta
            ],
        }
    )
    got = common.map_pit(keys, TMAP).sort("ticker", "date")["security_id"].to_list()
    assert got == ["FB@2012", "META@2021", "FB@2012", "WM@2004", "WM@2004", None, "WMI@2004"]


def test_earnings_map_uses_latest_ticker_and_names():
    raw = pl.DataFrame(
        [
            _earn("2015-01-28", "16:05:00", ticker="META", company_name="Meta Platforms"),
            _earn("2021-10-25", "16:05:00", ticker="META", company_name="Meta Platforms"),
            _earn("2008-07-22", "16:05:00", ticker="WM", company_name="Washington Mutual"),
            _earn("2012-04-26", "08:00:00", ticker="WM", company_name="Waste Management"),
            _earn("2015-01-28", "16:05:00", ticker="ZZZZ", company_name="Nobody"),
        ]
    )
    df = earnings.map_securities(earnings.parse(raw, CAL), TMAP).sort("date", "ticker")
    by = {
        (r["ticker"], r["date"]): (r["security_id"], r["map_method"])
        for r in df.iter_rows(named=True)
    }
    assert by[("META", date(2015, 1, 28))] == ("FB@2012", "latest")  # renamed since
    assert by[("META", date(2021, 10, 25))] == ("FB@2012", "name")  # ETF held META then
    # WM was reused since, and its latest holder (WMI) was listed in 2008: names decide
    assert by[("WM", date(2008, 7, 22))] == ("WM@2004", "name")
    assert by[("WM", date(2012, 4, 26))] == ("WMI@2004", "latest")
    assert by[("ZZZZ", date(2015, 1, 28))] == (None, "none")


def test_norm_ticker():
    s = pl.Series(["BRK-B", "brk.b", " AAPL "])
    assert s.to_frame("t").select(common.norm_ticker(pl.col("t")))["t"].to_list() == [
        "BRK.B",
        "BRK.B",
        "AAPL",
    ]


# ---------------------------------------------------------------- splits


def test_is_share_split():
    assert earnings.is_share_split(2.0)
    assert earnings.is_share_split(1.5)
    assert earnings.is_share_split(1.25)
    assert earnings.is_share_split(0.1)  # 1:10 reverse split
    assert earnings.is_share_split(7.0)
    assert not earnings.is_share_split(1.05)  # stock dividend
    assert not earnings.is_share_split(1.327)  # spin-off factor
    assert not earnings.is_share_split(None)


def test_subset_products():
    assert earnings.subset_products([4.0, 10.0]) == [1.0, 4.0, 10.0, 40.0]


def test_unadjust_uses_sec_then_last_updated():
    splits = pl.DataFrame(
        {
            "security_id": ["S", "S"],
            "date": [date(2015, 6, 1), date(2020, 6, 1)],
            "split": [2.0, 10.0],
        }
    )
    lu = datetime(2016, 1, 1, tzinfo=UTC)
    df = pl.DataFrame(
        {
            "benzinga_id": ["a", "b", "c", "d"],
            "security_id": ["S", "S", "S", None],
            "date": [date(2014, 1, 30), date(2014, 4, 30), date(2021, 1, 30), date(2014, 1, 30)],
            "last_updated": [lu, datetime(2022, 1, 1, tzinfo=UTC), lu, lu],
            # a: adjusted for the 2:1 only (updated in 2016); no SEC figure
            # b: adjusted for the 10:1 only although updated after both: SEC decides
            "actual_eps": [0.5, 0.1, 1.0, 1.0],
            "estimated_eps": [0.4, 0.09, 0.9, 1.0],
            "previous_eps": [None, None, None, None],
            "eps_surprise": [0.1, 0.01, 0.1, 0.0],
            "sec_eps": [None, 1.02, None, None],
        },
        schema_overrides={"previous_eps": pl.Float64, "sec_eps": pl.Float64},
    )
    out = earnings.unadjust(df, splits).sort("benzinga_id")
    assert out["split_after"].to_list() == [2.0, 10.0, 1.0, 1.0]
    assert out["split_source"].to_list() == ["last_updated", "sec", "none", "none"]
    assert out["actual_eps_raw"].to_list() == pytest.approx([1.0, 1.0, 1.0, 1.0])
    assert out["estimated_eps_raw"].to_list() == pytest.approx([0.8, 0.9, 0.9, 1.0])


# ---------------------------------------------------------------- SEC audit


def test_sec_audit_matches_nearest_8k():
    df = pl.DataFrame(
        {
            "benzinga_id": ["a", "b", "c"],
            "cik": ["1", "1", "2"],
            "date": [date(2021, 7, 15), date(2021, 10, 14), date(2021, 7, 15)],
            "announced_at": [
                datetime(2021, 7, 15, 20, 5, tzinfo=UTC),
                None,
                datetime(2021, 7, 15, 12, 0, tzinfo=UTC),
            ],
        }
    )
    filings = pl.DataFrame(
        {
            "cik": ["1", "1", "1", "2"],
            "accepted": [
                datetime(2021, 7, 15, 20, 15, tzinfo=UTC),  # 10 min after the release
                datetime(2021, 4, 15, 20, 15, tzinfo=UTC),  # previous quarter: too far
                datetime(2021, 10, 15, 11, 0, tzinfo=UTC),  # next morning
                datetime(2021, 7, 15, 12, 0, tzinfo=UTC),
            ],
            "form": ["8-K", "8-K", "8-K", "10-Q"],
            "items": ["2.02,9.01", "2.02", "2.02", ""],
        }
    )
    out = earnings.sec_audit(df, filings).sort("benzinga_id")
    a, b, c = out.iter_rows(named=True)
    assert a["sec_gap_days"] == 0 and a["sec_minus_bz_minutes"] == 10
    assert a["sec_session_agree"]
    assert b["sec_gap_days"] == 1 and b["sec_minus_bz_minutes"] is None
    assert c["sec_accepted"] is None  # a 10-Q is not an earnings release


# ---------------------------------------------------------------- news build


def _article(i, published, tickers, body="<p>Hi &amp; bye</p>", updated=None):
    return {
        "benzinga_id": i,
        "published": published,
        "last_updated": updated or published,
        "title": f"t{i}",
        "teaser": "",
        "author": "a",
        "url": f"u{i}",
        "body": body,
        "channels": ["news"],
        "tags": [],
        "tickers": tickers,
        "images": [],
    }


def test_news_build(tmp_path, monkeypatch):
    raw = tmp_path / "raw"
    clean = tmp_path / "clean"
    monkeypatch.setattr(common, "sessions", lambda: CAL)
    monkeypatch.setattr(common, "ticker_map", lambda: TMAP)
    common.write_jsonl_gz(
        [
            _article(1, "2008-06-02T14:00:00Z", ["WM", "X:BTCUSD"]),
            # edited later and moved into the next month: the July copy wins
            _article(2, "2008-06-30T23:00:00Z", ["WM"]),
        ],
        news.month_path(date(2008, 6, 1), raw),
    )
    common.write_jsonl_gz(
        [
            _article(2, "2008-07-01T01:00:00Z", ["WM"], updated="2008-07-02T00:00:00Z"),
            _article(3, "2012-06-01T21:00:00Z", ["WM", "BRK-B"], body=""),
        ],
        news.month_path(date(2008, 7, 1), raw),
    )
    idx = news.build(raw, clean)
    assert idx["id"].to_list() == [1, 2, 3]
    assert idx.filter(pl.col("id") == 2)["published"][0] == datetime(2008, 7, 1, 1, tzinfo=UTC)
    assert idx["body_len"].to_list()[2] == 0
    bodies = pl.read_parquet(clean / "news_body" / "2008.parquet")
    assert sorted(bodies["id"].to_list()) == [1, 2, 3]
    assert news.html_to_text(bodies.filter(pl.col("id") == 1)["body"][0]) == "Hi & bye"

    t = pl.read_parquet(clean / "news_tickers.parquet")
    got = {(r["id"], r["ticker"]): r["security_id"] for r in t.iter_rows(named=True)}
    assert got[(1, "WM")] == "WM@2004"  # Washington Mutual in 2008
    assert got[(3, "WM")] == "WMI@2004"  # Waste Management in 2012
    assert got[(1, "X:BTCUSD")] is None
    assert got[(3, "BRK.B")] is None


def test_id_lag_days_flags_backdated_inserts():
    pub, ids = [], []
    for d in range(1, 11):  # ten days, 30 articles a day, ids issued in order
        for k in range(30):
            pub.append(datetime(2020, 1, d, 9, k, tzinfo=UTC))
            ids.append(d * 100 + k)
    pub += [datetime(2020, 1, 3, 12, tzinfo=UTC), datetime(2020, 1, 3, 13, tzinfo=UTC)]
    ids += [1000, 5000]  # dated 3 Jan but issued on the 10th, and after anything seen
    lag = news.id_lag_days(pl.DataFrame({"id": ids, "published": pub})).to_list()
    assert max(lag[:300]) <= 1  # in sequence: 0, or 1 for the newest ids of a day
    assert lag[300] == 7
    assert lag[301] == 7  # until the last day seen


def test_backdated_article_known_from_insert():
    cal = pl.Series("date", [date(2020, 1, d) for d in (2, 3, 6, 7, 8, 9, 10, 13, 14)])
    idx = pl.DataFrame(
        {
            "published": [datetime(2020, 1, 3, 12, tzinfo=UTC)] * 3,
            "known": [date(2020, 1, 3)] * 3,
            "id_lag_days": [0, 1, 7],
        }
    )
    out = news.add_insert_known(idx, cal)["known"].to_list()
    # lag 0/1: as published; lag 7: reached on the 10th (Fri) -> known Monday the 13th
    assert out == [date(2020, 1, 3), date(2020, 1, 3), date(2020, 1, 13)]


def _rel(**kw) -> dict:
    base = {
        "benzinga_id": "b", "security_id": "S@2004", "date": date(2019, 3, 5),
        "time_known": True, "announced_at": datetime(2019, 3, 5, 12, 0, tzinfo=UTC),
        "known": date(2019, 3, 5), "sec_accepted": datetime(2019, 3, 5, 21, 0, tzinfo=UTC),
        "sec_known": date(2019, 3, 6), "sec_gap_days": 0,
    }  # fmt: skip
    return base | kw


def test_known_best_never_before_a_later_8k_without_news():
    df = pl.DataFrame(
        [
            _rel(benzinga_id="later"),  # 8-K after the cutoff, no confirming article
            _rel(
                benzinga_id="agree",
                sec_accepted=datetime(2019, 3, 5, 12, 5, tzinfo=UTC),
                sec_known=date(2019, 3, 5),
            ),  # fmt: skip
            _rel(benzinga_id="far", sec_gap_days=3, sec_known=date(2019, 3, 8)),
            _rel(benzinga_id="week", sec_gap_days=7, sec_known=date(2019, 3, 12)),
            _rel(benzinga_id="too_far", sec_gap_days=8, sec_known=date(2019, 3, 13)),
            _rel(benzinga_id="before", sec_gap_days=-3, sec_known=date(2019, 3, 4)),
            _rel(
                benzinga_id="old",
                date=date(2014, 3, 5),
                known=date(2014, 3, 5),
                sec_known=date(2014, 3, 4),
            ),  # fmt: skip
            _rel(
                benzinga_id="old_far",
                date=date(2014, 3, 5),
                known=date(2014, 3, 5),
                sec_gap_days=4,
                sec_known=date(2014, 3, 10),
            ),  # fmt: skip
            _rel(
                benzinga_id="old_before",
                date=date(2014, 3, 5),
                known=date(2014, 3, 5),
                sec_gap_days=-4,
                sec_known=date(2014, 3, 3),
            ),  # fmt: skip
        ]
    )
    out = earnings.best_known(df, None)
    pairs = zip(out["known_best"], out["known_best_source"], strict=True)
    got = dict(zip(out["benzinga_id"], pairs, strict=True))
    assert got["later"] == (date(2019, 3, 6), "sec")
    assert got["agree"] == (date(2019, 3, 5), "benzinga")
    # an 8-K 2-7 days after Benzinga's date wins unless an article confirms Benzinga's time
    assert got["far"] == (date(2019, 3, 8), "sec")
    assert got["week"] == (date(2019, 3, 12), "sec")
    assert got["too_far"] == (date(2019, 3, 5), "benzinga")  # outside the 8-K window
    assert got["before"] == (date(2019, 3, 5), "benzinga")  # never earlier than Benzinga's
    assert got["old"] == (date(2014, 3, 4), "sec")  # before 2015 the 8-K wins either way
    assert got["old_far"] == (date(2014, 3, 10), "sec")
    assert got["old_before"] == (date(2014, 3, 5), "benzinga")  # only within a day


def test_known_best_keeps_benzinga_when_an_article_confirms():
    df = pl.DataFrame(
        [
            _rel(benzinga_id="ok"),
            _rel(benzinga_id="late_art", security_id="T@2004"),
            _rel(benzinga_id="preview", security_id="U@2004"),
            _rel(benzinga_id="unknown_art", security_id="V@2004"),
            _rel(benzinga_id="just_before", security_id="W@2004"),
            _rel(benzinga_id="roundup", security_id="X@2004"),
            _rel(benzinga_id="two_tickers", security_id="Y@2004"),
            _rel(
                benzinga_id="far_ok",
                security_id="Z@2004",
                sec_gap_days=3,
                sec_accepted=datetime(2019, 3, 8, 21, 0, tzinfo=UTC),
                sec_known=date(2019, 3, 11),
            ),
        ]  # fmt: skip
    )
    at = datetime(2019, 3, 5, 12, 0, tzinfo=UTC)  # Benzinga's time
    news_df = pl.DataFrame(
        {
            "security_id": [
                "S@2004",
                "T@2004",
                "U@2004",
                "V@2004",
                "W@2004",
                "X@2004",
                "Y@2004",
                "Z@2004",
            ],
            "published": [
                at + timedelta(minutes=20),  # 20 min after Benzinga's time
                at + timedelta(hours=2),  # two hours after: too far
                at - timedelta(hours=3),  # hours before: a preview
                at + timedelta(minutes=5),
                at - timedelta(minutes=5),  # minutes before: may still be a preview
                at + timedelta(minutes=5),
                at,
                at + timedelta(minutes=30),
            ],
            # the fourth article itself was only usable the next session (inserted late)
            "known": [date(2019, 3, 5)] * 3 + [date(2019, 3, 6)] + [date(2019, 3, 5)] * 4,
            "n_tickers": [1, 1, 1, 1, 1, 3, 2, 1],
        }  # fmt: skip
    )
    out = earnings.best_known(df, news_df)
    pairs = zip(out["known_best"], out["known_best_source"], strict=True)
    got = dict(zip(out["benzinga_id"], pairs, strict=True))
    assert got["ok"] == (date(2019, 3, 5), "benzinga_news")
    assert got["late_art"] == (date(2019, 3, 6), "sec")
    assert got["preview"] == (date(2019, 3, 6), "sec")
    assert got["unknown_art"] == (date(2019, 3, 6), "sec")
    assert got["just_before"] == (date(2019, 3, 6), "sec")
    assert got["roundup"] == (date(2019, 3, 6), "sec")  # 3 tickers: a roundup
    assert got["two_tickers"] == (date(2019, 3, 5), "benzinga_news")  # published at the time
    assert got["far_ok"] == (date(2019, 3, 5), "benzinga_news")  # 8-K 3 days later, confirmed
