# ix daily alphas on the pseudo-holdout (2020-2021)

**One frozen run, 2026-12-14 01:50 UTC**, code `7c1f3bb+dirty:46d5576b` (commit 7c1f3bb plus the uncommitted PH guard in `src/veyra/research/ph.py`, `library.py`, `evaluate.py`; no alpha definition changed: every alpha's config hash equals its in-sample one, `4889c5fa8369`). Logged line by line in [`reports/pseudo_holdout_log.md`](../pseudo_holdout_log.md); tear sheets in [`alphas/`](alphas/).

**How it was run.** `library.run(the 13, window="ph", allow_ph=True, workers=3)` on the daily panel cut at 2021-12-31 (`panel_v6_2021-12-31`), window 2020-01-02 to 2021-12-31; forward returns are cut at 2021-12-31 and nothing dated 2022 or later was read (`ph.guard`). The setup matches the in-sample library: same close, gross exposure 1, industry + style neutral, 5 bps a side plus borrow. Only two half-lives were evaluated:
- the **in-sample headline half-life** (`summary_is.parquet`, chosen in 2012-19 on net Sharpe), frozen and used as the PH headline;
- **h0** (unsmoothed), for reference.

No half-life was chosen on 2020-21, and there were no other variants and no re-tuning.

**In-sample check before the run.** I re-evaluated all 13 in-sample with the same code. Each matches `summary_is.parquet` to 1e-9 and `reports/alpha_library.md` to 2 decimals (gross, net, gross h0, half-life).

**Reading rule (fixed before the PH numbers were seen).** The rule uses the unsmoothed gross Sharpe (h0), the cleanest measure of the signal:
- **held up**: PH ≥ half the in-sample value;
- **faded**: PH positive but below half;
- **flipped**: PH ≤ 0.

The IC and the frozen-half-life Sharpe are shown alongside. Rows are sorted by in-sample h0 gross Sharpe.

## Gross (first)

| alpha | h (IS, frozen) | SR gross IS | **SR gross PH** | PH 2020 | PH 2021 | SR gross h0 IS | SR gross h0 PH | reading |
|---|---|---|---|---|---|---|---|---|
| [ix_retail_oib_1530_5](alphas/ix_retail_oib_1530_5.md) | 20 | 0.69 | **-0.06** | -0.59 | 0.49 | 1.69 | 0.01 | faded |
| [ix_range_shock_e](alphas/ix_range_shock_e.md) | 20 | -0.06 | **0.14** | 0.81 | -0.88 | 1.66 | -0.13 | flipped |
| [ix_retail_oib_1530_1](alphas/ix_retail_oib_1530_1.md) | 20 | 0.93 | **0.35** | -0.41 | 1.11 | 1.64 | 0.80 | faded |
| [ix_trf_chg1_1530](alphas/ix_trf_chg1_1530.md) | 20 | 0.71 | **0.08** | -0.98 | 1.36 | 1.23 | 1.07 | held up |
| [ix_rev_pre_cut](alphas/ix_rev_pre_cut.md) | 20 | 0.43 | **1.31** | 2.09 | 0.45 | 1.15 | 0.61 | held up |
| [ix_retail_oib_1530_20](alphas/ix_retail_oib_1530_20.md) | 10 | 0.44 | **-0.39** | -1.05 | 0.32 | 1.05 | 0.07 | faded |
| [ix_ofi_1530_1](alphas/ix_ofi_1530_1.md) | 20 | 0.38 | **-0.79** | 0.14 | -1.72 | 0.92 | 0.18 | faded |
| [ix_rkurt_e_21](alphas/ix_rkurt_e_21.md) | 20 | 0.85 | **0.20** | 0.18 | 0.22 | 0.90 | -0.24 | flipped |
| [ix_rskew_e_21](alphas/ix_rskew_e_21.md) | 5 | 0.92 | **0.53** | 0.61 | 0.43 | 0.88 | 0.35 | faded |
| [ix_rv_e_21](alphas/ix_rv_e_21.md) | 10 | 0.21 | **-0.44** | -1.54 | 0.63 | 0.40 | -0.20 | flipped |
| [ix_pre_vol_shock5](alphas/ix_pre_vol_shock5.md) | 20 | 0.43 | **-0.01** | 0.30 | -0.51 | 0.39 | -0.32 | flipped |
| [ix_oddlot_lvl](alphas/ix_oddlot_lvl.md) | 0 | 0.37 | **0.03** | 0.60 | -0.58 | 0.37 | 0.03 | faded |
| [ix_vs_pre_cut_shock](alphas/ix_vs_pre_cut_shock.md) | 20 | 0.53 | **0.53** | 1.31 | -0.49 | 0.34 | 1.70 | held up |

## Net, IC, turnover

Net is at 5 bps a side at the frozen half-life. "net h0" is the unsmoothed book. "model" is the name-level cost model at $100M.

| alpha | SR net IS | **SR net PH** | PH 2020 | PH 2021 | SR net h0 PH | SR net model PH | IC x100 IS | IC x100 PH | PH 2020 | PH 2021 | IC t PH | turnover IS | turnover PH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ix_retail_oib_1530_5 | -0.32 | **-0.85** | -1.38 | -0.30 | -3.99 | -1.29 | 0.42 | -0.02 | -0.14 | 0.10 | -0.1 | 7.9% | 9.4% |
| ix_range_shock_e | -1.21 | **-0.46** | 0.32 | -1.69 | -4.93 | -0.84 | 0.66 | -0.01 | 0.92 | -0.95 | -0.0 | 19.5% | 19.0% |
| ix_retail_oib_1530_1 | -0.82 | **-1.03** | -1.80 | -0.27 | -8.73 | -2.05 | 0.43 | 0.28 | 0.31 | 0.25 | 2.1 | 15.8% | 19.2% |
| ix_trf_chg1_1530 | -0.98 | **-0.93** | -1.90 | 0.21 | -5.89 | -1.53 | 0.31 | -0.01 | 0.09 | -0.10 | -0.0 | 16.5% | 15.5% |
| ix_rev_pre_cut | -1.71 | **0.28** | 1.09 | -0.62 | -4.61 | -0.77 | 0.36 | 0.24 | 0.20 | 0.28 | 0.8 | 27.3% | 26.8% |
| ix_retail_oib_1530_20 | -0.40 | **-1.02** | -1.66 | -0.31 | -1.89 | -1.33 | 0.41 | -0.18 | -0.16 | -0.19 | -1.3 | 5.7% | 6.7% |
| ix_ofi_1530_1 | -1.78 | **-1.98** | -1.09 | -2.87 | -8.76 | -2.86 | 0.18 | -0.15 | 0.06 | -0.35 | -0.9 | 19.6% | 18.8% |
| ix_rkurt_e_21 | 0.30 | **-0.21** | -0.21 | -0.20 | -1.65 | -0.39 | 0.27 | -0.18 | -0.12 | -0.25 | -1.1 | 4.6% | 5.2% |
| ix_rskew_e_21 | -0.08 | **0.05** | 0.20 | -0.19 | -0.77 | -0.18 | 0.20 | -0.21 | -0.33 | -0.08 | -0.7 | 9.3% | 9.7% |
| ix_rv_e_21 | -0.24 | **-0.65** | -1.77 | 0.44 | -0.66 | -0.76 | 0.39 | -0.06 | -0.17 | 0.05 | -0.1 | 4.9% | 5.1% |
| ix_pre_vol_shock5 | -0.25 | **-0.51** | -0.13 | -1.16 | -2.74 | -0.76 | 0.30 | 0.52 | 0.80 | 0.24 | 3.0 | 6.2% | 7.3% |
| ix_oddlot_lvl | 0.04 | **-0.17** | 0.40 | -0.77 | -0.17 | -0.25 | 0.72 | 1.14 | 1.34 | 0.94 | 3.0 | 3.3% | 4.2% |
| ix_vs_pre_cut_shock | -0.82 | **-0.22** | 0.65 | -1.37 | -2.44 | -0.65 | 0.20 | 0.47 | 0.54 | 0.40 | 2.9 | 12.9% | 12.7% |
## Reading (neutral; nothing re-tuned)

**Held up (3).**
- `ix_vs_pre_cut_shock` held up best.
  - Gross h0 rose from 0.34 to 1.70, and IC from 0.20 to 0.47 (t 2.9).
  - IC is positive in both years.
  - At the frozen h = 20 it earned all its gross in 2020 (1.31; 2021 −0.49).
- `ix_rev_pre_cut`:
  - h0 fell from 1.15 to 0.61;
  - at h = 20 gross rose from 0.43 to 1.31, the highest net at 5 bps (0.28; `ix_rskew_e_21` is the only other positive one, at 0.05);
  - again mostly 2020 (2.09 gross, 1.09 net; 2021 0.45 gross, −0.62 net);
  - IC is positive in both years (0.20 and 0.28) but not significant (t 0.8).
- `ix_trf_chg1_1530` passes on h0 (1.23 → 1.07), but:
  - its IC is about 0 (0.31 → −0.01);
  - its h = 20 gross is 0.08, with 2020 −0.98 and 2021 1.36.
  - It is the weakest of the three.

**Faded (6).**
- The retail order-imbalance family weakened at every horizon.
  - `ix_retail_oib_1530_1` kept the most: h0 0.80, IC 0.28, t 2.1, positive in both years.
  - `_5` (h0 0.01) and `_20` (0.07, IC −0.18) are close to zero.
- `ix_ofi_1530_1`:
  - h0 0.18;
  - at h = 20, −0.79, all of it in 2021 (−1.72).
- `ix_rskew_e_21`:
  - gross stayed positive in both years (0.53 at h = 5);
  - its IC turned negative (−0.21), so the P&L and the IC disagree.
- `ix_oddlot_lvl` has the opposite disagreement:
  - its IC rose (0.72 → 1.14, t 3.0, positive in both years);
  - its P&L is about 0 (0.03; 2020 +0.60, 2021 −0.58).

**Flipped (4).**
- `ix_range_shock_e`:
  - in-sample it had the strongest IC (0.66) and h0 1.66;
  - on the PH its IC is about 0 (+0.92 in 2020, −0.95 in 2021) and h0 is −0.13.
- `ix_rkurt_e_21` had the best in-sample net (0.30), but its IC is negative in both PH years (h0 −0.24).
- `ix_rv_e_21` is −0.20 at h0.
- `ix_pre_vol_shock5` is −0.32 at h0, although its IC rose to 0.52 (t 3.0), so the P&L and the IC disagree again.

**Patterns.**
- 2020 and 2021 often have opposite signs. That makes two-year averages fragile, and the March 2020 regime weighs heavily in 2020.
- Net at 5 bps is negative for 11 of 13 on the PH, and was negative for the same number in-sample. The ix set is cost-bound in both periods, so the gross columns are the test of the signals.
- The cost model calibrated on 2012-19 is not tuned to 2020 spreads.
