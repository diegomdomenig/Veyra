"""Bringing the intraday tables to later data: a table grows more than once, a grown year is built
again, and an input that ends early is an error."""

import os
from datetime import date, timedelta
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra import config
from veyra.intraday import trade_buckets as TB
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3, r3_data, r3_flow
from veyra.research.intraday import r6_extend as X
from veyra.research.intraday.rules import _flow_more, _open6, _open6_retail, _r4flow

END = date(2023, 12, 29)
KEY = ["security_id", "session"]
LATE = pl.col("session") >= date(2022, 1, 1)


@pytest.fixture(autouse=True)
def calendar(monkeypatch):
    days = pl.date_range(date(2021, 1, 1), END, "1d", eager=True)
    monkeypatch.setattr(r3, "calendar", lambda: pl.DataFrame({"date": days}))
    monkeypatch.setattr(X, "A", 2022)


def table(last, value, first=date(2021, 6, 1)):
    d = pl.date_range(first, last, "1d", eager=True)
    return pl.DataFrame({"security_id": ["A"] * d.len(), "session": d, "v": [value] * d.len()})


def test_a_table_is_lengthened_a_second_time(tmp_path):
    f = tmp_path / "t.parquet"
    table(date(2021, 12, 31), 0).write_parquet(f)
    until = pl.col("session") >= X._last()
    for v, last in ((1, END - timedelta(21)), (2, END)):
        X.join(f, table(last, v), LATE, KEY, until=pl.col("session") >= last if v == 1 else until)
    x = pl.read_parquet(f)
    assert x["session"].max() == END and not x.select(KEY).is_duplicated().any()
    assert x.filter(~LATE)["v"].unique().to_list() == [0]  # what the rules were judged on stays
    assert x.filter(LATE)["v"].unique().to_list() == [2]


def test_a_build_that_ends_early_or_lost_rows_leaves_the_table_alone(tmp_path):
    f = tmp_path / "t.parquet"
    table(END, 0).write_parquet(f)
    with pytest.raises(RuntimeError, match="ends before the calendar"):
        X.join(f, table(END - timedelta(1), 1), LATE, KEY, until=pl.col("session") >= X._last())
    few = pl.concat([table(date(2021, 12, 31), 1), table(END, 1, first=END)])
    with pytest.raises(RuntimeError, match="source missing"):
        X.join(f, few, LATE, KEY, until=pl.col("session") >= X._last())
    assert pl.read_parquet(f).equals(table(END, 0))


def test_a_scratch_file_older_than_the_calendar_is_built_again(tmp_path, monkeypatch):
    f, days = tmp_path / "scratch", tmp_path / "days"
    monkeypatch.setattr(X.R, "days_path", lambda y: days)
    days.write_text("")
    assert X._old(f)
    f.write_text("")
    os.utime(days, (1000, 1000))
    assert not X._old(f)
    os.utime(f, (999, 999))
    assert X._old(f)


# --------------------------------------------------------------------------- arrays by year

IDS = ["A", "B"]


def grid(monkeypatch, days):
    """A year (2023) of ``days`` sessions in the 5-minute and the 1-minute panel."""
    dates = np.arange(
        np.datetime64("2023-06-01"), np.datetime64("2023-06-01") + np.timedelta64(days, "D")
    )
    g = SimpleNamespace(dates=dates, ids=IDS, D=days, N=len(IDS))
    monkeypatch.setattr(B, "load_year", lambda y, fields=(): g)
    monkeypatch.setattr(MP, "load_year", lambda y, fields=(): g)
    return dates.tolist()


def buckets(root, days):
    """Trade buckets of 2023 on ``days``: before, in and after the session, 1 in every column."""
    rows = [
        {"security_id": s, "session_date": d, "bucket": k}
        for s in IDS
        for d in days
        for k in (-1, 0, 6, 7, 8, 9, 10, 11, 78)
    ]
    ones = {c: pl.lit(1, t) for c, t in TB.SCHEMA.items() if c not in rows[0]}
    f = root / "parts_holdout" / "2023" / "2023-06.parquet"
    f.parent.mkdir(parents=True, exist_ok=True)
    pl.DataFrame(rows).with_columns(**ones).write_parquet(f)


BUILDERS = [
    (r3_flow, "buy.npy", "done"),
    (_flow_more, "trf.npy", "done"),
    (_open6_retail, "r6_rbn.npy", "done"),
    (_r4flow, "rn.npy", "done2"),
]


@pytest.mark.parametrize(("module", "name", "mark"), BUILDERS)
def test_a_year_that_grew_is_built_again(module, name, mark, tmp_path, monkeypatch):
    monkeypatch.setattr(TB, "OUT_DIR", tmp_path / "buckets")
    if module is r3_flow:
        monkeypatch.setattr(r3_flow, "flow_dir", lambda y: tmp_path / str(y))
    else:
        monkeypatch.setattr(module, "ROOT", tmp_path)
    f, done = tmp_path / "2023" / name, tmp_path / "2023" / mark
    days = grid(monkeypatch, 3)
    buckets(tmp_path / "buckets", days)
    module.build([2023])
    assert np.load(f).shape[0] == 3 and done.exists()
    before = f.stat().st_mtime_ns
    module.build([2023])
    assert f.stat().st_mtime_ns == before  # nothing new: left as it is

    days = grid(monkeypatch, 5)
    with pytest.raises(RuntimeError, match="no trades on the last session"):
        module.build([2023])  # the bars have grown, the trades have not
    assert not done.exists()
    buckets(tmp_path / "buckets", days)
    module.build([2023])
    a = np.load(f)
    assert a.shape[0] == 5 and np.isfinite(a[:, 0]).all() and done.exists()


def test_norms_of_a_year_that_grew_are_built_again(tmp_path, monkeypatch):
    monkeypatch.setattr(r3_data, "norms_dir", lambda y: tmp_path / str(y))
    monkeypatch.setattr(r3_data.R, "days_path", lambda y: tmp_path / "none")
    monkeypatch.setattr(B, "year_dir", lambda y: tmp_path / "none")
    for days in (12, 12, 15):
        dates = grid(monkeypatch, days)
        shapes = [(days, k, len(IDS)) for k in (78, 78, 13, 13)]
        calls = []

        def inputs(y, shapes=shapes, calls=calls):
            calls.append(y)
            return [np.ones(s, np.float32) for s in shapes], IDS

        monkeypatch.setattr(r3_data, "_year_inputs", inputs)
        fresh = not (tmp_path / "2023" / "rvr.npy").exists()
        r3_data.build([2023])
        assert bool(calls) == (fresh or days == 15)
        assert np.load(tmp_path / "2023" / "rvr.npy").shape[0] == len(dates)


def test_grids_that_did_not_grow_together_are_refused(monkeypatch):
    dates = grid(monkeypatch, 3)
    monkeypatch.setattr(r3, "calendar", lambda: pl.DataFrame({"date": dates}))
    X._same_sessions([2023])
    monkeypatch.setattr(r3, "calendar", lambda: pl.DataFrame({"date": dates[:-1]}))
    with pytest.raises(RuntimeError, match="different sessions"):
        X._same_sessions([2023])


# --------------------------------------------------------------------------- pinned targets


def test_targets_pinned_by_tape_after_2021(tmp_path, monkeypatch):
    """A stock that opens 30% higher and stands still from 10:00 to 10:30 is pinned from the next session on, though no
    paper is there yet. Its trades of 2023 lie in ``parts_holdout``."""
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(TB, "OUT_DIR", tmp_path / "buckets")
    monkeypatch.setattr(_open6, "PINNED", tmp_path / "pinned.parquet")
    sec = tmp_path / "clean" / "sec" / "events.parquet"
    sec.parent.mkdir(parents=True)
    pl.DataFrame(schema={"security_id": pl.String, "event_type": pl.String, "amendment": pl.Boolean, "side": pl.String,
                         "role": pl.String, "known": pl.Date}).write_parquet(sec)  # fmt: skip
    days = [date(2023, 5, 1) + timedelta(k) for k in range(40)]
    jump, rows = 30, []
    for s in IDS:
        old = 10.0
        for k, d in enumerate(days):
            c = 13.0 if s == "A" and k >= jump else 10.0
            rows.append({"security_id": s, "date": d, "open": c, "high": c * 1.001, "low": c, "close": c, "ret": c / old - 1,
                         "dollar_volume": 5e6, "split_factor": 1.0})  # fmt: skip
            old = c
    for y, x in ((2022, rows[:0]), (2023, rows)):
        f = tmp_path / "clean" / "bars" / str(y) / "p.parquet"
        f.parent.mkdir(parents=True)
        pl.DataFrame(x, schema=pl.DataFrame(rows).schema).write_parquet(f)
    with pytest.raises(FileNotFoundError, match="no trade buckets of 2023"):
        _open6.build_pinned(2023, 2023)
    buckets(tmp_path / "buckets", days)
    _open6.build_pinned(2023, 2023)
    x = pl.read_parquet(tmp_path / "pinned.parquet").filter(pl.col("kind") == "deal")
    assert x["security_id"].unique().to_list() == ["A"]
    assert sorted(x["session"]) == days[jump + 1 :]


def test_reports_do_not_read_a_period_still_to_come(tmp_path, monkeypatch):
    """A 10-Q that also carries its cash flow and assets with an end typed a year late."""
    from datetime import UTC, datetime

    from veyra.research.intraday.rules import _filings6b, _first_print

    rows = []
    for y in (2014, 2015):
        filed, own = date(y, 5, 5), (date(y, 1, 1), date(y, 3, 31))
        periods = [(*own, 0.0)] + (
            [(date(2015, 4, 1), date(2016, 3, 31), 500.0)] if y == 2015 else []
        )
        for start, end, more in periods:
            for item, tag, s, v in (("cfo", "Cfo", start, 10.0 * (y - 2010)), ("assets", "Assets", None, 100.0),
                                    ("net_income", "NetIncomeLoss", start, 5.0)):  # fmt: skip
                rows.append(("9", f"a{y}", "10-Q", item, 0, tag, s, end, v + more, filed))
    cols = ["cik", "accn", "form", "item", "prio", "tag", "start", "end", "val", "filed"]
    pl.DataFrame(rows, schema=cols, orient="row").write_parquet(tmp_path / "facts.parquet")
    pl.DataFrame({"cik": ["9"] * 2, "accn": ["a2014", "a2015"], "form": ["10-Q"] * 2,
                  "accepted": [datetime(y, 5, 5, 20, tzinfo=UTC) for y in (2014, 2015)]}
                 ).write_parquet(tmp_path / "filings.parquet")  # fmt: skip
    monkeypatch.setattr(_first_print.RM, "SEC", tmp_path)
    monkeypatch.setattr(_filings6b.F, "SEC", tmp_path)
    got = _first_print.reports().select("end", "cfo", "assets").rows()
    assert got == [(date(2014, 3, 31), 40.0, 100.0), (date(2015, 3, 31), 50.0, 100.0)]
    c = _filings6b._accruals()
    assert c.select("end", "c").rows() == [(date(2015, 3, 31), pytest.approx((45 - 35) / 100))]
