# EA4 · `rev_surp_z`: revenue surprise scaled by the firm's own history

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/earnings.py` (EA4 section, appended after EA2; EA1 and EA2 code unchanged). 40 expressions, all registered and evaluated on `ex`. Three were also run once on `cf`. Benzinga data is under an individual licence: only numeric fields are read, and nothing from the records is quoted here.*

## 1. Mechanism

Revenue is harder to manage than EPS, and its surprises persist longer (Jegadeesh & Livnat 2006). If investors under-react to the revenue surprise separately from the EPS surprise, the price should drift after the release in the direction of the revenue surprise. Scaling it by the firm's own revenue-surprise volatility says how unusual the news is.

**Construction** (catalogue S1, S4, S5):
- **Release table and known session `a`:** exactly EA1's (see `EA1.md` section 1).
  - The table is rebuilt in `releases_ea4` with the revenue fields, because EA1's table does not keep them.
  - The dating code is EA1's, line for line. Its (row, security, fiscal year, quarter) keys match EA1's table exactly: 124,001 releases on the panel, checked.
- **`RS`** = actual / consensus revenue − 1 (consensus > 0), clipped at ±0.5.
  - About 2.9% of 2012-2021 releases hit the clip. Most are firms with tiny revenue, such as biotech collaboration revenue.
- **`RZ`** = RS / max(std of the firm's previous 8 RS, 0.002), clipped at ±6. The std needs at least 4 previous values.
  - With fewer than 4, the scale is the median of that std over the trailing 252 sessions. Where no release has 4, that median is taken over stds with at least 2, as in EA1.
  - 4.3% of RZ hit ±6.
  - "Own scale" (`rown`) means the release has at least 4 previous RS. That is 24% of releases in 2013, 75% in 2014 and 80-86% from 2015.
- **Holding:** catalogue form `DECAY(RZ, a, 42)`.
  - Any new release ends the old one, as in EA1.
  - The score is NaN where no release is live, and on every name on sessions with fewer than 30 live names.
  - All alphas are `gated=True`.
- **Other fields:**
  - `gr`: year-on-year revenue growth;
  - `loss`: actual EPS < 0;
  - the revenue consensus in dollars;
  - `fin`: 2-digit SIC 60-64 at `a`;
  - EA1's `sz` joined on the same keys;
  - `rm4`: the mean of the current and previous 3 RS over the own std, own scale only.
- **Pitfall fixed before any run:** polars ranks NaN above every number, so a filter like `gr >= 0.15` keeps releases with no value. The table stores nulls instead of NaN.

**Timing:**
- Row `a` uses the release (public by 15:30 of `a`). The revenue surprise needs no price.
- The liquidity rank is delayed one session. The 15:30 reaction (`__xear_o63vs`) is EA1's, read at `a`.
- The position taken at the close of `a` earns from `a+1`.

**Look-back (decision 12):**
- A score reads its release at most 62 sessions back (83 for the 84-session holds).
- The RS std reads previous releases at most 690 sessions back, by EA1's rule.
- The fallback median adds 251 more: 62 + 251 + 690 = 1,003.
- Own-scale scores use no fallback, so a hold of 84 is 83 + 690 = 773. `rm4` reads its previous 3 RS within the same 690.
- The catalogue's variant (c), a residual over the trailing year's releases, would chain 62 + 251 + 251 + 690 > 1,008. I ran it as a per-session cross-sectional residual on the live names instead (`__xsz`, `__xsz_o63vs`).

**Leak checks** (`leakcheck.py`, `planted.py` in the scratch folder):
- `leak.check_alpha` (and the gate in `library.run`) reports every EA4 alpha as "untestable on synthetic data": the release table is read from disk against synthetic ids.
- I ran the checks myself on all 40. I seeded the laid arrays the alphas read through `ctx.get` (`r2ea1_ev_rel`, `r2ea1_ev_sz`, `r2ea4_ev_*`) with synthetic events every 22 sessions, staggered per name.
  - **Harness checks:** same-day, future rows, and the look-back cap.
  - **Dense check:** for 66 values of t, every seeded event array is blanked after t, and the score at rows ≤ t must not change.
  - The age-gated pair (`__skip21`, `__first21`) was rerun with events every 60 sessions, so that ages 0-59 occur.
  - All 40 pass, and every one has a varying score.
- **Planted leaks** confirm that the seeded checks bite:
  - entering one row early fails the future-rows check and the dense check;
  - a score multiplied by the sign of the full-day return of t fails the same-day check.
- `revenue_sue` (`__ctrl_rsue*`, `__xrsue_o63vs`) comes from the synthetic fundamentals, so the checks cover it.
- The release side is dated by EA1's construction and its dating check.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass.

**Holdout:**
- The event study (`events.py`) sliced the cached panel to rows before 2022. It kept releases from 2012 whose `a` + 64 is before that row.
- The table checks (`sanity.py`) were filtered to rows before 2022.
- No 2022+ value was printed outside the logged `cf` runs, and nothing from 2024+.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_ea4_rev_surp_z`. Each version's cells show:
- gross Sharpe at the best-gross half-life (h);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal, at the best-gross h and at h0;
- IC t (Newey-West);
- event IC t (over live names);
- daily turnover at the best-net h;
- net Sharpe.

**Styled** (industry plus beta, volatility and size) is the headline; EA4 is not a style thesis. **Plain** is industry only. "o63vs" = own scale, HOLD 63, inverse-volatility sizing (EA1's three levers).

### Batch 1: the catalogue and its variants, planned before any result

| Suffix | What is different / why | Styled | Plain |
|---|---|---|---|
| (none) | catalogue (a): RZ, DECAY 42 | 0.45 (h60) · 0.15 · 0.23/−0.05 · 4.3 · 4.1 · 0.028 · 0.18 | 0.42 (h60) · 0.17 · 0.45/0.13 · 4.4 · 4.4 · 0.027 · 0.19 |
| `__rs` | (b) raw RS, unscaled: **the raw-surprise control** | 0.20 (h60) · −0.14 · −0.13/−0.42 · 3.6 · 3.2 · 0.028 · −0.07 | 0.20 (h60) · −0.05 · 0.11/−0.18 · 3.8 · 3.5 · 0.027 · −0.03 |
| `__xsz` | (c) RZ less its cross-sectional fit on EA1's SZ (live names) | 0.49 (h60) · 0.18 · 0.27/−0.03 · 3.5 · 3.4 · 0.028 · 0.21 | 0.41 (h60) · 0.16 · 0.36/0.07 · 3.5 · 3.4 · 0.027 · 0.17 |
| `__hold63` | (d) HOLD 63 | 0.47 (h0) · 0.47 · 0.29/0.29 · 5.5 · 5.4 · 0.026 · 0.20 | 0.42 (h60) · 0.36 · 0.46/0.39 · 5.6 · 5.5 · 0.025 · 0.20 |
| `__xfin` | (e) without banks and insurers (SIC 60-64) | 0.44 (h60) · −0.04 · 0.23/−0.29 · 4.0 · 3.5 · 0.029 · 0.20 | 0.43 (h60) · 0.02 · 0.47/−0.05 · 4.1 · 3.8 · 0.028 · 0.23 |
| `__own` | own scale only (EA1's lever) | 0.50 (h60) · 0.25 · 0.32/0.07 · 4.5 · 4.3 · 0.025 · 0.26 | 0.42 (h60) · 0.24 · 0.46/0.24 · 4.7 · 4.8 · 0.024 · 0.21 |
| `__vs` | inverse-volatility sizing | 0.60 (h60) · 0.49 · 0.46/0.37 · 4.3 · 4.1 · 0.031 · 0.28 | 0.57 (h60) · 0.47 · 0.67/0.50 · 4.4 · 4.4 · 0.030 · 0.30 |
| `__own63_vs` | EA1's three levers together | 0.83 (h0) · 0.83 · 0.82/0.82 · 5.8 · 5.8 · 0.026 · 0.35 | 0.64 (h0) · 0.64 · 0.76/0.76 · 5.9 · 6.0 · 0.025 · 0.31 |
| `__large` | more liquid half (fixed at `a`) | 0.56 (h60) · 0.11 · 0.43/−0.08 · 4.7 · 4.7 · 0.027 · 0.32 | 0.65 (h60) · 0.33 · 0.75/0.29 · 5.0 · 4.8 · 0.026 · 0.44 |
| `__small` | less liquid half | 0.19 (h60) · 0.12 · −0.08/−0.01 · 2.9 · 2.0 · 0.029 · −0.07 | 0.23 (h60) · 0.07 · 0.18/0.06 · 3.2 · 2.3 · 0.028 · 0.00 |
| `__minrev` | revenue consensus ≥ $50M a quarter (revenue ill-defined below) | 0.55 (h60) · 0.19 · 0.40/−0.01 · 4.0 · 3.9 · 0.027 · 0.28 | 0.49 (h60) · 0.15 · 0.57/0.10 · 4.0 · 4.1 · 0.026 · 0.27 |
| `__growth` | revenue growth ≥ 15% (catalogue: stronger) | 0.71 (h40) · −0.03 · 0.59/−0.12 · 2.7 · 1.7 · 0.030 · 0.46 | 0.77 (h40) · 0.00 · 0.83/0.00 · 3.4 · 2.0 · 0.028 · 0.54 |
| `__loss` | loss-makers (catalogue: stronger) | 0.12 (h60) · −0.02 · −0.03/−0.08 · 2.4 · 0.9 · 0.041 · −0.04 | 0.26 (h10) · −0.13 · 0.25/−0.14 · 3.4 · 1.6 · 0.036 · 0.11 |
| `__z` | z instead of rank | 0.43 (h60) · 0.21 · 0.22/0.06 · 3.4 · 3.2 · 0.029 · 0.18 | 0.40 (h60) · 0.20 · 0.42/0.19 · 3.7 · 3.9 · 0.028 · 0.18 |
| `__ctrl_rsue` | SEC `revenue_sue`, DECAY 42 (decision 2's consensus-free pair) | 0.48 (h40) · 0.22 · 0.22/−0.13 · 4.6 · 4.4 · 0.026 · 0.29 | 0.33 (h20) · 0.18 · 0.29/0.09 · 4.3 · 4.4 · 0.023 · 0.18 |
| `__ed30` | DIAGNOSTIC: records edited ≤ 30 days after | 0.40 (h60) · 0.03 · 0.18/−0.16 · 4.1 · 2.9 · 0.029 · 0.13 | 0.38 (h60) · 0.01 · 0.38/−0.05 · 4.0 · 3.0 · 0.028 · 0.15 |
| `__edlate` | DIAGNOSTIC: records edited > 2 years after | 0.71 (h2) · 0.62 · 0.67/0.57 · 3.1 · 3.3 · 0.031 · 0.35 | 0.89 (h2) · 0.70 · 0.92/0.70 · 3.4 · 3.7 · 0.027 · 0.58 |

### Batch 2: after the event study (section 3)

| Suffix | What is different / why | Styled | Plain |
|---|---|---|---|
| `__own63` | own, HOLD 63, rank sizing (lever by lever) | 0.60 (h0) · 0.60 · 0.49/0.49 · 5.8 · 5.8 · 0.023 · 0.32 | 0.46 (h0) · 0.46 · 0.54/0.54 · 5.9 · 6.0 · 0.022 · 0.27 |
| `__own_vs` | own, DECAY 42, vol sizing | 0.64 (h60) · 0.57 · 0.51/0.48 · 4.5 · 4.3 · 0.028 · 0.33 | 0.55 (h60) · 0.51 · 0.63/0.56 · 4.7 · 4.8 · 0.027 · 0.29 |
| `__own42_vs` | own, HOLD 42, vs (hold plateau) | 0.67 (h60) · 0.58 · 0.56/0.48 · 5.6 · 5.1 · 0.027 · 0.36 | 0.56 (h60) · 0.50 · 0.65/0.56 · 5.6 · 5.5 · 0.026 · 0.31 |
| `__own84_vs` | own, HOLD 84 (in practice until the next release), vs | 0.89 (h0) · 0.89 · 0.91/0.91 · 5.8 · 5.8 · 0.045 · 0.35 | 0.68 (h0) · 0.68 · 0.83/0.83 · 5.9 · 6.1 · 0.025 · 0.31 |
| `__skip21_o84vs` | o84vs from session 21 after `a` only (the drift is late) | 0.87 (h0) · 0.87 · 0.80/0.80 · 5.3 · 5.3 · 0.027 · 0.28 | 0.78 (h0) · 0.78 · 0.86/0.86 · 5.4 · 5.3 · 0.027 · 0.35 |
| `__first21_o84vs` | its complement: the first 21 sessions only | 0.84 (h5) · 0.56 · 0.80/0.48 · 4.0 · 3.6 · 0.030 · 0.44 | 0.69 (h5) · 0.58 · 0.80/0.60 · 4.0 · 4.2 · 0.029 · 0.35 |
| `__sign_o63vs` | sign of RZ only | 0.52 (h60) · 0.51 · 0.32/0.39 · 4.5 · 2.4 · 0.026 · 0.19 | 0.45 (h60) · 0.34 · 0.50/0.36 · 4.6 · 3.0 · 0.026 · 0.17 |
| `__rs_o63vs` | **raw RS in the best form** (does the scaling matter?) | 0.60 (h0) · 0.60 · 0.48/0.48 · 4.7 · 4.9 · 0.026 · 0.14 | 0.59 (h0) · 0.59 · 0.65/0.65 · 4.8 · 5.0 · 0.025 · 0.17 |
| `__xsz_o63vs` | (c) in the best form: RZ ⟂ EA1's SZ (both held 63) | 0.89 (h0) · 0.89 · 0.85/0.85 · 5.7 · 5.7 · 0.026 · 0.34 | 0.66 (h0) · 0.66 · 0.74/0.74 · 5.7 · 5.8 · 0.025 · 0.27 |
| `__m4_o63vs` | persistence: mean of the last 4 RS over the own std | 0.70 (h60) · 0.69 · 0.56/0.56 · 6.4 · 6.4 · 0.023 · 0.41 | 0.59 (h60) · 0.55 · 0.63/0.60 · 6.0 · 5.9 · 0.022 · 0.36 |
| `__large_o63vs` | o63vs, more liquid half | 0.93 (h0) · 0.93 · 0.95/0.95 · 6.9 · 6.6 · 0.025 · 0.55 | 0.79 (h0) · 0.79 · 0.92/0.92 · 6.9 · 6.9 · 0.025 · 0.51 |
| `__small_o63vs` | o63vs, less liquid half | 0.33 (h0) · 0.33 · 0.16/0.16 · 2.9 · 2.0 · 0.028 · −0.11 | 0.37 (h0) · 0.37 · 0.38/0.38 · 3.8 · 3.5 · 0.027 · 0.05 |
| `__xfin_o63vs` | o63vs without SIC 60-64 | 0.78 (h0) · 0.78 · 0.74/0.74 · 5.6 · 5.5 · 0.026 · 0.38 | 0.61 (h0) · 0.61 · 0.73/0.73 · 5.7 · 5.8 · 0.025 · 0.35 |
| `__growth_o63vs` | o63vs, revenue growth ≥ 15% | 0.88 (h60) · 0.82 · 0.80/0.74 · 5.0 · 4.6 · 0.029 · 0.57 | 0.92 (h60) · 0.82 · 1.06/0.91 · 5.1 · 5.3 · 0.027 · 0.65 |
| `__ctrl_rsue63_vs` | SEC `revenue_sue`, HOLD 63, vs (the pair in the best form) | 0.70 (h0) · 0.70 · 0.58/0.58 · 6.2 · 6.3 · 0.028 · 0.40 | 0.49 (h0) · 0.49 · 0.54/0.54 · 5.7 · 5.8 · 0.027 · 0.24 |
| `__o63vs_ed30` | DIAGNOSTIC: o63vs, records edited ≤ 30 days | 0.76 (h0) · 0.76 · 0.68/0.68 · 5.7 · 5.5 · 0.026 · 0.33 | 0.58 (h0) · 0.58 · 0.66/0.66 · 5.7 · 5.5 · 0.026 · 0.31 |
| `__o63vs_edlate` | DIAGNOSTIC: o63vs, records edited > 2 years | 0.73 (h0) · 0.73 · 0.66/0.66 · 4.4 · 5.0 · 0.028 · 0.38 | 0.89 (h0) · 0.89 · 0.94/0.94 · 5.3 · 5.9 · 0.025 · 0.59 |

### Batch 3: what the drift is made of; conditioners in the best form

| Suffix | What is different / why | Styled | Plain |
|---|---|---|---|
| `__xear_o63vs` | o63vs ⟂ the 15:30 announcement reaction: the part the first reaction did not price | 0.84 (h0) · 0.84 · 0.77/0.77 · 6.0 · 6.3 · 0.026 · 0.44 | 0.63 (h0) · 0.63 · 0.70/0.70 · 5.9 · 6.2 · 0.025 · 0.36 |
| `__xrsue_o63vs` | o63vs ⟂ SEC `revenue_sue`: what the consensus adds | 0.74 (h0) · 0.74 · 0.66/0.66 · 4.8 · 4.7 · 0.026 · 0.17 | 0.61 (h0) · 0.61 · 0.68/0.68 · 5.0 · 5.1 · 0.025 · 0.19 |
| `__z_o63vs` | o63vs, z transform | 0.88 (h0) · 0.88 · 0.89/0.89 · 5.5 · 5.7 · 0.026 · 0.35 | 0.67 (h0) · 0.67 · 0.82/0.82 · 5.8 · 6.0 · 0.025 · 0.32 |
| `__xsz_o84vs` | `__xsz_o63vs` held 84 (plateau) | 0.92 (h0) · 0.92 · 0.90/0.90 · 5.7 · 5.8 · 0.046 · 0.36 | 0.68 (h0) · 0.68 · 0.77/0.77 · 5.6 · 5.8 · 0.025 · 0.27 |
| `__loss_o63vs` | o63vs, loss-makers only | 0.29 (h0) · 0.29 · 0.17/0.17 · 3.5 · 2.7 · 0.036 · 0.09 | 0.48 (h0) · 0.48 · 0.49/0.49 · 4.5 · 3.7 · 0.033 · 0.28 |
| `__minrev_o63vs` | o63vs, revenue consensus ≥ $50M | 0.87 (h0) · 0.87 · 0.87/0.87 · 5.7 · 6.0 · 0.025 · 0.38 | 0.66 (h0) · 0.66 · 0.81/0.81 · 5.7 · 6.0 · 0.025 · 0.34 |

The `ed*` rows filter on `updated_after_days`, which is known only today: they are diagnostics, not tradable (decision 2).

For comparison, on the same panel:
- EA1's `SZ` 0.33 (h60);
- EA1 `__own63_vs` 0.55 / h0 0.36;
- EA2's main 1.25;
- XS18's `revenue_sue` main 0.82 (h20).

## 3. What I learned

1. **The catalogue form is weak but real, and the scaling helps.**
   - `RZ` with DECAY 42 earns 0.45 at h60 but only 0.15 at h0. Its momentum beta is 0.37, and the residual after momentum and reversal is 0.23.
   - The raw surprise `RS` is weaker everywhere:
     - 0.20 against 0.45 in the catalogue form;
     - 0.60 against 0.83 in the best form (`__rs_o63vs`).
   - The daily P&L correlation of RZ and RS is 0.96, so the scaling mostly reweights the same names (the clipped tiny-revenue firms), but the reweighting is worth about 0.2-0.25 Sharpe.
2. **The drift is late and slow, which the event study shows** (`events.py`, 83,600 releases in 2012-2021, abnormal returns over the 63-session volatility; slope per sd, t):

   | Releases | Day `a` | `a+1` | `a+2` … `a+21` | `a+22` … `a+42` | `a+43` … `a+63` |
   |---|---|---|---|---|---|
   | RZ alone | +0.72 (55) | +0.014 (2.8) | +0.011 (0.7) | +0.075 (4.9) | +0.052 (3.0) |
   | RZ, with SZ | +0.51 (38) | +0.010 (1.9) | +0.007 (0.4) | +0.079 (5.0) | +0.053 (2.9) |
   | SZ, with RZ | +0.80 (60) | +0.015 (2.9) | +0.016 (1.0) | −0.017 (−1.1) | −0.004 (−0.2) |
   | RZ, own scale (with SZ) | +0.54 | +0.002 | +0.037 (2.1) | +0.090 (5.2) | +0.092 (4.5) |

   - The EPS surprise is priced on day `a` and drifts no further than `a+1`. The revenue surprise keeps drifting in months two and three, whether or not SZ is in the regression. This agrees with XS18 for the SEC surprises.
   - RS adds nothing once RZ is in (t 0.9 over `a+2` … `a+63`).
   - By era, the RZ drift over `a+2` … `a+63` is:
     - −0.02 in 2012-2014 (thin histories);
     - +0.24 (t 5.7) in 2015-2018;
     - +0.21 (t 3.8) in 2019-2021.
   - Both liquidity halves drift alike in the event study (+0.14 each).
3. **So the holding form matters most.**
   - A linear decay puts most of its weight on the first month, where there is little drift, and ranks the surprise together with its age. A flat hold over the quarter fits the profile:
     - h0 0.15 → 0.47 (`__hold63`);
     - with own scale and vol sizing, 0.83 (`__own63_vs`).
   - The levers add up: own 0.50, vs 0.60, own63 0.60, own_vs 0.64, own63_vs 0.83.
   - Hold plateau: 42 / 63 / 84 sessions give 0.67 / 0.83 / 0.89.
   - Split in time, both parts earn in the evaluator:
     - sessions 21-83 alone (`__skip21`): 0.87;
     - the first 21 sessions alone (`__first21`): 0.84 at h5, 0.56 at h0.
   - The evaluator's daily IC is flat from lag 1 to lag 20 (0.0057 to 0.0047): a slow signal.
4. **The revenue drift is not the EPS surprise, the first reaction, or the SEC revenue surprise:**
   - **Not the EPS surprise.** Taking EA1's SZ out (`__xsz_o63vs`) gives 0.89, against 0.83 for the main. This is the catalogue's own test, "doubt it if the residual (c) has no drift", and it is passed.
   - **Not the first reaction continuing.** Taking out the 15:30 announcement reaction (`__xear_o63vs`) gives 0.84, IC t 6.0.
   - **The consensus adds to SEC data.** Against SEC `revenue_sue` it keeps 0.74 (`__xrsue_o63vs`). The SEC pair in the same form gives 0.70; its P&L correlation with the main is 0.76.
5. **Magnitude matters; the persistent part does not add.**
   - Sign only gives 0.52 against 0.83; z instead of rank 0.88.
   - The mean of the last 4 revenue surprises (`__m4_o63vs`, 0.70) is weaker than the latest alone. Unlike EA2's EPS habit, the news is the latest quarter.
6. **The catalogue's conditioner predictions:**
   - **Fast growers: yes**, in a different shape. `__growth_o63vs` gives 0.88 at h60, 0.82 at h0, plain 0.92, net 0.57, and is flat across half-lives. Its P&L correlation with the main is only 0.54 at h0 and 0.65 at h60.
   - **Loss-makers: no.** `__loss_o63vs` gives 0.29 and `__loss` 0.12.
   - **Excluding financials: no.** 0.78 against 0.83, and 0.44 against 0.45 in the catalogue form. Banks' revenue surprises carry the drift as well as anyone's.
   - **Small or pre-revenue firms are the weak part:**
     - `__small_o63vs` 0.33 against `__large_o63vs` 0.93;
     - IC by liquidity tercile is rising;
     - dropping firms under $50M of quarterly revenue consensus changes little (0.87).
7. **Sides.** As for EA1 and XS18, the long side carries it: the main's long side has Sharpe 0.92 and its short side −0.11. Bad revenue news drifts down less than the neutraliser's market. The large half is more balanced (long 0.50, short 0.10).
8. **Not 1-month reversal: it leans against it.**
   - P&L correlation with the 21-session reversal book (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`) is −0.18 at h0 and −0.65 at h60.
   - After regressing it out, the main's Sharpe rises: h0 0.83 → 0.99, h60 0.64 → 0.78.
   - Momentum and reversal betas are 0.23 and −0.00; the residual is 0.82.
   - P&L correlation with `pca_s` (`r2_pa1_pca_s_ctrl`) is −0.03 at h0 and −0.24 at h60.
9. **Decision 2 (consensus edits).**
   - **Catalogue form:**
     - promptly edited records: 0.40 (h60), 0.03 (h0);
     - late-edited records: 0.71 (h2), 0.62 (h0).
     - Its h0 edge leans on late edits.
   - **Main:**
     - promptly edited records keep most of it: 0.76 against 0.83 (h0), IC t 5.7;
     - late-edited records are no stronger styled (0.73), though stronger plain (0.89).
   - **2019-2021 alone:** the main earns 0.87 at h0.
     - 2019 −0.21, 2020 0.97, 2021 1.84.
     - `cf` (section 5) is the rest of decision 2's 2019-2023 check.

## 4. Robustness of the chosen ones

**Main `__own63_vs`:**
- **Plateau:**
  - holds 42 / 63 / 84: 0.67 / 0.83 / 0.89;
  - z transform 0.88; ⟂ SZ 0.89; ⟂ reaction 0.84; ≥ $50M revenue 0.87; without financials 0.78;
  - half-lives h0-h60: 0.83 / 0.67 / 0.60 / 0.56 / 0.56 / 0.61 / 0.64. Best at h0, a dip at h5-h20, no spike.
- **By year (styled, best h):**

  | Year | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
  |---|---|---|---|---|---|---|---|---|---|
  | Sharpe | 1.23 | 0.73 | 1.90 | −1.98 | 1.99 | 1.72 | −0.21 | 0.97 | 1.84 |

  - 2012 has no own-scale rows.
  - By era (h0 / h60): 2012-14 0.83 / 0.82, 2015-18 0.89 / 0.69, 2019-21 0.87 / 0.63.
  - Every revenue expression has a bad 2016: −1.8 to −2.7 for every form.
- **Both neutralisations:** plain 0.64 (h0), residual 0.76.
- **Size:** liquidity-tercile P&L Sharpe 0.42 / 0.67 / 0.65.
- **Sides:** long 0.92, short −0.11.
- **Concentration:**
  - the top 1% of name-days give 11% of absolute P&L;
  - clipped at ±30% the Sharpe is 0.89.
  - The largest name-days are ordinary moves in June-July 2013 (MW, ADSK, IHS, CIEN, BEAM, VRNT, ZQK), none flagged suspect.
  - They come from mid-2013, when few releases had their own scale: single weights reach 13%. 2013 should be read as a thin book.
- **P&L correlations (gross h0 / h60):**

  | Alpha | h0 | h60 |
  |---|---|---|
  | catalogue main | 0.73 | 0.88 |
  | **raw RS control** (`__rs`) | 0.70 | 0.85 |
  | raw RS in the same form (`__rs_o63vs`) | 0.96 | 0.97 |
  | **EA1's catalogue main** `r2_ea1_surp_firmz` | 0.30 | 0.46 |
  | EA1 `__own63_vs` | 0.39 | 0.48 |
  | EA1's SEC `eps_sue` control | 0.48 | 0.60 |
  | EA2 main `__ez12_own63_vs` | 0.46 | 0.50 |
  | XS18 main `__rev_large_hold63` | 0.69 | 0.75 |
  | SEC `revenue_sue` in the same form | 0.76 | 0.82 |
  | 21-day reversal | −0.18 | −0.65 |
  | `pca_s` | −0.03 | −0.24 |

  - Against the EPS surprise alphas the main is a different book (0.3-0.5).
  - It is close to the SEC revenue surprise (XS18, `__ctrl_rsue63_vs`).

**`__growth_o63vs`:**
- half-lives 0.82-0.88, flat;
- by era (h0 / h60): 2012-14 0.41 / 0.75, 2015-18 0.84 / 0.81, 2019-21 1.08 / 1.06;
- long 0.73, short −0.17;
- top 1% of name-days 18%; clipped 0.90.

**`__large_o63vs`:**
- half-lives 0.71-0.93;
- by era (h0): 2012-14 0.92, 2015-18 1.37, 2019-21 0.69;
- long 0.50, short 0.10;
- IC t 6.9, net 0.55, clipped 0.98.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid (best/h0) · IC t · net | Plain: same | Styled by year, best h (2022, 2023) | Sides (styled) |
|---|---|---|---|---|
| `__own63_vs` (main) | −0.21 (h0) · −0.21 · −0.40/−0.40 · 1.5 · −0.79 | −0.22 (h0) · −0.22 · −0.52/−0.52 · 1.7 · −0.66 | 0.20, −0.69 | long 0.12, short −0.29 |
| `__growth_o63vs` | 0.43 (h0) · 0.43 · 0.39/0.39 · 2.4 · −0.20 | 0.56 (h0) · 0.56 · 0.62/0.62 · 2.7 · 0.06 | 0.68, 0.20 | long −0.07, short 0.53 |
| `__large_o63vs` | −0.70 (h2) · −0.73 · −0.94/−0.99 · 0.9 · −1.23 | −0.74 (h2) · −0.79 · −1.14/−1.17 · 1.1 · −1.20 | −0.42, −1.01 | long −0.12, short −0.30 |

- **The main does not hold on `cf`.**
  - The IC keeps its sign (t 1.5 styled, 1.7 plain), but the gross P&L is −0.21 at h0 and −0.41 at h60.
  - 2022 is slightly positive (0.20) and 2023 negative (−0.69).
- **Liquidity reverses.**
  - On `ex` the large half was the better book. On `cf` the main's liquidity terciles are 1.45 / −0.41 / −1.31, and `__large_o63vs` loses (−0.70).
- **The fast-grower runner-up does better** (0.43 at h0, plain 0.56, IC t 2.4, both years positive). It is not promoted (the `cf` rule). Its turnover rose to 0.07 at its best-net h, and its profile changed: on `ex` it was flat across half-lives, on `cf` it is h0 only.
- **This matches the rest of the earnings cluster on `cf`:**
  - EA1 (main −0.17);
  - EA2 (main −0.06);
  - XS18 (`revenue_sue` main −0.26).
- Surprise drift, EPS or revenue, consensus or SEC, earned about nothing in 2022-2023.
- **Decision 2's 2019-2023 check:** 2019 −0.21, 2020 0.97, 2021 1.84, 2022 0.20, 2023 −0.69. About 0.4 on average, carried by 2020-2021.

## 6. Recommendation

- **Main: `r2_ea4_rev_surp_z__own63_vs`.** The revenue surprise against the consensus, over the std of the firm's previous 8 revenue surprises (releases with at least 4 only). It is taken at the release session, held 63 sessions, inverse-volatility sized, styled.
  - `ex`: gross 0.83 (h0, the best h), residual 0.82, IC t 5.8, net 0.35; plain 0.64.
  - 21-day-reversal residual 0.99.
  - `cf`: −0.21 styled, −0.22 plain (IC still positive).
- **Runners-up:**
  - `r2_ea4_rev_surp_z__growth_o63vs`: the main on fast growers (revenue growth ≥ 15%), the catalogue's prediction. P&L correlation with the main 0.54.
    - `ex`: 0.88 (h60), h0 0.82, plain 0.92, net 0.57.
    - `cf`: 0.43 (h0), plain 0.56.
  - `r2_ea4_rev_surp_z__large_o63vs`: the main on the more liquid half.
    - `ex`: 0.93 (h0), residual 0.95, net 0.55.
    - `cf`: −0.70.
- **Kept for reference:**
  - `r2_ea4_rev_surp_z` (the catalogue form): `ex` 0.45 / 0.42;
  - `__xsz_o63vs` (the catalogue's test (c) in the best form): 0.89, P&L correlation 0.96 with the main;
  - `__own84_vs` (hold to the next release): 0.89.
- **Expressions tried:** 40, all kept in the registry.
  - Four are decision-2 diagnostics and are not tradable: `__ed30`, `__edlate`, `__o63vs_ed30`, `__o63vs_edlate`.
  - Three are controls: `__rs`, `__ctrl_rsue`, `__ctrl_rsue63_vs`.
- **For the user to judge:**
  - **On `ex` the thesis holds as the catalogue says.**
    - The revenue surprise drifts separately from the EPS surprise; the residual on SZ keeps all of it.
    - It drifts later than the EPS surprise (months two and three), so a flat quarter-long hold is the right form, not the catalogue's decay.
    - It is the strongest consensus-surprise drift in the earnings cluster: 0.83 against EA1's 0.55. EA2's 1.25 is a characteristic, not a drift.
  - **On `cf` it fails, like every surprise-drift alpha so far.** Whether earnings drift stopped paying in 2022-2023 is a question for the cluster as a whole. The fast-grower subset is the one EA4 expression that stayed positive.
  - **Overlap with XS18.** P&L correlation with XS18's `revenue_sue` main is 0.69-0.75. In a combination the two are largely one revenue-drift factor; the consensus version adds about 0.74 Sharpe of its own on `ex` (`__xrsue_o63vs`).
  - **Levers on net:** turnover is 2.6% a day at h0, and the IC is flat to lag 20. Net is 0.35 on `ex`; costs are not the binding problem, `cf` is.

## 7. Harness gaps or data problems

- **The leak gate cannot test event-table alphas**, as EA1, EA2, FQ2 and XS18 reported. I seeded the `ctx.get` keys myself and added a dense blank-after-t check and planted leaks.
  - Age-gated expressions need sparser seeded events (60 sessions) for the gate to be exercised at all.
- **Polars NaN ordering.** `pl.col(x) >= k` is true for NaN, so a subset filter on a NaN-holding float column keeps missing values. I store nulls in EA4's table.
  - EA1's `__beats` (`sz > 0`) has the same pattern. It is harmless there, because the laid field drops non-finite values, but it is a trap for anyone filtering on a second column.
- **No 1-month-reversal factor in the residual.** The evaluator's residual uses 5-day reversal and 12-1 momentum. Revenue drift is strongly anti-correlated with the 21-session reversal book at long half-lives (−0.65), so I computed that residual in a scratch script (`resid21.py`). A third factor book in `mr_resid` would make this standard.
- **Turnover column:** for the 84-session holds the reported turnover (0.045) is at a different best-net half-life from the 63-session ones (0.026). It is easy to misread as a churn difference.
- **Data:**
  - 2.9% of revenue surprises hit the ±0.5 clip, mostly firms with tiny revenue.
  - A few hundred records have actual revenue near zero against a positive consensus. These are not unit errors: only about 100 are off by three or more orders of magnitude.
  - Own revenue-surprise histories are thin until 2014, so the main has no 2012 rows and a thin 2013 (single weights up to 13%).
  - No suspect name-days in the main's top contributions.

*Scratch folder: `C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/scale/EA4/` (`leakcheck.py`, `planted.py`, `sanity.py`, `events.py` and `events.out`, `run.py`, `tab.py`, `brief.py`, `corr.py`, `resid21.py`, run logs). Diagnostics used 2012-2021 rows only.*
