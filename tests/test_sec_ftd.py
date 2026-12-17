import io
import zipfile
from datetime import UTC, date, datetime

import pytest

from veyra.sec import ftd


def test_period_from_names():
    assert ftd.period("cnsfails202611a.zip") == (date(2026, 11, 1), date(2026, 11, 15), "half")
    assert ftd.period("cnsfails202402b.zip") == (date(2024, 2, 16), date(2024, 2, 29), "half")
    assert ftd.period("cnsp_sec_fails_2008q4.zip") == (
        date(2008, 10, 1),
        date(2008, 12, 31),
        "quarter",
    )
    assert ftd.period("readme.zip") is None


def _utc(*a) -> datetime:
    return datetime(*a, tzinfo=UTC)


def test_last_modified_before_cutoff_is_same_session():
    # 2026-11-30 12:48 UTC = 07:48 ET on a Monday session
    pub, basis, known = ftd.publication("cnsfails202611a.zip", _utc(2026, 11, 30, 12, 48))
    assert basis == "last_modified" and known == date(2026, 11, 30)
    assert pub == _utc(2026, 11, 30, 12, 48)


def test_last_modified_after_cutoff_or_weekend_is_next_session():
    # 2025-02-28 21:06 UTC = 16:06 ET Friday -> Monday
    _, basis, known = ftd.publication("cnsfails202502a.zip", _utc(2025, 2, 28, 21, 6))
    assert basis == "last_modified" and known == date(2025, 3, 3)


def test_last_modified_after_early_close_cutoff_is_next_session():
    # 2025-11-28 (half day) 18:00 UTC = 13:00 ET, after the 12:30 cutoff -> Monday
    _, basis, known = ftd.publication("cnsfails202511a.zip", _utc(2025, 11, 28, 18, 0))
    assert basis == "last_modified" and known == date(2025, 12, 1)
    _, _, known = ftd.publication("cnsfails202511a.zip", _utc(2025, 11, 28, 17, 0))
    assert known == date(2025, 11, 28)  # 12:00 ET


def test_migration_timestamp_falls_back_to_rule():
    # every pre-2020 file reads 2020-12-19 (site migration): too late to be the posting
    pub, basis, known = ftd.publication("cnsfails201501a.zip", _utc(2020, 12, 19, 9, 31))
    assert basis == "lag_rule"
    assert pub.date() == date(2015, 2, 8)  # Jan 15 + 24 days (a Sunday)
    assert known == date(2015, 2, 9)


def test_missing_last_modified_uses_rule():
    _, basis, known = ftd.publication("cnsfails201006b.zip", None)
    assert basis == "lag_rule" and known == date(2010, 7, 26)  # Jun 30 + 24 = Sat Jul 24 -> Mon


def test_quarterly_and_backfill():
    _, basis, known = ftd.publication("cnsp_sec_fails_2008q2.zip", None)
    assert basis == "quarterly" and known == date(2008, 11, 3)  # Oct 31 (Fri) -> Mon
    _, basis, known = ftd.publication("cnsp_sec_fails_2005q1.zip", _utc(2020, 12, 19))
    assert basis == "backfill" and known == date(2010, 2, 25)


TEXT = (
    "SETTLEMENT DATE|CUSIP|SYMBOL|QUANTITY (FAILS)|DESCRIPTION|PRICE\r\n"
    "20261102|084670702|BRKB|200|BERKSHIRE HATHWY INC(HLDG CO)B|542.49\r\n"
    "20261102|000375204|ABB|534157|ABB LTD | ADS|.\r\n"
    "20261103|12345X100||10|NO SYMBOL CO|1.5\r\n"
    "Trailer record count 3\r\n"
    "Trailer total quantity of shares 534367\r\n"
)


def test_parse_text_handles_pipes_dots_and_trailers():
    df = ftd.parse_text(TEXT)
    assert df.height == 3
    r = df.row(1, named=True)
    assert r["description"] == "ABB LTD | ADS" and r["price"] is None
    assert r["quantity"] == 534157 and r["settlement_date"] == date(2026, 11, 2)
    assert df.row(0, named=True)["price"] == pytest.approx(542.49)
    assert df.row(2, named=True)["symbol"] is None


def test_parse_zip_reads_every_member():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("cnsp_sec_fails_200404.txt", TEXT)
        z.writestr("cnsp_sec_fails_200405.txt", TEXT.replace("20261102", "20040503"))
    df = ftd.parse_zip(buf.getvalue())
    assert df.height == 6
    assert df.filter(df["settlement_date"] == date(2004, 5, 3)).height == 2


def test_rule_date_inside_a_funding_lapse_moves_after_it():
    # Dec 2018 second half: Dec 31 + 24 = Jan 24 2019, inside the lapse -> Jan 25 + 14 = Feb 8
    pub, basis, known = ftd.publication("cnsfails201812b.zip", None)
    assert basis == "lag_rule" and pub.date() == date(2019, 2, 8)
    assert known == date(2019, 2, 11)


def test_migration_date_is_never_trusted_even_inside_window():
    _, basis, _ = ftd.publication("cnsfails202011a.zip", _utc(2020, 12, 19, 10, 0))
    assert basis == "lag_rule"


def test_head_last_modified_retries_and_never_silently_drops_the_date(monkeypatch):
    import httpx

    from veyra.sec import client as C

    monkeypatch.setattr(C.SecClient, "_sleep", staticmethod(lambda *a: None))
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(req.method)
        if len(calls) == 1:
            return httpx.Response(429)
        return httpx.Response(200, headers={"Last-Modified": "Mon, 30 Nov 2026 12:48:00 GMT"})

    with C.SecClient(user_agent="t t@x.org", transport=httpx.MockTransport(handler)) as cl:
        assert ftd._head_last_modified(cl, "https://x/f.zip") == "Mon, 30 Nov 2026 12:48:00 GMT"
    assert calls == ["HEAD", "HEAD"]  # the 429 was retried, not read as "no date"

    def always_503(req: httpx.Request) -> httpx.Response:
        return httpx.Response(503)

    cl = C.SecClient(user_agent="t t@x.org", max_retries=1,
                     transport=httpx.MockTransport(always_503))  # fmt: skip
    with cl, pytest.raises(C.SecError):
        ftd._head_last_modified(cl, "https://x/f.zip")
