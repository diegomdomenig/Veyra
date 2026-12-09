from datetime import date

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
