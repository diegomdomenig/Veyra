# IN2 · `in_buy_vs_pay`: a purchase measured against the insider's own equity pay

*Round 2, 2026-12-18, on the rebuilt panel. Code: `src/veyra/research/alphas/r2/insider_trades.py` (appended after IN1; IN1's code untouched). 40 expressions, all `r2_in2_buy_vs_pay[__variant]`.*

## 1. Mechanism

What matters is how much of their own money an insider commits. A $50,000 purchase is a gesture from an executive granted $5M of stock a year, and a bet from a director paid $200,000. The only measure of personal means in the data is the equity the company grants the insider.

**Events:** IN1's EV_BUY owner-days:
- code P, non-derivative, no 10b5-1 flag, priced within ±20% of the reference close;
- officers and directors who are people (not entities);
- related-owner duplicates removed;
- at least $10,000 per owner and known session `K`.

About 33,000 events in 2012-2021, 43% by officers.

**PAY** (catalogue I8): the equity the issuer granted the owner, from code A lines known by `K` in the 400 calendar days before it.
- Stock awards: non-derivative lines priced null or below 0.2 × the stock price.
- Units: derivative lines with no exercise price, at the underlying shares × the price.
- Options: derivative lines with an exercise price, at 0.35 × the underlying value.
- Each grant is valued at the close of its trade session, or of its own `K`−1 if that is earlier, so never later than the purchase's `K`−1.

**Ratio:** r = dpV / max(PAY, $50,000).

**Fallback:** an owner with no grant in the window takes the median PAY of the issuer's ROSTER members of the same tier (officer, or outside director).
- ROSTER = owners with a Form 3/4/5 known in the 400 days whose latest filing in that window is not flagged "no longer subject to Section 16".
- With no such member, the event is dropped.

**Catalogue score:** x = ln(1 + r), capped at ln 6; score = DEC(x, 60).
- Names with no live event score 0.
- A session with fewer than 20 live names is NaN for every name (catalogue I7, IN1's `_dec`).

**What the events look like (2012-2021):**
- 76% of buyers have their own grant in the window.
- Median r: officers 0.10 (median PAY $861,000), outside directors 0.78 (median PAY $120,000).
- For fallback buyers the roster median is usually 0 (68% of them), so they sit at the $50,000 floor.
- Spearman correlation of x with IN1's `LB` (ln(1 + bps of market cap)): 0.37.

**Timing:**
- An event counts from `K` (public by 15:30) and is traded at the close of `K`.
- The purchase's reference close, market cap and grant prices use bars through `K`−1.
- Grants and roster filings count only if known by `K`.
- Look-back: 119 sessions of events, plus 400 calendar days (about 276 sessions) of grants and roster filings before each one. Well under the 1,008-session cap.

**Leak checks:** `leak.check_alpha` reports every IN2 alpha as "untestable on synthetic data", because the purchase, grant and roster tables are read from disk with real ids. I checked all 40 by hand, three ways:
1. **Seeded gate run.** I monkeypatched the three loaders (`_pay_buy_lines`, `_grant_lines`, `_roster_lines`) with synthetic purchases, grants and roster filings on the synthetic panel's ids. Six owners: four with grants and two that need the roster fallback; weekend `known` dates; grant prices from the synthetic closes. Then I ran the gate's same-day, future-rows and 4-year look-back checks.
   - All pass, with non-trivial scores (the fallback is exercised: 53% of synthetic events have their own grant).
   - `__ge1` and `__ge3` needed a second run with 30× larger synthetic purchases to have events on the long panel; they pass too.
2. **Event-table truncation.** For three cut-offs t0, I removed every purchase, grant and roster line known after session t0. Rows ≤ t0 of all 40 scores are unchanged.
3. The 4-year static test (`tests/test_alpha_lookback_static.py`) passes.

Scripts: `leakcheck.py` and `trunc.py` in the scratch folder.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell: gross Sharpe at the best-gross half-life (h), gross at h0, residual Sharpe after momentum and reversal (best-gross h), IC t (all names, NW), turnover, net Sharpe.
- **Styled** = industry + beta, volatility and size (the headline).
- **Plain** = industry only.

Rank transform and rank sizing unless stated. "ctr c" = signed x = ln((1 + r)/(1 + c)), with ln(1 + r) capped at ln 6: purchases above c years of pay count for, smaller ones against. Window H = 60 unless stated.

| Suffix | What is different | Why | Styled: gross (h) · h0 · resid · IC t · TO · net | Plain: gross (h) · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| (none) | DEC(ln(1 + r), 60) | catalogue main | 0.13 (h0) · 0.13 · 0.27 · 1.9 · 0.025 · −0.32 | 0.37 (h0) · 0.37 · 0.36 · 0.1 · 0.023 · −0.01 |
| `__h20` | H = 20 | variant (a) | 0.26 (h0) · 0.26 · 0.34 · 1.3 · 0.029 · −0.38 | 0.38 (h0) · 0.38 · 0.32 · 0.7 · 0.028 · −0.06 |
| `__h120` | H = 120 | variant (a) | 0.19 (h0) · 0.19 · 0.40 · 1.4 · 0.023 · −0.21 | 0.41 (h0) · 0.41 · 0.46 · −0.4 · 0.022 · 0.12 |
| `__ge1` | 1 per purchase with r ≥ 1 | variant (b), "expect cleanest" | 0.18 (h0) · 0.18 · 0.21 · 2.0 · 0.025 · −0.16 | 0.33 (h60) · 0.32 · 0.31 · 0.9 · 0.023 · 0.06 |
| `__off` | officers only | variant (c) | −0.23 (h0) · −0.23 · −0.14 · 2.3 · 0.060 · −0.69 | 0.03 (h0) · 0.03 · −0.07 · −0.0 · 0.052 · −0.28 |
| `__dir` | outside directors only | mirror of (c) | 0.19 (h0) · 0.19 · 0.31 · 1.5 · 0.024 · −0.15 | 0.42 (h0) · 0.42 · 0.40 · 0.8 · 0.023 · 0.14 |
| `__xlb` | x = min(r, 5) × LB | variant (d) | 0.17 (h0) · 0.17 · 0.32 · 2.0 · 0.026 · −0.29 | 0.40 (h0) · 0.40 · 0.39 · 0.0 · 0.025 · 0.02 |
| `__z` | main, z transform | let r set the weight | 0.12 (h60) · 0.10 · 0.27 · 2.3 · 0.026 · −0.18 | 0.30 (h60) · 0.25 · 0.30 · 0.7 · 0.024 · 0.08 |
| `__own` | only buyers with their own grant | does the fallback dilute? | 0.19 (h0) · 0.19 · 0.33 · 2.4 · 0.026 · −0.30 | 0.40 (h0) · 0.40 · 0.39 · 1.1 · 0.048 · 0.01 |
| `__in` | gated to names with a live purchase | does r order buyers? | 0.14 (h60) · −0.05 · 0.15 · −1.9 · 0.032 · −0.17 | 0.33 (h60) · −0.04 · 0.30 · −1.7 · 0.029 · 0.06 |
| `__large` | more liquid half | catalogue: adds most in ranks 1-1,000 | 0.17 (h0) · 0.17 · 0.22 · −1.2 · 0.046 · −0.36 | 0.44 (h0) · 0.44 · 0.42 · −1.3 · 0.043 · 0.06 |
| `__small` | less liquid half | mirror | 0.14 (h40) · 0.00 · 0.27 · 1.8 · 0.029 · −0.18 | 0.21 (h40) · 0.14 · 0.17 · 1.2 · 0.027 · −0.04 |
| `__ctr0p15_z` | ctr 0.15, z | IN1's lesson: the scale as a sign | 0.26 (h60) · 0.20 · 0.41 · 1.9 · 0.026 · −0.05 | 0.41 (h60) · 0.32 · 0.42 · 0.6 · 0.024 · 0.17 |
| `__ctr0p5_z` | ctr 0.5 (about the median r), z | same | 0.65 (h60) · 0.50 · 0.63 · −0.2 · 0.028 · 0.32 | 0.68 (h60) · 0.44 · 0.65 · −0.4 · 0.026 · 0.37 |
| `__ctr1_z` | ctr 1 (a year of pay), z | same | 0.56 (h60) · 0.44 · 0.45 · −1.4 · 0.028 · 0.25 | 0.35 (h60) · 0.13 · 0.43 · 0.2 · 0.027 · 0.11 |
| `__ctr0p5` | ctr 0.5, rank | transform | 0.53 (h60) · 0.48 · 0.43 · −0.9 · 0.028 · 0.13 | 0.53 (h60) · 0.40 · 0.50 · 0.0 · 0.026 · 0.17 |
| `__ctrtier_z` | centre by tier (officers 0.1, directors 0.75) | r depends on tier | 0.37 (h60) · 0.27 · 0.41 · 2.0 · 0.027 · 0.04 | 0.43 (h60) · 0.25 · 0.40 · 0.6 · 0.025 · 0.15 |
| `__both_z` | ctr 0.5 + IN1's signed scale ln((1 + bps)/2), z | combine the two scales | 0.83 (h60) · 0.63 · 0.84 · 3.8 · 0.028 · 0.51 | 0.68 (h60) · 0.57 · 0.62 · 0.2 · 0.027 · 0.44 |
| `__agree` | +1 large vs both pay (r ≥ 0.5) and mcap (≥ 1 bp), −1 small vs both, else none | double sort as a score | 0.80 (h60) · 0.69 · 0.76 · 3.0 · 0.027 · 0.46 | 0.60 (h60) · 0.52 · 0.59 · −0.1 · 0.025 · 0.31 |
| `__ge3` | 1 per purchase with r ≥ 3 | top bin of the event study | 0.48 (h60) · 0.36 · 0.51 · 1.0 · 0.026 · 0.22 | 0.62 (h60) · 0.45 · 0.55 · 0.4 · 0.023 · 0.40 |
| `__ctr0p5_z_large` | ctr 0.5, more liquid half | where IN2 should add | 0.63 (h60) · 0.51 · 0.63 · −1.1 · 0.027 · 0.33 | 0.81 (h60) · 0.55 · 0.81 · −1.1 · 0.025 · 0.55 |
| `__ctr0p5_z_small` | ctr 0.5, less liquid half | mirror | 0.47 (h60) · 0.31 · 0.42 · 1.1 · 0.031 · 0.22 | 0.36 (h60) · 0.16 · 0.32 · 0.1 · 0.028 · 0.13 |
| `__ctr0p3_z` | centre 0.3 | centre plateau | 0.45 (h60) · 0.35 · 0.54 · 1.3 · 0.026 · 0.12 | 0.56 (h60) · 0.40 · 0.56 · 0.2 · 0.024 · 0.28 |
| `__ctr0p75_z` | centre 0.75 | centre plateau | 0.64 (h60) · 0.53 · 0.55 · −0.9 · 0.029 · 0.33 | 0.51 (h60) · 0.31 · 0.55 · 0.3 · 0.027 · 0.25 |
| `__ctr0p5_z_h20` | H = 20 | window plateau | 0.67 (h0) · 0.67 · 0.67 · 0.9 · 0.034 · 0.34 | 0.64 (h60) · 0.54 · 0.63 · 0.4 · 0.032 · 0.34 |
| `__ctr0p5_z_h40` | H = 40 | window plateau | 0.65 (h60) · 0.44 · 0.62 · 0.3 · 0.030 · 0.31 | 0.66 (h60) · 0.33 · 0.64 · −0.3 · 0.028 · 0.35 |
| `__ctr0p5_z_h120` | H = 120 | window plateau | 0.58 (h60) · 0.57 · 0.55 · −0.8 · 0.025 · 0.25 | 0.64 (h60) · 0.52 · 0.59 · −0.6 · 0.023 · 0.33 |
| `__ctr0p5_z_off` | officers only | which tier carries it | 0.40 (h10) · 0.28 · 0.33 · −2.6 · 0.029 · 0.09 | 0.17 (h10) · 0.04 · 0.26 · −1.6 · 0.026 · −0.05 |
| `__ctr0p5_z_dir` | outside directors only | which tier carries it | 0.49 (h60) · 0.30 · 0.57 · 1.6 · 0.026 · 0.17 | 0.61 (h60) · 0.34 · 0.60 · 0.3 · 0.024 · 0.35 |
| `__ctr0p5_z_own` | own grants only, no fallback | is it the pay or the $50,000 floor? | 0.58 (h0) · 0.58 · 0.55 · −0.4 · 0.029 · 0.22 | 0.47 (h60) · 0.46 · 0.47 · 0.4 · 0.027 · 0.20 |
| `__ctr0p5_z_mcap` | only events with a market cap at K−1 (IN1's set) | events IN1 drops pay +368 bp in 40 sessions | 0.65 (h60) · 0.51 · 0.62 · −0.3 · 0.028 · 0.31 | 0.68 (h60) · 0.45 · 0.64 · −0.4 · 0.026 · 0.37 |
| `__usd_z` | same signed form, fixed $200,000 in place of PAY | control: pay or just dollars? | 0.26 (h0) · 0.26 · 0.26 · −0.5 · 0.035 · −0.11 | 0.39 (h20) · 0.33 · 0.33 · 0.6 · 0.025 · 0.10 |
| `__ctr0p5_z_opt0p25` | options at 0.25 | catalogue's check | 0.64 (h60) · 0.50 · 0.62 · 0.0 · 0.027 · 0.30 | 0.67 (h60) · 0.44 · 0.63 · −0.3 · 0.026 · 0.36 |
| `__ctr0p5_z_opt0p5` | options at 0.5 | catalogue's check | 0.65 (h60) · 0.47 · 0.62 · −0.5 · 0.028 · 0.31 | 0.67 (h60) · 0.39 · 0.64 · −0.3 · 0.026 · 0.37 |
| **`__ctr0p5_z_fmv`** | PAY also counts stock awards reported at a market price | **main** | **0.77 (h60) · 0.55 · 0.73** · −0.5 · 0.028 · 0.44 | 0.75 (h60) · 0.47 · 0.72 · −0.2 · 0.026 · 0.45 |
| `__ctr0p3_z_fmv` | fmv, centre 0.3 | plateau | 0.57 (h60) · 0.40 · 0.65 · 0.9 · 0.026 · 0.24 | 0.65 (h60) · 0.46 · 0.64 · −0.1 · 0.025 · 0.37 |
| `__ctr1_z_fmv` | fmv, centre 1 | plateau | 0.63 (h60) · 0.44 · 0.54 · −1.6 · 0.028 · 0.34 | 0.38 (h60) · 0.15 · 0.49 · −0.2 · 0.026 · 0.15 |
| `__ctr0p5_z_fmv_h20` | fmv, H = 20 | the fast reading | 0.77 (h0) · 0.77 · 0.77 · 0.7 · 0.034 · 0.44 | 0.69 (h60) · 0.64 · 0.69 · 0.4 · 0.032 · 0.40 |
| `__ctr0p5_z_fmv_large` | fmv, more liquid half | size split | 0.71 (h60) · 0.44 · 0.71 · −1.2 · 0.027 · 0.42 | 0.85 (h60) · 0.47 · 0.85 · −1.0 · 0.025 · 0.59 |
| `__ctr0p5_z_h20_large` | ctr 0.5, H = 20, more liquid half | size split of the fast reading | 0.58 (h60) · 0.32 · 0.56 · 0.6 · 0.033 · 0.28 | 0.66 (h60) · 0.31 · 0.68 · −0.3 · 0.030 · 0.41 |

Coverage is 1.00 (0.99 for H = 20). Turnover is at the best-net half-life.

## 3. What I learned

1. **The catalogue form is flat (styled 0.13), as IN1's was, and for the same reason.**
   - The one-sided score holds every buyer long against everyone else.
   - Its P&L carries 1-month reversal: correlation +0.34 with the 21-day reversal control, residual Sharpe after it −0.26.
   - r does not order buyers among themselves (`__in` −0.05 at h0).
   - None of the catalogue's variants moves it: H, the r ≥ 1 indicator, OFF only, r × LB, z, own grants only, or the size halves all give 0.12-0.26.
2. **The event study shows why.** Forward 40-session excess return by r (2012-2021 events whose window ends in 2021):

   | r | below 0.05 | 0.05-0.15 | 0.15-0.5 | 0.5-1 | 1-3 | above 3 |
   |---|---|---|---|---|---|---|
   | Mean excess return, 40 sessions (bp) | −30 | +7 | +6 | +24 | +35 | +97 |

   - The order is monotone within officers and within directors.
   - Small purchases against pay lose, as small purchases against market cap did in IN1.
   - The one-sided score puts the losing small buyers long.
3. **So, as in IN1, r works as a sign, not as a weight.**
   - Centring at half a year of pay (`__ctr0p5_z`: below 0.5 against, above for) lifts styled gross from 0.13 to 0.65. Residual after momentum and reversal is 0.63; plain is 0.68.
   - Centre plateau 0.3 / 0.5 / 0.75 / 1: 0.45 / 0.65 / 0.64 / 0.56. Only 0.15 is weak (0.26), because that centre leaves almost every director's purchase on the "for" side.
4. **It is the pay, not the dollars.**
   - The same signed form with a fixed $200,000 in place of PAY (`__usd_z`) gives 0.26.
   - Own-grant buyers alone keep it (`__ctr0p5_z_own` 0.58 at h0). The roster fallback, mostly the $50,000 floor, is not what drives it.
   - The events IN1 drops for lack of a market cap (938 events, +368 bp over 40 sessions) don't drive it either (`__ctr0p5_z_mcap` 0.65).
5. **The tier is part of the signal, but not all of it.**
   - Officers' purchases lose as a one-sided score (`__off` −0.23, like IN1's `__top`).
   - Directors have high r (median 0.78) and officers low (0.10), so a common centre partly sorts directors against officers.
   - Within tiers the signed score still pays (`__ctr0p5_z_off` 0.40, `__ctr0p5_z_dir` 0.49).
   - Centring each tier at its own median (`__ctrtier_z` 0.37) loses about half. So both the cross-tier and the within-tier parts carry information.
6. **PAY as the catalogue defines it misses grants.** I8 counts stock awards only if priced below 0.2 × the stock price. Many filers report restricted stock and director fee shares at the market price.
   - Counting them too (`__ctr0p5_z_fmv`) raises the own-grant share from 74% to 82% for directors (77% to 81% for officers). It raises PAY for 15% of directors' and 9% of officers' events.
   - Styled gross rises from 0.65 to 0.77, residual 0.73.
   - The option value (0.25 / 0.35 / 0.5) does not matter (0.64 / 0.65 / 0.65).
7. **Against IN1.**
   - Pooled over events, f40 ~ LB + x gives x a coefficient of −12 bp (naive t −0.6): r adds nothing to the market-cap scale in an event regression. That is the catalogue's doubt clause.
   - But the portfolios differ. `__ctr0p5_z_fmv` has P&L correlation 0.49 with IN1's main (`r2_in1_buy_scaled__ctr1_z`) and residual Sharpe 0.40 after it (0.28 at h0).
   - In the more liquid half the correlation is 0.25 and the residual 0.51. This matches the prediction that IN2 adds most in ranks 1-1,000, where purchases look tiny against market cap.
   - Adding the two signed scales into one score (`__both_z` 0.83, `__agree` 0.80) mostly reproduces IN1 (correlation 0.86 and 0.73 with it), with no gain over IN1 alone (0.87).
8. **Catalogue predictions:**
   - "Positive": only in the signed form.
   - "(b) cleanest": no (0.18).
   - "Adds most in ranks 1-1,000": yes, against IN1 (above), and plain gross is higher in the more liquid half (0.81-0.85 vs 0.36).
   - "Doubt it if r adds nothing to IN1 in a double sort": half true. Nothing in the pooled event regression, but a residual Sharpe of 0.3-0.5 after IN1's P&L.

## 4. Robustness of the chosen ones

**`__ctr0p5_z_fmv` (main):**
- **Plateau:**
  - centre 0.3 / 0.5 / 1: 0.57 / 0.77 / 0.63;
  - window (on the I8 PAY): H 20 / 40 / 60 / 120 = 0.67 / 0.65 / 0.65 / 0.58;
  - half-lives, rising smoothly: 0.55, 0.52, 0.54, 0.60, 0.65, 0.72, 0.77 from h0 to h60;
  - PAY definition: I8 0.65, fmv 0.77; options 0.25-0.5 unchanged.
- **Both neutralisations:** styled 0.77, plain 0.75. Both halves are positive (more liquid half 0.71 styled, 0.85 plain).
- **By year (styled, h60):** 2012 0.61, 2013 −0.62, 2014 0.62, 2015 1.49, 2016 1.86, 2017 0.23, 2018 −0.52, 2019 1.34, 2020 2.08, 2021 0.16 (8 of 10 positive).
- **Sides:** both pay (long Sharpe 0.46, short 0.25 at h60).
- **Factors:**
  - momentum beta +0.01, reversal +0.02, residual 0.73;
  - 21-day reversal control: correlation −0.02, residual 0.79.
- **Concentration:**
  - Top-1% name-days give 24% of absolute P&L; the top 10 names give 63%.
  - Largest name-day: SRPT 2012-10-03 (+200%, the eteplirsen data; real; also IN1's largest).
  - One `suspect` bar: CLSN 2013-01-31 (−81%, the ThermoDox failure; real).
  - Clipping at ±30% changes it little (0.74).
  - Recent IPO names (BLNK, UPWK, ITCI) are among the top contributors.

**`__ctr0p5_z_fmv_h20` (runner-up, the fast reading):**
- 0.77 at h0 (residual 0.77), 9 of 10 years positive (2015 −1.11 the exception). IC is positive at lags 1-12.
- Its half-life profile is U-shaped (0.77, 0.57, 0.50, 0.50, 0.59, 0.69, 0.76), with turnover 0.20 at h0.
- At h0 the least liquid tercile carries it (Sharpe 0.91) and the most liquid loses (−0.19).
- So it is more fragile than the main.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · net | By year (styled, best-gross h) | Gross by half-life (styled, h0 → h60) |
|---|---|---|---|---|
| `__ctr0p5_z_fmv` (main) | 0.21 (h0) · 0.21 · 0.21 · 0.1 · −0.17 | 0.15 (h0) · 0.15 · −0.15 | 2022 −0.65, 2023 1.12 | 0.21, 0.10, 0.01, −0.07, −0.12, 0.01, 0.15 |
| `__ctr0p5_z_fmv_h20` | 0.34 (h0) · 0.34 · 0.32 · −0.3 · −0.18 | 0.53 (h0) · 0.53 · −0.20 | 2022 −0.23, 2023 0.96 | 0.34, −0.17, −0.18, −0.04, −0.05, 0.05, 0.13 |
| (none), catalogue form | 1.02 (h60) · 0.70 · 1.15 · 2.6 · 0.62 | 0.54 (h60) · 0.36 · 0.26 | 2022 1.62, 2023 0.41 | 0.70, 0.63, 0.67, 0.76, 0.90, 0.99, 1.02 |

- **The signed expressions don't confirm.** Both stay slightly positive unsmoothed: main 0.21, fast reading 0.34 styled, 0.53 plain. Both have 2022 negative and 2023 positive.
- The main's `ex` profile (rising with smoothing) is gone on `cf`.
- On `cf` the main's long side loses (Sharpe −0.23) and the short side pays (0.47).
- **The catalogue's own form, flat on `ex`, is the best on `cf`:** 1.02 at h60, both years positive, mostly the short side (names without purchases lag).
- IN1 showed exactly the same reversal: signed main 0.28 at h0 on `cf`, catalogue form 0.81. So this is one pattern across the two theses, not two. On `cf` the one-sided "any discretionary insider purchase" score paid, and the size-signed scores did not. I read it, as IN1 did, as a 2-year sample against a 10-year one, but now seen twice.

## 6. Recommendation

- **Main: `r2_in2_buy_vs_pay__ctr0p5_z_fmv`.**
  - The score: each discretionary officer or director purchase is signed by its size against the buyer's own equity pay over the past 400 days, ln((1 + r)/1.5) with r = value / max(PAY, $50,000). Purchases of more than half a year's pay count for, smaller ones against. PAY counts stock awards at any reported price. The score is decayed over 60 sessions and z-scored.
  - `ex`: styled gross 0.77 at h60 (0.55 at h0), residual 0.73, plain 0.75. Plateau over centre, window, option value and half-lives. Correlation 0.49 with IN1's main, residual 0.40 after it.
  - `cf`: 0.21 at h0, about 0 smoothed.
- **Runners-up:**
  - `__ctr0p5_z_fmv_h20`: the 20-session window. `ex` 0.77 at h0; `cf` 0.34 at h0 (plain 0.53).
  - The catalogue form (no suffix), as the reference: `ex` 0.13, `cf` 1.02 at h60.
- **Expressions tried:** 40, all kept in the registry.
- **For the user to judge:**
  - **IN2 or IN1.** IN2's signed score is a partial copy of IN1's (correlation about 0.5). What it adds sits in the more liquid half, as the catalogue predicted.
  - **The PAY definition.** The catalogue's I8 (stock awards only if priced below 0.2 of the stock) misses market-priced awards. Counting them (`__fmv`) is my change, and it helped on `ex`. It is a definition choice, not a tuned parameter, but it was chosen after seeing `ex`.
  - **The `cf` reversal, now seen in both IN1 and IN2.** The size-signed purchase scores fade on 2022-2023, while the plain one-sided purchase score, flat on `ex`, pays. Worth a look across all purchase theses before trusting either reading.
  - **The tier effect.** Officers' purchases as a one-sided score lose in both IN1 and IN2. A common centre partly bets directors against officers.
- **Costs** (judge on gross): turnover is about 2.8% a day at h60. Net on `ex` is +0.44 for the main.

## 7. Harness gaps and data problems

- **The leak gate can't test event-table alphas** (as IN1 found). I tested by monkeypatching the module's three loaders with synthetic tables, plus an event-table truncation test that the gate does not have. A hook in `leak.check_alpha` to seed a module's event frames, with a truncation check on `known`, would let the gate cover these alphas.
- **Grant data:**
  - 210,000 non-derivative code A lines (2006-2021) carry a price. I8 treats those near the market price as not pay (ESPP-like); many are restricted stock or fee shares reported at fair value. `__fmv` counts them all, which can include real ESPP purchases.
  - The roster median for buyers without grants is usually 0 (68%), so most fallback events sit at the $50,000 floor.
  - The roster's "no longer subject to Section 16" flag is read from the trades and holdings lines of the same filing (the owners table lacks it).
- **No bad bars** among the top name-days beyond the real, flagged CLSN 2013-01-31.
- **No 2024+ rows were read or printed.** Every loader filters `known` ≤ 2023-12-31, and every diagnostic used 2012-2021 events whose forward window ends before 2022.
- **Speed:** a 12-alpha `ex` batch took about 7 minutes, of which about 1 minute was setup. The event build takes about 4 s per alpha (owners table, grants, as-of joins). The 3 alphas on `cf` took 40 s.
