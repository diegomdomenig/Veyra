# Daily ideas, group FN: fundamentals, filings text, capital, geography, alternative data

In-sample only (2012-2019, `veyra alpha eval`, default window "is"), built 2026-12-13 from
`docs/daily_ideas/fundamental_alt.md` (FN, CA, TX, SG, AT, HC, PT, GV) and
`docs/daily_ideas/market_relations.md` (F8, L2, L7). Code: `src/veyra/research/alphas/dx/fn_*.py`
(helpers `_fn_data.py`, `_fn_geo.py`), tests `tests/test_dx_fn.py`.

**Protocol.** Each idea has one parameter at a short / base / long value, fixed in the module's
`GRID` before any evaluation, crossed with the rank and z transforms (6 cells). `dx_<idea>` is
the base value with rank. Neutralisation is the library default (industry + style) for every
cell. No cell, threshold or construction was changed after results were seen.

**Columns.** SR = gross Sharpe at the evaluator's headline half-life (the best of 0/2/5/10/20 by
net Sharpe), median / min / max over the 6 cells; "SR h0" = median of the unsmoothed gross
Sharpe; base IC t and IC x100 are the base cell's 1-session rank IC (Newey-West t); net SR,
turnover and style R² (market + style factors) are the base cell's. "R² lib" is the R² of the
base cell's daily gross P&L (h0) regressed on the 10 most correlated existing library alphas'
gross P&L (non-dx alphas; the most correlated one in brackets). Verdict rule (fixed in the
brief): promising = median >= 0.5, min > 0 and base IC t >= 2; spiky = max >= 0.5 but median
< 0.5 or min <= 0; weak = median in (0, 0.5); dead = median <= 0.

**Summary (57 ideas built and evaluated, 342 cells).** Promising by the rule: SG1/L2
`geo_segment_mom` (0.76 median, IC t 4.6, R² 0.04), FN4 `tax_surprise` (0.53, IC t 3.7, R² 0.09),
TX1 `rf_change` (0.77, IC t 2.2, R² 0.03), and FN11 `sbc_adjusted_quality` (1.06, but a copy of
`cash_prof`, R² 0.95). Robust Sharpe in every cell but failing the IC leg (sparse books where
most names are zero): PT2 `patent_grant_low_attn` (0.83-1.14, net 0.74), HC8 `recall_cluster`
(0.53-0.82, net 0.66), CA9 `runway_offering_risk` (0.51-0.58, net 0.35); L7
`competition_centrality` (0.45-0.61) misses on IC t 1.2. Robust *opposite* sign, not flipped:
AT1 `wiki_abn_attention` (-0.97 to -1.19, every year). Spiky: CA1, FN6, FN16, TX8, PT1, HC1,
CA7, SG3. The rest are weak or dead (table).

| idea | name | data | grid | SR med / min / max | SR h0 med | base SR h0 | base IC t | IC x100 | net SR | turnover | style R² | R² lib | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FN2 | def_rev_growth | ext XBRL deferred revenue | change horizon q 2/4/8 quarters | 0.17 / -0.15 / 0.44 | -0.02 | -0.07 | -1.09 | -0.23 | -0.03 | 2.4% | 0.36 | 0.32 (sue_rev -0.54) | weak |
| FN4 | tax_surprise | ext XBRL tax expense | hold h 32/63/126 | 0.53 / 0.41 / 0.88 | 0.41 | 0.41 | 3.69 | 0.38 | 0.03 | 3.3% | 0.13 | 0.09 (sue_rev +0.28) | **promising** |
| FN1 | ccc_spread | fundamentals + ext payables | smoothing w 126/252/504 | 0.03 / -0.18 / 0.31 | 0.01 | 0.07 | 0.33 | 0.04 | -0.14 | 2.0% | 0.04 | 0.05 (ix_oddlot_lvl -0.11) | weak |
| F8 | comp_window_selling | ext SBC + earnings dates | window d 2/4/8 sessions | -0.36 / -0.45 / -0.24 | -0.73 | -0.90 | -0.40 | -0.09 | -1.20 | 7.4% | 0.11 | 0.02 (frog +0.10) | dead |
| CA9 | runway_offering_risk | fundamentals + EDGAR shelf/424B events | runway cap r 3/5/10 quarters | 0.55 / 0.51 / 0.58 | 0.37 | 0.45 | -3.35 | -0.71 | 0.35 | 2.7% | 0.07 | 0.08 (cash_prof +0.20) | weak (SR passes; IC t negative) |
| TX1 | rf_change | text features (10-K Item 1A similarity) | hold h 63/126/252 | 0.77 / 0.42 / 1.05 | 0.36 | 0.28 | 2.20 | 0.30 | 0.09 | 2.2% | 0.09 | 0.03 (ix_oddlot_lvl +0.14) | **promising** |
| SG1/L2 | geo_segment_mom | XBRL geographic segments + country/region ETF bars | ETF return window w 10/21/42 | 0.76 / 0.60 / 1.04 | 1.28 | 1.35 | 4.58 | 0.65 | 0.17 | 6.5% | 0.04 | 0.04 (rev_21d -0.19) | **promising** |
| SG2 | fx_sales_shock | XBRL geographic segments + FRED H.10 FX | FX change window w 32/63/126 | 0.08 / -0.30 / 0.23 | -0.04 | 0.14 | 1.20 | 0.17 | -0.37 | 5.7% | 0.03 | 0.06 (rx_fund_pmom12_1_k50 +0.20) | weak |
| L7 | competition_centrality | 10-K competitor graph | edge max age a 225/450/900 days | 0.58 / 0.45 / 0.61 | 0.58 | 0.59 | 1.17 | 0.09 | 0.22 | 2.0% | 0.20 | 0.17 (rx_fund_valgap_np_in +0.39) | weak (SR near; IC t 1.2) |
| CA1 | buyback_intensity_infreq | XBRL repurchases | lookback q 6/12/24 quarters | 0.47 / 0.26 / 0.69 | 0.47 | 0.48 | -1.55 | -0.14 | 0.07 | 1.9% | 0.24 | 0.36 (net_issuance +0.57) | spiky |
| FN11 | sbc_adjusted_quality | fundamentals + ext SBC | SBC multiple k 50/100/200 % | 1.06 / 0.89 / 1.10 | 1.06 | 1.06 | 6.07 | 0.75 | 0.76 | 2.7% | 0.38 | 0.95 (cash_prof +0.95) | **promising**, redundant (R² 0.95) |
| FN10 | org_capital | SG&A capitalised | depreciation d 8/15/30 %/yr | 0.06 / -0.18 / 0.28 | 0.06 | 0.27 | 0.14 | 0.02 | 0.05 | 1.7% | 0.16 | 0.17 (gross_prof +0.35) | weak |
| FN5 | val_allowance_release | ext valuation allowance | hold h 63/126/252 | -0.10 / -0.62 / -0.06 | -0.10 | -0.92 | -2.62 | -0.61 | -0.80 | 3.1% | 0.12 | 0.04 (ebit_ev +0.18) | dead |
| FN6 | inventory_composition | ext raw/WIP/finished inventory | change q 2/4/8 quarters | 0.17 / 0.09 / 0.65 | 0.18 | 0.15 | 1.79 | 0.22 | -0.15 | 2.5% | 0.03 | 0.02 (rx_fund_valgap_np_in -0.14) | spiky |
| FN7 | dso_shock | receivables, revenue | hold h 32/63/126 | 0.37 / 0.13 / 0.44 | 0.49 | 0.58 | 2.68 | 0.27 | -0.04 | 3.3% | 0.04 | 0.03 (ea_return +0.12) | weak |
| FN9 | opex_stickiness | SG&A, revenue | change q 2/4/8 quarters | 0.06 / 0.02 / 0.29 | 0.02 | 0.01 | -0.92 | -0.10 | -0.36 | 3.5% | 0.09 | 0.07 (value_composite -0.21) | weak |
| FN12 | debt_maturity_wall | ext current debt | coverage ceiling c 2/3/6 | -0.04 / -0.21 / 0.10 | -0.17 | -0.18 | -1.74 | -0.32 | -0.25 | 2.6% | 0.02 | 0.03 (ix_oddlot_lvl +0.11) | dead |
| FN13 | roic_reinvestment | fundamentals | change q 4/8/16 quarters | -0.09 / -0.46 / 0.19 | -0.26 | -0.46 | 1.05 | 0.14 | -0.77 | 4.2% | 0.14 | 0.15 (asset_growth -0.30) | dead |
| FN16 | btd_quality | ext current tax | smoothing w 126/252/504 | 0.38 / 0.18 / 0.54 | 0.18 | 0.25 | -0.10 | -0.01 | 0.08 | 2.1% | 0.31 | 0.25 (ebit_ev -0.46) | spiky |
| CA6 | nef_xbrl | XBRL financing cash flows | window w 63/126/252 | 0.30 / 0.21 / 0.37 | 0.29 | 0.32 | 2.06 | 0.19 | 0.05 | 1.9% | 0.32 | 0.52 (net_issuance +0.68) | weak, redundant (R² 0.52) |
| CA13 | payout_funding_gap | dividends, buybacks, FCF | persistence l 126/252/504 | -0.04 / -0.27 / 0.08 | -0.07 | -0.18 | 0.36 | 0.05 | -0.39 | 2.1% | 0.14 | 0.11 (cash_prof +0.30) | dead |
| CA14 | employee_exercise | ext option exercises | own-history q 6/12/24 | 0.12 / -0.13 / 0.34 | -0.16 | -0.13 | -1.24 | -0.13 | -0.23 | 2.8% | 0.25 | 0.31 (value_composite +0.50) | weak |
| CA2 | buyback_announce_cond | Benzinga headlines + Form 4 | hold h 60/120/240 | -0.24 / -0.39 / 0.08 | -0.23 | -0.24 | -1.23 | -0.21 | -0.52 | 2.7% | 0.10 | 0.09 (mom_ind_12_1 -0.25) | dead |
| HC2 | trial_quiet_termination | ClinicalTrials.gov + Jev v1 | hold h 20/40/80 | 0.29 / 0.22 / 0.40 (3 rank cells) | nan | 0.40 | 2.62 | 0.97 | 0.27 | 3.8% | 0.02 | 0.02 (clv_5d -0.08) | weak (z cells empty) |
| TX2 | unexplained_text_change | text features MD&A + 8-K counts | hold h 32/63/126 | 0.13 / 0.04 / 0.26 | 0.34 | 0.08 | 1.09 | 0.08 | -0.44 | 2.8% | 0.03 | 0.03 (rx_event_comp_news_noeps -0.11) | weak |
| TX3 | legal_item3_growth | text features Item 3 | hold h 63/126/252 | -0.29 / -0.39 / -0.11 | -0.54 | -0.64 | -1.48 | -0.22 | -0.69 | 2.1% | 0.04 | 0.02 (rx_comp_any_mom_12_1 -0.09) | dead |
| TX4 | mda_tone_chg | text features MD&A tone | hold h 32/63/126 | -0.12 / -0.27 / 0.04 | 0.04 | 0.05 | 1.62 | 0.12 | -0.74 | 3.9% | 0.07 | 0.08 (mom_resid +0.27) | dead |
| TX5 | abtone_pr | text features EX-99 tone | hold h 32/63/126 | -0.15 / -0.19 / -0.13 | -0.36 | -0.39 | -1.33 | -0.11 | -0.55 | 2.1% | 0.21 | 0.19 (value_composite +0.39) | dead |
| TX8 | pr_template_break | text features EX-99 similarity | hold h 32/63/126 | -0.41 / -0.42 / 0.50 | -0.25 | -0.22 | 0.93 | 0.06 | -0.96 | 2.9% | 0.03 | 0.03 (rx_fund_valgap_np_in -0.14) | spiky |
| TX12 | constraining_lang | text features constraining words | hold h 63/126/252 | -0.50 / -0.77 / -0.43 | -0.50 | -0.43 | -1.82 | -0.56 | -0.80 | 8.4% | 0.01 | 0.02 (rx_news_peerrev21_skip1 +0.06) | dead |
| TX14 | biz_desc_shift | text features Item 1 | hold h 63/126/252 | 0.17 / -0.06 / 0.49 | -0.48 | -0.75 | -0.15 | -0.02 | -0.49 | 1.9% | 0.07 | 0.04 (cash_prof +0.10) | weak |
| AT1 | wiki_abn_attention | Wikipedia views + Benzinga counts | window w 3/5/10 | -1.12 / -1.19 / -0.97 | -1.11 | -1.11 | -2.41 | -0.21 | -1.94 | 7.5% | 0.13 | 0.07 (abn_volume -0.16) | dead (robust opposite sign) |
| AT2 | wiki_pre_earnings | Wikipedia views + eps_sue | hold h 32/63/126 | 0.15 / 0.10 / 0.22 | 0.24 | 0.25 | 5.41 | 0.52 | -0.29 | 2.7% | 0.28 | 0.84 (sue +0.91) | weak, redundant (R² 0.84) |
| GV1 | dod_award_surprise | DoD contract awards | window w 3/5/10 | -0.07 / -0.23 / 0.08 | 0.16 | 0.09 | 0.46 | 0.11 | -0.30 | 3.2% | 0.03 | 0.04 (accruals +0.11) | dead |
| GV2 | gov_obligation_growth | USAspending obligations | window w 63/126/252 | -0.03 / -0.38 / 0.18 | -0.21 | -0.33 | nan | nan | -0.49 | 8.1% | 0.01 | 0.02 (rx_event_eanews_tnic3_42 -0.06) | dead |
| PT1 | innov_efficiency | patents + R&D | window w 126/252/504 | 0.23 / -0.19 / 0.55 | 0.23 | 0.42 | 0.84 | 0.11 | 0.15 | 2.6% | 0.04 | 0.07 (cash_prof +0.16) | spiky |
| PT2 | patent_grant_low_attn | KPSS patent values + Benzinga counts | window w 10/20/40 | 1.11 / 0.83 / 1.14 | 1.05 | 1.09 | 0.81 | 0.07 | 0.74 | 2.5% | 0.08 | 0.11 (cash_prof +0.26) | weak (SR passes; IC t 0.8) |
| HC1 | fda_approval_drift | FDA approvals | hold h 10/20/40 | 0.15 / -0.16 / 0.53 | -0.05 | 0.25 | -0.74 | -0.18 | -0.05 | 4.8% | 0.04 | 0.03 (rx_fund_pmom12_1_sic_k25_xown +0.14) | spiky |
| HC6 | device_clearance_flow | FDA 510(k)/PMA | window w 126/252/504 | 0.25 / -0.07 / 0.41 | 0.22 | -0.08 | -0.41 | -0.11 | -0.23 | 2.6% | 0.01 | 0.04 (gross_prof -0.07) | weak |
| CA3 | issuer_tender_asr | EDGAR SC TO-I | hold h 60/120/240 | -0.24 / -0.44 / 0.04 | nan | -0.23 | 0.57 | 0.13 | -0.35 | 3.5% | 0.04 | 0.04 (sue_rev -0.15) | dead |
| CA7 | fin_event_score | EDGAR financing events | window w 63/126/252 | 0.33 / 0.22 / 0.87 | 0.33 | 0.40 | 1.03 | 0.07 | -0.09 | 2.5% | 0.22 | 0.11 (mom_12_1 -0.28) | spiky |
| CA10 | secondary_holder_sale | EDGAR 424B7 | hold h 30/60/120 | -0.14 / -0.30 / 0.28 | -0.21 | -0.40 | 1.03 | 0.20 | -0.33 | 3.7% | 0.07 | 0.05 (mom_12_1 -0.17) | dead |
| FN8 | reserve_release | ext reserves | change q 2/4/8 quarters | -0.10 / -0.53 / 0.37 | -0.17 | 0.25 | -1.22 | -0.12 | 0.02 | 2.2% | 0.04 | 0.05 (droa -0.16) | dead |
| FN14 | moat_persistence | fundamentals + TNIC-3 | GM-vol window q 6/12/24 quarters | 0.25 / 0.14 / 0.36 | 0.28 | 0.35 | 3.14 | 0.42 | 0.03 | 2.1% | 0.21 | 0.31 (roe +0.42) | weak |
| FN15 | hidden_liabilities | ext pensions, leases | lease weight k 40/80/160 % | 0.23 / 0.19 / 0.43 | 0.14 | 0.11 | 2.39 | 0.38 | -0.00 | 1.9% | 0.69 | 0.71 (value_composite -0.80) | weak, redundant (R² 0.71) |
| CA11 | div_change_drift | panel dividends | hold h 60/120/240 | 0.40 / 0.32 / 0.44 | 0.33 | 0.32 | -1.55 | -0.26 | -0.03 | 3.7% | 0.09 | 0.06 (mom_on_12m +0.19) | weak |
| CA12 | div_raise_miss | panel dividends | hold h 32/63/126 | 0.12 / -0.07 / 0.38 | 0.01 | 0.17 | 0.06 | 0.01 | -0.36 | 3.8% | 0.12 | 0.10 (rx_event_inssell_own13f_63 +0.28) | weak |
| SG3 | customer_conc_change | 10-K major customers | hold h 63/126/252 | 0.42 / 0.07 / 0.71 | 0.41 | 0.71 | 1.75 | 0.59 | 0.50 | 9.1% | 0.01 | 0.01 (rx_news_rev1_ewm2 -0.08) | spiky |
| GV3 | gov_dependency | USAspending obligations | window w 126/252/504 | 0.06 / -0.20 / 0.35 | 0.07 | -0.20 | -3.01 | -0.30 | -0.56 | 1.9% | 0.26 | 0.29 (rx_fund_valgap_np_in +0.48) | weak |
| AT3 | wiki_demand_trend | Wikipedia views | window w 32/63/126 | -0.07 / -0.18 / 0.17 | -0.08 | -0.02 | 1.55 | 0.28 | -0.20 | 2.3% | 0.07 | 0.05 (asset_growth -0.21) | dead |
| HC8 | recall_cluster | FDA recalls | window w 126/252/504 | 0.70 / 0.53 / 0.82 | 0.57 | 0.74 | -0.05 | -0.01 | 0.66 | 3.0% | 0.04 | 0.05 (rx_event_eanews_newsbz25_252 +0.09) | weak (SR passes; IC t 0) |
| TX10 | guidance_stop | 8-K EX-99 text (regex) | hold h 60/120/240 | -0.04 / -0.27 / 0.09 | -0.37 | -0.37 | 0.12 | 0.02 | -0.23 | 2.8% | 0.03 | 0.02 (value_composite -0.13) | dead |
| TX13 | emp_growth_text | 10-K Item 1 text (regex) | hold h 63/126/252 | -0.27 / -0.39 / -0.13 | -0.32 | -0.13 | -1.07 | -0.23 | -0.49 | 7.4% | 0.20 | 0.21 (sue_rev -0.43) | dead |
| SG4 | segment_mix_shift | XBRL business segments | hold h 63/126/252 | 0.21 / 0.09 / 0.35 | -0.18 | -0.18 | -0.52 | -0.12 | -0.07 | 2.5% | 0.03 | 0.03 (rx_news_rev2 +0.09) | weak |
| GV5 | congress_cluster | congressional PTRs | window w 30/60/120 | 0.34 / 0.09 / 0.37 | 0.11 | 0.23 | -0.37 | -0.04 | -0.13 | 2.8% | 0.04 | 0.03 (ix_oddlot_lvl -0.12) | weak |
| AT4 | attention_no_materiality | Benzinga counts + Wikipedia + Jev v1 | window w 2/3/6 | 0.31 / 0.25 / 0.38 | 0.94 | 0.86 | 1.72 | 0.23 | -0.70 | 15.0% | 0.51 | 0.58 (rx_own_press_spread1_sm +0.75) | weak, redundant (R² 0.58) |
| HC5 | generic_entry_anda | Drugs@FDA + FAERS | hold h 30/60/120 | -0.02 / -0.21 / 0.26 (4 cells) | nan | -0.37 | 1.39 | 0.38 | -0.37 | 3.0% | 0.07 | 0.05 (rx_fund_valgap_np_in -0.19) | dead |

## Per idea

**FN2 `def_rev_growth`.** (Change in current + non-current deferred revenue, spliced with the
ASC 606 contract-liability tags, over q quarters) / TTM revenue minus TTM revenue growth over
the same q quarters. Comparisons that straddle 2018-01-01 are set to NaN (calendar-year ASC 606
adopters), which empties most of 2018 (~65 names a day against ~330). PIT: dated by the later
of the two balance sheets' filings and the revenue's availability. The 2-quarter cells are the
best (0.35-0.44), the 4- and 8-quarter cells near zero; by year it is 2012 and 2016 only. The
base cell's P&L is -0.54 correlated with `sue_rev` (subtracting revenue growth makes it a short
revenue-surprise bet); net of that it has little left.

**FN4 `tax_surprise`.** Quarterly income-tax expense minus the same quarter a year earlier, over
assets a year earlier, held h sessions after the 10-Q/10-K, then the rank residualised each
session on the rank of the recent EPS surprise (`eps_sue`, 63 sessions). Quarters whose period
ends in 2017-12..2018-12 (and comparisons against a 2017-12..2018-02 quarter) are dropped for the
tax act, so 2018 has almost no signal. All six cells are positive; the longer hold is clearly
better (126: 0.87-0.88; 32: 0.41-0.44), consistent with slow drift. IC t 3.7 on the base; R²
against the library 0.09. Low net (0.03) at 3.3% daily turnover at the headline half-life:
cost levers are smoothing and the longer hold.

**FN1 `ccc_spread`.** Minus 365 x (inventory/COGS + receivables/revenue - payables/COGS),
financials excluded, missing inventory read as zero, averaged over w sessions. Coverage is
~380 names (COGS is the binding input). Flat: no cell above 0.31; not distinguishable from zero.

**F8 `comp_window_selling`.** Minus the rank of TTM stock compensation / market cap, active from
the session after the earnings reaction day for d sessions (0 elsewhere). Every cell is
negative: in this window high-SBC names *out*performed in the days after the window reopens
(2013-2014 drive it). The published selling-pressure effect does not show in a top-1000
universe at these horizons; the sign is the opposite of the thesis, so it is recorded as dead
rather than flipped.

**CA9 `runway_offering_risk`.** Short names with an effective shelf (S-3/F-3 family in the last
756 sessions) and no equity offering (424B4/424B5) in the last 60 sessions, scored
-1/max(runway, 0.25) x (1 + rank of 63-session return), runway = (cash + short-term
investments) / quarterly free-cash burn; zero for names with positive free cash flow. Only ~34
names a day are non-zero, so the rank IC (computed over all names) is dominated by the zeros
and comes out negative (t -3.4) while every cell's Sharpe is 0.51-0.58 and flat across the
grid. Fails the IC leg of the rule; the Sharpe side is robust and nearly orthogonal (R² 0.08),
net 0.35. Worth a look as a sparse short book; 2013 and 2016 are negative.

**TX1 `rf_change`.** Minus (1 - cosine similarity of the 10-K Item 1A text to the previous
10-K's), held h sessions after the filing is known (local `features.parquet`, no LLM). Passes
the rule (median 0.77, min 0.42, IC t 2.2). The z cells (0.99-1.05) are well above the rank
cells (0.42-0.54): the signal is in the tail of large rewrites. Unsmoothed base is only 0.28
(headline needs half-life 2); orthogonal to the library (R² 0.03). 2013, 2016 and 2019 negative.

**SG1/L2 `geo_segment_mom`.** Revenue-weighted excess return over SPY of the country/region ETFs
matching each firm's latest 10-K geographic revenue split (hand-written regex/dictionary map of
the XBRL segment members: ISO countries, named countries, regions -> VGK/AAXJ/EWJ/ILF/EEM/EFA/
ACWX etc.; domestic share gets zero), over the last w sessions; ~460 names. Strongest result of
the batch: all six cells 0.60-1.04, base unsmoothed 1.35, IC t 4.6, and almost nothing in common
with the library (R² 0.04; slight negative link to short-term reversal). Shorter windows are
better (w10: 1.04 / h0 2.01), so the effect is fast; turnover 6.5% keeps net at 0.17 - levers are
the half-life and trading only on ETF-move days. 2019 negative.

**SG2 `fx_sales_shock`.** Same foreign revenue shares, mapped to FRED H.10 dollar rates (signed so
a stronger foreign currency is positive; trade-weighted indices for regions), log change over w
sessions. Weak and sign-unstable across the grid (126-session cells negative); the currency
channel adds nothing beyond what SG1's equity ETFs carry.

**L7 `competition_centrality`.** log(1 + number of firms naming the stock as a competitor in
their 10-K), edges kept a days from the naming filing. Sharpe 0.45-0.61 and flat across cells,
but the IC is weak (t 1.2) and the P&L leans on value (0.39 correlation with
`rx_fund_valgap_np_in`, style R² 0.20). Mostly a slow size/visibility tilt; 2012-2014 carry it.

**FN11 `sbc_adjusted_quality`.** (TTM CFO + R&D - k% x TTM stock compensation) / lagged assets.
Strongest Sharpe of the batch (0.89-1.10, IC t 6.1, net 0.76) but it is the library's
`cash_prof` with a small correction: P&L correlation 0.95, R² 0.95. Redundant; the SBC charge
adds nothing visible at this level. 2012, 2013 and 2019 negative.

**CA1 `buyback_intensity_infreq`.** Last quarter's repurchases / market cap x (1 - share of the
previous q quarters with a buyback). Spiky (0.26-0.69, longest lookback best), IC t -1.6, and
0.57 correlated with `net_issuance`: mostly the known issuance effect.

**FN10 `org_capital`**, **FN9 `opex_stickiness`**, **FN6 `inventory_composition`**,
**TX14 `biz_desc_shift`**, **AT3 `wiki_demand_trend`**, **GV3 `gov_dependency`**,
**TX2 `unexplained_text_change`**. Weak or flat: medians 0.06-0.25 (AT3 -0.07), no base IC t above
2 except GV3 at -3.0 (the wrong sign: government-dependent firms did *worse*; it loads on value,
`rx_fund_valgap_np_in` 0.48). FN6 has one 0.65 cell (q2 z) among 0.09-0.2 others.

**FN7 `dso_shock`.** Minus the seasonal (same quarter last year) relative change in DSO, held h
sessions. Base IC t 2.7 and unsmoothed base 0.58, but the headline cells are 0.13-0.44 (median
0.37), net about zero. Weak by the rule; orthogonal (R² 0.03); the IC is the best part.

**FN16 `btd_quality`.** Minus (pretax income - current tax / statutory rate) / assets. Spiky
(0.18-0.54), IC t -0.1, and -0.46 correlated with `ebit_ev` (it shorts high-earnings names).

**CA6 `nef_xbrl`.** Minus net external financing / assets. 0.21-0.37 with IC t 2.1, but
R² 0.52 against the library (`net_issuance` 0.68): redundant.

**CA13 `payout_funding_gap`**, **FN12 `debt_maturity_wall`**, **FN13 `roic_reinvestment`**,
**FN5 `val_allowance_release`**, **FN8 `reserve_release`**, **CA3 `issuer_tender_asr`**,
**CA10 `secondary_holder_sale`**, **GV1 `dod_award_surprise`**, **GV2 `gov_obligation_growth`**.
Dead (median <= 0). FN5 is consistently negative (base unsmoothed -0.92, IC t -2.6): firms
releasing the allowance underperformed, the opposite of the thesis; not flipped. CA3/CA10 and
GV2 are too sparse (6, 9 and ~19 names) to say much; FN12 has ~23 names.

**CA14 `employee_exercise`.** Weak (0.12, base unsmoothed -0.13), leans on value (0.50).

**CA2 `buyback_announce_cond`.** Dead (-0.24). Benzinga single-ticker headlines matching a new
programme, sized by the parsed amount, times rank of prior underperformance and idiosyncratic
volatility, zeroed when insiders were net sellers. The insider filter leaves ~30 names a day.

**HC2 `trial_quiet_termination`.** Phase 2/3 lead-sponsor trials terminated with a why_stopped
text matching a keyword rule for efficacy/futility/business reasons (not safety), and no Jev
materiality >= 2 article on the sponsor in the 7 days before. Only ~1 name a day is active, so
the z cells produce no P&L (empty after the transform) and the rank cells give 0.22-0.40 with
base IC t 2.6 on 92 events in 8 years. Not judgeable as a book; recorded as weak.

**TX3 `legal_item3_growth`**, **TX4 `mda_tone_chg`**, **TX5 `abtone_pr`**, **TX12
`constraining_lang`**. Dead: all negative or near zero. TX12 (constraining words, top leverage
quintile) is the most negative (-0.43 to -0.77) - the opposite sign, not flipped.

**TX8 `pr_template_break`.** Spiky by the rule's letter (one cell 0.50) but median -0.41.

**AT1 `wiki_abn_attention`.** Minus abnormal Wikipedia views residualised on |return| and article
count. Every cell -0.97 to -1.19, every year negative, IC t -2.4: abnormal attention predicts
*higher* returns over the next days in this universe. A robust opposite sign; per protocol not
flipped here, but the flipped signal is a clear candidate for a fresh, pre-registered test.

**AT2 `wiki_pre_earnings`.** Surprise x (1 - pre-announcement attention rank). IC t 5.4, but it is
`sue` (0.91, R² 0.84) and the Sharpe is 0.10-0.22: redundant.

**PT1 `innov_efficiency`.** Spiky (-0.19 to 0.55); longest window best.

**PT2 `patent_grant_low_attn`.** KPSS value of new grants / market cap x (1 - news attention
rank). Sharpe 0.83-1.14 in every cell, net 0.74, R² 0.11, but rank IC t only 0.8 (most names are
zero; ~260 non-zero). Fails the IC leg like CA9. By year: 2012 flat, 2014 3.1, 2018 2.6. The
best non-redundant Sharpe in the batch; worth a sparse-book test.

**HC1 `fda_approval_drift`** (spiky, 5 names), **HC6 `device_clearance_flow`** (weak).

**CA7 `fin_event_score`.** Spiky: 0.22-0.87 (longest window best), IC t 1.0, anti-momentum tilt.

**FN14 `moat_persistence`.** 0.14-0.36, IC t 3.1, related to `roe` (0.42). Weak.

**FN15 `hidden_liabilities`.** 0.19-0.43, IC t 2.4, but -0.80 correlated with `value_composite`
(R² 0.71): a value proxy. Redundant.

**CA11 `div_change_drift`.** 0.32-0.44, flat across cells, IC t -1.6 (sparse, ~52 names). Weak.
**CA12 `div_raise_miss`.** Weak (0.12).

**SG3 `customer_conc_change`.** Spiky: base 0.71 (h0 0.71, net 0.50, R² 0.01) but h252 z 0.07;
~46 names; 2015 (3.0) and 2018 (2.4) carry it.

**HC8 `recall_cluster`.** Minus FDA recalls (Class I x3) over w sessions per $bn revenue, among
recent recallers. 0.53-0.82 in every cell, net 0.66, R² 0.05, but rank IC t ~0 (~48 names
non-zero). Same pattern as PT2/CA9: robust Sharpe, sparse book, IC leg fails.

**TX10 `guidance_stop`.** Regex on EX-99 earnings releases: "outlook/guidance" plus a numeric
range after an expectation verb (46% of releases); -1 for h sessions after the first release
without guidance following 4 with. ~52 names a day. Dead (median -0.04).

**TX13 `emp_growth_text`.** Minus the log change in the 10-K Item 1 employee count (regex, ~75%
extraction; |change| > log 4 dropped as misreads). Dead (-0.13 to -0.39), -0.43 with `sue_rev`.

**SG4 `segment_mix_shift`** (variant a only). Change in the revenue share of last year's
highest-margin business segment, both years from the same 10-K's comparative columns (so
restated redefinitions do not break it). ~75 names, falling over time. Weak (0.21).
Variant (b), pseudo-conglomerate returns, needs a segment-to-industry map (LLM or manual):
not built.

**GV5 `congress_cluster`.** Net member-days of reported purchases minus sales over w sessions
(PTRs from 2014; private research only). Weak (0.09-0.37), IC t -0.4.

**AT4 `attention_no_materiality`.** After a positive w-session return, minus (abnormal article
count rank + abnormal views rank) x (1 - rank of max Jev materiality). Weak (0.25-0.38) with
15% turnover and R² 0.58 against the library (`rx_own_press_spread1_sm` 0.75): a short-term
reversal variant.

**HC5 `generic_entry_anda`.** First ANDA approval for an ingredient set, on the holder of the
matching NDA, weighted by the brand's FAERS share. Only 127 events on 29 names in 2012-2019
(~3 active a day); two z cells empty, the rest -0.21 to 0.26. Dead / not judgeable.

## Not built / deferred

| idea | name | reason |
|---|---|---|
| EV1 | gov_distress_score | Built by the EV group (`dx/ev_events.py` registers `dx_gov_distress_score`); my duplicate was removed to avoid a registry clash. |
| FN3 | rpo_coverage | Remaining performance obligations exist only from ASC 606 (2018+): under two in-sample years, not testable on 2012-2019. |
| TX6, TX7, TX9, TX11 | sue_txt, pr_moving_targets, capex_plan_llm, rf_new_topic_llm | Need LLM extraction or a text model trained on outcomes; out of scope for no-LLM tonight. |
| HC3, HC4 | silent_trial_overdue, readout_window | `studies.parquet` is a single 2026-12 snapshot: primary-completion dates and results status are not point-in-time, so "overdue" would use later revisions. |
| GV4 | lobbying_shift | The sign needs an LLM read of what the issue codes mean for the firm. |
| CA4, CA5 | buyback_runway, buyback_blackout | Low conviction; authorisation remaining needs 10-Q text tables (not parsed), blackout calendars need per-firm policy. |
| CA8 | atm_overhang | At-the-market typing exists only for the overnight-accepted prospectuses fetched for the intraday study (~58 universe events); a daily book on that selection would be too sparse and the sample is chosen by acceptance hour. |
| PT4 | rd_ability_patent | R&D comes from XBRL (from 2009), so a 6-8 year ability regression is usable only from 2016-17 inside the 2012-2019 window. |
| HC7, PT3 | faers_signal, peer_patent_threat | Conviction 1.5-2 and time; not started. |

## Data and PIT caveats

- Fundamentals (base and extended XBRL) are used from `avail` (filed + 1; 8-K date for some
  revenue/EPS items); text features and filing events from `known` (first session a 15:30
  decision can use them). Event-like XBRL items are never read as zero when missing, except
  FN1's inventory (stated).
- Tax act and ASC 606 breaks are dropped, not adjusted (FN4, FN16, FN2): 2018 is thin or empty
  for those ideas.
- SG1/SG2 segment shares come from the first 10-K reporting each fiscal year; members are mapped
  with a hand-written regex/dictionary (no LLM). ETF bars are local (`data/clean/bars`), the
  security with most bars per ticker. FX is FRED H.10 via `veyra.macro.asof` (published with a
  lag; weekly releases make some series stale by a few days).
- HC2's `why_stopped` text and HC5's NDA holders come from 2026 snapshots (ClinicalTrials.gov,
  Drugs@FDA current sponsor): the termination date is bounded by the record's last update, but
  the reason text and product ownership can be later than the event (mild look-ahead / later
  owner attribution).
- Dividends (CA11, CA12) are dated at the ex-date (declaration dates incomplete): late, not early.
- L7 and FN14 use the competitor and TNIC graphs dated by the naming filing / one year after the
  fiscal year end respectively.
- GV5 uses congressional periodic transaction reports, private research only (5 U.S.C. app.
  105(c)); no leadership weight (no committee table).
- AT4 and HC2 use cached Jev v1 answers (2012-2021); no new LLM calls.
- Builders read files up to the panel's last year (values after 2019 do not enter the
  in-sample evaluation); no "ph" window was run.
