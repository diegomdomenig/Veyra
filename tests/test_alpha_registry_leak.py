"""Leak and look-back checks on the registered alphas (synthetic data only).

``test_alpha_library_pit`` covers the 48 top-level alphas; this covers the rest:

- every round-2 alpha (``r2_*``): the same-day (15:30) rule, no future rows and the 4-year
  look-back cap (``veyra.research.leak``), with the ETF series of ``px_stat_arb`` seeded
  (``leak.disk_inputs``). The full set is slow and marked ``slow`` (``pytest -m slow``);
  the default run checks one alpha per family (its base, the name without ``__``);
- a fixed sample of the dx, rx and ix alphas, two or three per builder module, among those
  computed from the panel alone (the others read event tables from disk): no future rows and
  the look-back cap. Not the same-day rule: these earlier rounds decide at the close by
  design (they use the close of t) and are tested at 15:30 by ``exec1530``, which recomputes
  them on a panel whose row t is the 15:30 state.

Names in ``UNTESTABLE`` give no finite score on synthetic data for a check (the check would
test nothing) and are skipped for it; names in ``KNOWN_FAIL`` fail a check for a known reason
and are expected to fail (strict: once fixed, the test says so and the entry must go).

Run the slow set with one BLAS thread (``OPENBLAS_NUM_THREADS=1``): the PCA alphas' many small
SVDs are several times slower with threads.
"""

from __future__ import annotations

import warnings

import numpy as np
import pytest

from veyra.research import leak
from veyra.research.alphas import REGISTRY

T, N = 400, 60  # same-day and future rows
T_MID, N_MID = 700, 80  # for alphas with a long warm-up (PCA on 252 sessions, then 231 more)
T_LONG, N_LONG = 1300, 80  # look-back cap (longer than 1,008 sessions; low-turnover names)
CUTS = [100]  # look-back cut row
CHECKS = ("same_day", "future_rows", "lookback")

R2 = sorted(n for n in REGISTRY if n.startswith("r2_"))
# the default run (about a minute): the first alpha of each r2 family (the name up to "__"),
# a cheaper member for PA3 (its ETF version: 13 s instead of 30 s, the same 21-session refits),
# and not the PCA control of PA1 (15 s; the PCA code is the top-level ``pca_s``)
_FIRST = {n.split("__")[0]: n for n in reversed(R2)}
_FIRST["r2_pa3_voltime_resid_s"] = "r2_pa3_voltime_resid_s__etf_tri"
_FIRST.pop("r2_pa1_pca_s_ctrl")
R2_FAST = sorted(_FIRST.values())

_PM2 = sorted(n for n in R2 if n.startswith("r2_pm2_resid_mom_pca"))
# no score on the short panel: the same-day and future checks run on the T_MID panel
MID: dict[str, tuple[str, ...]] = {
    **{n: ("same_day", "future_rows") for n in _PM2},
    "r2_pr3_ivol_term_structure__rise_xrev": ("same_day", "future_rows"),
    "r2_ps6_rev_ex_jump__jmp": ("future_rows",),
}

# no finite score on synthetic data (the check would test nothing): {name: {check: why}}
UNTESTABLE: dict[str, dict[str, str]] = {
    # score constant across names on synthetic data: the event / fundamentals tables they read
    # have no rows for the synthetic ids, so every check passed on a constant (0) without
    # testing anything (counted as passes until 2026-12-18). Their timing was checked with
    # seeded tables in the thesis reports (docs/alpha_research/reports/).
    **{
        n: dict.fromkeys(c, "constant score: its tables have no rows for the synthetic ids")
        for n, c in {
            "dx_div_raise_miss": ("future_rows", "lookback"),
            "r2_al1_fda_decision_reaction_drift": CHECKS,
            "r2_ea1_surp_firmz": CHECKS,
            "r2_fc1_growth_accel_sur": CHECKS,
            "r2_fl18_accountability_cluster": CHECKS,
            "r2_fq2_cbop_true": CHECKS,
            "r2_fs29_cover_vs_bs_gap": CHECKS,
            "r2_in1_buy_scaled": CHECKS,
            "r2_lc11_passenger_rev": CHECKS,
            "r2_ma4_credit_leads_equity": ("same_day", "future_rows"),
            "r2_ow1_skill_trade_follow": CHECKS,
            "r2_pr17_predicted_jump_premium": CHECKS,
            "r2_sh1_svr_level_structural": CHECKS,
            "r2_xs11_uncovered_filing": CHECKS,
            "r2_xs11_unfiled_news_move": CHECKS,
        }.items()
    },
    # gated to names whose ETF regression R2 is high: none on random data
    "r2_pa1_etf_resid_s__r2hi": dict.fromkeys(CHECKS, "no name passes the R2 gate"),
    # read the ticker map from the data root directly (not through ctx.get), so they cannot
    # be seeded; they would read real data against the synthetic panel
    "r2_pm1_resid_mom_beta__etf": dict.fromkeys(CHECKS, "reads clean/ticker_map.parquet"),
    "r2_pm1_resid_mom_beta__etf4": dict.fromkeys(CHECKS, "reads clean/ticker_map.parquet"),
    # gated to predicted-event names with matched past events: too sparse on random data
    "r2_pr17_predicted_jump_premium__mag_in": dict.fromkeys(CHECKS, "no gated name"),
    "r2_pr17_predicted_jump_premium__neg_in": dict.fromkeys(CHECKS, "no gated name"),
    # jumps are rare: none on the tested same-day rows of either panel
    "r2_ps6_rev_ex_jump__jmp": {"same_day": "no jump on the tested rows"},
    # its 935-session window (computed every 5 sessions) leaves no score on 400 rows
    "dx_vshape_overhang__w935_rank": {"future_rows": "window longer than the short panel"},
}
# fails a check for a known reason, expected to fail (strict): {name: {check: why}}
KNOWN_FAIL: dict[str, dict[str, str]] = {}  # (r2_pr3 __har was here: now a 504-session window)

# dx, rx and ix: {builder module: names}, two or three of those computed from the panel
# alone (most dx, rx and ix alphas read event tables, filings or trade features from disk)
SAMPLE: dict[str, list[str]] = {
    "dx.ev2_earn": ["dx_ea_return_busy"],
    "dx.fn_misc": ["dx_div_change_drift", "dx_div_raise_miss"],
    "dx.px_calendar": ["dx_mood_beta", "dx_spec_weekday_tilt"],
    "dx.px_factor": ["dx_factor_daily_continuation", "dx_latent_factor_mom"],
    "dx.px_followup": ["dx_ac_gated_rev", "dx_onvar_gated_rev", "dx_overnight_beta"],
    "dx.px_price": [
        "dx_hi52_cross_event",
        "dx_info_day_momentum",
        "dx_ma_distance",
        "dx_vshape_overhang__w935_rank",
    ],  # turnover-decayed, on 935 sessions
    "dx.px_round3": ["dx_auction_horizon_rev_d_plain"],
    "dx.px_vol": ["dx_downside_tail_beta", "dx_overnight_var_share"],
    "rx.fund": ["rx_fund_pmom126_k25", "rx_fund_rev1_ops"],
    "rx.stat": ["rx_stat_attn_rev1", "rx_stat_lagbeta_ind", "rx_stat_peer_mom"],
    "ix._ix_sig": ["ix_ofi_1530_1", "ix_range_shock_f", "ix_vwap_slip_1530"],
}
# trade features the sampled ix alphas read through ctx.get, all known by 15:30
IX_KEYS = {
    "ix_ofi_1530_1": ("ix_tr_ofi_tick_1530",),
    "ix_vwap_slip_1530": ("ix_tr_last_1530", "ix_tr_vwap_1530"),
}


@pytest.fixture(scope="module", autouse=True)
def no_disk_loads():
    """The ETF series must come from the seeded context keys, never from the data root."""
    from veyra.research.alphas.r2 import px_stat_arb as psa

    def refuse(*a, **k):
        raise RuntimeError("the ETF series were not seeded: the check read the data root")

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(psa, "_etf_load", refuse)
        yield


@pytest.fixture(scope="module")
def short():
    p, snap, fd = leak.synthetic(T=T, N=N, seed=0)
    post, known = leak.disk_inputs(p)
    return p, snap, fd, post, known


@pytest.fixture(scope="module")
def mid():
    p, snap, fd = leak.synthetic(T=T_MID, N=N_MID, seed=0)
    post, known = leak.disk_inputs(p)
    return p, snap, fd, post, known


@pytest.fixture(scope="module")
def long():
    # half the names trade 0.05% of their market cap a day: turnover-decayed windows keep
    # weight 4 years back (at 2% a day a window past the cap went unseen)
    p, snap, fd = leak.synthetic(T=T_LONG, N=N_LONG, seed=1, low_turnover=True)
    post, known = leak.disk_inputs(p)
    return p, snap, fd, post, known


def _ix_seed(name: str, p) -> dict[str, np.ndarray]:
    rng = np.random.default_rng(11)
    return {k: np.abs(rng.normal(1.0, 0.3, p.ret.shape)) for k in IX_KEYS.get(name, ())}


def _run(name: str, check: str, data) -> None:
    a = REGISTRY[name]
    p, snap, fd, post, known = data
    known = known | _ix_seed(name, p)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if check == "same_day":
            leak.assert_no_same_day_leak(a, p, snap, fd, post_cutoff=post, seed=known)
        elif check == "future_rows":
            leak.assert_no_future_rows(a, p, snap, fd, seed=post | known)
        else:
            leak.assert_lookback_cap(a, p, snap, fd, cuts=CUTS, seed=post | known)


def _data(name: str, check: str, request):
    if check == "lookback":
        return request.getfixturevalue("long")
    return request.getfixturevalue("mid" if check in MID.get(name, ()) else "short")


def _params(names, slow_unless=frozenset(), checks=CHECKS):
    out = []
    for n in names:
        for check in checks:
            marks = []
            if n not in slow_unless:
                marks.append(pytest.mark.slow)
            why = UNTESTABLE.get(n, {}).get(check)
            if why:
                marks.append(pytest.mark.skip(reason=f"untestable on synthetic data: {why}"))
            why = KNOWN_FAIL.get(n, {}).get(check)
            if why:
                marks.append(pytest.mark.xfail(reason=why, strict=True, raises=AssertionError))
            out.append(pytest.param(n, check, marks=marks, id=f"{n}-{check}"))
    return out


def test_the_allow_lists_name_registered_alphas():
    """And every sampled name belongs to its builder module (the module of the function that
    builds its score)."""
    for d in (UNTESTABLE, KNOWN_FAIL):
        for n, checks in d.items():
            assert n in REGISTRY, n
            assert set(checks) <= set(CHECKS), n
    for names in SAMPLE.values():
        assert set(names) <= set(REGISTRY)
    for mod, names in SAMPLE.items():
        for n in names:
            assert _builder_module(REGISTRY[n]) == f"veyra.research.alphas.{mod}", n
    assert set(MID) <= set(R2)
    assert len(R2) > 250 and len(R2_FAST) >= 15  # one per family


def _builder_module(a) -> str:
    """Module of the function that builds the alpha's score: the dx grids register a closure
    defined in their shared helper module around the idea's builder."""
    for cell in a.fn.__closure__ or ():
        v = cell.cell_contents
        m = getattr(v, "__module__", None) or ""
        if callable(v) and m.startswith("veyra.research.alphas") and m != a.fn.__module__:
            return m
    return a.fn.__module__


@pytest.mark.parametrize(("name", "check"), _params(R2, slow_unless=frozenset(R2_FAST)))
def test_r2_alpha(name, check, request):
    _run(name, check, _data(name, check, request))


SAMPLED = sorted({n for names in SAMPLE.values() for n in names})


@pytest.mark.parametrize(
    ("name", "check"),
    _params(SAMPLED, slow_unless=frozenset(SAMPLED), checks=("future_rows", "lookback")),
)
def test_sampled_dx_rx_ix_alpha(name, check, request, tmp_path, monkeypatch):
    from veyra.research.alphas.dx import _fn_data, _px_util

    # their disk caches (keyed on the panel) go to a temporary directory
    monkeypatch.setattr(_px_util, "ROOT", tmp_path / "dx_px")
    monkeypatch.setattr(_fn_data, "ROOT", tmp_path / "dx_fn")
    _run(name, check, _data(name, check, request))


PR17_Q12 = sorted(n for n in R2 if n.startswith("r2_pr17_predicted_jump_premium__annual_q12"))


def test_there_are_seven_pr17_q12_alphas():
    assert len(PR17_Q12) == 7


@pytest.mark.parametrize("name", PR17_Q12)
def test_pr17_annual_q12_keeps_to_the_lookback_cap(name):
    """Events up to 1,095 calendar days (12 quarters and 3 days, about 756 sessions) back,
    each defined on trailing windows (63-session median dollar volume, 63-session
    idiosyncratic volatility of a residual with its own estimation window): with the
    252-session fit the score reached about 1,070 sessions back (it passed a cap of 1,040 on
    random data, and failed 1,008 on this panel and cut, where an event falls in the rows
    past the cap). The year-3 events are now found on a 126-session fit: 945 sessions."""
    p, snap, fd = leak.synthetic(T=T_LONG, N=40, seed=1)
    post, known = leak.disk_inputs(p)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        leak.assert_lookback_cap(REGISTRY[name], p, snap, fd, cuts=1, seed=post | known)
