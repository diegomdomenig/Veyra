"""Two-way evaluation (decision 5): every alpha can be evaluated style-neutral and
industry-only; style theses are judged on industry-only, the rest style-neutral. Synthetic
data only."""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl
import pytest

from veyra.dashboard import build as dash_build
from veyra.research import evaluate, library, ops, risk
from veyra.research.alphas import REGISTRY, Alpha, Ctx, alpha
from veyra.research.panel import Panel

T, N = 460, 200


@pytest.fixture
def windows(monkeypatch):
    monkeypatch.setitem(evaluate.WINDOWS, "is", (date(2011, 8, 1), date(2012, 5, 31)))


def _panel(ret: np.ndarray, dv: np.ndarray) -> Panel:
    dates = np.arange(
        np.datetime64("2011-03-01"), np.datetime64("2011-03-01") + np.timedelta64(T, "D")
    ).astype("datetime64[D]")
    member = np.ones((T, N), bool)
    logp = np.cumsum(np.log1p(ret), 0)
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=ret, logp=logp,
        dv=dv, suspect=np.zeros((T, N), bool), member=member, primary=member.copy(),
        sic2=np.tile((np.arange(N) % 6 + 20).astype(np.int16), (T, 1)), cik=[None] * N,
        formation=np.zeros(T, bool), close=(50 * np.exp(logp)).astype(np.float32),
        split=np.ones((T, N), np.float32), div=np.zeros((T, N), np.float32),
    )  # fmt: skip


def _ctx(p: Panel) -> Ctx:
    return Ctx(p, fund={"mcap": p.dv * 100.0})


@pytest.fixture(scope="module")
def low_vol_panel() -> Panel:
    """Names with fixed volatilities from 1% to 4% a day; the quiet ones earn a premium
    (12 bps a day per z-score of log volatility): a pure low-volatility effect."""
    rng = np.random.default_rng(11)
    sigma = np.exp(rng.uniform(np.log(0.01), np.log(0.04), N))
    dv = np.exp(rng.normal(18, 1, (1, N)) + rng.normal(0, 0.1, (T, N)))
    noise = rng.normal(0, 1, (T, N)) * sigma
    p0 = _panel(noise, dv)
    z = ops.delay(risk.exposure(_ctx(p0), "vol"), 1)
    return _panel(noise - 0.0012 * np.nan_to_num(z), dv)


@pytest.fixture(scope="module")
def planted_panel() -> tuple[Panel, np.ndarray]:
    """A signal unrelated to any style that predicts the next session's return."""
    rng = np.random.default_rng(12)
    sig = rng.normal(0, 1, (T, N))
    ret = rng.normal(0, 0.02, (T, N))
    ret[1:] += 0.003 * sig[:-1]
    dv = np.exp(rng.normal(18, 1, (1, N)) + rng.normal(0, 0.1, (T, N)))
    return _panel(ret, dv), sig


def _low_vol(style_thesis: bool = False, name: str = "t_lowvol") -> Alpha:
    return Alpha(name, "T", "-", "low volatility", lambda p_, c_: -c_.vol63,
                 style_thesis=style_thesis)  # fmt: skip


def test_neutral_pairs_and_defaults():
    def a(neutral="industry+style", style_thesis=False, name="t"):
        return Alpha(name, "T", "-", "t", lambda p_, c_: None, neutral,
                     style_thesis=style_thesis)  # fmt: skip

    assert evaluate.neutral_pair(a()) == ("industry+style", "industry")
    assert evaluate.neutral_pair(a("market+style")) == ("market+style", "market")
    assert evaluate.neutral_pair(a("industry+style:barra")) == ("industry+style:barra", "industry")
    assert evaluate.neutral_pair(a("industry")) == ("industry", "industry+style")
    assert evaluate.neutral_pair(a(style_thesis=True)) == ("industry", "industry+style")
    assert evaluate.neutral_pair(a("industry", True)) == ("industry", "industry+style")
    assert evaluate.neutral_pair(a("market", True)) == ("market", "market+style")
    assert evaluate.version("industry+style:beta") == "styled"
    assert evaluate.version("market") == "plain"
    # two-way by default for new-round alphas and style theses, not for the old library
    # nor for library variants, which force one neutralisation
    assert evaluate.two_way_default(a(name="r2_xs1_rev_quiet_union__w5"))
    assert evaluate.two_way_default(a(name="old", style_thesis=True))
    assert not evaluate.two_way_default(a(name="mom_12_1"))
    assert not evaluate.two_way_default(a(name="r2_xs1_rev_quiet_union.plain"))
    # a variant forces its neutralisation, so it is the headline even for a style thesis
    v = library.variant(a(style_thesis=True), "barra")
    assert not v.style_thesis and evaluate.neutral_pair(v)[0] == "industry+style:barra"


def test_registration_puts_the_headline_in_neutral():
    try:
        alpha("t_reg_thesis", "T", "-", "t", style_thesis=True)(lambda p_, c_: None)
        alpha("t_reg_plain", "T", "-", "t")(lambda p_, c_: None)
        alpha("t_reg_mkt", "T", "-", "t", neutral="market+style", style_thesis=True)(
            lambda p_, c_: None
        )
        assert REGISTRY["t_reg_thesis"].neutral == "industry"
        assert REGISTRY["t_reg_thesis"].style_thesis
        assert REGISTRY["t_reg_plain"].neutral == "industry+style"
        assert not REGISTRY["t_reg_plain"].style_thesis
        assert REGISTRY["t_reg_mkt"].neutral == "market"
    finally:
        for n in ("t_reg_thesis", "t_reg_plain", "t_reg_mkt"):
            REGISTRY.pop(n, None)


def test_low_vol_signal_vanishes_style_neutral_but_not_industry_only(windows, low_vol_panel):
    p = low_vol_panel
    ev = evaluate.evaluate(_low_vol(), p, _ctx(p), "is", halflives=(0,), two_way=True)
    styled, plain = ev.summary, ev.other.summary
    assert ev.alpha.neutral == "industry+style" and ev.other.alpha.neutral == "industry"
    assert plain["sharpe_gross"] > 4 and plain["ic_t_nw"] > 3
    assert abs(styled["sharpe_gross"]) < 1.0
    assert abs(styled["ic_mean"]) < 0.25 * plain["ic_mean"]
    split = evaluate.two_way_columns(ev)
    assert split["headline_version"] == "styled" and not split["style_thesis"]
    assert split["plain_sharpe_gross"] == pytest.approx(plain["sharpe_gross"])
    assert split["styled_sharpe_gross"] == pytest.approx(styled["sharpe_gross"])


def test_style_thesis_headline_is_industry_only(windows, low_vol_panel):
    p = low_vol_panel
    # built by hand with the styled default neutral: evaluate still judges it plain, and a
    # style thesis is two-way without being asked
    ev = evaluate.evaluate(_low_vol(style_thesis=True), p, _ctx(p), "is", halflives=(0,))
    assert ev.alpha.neutral == "industry" and ev.other is not None
    assert ev.other.alpha.neutral == "industry+style" and not ev.other.alpha.style_thesis
    assert ev.summary["sharpe_gross"] > 4  # the headline keeps the premium
    assert abs(ev.other.summary["sharpe_gross"]) < 1.0
    cols = evaluate.two_way_columns(ev)
    assert cols["headline_version"] == "plain" and cols["style_thesis"]
    assert cols["neutral_plain"] == "industry" and cols["neutral_styled"] == "industry+style"


def test_non_style_signal_is_the_same_both_ways(windows, planted_panel):
    p, sig = planted_panel
    a = Alpha("r2_t_planted", "T", "-", "planted", lambda p_, c_: sig)
    ev = evaluate.evaluate(a, p, _ctx(p), "is", halflives=(0,))  # r2_: two-way by default
    assert ev.other is not None
    s, o = ev.summary, ev.other.summary
    assert s["sharpe_gross"] > 4
    assert o["sharpe_gross"] == pytest.approx(s["sharpe_gross"], rel=0.1)
    assert o["ic_mean"] == pytest.approx(s["ic_mean"], rel=0.1)
    assert s["styled_plain_corr"] > 0.95
    # one-way unless asked, for alphas outside the new round
    old = evaluate.evaluate(Alpha("t_old", "T", "-", "t", lambda p_, c_: sig), p, _ctx(p),
                            "is", halflives=(0,))  # fmt: skip
    assert old.other is None and "styled_plain_corr" not in old.summary


def test_records_carry_both_and_old_records_still_load(
    windows, planted_panel, low_vol_panel, tmp_path, monkeypatch
):
    reg = tmp_path / "registry"
    monkeypatch.setattr(evaluate, "REGISTRY_DIR", reg)
    monkeypatch.setattr(evaluate, "RUNS_PATH", reg / "runs.parquet")
    monkeypatch.setattr(evaluate, "_git_rev", lambda: "test")
    monkeypatch.setattr(library, "ALPHA_REPORTS", tmp_path / "alphas")
    reg.mkdir()
    # records as written before two-way evaluation
    pl.DataFrame([{
        "created": "2026-12-01T00:00:00+00:00", "git": "old", "alpha": "old_alpha",
        "family": "A", "idea": "A1", "window": "is", "config": "abc", "neutral":
        "industry+style", "halflife": 0.0, "headline": True, "sharpe_net": 0.5,
        "sharpe_gross": 0.9, "turnover": 0.3, "ic_mean": 0.01, "ic_t_nw": 2.0,
    }]).write_parquet(evaluate.RUNS_PATH)  # fmt: skip
    pl.DataFrame([{
        "alpha": "old_alpha", "family": "A", "idea": "A1", "neutral": "industry+style",
        "config": "abc", "created": "2026-12-01T00:00:00+00:00", "git": "old",
        "sharpe_net": 0.5, "sharpe_gross": 0.9, "ic_mean": 0.01, "halflife": 0.0,
        "decay": "[]", "by_size": "{}", "by_year": "[]",
    }]).write_parquet(reg / "summary_is.parquet")  # fmt: skip

    p, sig = planted_panel
    two = evaluate.evaluate(Alpha("r2_t_planted", "T", "-", "planted", lambda p_, c_: sig),
                            p, _ctx(p), "is", halflives=(0, 5))  # fmt: skip
    one = evaluate.evaluate(Alpha("t_one", "T", "-", "one", lambda p_, c_: sig), p, _ctx(p),
                            "is", halflives=(0, 5))  # fmt: skip
    q = low_vol_panel
    thesis = evaluate.evaluate(_low_vol(True, "t_thesis"), q, _ctx(q), "is", halflives=(0, 5))
    for ev in (two, one, thesis):
        evaluate._record(ev, (0, 5))
        library.write_tearsheet(ev)

    runs = pl.read_parquet(evaluate.RUNS_PATH)
    assert runs.height == 1 + 4 + 2 + 4
    r2 = runs.filter(pl.col("alpha") == "r2_t_planted")
    assert sorted(r2["neutral_role"].to_list()) == ["headline"] * 2 + ["other"] * 2
    assert r2.filter(pl.col("neutral_role") == "other")["neutral"].unique().to_list() == [
        "industry"
    ]
    assert r2.filter(pl.col("headline")).height == 1  # one headline row per alpha
    assert r2["config"].n_unique() == 2  # the other version is a trial of its own
    assert evaluate.trials("is").height == runs.height

    summ = pl.read_parquet(reg / "summary_is.parquet")
    rows = {r["alpha"]: r for r in summ.iter_rows(named=True)}
    assert set(rows) == {"old_alpha", "r2_t_planted", "t_one", "t_thesis"}
    old = rows["old_alpha"]
    assert old["sharpe_net"] == 0.5 and old["headline_version"] is None
    assert old["plain_sharpe_gross"] is None
    new = rows["r2_t_planted"]
    assert new["headline_version"] == "styled" and new["neutral_plain"] == "industry"
    assert new["sharpe_net"] == pytest.approx(two.summary["sharpe_net"])  # headline columns
    assert new["plain_sharpe_net"] == pytest.approx(two.other.summary["sharpe_net"])
    assert rows["t_one"]["styled_sharpe_net"] == pytest.approx(one.summary["sharpe_net"])
    assert rows["t_one"]["plain_sharpe_net"] is None
    th = rows["t_thesis"]
    assert th["style_thesis"] and th["headline_version"] == "plain"
    assert th["neutral"] == "industry" and th["sharpe_net"] == th["plain_sharpe_net"]

    split = evaluate.style_split(summ)
    assert set(split["alpha"]) == {"r2_t_planted", "t_thesis"}
    share = dict(zip(split["alpha"], split["style_share"], strict=True))
    assert abs(share["r2_t_planted"]) < 0.15  # not style exposure
    assert share["t_thesis"] > 0.7  # mostly style exposure
    assert evaluate.style_split(summ.filter(pl.col("alpha") == "old_alpha")).is_empty()

    pnl = pl.read_parquet(reg / "pnl" / "is" / "r2_t_planted.parquet")
    for c in ("net_best", "styled_net_best", "plain_net_best", "plain_gross_best"):
        assert c in pnl.columns
    np.testing.assert_allclose(pnl["styled_net_best"], pnl["net_best"])
    assert "plain_net_best" not in pl.read_parquet(reg / "pnl" / "is" / "t_one.parquet").columns

    # the dashboard reads both old and new rows
    assert dash_build._two_way(old) is None and dash_build._two_way(rows["t_one"]) is None
    tw = dash_build._two_way(th)
    assert tw["style_thesis"] and tw["other_neutral"] == "industry+style"
    assert tw["other_sharpe_gross"] == pytest.approx(thesis.other.summary["sharpe_gross"])

    sheet = (tmp_path / "alphas" / "is" / "t_thesis.md").read_text(encoding="utf-8")
    assert "## Two neutralisations" in sheet and "style thesis" in sheet
    assert "## Two neutralisations" not in (tmp_path / "alphas" / "is" / "t_one.md").read_text(
        encoding="utf-8"
    )
