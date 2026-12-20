# FC6 · `sue_streak`: runs of same-sign earnings surprises

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/fu_changes.py` (FC6 section, appended after FC3; FC1 and FC3 code unchanged). 36 expressions, all registered and evaluated on `ex` (31 readings of the thesis, 1 control, 4 diagnostics). Three were run once on `cf`.*

## 1. Mechanism

Investors treat a run of same-sign earnings surprises as if a reversal were due, so they under-react to a surprise that extends a run (Loh and Warachka 2012). The drift should be strong when the latest surprise extends a run and negligible when it starts or breaks one.

**Catalogue form (FC6 a).**
- `L` = the number of consecutive quarters, ending with the current one, whose seasonal EPS surprise has the current one's sign. Capped at 8; a missing quarter or a zero surprise breaks the run.
- Score = `sign(eps_sue) × min(L, 6)/6 × min(|eps_sue|, 3)/3`, held 60 sessions from the release.

**How past surprises are read.** The sign of a past quarter's surprise is `sign(eps_q − eps_q[4])`, not the stored `eps_sue`.
- The two agree on 99.999% of quarters: SUE is `SD4 / sd` with `sd > 0`.
- The stored SUE of quarter q−7 reads q−19 through its 8-quarter sd, past the 16-quarter cap. With the SD4 sign, the run reads at most q−11, the 12-quarter track record (below) reads q−15, and the current `|eps_sue|` reads q−12.

**Timing (decision 1):**
- Every row is dated by the current quarter's own surprise:
  - `eps_sue` or `revenue_sue` at the release (`t_R`): the 8-K if accepted before 15:30, else the next session;
  - the consistency score (FC6 e) at the 10-Q (`t_Q`, the quarter's `assets`).
- **A past quarter counts only if its sign was public by that date.** Otherwise the run stops there.
  - So a late first report never moves a row later (FC3's lesson).
  - In practice no past EPS sign was published after the current release (0 of 712,369 lag cells, 2010-2021).
- **Composites are never dated by one of their inputs.**
  - The EPS and revenue runs (FC6 d, the blends) are laid on the panel separately, each dated by its own release, and combined there.
  - The latest-SUE control and every SUE-based score share the main score's dating.
- Laid with `dx._fn_data.lay`.
- Quarters without a surprise get no row. A first version gave them a NaN row dated by `eps_q`, which hid the older quarter. The truncation check (below) showed that whether such a row existed depended on the surprise published later.

**Leak checks:**
- `leak.check_alpha` reports every FC6 alpha "untestable": the scores come from tables keyed by CIK, and the synthetic ids match none.
- **Seeded checks.** Every laid input (`ctx.get` keys `r2fc6_v_*`, `r2fc6_age_*`) was seeded as a synthetic quarterly step. The same-day, future-rows and 4-year look-back checks then pass for all 36, as does a dense check that freezes every laid value after row t for 28 values of t. This covers the panel side: holds, decay, gates, residuals and blends.
- **Real-data truncation check (frame side).** I rebuilt every FC6 frame from fundamentals rows with `avail` before a cutoff (2013-05, 2015-11, 2018-02, 2020-08 and 2021-11), and compared it with the full-data frame on rows dated before the cutoff.
  - EPS and revenue frames (sue, run, track records): identical, 0 differences.
  - Consistency frame (FC6 e): 4-7 of 28,000-76,000 rows differ.
    - In each, the full data uses fewer past quarters, never a later value.
    - Cause: `lag_join`'s nearest-period match. A 52/53-week fiscal calendar can have two period ends within the tolerance, and one of them was published later.
  - The first build failed this check (the NaN rows above) and was fixed before any evaluation.
  - Scripts: `truncation.py` and `trunc_frame.py` in the scratch folder.
- `tests/test_alpha_lookback_static.py` passes.

**Holdout:** nothing from 2024+ was printed or summarised. Every frame was filtered to period end and availability before 2022 before printing. The event diagnostic dropped events whose 60-session window reached past 2021.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_fc6_sue_streak`. Each cell shows, in order:
- gross Sharpe at the best-gross half-life (h);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (best-gross h);
- IC t (Newey-West);
- daily turnover at the best-gross h;
- net Sharpe at the best-net h.

**Styled** (industry + beta, volatility and size) is the headline; FC6 is not a style thesis. **Plain** is industry only.

| Suffix | What is different · why | Styled | Plain |
|---|---|---|---|
| **Batch 1: the catalogue's variants, the control, the predictions** | | | |
| (main) | catalogue (a): sign × min(L,6)/6 × min(\|SUE\|,3)/3, hold 60 | 0.41 (h0) · 0.41 · 0.20 · 7.2 · 0.072 · −0.13 | 0.29 (h0) · 0.29 · 0.41 · 6.9 · 0.069 · −0.19 |
| `__run` | (b) sign × min(L, 8), no magnitude | 0.37 (h0) · 0.37 · 0.14 · 6.9 · 0.070 · −0.12 | 0.24 (h0) · 0.24 · 0.32 · 6.5 · 0.068 · −0.18 |
| `__rev` | (c) the same on revenue | 0.48 (h0) · 0.48 · 0.21 · 5.9 · 0.071 · 0.26 | 0.30 (h0) · 0.30 · 0.28 · 5.4 · 0.068 · 0.14 |
| `__minrun` | (d) min of the EPS and revenue runs where the signs agree | 0.36 (h0) · 0.36 · 0.07 · 6.9 · 0.072 · 0.02 | 0.23 (h0) · 0.23 · 0.29 · 6.5 · 0.070 · −0.05 |
| `__cons` | (e) share of 8 quarters with revenue and op income both up YoY, at `t_Q` | 0.27 (h5) · 0.13 · 0.07 · 5.7 · 0.037 · −0.07 | 0.18 (h60) · −0.05 · 0.23 · 5.7 · 0.019 · −0.04 |
| `__ctrl_sue` | **control**: the latest EPS SUE alone, clip ±3, hold 60 | 0.41 (h0) · 0.41 · 0.21 · 7.1 · 0.073 · −0.17 | 0.31 (h0) · 0.31 · 0.43 · 6.9 · 0.070 · −0.21 |
| `__l1` | diagnostic: SUE where L = 1 (gated) · catalogue: no drift | −0.17 (h0) · −0.17 · −0.30 · 3.1 · 0.087 · −0.64 | −0.04 (h0) · −0.04 · −0.06 · 3.0 · 0.083 · −0.53 |
| `__l3` | diagnostic: SUE where L ≥ 3 (gated) · catalogue: drift here | 0.43 (h0) · 0.43 · 0.22 · 6.0 · 0.080 · −0.06 | 0.17 (h0) · 0.17 · 0.23 · 5.6 · 0.075 · −0.16 |
| `__l2` | main where L ≥ 2 (gated) | 0.47 (h0) · 0.47 · 0.29 · 6.9 · 0.076 · −0.08 | 0.30 (h0) · 0.30 · 0.44 · 6.7 · 0.072 · −0.10 |
| `__xsue` | main ⟂ rank of the latest SUE · does the run add? | 0.20 (h10) · 0.04 · 0.20 · 0.5 · 0.035 · −0.43 | 0.06 (h10) · −0.13 · 0.09 · 0.6 · 0.034 · −0.51 |
| `__frac` | track record: share of 8 quarters with a positive surprise − 0.5 | 0.52 (h60) · 0.42 · 0.38 · 6.3 · 0.020 · 0.15 | 0.28 (h60) · 0.13 · 0.33 · 6.0 · 0.019 · 0.01 |
| `__decay` | main, linear decay over 60 sessions | 0.54 (h0) · 0.54 · 0.40 · 7.3 · 0.076 · −0.12 | 0.40 (h0) · 0.40 · 0.57 · 7.0 · 0.073 · −0.12 |
| **Batch 2: sides, holding, sizing, the track record** | | | |
| `__pos` | main, negative surprises at 0 · the short side lost | 0.46 (h0) · 0.46 · 0.26 · 6.6 · 0.070 · −0.13 | 0.34 (h0) · 0.34 · 0.43 · 6.1 · 0.068 · −0.17 |
| `__posl` | diagnostic: main among positive surprises (gated) | 0.36 (h0) · 0.36 · 0.19 · 5.9 · 0.077 · −0.38 | 0.19 (h0) · 0.19 · 0.19 · 5.8 · 0.074 · −0.41 |
| `__negl` | diagnostic: main among negative surprises (gated) | 0.13 (h0) · 0.13 · 0.08 · 2.8 · 0.083 · −0.41 | 0.12 (h0) · 0.12 · 0.24 · 3.4 · 0.079 · −0.32 |
| `__h20` | main held 20 | 0.61 (h10) · 0.31 · 0.53 · 4.8 · 0.157 · −0.07 | 0.43 (h5) · 0.38 · 0.54 · 5.6 · 0.200 · −0.14 |
| `__h120` | main held 120 | 0.30 (h0) · 0.30 · 0.04 · 6.8 · 0.041 · −0.12 | 0.21 (h0) · 0.21 · 0.30 · 6.6 · 0.038 · −0.11 |
| `__vs` | main, inverse-vol sizing | 0.58 (h0) · 0.58 · 0.43 · 7.2 · 0.076 · −0.15 | 0.40 (h0) · 0.40 · 0.56 · 6.9 · 0.074 · −0.19 |
| `__frac12` | track record over 12 quarters (≥ 9), hold 60 | 0.69 (h60) · 0.68 · 0.57 · 7.5 · 0.020 · 0.30 | 0.43 (h60) · 0.33 · 0.52 · 7.1 · 0.019 · 0.18 |
| `__frac_state` | `__frac`, no hold | 0.59 (h60) · 0.47 · 0.45 · 6.8 · 0.020 · 0.22 | 0.33 (h60) · 0.20 · 0.39 · 6.3 · 0.019 · 0.06 |
| `__frac_vs` | `__frac`, inverse-vol sizing | 0.72 (h60) · 0.63 · 0.61 · 6.3 · 0.024 · 0.24 | 0.35 (h60) · 0.25 · 0.44 · 6.0 · 0.024 · 0.04 |
| `__rfrac` | revenue track record, 8 quarters | 0.35 (h2) · 0.34 · 0.06 · 5.4 · 0.040 · 0.09 | 0.25 (h60) · 0.20 · 0.19 · 5.1 · 0.019 · 0.06 |
| `__blend_er` | mean rank of the EPS and revenue streak scores | 0.56 (h0) · 0.56 · 0.37 · 7.5 · 0.071 · 0.17 | 0.38 (h0) · 0.38 · 0.48 · 7.1 · 0.069 · 0.06 |
| **Batch 3: around the 12-quarter track record** | | | |
| `__frac12_vs` | `__frac12`, inverse-vol sizing | 1.03 (h0) · 1.03 · 0.91 · 7.5 · 0.072 · 0.48 | 0.55 (h60) · 0.51 · 0.65 · 7.1 · 0.024 · 0.24 |
| `__frac12_xsue` | `__frac12` ⟂ rank of the latest SUE | 0.69 (h60) · 0.60 · 0.63 · 5.6 · 0.021 · 0.29 | 0.46 (h60) · 0.26 · 0.54 · 5.8 · 0.020 · 0.18 |
| `__frac12_state` | `__frac12`, no hold | 0.73 (h60) · 0.70 · 0.62 · 7.8 · 0.020 · 0.35 | 0.47 (h60) · 0.38 · 0.56 · 7.3 · 0.019 · 0.21 |
| `__frac12_sg` | `__frac12` + 0.5 × sign(SUE): a run that need not be unbroken | 0.50 (h60) · 0.47 · 0.31 · 8.0 · 0.024 · 0.15 | 0.30 (h0) · 0.30 · 0.38 · 7.4 · 0.069 · 0.04 |
| `__frac10` | track record over 10 quarters (≥ 8) | 0.68 (h0) · 0.68 · 0.51 · 7.1 · 0.068 · 0.27 | 0.35 (h60) · 0.27 · 0.43 · 6.6 · 0.020 · 0.09 |
| `__wsum12` | recency-weighted mean sign over 12 quarters | 0.54 (h60) · 0.53 · 0.37 · 6.9 · 0.021 · 0.17 | 0.25 (h60) · 0.23 · 0.32 · 6.4 · 0.020 · 0.00 |
| **Batch 4: levers combined, controls, blends** | | | |
| **`__frac12_state_vs`** | **`__frac12`, no hold, inverse-vol sizing** | **1.00 (h60) · 0.99 · 0.92 · 7.8 · 0.024 · 0.51** | 0.57 (h60) · 0.51 · 0.68 · 7.3 · 0.023 · 0.27 |
| `__frac12_xroa` | `__frac12_state` ⟂ rank of ROA | 0.61 (h60) · 0.58 · 0.41 · 5.9 · 0.020 · 0.23 | 0.74 (h60) · 0.64 · 0.63 · 6.2 · 0.019 · 0.42 |
| `__rfrac12` | revenue track record, 12 quarters, state | 0.55 (h0) · 0.55 · 0.33 · 5.6 · 0.024 · 0.31 | 0.44 (h20) · 0.42 · 0.45 · 5.7 · 0.019 · 0.26 |
| `__blend_fs` | mean rank of the 12-quarter track record (state) and the main streak score | 0.73 (h0) · 0.73 · 0.58 · 8.9 · 0.049 · 0.22 | 0.45 (h0) · 0.45 · 0.61 · 7.9 · 0.046 · 0.10 |
| `__frac12_er` | mean rank of the EPS and revenue 12-quarter track records | 0.76 (h60) · 0.73 · 0.62 · 7.7 · 0.020 · 0.46 | 0.54 (h60) · 0.46 · 0.62 · 7.5 · 0.019 · 0.32 |
| **Batch 5: plateau of the main's length** | | | |
| `__frac10_state_vs` | 10 quarters, state, inverse-vol | 0.93 (h60) · 0.86 · 0.85 · 7.3 · 0.024 · 0.43 | 0.47 (h60) · 0.38 · 0.57 · 6.7 · 0.024 · 0.16 |
| `__frac_state_vs` | 8 quarters, state, inverse-vol | 0.78 (h60) · 0.67 · 0.67 · 6.8 · 0.024 · 0.29 | 0.39 (h60) · 0.29 · 0.48 · 6.3 · 0.023 · 0.07 |

## 3. What I learned

1. **The catalogue's score is the latest SUE.**
   - The main score and the latest-SUE control earn the same: 0.41 at h0, residual 0.20 / 0.21, IC t 7.2 / 7.1.
   - Their daily P&L is 0.99 correlated (h0 and h60).
   - Their cross-sectional ranks correlate 0.79, because the score is signed by the SUE.
   - After a fit on the SUE's rank, the run is left with IC t 0.5 (`__xsue`).
   - Every catalogue variant (b-d) is within 0.36-0.48, and all are fast h0 books.
2. **The catalogue's interaction prediction holds.** Drift is concentrated where the run is long:
   - The SUE where L = 1 loses (`__l1` −0.17; −0.52 to −0.60 at h2-h10).
   - The SUE where L ≥ 3 earns 0.43 (`__l3`).
   - The main score gated to L ≥ 2 earns 0.47 (`__l2`).
   - So a surprise that starts or breaks a run does not drift. But a rank book cannot use this much: the L = 1 names are a third of events, and dropping them only lifts 0.41 to 0.47.
3. **The streak books earn on the long side only.**
   - Main: long side Sharpe 0.86, short −0.26.
   - Keeping only positive surprises helps a little (`__pos` 0.46).
   - Among negative surprises, longer runs and bigger misses lag only slightly (`__negl` 0.13).
   - In the raw event table (equal-weighted, market-adjusted, 60 sessions), negative runs of 4-5 quarters even rose (+67 to +105 bps). Long bad-news runs do not keep drifting down.
4. **The edge of the release-day books sits in the first days.**
   - Gross falls from 0.41 at h0 to 0.09 at h5. Smoothing delays entry past the drift.
   - Holding longer dilutes it (`__h120` 0.30). A 20-session hold with h10 smoothing earns 0.61, at turnover 0.16.
   - Linear decay helps (`__decay` 0.54), as in FC1.
5. **The turning point: the track record, not the run.**
   - The share of the last 8 quarters with a positive surprise (`__frac`) earns 0.52, rising with the half-life (h0 0.42 to h60 0.52). Its momentum beta is 0.09 (main 0.28).
   - Lengthening the record helps steadily: 8 / 10 / 12 quarters earn 0.52 / 0.68 / 0.69 held, and 0.78 / 0.93 / 1.00 as state books sized by volatility.
   - Twelve is the longest record the 16-quarter cap allows: the sign of q−11 reads q−15.
   - Weighting recent quarters more hurts (`__wsum12` 0.54 vs 0.69).
   - Reading: a long record of beating last year's quarter is a slow firm trait, a steady earnings grower. It is not fresh news.
   - The thesis's "investors expect reversal" fits it better as a record than as an unbroken run. An unbroken run is fragile: one flat quarter resets it.
6. **The track record is not the latest SUE.**
   - After a fit on the SUE's rank it keeps 0.69 at h60 (`__frac12_xsue`). Its IC t falls only from 7.5 to 5.6.
   - P&L correlation with the SUE control is 0.42 (`__frac12`) and 0.41 for the main (h0 and h60).
   - Adding the current sign back (`__frac12_sg`, an unbroken-or-not run) drops it to 0.50. The current sign pulls the book toward the SUE.
7. **Two levers lift it: no hold, and volatility sizing.**
   - State (no 60-session hold): 0.69 → 0.73. The hold made names drop out for a few days before each release, which only added churn.
   - Inverse-vol sizing: 0.69 → 1.03 (h0), and 0.73 → 1.00 for the state book.
   - The plain version gains less (0.47 → 0.57). The styled-plain gap (1.00 vs 0.57) says the raw record carries a beta, volatility or size tilt that costs money; the styled neutralisation removes it. I did not split which style it is.
8. **It is partly profitability, but not only.**
   - P&L correlation of `__frac12` with: FC3's ROA control 0.37; FQ2's cash profitability (`__cfo_vs`) 0.36; FC3's breadth 0.33; FC1's `__acc2` 0.10.
   - EA2's usual consensus surprise (`__ez12_own63_vs`, "always beats consensus") 0.38. This is the closest relative: a consensus-free version of the same habit.
   - After a fit on the rank of ROA, the record keeps 0.61 styled and 0.74 plain (`__frac12_xroa`).
9. **Revenue and the 10-Q lines add little.**
   - The revenue run is a growth and momentum tilt: `__rev` 0.48, momentum beta 0.50, growth correlation 0.58, residual 0.21.
   - The revenue track record earns 0.35 (8 quarters) and 0.55 (12).
   - The EPS + revenue record blend (`__frac12_er`) earns 0.76 against 0.73 for EPS alone (state, unsized).
   - The catalogue's consistency (e), revenue and operating income up together at `t_Q`, earns 0.27.

## 4. Robustness of the main (`__frac12_state_vs`)

- **Parameters:** a plateau in the record length (8 / 10 / 12 quarters: 0.78 / 0.93 / 1.00), and it holds with or without the hold (0.69-1.03) and sizing (0.73-1.00).
- **Half-lives:** 0.92-1.00 at every half-life (h0 0.99). The IC barely decays: 0.0062 at lag 1, 0.0058 at lag 12.
- **Eras** (styled gross, h60): 0.88 (2012-14) / 1.10 (2015-19) / 1.00 (2020-21); at h0 0.95 / 1.13 / 0.85. No decline, unlike FC1 and the SUE.
- **Years:** 9 of 10 positive at h60 (2016 −0.35).
- **Neutralisation:** plain 0.57 (residual 0.68); styled-plain P&L correlation 0.72.
- **Sides:** both positive (long 0.57, short 0.19).
- **Size:** positive in all three liquidity terciles (low 0.36, mid 0.86, high 0.41); IC 0.0065 / 0.0070 / 0.0054.
- **Concentration:**
  - Top 1% of name-days give 11% of absolute P&L, the top 10 names 20%.
  - Returns clipped at ±30% give 1.07.
  - Largest name-days: AIMT +172% on 2020-08-31 (takeover, short side) and early-2012 large caps, where coverage is thin and weights larger. None is flagged suspect.
- **Factors:** momentum beta 0.07, R² 0.07 against momentum and reversal. The score uses no returns, so no 21-day reversal control was needed.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · residual · IC t · net | Plain: gross (h) · h0 · residual · net | By year (styled, best-gross h; h0) | Half-lives (styled, h0 → h60) |
|---|---|---|---|---|
| `__frac12_state_vs` (main) | 0.69 (h60) · 0.44 · 0.65 · 2.3 · 0.33 | 0.50 (h60) · 0.36 · 0.52 · 0.27 | 2022 0.56 / 0.39; 2023 0.83 / 0.51 | 0.44 / 0.46 / 0.47 / 0.48 / 0.52 / 0.62 / 0.69 |
| `__frac12_er` | 0.22 (h60) · −0.06 · 0.22 · 1.2 · −0.03 | 0.30 (h60) · 0.08 · 0.25 · 0.09 | 2022 −0.11 / −0.33; 2023 0.69 / 0.34 | −0.06 … 0.22 |
| `__blend_fs` | 0.37 (h60) · 0.18 · 0.28 · 2.2 · 0.12 | 0.39 (h60) · 0.26 · 0.37 · 0.24 | 2022 0.46 / 0.87; 2023 0.27 / −0.70 | 0.18 … 0.37 |

- The main keeps its sign in both years, both versions and at every half-life, and is net positive. It is weaker than on `ex` (0.69 vs 1.00).
- Adding revenue hurts on `cf`: `__frac12_er` loses in 2022.
- The blend's release-day part (h0) swings: 2022 +0.87, 2023 −0.70. That fits EA1's finding that the surprise drift went flat in 2022-2023. The blend earns on the short side only on `cf`.

## 6. Recommendation

**Main: `r2_fc6_sue_streak__frac12_state_vs`.**
- Score: the share of the last 12 quarters whose EPS beat the same quarter a year earlier (seasonal surprise > 0; at least 9 quarters public by the release), minus 0.5.
- Updated at each release and kept until the next one replaces it. Ranked, sized by inverse volatility, styled neutralisation.
- `ex`: gross 1.00 at h60, 0.99 at h0; residual 0.92; IC t 7.8; net 0.51. Plain 0.57.
- `cf`: 0.69 (h0 0.44), plain 0.50.
- P&L correlation (ex, gross h0 / h60): with the latest-SUE control 0.41 / 0.41; with EA1's main (`r2_ea1_surp_firmz__own63_vs`) 0.23 / 0.27; with the catalogue's streak score 0.47 / 0.46.
- It is the thesis read as a track record of same-sign surprises rather than an unbroken run.

**Runners-up (run on `cf`):**
- `__frac12_er`: the EPS and revenue track records blended. `ex` 0.76, net 0.46; `cf` 0.22.
- `__blend_fs`: the track record plus the release-day streak score. `ex` 0.73 at h0, IC t 8.9; `cf` 0.37.

**The catalogue's own expression** (`r2_fc6_sue_streak`, 0.41) is kept as the reference. It is the latest SUE in disguise (P&L correlation 0.99 with `__ctrl_sue`; 0.43 / 0.49 with EA1's main at h0 / h60). Its best forms are `__vs` (0.58), `__decay` (0.54) and `__l2` (0.47).

**Expressions tried:** 36, all kept in the registry. Five are a control or diagnostics, not trading ideas: `__ctrl_sue`, `__l1`, `__l3`, `__posl`, `__negl`.

**For the user to judge:**
- **Thesis or trait.** Whether the main belongs to FC6 or is a quality trait ("steady earnings grower"). It is 0.37 P&L-correlated with ROA and with EA2's habit score, and survives a fit on ROA (0.61 / plain 0.74).
- **The 16-quarter cap binds.** The record improves at every step up to 12 quarters, the longest the cap allows. The record is the main's whole score, so the cap may be leaving edge unused.
- **Levers on net:** turnover is 2.4% a day; the state book trades only at releases. The h60 net of 0.51 is already after costs.

## 7. Harness gaps or data problems

- **The leak gate cannot test CIK-keyed alphas.** It reports them "untestable", as for FC1, FC3, FQ2 and EA1. The seeded panel-side check is mostly mechanical for alphas like these. The check that found a real problem was the frame truncation (rebuild from rows public before a cutoff and compare). A shared helper that runs it for any `dx._fn_data` frame builder would cover the fundamentals theses properly.
- **`lag_join`'s nearest match is not point in time.** Where two period ends fall within the tolerance (52/53-week calendars), a period published later can be chosen. Here it touched 4-7 rows of the consistency frame, always toward fewer quarters. A version that only matches periods public by the row's own date would close it.
- **Line endings.** `fu_changes.py` is CRLF in the checkout. `sed -i` (Git Bash) silently rewrote it to LF once. I restored CRLF at once; git saw only my additions throughout. Edit through Python or the Edit tool.
- **The P&L file's `gross_best` column is at the best-net half-life**, not the best-gross one. Era Sharpes must take `gross_h{halflife_gross}`.

## Point-in-time fix (2026-12-19)

**What was wrong.** The consistency frame (`__cons`) dated a quarter at its assets' `avail`, or by its revenue and operating income where assets were missing. Assets first published later moved such a row later (1-3 rows at 2 of 5 cutoffs).

**The fix:** a quarter without assets has no row (186 of 92,763 rows), so every row is dated at its 10-Q's assets. 0 truncation differences at 33 cutoffs. The EPS and revenue frames (the main and the other expressions) were clean and are unchanged.

**Re-run:** pending, on `ex` after the panel rebuild (coordinator; list in scratch `fixes/fq_rerun.md`). The `cf` result above predates the fix.
