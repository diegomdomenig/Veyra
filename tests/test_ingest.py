from datetime import date

import polars as pl
import pytest

from veyra.ingest import bulk, events, grouped_daily, tickers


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


class FakeMassive:
    """Stands in for ``MassiveClient``: ``rows(params)`` are the rows it serves."""

    def __init__(self, rows):
        self.rows = rows

    def __call__(self, *a, **k):
        return self

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get(self, path, params=None):
        return {"results": self.rows(params)}

    def fetch_all(self, path, params=None):
        return self.rows(params)

    def paginate(self, path, params=None):
        yield self.rows(params)


def test_an_empty_answer_is_a_holiday_only_when_the_market_was_closed(tmp_path, monkeypatch):
    monkeypatch.setattr(grouped_daily, "DIR", tmp_path)
    monkeypatch.setattr(grouped_daily, "MassiveClient", FakeMassive(lambda p: []))
    st = grouped_daily.ingest(date(2014, 12, 31), date(2015, 1, 1), workers=1)
    assert st["empty"] == 2
    assert not grouped_daily.path_for(date(2014, 12, 31)).exists()  # a session: asked again
    assert grouped_daily.path_for(date(2015, 1, 1)).exists()


def test_empty_answers_never_replace_reference_files(tmp_path, monkeypatch):
    monkeypatch.setattr(bulk, "path_for", lambda name: tmp_path / f"{name}.parquet")
    monkeypatch.setattr(bulk, "MassiveClient", FakeMassive(lambda p: [{"id": 1}]))
    assert bulk.ingest("splits") == 1
    before = (tmp_path / "splits.parquet").read_bytes()
    monkeypatch.setattr(bulk, "MassiveClient", FakeMassive(lambda p: []))
    with pytest.raises(RuntimeError):
        bulk.ingest("splits")
    assert (tmp_path / "splits.parquet").read_bytes() == before
    with pytest.raises(RuntimeError):
        tickers.fetch_snapshot(FakeMassive(lambda p: []), date(2015, 1, 30))


def test_ticker_master_is_written_only_when_both_lists_are_in(tmp_path, monkeypatch):
    monkeypatch.setattr(tickers, "MASTER_DIR", tmp_path)
    half = FakeMassive(lambda p: [{"ticker": "A"}] if p["active"] == "true" else [])
    monkeypatch.setattr(tickers, "MassiveClient", half)
    with pytest.raises(RuntimeError):
        tickers.ingest_master()
    assert not list(tmp_path.glob("*"))
    monkeypatch.setattr(tickers, "MassiveClient", FakeMassive(lambda p: [{"ticker": "A"}]))
    assert tickers.ingest_master() == {"active": 1, "inactive": 1}


def test_a_download_that_broke_off_never_replaces_a_reference_file(tmp_path, monkeypatch):
    def serve(n):
        rows = [{"id": i} for i in range(n)]
        monkeypatch.setattr(bulk, "MassiveClient", FakeMassive(lambda p: rows))

    path = tmp_path / "splits.parquet"
    monkeypatch.setattr(bulk, "path_for", lambda name: path)
    serve(100)
    bulk.ingest("splits")
    before = path.read_bytes()
    serve(94)
    with pytest.raises(RuntimeError, match="94 rows, the file on disk has 100"):
        bulk.ingest("splits")
    assert path.read_bytes() == before
    serve(95)  # a few withdrawn rows are normal
    assert bulk.ingest("splits") == 95
    serve(10)
    assert bulk.ingest("splits", force=True) == 10 and pl.read_parquet(path).height == 10
