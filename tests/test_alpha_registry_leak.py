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
test nothing) and are skipped for it; a variant of such a family is run, and skipped only when
it has no score either. ``test_r2_smoke`` calls them all, so a skipped alpha cannot be broken
unseen. Names in ``KNOWN_FAIL`` fail a check for a known reason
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
# same-day rows of an alpha whose warm-up ends after the harness's block (rows 251-292 of the
# short panel): from one row before a 21-session boundary, over two refit periods
LATE_ROWS = list(range(T - 44, T - 1))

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
    "r2_pa59_ll_overnight_peer_gap": ("same_day", "future_rows"),
    "r2_pa60_ll_dimson_multilag": ("same_day", "future_rows"),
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
    # round-2 theses of 2026-12-17/18 that read event, filing, 13F, FINRA, news or macro
    # tables keyed by real ids: constant on the synthetic panel, so the stock check tests
    # nothing. Each thesis's timing was checked with seeded tables and a real-data truncation
    # check in its report (docs/alpha_research/reports/).
    **{
        n: dict.fromkeys(c, "constant score: reads tables keyed by real ids (seeded in its report)")
        for n, c in {
            "r2_al23_rec_event_surge": CHECKS,
            "r2_al32_trial_ph3_start": CHECKS,
            "r2_al48_pat_grant_window_return": CHECKS,
            "r2_al62_tech_peer_momentum": CHECKS,
            "r2_ea19_streak_break": CHECKS,
            "r2_ea24_surp_carry_next_window": CHECKS,
            "r2_ea2_surp_in_surprise": CHECKS,
            "r2_ea4_rev_surp_z": CHECKS,
            "r2_ea5_surp_rev_margin_split": CHECKS,
            "r2_ea71_runup_reversal_into_release": CHECKS,
            "r2_fc10_cash_vs_accrual_growth": CHECKS,
            "r2_fc12_expected_sue_next": CHECKS,
            "r2_fc22_profit_crossing": CHECKS,
            "r2_fc3_fund_breadth": CHECKS,
            "r2_fc6_sue_streak": CHECKS,
            "r2_fc8_profit_trend": CHECKS,
            "r2_fl28_rare_item_reaction_drift": CHECKS,
            "r2_fl31_voluntary_disclosure_abnormal": CHECKS,
            "r2_fl34_nt_late_filing_drift": CHECKS,
            "r2_fl49_shelf_runup_hazard": CHECKS,
            "r2_fl73_surprisal_warning_score": CHECKS,
            "r2_fl78_lockup_predrift": CHECKS,
            "r2_fq16_loss_firm_rd_driven": CHECKS,
            "r2_fq29_cash_backing_3y": CHECKS,
            "r2_fq46_intangible_adj_bp": CHECKS,
            "r2_fq49_owner_earnings_yield": CHECKS,
            "r2_fq4_sbc_burden": CHECKS,
            "r2_fq53_multiple_residual_quality": CHECKS,
            "r2_fs42_bb_price_anchor": CHECKS,
            "r2_fs77_cfo_reclass_up": CHECKS,
            "r2_fs78_opinc_reclass_shift": CHECKS,
            "r2_fs88_line_item_withdrawal": CHECKS,
            "r2_fs90_fourteen_week_quarter": CHECKS,
            "r2_in10_buy_dip": CHECKS,
            "r2_in25_sell_abnormal_breadth": CHECKS,
            "r2_in27_stake_depletion": CHECKS,
            "r2_in2_buy_vs_pay": CHECKS,
            "r2_in32_plan_stop": CHECKS,
            "r2_in5_buy_breadth": CHECKS,
            "r2_ma15_overnight_macro_gap": ("same_day", "future_rows"),
            "r2_ma16_foreign_overnight_gap": ("same_day", "future_rows"),
            "r2_ma21_release_morning_gap": ("same_day", "future_rows"),
            "r2_ma25_release_day_return_seasonality": ("same_day", "future_rows"),
            "r2_ma26_aday_beta_spread": ("same_day", "future_rows"),
            "r2_ma31_homebuilt_surprise_index_cyclical": ("same_day", "future_rows"),
            "r2_nw19_news_day_momentum": CHECKS,
            "r2_nw2_news_day_continuation": CHECKS,
            "r2_nw3_bad_news_drift_asymmetry": CHECKS,
            "r2_nw4_overnight_news_gap_drift": CHECKS,
            "r2_nw7_large_move_no_news_reversal": CHECKS,
            "r2_nw8_soft_news_reversal": CHECKS,
            "r2_ow23_forced_vs_chosen_selling": CHECKS,
            "r2_ow38_cost_basis_overhang": CHECKS,
            "r2_ow46_press_levered_hf": CHECKS,
            "r2_ow67_13d_first_fast": CHECKS,
            "r2_ow73_activist_track_record": CHECKS,
            "r2_ow80_activist_sub5": CHECKS,
            "r2_pa20_midspectrum_pc_flow": ("same_day", "future_rows"),
            "r2_pa27_pci_pairs": CHECKS,
            "r2_pm59_seasonality_resid": ("same_day", "future_rows"),
            "r2_ps42_extreme_day_info_split": CHECKS,
            "r2_ps45_rule201_trigger_daily": CHECKS,
            "r2_sh12_supplied_rally_reversal": CHECKS,
            "r2_sh13_long_seller_selloff_rebound": CHECKS,
            "r2_sh14_rally_shorted_divergence": CHECKS,
            "r2_sh26_svr_deretailed_proxy": CHECKS,
            "r2_sh3_svr_band_decomposition__base": CHECKS,
            "r2_sh4_svr_trend": CHECKS,
            "r2_sh60_ftd_persistence": CHECKS,
            "r2_xs110_hf_pressure_in_funding_stress": CHECKS,
            "r2_fc31_cfo_resid_10q": CHECKS,
            "r2_fc32_cash_confirmation": CHECKS,
            "r2_fc33_accruals_at_filing": CHECKS,
            "r2_fc34_tenq_news_composite": CHECKS,
            "r2_fc35_inventory_surprise_10q": CHECKS,
            "r2_fc63_asset_growth_by_funding": CHECKS,
            "r2_fc82_early_reporter_nowcast": CHECKS,
            "r2_fl91_declaration_delay": CHECKS,
            "r2_fq66_value_remeasured_composite": CHECKS,
            "r2_fq83_knn_peer_value_gap": CHECKS,
            "r2_fq86_fscore": CHECKS,
            "r2_fq88_qmj_legs": CHECKS,
            "r2_fq89_believable_earnings_composite": CHECKS,
            "r2_fq90_profit_threshold_cross": CHECKS,
            "r2_an1_rc_quiet_signed": CHECKS,
            "r2_an14_rc_valuation_vs_fundamental": CHECKS,
            "r2_an32_pt_rev_own_prev": CHECKS,
            "r2_an33_pt_rev_net_of_price": CHECKS,
            "r2_an34_pt_against_price": CHECKS,
            "r2_an35_pt_breadth": CHECKS,
            "r2_an52_pt_batch_relative": CHECKS,
            "r2_an57_bk_skill_rc": CHECKS,
            "r2_an78_sr_defended_drop": CHECKS,
            "r2_an79_sr_confirmed_move": CHECKS,
            "r2_in35_no_sell_into_strength": CHECKS,
            "r2_in50_vest_retention": CHECKS,
            "r2_in61_gift_family_transfer": CHECKS,
            "r2_in76_owner_skill": CHECKS,
            "r2_in80_dual_insider_relative": CHECKS,
            "r2_ma56_slope_x_bank_slope_beta": CHECKS,
            "r2_ma63_subindustry_etf_momentum": CHECKS,
            "r2_nw39_channel_reaction_drift": CHECKS,
            "r2_nw41_rumor_unconfirmed_fade": CHECKS,
            "r2_nw71_busy_day_distraction": CHECKS,
            "r2_nw73_stale_news_fade": CHECKS,
            "r2_nw78_same_article_laggard": CHECKS,
            "r2_pa36_slow_twins": CHECKS,
            "r2_pa50_share_class_z": CHECKS,
            "r2_sh76_constraint_x_disagreement": CHECKS,
            "r2_sh77_short_constraint_index": CHECKS,
            "r2_sh79_flow_in_constrained_names": CHECKS,
            "r2_xs21_ea_insider_contra_response": CHECKS,
            "r2_xs23_ea_surprise_x_cgo": CHECKS,
            "r2_xs51_insider_vs_short": CHECKS,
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


def _same_day_rows(a, p, snap, fd, seed) -> int | list[int]:
    """The harness's default rows, or ``LATE_ROWS`` when the score varies across names on
    under half of its block and on more of the late rows (LC59, PA3, PA5, PA7, PA15, PR3 and
    PR46: only the few random rows tested them)."""
    if p.T != T:
        return leak.DEFAULT_ROWS
    x = leak._score(a.fn, p, leak._snap_for(p, snap), fd, 0, seed)
    n_block, n_late = (
        sum(bool(leak._varies(x[t])) for t in rows) for rows in (leak.block_rows(T), LATE_ROWS)
    )
    late = n_block < leak.DEFAULT_BLOCK / 2 and n_late > n_block
    return LATE_ROWS if late else leak.DEFAULT_ROWS


def _run(name: str, check: str, data) -> None:
    a = REGISTRY[name]
    p, snap, fd, post, known = data
    known = known | _ix_seed(name, p)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if check == "same_day":
            rows = _same_day_rows(a, p, snap, fd, post | known)
            leak.assert_no_same_day_leak(a, p, snap, fd, rows=rows, post_cutoff=post, seed=known)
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
    try:
        _run(name, check, _data(name, check, request))
    except AssertionError as e:
        why = UNTESTABLE.get(name.split("__")[0], {}).get(check)
        if why and "checks nothing" in str(e):
            pytest.skip(f"untestable on synthetic data, like its family's base: {why}")
        raise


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
