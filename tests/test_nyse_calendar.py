from datetime import UTC, date, datetime

import numpy as np
import polars as pl

from veyra.qa import nyse_calendar as C
from veyra.qa.nyse_calendar import holidays


def test_2024_holidays():
    assert set(holidays(2024)) == {
        date(2024, 1, 1),
        date(2024, 1, 15),
        date(2024, 2, 19),
        date(2024, 3, 29),
        date(2024, 5, 27),
        date(2024, 6, 19),
        date(2024, 7, 4),
        date(2024, 9, 2),
        date(2024, 11, 28),
        date(2024, 12, 25),
    }


def test_observed_rules():
    h2022 = holidays(2022)
    assert date(2022, 6, 20) in h2022  # Juneteenth on Sunday -> Monday
    assert date(2022, 12, 26) in h2022  # Christmas on Sunday -> Monday
    assert date(2022, 1, 17) in h2022
    # Jan 1 2022 was a Saturday: NYSE stayed open on Fri 2021-12-31.
    assert date(2021, 12, 31) not in holidays(2021)
    assert date(2015, 7, 3) in holidays(2015)  # July 4 on Saturday -> Friday


def test_no_juneteenth_before_2022_and_special_closures():
    assert not any(d.month == 6 and d.day in (18, 19, 20) for d in holidays(2021))
    assert date(2012, 10, 29) in holidays(2012)
    assert date(2025, 1, 9) in holidays(2025)


def test_month_sessions():
    from veyra.qa.nyse_calendar import last_session_of_month, next_session

    assert last_session_of_month(2024, 3) == date(2024, 3, 28)  # Good Friday 3/29
    assert last_session_of_month(2024, 12) == date(2024, 12, 31)
    assert last_session_of_month(2026, 1) == date(2026, 1, 30)  # 1/31 is a Saturday
    assert next_session(date(2024, 12, 31)) == date(2025, 1, 2)
    assert next_session(date(2012, 10, 26)) == date(2012, 10, 31)  # Hurricane Sandy


# --------------------------------------------------------------------------- decision cutoff


def test_early_closes():
    ec = C.early_closes(2019, 2020)
    assert date(2019, 7, 3) in ec and date(2019, 11, 29) in ec and date(2019, 12, 24) in ec
    assert date(2020, 7, 3) not in ec  # a holiday (July 4 on a Saturday)
    assert date(2020, 11, 27) in ec and date(2020, 12, 24) in ec
    assert C.is_early_close(date(2019, 11, 29)) and not C.is_early_close(date(2019, 11, 27))


# NYSE 13:00 closes 2008-2026, written out from the published NYSE calendars (not derived
# from the rule): the day after Thanksgiving, July 3 and December 24 when a Monday-Thursday
# session. No early close in years where July 3 / December 24 is a weekend or the observed
# holiday itself (July 3 2009/2015/2020/2026, December 24 2010/2021), nor on the Friday before
# a weekend July 4 / Christmas (July 2 2010/2021, December 23 2011/2016/2022).
NYSE_EARLY_CLOSES_2008_2026 = {
    date(2008, 7, 3), date(2008, 11, 28), date(2008, 12, 24),
    date(2009, 11, 27), date(2009, 12, 24),
    date(2010, 11, 26),
    date(2011, 11, 25),
    date(2012, 7, 3), date(2012, 11, 23), date(2012, 12, 24),
    date(2013, 7, 3), date(2013, 11, 29), date(2013, 12, 24),
    date(2014, 7, 3), date(2014, 11, 28), date(2014, 12, 24),
    date(2015, 11, 27), date(2015, 12, 24),
    date(2016, 11, 25),
    date(2017, 7, 3), date(2017, 11, 24),
    date(2018, 7, 3), date(2018, 11, 23), date(2018, 12, 24),
    date(2019, 7, 3), date(2019, 11, 29), date(2019, 12, 24),
    date(2020, 11, 27), date(2020, 12, 24),
    date(2021, 11, 26),
    date(2022, 11, 25),
    date(2023, 7, 3), date(2023, 11, 24),
    date(2024, 7, 3), date(2024, 11, 29), date(2024, 12, 24),
    date(2025, 7, 3), date(2025, 11, 28), date(2025, 12, 24),
    date(2026, 11, 27), date(2026, 12, 24),
}  # fmt: skip


def test_early_closes_pinned_2008_2026():
    assert C.early_closes(2008, 2026) == NYSE_EARLY_CLOSES_2008_2026
    assert all(C.is_session(d) for d in NYSE_EARLY_CLOSES_2008_2026)
    # the vectorised helpers use the same list
    early = set(C._early_series().filter(C._early_series().dt.year().is_between(2008, 2026)))
    assert early == NYSE_EARLY_CLOSES_2008_2026


def test_cutoff_scalar_and_known_session():
    assert C.cutoff_minute(date(2019, 11, 27)) == 15 * 60 + 30
    assert C.cutoff_minute(date(2019, 11, 29)) == 12 * 60 + 30
    assert C.before_cutoff(datetime(2019, 11, 29, 12, 29))
    assert not C.before_cutoff(datetime(2019, 11, 29, 12, 30))
    # half day: 12:30-15:30 counts from the next session (Monday)
    assert C.known_session(datetime(2019, 11, 29, 14, 0)) == date(2019, 12, 2)
    assert C.known_session(datetime(2019, 11, 29, 11, 0)) == date(2019, 11, 29)
    assert C.known_session(datetime(2019, 11, 27, 15, 29)) == date(2019, 11, 27)
    assert C.known_session(datetime(2019, 11, 27, 15, 30)) == date(2019, 11, 29)


def test_cutoff_vectorised_agrees_with_scalar():
    days = np.array(["2019-11-27", "2019-11-29", "2019-12-24", "2019-12-26", "NaT"],
                    dtype="datetime64[D]")  # fmt: skip
    assert C.cutoff_minutes(days).tolist() == [930, 750, 750, 930, 930]
    ts = [datetime(2019, 12, 24, 12, 29, 59), datetime(2019, 12, 24, 12, 30),
          datetime(2019, 12, 24, 15, 0), datetime(2019, 12, 23, 15, 0),
          datetime(2019, 12, 23, 15, 30)]  # fmt: skip
    df = pl.DataFrame({"ts": ts}).with_columns(
        C.before_cutoff_expr(pl.col("ts")).alias("b"), C.known_date_expr(pl.col("ts")).alias("k")
    )
    assert df["b"].to_list() == [True, False, False, True, False]
    assert df["k"].to_list() == [date(2019, 12, 24), date(2019, 12, 25), date(2019, 12, 25),
                                 date(2019, 12, 23), date(2019, 12, 24)]  # fmt: skip
    # a tz-aware New York column gives the same answer
    aware = pl.DataFrame({"ts": [datetime(2019, 12, 24, 18, 0, tzinfo=UTC)]}).select(
        C.known_date_expr(pl.col("ts").dt.convert_time_zone("America/New_York"))
    )
    assert aware.item() == date(2019, 12, 25)  # 13:00 ET on a half day
