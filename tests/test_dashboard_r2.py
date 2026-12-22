"""The round-2 dashboard builder on a tiny synthetic registry (``veyra.dashboard.r2``)."""

import json
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest

from veyra.dashboard import r2

PANEL = "panel_test"
HL = (0, 2, 5)


def _days(start: date, n: int) -> list[date]:
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def _runs(rows: list[tuple]) -> pl.DataFrame:
    """rows: (alpha, idea, window, created, g0 styled, g0 plain)."""
    recs = []
    for alpha, idea, window, created, gs, gp in rows:
        for role, g, neutral in (("headline", gs, "industry+style"), ("other", gp, "industry")):
            for k, hl in enumerate(HL):
                recs.append({
                    "created": created, "git": "x", "alpha": alpha, "family": idea[:2],
                    "idea": idea, "window": window, "config": "c", "neutral": neutral,
                    "neutral_role": role, "halflife": float(hl), "headline": False,
                    # best gross at h2, best net at h5
                    "sharpe_net": g - 0.3 + 0.1 * k, "sharpe_gross": g + (0.2 if hl == 2 else 0),
                    "turnover": 0.1 / (k + 1), "ic_mean": 0.01, "ic_t_nw": 2.0, "panel": PANEL,
                })  # fmt: skip
    return pl.DataFrame(recs)


def _pnl(path, days, x: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cols = {"date": days}
    for hl in HL:
        cols[f"net_h{hl}"] = x - 1e-4
        cols[f"gross_h{hl}"] = x
    cols |= {"net_best": x, "gross_best": x, "styled_net_best": x, "styled_gross_best": x,
             "plain_net_best": x, "plain_gross_best": x}  # fmt: skip
    pl.DataFrame(cols).write_parquet(path)


@pytest.fixture
def world(tmp_path):
    reports = tmp_path / "reports"
    (reports / "cluster_a").mkdir(parents=True)
    # the first "main" mention names another thesis's main; ours is the bold line
    (reports / "cluster_a" / "AA1.md").write_text(
        "# AA1 · `thing`: a thing that works\n\nLike BB2's main `r2_bb2_other`, ...\n\n"
        "- **Main (chosen on `ex`): `r2_aa1_thing__v2`.**\n", encoding="utf-8")  # fmt: skip
    (reports / "cluster_a" / "BB2.md").write_text(
        "# BB2 · `other`: another\n\nNo main named here.\n", encoding="utf-8"
    )
    runs = _runs([
        ("r2_aa1_thing", "AA1", "ex", "2026-12-18T01:00:00+00:00", 0.5, 0.4),
        ("r2_aa1_thing__v2", "AA1", "ex", "2026-12-18T01:00:00+00:00", 0.3, 0.2),
        ("r2_aa1_thing__v2", "AA1", "cf", "2026-12-18T02:00:00+00:00", 0.6, 0.1),
        ("r2_aa1_thing__v3", "AA1", "ex", "2026-12-18T01:00:00+00:00", 0.2, 0.2),
        ("r2_aa1_thing__v3", "AA1", "cf", "2026-12-18T02:00:00+00:00", -0.2, 0.1),
        ("r2_aa1_ctrl_rev", "AA1", "ex", "2026-12-18T01:00:00+00:00", 0.9, 0.9),
        ("r2_aa1_ctrl_rev", "AA1", "cf", "2026-12-18T02:00:00+00:00", 0.9, 0.9),
        ("r2_bb2_other", "BB2", "ex", "2026-12-18T01:00:00+00:00", 0.1, 0.1),
        ("r2_bb2_other__x", "BB2", "ex", "2026-12-18T01:00:00+00:00", 0.7, 0.1),
        ("r2_bb2_other__x", "BB2", "cf", "2026-12-18T02:00:00+00:00", 0.2, 0.1),
        # an older run of the same alpha: replaced by the later one above
        ("r2_bb2_other__x", "BB2", "ex", "2026-12-17T01:00:00+00:00", -5.0, -5.0),
    ])  # fmt: skip
    # a run on another panel is left out
    runs = pl.concat([runs, _runs([("r2_cc3_gone", "CC3", "ex", "2026-12-18T01:00:00+00:00",
                                    1.0, 1.0)]).with_columns(pl.lit("old").alias("panel"))])  # fmt: skip
    runs_path = tmp_path / "runs.parquet"
    runs.write_parquet(runs_path)

    rng = np.random.default_rng(0)
    ex_days, cf_days = _days(date(2012, 1, 3), 400), _days(date(2022, 1, 3), 60)
    base = rng.normal(0, 0.01, len(ex_days))
    pnl = tmp_path / "pnl"
    series = {
        "r2_aa1_thing__v2": base,
        "r2_aa1_thing__v3": -base,  # perfectly anti-correlated with the main
        "r2_bb2_other__x": rng.normal(0, 0.01, len(ex_days)),
        "r2_aa1_ctrl_rev": base,
    }
    for name, x in series.items():
        _pnl(pnl / "ex" / f"{name}.parquet", ex_days, x)
        _pnl(pnl / "cf" / f"{name}.parquet", cf_days, rng.normal(0, 0.01, len(cf_days)))
    registry = {
        n: {"idea": n.split("_")[1].upper(), "family": "AA", "description": "d", "horizon": "w"}
        for n in ["r2_aa1_thing", "r2_aa1_thing__v2", "r2_aa1_thing__v3", "r2_aa1_ctrl_rev",
                  "r2_bb2_other", "r2_bb2_other__x"]
    }  # fmt: skip
    return dict(runs_path=runs_path, pnl_dir=pnl, reports_dir=reports, registry=registry,
                panel=PANEL, out=tmp_path / "out" / "r2.json",
                corrset_out=tmp_path / "out" / "corrset.npz")  # fmt: skip


def test_parse_main_prefers_the_thesis_own_alpha():
    own = {"r2_aa1_x", "r2_aa1_x__b"}

    def belongs(a):
        return a in own

    belongs.base = "r2_aa1_x"
    text = "the main of BB2, `r2_bb2_y`, and later the main `r2_aa1_x__b`"
    assert r2.parse_main(text, belongs) == "r2_aa1_x__b"
    assert r2.parse_main("| `__b` (main) | 0.3 |", belongs) == "r2_aa1_x__b"
    assert r2.parse_main("| (main) | catalogue |", belongs) == "r2_aa1_x"
    assert r2.parse_main("no main expression yet; main `r2_aa1_x__b`", belongs) is None
    assert r2.parse_main("nothing here", belongs) is None


def test_build_roles_metrics_and_correlations(world):
    snap = r2.build(**world)
    th = {t["id"]: t for t in snap["theses"]}
    assert set(th) == {"AA1", "BB2"}  # CC3 ran on another panel only
    assert th["AA1"]["main"] == "r2_aa1_thing__v2" and not th["AA1"]["inferred"]
    assert th["AA1"]["title"] == "a thing that works"
    # BB2's report names no main: the best styled ex h0 among those with a cf run
    assert th["BB2"]["main"] == "r2_bb2_other__x" and th["BB2"]["inferred"]

    cols = snap["alphas"]["cols"]
    rows = {r[0]: dict(zip(cols, r, strict=True)) for r in snap["alphas"]["rows"]}
    assert rows["r2_aa1_thing__v2"]["role"] == "main"
    assert rows["r2_aa1_thing__v3"]["role"] == "runner-up"
    assert rows["r2_aa1_ctrl_rev"]["role"] == "control"
    assert rows["r2_aa1_thing"]["role"] == "other"
    m = rows["r2_aa1_thing__v2"]
    assert m["g0s"] == 0.3 and m["g0p"] == 0.2 and m["cf_g0s"] == 0.6 and m["cf_g0p"] == 0.1
    assert m["gb"] == 0.5 and m["gbh"] == 2 and m["nbh"] == 5 and m["to"] == 0.1
    assert rows["r2_bb2_other__x"]["g0s"] == 0.7  # the later run wins

    c = snap["corr"]
    assert sorted(c["names"]) == ["r2_aa1_thing__v2", "r2_aa1_thing__v3", "r2_bb2_other__x"]
    n = len(c["names"])
    C = np.array(c["values"], dtype=float).reshape(n, n)
    i, j = c["names"].index("r2_aa1_thing__v2"), c["names"].index("r2_aa1_thing__v3")
    assert C[i, j] == -100 and C[i, i] == 100
    assert sorted(c["order_all"]) == list(range(n)) and len(c["order_mains"]) == 2
    assert set(snap["spark"]) == {"r2_aa1_thing__v2", "r2_bb2_other__x"}
    assert json.loads(world["out"].read_text())["theses"]


def test_corr_needs_enough_shared_active_days():
    rng = np.random.default_rng(1)
    a = rng.normal(size=600)
    b = a + rng.normal(scale=0.5, size=600)
    sparse = np.zeros(600)
    sparse[:100] = rng.normal(size=100)  # only 100 active days
    X = np.column_stack([a, b, sparse])
    X[5, 0] = np.nan  # pairwise-complete: one missing day does not void the column
    C = r2.corr_matrix(X)
    ok = np.isfinite(X[:, 0]) & np.isfinite(X[:, 1])
    assert C[0, 1] == pytest.approx(np.corrcoef(X[ok, 0], X[ok, 1])[0, 1])
    assert np.isnan(C[0, 2]) and np.isnan(C[2, 2])
    assert r2.corr_with(X[:, 0], X)[1] == pytest.approx(C[0, 1])
    order = r2.cluster_order(np.array([[1, 0.1, 0.9], [0.1, 1, 0.0], [0.9, 0.0, 1]]))
    assert abs(order.index(0) - order.index(2)) == 1  # the correlated pair sits together


def test_holdout_dates_are_refused(world, tmp_path):
    r2.check_dates([date(2023, 12, 29)], "ok")
    with pytest.raises(AssertionError, match="holdout"):
        r2.check_dates([date(2024, 1, 2)], "bad")
    days = _days(date(2023, 12, 1), 30)  # runs into January 2024
    _pnl(world["pnl_dir"] / "ex" / "r2_aa1_thing__v2.parquet", days, np.ones(len(days)) * 1e-3)
    with pytest.raises(AssertionError, match="holdout"):
        r2.build(**world)


@pytest.mark.parametrize("nbh", [0, 5])
def test_pnl_payload_has_every_series_whatever_the_best_half_life(tmp_path, monkeypatch, nbh):
    """With a best net half-life of 0, "Net h0" and "Net, best-net h" are the same column:
    both are there."""
    days = _days(date(2012, 1, 3), 40)
    x = np.linspace(-1e-3, 2e-3, len(days))
    _pnl(tmp_path / "ex" / "r2_a.parquet", days, x)
    monkeypatch.setattr(r2, "_index", lambda: {"alphas": {"r2_a": {"nbh": nbh}}})
    monkeypatch.setattr(r2, "_descriptions", dict)
    monkeypatch.setattr(r2, "related", lambda *a: {})
    w = r2.pnl_payload("r2_a", tmp_path)["windows"]["ex"]
    assert set(w["series"]) == {"gross_h0", "net_h0", "net_best_ex", "plain_gross"}
    assert w["series"]["gross_h0"][-1] == pytest.approx(x.sum(), abs=1e-5)
    assert w["series"]["net_h0"][-1] == pytest.approx((x - 1e-4).sum(), abs=1e-5)
    assert w["series"]["net_h0"] == w["series"]["net_best_ex"] and w["sharpe"]["net_h0"]
