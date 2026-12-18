# EA1 · `surp_firmz`: consensus surprise scaled by the firm's own surprise history

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/earnings.py`. 29 expressions, all registered and evaluated on `ex`. Three were also run once on `cf`. Benzinga data is under an individual licence: only numeric fields are read, and nothing from the records is quoted here.*

## 1. Mechanism

A two-cent beat is news for a firm that always lands on consensus. For a firm whose surprises swing widely, it is noise. The score divides the consensus surprise by the firm's own surprise volatility, which measures how unusual the news is. If investors under-react to unusual news, the price should drift after the release in the direction of the scaled surprise.

**Construction** (catalogue S1, S4, S5):
- **Release table.** Benzinga releases (Q1-Q4, mapped to a security).
- **Known session `a`:**
  - from 2015, if the release time is known: `known_best`;
  - otherwise: the `known` session of an 8-K item 2.02 accepted within one calendar day of the release date. The 8-Ks come from the current filing index, joined through the security's CIKs, so the smaller half is covered.
  - otherwise: Benzinga's `known`.
  - Rows are dropped when `a` is before the release date or more than 3 sessions after it. One row is kept per security × fiscal quarter (the earliest).
- **Surprise.** `SP` = (actual − consensus EPS, `_raw` share basis) / close[a−1], clipped at ±0.10.
- **Scaled surprise.** `SZ` = SP / max(std of the previous 8 SP, 0.0005), clipped at ±6. The std needs at least 4 previous SP.
- **Fallback scale.** Where a firm has fewer than 4 previous SP, the scale is the median of that std over all releases in the trailing 252 sessions.
  - **Deviation from the catalogue:** where no release in the trailing year has 4 previous surprises, the median is taken over stds with at least 2. This applies to 2012 and early 2013, because the table starts in 2011.
  - Without it, 2012 had no scores at all.
- **Holding (catalogue S5).** `DECAY(SZ, a, 42)`. A new release replaces the old one; a release with no consensus ends it.
  - The score is NaN where no release is live, and on every name on days with fewer than 30 live names.
  - All alphas are `gated=True`, so names without a live release get a neutral score.

**Timing:**
- Row `a` uses the release (public by 15:30 of `a`), the close of `a−1` and, in the reaction variants, the 15:30 snapshot of `a`.
- Close-based panels (`vol63`, liquidity rank) are delayed one session.
- Dating check: the mean absolute abnormal return over releases peaks at row `a`. It is 5.6% at `a`, against 1.8% at `a−1` and 2.4% at `a+1`. The release is therefore known at `a` and not earlier, and the position taken at the close of `a` misses the first reaction, as intended.

**Look-back (decision 12):**
- A score reads its release at most 62 sessions back.
- The 8-release std reads earlier releases whose price row is at most 690 sessions before the release; the 12-release std reads up to 944.
- The fallback median spans 251 more sessions.
- The longest chain is 1,003 sessions, inside the cap.

**Leak checks:**
- `leak.check_alpha` reports every EA1 alpha as "untestable on synthetic data": the release table is read from disk against synthetic ids.
- I therefore ran the same-day, future-rows and look-back checks myself. I seeded the laid release arrays (`ctx.get` keys `r2ea1_ev_*`) as synthetic events every 22 sessions, the way FQ2 did. All 29 pass; for `__conf` the look-back check needed 90 synthetic names so that 30 were live.
- This covers the panel-side code: the decay and hold, the 15:30 reaction, the liquidity subsets, the SUE change detection, the blends and the residualisation.
- The release side is dated by construction (above).
- `tests/test_alpha_lookback_static.py` passes.

**Holdout:** no 2024+ row was printed. Every release frame was filtered to release dates on or before the panel end (2023-12-29) before it was summarised. One profiling script printed only the total row counts of the SEC filing index (all years, no values). The release table's `fiscal_year` reaches 2024 only as a label: those are non-calendar fiscal years reported in 2023.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_ea1_surp_firmz`. Each version's cells show:
- gross Sharpe at the best-gross half-life (h);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (at the best-gross h);
- IC t (Newey-West);
- event IC t (the IC over live names);
- daily turnover at the best-net h;
- net Sharpe.

**Styled** (industry + beta, volatility and size) is the headline; EA1 is not a style thesis. **Plain** is industry only. The best gross half-life is h60 unless marked.

| Suffix | What is different | Why | Styled: gross (h) · h0 · resid · IC t · ev IC t · TO · net | Plain: same |
|---|---|---|---|---|
| (none) | catalogue (a): SZ, DECAY 42 | the catalogue's form | 0.33 · 0.12 · 0.26 · 4.5 · 4.2 · 0.029 · −0.06 | 0.37 · 0.15 · 0.53 · 4.5 · 4.8 · 0.028 · 0.11 |
| `__hold21` | (b) HOLD 21 | timing | 0.29 · −0.18 · 0.24 · 4.2 · 3.2 · 0.032 · −0.11 | 0.29 · −0.20 · 0.44 · 3.9 · 3.4 · 0.031 · 0.02 |
| `__hold63` | (c) HOLD 63 | timing | 0.37 · 0.01 · 0.33 · 5.4 · 4.4 · 0.026 · 0.00 | 0.40 · 0.06 · 0.57 · 5.3 · 4.9 · 0.025 · 0.16 |
| `__d63` | DECAY 63 | slower, after hold63 | 0.38 · −0.14 · 0.33 · 3.8 · 3.2 · 0.027 · 0.01 | 0.40 · −0.05 · 0.57 · 4.1 · 3.9 · 0.026 · 0.15 |
| `__cap2` | (d) SZ capped at ±2, z-scored | the catalogue's expected best; caps one-offs | 0.29 · 0.15 · 0.22 · 2.7 · 3.0 · 0.030 · −0.02 | 0.32 · 0.10 · 0.44 · 3.0 · 3.9 · 0.029 · 0.10 |
| `__z` | z instead of rank | does magnitude matter? | 0.31 · 0.15 · 0.26 · 2.7 · 2.8 · 0.030 · 0.01 | 0.34 · 0.10 · 0.46 · 3.0 · 3.8 · 0.029 · 0.13 |
| `__q12` | (e) std over 12 surprises | plateau over the scale | 0.28 · 0.11 · 0.22 · 4.3 · 4.0 · 0.029 · −0.10 | 0.34 · 0.15 · 0.51 · 4.3 · 4.7 · 0.028 · 0.08 |
| `__shrink` | std shrunk toward the trailing median (4 pseudo-obs.) | 2-7% of SZ hit ±6 from tiny own stds | 0.17 · 0.03 · 0.09 · 4.0 · 3.6 · 0.029 · −0.21 | 0.35 · 0.18 · 0.47 · 4.0 · 4.2 · 0.028 · 0.05 |
| `__own` | only releases with their own scale (≥ 4 previous) | where the firm scaling is real (not the fallback) | 0.43 · 0.04 · 0.38 · 4.2 · 4.2 · 0.025 · 0.07 | 0.34 · 0.04 · 0.51 · 4.2 · 4.7 · 0.025 · 0.09 |
| `__vs` | inverse-volatility sizing | sizing | 0.41 · 0.28 · 0.33 · 4.5 · 4.2 · 0.032 · −0.07 | 0.47 · 0.33 · 0.62 · 4.5 · 4.8 · 0.031 · 0.11 |
| `__hold63_vs` | HOLD 63 + vol sizing | two levers that helped | 0.42 · 0.15 · 0.37 · 5.4 · 4.4 · 0.029 · −0.04 | 0.45 · 0.19 · 0.62 · 5.3 · 4.9 · 0.029 · 0.14 |
| **`__own63_vs`** | own scale + HOLD 63 + vol sizing | the three levers together | **0.55** · **0.36** · **0.51** · 5.0 · 4.7 · 0.026 · **0.11** | 0.41 · 0.27 · 0.59 · 5.0 · 5.0 · 0.026 · 0.12 |
| `__ctrl_sp` | price-scaled SP (old `dx_ea_cons_surprise`), h0 best | the benchmark the thesis must beat | 0.03 (h0) · 0.03 · 0.01 · 2.9 · 2.7 · 0.030 · −0.39 | 0.35 (h0) · 0.35 · 0.40 · 2.8 · 3.0 · 0.029 · −0.00 |
| `__sign` | beat / meet / miss only | does magnitude carry anything? | 0.20 · −0.06 · −0.00 · 2.4 · 2.2 · 0.030 · −0.17 | 0.31 · 0.11 · 0.39 · 2.8 · 3.0 · 0.030 · 0.02 |
| `__ctrl_sue` | SEC `eps_sue`, DECAY 42 from its change, h0 best | decision 2's consensus-free pair | 0.72 (h0) · 0.72 · 0.66 · 6.5 · 6.7 · 0.027 · −0.14 | 0.56 (h0) · 0.56 · 0.74 · 6.3 · 6.8 · 0.026 · −0.20 |
| `__sue_same` | `eps_sue` on exactly the main score's live names, h0 best | is SUE's lead the measure or the sample? | 0.55 (h0) · 0.55 · 0.45 · 5.9 · 5.9 · 0.028 · −0.16 | 0.35 (h0) · 0.35 · 0.45 · 5.7 · 5.9 · 0.028 · −0.25 |
| `__ctrl_ear` | 15:30 reaction (close a−1 → 15:30 a, industry-adj., / σ63), h0 styled | decision 2's reaction pair | 0.48 (h0) · 0.48 · 0.48 · 4.3 · 4.0 · 0.031 · −0.07 | 0.42 · 0.38 · 0.50 · 4.5 · 4.0 · 0.030 · 0.10 |
| `__blend_ear` | mean rank of SZ and the reaction, h0 styled | two readings of the same news | 0.22 (h0) · 0.22 · 0.18 · 5.1 · 4.5 · 0.029 · −0.16 | 0.33 · 0.22 · 0.46 · 5.2 · 4.8 · 0.029 · 0.06 |
| `__blend_sue` | mean rank of SZ and SUE, h0 styled | consensus + SEC surprise | 0.20 (h0) · 0.20 · 0.06 · 5.4 · 4.2 · 0.028 · −0.11 | 0.08 · 0.06 · 0.17 · 5.2 · 4.5 · 0.028 · −0.15 |
| `__conf` | SZ where the reaction has its sign | under-reaction with agreement | 0.33 · 0.04 · 0.25 · 4.6 · 4.2 · 0.029 · 0.00 | 0.32 · −0.06 · 0.46 · 4.9 · 4.4 · 0.028 · 0.07 |
| `__xear` | SZ ⟂ the reaction (cross-sectional OLS) | the part the first reaction did not price | 0.39 · −0.03 · 0.41 · 3.4 · 3.0 · 0.028 · −0.01 | 0.36 · 0.01 · 0.53 · 3.8 · 3.9 · 0.027 · 0.08 |
| `__beats` | SZ among beats only, h0 styled | short side loses (see 3) | 0.48 (h0) · 0.48 · 0.65 · 1.1 · 0.9 · 0.029 · 0.06 | 0.61 · 0.56 · 0.80 · 1.0 · 0.7 · 0.028 · 0.30 |
| `__misses` | SZ among misses only | same | 0.22 · −0.40 · 0.07 · 2.4 · 1.5 · 0.033 · −0.04 | 0.00 · −0.60 · −0.02 · 2.4 · 1.8 · 0.030 · −0.20 |
| `__small` | less liquid half (fixed at the release) | catalogue: stronger in ranks 1,001-2,000 | 0.37 · −0.03 · 0.27 · 1.9 · 2.2 · 0.029 · 0.06 | 0.34 · −0.14 · 0.43 · 2.2 · 2.9 · 0.028 · 0.08 |
| `__large` | more liquid half, h0 best | complement | 0.33 (h0) · 0.33 · 0.34 · 4.5 · 3.4 · 0.027 · −0.07 | 0.24 (h0) · 0.24 · 0.35 · 4.3 · 3.8 · 0.027 · −0.09 |
| `__norev` | releases with no revenue consensus, h0 best | catalogue: stronger there | 0.29 (h0) · 0.29 · 0.33 · 1.7 · 1.1 · 0.116 · 0.14 | 0.15 (h0) · 0.15 · 0.18 · 1.2 · 1.3 · 0.115 · 0.02 |
| `__rev` | releases with a revenue consensus | complement | 0.32 · 0.09 · 0.25 · 4.4 · 4.0 · 0.028 · −0.06 | 0.36 · 0.11 · 0.52 · 4.4 · 4.7 · 0.027 · 0.10 |
| `__ed30` | DIAGNOSTIC: records edited ≤ 30 days after the release | decision 2 | 0.31 · −0.03 · 0.27 · 2.7 · 2.6 · 0.029 · −0.05 | 0.25 · 0.01 · 0.42 · 3.1 · 3.3 · 0.028 · −0.01 |
| `__edlate` | DIAGNOSTIC: records edited > 2 years after | decision 2 | 0.61 (h2) · 0.47 · 0.58 · 4.3 · 4.5 · 0.031 · 0.39 | 0.70 · 0.69 · 0.77 · 5.0 · 4.9 · 0.027 · 0.56 |

`__ed30` and `__edlate` filter on `updated_after_days`, which is known only today. They are diagnostics, not tradable alphas (decision 2).

## 3. What I learned

1. **The catalogue form is weak but real.**
   - IC t 4.5, flat from lag 1 to lag 20 (0.0029 down to 0.0018): a slow signal.
   - Its gross Sharpe is only 0.12 unsmoothed and 0.33 at h60.
   - By year it swings: styled h0 gross is +2.8 in 2013, +2.4 in 2015, +2.3 in 2021, and −2.2 in 2019, −1.8 in 2020.
   - Longer holding helps: HOLD 21 < DECAY 42 < HOLD 63 ≈ DECAY 63. HOLD 21 is negative at h0 (−0.18), so the drift is not in the first weeks.
2. **The firm scaling does what the thesis says, in the styled version.**
   - SZ 0.33 against the price-scaled SP at 0.03 styled; in plain the two tie (0.37 vs 0.35).
   - The P&L correlation of SZ and SP is 0.90 at h0. The scaling removes the price-scaled surprise's style exposure (low price, high volatility) rather than adding much new ranking.
   - The scaling helps where it is the firm's own: `__own` 0.43 (dropping the fallback-scaled releases).
   - Shrinking the own std toward the cross-section hurts (`__shrink` 0.17). Capping (`__cap2`) and z-scoring change little.
   - The 12-release scale is no better (0.28).
3. **The short side loses money.**
   - At h0 the long side has Sharpe 0.69 and the short side −0.52.
   - Among beats alone, ranking by SZ earns 0.48 / plain 0.61 (but IC t only 1.1). Among misses alone, it loses at h0 (−0.40 / −0.60).
   - Big misses bounce, or at least do not drift down beyond what the neutraliser removes. This is EA12's good/bad-news asymmetry, the opposite of the short-sale-constraint story, and EA12 may be the place to exploit it.
4. **The catalogue's conditioning predictions fail.**
   - The less liquid half is weaker: event IC t 2.2 against 3.4; h0 −0.03 against 0.33.
   - IC rises with liquidity: low / mid / high tercile 0.0010 / 0.0030 / 0.0049.
   - Releases with no revenue consensus are too few to read: about 12% of releases, so on many days fewer than 30 are live, and turnover is 0.12.
5. **The consensus-free pairs (decision 2) beat the consensus surprise.**
   - SEC `eps_sue` reaches 0.72 at h0 (IC t 6.5). On exactly the main score's names it still reaches 0.55 (`__sue_same`), so its lead is mostly the measure, not the sample.
   - The 15:30 reaction reaches 0.48.
   - SZ's P&L correlates only about 0.4 with either.
   - Blending SZ with either pair is worse than the pair alone (0.20-0.22). In a rank blend, the consensus surprise dilutes a stronger signal.
6. **Decision 2: the edge holds on promptly edited records, but late-edited records are stronger.**
   - On records last edited within 30 days of the release, the h60 gross Sharpe over 2015-2021 is 0.49, against 0.58 for all records. Its IC tracks the main's year by year from 2015 (2015 5.5e-3 vs 6.9e-3; 2021 6.6e-3 vs 8.5e-3).
   - Before 2015 few records were edited promptly (most 2012-2014 records were bulk-edited later), so `__ed30` there is noise.
   - However, records edited more than two years later earn more (0.61 / 0.70), notably in 2014 and 2020 (h0 +2.75 and +1.64, where `__ed30` has −0.46 and −1.82).
   - The edge is not "mostly from late-edited records": the promptly edited records carry most of it from 2015. But part of the full-sample result may come from values rewritten after the fact. See section 6.
7. **The reaction variants are not 1-month reversal.**
   - The P&L correlation with a 21-session reversal book (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`, h0) is −0.13 for the main, −0.15 for `__own63_vs`, −0.31 for `__ctrl_ear`, 0.00 for `__xear` and −0.20 for `__conf`.
   - The 5-day reversal betas are about −0.03 and the momentum betas 0.1-0.2.
   - `__xear` (SZ ⟂ reaction) keeps 0.39 / resid 0.41, so most of SZ's edge is not the first-day reaction continuing.
8. **The three helpful levers add up.** Own scale, a 63-session hold and inverse-volatility sizing together give `__own63_vs` 0.55 at h60 and 0.36 at h0, residual 0.51 and net +0.11.

## 4. Robustness of the chosen ones

**`__own63_vs`:**
- **Plateau:**
  - `__hold63_vs` 0.42 (P&L correlation 0.81);
  - `__own` 0.43;
  - `__vs` 0.41;
  - half-lives h0 / h20 / h40 / h60: 0.36 / 0.33 / 0.48 / 0.55 (a dip at h2-h10: 0.17-0.22).
- **By era (styled gross, h0 / h60):** 2012-14 −0.05 / −0.13; 2015-19 0.31 / 0.47; 2020-21 0.84 / 1.34. It works from 2015, not only in 2013-2014 (the catalogue's doubt condition). It is dead in 2012-2014, where 8-release histories are thin.
- **Sides (h60):** long Sharpe 0.60, short −0.14.
- **Concentration:** top 1% of name-days give 12% of absolute P&L; clipped at ±30% the Sharpe is unchanged (0.56).
- **Size:** IC by liquidity tercile 0.0017 / 0.0032 / 0.0059.
- **Neutralisation:** plain 0.41 / residual 0.59.

**Catalogue main:**
- By era 2012-14 −0.29, 2015-19 0.13, 2020-21 1.40 (h60).
- The reference for the decision-2 pairs.

**`__xear`:**
- Residual 0.41; P&L correlation 0.85 with the main and 0.64 with `__own63_vs` at h60; uncorrelated with 1-month reversal.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · resid · IC t · net | Styled gross by year at best h (2022, 2023) |
|---|---|---|---|
| `__own63_vs` (main) | −0.17 (h0) · −0.17 · −0.27 · 1.6 · −0.63 | 0.09 (h60) · −0.04 · 0.12 · 2.2 · −0.18 | 0.40, −0.79 |
| catalogue main | −0.13 (h40) · −0.32 · −0.25 · 1.1 · −0.51 | 0.20 (h60) · 0.06 · 0.24 · 1.6 · −0.03 | −0.48, 0.22 (h40) |
| `__xear` | 0.15 (h20) · −0.49 · 0.10 · 0.2 · −0.31 | 0.39 (h20) · −0.25 · 0.45 · 0.5 · 0.11 | −0.22, 0.56 (h20) |

- The IC keeps its sign (t 1.1-2.2) but the gross P&L does not hold.
  - Styled, all three are about zero or negative.
  - Plain is slightly positive (0.09-0.39).
- The `ex` winner is the weakest styled. 2023 hurts it (−0.79).
- Decision 2's "2019-2023 alone" check is not met.
  - `ex` 2019-2020 was already negative for every consensus build (main h0 −2.2, −1.8; `__ed30` −2.6, −1.8).
  - `cf` adds two flat-to-negative years.
  - In 2019-2023 the consensus-surprise drift earns about nothing gross. Read with the caveat that two years is short.

## 6. Recommendation

- **Main: `r2_ea1_surp_firmz__own63_vs`.** The consensus EPS surprise over the previous close, scaled by the firm's own std over its previous 8 surprises (releases with at least 4 only), held 63 sessions, inverse-volatility sized, styled.
  - `ex`: gross 0.55 (h60), h0 0.36, residual 0.51, IC t 5.0, net +0.11.
  - `cf`: styled −0.17, plain 0.09.
- **Runners-up:**
  - `r2_ea1_surp_firmz` (the catalogue form): `ex` 0.33 / plain 0.37; `cf` −0.13 / 0.20.
  - `r2_ea1_surp_firmz__xear` (the surprise the first reaction did not price): `ex` 0.39 / 0.36, residual 0.41; `cf` 0.15 / 0.39.
- **Expressions tried:** 29, all kept in the registry. Two are decision-2 diagnostics (`__ed30`, `__edlate`) and are not tradable.
- **For the user to judge:**
  - **Decision 2.**
    - The edge holds on promptly edited records from 2015, at about the full-sample IC.
    - Late-edited records earn more (h60 0.61-0.70), so part of the full-sample number may be look-ahead.
    - The 2019-2023 check fails: `ex` 2019-2020 is negative and `cf` is flat.
    - By the letter of decision 2 this alpha is weak evidence at best.
  - **The consensus-free pairs are stronger than the consensus surprise.** SEC `eps_sue` reaches 0.72 at h0 (0.55 on the same names), and the 15:30 reaction 0.48, with P&L correlation of about 0.4 to SZ. For the earnings cluster, the SEC surprise looks like the better carrier of "unusual news". EA1's own contribution, firm scaling, could be tested on SUE itself (a time-series z of `eps_sue`, which is already a seasonal z).
  - **The short side.** Misses do not drift (h0 −0.40 among misses). A long-weighted expression is EA12's thesis; the evidence here supports EA12's "good news persists more".
  - **Levers on net:** turnover is about 2.6% a day at h60, and the IC is flat to lag 20. A slower book loses little.

## 7. Harness gaps or data problems

- **The leak gate cannot test event-table alphas.** `check_alpha` runs against synthetic ids, so every EA1 alpha is "untestable", as for FQ2. I seeded the `r2ea1_ev_*` keys myself; the script is `leakcheck.py` in the scratch folder.
  - A shared helper would avoid every event agent rewriting it: synthetic event arrays for a given list of `ctx.get` keys, with a configurable event spacing.
  - The gate's `N_long = 40` is too small for alphas with a minimum live-name rule (30 here). `__conf` needed 90 synthetic names to be testable.
- **`filings._per_cik(columns=...)` needs `accn` in the column list.** Without it, it raises "expand needs the accn column", which does not say what to add.
- **No value or size-tilt residual,** and the P&L file has every half-life only for the headline version: the same gaps FQ2 reported.
- **Data:**
  - The Benzinga table starts in 2011, so 8-release histories are thin until about 2014. My fallback for 2012 is a deviation from the catalogue (section 1).
  - Before 2015 the release time is often unknown; there the 8-K date decides, and the dating check above confirms it.
