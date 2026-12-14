"""Composite alphas ("super alphas") for strategies, frozen in-sample on 2026-12-14.

Correlated alphas should not outvote a genuinely new one, so strategies combine composites,
not raw alphas. The lists below were built once from the 70 alphas of ``strategies.DX_NET``
and are fixed: rebuilding them on other data would be a new strategy.

- **Correlation:** daily gross P&L, unsmoothed (``gross_h0``), in-sample 2012-2019, from the
  trial registry.
- **Clusters:** average-linkage clustering on 1 - correlation, cut at 1 - ``CORR_CUT``. The
  members of a cluster form one composite.
- **Speed:** an alpha is fast if the mean lag-1 cross-sectional rank autocorrelation of its
  15:30 score (in-sample, every 5th session) is below ``FAST_AC1``. ``COMPOSITES_FAST`` and
  ``COMPOSITES_SLOW`` are each clustered within their own group; ``COMPOSITES_ALL`` clusters
  all 70 together.
- **Weights:** a composite is the equal-weight mean of its members' scores, and a book gives
  every composite the same weight, so a member weighs 1 / (composites x its members).
"""

from __future__ import annotations

FAST_AC1 = 0.95
CORR_CUT = 0.5

COMPOSITES_ALL: tuple[tuple[str, ...], ...] = (
    ("accruals",),
    ("bab",),
    (
        "cash_prof",
        "gross_prof",
        "ix_oddlot_lvl",
        "sue_rev",
    ),
    ("dx_acquirer_stock_deal",),
    ("dx_cfo_surprise_10q",),
    ("dx_competition_centrality",),
    ("dx_eightk_intensity",),
    ("dx_factor_seasonality",),
    ("dx_filing_day_copycat",),
    ("dx_geo_segment_mom",),
    ("dx_gov_distress_score",),
    ("dx_hf_crowding_unwind",),
    ("dx_insider_silence",),
    ("dx_patent_grant_low_attn",),
    ("dx_pt_rev_mom",),
    ("dx_recall_cluster",),
    ("dx_rf_change",),
    ("dx_rumor_fade",),
    ("dx_slot_momentum",),
    ("dx_stake_switch_exit",),
    ("dx_svr_ex_retail",),
    ("dx_tax_surprise",),
    ("dx_weekday_seasonality",),
    ("ivol",),
    (
        "ix_rkurt_e_21",
        "ix_rkurt_f_21",
    ),
    (
        "mom_id_12m",
        "mom_ind_12_1",
        "rx_comp_any_mom_12_1",
        "rx_fund_pmom126_k25",
        "rx_fund_pmom12_1_k50",
        "rx_sim_rd_mom12_1",
        "rx_sim_txt_mom_combo",
        "rx_stat_peer_mom",
    ),
    (
        "rev_21d",
        "rev_id_21d",
        "rev_resid_5d",
        "rev_volume_5d",
        "rx_own_press_hiturn_spread21",
        "rx_sim_txt_rev10_o3",
    ),
    ("rx_comp_mut_mom_6m",),
    (
        "rx_comp_sym_mom_12_1",
        "rx_comp_sym_mom_12_1_xown",
    ),
    (
        "rx_event_comp_news",
        "rx_event_comp_news_noeps",
        "rx_event_eanews_newsbz25_252",
    ),
    ("rx_event_eanewsz_newsbz_63",),
    ("rx_event_guide_combo3_63",),
    ("rx_event_pt_sic_21",),
    ("rx_event_rating_own13f_63",),
    (
        "rx_fund_pmom12_1_fm",
        "rx_fund_pmom12_1_fm_bar",
        "rx_fund_pmom12_1_fm_xown",
    ),
    ("rx_fund_pmom12_1_k50_xown",),
    (
        "rx_fund_rev2_k50",
        "rx_fund_revmom_fm",
        "rx_fund_revmom_fm_xown",
        "rx_fund_revmom_k25",
        "rx_fund_revmom_k25_xown",
    ),
    (
        "rx_own_press_peer21",
        "rx_own_press_peer21_orth",
    ),
    ("rx_sim_pc_other126",),
    ("rx_sim_txt_mom_combo_xown",),
    ("rx_stat_coint",),
    ("rx_stat_peer_mom_xown",),
    (
        "rx_supply_part39_mom63",
        "rx_supply_part_mom63",
    ),
)

COMPOSITES_FAST: tuple[tuple[str, ...], ...] = (
    ("dx_factor_seasonality",),
    ("dx_filing_day_copycat",),
    ("dx_geo_segment_mom",),
    ("dx_hf_crowding_unwind",),
    ("dx_pt_rev_mom",),
    ("dx_rumor_fade",),
    ("dx_weekday_seasonality",),
    (
        "rev_21d",
        "rev_id_21d",
        "rev_resid_5d",
        "rev_volume_5d",
        "rx_own_press_hiturn_spread21",
        "rx_sim_txt_rev10_o3",
    ),
    ("rx_event_pt_sic_21",),
    (
        "rx_fund_rev2_k50",
        "rx_fund_revmom_fm",
        "rx_fund_revmom_fm_xown",
        "rx_fund_revmom_k25",
        "rx_fund_revmom_k25_xown",
    ),
    (
        "rx_own_press_peer21",
        "rx_own_press_peer21_orth",
    ),
    ("rx_stat_coint",),
)

COMPOSITES_SLOW: tuple[tuple[str, ...], ...] = (
    ("accruals",),
    ("bab",),
    (
        "cash_prof",
        "gross_prof",
        "ix_oddlot_lvl",
        "sue_rev",
    ),
    ("dx_acquirer_stock_deal",),
    ("dx_cfo_surprise_10q",),
    ("dx_competition_centrality",),
    ("dx_eightk_intensity",),
    ("dx_gov_distress_score",),
    ("dx_insider_silence",),
    ("dx_patent_grant_low_attn",),
    ("dx_recall_cluster",),
    ("dx_rf_change",),
    ("dx_slot_momentum",),
    ("dx_stake_switch_exit",),
    ("dx_svr_ex_retail",),
    ("dx_tax_surprise",),
    ("ivol",),
    (
        "ix_rkurt_e_21",
        "ix_rkurt_f_21",
    ),
    (
        "mom_id_12m",
        "mom_ind_12_1",
        "rx_comp_any_mom_12_1",
        "rx_fund_pmom126_k25",
        "rx_fund_pmom12_1_k50",
        "rx_sim_rd_mom12_1",
        "rx_sim_txt_mom_combo",
        "rx_stat_peer_mom",
    ),
    ("rx_comp_mut_mom_6m",),
    (
        "rx_comp_sym_mom_12_1",
        "rx_comp_sym_mom_12_1_xown",
    ),
    (
        "rx_event_comp_news",
        "rx_event_comp_news_noeps",
        "rx_event_eanews_newsbz25_252",
    ),
    ("rx_event_eanewsz_newsbz_63",),
    ("rx_event_guide_combo3_63",),
    ("rx_event_rating_own13f_63",),
    (
        "rx_fund_pmom12_1_fm",
        "rx_fund_pmom12_1_fm_bar",
        "rx_fund_pmom12_1_fm_xown",
    ),
    ("rx_fund_pmom12_1_k50_xown",),
    ("rx_sim_pc_other126",),
    ("rx_sim_txt_mom_combo_xown",),
    ("rx_stat_peer_mom_xown",),
    (
        "rx_supply_part39_mom63",
        "rx_supply_part_mom63",
    ),
)


def weights(composites: tuple[tuple[str, ...], ...]) -> dict[str, float]:
    """Each alpha's weight in a book of ``composites`` (they sum to 1)."""
    n = len(composites)
    w: dict[str, float] = {}
    for c in composites:
        for a in c:
            if a in w:
                raise ValueError(f"{a} is in more than one composite")
            w[a] = 1.0 / (n * len(c))
    return w
