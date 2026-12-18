# EA2 · `surp_in_surprise`: the surprise minus the firm's usual surprise

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/earnings.py` (EA2 section, appended after EA1; EA1's code is unchanged). 37 expressions, all registered and evaluated on `ex`. Three were also run once on `cf`. Benzinga data is under an individual licence: only numeric fields are read, and nothing from the records is quoted here.*

## 1. Mechanism

Investors know which firms always beat; the stored consensus doesn't. The real news is the surprise minus the firm's usual surprise: a habitual five-cent beater that beats by one cent has disappointed. If investors price the usual beat as expected, and then under-react to the rest, the price should drift after the release in the direction of the surprise-in-surprise, not of the raw surprise.

**Construction** (catalogue EA2, on EA1's release table):
- **Release table, known session `a`, `SP` and the scale:** exactly EA1's (`releases(p)`; see `EA1.md` section 1). The 8-K item 2.02 date fills the release time where Benzinga's is missing, so the smaller half is covered.
- **Usual surprise `E`:** the median of the security's previous 8 `SP` (at least 4). Previous releases count only if their price row is at most 690 sessions before `a`.
  - With fewer than 4, `E` is the median `SP` of all releases in the trailing 252 sessions (the catalogue's fallback).
- **`U` = `SP` − `E`.** `UZ` = `U` / max(EA1's scale, 0.0005), clipped at ±6. EA1's scale is the std of the previous 8 `SP` (at least 4), else the trailing median of that std.
- **Holding:** `DECAY(UZ, a, 42)`, as in catalogue S5.
  - A new release replaces the old one; a release with no consensus ends it.
  - The score is NaN where no release is live, and on every name on days with fewer than 30 live names.
  - All alphas are `gated=True`.
- **The decomposition used below:** EA1's scaled surprise `SZ` ≈ `UZ` + `EZ`, where `EZ` = `E` / scale (the usual surprise in units of the firm's surprise volatility).

**Timing:** EA1's. Row `a` uses the release (public by 15:30 of `a`) and the close of `a−1`; the 15:30 reaction variants use the snapshot of `a`; close-based panels (liquidity rank) are delayed one session. Every input of the usual surprise is an earlier release (rows < `a`). The expected next release (`__ez12_o63vs_xwin` / `__win`) is the row of the same fiscal quarter a year earlier + 250 sessions; that release is about three quarters old at `a`.

**Look-back (decision 12):**
- A score reads its release at most 62 sessions back.
- The 8-release median and std read previous releases whose price row is at most 690 sessions before the release. The 12-release median and the exponentially weighted mean read up to 944.
- The fallback medians span 251 more sessions.
- The longest chains are 62 + 251 + 690 = 1,003 and 62 + 944 + 1 = 1,007 sessions, inside the cap.

**Leak checks:**
- `leak.check_alpha` (and the gate in `library.run`) reports every EA2 alpha as "untestable on synthetic data": the release table is read from disk against synthetic ids.
- I ran the same-day, future-rows and look-back checks myself on all 37, seeding the laid arrays the alphas read through `ctx.get` (`r2ea1_ev_rel` and `r2ea2_ev_*`) with synthetic events every 22 sessions, as EA1 did.
  - The 5-session holds needed events every 4 sessions, so that 30 names are live.
  - The expected-next-release field was seeded as the event row + 15.
  - All 37 pass. The script is `leakcheck.py` in the scratch folder.
- This covers the panel-side code: decay and hold, the 15:30 reaction residuals, the liquidity and window gates.
- The release side is dated by EA1's construction and its dating check.
- `tests/test_alpha_lookback_static.py` passes.

**Holdout:**
- No 2022+ row was printed outside the logged `cf` evaluations, and nothing from 2024+.
- The event study (`diag1.py`) sliced the cached panel to rows up to the last 2021 session. It kept releases from 2012 whose `a` + 42 is on or before that row.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_ea2_surp_in_surprise`. Each version's cells show:
- gross Sharpe at the best-gross half-life (h);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (at the best-gross h);
- IC t (Newey-West);
- event IC t (over live names);
- daily turnover at the best-net h;
- net Sharpe.

**Styled** (industry + beta, volatility and size) is the headline; EA2 is not a style thesis. **Plain** is industry only. "Own" means at least 4 previous surprises (no fallback).

| Suffix | What is different | Why | Styled: gross (h) · h0 · resid · IC t · ev IC t · TO · net | Plain: same |
|---|---|---|---|---|
| (none) | catalogue: UZ (8-release median), DECAY 42 | the catalogue's form | 0.11 (h0) · 0.11 · 0.11 · 3.6 · 3.4 · 0.030 · −0.88 | 0.16 (h0) · 0.16 · 0.21 · 3.4 · 3.4 · 0.029 · −0.56 |
| `__m4` | median of 4 | catalogue variant | 0.12 (h0) · 0.12 · 0.13 · 3.3 · 3.1 · 0.032 · −0.75 | 0.15 (h0) · 0.15 · 0.15 · 2.8 · 3.1 · 0.031 · −0.50 |
| `__m12` | median of 12 | catalogue variant | −0.05 (h0) · −0.05 · −0.04 · 2.8 · 2.8 · 0.030 · −0.98 | 0.02 (h0) · 0.02 · 0.08 · 2.8 · 2.9 · 0.029 · −0.62 |
| `__mean` | mean of 8 | catalogue variant | −0.06 (h0) · −0.06 · −0.05 · 2.6 · 2.6 · 0.030 · −1.11 | 0.03 (h0) · 0.03 · 0.06 · 2.4 · 2.6 · 0.029 · −0.80 |
| `__ewm` | EW mean of 12, half-life 4 releases | catalogue variant | −0.00 (h0) · −0.00 · 0.01 · 2.5 · 2.6 · 0.031 · −1.06 | 0.06 (h0) · 0.06 · 0.09 · 2.4 · 2.6 · 0.030 · −0.74 |
| `__u` | U unscaled (price-scaled) | does the scale matter? | 0.16 (h0) · 0.16 · 0.15 · 3.5 · 3.5 · 0.031 · −0.86 | 0.44 (h0) · 0.44 · 0.49 · 3.6 · 3.8 · 0.030 · −0.40 |
| `__pct` | rank of SP in its own previous 8 | scale-free reading | 0.08 (h0) · 0.08 · 0.09 · 2.5 · 2.5 · 0.027 · −0.95 | 0.11 (h0) · 0.11 · 0.17 · 2.3 · 2.6 · 0.026 · −0.74 |
| `__ez` | CONTROL: the usual surprise EZ itself | SZ ≈ UZ + EZ: what is subtracted | 0.87 · 0.08 · 0.80 · 2.3 · 1.7 · 0.024 · 0.43 | 0.59 · 0.02 · 0.72 · 2.9 · 2.9 · 0.024 · 0.29 |
| `__disagree` | UZ where SP and U differ in sign | the catalogue's key test | 0.06 (h0) · 0.06 · 0.09 · −0.5 · −0.4 · 0.077 · −0.64 | −0.01 (h0) · −0.01 · −0.05 · −0.6 · −0.9 · 0.052 · −0.60 |
| `__habit` | UZ where own and \|EZ\| > 1 | where the correction is large | −0.05 (h0) · −0.05 · −0.07 · 1.4 · 1.7 · 0.030 · −0.62 | −0.07 (h0) · −0.07 · −0.06 · 1.5 · 1.7 · 0.034 · −0.59 |
| `__own` | own history only | EA1's lever | 0.04 (h0) · 0.04 · 0.05 · 2.9 · 2.5 · 0.027 · −0.88 | 0.04 (h0) · 0.04 · 0.09 · 2.9 · 2.6 · 0.026 · −0.68 |
| `__own63_vs` | own + HOLD 63 + vol sizing | EA1's three levers | −0.48 (h0) · −0.48 · −0.48 · 0.6 · 0.1 · 0.028 · −1.00 | −0.32 (h40) · −0.34 · −0.22 · 1.1 · 0.7 · 0.027 · −0.75 |
| `__ed30` | DIAGNOSTIC: records edited ≤ 30 days after | decision 2 | −0.23 (h0) · −0.23 · −0.24 · 1.6 · 1.5 · 0.030 · −0.72 | −0.15 (h0) · −0.15 · −0.11 · 1.9 · 1.9 · 0.029 · −0.50 |
| `__edlate` | DIAGNOSTIC: records edited > 2 years after | decision 2 | 0.42 (h0) · 0.42 · 0.38 · 4.7 · 3.9 · 0.104 · −0.06 | 0.62 (h0) · 0.62 · 0.63 · 4.2 · 4.0 · 0.158 · 0.09 |
| `__hold5` | HOLD 5 | UZ's IC is gone by lag 16 | 0.23 (h0) · 0.23 · 0.26 · 3.0 · 2.8 · 0.039 · −0.70 | 0.01 (h0) · 0.01 · 0.05 · 3.7 · 3.1 · 0.038 · −0.62 |
| `__d21` | DECAY 21 | same | −0.10 (h0) · −0.10 · −0.09 · 2.7 · 2.6 · 0.034 · −0.90 | −0.03 (h0) · −0.03 · −0.03 · 2.9 · 2.7 · 0.033 · −0.64 |
| **`__large`** | UZ, more liquid half (fixed at the release) | IC by tercile −0.0003 / 0.0029 / 0.0037 | **0.54 (h0)** · 0.54 · 0.57 · 4.4 · 3.2 · 0.094 · −0.54 | 0.40 (h0) · 0.40 · 0.47 · 4.1 · 3.5 · 0.139 · −0.55 |
| `__large_hold5` | liquid half, HOLD 5 | neighbour | 0.80 (h0) · 0.80 · 0.81 · 1.8 · 1.5 · 0.421 · −0.48 | 0.34 (h0) · 0.34 · 0.30 · 3.6 · 3.4 · 0.264 · −0.45 |
| `__large_m4` | liquid half, median of 4 | neighbour | 0.43 (h0) · 0.43 · 0.47 · 3.2 · 2.6 · 0.094 · −0.63 | 0.32 (h0) · 0.32 · 0.37 · 3.0 · 3.0 · 0.029 · −0.60 |
| `__xear` | UZ ⟂ 15:30 reaction | the part the first reaction did not price | −0.10 (h0) · −0.10 · −0.09 · 1.5 · 1.4 · 0.029 · −0.81 | −0.07 (h0) · −0.07 · −0.06 · 1.4 · 1.7 · 0.029 · −0.60 |
| `__rxn_x` | −(reaction ⟂ UZ) | the move the news does not explain reverts | 0.13 (h20) · −0.20 · 0.41 · −3.2 · −2.8 · 0.031 · −0.28 | 0.05 (h20) · −0.15 · 0.09 · −3.3 · −2.9 · 0.033 · −0.38 |
| `__sz_ez` | SZ + EZ (habit added, not subtracted) | the thesis reversed | 0.63 · 0.18 · 0.57 · 5.0 · 4.2 · 0.026 · 0.26 | 0.53 · 0.15 · 0.69 · 4.8 · 4.8 · 0.026 · 0.29 |
| `__ez_own` | EZ, own | is EZ the fallback? | 0.87 · −0.23 · 0.79 · 2.7 · 1.4 · 0.021 · 0.50 | 0.50 · −0.27 · 0.61 · 2.9 · 2.6 · 0.020 · 0.25 |
| `__ez_own_vs` | EZ, own, DECAY 42, vol sizing | lever by lever | 1.09 · −0.13 · 1.03 · 2.7 · 1.4 · 0.024 · 0.61 | 0.61 · −0.17 · 0.73 · 2.9 · 2.6 · 0.023 · 0.29 |
| `__ez_own63` | EZ, own, HOLD 63 | lever by lever | 0.94 · 0.67 · 0.89 · 6.4 · 5.6 · 0.019 · 0.59 | 0.52 · 0.27 · 0.65 · 5.6 · 5.3 · 0.018 · 0.30 |
| `__ez_own63_vs` | EZ, own, HOLD 63, vol sizing | EA1's three levers on EZ | 1.13 · 0.78 · 1.09 · 6.4 · 5.6 · 0.023 · 0.67 | 0.60 · 0.34 · 0.74 · 5.6 · 5.3 · 0.022 · 0.31 |
| **`__ez12_own63_vs`** | as above, 12-release median | plateau over the window | **1.25 · 1.00 · 1.23** · 7.7 · 6.6 · 0.022 · **0.80** | 0.68 · 0.45 · 0.83 · 6.3 · 5.9 · 0.021 · 0.40 |
| `__e8_own63_vs` | unscaled median SP, own, HOLD 63, vs | level or consistency? | 0.71 · 0.33 · 0.64 · 2.8 · 1.9 · 0.023 · 0.25 | 0.52 · 0.28 · 0.43 · 2.3 · 1.6 · 0.022 · 0.14 |
| `__stab_own63_vs` | −log(surprise std) alone | is EZ only predictability (EA22)? | 0.87 (h0) · 0.87 · 0.83 · 5.9 · 5.9 · 0.023 · 0.51 | 0.19 · 0.14 · 0.38 · 4.6 · 4.6 · 0.021 · 0.05 |
| `__brate_own63_vs` | beat rate of the previous 8 alone | is EZ only habitual beating (EA20)? | 0.98 · 0.76 · 0.93 · 6.7 · 6.3 · 0.022 · 0.54 | 0.55 · 0.36 · 0.69 · 6.0 · 5.8 · 0.021 · 0.29 |
| `__ez12_o63vs_xwin` | main without the next release's window | between releases or at the next one? | 1.26 · 0.80 · 1.24 · 6.9 · 6.2 · 0.023 · 0.81 | 0.70 · 0.31 · 0.85 · 5.8 · 5.4 · 0.022 · 0.42 |
| `__ez12_o63vs_win` | main inside that window only | complement | 1.36 · 0.40 · 1.35 · 3.1 · 1.8 · 0.032 · 0.86 | 0.51 · 0.02 · 0.58 · 3.7 · 1.7 · 0.032 · 0.20 |
| `__ez_ed30` | DIAGNOSTIC: EZ, records edited ≤ 30 days | decision 2 | 0.78 · 0.10 · 0.72 · 1.8 · 1.1 · 0.026 · 0.40 | 0.44 · −0.03 · 0.55 · 2.0 · 1.8 · 0.025 · 0.15 |
| `__ez_edlate` | DIAGNOSTIC: EZ, records edited > 2 years | decision 2 | 0.90 (h20) · −0.09 · 0.88 · 0.4 · 0.3 · 0.038 · 0.63 | 1.06 (h20) · −0.07 · 1.20 · 1.8 · 1.6 · 0.034 · 0.86 |
| `__ez_o63vs_ed30` | DIAGNOSTIC: `__ez_own63_vs`, current record edited ≤ 30 days | decision 2 | 0.95 · 0.63 · 0.93 · 5.1 · 5.1 · 0.023 · 0.54 | 0.42 · 0.14 · 0.55 · 4.7 · 4.6 · 0.022 · 0.13 |
| `__ez_o63vs_edlate` | DIAGNOSTIC: same, edited > 2 years | decision 2 | 1.02 (h20) · 0.67 · 1.08 · 4.8 · 5.0 · 0.027 · 0.75 | 0.99 (h40) · 0.67 · 1.17 · 5.5 · 5.9 · 0.023 · 0.79 |
| `__ez12_o63vs_pe` | DIAGNOSTIC: main rebuilt from promptly edited records only (current and whole history) | decision 2, strict | 0.94 · 0.73 · 0.92 · 5.4 · 5.0 · 0.023 · 0.57 | 0.48 · 0.17 · 0.61 · 5.0 · 4.5 · 0.022 · 0.20 |

Unmarked best half-lives are h60. The `ed*` and `pe` rows filter on `updated_after_days`, which is known only today: they are diagnostics, not tradable (decision 2).

For comparison, on the same panel (EA1 report): EA1's `SZ` 0.33 (h60) / h0 0.12; `__own63_vs` 0.55 / 0.36; SEC `eps_sue` (`r2_ea1_surp_firmz__ctrl_sue`) 0.72 (h0); the 15:30 reaction 0.48 (h0).

## 3. What I learned

1. **The catalogue form is weaker than EA1's surprise, and the subtraction is what hurts.**
   - `UZ` earns 0.11 at h0 and gets worse with smoothing (h2 −0.35, h5 −0.58).
   - Its IC falls from 0.0020 at lag 1 to zero by lag 16.
   - Every expectation variant (4 / 8 / 12, median / mean / EWM, rank in own history) lands between −0.06 and 0.16.
   - EA1's levers (own history, HOLD 63, vol sizing), which lifted SZ to 0.55, take UZ to −0.48.
2. **The thesis is right on the release day, and the release day is already gone by our entry.** Event study (2012-2021, 88,000 releases, market-adjusted):
   - On day `a`, the pooled regression of the abnormal return on standardised `UZ` and `EZ` (own-history releases) gives 218 bp per sd of `UZ` (t 73) and only 39 bp per sd of `EZ` (t 13). The market treats about 80% of the usual surprise as expected.
   - Beats below the usual beat (16% of releases) have a day-`a` return of about −9 bp against +224 bp for beats above it. Misses above the usual miss (2%) have −110 bp against −314 bp.
   - That is the thesis, but our position is taken at the close of `a` (decision 1). From `a+1` the regression coefficient on `UZ` is about zero (d1-42 t −0.3); only day `a+1` shows a little continuation (t 1.2), which is what `__hold5` and the h0 numbers pick up.
   - The key test (`__disagree`) is flat: IC t −0.5. Returns after the entry follow neither `U` nor `SP` there.
3. **What the thesis subtracts is the part that drifts.**
   - The usual surprise itself (`__ez`) earns 0.87 at h60 (residual 0.80, clipped 0.97). Its IC rises with the lag (0.0013 at lag 1 to 0.0026 at lag 20): a slow characteristic, not news.
   - SZ + EZ (`__sz_ez`) earns 0.63 against SZ's 0.33. Adding the habit helps; subtracting it hurts.
   - So the market prices the usual beat on the day (2) but under-prices it over the following quarter: firms that habitually beat a stored consensus keep outperforming between releases.
   - This is EA20 (habitual beaters) / EA21 (a consensus that is always too low) territory, found here as the complement of EA2.
4. **EZ is best expressed as a held characteristic, not a decayed event.**
   - HOLD 63 with own history: h0 jumps from −0.23 (DECAY 42) to 0.67, because with a decay the rank mixes the habit with the release's age.
   - Inverse-volatility sizing adds about 0.2 (0.94 → 1.13).
   - The 12-release median is better than 8 (1.25 vs 1.13); unscaled (`__e8`) is weaker (0.71). Consistency matters, not just the level.
5. **What EZ is made of:**
   - The beat rate alone (`__brate`) reaches 0.98 (P&L correlation 0.88 with the main).
   - Surprise stability alone (`__stab`) reaches 0.87 styled but only 0.19 plain, so it is partly a style exposure the styled neutraliser turns into a tilt.
   - The ratio (median over std) beats both.
6. **It earns between releases, not at the next one.**
   - Blanking the main from 5 sessions before the expected next release (`__xwin`) keeps 1.26 (h0 0.80, event IC t 6.2).
   - Inside that window alone (`__win`) the h0 gross is 0.40 (event IC t 1.8). Its h60 1.36 is mostly the smoothing carrying positions out of the window.
   - So it is EA21's slow mispricing, not EA20's "beat again at the next release".
7. **Liquidity: the release-day part of the thesis survives only in the liquid half.**
   - UZ's IC by liquidity tercile is −0.0003 / 0.0029 / 0.0037. `__large` reaches 0.54 at h0 (residual 0.57) but is an h0-only signal: −0.31 at h20.
   - It carries GME in January 2021: four GME name-days give about 30% of its gross P&L. The clipped Sharpe is 0.50, so it is not only GME.
   - EZ is the same in every tercile (IC 0.0051 / 0.0051 / 0.0055).
8. **Decision 2 (consensus edits).**
   - For the catalogue `UZ`, promptly edited records lose (`__ed30` −0.23 at h0) and late-edited records win (`__edlate` 0.42 at h0). By decision 2 the little the catalogue form earns comes from late-edited records and is treated as look-ahead.
   - For the main `EZ` expression the edge holds on prompt records:
     - `__ez_o63vs_ed30` (current record prompt) 0.95 against 1.13;
     - `__ez12_o63vs_pe` (current record and its whole history prompt) 0.94 / h0 0.73 against 1.25 / 1.00.
     - From 2015 the strict version tracks the main year by year (h60 styled 2015 2.61 vs 3.16; 2017 2.20 vs 2.33; 2018 1.70 vs 2.09; 2021 2.01 vs 2.21). Its weak year is 2016 (−1.14 vs −0.03).
     - Late-edited records are about as strong as the rest (1.02), not stronger.
   - Late edits are therefore not what makes the habit predictive, though they add about a quarter of the Sharpe.
9. **Not 1-month reversal, not momentum.**
   - The main's momentum and reversal betas are 0.07 and −0.01; residual 1.23.
   - P&L correlation with the 21-session reversal book (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`) is −0.06 at h0 and −0.30 at h60.
   - P&L correlations (h0-h60) with EA1 `__own63_vs` 0.40-0.51, SEC `eps_sue` 0.25-0.31 and the 15:30 reaction 0.11-0.26; `__ez_own63_vs` has 0.28-0.46 with EA1's `SZ`.
   - It is a different book from every EA1 expression.
10. **Fallback-scaled releases in 2012:** the catalogue main has a −10% weight in one name (NAV, June 2012) on days with few live names; the top 10 names give 58% of its P&L. The own-history expressions start in 2013 (no 2012 row reaches 30 live names), which avoids it.

## 4. Robustness of the chosen ones

**`__ez12_own63_vs` (main):**
- **Plateau:**
  - `__ez_own63_vs` (8-release median) 1.13; `__ez_own_vs` (DECAY 42) 1.09; `__ez_own63` (rank sizing) 0.94; `__brate_own63_vs` 0.98;
  - half-lives h0 / h2 / h5 / h10 / h20 / h40 / h60: 1.00 / 1.12 / 1.14 / 1.16 / 1.18 / 1.23 / 1.25 (smooth, no spike);
  - IC flat at 0.0053-0.0056 from lag 1 to lag 20.
- **By year (styled gross, h60):** 2013 −0.15, 2014 2.04, 2015 3.16, 2016 −0.03, 2017 2.33, 2018 2.09, 2019 0.46, 2020 0.79, 2021 2.21.
  - By era (h0 / h60): 2012-14 0.18 / 0.53, 2015-18 1.52 / 1.81, 2019-21 1.07 / 1.18.
  - Positive in 7 of 9 years, never strongly negative. 2019-2020 are its weakest (0.46, 0.79).
- **Sides (h60):** long Sharpe 0.67, short 0.38. Both sides earn, unlike EA1, whose short side lost.
- **Size:** IC 0.0051 / 0.0051 / 0.0055 by liquidity tercile; P&L by tercile (h0) Sharpe 0.76 / 0.43 / 0.39.
- **Concentration:** the top 1% of name-days give 12% of absolute P&L; top 10 names about 0%; clipped at ±30% 1.33. The largest name-days (TTWO, MOV, SJM, COO in June 2013) are ordinary moves, none flagged suspect.
- **Neutralisation:** plain 0.68 / h0 0.45, residual 0.83. Styled is higher than plain: the style neutraliser removes a drag (EZ names lean to low volatility; the stability component shows the same pattern, styled 0.87 vs plain 0.19).

**`__large`:** h0 0.54, h2 0.30, h5 0.04, then negative. By era (h0) 2012-14 −0.19, 2015-18 1.16, 2019-21 0.51. 2019-2020 negative (−0.59, −1.30). The neighbours (`__large_m4` 0.43, `__large_hold5` 0.80 with IC t 1.8 and turnover 0.42) agree on sign. Long side 0.51, short −0.07.

**`__sz_ez`:** h60 0.63, h0 0.18; by era (h0 / h60) 2012-14 0.39 / −0.04, 2015-18 0.67 / 1.09, 2019-21 −0.52 / 0.71.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · resid · IC t · net | Styled gross by year at best h (2022, 2023) |
|---|---|---|---|
| `__ez12_own63_vs` (main) | −0.06 (h60) · −0.50 · −0.06 · 1.3 · −0.45 | 0.01 (h60) · −0.22 · −0.02 · 2.5 · −0.21 | −0.32, 0.24 |
| `__large` | 0.88 (h20) · 0.10 · 0.87 · 1.0 · 0.46 | 0.95 (h40) · 0.09 · 1.01 · 1.1 · 0.68 | 1.79, −0.03 (h20) |
| `__sz_ez` | 0.06 (h0) · 0.06 · 0.01 · 1.3 · −0.68 | 0.36 (h0) · 0.36 · 0.50 · 2.0 · −0.11 | 0.56, −0.48 |

- **The main does not hold on `cf`.** The IC keeps its sign (t 1.3 styled, 2.5 plain; 2023 IC 0.0041, close to `ex`), but the gross P&L is flat: −0.06 at h60, −0.50 at h0. Both sides are about zero (long 0.01, short −0.08). 2022 is negative (h0 −0.96), 2023 slightly positive.
- **`__large` is positive on `cf`** (0.88 styled at h20, 0.95 plain), but its best half-life moved: on `ex`, h20 was −0.31 and h0 the best. At h0 it is 0.10, so I read this as weak, not as confirmation. All of it is 2022 (1.79; 2023 −0.03).
- **`__sz_ez`** is flat styled (0.06) and modest plain (0.36).
- **Decision 2's "2019-2023 alone":** the main earns 0.46, 0.79, 2.21 in 2019-2021 and −0.32, 0.24 in 2022-2023, so about 0.6 on average, carried by 2021. This is weaker than its 2014-2018 run, but not negative.

## 6. Recommendation

- **Main: `r2_ea2_surp_in_surprise__ez12_own63_vs`.** This is the usual surprise, the part the thesis subtracts, not the thesis's own score.
  - Construction: the median of the firm's previous 12 consensus EPS surprises (price-scaled, at least 4), over the std of its previous 8. Taken at each release, held 63 sessions, inverse-volatility sized, styled.
  - `ex`: gross 1.25 (h60), h0 1.00, residual 1.23, IC t 7.7, net +0.80.
  - `cf`: −0.06 styled, 0.01 plain (IC still positive).
  - It is EA21's thesis ("a consensus that is always too low") more than EA2's. It earns between releases, not at the next one. The user may prefer to file it under EA21.
- **Runners-up:**
  - `r2_ea2_surp_in_surprise__large`: the thesis's own score (UZ) on the more liquid half, an h0 signal.
    - `ex` 0.54 (h0) / plain 0.40, residual 0.57.
    - `cf` 0.88 (h20) / h0 0.10.
  - `r2_ea2_surp_in_surprise__sz_ez`: EA1's surprise plus the habit.
    - `ex` 0.63 / plain 0.53.
    - `cf` 0.06 / 0.36.
  - The catalogue form `r2_ea2_surp_in_surprise` (`ex` 0.11 / 0.16) is kept for reference. Its small edge comes from late-edited records.
- **Expressions tried:** 37, all kept in the registry. Seven are decision-2 diagnostics (`__ed30`, `__edlate`, `__ez_ed30`, `__ez_edlate`, `__ez_o63vs_ed30`, `__ez_o63vs_edlate`, `__ez12_o63vs_pe`) and are not tradable.
- **For the user to judge:**
  - **The thesis as written fails as a drift alpha.** The surprise-in-surprise is priced on the release day, before a 15:30-of-`a` decision can trade, and the subtraction removes the part that drifts.
  - **The habit (EZ) is the strongest earnings expression so far on `ex`.**
    - 1.25 against EA1's best 0.55 and SEC `eps_sue` 0.72. It survives decision 2's prompt-edit test, including the strict all-history version, at 0.94.
    - It failed `cf` in P&L though not in IC. 2022-2023 is short, and EA1's surprise also went flat there. The question is whether the earnings cluster as a whole stopped paying in 2022-2023, and the user may want to see this with the other EA theses before judging.
  - **Overlap with EA20 / EA21 / EA22.** If those theses are implemented, `__brate_own63_vs` (beat rate), `__ez12_o63vs_xwin` (outside release windows) and `__stab_own63_vs` (predictability) are ready-made comparisons.
  - **Levers on net:** turnover is 2.2% a day and the IC is flat to lag 20. A slower book (HOLD 63 at h60 already) loses little; net is +0.80 on `ex`.

## 7. Harness gaps or data problems

- **The leak gate cannot test event-table alphas**, as EA1 and FQ2 reported. I seeded the `ctx.get` keys myself (`leakcheck.py`, now with configurable event spacing and extra keys through environment variables). A shared helper would help.
  - Short holds need denser seeded events to reach the 30-live-name rule.
- **Line endings:** `earnings.py` is CRLF in the working copy. Appending with a heredoc mixed in LF lines, and `ruff format` then rewrote the whole file to LF. I converted it back to CRLF; `git diff` shows only the EA2 additions.
- **No per-name P&L** is stored, so "how much of the P&L falls in the next release's window" had to be answered with a gated alpha (`__xwin` / `__win`) instead of a decomposition.
- **Data:** the Benzinga table starts in 2011, so own 8-12-release histories are thin until 2014. The own-history expressions have no 2012 rows.
