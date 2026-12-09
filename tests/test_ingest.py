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
