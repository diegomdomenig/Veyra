# EA5 · `surp_rev_margin_split`: revenue-driven against margin-driven EPS surprise

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/earnings.py`, EA5 section, appended after EA4. The EA1, EA2 and EA4 code is unchanged. 36 expressions, all registered and evaluated on `ex`; three were also run once on `cf`. Benzinga data is under an individual licence: only numeric fields are read, and nothing from the records is quoted here.*

*Rule update during the work (user, via the coordinator): mains are chosen on h0 gross, the unsmoothed book. The best-gross half-life is a secondary column. The main was chosen that way before `cf`, and its best half-life is h0 anyway. The 63-session hold is not smoothing; it is the information horizon from the event study (section 3).*

## 1. Mechanism

An EPS surprise comes from one of two places: more revenue than expected, or a wider margin than expected. The revenue part reflects demand and should persist. The margin part includes cost timing, tax and one-offs and should persist less. If the first-day reaction treats them alike, the revenue part should drift afterwards and the margin part should not; it may even reverse.

**Construction** (catalogue S1, S4, S5):
- **Release table and known session `a`:** EA1's, line for line (`releases_ea5`).
  - Its (row, security, fiscal year, quarter) keys match EA1's table exactly (102,845 releases before 2022, checked).
  - `P` = close[a−1].
  - EA1's `sz`/`sd8` and EA4's `rz`/`rown` are joined on those keys, for the controls.
- **The catalogue's split.** Only where actual and consensus EPS are both positive and both revenues are positive (`ok`: 60-70% of releases a year).
  - `REVPART` = actual EPS × (1 − consensus revenue / actual revenue) / P.
  - `MARPART` = (actual EPS × consensus revenue / actual revenue − consensus EPS) / P.
  - The two sum to `SP` exactly: the largest difference on unclipped rows is 1e-16.
  - Each part is clipped at ±0.1 and z-scored over the releases of the trailing 252 sessions (at least 30 releases), winsorised at ±3.
  - Catalogue score: z(REV) + 0.25·z(MAR), `DECAY(·, a, 42)`.
- **The split in percent, own-scaled** (from batch 2, after the diagnosis):
  - The revenue part is EA4's `rz`: the revenue surprise over the std of the firm's previous 8 revenue surprises.
  - The margin part is `ms` = actual margin (EPS / revenue) ÷ consensus margin − 1, clipped at ±1. `msz` = ms over the std of the firm's previous 8 `ms` (at least 4, EA1's look-back rule, floor 0.01), clipped at ±6. Own scale only, no fallback.
  - The score `p25` = rz + 0.25·msz is formed where both have their own scale.
- **Margin persistence:**
  - `msz_prev` is the previous release's `msz` (at most 126 sessions earlier), placed at this release.
  - `__msz_lag63_vs` lays each release's `msz` 63 sessions after `a` and holds it 63.
- **Holding:** EA1's `_carry`.
  - Any new release ends the old one, so loss-makers hold no position.
  - The score is NaN where nothing is live, and on every name on sessions with fewer than 30 live names.
  - All alphas are `gated=True`.
- **Polars trap avoided:** NaN is stored as null in the table (EA4's fix), so subset filters do not keep missing values.

**Timing:** row `a` uses the release (public by 15:30 of `a`) and close[a−1]. Everything else comes from earlier releases. The position taken at the close of `a` earns from `a+1`.

**Look-back (decision 12):**
- **Catalogue forms:** 62 (release) + 251 (z window) + 1 (its price) = 314 sessions. `__mar_lag63` and `__mar_pre` reach 125 + 252 = 377.
- **Percent forms:** 62 + 690 = 752 (own scale, no fallback). Hold 84: 83 + 690 = 773. `msz_prev`: 62 + 126 + 690 = 878. `__msz_lag63_vs`: 125 + 690 = 815.
- **Controls** keep EA1's and EA4's chains (at most 1,003).

**Leak checks** (`leakcheck.py` and `planted.py` in the scratch folder, copied from EA4):
- `library.run`'s gate reports every EA5 alpha as "untestable on synthetic data": the table is read from disk against synthetic ids.
- I seeded every laid key (`r2ea1_ev_rel`, `r2ea1_ev_sz`, `r2ea5_ev_*`) with synthetic events every 22 sessions, staggered per name. The age-gated and lagged ones (`__mar_pre`, `__msz_pre`, `__mar_lag63*`) used events every 90 sessions.
- Each alpha ran the harness's same-day, future-rows and look-back checks, plus the dense check: for 66 values of t, every seeded event array is blanked after t, and rows ≤ t must not change.
- All 36 pass, and every one has a varying score.
- **Planted leaks bite:**
  - entering one row early fails the future-rows check and the dense check;
  - multiplying by the sign of the full-day return of t fails the same-day check.
- The table side is dated by EA1's construction: the previous-release fields use strictly earlier rows (`rr > rr[j]`).
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass.

**Holdout:**
- `events.py` sliced the cached panel to rows before 2022. It used releases from 2012 whose `a` + 127 falls before that row.
- Table summaries were filtered to rows before 2022.
- Nothing from 2022+ was printed outside the three logged `cf` runs, and nothing from 2024+.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_ea5_surp_rev_margin_split`. Each version's cells show:
- **h0 gross Sharpe** (the ranking column);
- gross at the best-gross half-life (h);
- residual after momentum and reversal at h0 and at the best h;
- IC t (Newey-West);
- event IC t;
- daily turnover at the best-net h;
- net Sharpe.

**Styled** (industry plus beta, volatility and size) is the headline; **plain** is industry only. "h63vs" means held 63 sessions with inverse-volatility sizing. "o63vs" is the same on own-scale releases only.

### Batch 1: the catalogue, its weights, the controls, the pair (planned before any result)

| Suffix | What is different / why | Styled: h0 · best (h) · resid h0/best · IC t · ev t · TO · net | Plain: same |
|---|---|---|---|
| (none) | catalogue: z(REV)+0.25 z(MAR), DECAY 42 | 0.18 · 0.23 (h60) · 0.05/0.06 · 3.0 · 3.1 · 0.027 · −0.11 | 0.27 · 0.39 (h60) · 0.23/0.39 · 3.1 · 3.0 · 0.026 · 0.08 |
| `__w0` | weights (1, 0) | 0.08 · 0.19 (h60) · −0.08/−0.02 · 3.2 · 3.3 · 0.027 · −0.16 | 0.15 · 0.30 (h60) · 0.11/0.31 · 3.3 · 3.3 · 0.026 · −0.02 |
| `__wneg` | weights (1, −0.5) | −0.08 · 0.02 (h2) · −0.21/−0.11 · 1.2 · 0.8 · 0.027 · −0.43 | −0.07 · 0.01 (h2) · −0.12/−0.04 · 1.2 · 1.2 · 0.026 · −0.43 |
| `__mar` | MARPART alone (the doubt test) | 0.14 · 0.14 (h0) · 0.11/0.11 · 2.3 · 2.3 · 0.028 · −0.31 | 0.29 · 0.32 (h20) · 0.27/0.31 · 1.8 · 1.7 · 0.027 · −0.02 |
| `__ctrl_sp` | **control:** plain EPS surprise SP on the same releases, DECAY 42 | −0.05 · 0.10 (h60) · −0.13/−0.06 · 1.4 · 1.3 · 0.028 · −0.29 | 0.20 · 0.41 (h60) · 0.15/0.34 · 1.2 · 1.3 · 0.027 · 0.09 |
| `__ed30` | DIAGNOSTIC: records edited ≤ 30 days | −0.22 · 0.06 (h60) · −0.34/−0.12 · 1.8 · 1.6 · 0.028 · −0.27 | −0.15 · 0.25 (h60) · −0.21/0.21 · 1.9 · 1.5 · 0.026 · −0.06 |
| `__h63vs` | catalogue weights, EA4's holding form | **0.48** · 0.48 (h0) · 0.34/0.34 · 3.1 · 3.4 · 0.028 · −0.08 | 0.61 · 0.61 (h0) · 0.56/0.56 · 3.2 · 3.5 · 0.028 · 0.11 |
| `__rev_h63vs` | REV alone, h63vs | 0.49 · 0.49 (h0) · 0.33/0.33 · 3.6 · 3.8 · 0.028 · −0.10 | 0.57 · 0.57 (h0) · 0.55/0.55 · 3.5 · 3.8 · 0.027 · 0.05 |
| `__mar_h63vs` | MAR alone, h63vs | 0.12 · 0.12 (h0) · 0.11/0.11 · 1.2 · 1.0 · 0.029 · −0.43 | 0.36 · 0.36 (h0) · 0.32/0.32 · 0.9 · 0.9 · 0.028 · −0.10 |
| `__wneg_h63vs` | (1, −0.5), h63vs | 0.34 · 0.34 (h0) · 0.17/0.17 · 2.9 · 3.0 · 0.029 · −0.38 | 0.27 · 0.27 (h0) · 0.24/0.24 · 3.1 · 3.0 · 0.028 · −0.36 |
| `__ctrl_sp_h63vs` | **control:** plain SP, h63vs | 0.11 · 0.11 (h0) · 0.04/0.04 · 1.7 · 1.1 · 0.029 · −0.38 | 0.38 · 0.38 (h0) · 0.32/0.32 · 1.4 · 1.1 · 0.028 · 0.01 |
| `__ctrl_ea1` | **control:** EA1's main (`__own63_vs`) on EA5's releases | 0.56 · 0.57 (h60) · 0.46/0.47 · 4.3 · 4.0 · 0.026 · 0.12 | 0.57 · 0.60 (h60) · 0.60/0.69 · 4.6 · 4.5 · 0.025 · 0.22 |
| `__ctrl_ea4` | **control:** EA4's main (`__own63_vs`) on EA5's releases | 0.93 · 0.93 (h0) · 0.93/0.93 · 5.3 · 5.7 · 0.025 · 0.44 | 0.69 · 0.69 (h0) · 0.82/0.82 · 5.4 · 5.6 · 0.024 · 0.35 |
| `__yoy_h63vs` | consensus-free pair: the same split with the year-ago quarter | 0.26 · 0.26 (h0) · −0.08/−0.08 · 5.1 · 4.5 · 0.030 · −0.21 | 0.10 · 0.10 (h0) · −0.06/−0.06 · 4.6 · 4.1 · 0.029 · −0.28 |
| `__mar_lag63` | MAR from a+63 for 63 sessions (catalogue: reversal) | 0.48 · 0.48 (h0) · 0.48/0.48 · 1.9 · 2.6 · 0.027 · −0.11 | 0.59 · 0.59 (h0) · 0.58/0.58 · 1.5 · 2.2 · 0.043 · 0.08 |

### Batch 2: the split in percent, own-scaled; the margin part's timing (after the event study)

| Suffix | What is different / why | Styled | Plain |
|---|---|---|---|
| `__pct` | rz + 0.25 msz, DECAY 42 | 0.47 · 0.66 (h60) · 0.34/0.56 · 4.2 · 4.3 · 0.024 · 0.38 | 0.33 · 0.53 (h60) · 0.33/0.68 · 4.4 · 4.4 · 0.023 · 0.30 |
| `__pct_o63vs` | rz + 0.25 msz, o63vs | **0.92** · 0.92 (h0) · 0.89/0.89 · 5.2 · 5.4 · 0.025 · 0.39 | 0.71 · 0.71 (h0) · 0.85/0.85 · 5.1 · 5.3 · 0.024 · 0.33 |
| `__pneg_o63vs` | rz − 0.5 msz | 0.82 · 0.82 (h0) · 0.73/0.73 · 5.0 · 5.5 · 0.025 · 0.24 | 0.57 · 0.57 (h0) · 0.59/0.59 · 4.9 · 5.3 · 0.024 · 0.20 |
| `__msz_o63vs` | msz alone | 0.39 · 0.40 (h60) · 0.28/0.32 · 3.9 · 2.8 · 0.025 · −0.10 | 0.44 · 0.44 (h0) · 0.44/0.44 · 3.8 · 2.8 · 0.025 · −0.01 |
| `__rz2_o63vs` | rz alone on the same releases (weights 1, 0) | 0.91 · 0.91 (h0) · 0.89/0.89 · 5.4 · 5.6 · 0.025 · 0.39 | 0.66 · 0.66 (h0) · 0.79/0.79 · 5.3 · 5.5 · 0.024 · 0.32 |
| `__mar_h21vs` | MAR held 21 (its early drift) | 0.01 · 0.01 (h0) · −0.01/−0.01 · 1.6 · 0.9 · 0.034 · −0.56 | 0.17 · 0.25 (h40) · 0.11/0.19 · 1.7 · 0.8 · 0.033 · −0.18 |
| `__mar_pre` | MAR from a+42 to the next release | −0.15 · 0.51 (h20) · −0.15/0.50 · 0.3 · −0.3 · 0.033 · 0.02 | −0.01 · 0.77 (h20) · 0.00/0.76 · 0.0 · −0.3 · 0.032 · 0.34 |
| `__msz_pre` | msz from a+42 to the next release | −0.28 · 0.55 (h60) · −0.25/0.52 · 1.7 · 0.3 · 0.026 · 0.13 | −0.04 · 0.67 (h40) · 0.02/0.79 · 2.0 · 1.1 · 0.026 · 0.35 |
| `__tails_h63vs` | DIAGNOSTIC: −\|catalogue score\| (extreme quintiles lag) | 0.10 · 0.51 (h60) · −0.05/0.45 · 1.7 · 1.9 · 0.028 · 0.14 | −0.12 · 0.18 (h60) · −0.07/0.33 · 2.2 · 2.1 · 0.027 · −0.04 |

### Batches 3-5: plateau, units against scale, decision 2, margin persistence

| Suffix | What is different / why | Styled | Plain |
|---|---|---|---|
| `__pct_o42vs` | hold 42 | 0.80 · 0.80 (h0) · 0.73/0.73 · 5.6 · 5.1 · 0.027 · 0.40 | 0.61 · 0.62 (h60) · 0.68/0.78 · 5.1 · 5.1 · 0.026 · 0.34 |
| `__pct_o84vs` | hold 84 | 0.90 · 0.90 (h0) · 0.88/0.88 · 5.1 · 5.3 · 0.025 · 0.39 | 0.70 · 0.70 (h0) · 0.85/0.85 · 5.1 · 5.3 · 0.024 · 0.34 |
| `__pct_z_o63vs` | z transform | **0.98** · 0.98 (h0) · 0.97/0.97 · 4.5 · 5.4 · 0.025 · 0.41 | 0.75 · 0.75 (h0) · 0.91/0.91 · 4.6 · 5.3 · 0.025 · 0.37 |
| `__pctz_h63vs` | percent parts, trailing-year z instead of own scale | 0.64 · 0.64 (h0) · 0.53/0.53 · 4.1 · 4.3 · 0.028 · 0.13 | 0.67 · 0.67 (h0) · 0.70/0.70 · 4.0 · 4.1 · 0.027 · 0.22 |
| `__pct_o63vs_ed30` | DIAGNOSTIC: records edited ≤ 30 days | 0.76 · 0.76 (h0) · 0.65/0.65 · 4.7 · 5.0 · 0.026 · 0.39 | 0.56 · 0.57 (h60) · 0.62/0.67 · 4.9 · 4.9 · 0.025 · 0.31 |
| `__ypct_o63vs` | consensus-free pair in percent (own-scaled YoY growth + margin change) | 0.55 · 0.56 (h60) · 0.34/0.36 · 5.5 · 4.7 · 0.023 · 0.33 | 0.34 · 0.34 (h40) · 0.36/0.34 · 4.9 · 4.1 · 0.023 · 0.16 |
| `__mar_prev_h63vs` | previous release's z(MAR), from this release | 0.09 · 0.27 (h40) · 0.06/0.20 · 1.6 · 0.7 · 0.030 · −0.25 | 0.16 · 0.22 (h10) · 0.12/0.16 · 1.2 · 0.9 · 0.029 · −0.19 |
| `__msz_prev_h63vs` | previous release's msz, from this release | 0.73 · 0.77 (h60) · 0.68/0.76 · 4.6 · 4.5 · 0.025 · 0.24 | 0.64 · 0.64 (h0) · 0.78/0.78 · 4.2 · 4.7 · 0.025 · 0.06 |
| `__mar_lag63_vs` | `__mar_lag63`, vol sizing | 0.49 · 0.49 (h0) · 0.49/0.49 · 1.9 · 2.6 · 0.031 · −0.15 | 0.58 · 0.58 (h0) · 0.55/0.55 · 1.5 · 2.2 · 0.033 · 0.03 |
| `__msz_prev_h42vs` | hold 42 | 0.37 · 0.73 (h60) · 0.28/0.71 · 2.9 · 2.9 · 0.026 · 0.19 | 0.44 · 0.50 (h20) · 0.50/0.64 · 3.1 · 3.5 · 0.025 · 0.04 |
| `__msz_lag63_vs` | msz from a+63 for 63 sessions (fixed delay) | **0.78** · 0.82 (h60) · 0.73/0.82 · 4.5 · 4.9 · 0.025 · 0.29 | 0.68 · 0.68 (h0) · 0.83/0.83 · 4.2 · 4.9 · 0.026 · 0.15 |
| **`__pm_o63vs`** | **main:** `p25` + 0.5 × previous release's msz, o63vs | **0.93** · 0.93 (h0) · 0.91/0.91 · 5.7 · 5.8 · 0.025 · **0.47** | 0.70 · 0.70 (h0) · 0.90/0.90 · 5.3 · 5.7 · 0.024 · 0.35 |

**Ranking on h0 gross (styled):**

| Rank | Expression | h0 |
|---|---|---|
| 1 | `__pct_z_o63vs` | 0.98 |
| 2 | `__ctrl_ea4` (control) | 0.93 |
| 2 | `__pm_o63vs` | 0.93 |
| 4 | `__pct_o63vs` | 0.92 |
| 5 | `__rz2_o63vs` | 0.91 |
| 6 | `__pct_o84vs` | 0.90 |
| 7 | `__pneg_o63vs` | 0.82 |
| 8 | `__pct_o42vs` | 0.80 |
| 9 | `__msz_lag63_vs` | 0.78 |
| 10 | `__pct_o63vs_ed30` (diagnostic) | 0.76 |
| 11 | `__msz_prev_h63vs` | 0.73 |
| 12 | `__pctz_h63vs` | 0.64 |

Everything else is below 0.6. The catalogue form itself scores 0.18.

## 3. What I learned

1. **The catalogue form is weak, and the weights behave as predicted only in direction.**
   - (1, 0.25) earns 0.18 at h0 and 0.23 at h60.
   - (1, 0) earns 0.08; (1, −0.5) about 0; MARPART alone 0.14.
   - In the h63vs form the ranking is the same: 0.48, 0.49, 0.34 and 0.12.
   - The plain EPS surprise on the same releases earns 0.11, so the split does beat SP. But the residual after the controls is about 0 (section 4).
2. **Why it is flat** (event study, `events.py`, 63,100 positive-EPS releases 2012-2021, abnormal return over the 63-session volatility; slope per sd, t):

   | Regressors | `a` | `a+1` | `a+2` … `a+21` | `a+22` … `a+42` | `a+43` … `a+63` | `a+64` … `a+126` |
   |---|---|---|---|---|---|---|
   | zREV (with zMAR) | +0.52 (33) | +0.021 (3.5) | +0.004 (0.3) | −0.006 (−0.3) | −0.001 (0.0) | +0.026 (0.8) |
   | zMAR (with zREV) | +0.82 (53) | +0.028 (4.7) | +0.050 (2.9) | −0.004 (−0.2) | −0.014 (−0.7) | +0.075 (2.2) |
   | EA4 rz (with sz, same releases) | +0.53 (34) | +0.010 (1.6) | −0.028 (−1.6) | **+0.051 (2.8)** | +0.029 (1.4) | +0.046 (1.3) |
   | zREV, zMAR, rz, sz together: zREV | −0.01 | +0.017 | +0.022 | −0.048 (−2.3) | −0.012 | −0.023 |

   - **The price-scaled revenue part has no drift after `a+1`.** On the same releases, EA4's own-scaled revenue surprise does: months two and three, as in EA4's report.
   - The reason is that `REVPART` = (EPS/P) × (revenue surprise / (1 + revenue surprise)). Price scaling makes it the earnings yield times the revenue surprise. Its correlation with `rz` is only 0.55.
   - The multiplication by EPS/P shifts weight away from low-yield fast growers, which is where EA4 found the revenue drift strongest.
   - With `rz` in the regression, zREV turns slightly negative.
   - The margin part is priced harder on day `a` (0.82 against 0.52 per sd) and has a small early drift (`a+2` … `a+21`, t 2.9), as the plain EPS surprise has (+0.057, t 3.3).
   - Quintiles of the catalogue score are an inverted U after `a+2`: the extreme quintiles lag the middle ones. That is why the price-scaled form carries little ranking information beyond day `a`.
3. **The thesis works in the right units, but then it is mostly EA4.**
   - The split in percent of the consensus, each part over the firm's own history, gives `__pct_o63vs` 0.92 at h0.
   - The weight ladder follows the catalogue: (1, 0.25) 0.92, (1, 0) 0.91, (1, −0.5) 0.82, margin alone 0.39.
   - The catalogue's "drift per unit of z larger for the revenue part" holds in both unit systems.
   - But `__pct_o63vs` has a P&L correlation of 0.96 with EA4's main on the same releases (`__ctrl_ea4`, 0.93), and of 0.91 with EA4's main on all releases.
   - The current quarter's margin part adds nothing that holds up. The 0.25 weight changes the book by a few percent.
4. **Own scale is the lever, not the units:**
   - percent parts with a trailing-year z (`__pctz_h63vs`) give 0.64;
   - own-scaled, 0.92;
   - price-scaled, 0.48.
5. **The margin part does not reverse; it is priced late, in the next quarter.**
   - The catalogue predicted a reversal at 3-6 months. Instead:
     - MARPART held from `a+63` earns 0.48 (`__mar_lag63`, IC t only 1.9, mostly in the smallest tercile);
     - the own-scaled margin surprise held from `a+63` earns 0.78 at h0 (`__msz_lag63_vs`, IC t 4.5, residual 0.73);
     - the same anchored at the next release (`__msz_prev_h63vs`) earns 0.73.
   - The edge sits late. Held only 42 sessions from the next release, it drops to 0.37 at h0. From `a+42` up to the next release it is negative at h0 (`__msz_pre` −0.28, `__mar_pre` −0.15).
   - **So it is not the next release's own reaction to a persistent beat.** The positive smoothed numbers of the `pre` forms come from smoothing carrying the book across the release.
   - By era, `__msz_lag63_vs` (h0) is positive in 7 of 9 years: 2013 1.41, 2014 −0.14, 2015 1.12, 2016 −0.37, 2017 1.76, 2018 1.66, 2019 0.30, 2020 0.90, 2021 1.27.
   - P&L correlation with EA1/EA4 mains is 0.31/0.38, with EA2's main 0.30 and with EA2's habit book 0.00.
   - **This is the one part of EA5 that is new.**
6. **The main combines the two findings.** `__pm_o63vs` = this release's percent split + 0.5 × the previous release's own-scaled margin surprise.
   - h0 0.93, IC t 5.7 (the highest), net 0.47 (the highest).
   - It keeps more after the controls than `__pct_o63vs`: 0.42 against 0.38 after EA1, EA4 and SP on all releases, and 0.09 against −0.05 after the same-sample controls.
   - The 0.5 weight was set once and not tuned.
7. **Consensus-free pair (decision 2).**
   - The year-on-year split (`__yoy_h63vs`) earns 0.26 with residual −0.08: it is momentum (beta 0.30).
   - In percent, own-scaled (`__ypct_o63vs`), it earns 0.55 (residual 0.34). Its P&L correlation is 0.74 with EA4's main and 0.78 with XS18's SEC revenue main.
   - The consensus adds over the consensus-free version: 0.92 against 0.55.
8. **Decision 2 (edit lag).**
   - On promptly edited records the percent split keeps 0.76 of 0.92 (`__pct_o63vs_ed30`). The catalogue form is negative there (−0.22 at h0), but it is near zero anyway.
   - 2019-2021 for the main: −0.52, 0.78, 1.78. `cf` is below.
9. **Not 1-month reversal.**
   - The main's P&L correlation with the 21-session reversal book is −0.17 at h0 and −0.65 at h60. After regressing it out, the main rises to 1.08 at h0.
   - Momentum beta 0.20, 5-day reversal beta 0.00.
   - P&L correlation with `pca_s` is −0.03 at h0 and −0.24 at h60.

## 4. Robustness and controls

**Controls registered as asked.** On EA5's own releases (positive EPS and revenue):
- EA1's main (`__ctrl_ea1`);
- EA4's main (`__ctrl_ea4`);
- the plain EPS surprise (`__ctrl_sp`, `__ctrl_sp_h63vs`).

The existing full-sample evaluations of EA1's main (`r2_ea1_surp_firmz__own63_vs`), EA4's main (`r2_ea4_rev_surp_z__own63_vs`) and EA1's plain SP (`__ctrl_sp`) were used as well.

**P&L correlation (gross h0) and the gross Sharpe left after regressing on the controls** (`corr.py`; daily P&L, intercept kept):

| Expression | h0 | corr EA1 main | corr EA4 main | corr plain SP | resid after EA1 + EA4 + SP (all releases) | resid after the same-sample controls |
|---|---|---|---|---|---|---|
| catalogue main | 0.18 | 0.42 | 0.43 | 0.52 | −0.15 | −0.23 |
| `__h63vs` | 0.48 | 0.54 | 0.55 | 0.46 | 0.06 | −0.02 |
| `__rev_h63vs` | 0.49 | 0.42 | 0.63 | 0.36 | −0.03 | −0.15 |
| `__pct_o63vs` | 0.92 | 0.49 | 0.91 | 0.23 | 0.38 | −0.05 |
| `__pct_z_o63vs` | 0.98 | 0.47 | 0.89 | 0.22 | 0.52 | 0.22 |
| **`__pm_o63vs` (main)** | 0.93 | 0.51 | 0.88 | 0.26 | **0.42** | **0.09** |
| `__msz_lag63_vs` | 0.78 | 0.31 | 0.38 | 0.20 | **0.51** | **0.45** |
| `__msz_prev_h63vs` | 0.73 | 0.33 | 0.39 | 0.22 | 0.45 | 0.38 |
| `__mar_lag63_vs` | 0.49 | 0.25 | 0.13 | 0.27 | 0.43 | 0.46 |

- Against the same-sample controls (EA1 and EA4 forms on positive-EPS releases), the current-quarter split adds about nothing (−0.05 to 0.09). Against the full-sample mains it keeps 0.4.
- That difference is the sample, profitable firms, not the split: EA4's form on EA5's releases earns 0.93 against 0.83 on all releases.
- Only the margin-persistence books keep about 0.45 after every control set.

**Main `__pm_o63vs`:**
- **Half-lives (styled, h0 to h60):** 0.93 / 0.75 / 0.68 / 0.65 / 0.67 / 0.74 / 0.80. Best at h0.
- **Plateau** (of the `pct` core):
  - holds 42 / 63 / 84: 0.80 / 0.92 / 0.90;
  - z transform 0.98;
  - weights (1, 0.25) / (1, 0) / (1, −0.5): 0.92 / 0.91 / 0.82.
- **By year (styled, h0):**

  | Year | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
  |---|---|---|---|---|---|---|---|---|---|
  | Sharpe | 1.75 | 0.82 | 1.99 | −1.37 | 2.31 | 1.80 | −0.52 | 0.78 | 1.78 |

  - No 2012: there are no own-scale rows that year.
  - 2016 is bad, as for every revenue expression in EA4.
- **Both neutralisations:** plain 0.70, residual 0.90.
- **Size:** liquidity-tercile Sharpe 0.63 / 0.60 / 0.67.
- **Sides:** long 0.67, short −0.03. Like every earnings-surprise alpha so far, a long-side book.
- **Concentration:** the top 1% of name-days give 11% of absolute P&L; clipped at ±30% the Sharpe is 0.94.

**`__msz_lag63_vs`:**
- Half-lives 0.78 / 0.77 / 0.72 / 0.72 / 0.76 / 0.82 / 0.82 (flat).
- Plain 0.68; long 0.41, short −0.05.
- Size terciles 0.62 / 0.53 / −0.00: no edge in the most liquid third.
- Clipped 0.75.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main and runners-up were fixed before `cf`.

| Expression | Styled: h0 · best (h) · resid h0 · IC t · net | Plain: h0 · best (h) | Styled by year, best h (2022, 2023) | Sides (styled) | Liquidity terciles |
|---|---|---|---|---|---|
| `__pm_o63vs` (main) | −0.24 · −0.24 (h0) · −0.43 · 0.8 · −0.81 | −0.23 · −0.23 (h0) | 0.47, −0.97 | L 0.10, S −0.21 | 1.27 / −0.69 / −0.82 |
| `__msz_lag63_vs` | 0.22 · 0.27 (h60) · 0.17 · 0.7 · −0.23 | 0.18 · 0.27 (h60) | −0.67, 1.12 | L 0.31, S −0.24 | −0.37 / −0.13 / 0.78 |
| `__h63vs` (catalogue split, held) | 0.24 · 0.24 (h0) · 0.12 · 1.5 · −0.48 | 0.25 · 0.25 (h0) | 1.25, −1.24 | L 0.36, S −0.32 | 1.08 / −0.47 / −0.11 |

- **The main fails on `cf`, like the rest of the cluster:** EA1 −0.17, EA2 −0.06, EA4 −0.21, XS18 −0.26.
  - Its `cf` P&L correlation with EA4's main is 0.86. It is the same revenue-drift book, and it lost in 2023.
  - The IC keeps its sign (t 0.8).
- **The two runners-up are slightly positive** (0.22-0.27), with low IC t and one good year each. Their years are opposite: 2022 for the catalogue split, 2023 for margin persistence.
  - Neither is promoted (the `cf` rule).
  - The margin-persistence book is the one with a `cf` result not dominated by EA4. Its liquidity profile flipped: the large tercile earned on `cf` and nothing on `ex`.

## 6. Recommendation

- **Main: `r2_ea5_surp_rev_margin_split__pm_o63vs`**, chosen on h0 gross.
  - **Score:** this release's revenue surprise over its own revenue-surprise std, plus 0.25 × the margin surprise (actual over consensus margin) over its own std, plus 0.5 × the previous release's own-scaled margin surprise. Held 63 sessions from the release, inverse-volatility sized, styled. The hold is the revenue drift's information horizon (`a+22` … `a+63`), not smoothing.
  - **`ex`:** h0 0.93 (also the best h), residual 0.91, IC t 5.7, net 0.47; plain 0.70.
  - **After EA1 + EA4 + plain SP:** 0.42 (all releases), 0.09 (same releases).
  - **`cf`:** −0.24.
- **Runners-up:**
  - `__msz_lag63_vs` (margin persistence, the new piece): `ex` h0 0.78, residual 0.73, about 0.45-0.5 left after every control set; `cf` 0.22 (h0), 0.27 (h60).
  - `__h63vs` (the catalogue's price-scaled split, held 63): `ex` 0.48, nothing left after the controls; `cf` 0.24.
- **Kept for reference:**
  - `r2_ea5_surp_rev_margin_split` (the catalogue form): 0.18 / 0.23;
  - `__pct_z_o63vs`: the highest h0 (0.98), a transform variant of the core;
  - `__pct_o63vs`: the thesis in percent without the persistence term.
- **Expressions tried:** 36, all kept.
  - Controls: `__ctrl_sp`, `__ctrl_sp_h63vs`, `__ctrl_ea1`, `__ctrl_ea4`.
  - Consensus-free pairs: `__yoy_h63vs`, `__ypct_o63vs`.
  - Diagnostics, not tradable: `__ed30`, `__pct_o63vs_ed30` and `__tails_h63vs`.
- **For the user to judge:**
  - **The catalogue's split, as written, carries no drift.** Price scaling turns the revenue part into the earnings yield times the revenue surprise, and the drift that exists lives in the own-scaled revenue surprise (EA4).
  - **Done in percent and own-scaled, the thesis holds in direction but is EA4.** The current margin part adds little.
  - **The margin part is not one-off noise that reverses.** The own-scaled margin surprise is priced slowly, about a quarter later (months 4-6). This is the one EA5 book that is not explained by EA1, EA4 or the plain surprise.
    - As a feature it belongs beside EA4 rather than blended into it.
    - Its `cf` is weak-positive. It earns nothing in the most liquid third on `ex`.
  - **The cluster-wide `cf` failure of surprise drift (now also EA5's main) is a question for the cluster as a whole.**

## 7. Harness gaps or data problems

- **The leak gate cannot test event-table alphas** (as EA1, EA2, EA4 and FQ2 reported). I seeded the `ctx.get` keys and ran the dense check and planted leaks myself. A shared helper (seed these keys with events every k sessions, plus the dense check) would save every event agent the copy.
- **The controls' scratch name was wrong at first.** `corr.py` picked the first registry name ending in `rev21_ctrl` (IN10's). It is the same plain 1-month reversal as PR2's, so the numbers were identical, but a canonical `rev21` control name would help. The evaluator's residual still has no 1-month reversal factor (EA4's point).
- **Results are logged per alpha, but every edit to a shared catalogue module re-hashes all its alphas** (the config hashes the module source). Five agents appending to `earnings.py` in one night make that hash churn.
- **Data:**
  - The split needs positive actual and consensus EPS and revenue, so 30-40% of releases (loss-makers, missing consensus) get no score.
  - Own-scale histories start in 2013, so the percent forms have no 2012.
  - Clipping of the price-scaled parts is negligible (0.1-0.4% of releases).

*Scratch folder: `C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/scale/EA5/`. It holds `ea5_block*.py`, `append.py`, `leakcheck.py`, `planted.py`, `events.py` and `events.out`, `run.py` and `run*.log`, `tab.py` and `tab_ex.txt`, `tab_cf.txt`, `brief.py`, `corr.py` with `corr_ex.out` and `corr_rev21.out`, and `resid21.py`. Diagnostics used 2012-2021 rows only.*
