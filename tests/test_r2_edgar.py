"""Tests for the round-2 EDGAR batch: event timing, signals, multi-day holds, classifiers."""

from __future__ import annotations

import gzip
import json
from datetime import UTC, datetime

import numpy as np
import polars as pl
import pytest

from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.sec import r2_overnight as R

# sessions: Thu 2015-07-02, Mon 07-06 (Fri 07-03 holiday), Tue 07-07; Fri 11-27 early close,
# Mon 11-30
DATES = np.array(["2015-07-02", "2015-07-06", "2015-07-07", "2015-11-27", "2015-11-30"],
                 dtype="datetime64[D]")  # fmt: skip
EARLY = np.array([False, False, False, True, False])


def _ts(*ny: str) -> pl.Series:
    return (
        pl.Series("ts", [datetime.fromisoformat(s) for s in ny])
        .dt.replace_time_zone("America/New_York")
        .dt.convert_time_zone("UTC")
    )


def test_trade_session_rules():
    ts = _ts(
        "2015-07-06 09:19:59",  # before 09:20: that morning's MOO
        "2015-07-06 09:20:00",  # too late for the MOO, before the open: no trade
        "2015-07-06 09:30:00",  # in session
        "2015-07-06 15:29:59",  # in session (30 minutes before the close)
        "2015-07-06 15:30:00",  # last half hour: no trade
        "2015-07-06 15:49:59",  # before the MOC cut-off: no trade
        "2015-07-06 15:50:00",  # overnight -> next session
        "2015-07-02 18:00:00",  # Thursday evening before the holiday -> Monday
        "2015-07-04 11:00:00",  # Saturday -> Monday
        "2015-11-27 12:50:00",  # early close (13:00): overnight from 12:50
        "2015-11-27 12:29:00",  # early close: in session until 12:30
        "2015-11-30 20:00:00",  # after the last session in the calendar: nothing
    )
    d, kind = X.trade_session(ts, DATES, EARLY)
    ov, ins, no = X.OVERNIGHT, X.INSESSION, X.NONE
    assert kind.tolist() == [ov, no, ins, ins, no, no, ov, ov, ov, ov, ins, no]
    assert d.tolist() == [1, -1, 1, 1, -1, -1, 2, 1, 1, 4, 3, -1]


def test_trade_session_seconds_matter():
    d, kind = X.trade_session(_ts("2015-07-06 15:49:59", "2015-07-06 15:50:01"), DATES, EARLY)
    assert kind.tolist() == [X.NONE, X.OVERNIGHT]
    assert d.tolist() == [-1, 2]


def test_overnight_expr():
    ts = _ts("2015-07-06 15:49:00", "2015-07-06 15:50:00", "2015-07-07 09:19:00",
             "2015-07-07 09:20:00", "2015-07-04 12:00:00")  # fmt: skip
    got = pl.DataFrame({"a": ts}).select(R.overnight(pl.col("a")))["a"].to_list()
    assert got == [False, True, True, False, True]


class _Ad:
    def __init__(self, T, N):
        self.oa_vol = np.full((T, N), 1e6)
        self.ca_vol = np.full((T, N), 1e6)


class _View:
    """The parts of ``auction.View`` that ``auction.trade_log`` and ``hold_log`` read."""

    def __init__(self):
        T, N = 6, 2
        self.dates = np.array([f"2015-03-0{i + 2}" for i in range(T)], dtype="datetime64[D]")
        self.member = np.ones((T, N), bool)
        self.suspect = np.zeros((T, N), bool)
        self.r_id = np.full((T, N), 0.01)
        self.ret = np.full((T, N), 0.02)
        self.r_on = np.zeros((T, N))
        self.spy_id = np.full(T, 0.005)
        self.spy_cc = np.full(T, 0.01)
        self.spy_on = np.zeros(T)
        self.oa = np.full((T, N), 10.0)
        self.close = np.full((T, N), 10.0)
        self.dv_rank = np.zeros((T, N))
        self.ad = _Ad(T, N)

    def leg_ret(self, leg):
        return {"id": (self.r_id, self.spy_id)}[leg]


def test_hold_log_chains_auction_and_close_returns(monkeypatch):
    import veyra.research.panel as P

    monkeypatch.setitem(
        P.WINDOWS, "is", (datetime(2015, 3, 1).date(), datetime(2015, 3, 31).date())
    )
    v = _View()
    sig = np.zeros((6, 2), np.int8)
    sig[1, 0] = 1
    sig[4, 1] = -1  # exit at d+2 = row 6: beyond the data -> dropped
    cm = C.CostModel(auction_bps=1.0)
    tl0 = X.hold_log(v, sig, 0, cm)
    assert tl0.height == 2
    assert tl0["gross"].to_list() == pytest.approx([0.01 - 0.005, -(0.01 - 0.005)])
    tl2 = X.hold_log(v, sig, 2, cm)
    assert tl2.height == 1
    exp = 1.01 * 1.02**2 - 1 - (1.005 * 1.01**2 - 1)
    assert tl2["gross"][0] == pytest.approx(exp)
    # one long trade fully hedged: 2 sides + 2 hedge sides of 1 bp
    assert tl2["cost"][0] == pytest.approx(4e-4)


def test_to_signal_nets_sides_and_skips_non_members():
    cx = object.__new__(X.Ctx)
    cx.T, cx.N = 3, 2
    ev = pl.DataFrame({
        "d": [1, 1, 2, 2], "col": [0, 0, 1, 1], "side": [1, -1, -1, -1],
        "kind": [X.OVERNIGHT] * 3 + [X.INSESSION], "member": [True, True, True, True],
    })  # fmt: skip
    s = X.Ctx.to_signal(cx, ev)
    assert s[1, 0] == 0 and s[2, 1] == -1 and s.sum() == -1


def test_second_insider_needs_another_owner_before():
    t0 = datetime(2015, 3, 2, 21, tzinfo=UTC)
    ev = pl.DataFrame({
        "cik": ["1", "1", "1", "2"],
        "owner_cik": ["a", "a", "b", "c"],
        "ts": [t0, t0.replace(day=3), t0.replace(day=5), t0.replace(day=5)],
    })  # fmt: skip
    assert X.second_insider(ev).to_list() == [False, False, True, False]


def test_offering_type():
    conv = ("Filed Pursuant to Rule 424(b)(5) PROSPECTUS SUPPLEMENT $300,000,000 Company A "
            "1.25% Convertible Senior Notes due 2022")  # fmt: skip
    com = ("Filed Pursuant to Rule 424(b)(5) PROSPECTUS SUPPLEMENT 5,000,000 Shares Company A "
           "Common Stock The selling stockholders named in this prospectus supplement")  # fmt: skip
    debt = (
        "Filed Pursuant to Rule 424(b)(2) PROSPECTUS SUPPLEMENT $500,000,000 3.50% Notes due 2025"
    )
    atm = ("Subject to Completion. PROSPECTUS SUPPLEMENT Up to $100,000,000 Common Stock. We have "
           "entered into an equity distribution agreement for at-the-market offerings")  # fmt: skip
    assert X.offering_type(conv)["security"] == "convertible"
    c = X.offering_type(com)
    assert c["security"] == "common" and c["secondary"] and not c["atm"]
    assert X.offering_type(debt)["security"] == "debt"
    a = X.offering_type(atm)
    assert a["security"] == "common" and a["atm"] and a["prelim"]


def test_nt_text_keeps_the_narrative():
    body = ("<html>FORM 12b-25 NOTIFICATION OF LATE FILING PART II RULES 12b-25 (b) and (c) "
            "PART III - NARRATIVE State below in reasonable detail why the report could not be "
            "filed within the prescribed time period. The Company needs more time to complete "
            "its review of revenue recognition. PART IV - OTHER INFORMATION</html>")  # fmt: skip
    t = X.nt_text({"docs": [{"type": "NT 10-K", "body": body}]})
    assert t.startswith("Notification of late filing")
    assert "revenue recognition" in t and "State below" not in t


def test_head_docs_reads_a_cut_submission():
    body = (b"<SEC-DOCUMENT>\n<DOCUMENT>\n<TYPE>424B5\n<SEQUENCE>1\n<TEXT>\n<html>Prospectus "
            b"supplement 5,000,000 shares of common stock")  # fmt: skip
    docs = R.head_docs(body, [])
    assert docs[0]["type"] == "424B5" and "common stock" in docs[0]["body"]


def test_raw_paths_are_this_batchs_own(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "RAW", tmp_path)
    p = R.raw_path("8k", "0000000000-15-000001", 2015)
    assert p.parent.parent.parent == tmp_path and "eightk" not in str(p.relative_to(tmp_path))
    p.parent.mkdir(parents=True)
    p.write_bytes(gzip.compress(json.dumps({"docs": []}).encode()))
    assert R.load_raw("8k", "0000000000-15-000001", 2015) == {"docs": []}


def test_hold_log_from_the_close(monkeypatch):
    import veyra.research.panel as P

    monkeypatch.setitem(
        P.WINDOWS, "is", (datetime(2015, 3, 1).date(), datetime(2015, 3, 31).date())
    )
    v = _View()
    sig = np.zeros((6, 2), np.int8)
    sig[1, 0] = 1
    tl = X.hold_log(v, sig, 2, C.CostModel(auction_bps=1.0), start="close")
    assert tl["gross"][0] == pytest.approx(1.02**2 - 1.01**2)


def test_convertible_amount_and_typed_prefilter():
    t = ("Company A announced the pricing of $450 million aggregate principal amount of 1.0% "
         "convertible senior notes due 2024 in a private offering.")  # fmt: skip
    assert X.convertible_amount(t) == pytest.approx(450e6)
    assert X.convertible_amount("$1,250,000,000 Convertible Notes") == pytest.approx(1.25e9)
    assert X.convertible_amount("no amounts here, convertible") is None
    assert X.typed_prefilter(t, "8.01,9.01")
    cfo = "Item 5.02 The Chief Financial Officer resigned effective immediately."
    assert X.typed_prefilter(cfo, "5.02") and not X.typed_prefilter(cfo, "8.01")
    assert X.typed_prefilter("anything", "4.02") and not X.typed_prefilter("Vote results", "5.07")


# --------------------------------------------------------------------------- the offering list


@pytest.fixture
def offerings(tmp_path, monkeypatch):
    """A small data folder; returns a function that writes its events table."""
    monkeypatch.setattr(R.config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(R, "OUT", tmp_path / "research" / "r2_edgar")
    monkeypatch.setattr(R, "RAW", tmp_path / "raw")
    (tmp_path / "clean" / "sec").mkdir(parents=True)
    R.OUT.mkdir(parents=True)

    def write(accns: list[str], other: str = "8k_8.01") -> None:
        n = len(accns)
        t = datetime(2015, 3, 2, 22, tzinfo=UTC)
        pl.DataFrame(
            {"security_id": ["A@2004-01-02"] * (n + 1), "cik": ["1"] * (n + 1),
             "accn": [*accns, "z"], "form": ["424B5"] * n + ["8-K"],
             "event_type": ["offering"] * n + [other], "note_program": [False] * (n + 1),
             "filed": [t.date()] * (n + 1), "accepted": [t] * (n + 1)},
        ).write_parquet(tmp_path / "clean" / "sec" / "events.parquet")  # fmt: skip

    return write


def test_the_offering_list_follows_the_events_table(offerings):
    offerings(["a"])
    assert R.offering_targets()["accn"].to_list() == ["a"]
    offerings(["a", "b"])
    assert sorted(R.offering_targets()["accn"]) == ["a", "b"]
    # a list without the note of its source (made before the note existed) is made again
    R.offering_targets().head(1).write_parquet(R.OUT / "targets_offer.parquet")
    (R.OUT / "targets_offer.source").unlink()
    assert sorted(R.offering_targets()["accn"]) == ["a", "b"]


def test_the_offering_list_says_when_it_cannot_be_checked(offerings):
    offerings(["a"])
    R.offering_targets()
    R._events_path().unlink()
    with pytest.raises(FileNotFoundError, match="cannot be checked"):
        R.offering_targets()


def test_the_offering_stamp_follows_the_prospectuses_and_their_texts(offerings):
    offerings(["a"])
    first = R.offering_stamp()
    offerings(["a"], other="8k_7.01")  # a new table, the same prospectuses
    assert R.offering_stamp() == first
    offerings(["a", "b"])
    second = R.offering_stamp()
    assert second != first
    R.RAW.mkdir(parents=True, exist_ok=True)
    R.manifest_path("offer").write_text(json.dumps({"accn": "b", "status": "ok"}) + "\n")
    assert R.offering_stamp() not in (first, second)


def test_f9_and_ev2_caches_take_a_new_name_with_new_data(offerings, monkeypatch, tmp_path):
    from veyra.research import sources
    from veyra.research.alphas.dx import _cache as K
    from veyra.research.alphas.dx import fl_events

    offerings(["a"])
    monkeypatch.setattr(K, "stamp", lambda *_: "code")
    f9 = fl_events.f9_cache()
    offerings(["a", "b"])
    assert fl_events.f9_cache() != f9

    typed = "research/r2_edgar/typed_events.parquet"
    assert typed in sources.research_inputs()  # hashed into every dx group's key, EV2's too
    before = sources._files.__wrapped__((typed,), tmp_path)
    (tmp_path / typed).write_bytes(b"new")
    assert sources._files.__wrapped__((typed,), tmp_path) != before
