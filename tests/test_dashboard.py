from datetime import date, timedelta

import polars as pl

from veyra.dashboard import build, catalog


def test_catalog_is_well_formed():
    keys = [d.key for d in catalog.DATASETS]
    assert len(keys) == len(set(keys))
    for d in catalog.DATASETS:
        assert d.group in catalog.GROUPS
        assert d.paths and d.date and d.description.endswith(".")


def _ds(**kw) -> catalog.Dataset:
    base = dict(key="t", name="T", group="Market data", description="d.", source="s",
                known="k", paths=("x",), date="date")  # fmt: skip
    return catalog.Dataset(**{**base, **kw})


def test_measure_counts_ids_and_drops_future_rows(tmp_path):
    f = tmp_path / "a.parquet"
    pl.DataFrame({
        "date": [date(2010, 1, 4), date(2010, 1, 5), date(2011, 3, 1), date(3031, 4, 30)],
        "security_id": ["A", "B", "A", "C"],
        "member": [True, True, False, True],
    }).write_parquet(f)  # fmt: skip
    cov = build.measure(_ds(), [f])
    assert cov["first"] == "2010-01-04" and cov["last"] == "2011-03-01"  # 3031 is a typo
    assert cov["rows"] == 3 and cov["ids"] == 2
    assert [r["year"] for r in cov["by_year"]] == [2010, 2011]
    member = build.measure(_ds(where="member"), [f])
    assert member["rows"] == 2 and member["last"] == "2010-01-05"


def test_main_coverage_skips_a_thin_early_tail(tmp_path):
    f = tmp_path / "b.parquet"
    days = [date(2013, 1, 1) + timedelta(days=i) for i in range(400)]
    pl.DataFrame({"date": [date(2004, 3, 31), *days], "security_id": "A"}).write_parquet(f)
    cov = build.measure(_ds(), [f])
    assert cov["first"] == "2004-03-31"
    assert cov["first_main"] == "2013-01-01"


def test_sharpe_and_drawdown():
    assert build._sharpe(build.np.array([0.0, 0.0]), 252) is None
    assert abs(build._drawdown(build.np.cumsum([0.01, -0.03, 0.01, 0.05])) + 0.03) < 1e-12


def test_windows_follow_the_research_protocol():
    from veyra import config

    w = build.windows()
    assert set(w) == {"in_sample", "holdout"}
    assert w["in_sample"][1] == config.SEALED_END.isoformat()
    assert w["holdout"] == [config.HOLDOUT_START.isoformat(), None]


def test_a_failed_measurement_is_not_kept(tmp_path, monkeypatch):
    f = tmp_path / "a.parquet"
    pl.DataFrame({"date": [date(2020, 1, 2)], "security_id": ["A"]}).write_parquet(f)
    monkeypatch.setattr(catalog, "DATASETS", [_ds()])
    monkeypatch.setattr(build, "_files", lambda ds: [f])
    monkeypatch.setattr(build, "OUT_DIR", tmp_path)
    monkeypatch.setattr(build, "COVERAGE_CACHE", tmp_path / "coverage_cache.json")
    real, calls = build.measure, []

    def flaky(ds, files):
        calls.append(1)
        if len(calls) == 1:
            raise OSError("in use")
        return real(ds, files)

    monkeypatch.setattr(build, "measure", flaky)
    assert "error" in build.data_snapshot()[0]["coverage"]
    assert build.data_snapshot()[0]["coverage"]["rows"] == 1  # measured again, not remembered
    assert build.data_snapshot()[0]["coverage"]["rows"] == 1 and len(calls) == 2  # now cached
    assert [x.name for x in tmp_path.glob("coverage*")] == ["coverage_cache.json"]
