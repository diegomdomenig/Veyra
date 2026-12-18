# SH3 · `svr_band_decomposition`: which frequency of short flow carries the information

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/short_selling.py` (appended after SH1, which is untouched). 34 expressions on `ex`, 3 on `cf`.*

## 1. Mechanism

FINRA's daily file has been public since 2009. If traders use it, the fast part of the off-exchange short flow should have been competed away and the slow part should still predict returns. SH3 splits the abnormal short ratio into non-overlapping frequency bands and scores each band on its own. That shows where the information sits, and it gives the later model inputs that are close to uncorrelated.

- `q*`: the logit of the day's short ratio `SV / TV` (clipped to 0.02-0.98), minus its median over members that day. Only valid days count: a bar that is not `ret_suspect`, `TV ≥ 5,000` and `SV ≤ TV`. These are SH1's helpers.
- `E_h`: an exponentially weighted mean of `q*` over valid days, with weights `0.5^(k/h)` on row d−k.
  - The kernel is cut at `L = min(6h, 1,000)` rows (decision 12).
  - A mean needs at least `h` valid days in its window ("started after h valid values").
  - It is computed as the exact difference of the recursive sums, `S_t − λ^L S_{t−L}`, in float64. I checked it against a direct weighted sum: the error is 1e-8.
- The bands:
  - `fast = E_2 − E_10`
  - `mid = E_10 − E_42`
  - `slow = E_42 − E_168`
  - `base = E_168 ⟂ K`, where `K` is SH1's structural controls (21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility).
  - Each band's score is `raw = −band`: more shorting in the band means lower expected returns.

**Timing.** As in SH1, FINRA's file for trade date d is known the next session. Everything is built on the trade-date row d and delayed one row, so the score of t reads FINRA files and bars through t−1 only.

**Look-back.** The score of t reads at most rows t−1,000 … t−1. On `dsv` (below) the kernel is cut at 940 rows, because `dsv`'s own inputs read 64 rows back.

**Leak checks.**
- `leak.check_alpha` reports every SH3 alpha "untestable on synthetic data", like SH1: the FINRA arrays are read against synthetic ids and are all NaN. `library.run` evaluated them with that warning.
- I ran the three checks by hand (`leakchk.py` in the scratch folder, adapted from SH1's). The `ctx.get` keys of the as-of FINRA arrays (`r2sh_sv`, `r2sh_tv`, `r2sh_sx`) are seeded with a synthetic short and total volume panel:
  - as `post_cutoff` for the same-day test: day d's file is full-day data of row d, so it is perturbed at row t together with the close;
  - as `seed` for the future-rows test;
  - as `seed` for the look-back test, on `synthetic(T=1300)`.
- All 34 alphas pass, with a finite score on 34-97% of synthetic cells.
- The first run of the check caught a real excess: `__dsv_slow` and `__dsv_base`, with a 1,000-row kernel on `dsv`, read past 1,008 sessions. Their kernel is now cut at 940 rows, and both pass.
- Negative control (`leakneg.py`): the `dsv` fast band without its one-row delay fails the seeded same-day test ("score at rows ≤ 202 changed when row 202's full-day data changed").
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass. No new grid parameter needed classifying, and the descriptions state the 1,000-session cut.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_sh3_svr_band_decomposition`. Each cell shows:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and 5-day reversal (best-gross half-life);
- IC t (Newey-West, all names; for gated alphas the subset IC is in brackets);
- daily turnover at the best-net half-life;
- net Sharpe at the best-net half-life.

**Styled** means industry plus beta, volatility and size; it is the headline, since SH3 is not a style thesis. **Plain** means industry only. Every alpha is rank-transformed and rank-sized. The gated alphas use `hold=5`. "More liquid half" means above the median of the 63-session dollar-volume rank, taken through t−1.

**Batch 1, planned before any result** (the catalogue's bands and variants, and my own readings):

| Suffix | What is different | Why | Styled: gross · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| `__fast` | −(E2 − E10) | catalogue band | 1.03 (h0) · 1.03 · 0.94 · 0.2 · 0.114 · −0.60 | 0.96 (h0) · 0.96 · 0.92 · 0.5 · 0.113 · −0.51 |
| `__mid` | −(E10 − E42) | catalogue band | 0.84 (h60) · 0.72 · 0.74 · 0.1 · 0.040 · 0.30 | 0.63 (h60) · 0.59 · 0.56 · 0.3 · 0.039 · 0.18 |
| **`__slow`** | −(E42 − E168) | catalogue band | **1.15 (h0) · 1.15 · 1.00 · 0.2 · 0.024 · 0.61** | 0.85 (h0) · 0.85 · 0.80 · 0.8 · 0.026 · 0.39 |
| `__base` | −(E168 ⟂ K) | catalogue band (predicted strongest) | 0.54 (h10) · 0.49 · 0.28 · 0.6 · 0.021 · 0.23 | 0.62 (h5) · 0.57 · 0.46 · 1.4 · 0.020 · 0.33 |
| `__sum` | mid + slow + base, each in cross-sectional sd units | catalogue's fifth score | 1.03 (h0) · 1.03 · 0.82 · 0.6 · 0.027 · 0.62 | 0.91 (h0) · 0.91 · 0.78 · 1.3 · 0.026 · 0.54 |
| `__dsv_fast` | fast band on SH26's directional ratio `dsv` | catalogue variant | 0.66 (h0) · 0.66 · 0.73 · 0.3 · 0.113 · −0.63 | 0.54 (h0) · 0.54 · 0.69 · 0.1 · 0.112 · −0.61 |
| `__dsv_mid` | mid band on `dsv` | catalogue variant | 0.79 (h60) · 0.51 · 0.63 · 0.3 · 0.039 · 0.22 | 0.53 (h60) · 0.31 · 0.46 · 0.2 · 0.038 · 0.05 |
| `__dsv_slow` | slow band on `dsv` | catalogue variant | 1.01 (h40) · 1.01 · 0.81 · 0.6 · 0.023 · 0.55 | 0.65 (h40) · 0.63 · 0.59 · 0.7 · 0.022 · 0.27 |
| `__dsv_base` | base band on `dsv` | catalogue variant | 0.67 (h5) · 0.65 · 0.44 · 0.6 · 0.020 · 0.37 | 0.69 (h5) · 0.68 · 0.55 · 1.5 · 0.019 · 0.41 |
| `__fast_own` | fast band / the stock's own 126-session sd of `q*` | a surprise in the stock's own units, so noisy ratios don't own the tails | 1.12 (h0) · 1.12 · 1.03 · 0.6 · 0.113 · −0.53 | 1.02 (h0) · 1.02 · 0.98 · 0.8 · 0.112 · −0.45 |
| `__mid_own` | mid band / own sd | same | 0.84 (h60) · 0.78 · 0.73 · 0.4 · 0.039 · 0.30 | 0.63 (h0) · 0.63 · 0.53 · 0.5 · 0.039 · 0.17 |
| `__slow_own` | slow band / own sd | same | 1.16 (h0) · 1.16 · 1.01 · 0.3 · 0.027 · 0.59 | 0.85 (h0) · 0.85 · 0.79 · 0.9 · 0.026 · 0.38 |
| `__lp10` | −(E10 ⟂ K): every band slower than 10 together | the cumulative low-pass, linking the bands to SH1's level | 0.91 (h20) · 0.91 · 0.67 · 1.2 · 0.025 · 0.56 | 0.97 (h10) · 0.97 · 0.82 · 1.8 · 0.024 · 0.64 |
| `__lp42` | −(E42 ⟂ K): slow + base | same | 0.85 (h10) · 0.83 · 0.59 · 1.1 · 0.022 · 0.53 | 0.91 (h5) · 0.89 · 0.76 · 1.7 · 0.022 · 0.61 |
| `__dev` | −(E10 − E168) = mid + slow | the recent level against the stock's own long-run level | 1.08 (h0) · 1.08 · 0.91 · 0.3 · 0.030 · 0.59 | 0.84 (h0) · 0.84 · 0.74 · 0.8 · 0.032 · 0.35 |

**Batch 2, after batch 1.** Slow was the strongest band; every band had a negative IC in the least liquid tercile; fast earned on the next session only.

| Suffix | What is different | Why | Styled: gross · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| `__slow_21_168` | −(E21 − E168) | plateau of the slow band | 1.13 (h0) · 1.13 · 0.98 · 0.6 · 0.026 · 0.60 | 0.87 (h0) · 0.87 · 0.80 · 1.0 · 0.027 · 0.38 |
| `__slow_84_168` | −(E84 − E168) | plateau | 1.13 (h0) · 1.13 · 0.97 · −0.6 · 0.023 · 0.60 | 0.82 (h0) · 0.82 · 0.76 · 0.4 · 0.025 · 0.40 |
| `__slow_42_126` | −(E42 − E126) | plateau | 1.13 (h0) · 1.13 · 0.98 · 0.5 · 0.025 · 0.58 | 0.84 (h0) · 0.84 · 0.78 · 0.9 · 0.027 · 0.36 |
| `__slow_42_252` | −(E42 − E252) | plateau | 1.16 (h0) · 1.16 · 1.00 · −0.2 · 0.026 · 0.63 | 0.86 (h0) · 0.86 · 0.80 · 0.6 · 0.025 · 0.42 |
| **`__slow_large`** | slow band, more liquid half only | the size split: every band's IC was negative in the low tercile | **1.29 (h0) · 1.29 · 1.11 · 1.8 (1.8) · 0.036 · 0.72** | **1.11 (h0) · 1.11 · 1.06 · 1.8 · 0.034 · 0.64** |
| `__slow_small` | slow band, less liquid half only | mirror | 0.95 (h20) · 0.90 · 0.92 · −0.3 (−0.3) · 0.027 · 0.56 | 0.71 (h20) · 0.70 · 0.68 · −0.2 · 0.029 · 0.34 |
| `__fast_large` | fast band, more liquid half | same split for the fast band | 1.37 (h0) · 1.37 · 1.26 · 3.2 (3.2) · 0.101 · −0.28 | 1.29 (h0) · 1.29 · 1.24 · 3.3 · 0.100 · −0.14 |
| `__fast_rev` | +fast band, skipped one session | the fast band's raw IC turns negative from the second session on: is that a tradable reversal? | −0.05 (h2) · −0.38 · 0.05 · 0.9 · 0.114 · −1.55 | −0.07 (h5) · −0.35 · 0.04 · 0.6 · 0.113 · −1.32 |
| `__slow_vw` | slow band on volume-weighted means (logit of EW ΣSV / EW ΣTV) | SH1 found volume weighting helps | 1.19 (h0) · 1.19 · 1.04 · 0.9 · 0.042 · 0.43 | 0.96 (h0) · 0.96 · 0.87 · 1.0 · 0.041 · 0.32 |
| `__mid_vw` | mid band, volume-weighted | same | 1.10 (h0) · 1.10 · 0.96 · 1.5 · 0.039 · 0.17 | 0.91 (h0) · 0.91 · 0.80 · 1.6 · 0.039 · 0.05 |
| `__slow_lvl` | slow band + E10 ⟂ K, each in sd units | blend: the change plus SH1's level | 1.11 (h0) · 1.11 · 0.92 · 0.8 · 0.025 · 0.69 | 1.03 (h0) · 1.03 · 0.92 · 1.4 · 0.028 · 0.63 |

**Batch 3, after batch 2.** Every band was better in the more liquid half; volume weighting helped the faster bands.

| Suffix | What is different | Why | Styled: gross · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| `__fast_vw` | fast band, volume-weighted | as `__mid_vw` | 1.18 (h0) · 1.18 · 1.08 · 0.6 · 0.095 · −0.55 | 1.06 (h0) · 1.06 · 1.01 · 1.0 · 0.093 · −0.40 |
| `__fast_vw_large` | volume-weighted fast band, more liquid half | the two improvements together | 1.55 (h0) · 1.55 · 1.42 · 3.1 (3.3) · 0.088 · −0.13 | 1.47 (h0) · 1.47 · 1.40 · 3.3 · 0.087 · 0.02 |
| `__fast_small` | fast band, less liquid half | catalogue: possibly negative in half S | 0.19 (h0) · 0.19 · 0.13 · −1.9 (−2.1) · 0.109 · −0.76 | 0.21 (h0) · 0.21 · 0.20 · −1.8 · 0.108 · −0.70 |
| `__fast_hioffx` | fast band, above-median off-exchange share | catalogue: there a jump is wholesalers filling retail buys | 0.87 (h0) · 0.87 · 0.82 · 0.2 (0.5) · 0.089 · −0.56 | 0.84 (h0) · 0.84 · 0.83 · 0.3 · 0.088 · −0.41 |
| `__fast_looffx` | fast band, below-median off-exchange share | mirror | 0.65 (h0) · 0.65 · 0.54 · 0.7 (−0.0) · 0.083 · −0.80 | 0.64 (h0) · 0.64 · 0.59 · 0.5 · 0.082 · −0.76 |
| `__mid_large` | mid band, more liquid half | the size split for mid | 0.85 (h60) · 0.82 · 0.72 · 1.4 (1.9) · 0.037 · 0.37 | 0.76 (h0) · 0.76 · 0.65 · 1.4 · 0.036 · 0.34 |
| `__mid_vw_large` | volume-weighted mid band, more liquid half | both | 1.11 (h0) · 1.11 · 0.93 · 2.3 (2.8) · 0.037 · 0.29 | 1.02 (h0) · 1.02 · 0.90 · 1.9 · 0.036 · 0.29 |
| `__slow_vw_large` | volume-weighted slow band, more liquid half | both | 1.12 (h0) · 1.12 · 0.93 · 2.5 (2.3) · 0.044 · 0.47 | 1.05 (h0) · 1.05 · 0.96 · 2.0 · 0.043 · 0.49 |

The turnover column is at the best-net half-life, which for the fast bands is h60. Unsmoothed, the fast band turns over about 47% of the book a day (`__fast_vw_large`: 0.47 at h0), against 6% for `__slow_large`.

## 3. What I learned

1. **Where the information sits (the thesis's question).**
   - Styled h0 gross: fast 1.03, mid 0.72, slow 1.15, base 0.49.
   - The P&L correlations between bands are low (h0): fast-mid 0.42, mid-slow 0.58, slow-base 0.28, fast-slow 0.08, fast-base 0.01. So the decomposition does give the model nearly separate inputs.
   - The catalogue predicted slow and base strongest, mid weak and fast near zero. Slow is indeed the best and most stable band.
   - **Base is the weakest**, which is consistent with SH1: its 252-session level was its weakest window (0.69), and the last month carried its edge. The structural long-run level of shorting says little once K is removed.
2. **The fast band is real but a one-session signal, and it fails on `cf`.**
   - On `ex` it is as strong as slow at h0 (1.03; 1.55 volume-weighted in the more liquid half, IC t 3.1-3.3), and almost uncorrelated with everything else:
     - 0.06 with SH1's `__ew10`;
     - 0.09 with the 21-session reversal control;
     - 0.11 with `pca_s`;
     - residual Sharpe 1.38 after all three.
   - Its gross Sharpe halves from h0 to h2 (1.55 → 0.91), and its turnover is about 47% a day unsmoothed, so it is net-negative at 5 bps everywhere.
   - The raw IC turns negative from the second session on (decay k = 2-10). But the flipped and skipped score (`__fast_rev`) earns nothing after neutralisation, so there is no tradable reversal behind it.
   - The catalogue's "doubt the reading if fast is the strongest band" applies on `ex`. Then `cf` settles it: `__fast_vw_large` is −0.49 at h0 in 2022-23 (section 5). Together with its weak 2018-19 on `ex` (unconditioned `__fast`: −0.21 and −0.58), this fits the thesis that the fast part has been competed away; on `ex` it was still alive.
3. **Liquidity flips the fast band, as the catalogue predicted.**
   - In the less liquid half the fast band's IC is negative (`__fast_small`: IC t −1.9, event −2.1), and the P&L is near zero (0.19).
   - The off-exchange split went the other way from the prediction: the high-off-exchange half (`__fast_hioffx` 0.87) beats the low half (0.65). So the sign flip is about liquidity, not the venue mix.
4. **Every band works better in the more liquid half.** This is the opposite of SH1, whose level was stronger in the less liquid half.
   - Every ungated band on `q*` has a negative mean IC in the lowest liquidity tercile; for example `__slow`'s IC by tercile (low / mid / high) is −0.0019 / +0.0004 / +0.0017.
   - Gating to the more liquid half: slow 1.15 → 1.29 (plain 0.85 → 1.11), fast 1.03 → 1.37, mid 0.72 → 0.82 (h0).
   - `__slow_small` is 0.90 at h0, with IC t −0.3.
5. **Volume weighting helps the faster bands, not the slow one.**
   - mid: 0.72 → 1.10 at h0; fast: 1.03 → 1.18; slow: 1.15 → 1.19, but with turnover 0.042 against 0.024, so its net falls from 0.61 to 0.43.
   - In the more liquid half, the volume-weighted slow band is worse than the plain one (1.12 against 1.29).
6. **Scaling by the stock's own sd and using `dsv` add nothing.**
   - The own-sd versions match the plain bands to 0.01-0.09.
   - SH26's de-retailed ratio `dsv` is weaker in every band except base (fast 0.66, mid 0.51, slow 1.01, base 0.65 at h0). The daily regression removes some of the signal together with the facilitation.
7. **The slow band is a different book from SH1's level, and it survives 2020-21.**
   - P&L correlation of `__slow_large` with SH1's `__ew10` is 0.57 (`__slow` 0.64).
   - Regressing out `__ew10` leaves a gross Sharpe of 0.76 for `__slow_large` (0.52 for `__slow`). Also regressing out the 21-session reversal control and `pca_s` (P&L correlation 0.16 and 0.03) still leaves 0.76.
   - h0 gross by era for `__slow_large`: 2.27 (2012-14), 1.13 (2015-19), 0.90 (2020-21). For SH1's `__ew10` the same eras are 3.14 / 1.51 / −0.16.
   - The months that sink SH1 are milder here: March 2020 −66 bp, January 2021 +27 bp.
   - The blends that include the level (`__sum`, `__slow_lvl`, `__lp10`) are mostly SH1: P&L correlation 0.91-0.98, and the residual after `__ew10` is −0.17 to 0.12.
8. **Short side.** `__slow_large` earns more on its short leg (1.2% a year, Sharpe 0.69) than on its long leg (0.7%, Sharpe 0.40), measured against the equal-weighted market at h0. Rising shorting over the last few months marks losers. SH1's level was long-led.
9. **No extreme scores or bad bars drive it.**
   - The top 1% of name-days give 11% of absolute P&L, and the ±30% clip changes nothing (1.35 against 1.29).
   - The largest name-days are real biotech jumps (PBYI 2014-07-23, SRPT 2012-10-03, INHX 2012-01-09, IMMU 2020-09-14).
   - One is flagged `suspect`: GTAT (security `SOLR@2008-07-24`) on 2014-10-06, −93%. That is GT Advanced's real bankruptcy-filing day, not a bad bar. It is a loss for `__slow_large` and a gain for `__fast_vw_large`, and about 1% of P&L in each.

## 4. Robustness of the chosen ones

- **`__slow_large` (main):**
  - Half-life plateau, styled: 1.29 / 1.23 / 1.20 / 1.15 / 1.11 / 1.06 / 1.04 for h = 0-60. Plain: 1.11 to 0.81.
  - Band-edge plateau (ungated): E21, E42 or E84 against E126, E168 or E252 all give 1.13-1.16.
  - Both neutralisations: styled 1.29, plain 1.11, styled-plain P&L correlation 0.87.
  - By year (best gross): 2012 2.79, 2013 1.67, 2014 2.29, 2015 0.08, 2016 1.21, 2017 3.07, 2018 1.06, 2019 0.32, 2020 −0.10, 2021 2.68. That is 9 of 10 years positive.
  - The other half (`__slow_small`) is weaker but positive (0.90 at h0). The gate selects where the band works; it does not create the edge.
- **`__slow` (runner-up, the catalogue's own band):**
  - Flat across half-lives (1.15 to 1.03).
  - Eras (h0): 1.71 / 1.07 / 0.98.
  - By year: 9 of 10 positive (2015 −0.73).
- **`__fast_vw_large` (runner-up, the fast band):**
  - Works at h0 only (1.55, then 0.91 at h2).
  - Eras: 1.99 / 1.39 / 1.47.
  - By year: 9 of 10 positive (2019 −0.12; 2018 only 0.16). Its best months on `ex` are March-April 2020 (+176 and +111 bp).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net | By year (styled, best gross) |
|---|---|---|---|
| `__slow_large` (main) | 2.22 (h10) · 2.14 · 2.24 · 1.8 (event 2.0) · 0.030 · **1.83** | 1.69 (h10) · 1.67 · 2.06 · 2.1 · 0.032 · 1.41 | 2022 2.99, 2023 1.33 |
| `__slow` | 1.54 (h40) · 1.34 · 1.52 · 0.8 · 0.027 · 1.16 | 1.09 (h20) · 0.94 · 1.02 · 0.4 · 0.027 · 0.75 | 2022 2.22, 2023 0.75 |
| `__fast_vw_large` | −0.21 (h60) · −0.49 · −0.21 · −2.4 (event −1.6) · 0.083 · −0.94 | −0.42 (h60) · −0.58 · −0.50 · −1.9 · 0.081 · −1.01 | 2022 0.03, 2023 −0.50 |

- **The slow band holds out of sample**, and the liquid-half gate holds with it.
  - `__slow_large`: 2.14 at h0 and 2.22 at h10, flat across half-lives (2.06-2.22). It is positive in both years, and both legs earn (long 2.0%, short 1.7% a year).
  - Its residual after momentum and reversal (2.24) is as large as its gross.
  - The ungated `__slow` is weaker (1.34 at h0) but positive.
- **The fast band fails on `cf`**, with a negative IC (t −2.4). Its 2012-2021 edge has not carried into 2022-23. That is what the thesis predicts for the fast band ("competed away"), only later than 2009.

## 6. Recommendation

- **Main: `r2_sh3_svr_band_decomposition__slow_large`.**
  - Score: minus the change in the stock's off-exchange short ratio between its two-month and eight-month exponentially weighted means (`E_42 − E_168` of `q*`). It is traded among the more liquid half of the universe, with styled neutralisation, rank, held unsmoothed or lightly smoothed.
  - `ex`: gross 1.29 styled / 1.11 plain (h0), residual 1.11 / 1.06, turnover 3.6% a day at h5, net 0.72 / 0.64.
  - `cf`: 2.14 (h0) / 2.22 (h10), net 1.83.
  - It is 0.57 correlated with SH1's `__ew10` and keeps a gross Sharpe of 0.76 after it. It is the most promising partner for SH1, and it did not share SH1's 2020-21 collapse.
- **Runners-up:**
  - `__slow`: the catalogue's own slow band on all names. `ex` 1.15 / 0.85, `cf` 1.34 (h0) / 1.54 (h40). It is the robust ungated reference.
  - `__fast_vw_large`: the volume-weighted fast band in the more liquid half. It has the best `ex` gross (1.55 at h0) and is uncorrelated with every other short-flow alpha, but it is a one-session signal, turns over about 47% a day, is net-negative at 5 bps, and **failed on `cf`** (−0.49). It is kept for the user to judge as the "fast band" input to the model, not as a standalone strategy.
- **Expressions tried:** 34, all kept in the registry.
- **For the user to judge:**
  - The thesis's ordering holds only in part. Slow is the informative band, as predicted, but base (the long-run level) is the weakest, not one of the strongest. The fast band was strong in 2012-17, faded in 2018-19 and failed in 2022-23, which reads as a late "competed away".
  - Every band is better in the more liquid half. This is the opposite of SH1's level, and it suggests that in illiquid names a rise in off-exchange shorting is more often facilitation than information.
  - The four bands as inputs to the model: their P&L correlations are 0.01-0.58, as the catalogue intended.

## 7. Harness gaps or data problems

- **The leak gate cannot test FINRA-based alphas.** It reports them "untestable" and lets them through, the same gap SH1 reported. I seeded the as-of arrays myself (section 1). Seeding `r2sh_sv` / `r2sh_tv` / `r2sh_sx` as `post_cutoff` in `leak.disk_inputs` would let the gate cover this catalogue.
- **My own seeded check caught a real look-back excess** (`dsv` kernels at 1,000 rows on inputs that read 64 rows back). The gate, which sees these alphas as "untestable", would have let it through.
- `ops.ewm` has no truncation option. A long half-life (168) needs a hand-written truncated kernel, as here (`_ew_trunc`, exact recursive-sum difference). A `max_lag` argument in `ops.ewm` would save each agent from rewriting it.
- No data problems seen. The one `suspect` name-day (GTAT 2014-10-06) is a real bankruptcy move.
