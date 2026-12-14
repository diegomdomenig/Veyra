# Holdout data build (2022-2026), 2026-12-14

How the research data was extended past 2021 for the holdout test. **No returns after 2021 were evaluated in this step.** Every number below is data coverage or an in-sample (2012-2019) reproduction check. Scripts are in `code/`.

## Setup

**The switch.** `VEYRA_HOLDOUT=open` together with `VEYRA_DATA_DIR=data/ho_root` (commit d23d4d4):
- extends the research panel to 2026-12-31;
- moves the sealing guard's stop to 2027;
- adds the `ho` window (2022-01-03 onwards).

**A separate data root.** `data/ho_root` links `raw/`, `clean/`, `universe/` and `dashboard/` to the real data. Its `research/` folder starts empty, so no cache, score or registry built on the longer panel can overwrite a sealed one. Open mode refuses to start on the default data root.

**Hard-coded 2021 ends.** The data builders' 2021 end dates now follow the panel end, so they are unchanged when sealed. The trades scan reads the 2022+ tick summaries when the holdout is open. Before this, the 15:30 panel would have silently fallen back to the closing price after 2021.

## What was built, and the in-sample check on each

Every intermediate dataset was rebuilt through 2026 and compared with the sealed copy up to the sealed copy's last date. Where they differ, the sealed rows were kept and only the later rows taken from the rebuild ("spliced"), so in-sample inputs are unchanged.

| Dataset | Before 2022 vs sealed | Rows after the sealed end |
|---|---|---|
| Price panel | rebuilt: 5,770 sessions to 2026-12-08, 2,873 securities | n/a |
| 15:30 panels | real 15:30 prices for 99.8% of names in every year 2022-2026 (same as 2016-2021) | n/a |
| 5-minute bars | 2011-2021 copied, columns remapped to the longer panel | 2022-2026 built from the minute flat files |
| Analyst headlines (parsed) | identical | 453,430 |
| Competitor mentions in 10-Ks | identical | 50,070 |
| 10-K text-similarity peers (4 kinds) | identical (ignoring an unused `rank` column of an older build) | 5.5-5.8 M each |
| 13F positions and filers | same row counts, not byte-identical: spliced | 18.3 M / 131 k |
| Supplier/customer snapshots (7 tables) | within 0.1% of rows: spliced | 60 k-405 k each |

**Splicing caveat.** The supplier name matching uses word statistics from all years. The 2022+ supplier rows therefore use statistics that include 2022-2026 text, a small within-holdout look-ahead in that one input.

## Alpha scores, 15:30, through 2026

All 70 strategy alphas (`strategies.DX_NET`) were scored on the longer panel, evaluated in-sample only. The in-sample result reproduces the sealed run: the largest change in gross or net Sharpe over all 70 alphas is **0.003**.

Coverage is the share of universe name-days with a non-zero score. The median over the 70 alphas is 0.91-0.92 in every year 2019-2026. These are the alphas flagged as below half their 2021 level in some later year:

| Alpha | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Why |
|---|---|---|---|---|---|---|---|---|---|
| dx_hf_crowding_unwind | 0.36 | 0.70 | 0.15 | 0.70 | 0.06 | 0.48 | 0.52 | 0.50 | Episodic by design (was so before 2022) |
| rx_stat_coint | 0.29 | 0.49 | 0.43 | 0.37 | 0.37 | 0.19 | 0.25 | 0.27 | Episodic by design |
| dx_patent_grant_low_attn | 0.91 | 0.91 | 0.92 | 0.92 | 0.93 | 0.93 | 0.08 | 0.00 | Patent grant data ends in 2024 |
| dx_pt_rev_mom | 0.99 | 0.98 | 0.90 | 0.70 | 0.40 | 0.37 | 0.08 | 0.00 | Benzinga headlines stopped stating the old price target: about 200-300 usable target changes a year in 2017-2019, 63 in 2021, 20 in 2022, 0 in 2025 |

`dx_pt_rev_mom` is left as frozen. A version that takes the old target from the same broker's previous headline would change its in-sample signal too, so it would be a new alpha with its own in-sample test. In the strategies it carries 1/70 of the equal-weight book and one composite's weight in the composite books.

`dx_slot_momentum`, blank in 2020-21 before (its intraday input was cut at 2019), now scores 0.92-0.94 in every year 2020-2026.
