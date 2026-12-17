"""Non-USD dividends: FX conversion, USD records preferred, and the validate anti-join."""

from datetime import date

import polars as pl
import pytest

from veyra.clean import fx, prices, validate


def _rates(rows):
    return pl.DataFrame(
        rows,
        schema={"currency": pl.String, "date": pl.Date, "usd_per_unit": pl.Float64},
        orient="row",
    )


RATES = _rates(
    [
        ("CAD", date(2020, 3, 2), 0.75),
        ("CAD", date(2020, 3, 3), 0.80),
        ("EUR", date(2020, 3, 3), 1.10),
    ]
)


def _divs(rows):
    """(security_id, event_date, cash_amount, currency) -> dividend records on bar_date."""
    return pl.DataFrame(
        rows,
        schema={
            "security_id": pl.String,
            "event_date": pl.Date,
            "cash_amount": pl.Float64,
            "currency": pl.String,
        },
        orient="row",
    ).with_columns(pl.col("event_date").alias("bar_date"))


def test_usd_rates_respects_quote_direction(monkeypatch, tmp_path):
    # DEXCAUS is CAD per USD (inverted); DEXUSEU is USD per EUR (taken as is).
    values = {"DEXCAUS": 1.25, "DEXUSEU": 1.10}
    monkeypatch.setattr(fx, "FX_SERIES", {"CAD": ("DEXCAUS", True), "EUR": ("DEXUSEU", False)})
    monkeypatch.setattr(fx.fred, "raw_path", lambda sid, name: tmp_path)  # exists
    monkeypatch.setattr(
        fx,
        "latest_values",
        lambda sid: pl.DataFrame({"date": [date(2020, 3, 3)], "value": [values[sid]]}),
    )
    r = {c: v for c, _, v in fx.usd_rates().rows()}
    assert r["CAD"] == pytest.approx(0.8)
    assert r["EUR"] == pytest.approx(1.1)


def test_to_usd_maths_and_last_rate_before():
    df = pl.DataFrame(
        {
            "currency": ["CAD", "CAD", "EUR", "USD", "BMD"],
            "event_date": [
                date(2020, 3, 3),
                date(2020, 3, 7),  # no rate that day: the last one before (3 March)
                date(2020, 3, 3),
                date(2020, 3, 3),
                date(2020, 3, 3),  # pegged 1:1, no series needed
            ],
            "cash_amount": [1.0, 2.0, 0.5, 0.3, 0.44],
        }
    )
    out = fx.to_usd(df, RATES)
    assert out["amount_usd"].to_list() == pytest.approx([0.80, 1.60, 0.55, 0.30, 0.44])
    assert out["currency"].to_list() == df["currency"].to_list()  # order kept


def test_to_usd_missing_or_stale_rate_is_null():
    df = pl.DataFrame(
        {
            "currency": ["ILS", "CAD", "CAD", None],
            "event_date": [date(2020, 3, 3), date(2020, 4, 30), date(2020, 1, 1), date(2020, 3, 3)],
            "cash_amount": [1.0, 1.0, 1.0, 1.0],
        }
    )
    out = fx.to_usd(df, RATES)
    # no ILS series; CAD rate 58 days old; CAD before the first rate; no currency
    assert out["amount_usd"].null_count() == 4


def test_usd_record_preferred_over_foreign_one():
    d = _divs(
        [
            ("CNQ", date(2020, 3, 3), 0.30, "USD"),
            ("CNQ", date(2020, 3, 3), 0.40, "CAD"),  # same payment: dropped
            ("PT", date(2020, 3, 2), 1.31, "USD"),
            ("PT", date(2020, 3, 3), 1.00, "EUR"),  # one day apart: dropped
            ("RY", date(2020, 3, 3), 1.00, "CAD"),  # no USD record: converted
        ]
    )
    out, st = prices._dividends_to_usd(d, RATES)
    got = sorted(out.select("security_id", pl.col("cash_amount").round(9)).rows())
    assert got == [("CNQ", 0.30), ("PT", 1.31), ("RY", 0.80)]
    assert st["dividends_foreign_dropped_usd_record"] == 2
    assert st["dividends_foreign_converted"] == 1


def test_foreign_record_far_from_usd_records_is_converted():
    d = _divs(
        [
            ("RY", date(2020, 1, 2), 0.60, "USD"),
            ("RY", date(2020, 3, 3), 1.00, "CAD"),  # 61 days away, different amount
        ]
    )
    out, st = prices._dividends_to_usd(d, RATES)
    assert sorted(out["cash_amount"].to_list()) == pytest.approx([0.60, 0.80])
    assert st["dividends_foreign_converted"] == 1


def test_mislabelled_currency_taken_as_usd():
    # A US payer's regular 0.15 labelled CAD between USD records of 0.15 is a USD payment.
    d = _divs(
        [
            ("ATLO", date(2019, 12, 2), 0.15, "USD"),
            ("ATLO", date(2020, 3, 3), 0.15, "CAD"),
            ("ATLO", date(2020, 6, 1), 0.15, "USD"),
        ]
    )
    out, st = prices._dividends_to_usd(d, RATES)
    assert out["cash_amount"].to_list() == pytest.approx([0.15, 0.15, 0.15])
    assert st["dividends_foreign_taken_as_usd"] == 1
    assert st["dividends_foreign_converted"] == 0


def test_missing_rate_and_adr_left_out_and_counted():
    d = _divs(
        [
            ("ICL", date(2020, 3, 3), 0.5, "ILS"),  # no ILS rate
            ("VOD", date(2020, 3, 3), 2.0, "EUR"),  # ADR: ratio unknown
            ("RY", date(2020, 3, 3), 1.0, "CAD"),
        ]
    )
    out, st = prices._dividends_to_usd(d, RATES, adrs=pl.Series(["VOD"]))
    assert out["security_id"].to_list() == ["RY"]
    assert st["dividends_foreign_no_rate"] == 1
    assert st["dividends_foreign_dropped_adr"] == 1


def test_dividends_without_bar_anti_join():
    records = pl.DataFrame(
        {
            "ticker": ["RY", "RY", "RY", "XYZ"],
            "ex_date": [
                date(2020, 1, 23),  # booked on its bar
                date(2020, 4, 22),  # bar exists, no dividend: missing
                date(2020, 7, 25),  # Saturday: next bar (27 July) has none: missing
                date(2020, 4, 22),  # no bar for the ticker at all: not ours
            ],
            "cash_amount": [0.8, 0.8, 0.8, 1.0],
            "currency": ["USD", "CAD", "CAD", "CAD"],
        }
    )
    bars = pl.DataFrame(
        {
            "ticker": ["RY", "RY", "RY"],
            "date": [date(2020, 1, 23), date(2020, 4, 22), date(2020, 7, 27)],
            "dividend": [0.6, None, 0.0],
        }
    )
    out = validate.dividends_without_bar(records, bars)
    assert out.select("ticker", "ex_date").rows() == [
        ("RY", date(2020, 4, 22)),
        ("RY", date(2020, 7, 25)),
    ]
