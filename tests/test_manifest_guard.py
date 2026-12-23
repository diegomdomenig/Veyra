"""The downloaders keep finished sessions (trades) and months (minute flat files) whose scope
hash changed, unless asked to fetch them again: after an identity re-cut or a rebuilt universe
the hash changes for nearly every past session, and re-fetching would download terabytes.
Synthetic manifests in tmp_path only; no network."""

from __future__ import annotations

from datetime import UTC, date, datetime
from typing import Any

import polars as pl
import pytest

from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import flat as FL
from veyra.intraday import trades as T
from veyra.intraday import trades_features as TF

DAYS = [date(2019, 3, 4), date(2019, 3, 5)]


# --------------------------------------------------------------------------- trades


def _plan(sid: str = "A@1") -> T.Plan:
    w = pl.DataFrame(
        {
            "security_id": [sid],
            "ticker": ["AAA"],
            "start": [date(2004, 1, 1)],
            "end": [date(2030, 1, 1)],
        }
    )
    return T.Plan(w, DAYS, {}, {})


def _rec(d: date, spec: str, status: str = "ok") -> dict[str, Any]:
    return {
        "session_date": d, "spec": spec, "status": status, "n_rows": 10, "n_scope": 5,
        "n_securities": 1, "n_unknown_cond": 0, "unknown_codes": "", "gz_bytes": 100,
        "seconds": 1.0, "error": None, "fetched_at": datetime(2026, 12, 1, tzinfo=UTC),
    }  # fmt: skip


def _write_trades_manifest(root, recs: list[dict[str, Any]]) -> None:
    T._write_manifest({r["session_date"]: r for r in recs}, root)


def _feature_row(d: date, sid: str) -> pl.DataFrame:
    row: dict[str, Any] = dict.fromkeys(TF.FEATURE_SCHEMA)
    row.update(session_date=d, security_id=sid)
    return pl.DataFrame([row], schema=TF.FEATURE_SCHEMA)


@pytest.fixture
def fake_day(monkeypatch):
    calls: list[date] = []

    def fake(s3, d, allowed, rules, primary=None, product=None):
        calls.append(d)
        return T.DayResult(d, _feature_row(d, allowed["security_id"][0]), n_rows=10, n_scope=5)

    monkeypatch.setattr(T, "process_day", fake)
    return calls


def test_is_done_rules():
    new = "v1:bbbb"
    assert T.is_done(_rec(DAYS[0], new), new)
    assert T.is_done(_rec(DAYS[0], "v1:aaaa"), new)  # scope changed: kept
    assert not T.is_done(_rec(DAYS[0], "v1:aaaa"), new, refetch_changed_scope=True)
    assert not T.is_done(_rec(DAYS[0], "v0:aaaa"), new)  # new feature version: redone
    assert not T.is_done(_rec(DAYS[0], "v1:aaaa", "error"), new)
    assert T.is_done(_rec(DAYS[0], "v1:aaaa", "missing"), new)
    assert not T.is_done(None, new)


def test_trades_keeps_sessions_whose_scope_changed(tmp_path, fake_day):
    # finished under an old plan (other security ids): same tickers, another hash
    old = _plan("A@0")
    plan = _plan("A@1")
    assert old.spec(DAYS[0]) != plan.spec(DAYS[0])
    _write_trades_manifest(tmp_path, [_rec(d, old.spec(d)) for d in DAYS])
    before = T.read_manifest(tmp_path)
    s = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert fake_day == []
    assert s["scope_changed_kept"] == 2 and s["remaining"] == 0
    assert T.read_manifest(tmp_path).equals(before)  # manifest untouched


def test_trades_refetch_flag(tmp_path, fake_day):
    old, plan = _plan("A@0"), _plan("A@1")
    _write_trades_manifest(tmp_path, [_rec(d, old.spec(d)) for d in DAYS])
    s = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object(), refetch_changed_scope=True)
    assert fake_day == DAYS and s["days"] == 2 and s["scope_changed_kept"] == 0
    man = T.read_manifest(tmp_path)
    assert man["spec"].to_list() == [plan.spec(d) for d in DAYS]


def test_trades_new_feature_version_is_redone(tmp_path, fake_day):
    plan = _plan()
    _write_trades_manifest(tmp_path, [_rec(d, "v0:" + plan.spec(d).split(":")[1]) for d in DAYS])
    s = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert fake_day == DAYS and s["scope_changed_kept"] == 0


def test_trades_month_completes_with_kept_session(tmp_path, fake_day):
    # session 1 finished under the old scope (its row is in the month part), session 2 failed:
    # the retry fetches only session 2 and the month part is rebuilt with both
    old, plan = _plan("A@0"), _plan("A@1")
    _write_trades_manifest(
        tmp_path, [_rec(DAYS[0], old.spec(DAYS[0])), _rec(DAYS[1], old.spec(DAYS[1]), "error")]
    )
    write_parquet_atomic(_feature_row(DAYS[0], "A@0"), T.month_path(2019, 3, tmp_path))
    s = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert fake_day == [DAYS[1]] and s["months"] == 1 and s["scope_changed_kept"] == 1
    part = pl.read_parquet(T.month_path(2019, 3, tmp_path)).sort("session_date")
    assert part["security_id"].to_list() == ["A@0", "A@1"]
    man = T.read_manifest(tmp_path)
    assert man["spec"].to_list() == [old.spec(DAYS[0]), plan.spec(DAYS[1])]


def test_trades_cli_flag(monkeypatch):
    got: dict[str, Any] = {}
    monkeypatch.setattr(T, "run", lambda years, **kw: got.update(kw) or {})
    T.main(["run", "--years", "2019"])
    assert got["refetch_changed_scope"] is False
    T.main(["run", "--years", "2019", "--refetch-changed-scope"])
    assert got["refetch_changed_scope"] is True


# --------------------------------------------------------------------------- minute flat files


def _windows(sid: str) -> pl.DataFrame:
    return pl.DataFrame(
        {
            "security_id": [sid],
            "ticker": ["AAA"],
            "start": [date(2004, 1, 1)],
            "end": [date(2030, 1, 1)],
        }
    )


def _flat_rec(spec: str, n_bars: int = 10) -> dict[str, Any]:
    return {
        "year": 2019, "month": 3, "spec": spec, "n_sessions": 2, "missing_days": "",
        "n_bars": n_bars, "n_regular": n_bars, "n_securities": 1, "gz_bytes": 100,
        "bytes": 100, "seconds": 1.0, "fetched_at": datetime(2026, 12, 1, tzinfo=UTC),
    }  # fmt: skip


class _NoS3:
    def __init__(self):
        self.keys: list[str] = []

    def get_object(self, Bucket, Key):  # noqa: N803
        from botocore.exceptions import ClientError

        self.keys.append(Key)
        raise ClientError({"Error": {"Code": "NoSuchKey"}}, "GetObject")


def test_flat_is_done_rules():
    new = "21:bbbb"
    assert FL.is_done(_flat_rec(new), new, on_disk=True)
    assert FL.is_done(_flat_rec("21:aaaa"), new, on_disk=True)
    assert not FL.is_done(_flat_rec("21:aaaa"), new, on_disk=True, refetch_changed_scope=True)
    assert not FL.is_done(_flat_rec("15:aaaa"), new, on_disk=True)  # month was partial
    assert not FL.is_done(_flat_rec(new), new, on_disk=False)  # file lost
    assert FL.is_done(_flat_rec("21:aaaa", n_bars=0), new, on_disk=False)


def test_flat_keeps_months_whose_windows_changed(tmp_path):
    pytest.importorskip("botocore")
    old_spec = FL.month_spec(2019, 3, DAYS, _windows("A@0"))
    new_plan = (_windows("A@1"), DAYS, DAYS[-1])
    assert old_spec != FL.month_spec(2019, 3, DAYS, new_plan[0])
    FL._write_manifest({(2019, 3): _flat_rec(old_spec)}, tmp_path)
    write_parquet_atomic(pl.DataFrame({"x": [1]}), FL.month_path(2019, 3, tmp_path))
    s3 = _NoS3()
    s = FL.download([2019], workers=1, root=tmp_path, s3=s3, plan=new_plan)
    assert s3.keys == [] and s["months"] == 0 and s["scope_changed_kept"] == 1
    assert FL.read_manifest(tmp_path)["spec"].to_list() == [old_spec]
    # with the flag the month is fetched again (here: every day missing)
    s = FL.download(
        [2019], workers=1, root=tmp_path, s3=s3, plan=new_plan, refetch_changed_scope=True
    )
    assert len(s3.keys) == 2 and s["months"] == 1 and s["scope_changed_kept"] == 0
    assert FL.read_manifest(tmp_path)["spec"].to_list() == [new_plan_spec(new_plan)]


def new_plan_spec(plan: tuple[pl.DataFrame, list[date], date]) -> str:
    return FL.month_spec(2019, 3, plan[1], plan[0])


def test_flat_refetches_month_with_new_sessions(tmp_path):
    pytest.importorskip("botocore")
    # fetched when the month had one session; now it has two
    old_spec = FL.month_spec(2019, 3, DAYS[:1], _windows("A@1"))
    FL._write_manifest({(2019, 3): _flat_rec(old_spec)}, tmp_path)
    write_parquet_atomic(pl.DataFrame({"x": [1]}), FL.month_path(2019, 3, tmp_path))
    s3 = _NoS3()
    s = FL.download([2019], workers=1, root=tmp_path, s3=s3, plan=(_windows("A@1"), DAYS, DAYS[-1]))
    assert len(s3.keys) == 2 and s["months"] == 1 and s["scope_changed_kept"] == 0


def test_flat_cli_flag(monkeypatch):
    got: dict[str, Any] = {}
    monkeypatch.setattr(FL, "download", lambda years, **kw: got.update(kw) or {})
    FL.main(["download", "--years", "2019"])
    assert got["refetch_changed_scope"] is False
    FL.main(["download", "--years", "2019", "--refetch-changed-scope"])
    assert got["refetch_changed_scope"] is True


# --------------------------------------------------------------------------- files not there yet


def test_a_file_that_may_still_come_is_asked_for_again(tmp_path, fake_day, monkeypatch):
    """Massive posts a session's file the next morning: a run before that must not close the day."""
    plan, spec = _plan(), _plan().spec(DAYS[1])
    soon = datetime(2019, 3, 11, tzinfo=UTC)  # six days after the session
    late = {**_rec(DAYS[1], spec, "missing"), "fetched_at": datetime(2019, 3, 12, tzinfo=UTC)}
    early = {**late, "fetched_at": soon}
    assert T.is_done(late, spec) and not T.is_done(early, spec)
    # the day that is there makes the month's part all the same; the other is added when it comes
    fake = T.process_day
    monkeypatch.setattr(T, "process_day", lambda s3, d, *a, **k:
                        fake(s3, d, *a, **k) if d == DAYS[0] else T.DayResult(d, None))  # fmt: skip
    T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    part = T.month_path(2019, 3, tmp_path)
    assert pl.read_parquet(part)["session_date"].to_list() == DAYS[:1]
    man = T.read_manifest(tmp_path)
    assert man["status"].to_list() == ["ok", "missing"]
    T._write_manifest({DAYS[0]: man.row(0, named=True), DAYS[1]: early}, tmp_path)
    monkeypatch.setattr(T, "process_day", fake)
    s = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert s["days"] == 1 and fake_day == DAYS
    assert pl.read_parquet(part)["session_date"].to_list() == DAYS


def test_flat_month_with_a_file_that_may_still_come_is_not_finished():
    rec = {**_flat_rec("2:aaaa"), "missing_days": "2019-03-04,2019-03-05"}
    early = {**rec, "fetched_at": datetime(2019, 3, 11, tzinfo=UTC)}  # a week after the first only
    assert FL.is_done(rec, "2:aaaa", on_disk=True)
    assert not FL.is_done(early, "2:aaaa", on_disk=True)


def test_a_month_a_dead_run_did_not_put_together_is_finished(tmp_path, fake_day, monkeypatch):
    plan = _plan()

    def full(*a, **k):
        raise OSError(28, "No space left on device")

    with monkeypatch.context() as m:
        m.setattr(T, "_finish_month", full)
        with pytest.raises(OSError, match="No space"):
            T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert T.read_manifest(tmp_path)["status"].to_list() == ["ok", "ok"]
    s = T.run([2019], workers=1, root=tmp_path, plan=plan, s3=object())
    assert fake_day == DAYS and s["months"] == 1 and s["remaining"] == 0  # nothing fetched again
    assert pl.read_parquet(T.month_path(2019, 3, tmp_path))["session_date"].to_list() == DAYS
    assert not list((tmp_path / "_days").iterdir())


# --------------------------------------------------------------------------- default years


def test_default_runs_reach_the_year_of_the_last_session(tmp_path, fake_day):
    pytest.importorskip("botocore")
    days = [date(2026, 12, 31), date(2027, 1, 4)]
    w = _windows("A@1")
    T.run(workers=1, root=tmp_path / "t", plan=T.Plan(w, days, {}, {}), s3=object())
    assert fake_day == days
    s3 = _NoS3()
    FL.download(workers=1, root=tmp_path / "f", s3=s3, plan=(w, days, days[-1]))
    assert [k[-17:-7] for k in s3.keys] == ["2026-12-31", "2027-01-04"]


def test_cli_without_years_takes_the_default(monkeypatch):
    got: list[Any] = []
    monkeypatch.setattr(T, "run", lambda years, **kw: got.append(years))
    monkeypatch.setattr(FL, "download", lambda years, **kw: got.append(years))
    T.main(["run"])
    FL.main(["download"])
    assert got == [None, None]
