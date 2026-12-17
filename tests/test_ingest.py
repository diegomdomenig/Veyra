from datetime import date

import polars as pl

from veyra.ingest import events, grouped_daily, tickers


class FakeClient:
    def __init__(self, doc):
        self.doc = doc

    def get(self, path, params=None):
        return self.doc


def test_fetch_day_maps_columns_and_handles_missing_fields():
    doc = {
        "results": [
            {"T": "B", "o": 1, "h": 2, "l": 0.5, "c": 1.5, "v": 100, "t": 1},
            {"T": "A", "o": 1.0, "h": 2.0, "l": 0.5, "c": 1.5, "v": 1e6, "vw": 1.2, "n": 7, "t": 1},
        ]
    }
    df = grouped_daily.fetch_day(FakeClient(doc), date(2024, 7, 3))
    assert df.columns == list(grouped_daily.SCHEMA)
    assert df.get_column("ticker").to_list() == ["A", "B"]
    assert df.filter(pl.col("ticker") == "B").get_column("vwap").to_list() == [None]
    assert df.get_column("date").unique().to_list() == [date(2024, 7, 3)]


def test_fetch_day_empty_is_zero_row_frame_with_schema():
    df = grouped_daily.fetch_day(FakeClient({"results": []}), date(2024, 7, 4))
    assert df.height == 0
    assert dict(df.schema) == grouped_daily.SCHEMA


def test_month_end_trading_days_picks_last_day_and_drops_partial_month(monkeypatch):
    monkeypatch.setattr(tickers.config, "last_complete_session", lambda: date(2024, 3, 12))
    days = [
        date(2024, 1, 30),
        date(2024, 1, 31),
        date(2024, 2, 28),
        date(2024, 2, 29),
        date(2024, 3, 11),
        date(2024, 3, 12),
    ]
    assert tickers.month_end_trading_days(days) == [date(2024, 1, 31), date(2024, 2, 29)]
    assert tickers.month_end_trading_days(days, include_partial_month=True)[-1] == date(2024, 3, 12)


def test_fetch_events_flattens_ticker_changes():
    doc = {
        "results": {
            "name": "Meta",
            "composite_figi": "BBG000MM2P62",
            "cik": "0001326801",
            "events": [
                {
                    "type": "ticker_change",
                    "date": "2022-06-09",
                    "ticker_change": {"ticker": "META"},
                },
                {"type": "ticker_change", "date": "2012-05-18", "ticker_change": {"ticker": "FB"}},
            ],
        }
    }
    rows = events.fetch_events(FakeClient(doc), "BBG000MM2P62")
    assert [(r["event_date"], r["ticker"]) for r in rows] == [
        ("2022-06-09", "META"),
        ("2012-05-18", "FB"),
    ]


def test_fetch_events_404_records_placeholder():
    from veyra.massive import NotFound

    class Missing:
        def get(self, path, params=None):
            raise NotFound(404, path, "")

    rows = events.fetch_events(Missing(), "BBGXXX")
    assert rows == [
        {
            "composite_figi": "BBGXXX",
            "name": None,
            "cik": None,
            "event_type": None,
            "event_date": None,
            "ticker": None,
        }
    ]


def test_candidate_sampling_skips_pairs_on_disk_and_keeps_first_months():
    from veyra.ingest import details

    m = [date(2009, k, 28) for k in range(1, 8)]  # Jan..Jul
    scope = pl.DataFrame(
        {
            "formation_date": m + m[3:],
            "security_id": ["A"] * 7 + ["B"] * 4,
            "ticker": ["A"] * 7 + ["B"] * 4,
        }
    )
    done = pl.DataFrame({"ticker": ["A"], "date": [m[2]]})
    every = details.sample_candidates(scope, done, every=1)
    assert every.height == 10  # all but the pair on disk
    q = details.sample_candidates(scope, done, every=3)
    # A: Jan (first), Mar on disk, Jun; B: Apr (first), Jun
    assert sorted(q.rows()) == [
        ("A", m[0]), ("A", m[5]), ("B", m[3]), ("B", m[5]),
    ]  # fmt: skip


def test_ingest_candidates_adds_top_up_files_and_leaves_month_files(tmp_path, monkeypatch):
    from veyra.ingest import details

    d = date(2009, 3, 31)
    base = pl.DataFrame(
        [{"ticker": "BIG", "date": d, "found": True, "name": "Big Corp"}],
        schema=details.SCHEMA,
    )
    base.write_parquet(tmp_path / f"{d}.parquet")
    before = (tmp_path / f"{d}.parquet").read_bytes()
    monkeypatch.setattr(details, "MONTHLY_DIR", tmp_path)
    monkeypatch.setattr(
        details,
        "candidate_requests",
        lambda every, limit: pl.DataFrame({"ticker": ["SMALL"], "date": [d]}),
    )

    class Client:
        def __init__(self, **kw):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def get(self, path, params=None):
            return {"results": {"name": "Small Co", "type": "CS", "sic_code": "3571"}}

    monkeypatch.setattr(details, "MassiveClient", Client)
    out = details.ingest_candidates(workers=1)
    assert out["fetched"] == 1
    assert (tmp_path / f"{d}.parquet").read_bytes() == before
    assert (tmp_path / f"{d}.c1.parquet").exists()
    got = details.scan_monthly().collect().sort("ticker")
    assert got.select("ticker", "name", "sic_code").rows() == [
        ("BIG", "Big Corp", None),
        ("SMALL", "Small Co", "3571"),
    ]
