from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import bars as B
from veyra.research.intraday import calendar as CAL


def _bdays(a: str, b: str) -> np.ndarray:
    d = np.arange(np.datetime64(a, "D"), np.datetime64(b, "D") + np.timedelta64(1, "D"))
    return d[np.is_busday(d)]


def test_calendar_matches_r2_flows_import(monkeypatch, tmp_path):
    from veyra.research.intraday.alphas import r2_flows as R

    monkeypatch.setattr(CAL, "RUSSELL", tmp_path / "none.parquet")
    monkeypatch.setattr(CAL, "SP500", tmp_path / "none.parquet")
    s = _bdays("2016-01-01", "2016-12-31")
    cal = CAL.calendar(s)
    assert R.calendar is CAL.calendar and R.third_friday is CAL.third_friday
    assert cal.height == len(s) and not cal["russell"].any() and not cal["sp_change"].any()
    assert cal.filter(pl.col("quad"))["session"].to_list() == [
        date(2016, 3, 18), date(2016, 6, 17), date(2016, 9, 16), date(2016, 12, 16)]  # fmt: skip


def test_last_session_of_the_week_across_new_year(monkeypatch, tmp_path):
    monkeypatch.setattr(CAL, "RUSSELL", tmp_path / "none.parquet")
    monkeypatch.setattr(CAL, "SP500", tmp_path / "none.parquet")
    s = _bdays("2012-01-02", "2013-12-31")
    fri = CAL.calendar(s).filter(pl.col("fri"))["session"].to_list()
    # every Friday, and the last session of the list (its week has no Friday in it)
    assert fri == [d for d in s.tolist() if d.weekday() == 4] + [date(2013, 12, 31)]


def test_lowvol_schedule():
    s = _bdays("2014-01-01", "2015-12-31")
    s = s[s != np.datetime64("2015-05-15")]  # pretend a holiday: the effective day moves back
    sch = CAL.lowvol_schedule(s)
    assert sch.height == 8 and sch["confirmed"].all()
    first = sch.row(0, named=True)
    assert first["ref"] == date(2014, 1, 31) and first["effective"] == date(2014, 2, 21)
    assert date(2015, 5, 14) in sch["effective"].to_list()
    assert not CAL.lowvol_schedule(s, "SPHB")["confirmed"].any()
    with pytest.raises(ValueError):
        CAL.lowvol_schedule(s, "XYZ")


def test_cutoff_regimes_and_safe_bucket():
    d = np.array(["2019-03-29", "2019-04-01", "2018-10-26", "2018-10-29", "2019-11-04"],
                 dtype="datetime64[D]")  # fmt: skip
    lx = np.array([[CAL.NYSE, CAL.NASDAQ, CAL.ARCA, CAL.AMEX, 0]] * len(d))
    cut = CAL.moc_cutoff(d, lx)
    hm = CAL.hm
    assert cut[:, 0].tolist() == [hm(15, 45), hm(15, 50), hm(15, 45), hm(15, 45), hm(15, 50)]
    assert cut[:, 1].tolist() == [hm(15, 55), hm(15, 55), hm(15, 50), hm(15, 55), hm(15, 50)]
    assert (cut[:, 2] == hm(15, 59)).all() and (cut[:, 3] == cut[:, 0]).all()
    assert (cut[:, 4] == np.minimum(cut[:, 0], cut[:, 1])).all()  # unknown: the earliest
    k = CAL.safe_bucket(d, lx)
    k1540, k1545, k1550 = B.bucket_of("15:40"), B.bucket_of("15:45"), B.bucket_of("15:50")
    assert k[0].tolist() == [k1540, k1550, B.bucket_of("15:55"), k1540, k1540]
    assert k[1].tolist()[:2] == [k1545, k1550]
    for kk, c in zip(k.ravel(), cut.ravel(), strict=True):  # strictly before the cut-off
        end = 9 * 60 + 30 + 5 * (kk + 1)
        assert end < c and end + 5 >= c
    assert (CAL.safe_bucket(d, lx, latest=k1545) <= k1545).all()
    early = np.array([True, False, False, False, False])
    ke = CAL.safe_bucket(d, lx, early)
    assert ke[0, 0] == B.bucket_of("12:40") and (ke[1:] == k[1:]).all()
    m = CAL.decision_minute(d, lx, early)
    assert m[0, 0] == hm(12, 40) and m[0, 2] == hm(12, 45)  # Arca capped at 15:45 - 3h
    assert m[1].tolist() == [hm(15, 45)] * 5 and m[3, 0] == hm(15, 40)


def test_cutoff_minutes_keeps_the_m1_convention():
    d = np.array(["2015-06-01", "2019-06-03"], dtype="datetime64[D]")
    lx = np.array([[CAL.NYSE, CAL.NASDAQ, CAL.ARCA]] * 2)
    cut = CAL.cutoff_minutes(d, lx, np.array([False, True]))
    assert cut[0, 0] == CAL.hm(15, 45) and cut[0, 1] == CAL.hm(15, 50) and np.isnan(cut[0, 2])
    assert np.isnan(cut[1]).all()  # early close
