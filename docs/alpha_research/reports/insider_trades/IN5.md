# IN5 · `in_buy_breadth`: how many of the insiders are buying

*Round 2, 2026-12-18, on the rebuilt panel. Code: `src/veyra/research/alphas/r2/insider_trades.py` (appended after IN2; IN1 and IN2 untouched, their loaders reused). 35 expressions, all `r2_in5_buy_breadth[__variant]`.*

## 1. Mechanism

One insider buying may have private reasons (liquidity, a signal to the board, a director's ownership guideline). Several officers and directors buying within weeks share a view of the firm, and the share of the roster buying says how widely the view is held. The catalogue expects the count of buyers, scaled by the size of the roster, to predict drift over 1-3 months.

**Events:** IN1's EV_BUY owner-days, unchanged:
- Form 4/5 lines, no amendments, known by 2023-12-31; code P, non-derivative, acquired;
- no 10b5-1 flag; priced within ±20% of the reference close;
- officers and directors who are people; a line reported by two owners counts once;
- at least $10,000 per (owner, known session `K`).

**Breadth:** `NB(t)` = distinct owners with an event whose `K` is in (t − W, t], with CEO, CFO, COO, president or chair counted twice (catalogue). Each owner counts once however many events they have in the window.

**ROSTER** (catalogue I4): officers and directors who are people with a Form 3/4/5 known in the 400 calendar days up to t, whose latest filing in that window is not flagged "no longer subject to Section 16" (IN2's `_roster_lines`). Median roster size at an event is 17.

**Catalogue score:** NB / √(|ROSTER| + 1) where NB ≥ 2, else 0. A session with fewer than 20 universe names with a non-zero score is NaN for every name (no position, not a zero book).

**SEAS (variant e, catalogue I13):** the mean NB over the same window ending 252, 504 and 756 sessions earlier. It removes each firm's own calendar of trading windows and director purchase habits.

**What the events look like (2012-2021):** 17,176 name-days with a new purchase whose 40-session window ends before 2022. On 37% of them the stock had two or more distinct buyers live; 54% had NB ≥ 2 once chiefs count twice.

**Timing:**
- Every Form 4 is dated by `known` (EDGAR acceptance before 15:30 New York time: that day; later: the next day), never by trade date. An event counts from `K`, the first session on or after `known`, and is traded at the close of `K`.
- The price band and market cap use bars through `K`−1 (IN1's rule). Roster filings count from their own `K`.
- Look-back: W − 1 ≤ 59 sessions of events, each reading 63 sessions of bars at most; 400 calendar days of roster filings; the seasonal variants add windows ending 756 sessions back (at most 815 sessions). Under the 1,008-session cap.

**Leak checks:** `leak.check_alpha` reports all 35 as "untestable on synthetic data" (the purchase and roster tables are read from disk with real ids). I checked them by hand:
1. **Seeded gate checks.** I monkeypatched `_buy_lines` and `_roster_lines` with synthetic purchases and roster filings on the synthetic panel's ids: 8 owners (2 chiefs), weekend `known` dates, trade dates 0-5 sessions before `K`, prices from the synthetic closes, 5% of roster filings flagged "no longer subject". Then the gate's same-day, future-rows and 4-year look-back checks. All pass with non-trivial scores.
   - The seasonal variants need more than 756 rows, more than the gate's 400-row synthetic panel has. I ran the same-day and future-rows checks directly (`leak.assert_no_same_day_leak`, `leak.assert_no_future_rows`) on a 1,300-row synthetic panel. All pass.
   - The sparse variants needed denser synthetic events or a lower live-name floor (patched to 3) to have any score. Only `__big`'s look-back check stayed untestable; it differs from the main only by an event filter.
2. **Dense truncation check** (FL28's pattern, for sparse event tables). For every third session t (every fifth on the 1,300-row panel), I removed every purchase and roster line known after t and recomputed. Rows ≤ t are unchanged for all 35.
3. `tests/test_alpha_lookback_static.py` passes.

Script: `leakcheck.py` in the scratch folder.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell: gross Sharpe at the best-gross half-life (h), gross at h0, residual Sharpe after momentum and reversal (best-gross h), IC t (all names, NW), turnover, net Sharpe.
- **Styled** = industry + beta, volatility and size (the headline).
- **Plain** = industry only.

Rank transform, rank sizing, W = 30 sessions and chiefs counted twice unless stated. "NB/√R" = NB / √(|ROSTER| + 1).

| Suffix | What is different | Why | Styled: gross (h) · h0 · resid · IC t · TO · net | Plain: gross (h) · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| (none) | NB/√R where NB ≥ 2 | catalogue main | −0.18 (h0) · −0.18 · −0.13 · 2.3 · 0.028 · −0.67 | −0.03 (h0) · −0.03 · −0.16 · 0.7 · 0.026 · −0.31 |
| `__w10` | W = 10 (coverage 0.44) | variant (a) | −0.11 (h0) · −0.11 · −0.11 · −0.0 · 0.030 · −0.66 | 0.12 (h0) · 0.12 · −0.03 · −0.1 · 0.027 · −0.29 |
| `__w60` | W = 60 | variant (a) | −0.18 (h0) · −0.18 · −0.09 · 2.5 · 0.026 · −0.51 | 0.05 (h0) · 0.05 · −0.06 · 0.1 · 0.023 · −0.18 |
| `__ge3` | 1 where NB ≥ 3 (coverage 0.51) | variant (b) | −0.01 (h0) · −0.01 · 0.03 · 0.4 · 0.063 · −0.48 | 0.15 (h0) · 0.15 · 0.04 · −0.7 · 0.086 · −0.21 |
| `__tight` | buyers with first trade dates within 5 sessions of each other | variant (c), "expect sharpest" | −0.28 (h0) · −0.28 · −0.23 · 2.3 · 0.028 · −0.67 | −0.11 (h0) · −0.11 · −0.24 · 0.6 · 0.026 · −0.31 |
| `__nb` | NB alone, including single buyers, no roster scale | variant (d); **the control for the unscaled buyer count** | 0.09 (h0) · 0.09 · 0.19 · 2.0 · 0.028 · −0.43 | 0.23 (h10) · 0.23 · 0.20 · 0.5 · 0.026 · −0.08 |
| **`__seas`** | **NB − SEAS(NB)** | **variant (e); main** | **0.86 (h60) · 0.68 · 1.09** · 0.7 · 0.031 · 0.38 | 0.84 (h60) · 0.60 · 1.02 · 1.2 · 0.030 · 0.43 |
| `__frac` | NB / (|ROSTER| + 1) | "the share of the roster buying" | −0.18 (h0) · −0.18 · −0.13 · 2.3 · 0.028 · −0.67 | −0.03 (h0) · −0.03 · −0.16 · 0.7 · 0.026 · −0.31 |
| `__eq` | chiefs counted once (coverage 0.72) | does the double count matter? | −0.21 (h0) · −0.21 · −0.17 · 1.4 · 0.028 · −0.49 | −0.02 (h0) · −0.02 · −0.16 · −0.4 · 0.025 · −0.19 |
| `__sgn` | signed ln(NB / 1.5) where NB ≥ 1: one buyer against, two or more for | IN1/IN2's lesson (the scale as a sign); the doubt clause | −0.56 (h0) · −0.56 · −0.58 · 2.0 · 0.032 · −0.96 | −0.39 (h60) · −0.46 · −0.53 · 0.2 · 0.031 · −0.66 |
| `__sgn_z` | `__sgn`, z transform | same | −0.54 (h0) · −0.54 · −0.56 · 1.9 · 0.033 · −0.94 | −0.39 (h60) · −0.41 · −0.53 · 0.6 · 0.031 · −0.64 |
| `__big` | only purchases ≥ 1 bp of market cap count (coverage 0.54) | IN1's scale as the event filter | 0.26 (h5) · 0.02 · 0.35 · 1.2 · 0.038 · −0.07 | 0.28 (h5) · 0.17 · 0.20 · 0.5 · 0.058 · 0.06 |
| `__in` | main, ranked among names with ≥ 1 live buyer | does breadth order buyers? | −0.51 (h0) · −0.51 · −0.49 · −2.0 · 0.072 · −0.98 | −0.35 (h0) · −0.35 · −0.43 · −1.8 · 0.031 · −0.57 |
| `__small` | main, less liquid half | catalogue: stronger in the smaller half | 0.09 (h0) · 0.09 · 0.15 · 2.3 · 0.031 · −0.42 | 0.12 (h0) · 0.12 · 0.07 · 1.2 · 0.028 · −0.22 |
| `__large` | main, more liquid half | mirror | −0.51 (h0) · −0.51 · −0.53 · 0.5 · 0.054 · −0.84 | −0.22 (h5) · −0.29 · −0.36 · −0.8 · 0.025 · −0.39 |
| `__seas_w10` | SEAS, W = 10 | window plateau | 0.98 (h60) · 0.54 · 1.09 · 0.9 · 0.038 · 0.46 | 0.91 (h60) · 0.36 · 0.97 · 0.6 · 0.037 · 0.47 |
| `__seas_w60` | SEAS, W = 60 | window plateau | 0.76 (h60) · 0.65 · 1.06 · 2.2 · 0.027 · 0.32 | 0.76 (h60) · 0.62 · 0.98 · 2.7 · 0.026 · 0.38 |
| `__seas1` | baseline 252 sessions back only | one year or three? | 0.45 (h60) · 0.21 · 0.73 · 0.8 · 0.034 · 0.06 | 0.50 (h40) · 0.23 · 0.67 · 1.0 · 0.033 · 0.16 |
| `__seas_z` | SEAS, z transform | shape | 0.60 (h60) · 0.56 · 0.90 · 1.1 · 0.033 · 0.23 | 0.67 (h60) · 0.48 · 0.90 · 1.9 · 0.032 · 0.37 |
| `__seas_new` | NB where SEAS = 0, else 0 | the new-for-the-season leg | 0.19 (h40) · −0.04 · 0.40 · 1.8 · 0.029 · −0.16 | 0.34 (h40) · 0.03 · 0.39 · 0.1 · 0.027 · 0.08 |
| `__seas_hist` | −SEAS where NB = 0, else 0 | the "habitual buyers now silent" leg | 0.83 (h60) · 0.83 · 0.84 · −0.5 · 0.029 · 0.35 | 0.66 (h0) · 0.66 · 0.59 · 0.7 · 0.028 · 0.12 |
| `__seas_eq` | SEAS, chiefs once | robustness | 0.86 (h60) · 0.69 · 1.08 · 0.9 · 0.031 · 0.39 | 0.85 (h60) · 0.60 · 1.03 · 1.4 · 0.030 · 0.45 |
| `__seas_ros` | SEAS / √(|ROSTER| + 1) | the catalogue's roster scale on it | 0.85 (h60) · 0.68 · 1.09 · 0.5 · 0.031 · 0.38 | 0.84 (h60) · 0.60 · 1.03 · 1.2 · 0.030 · 0.44 |
| `__netbig` | buyers ≥ 1 bp of market cap minus buyers < 1 bp | breadth signed by IN1's scale | 0.74 (h60) · 0.69 · 0.80 · 3.2 · 0.029 · 0.35 | 0.57 (h0) · 0.57 · 0.60 · 0.3 · 0.028 · 0.16 |
| `__xsame` | main without purchases another insider made at the same date and price | are big clusters offerings or placements? | −0.14 (h0) · −0.14 · −0.08 · 2.0 · 0.028 · −0.70 | 0.04 (h0) · 0.04 · −0.08 · 0.8 · 0.026 · −0.34 |
| `__xsame_nb` | `__nb` without them | same | 0.12 (h0) · 0.12 · 0.21 · 1.9 · 0.028 · −0.45 | 0.26 (h0) · 0.26 · 0.18 · 0.6 · 0.026 · −0.10 |
| `__offseas` | NB − mean NB of windows ending 126, 378, 630 sessions back | **control: is it the season?** | 0.54 (h2) · 0.53 · 0.52 · −0.1 · 0.033 · −0.05 | 0.55 (h2) · 0.53 · 0.50 · 0.8 · 0.032 · −0.06 |
| `__offseas_hist` | the silent leg against off-season windows | same | 0.61 (h2) · 0.53 · 0.57 · −1.3 · 0.029 · −0.14 | 0.45 (h2) · 0.37 · 0.52 · −0.1 · 0.060 · −0.28 |
| `__past_hist` | the silent leg against every quarter back to 756 sessions | past buying in general | 0.70 (h2) · 0.67 · 0.62 · 2.2 · 0.025 · 0.12 | 0.42 (h2) · 0.41 · 0.47 · 3.5 · 0.024 · −0.17 |
| `__seas_hist_w10` | silent leg, W = 10 | window plateau | 0.95 (h60) · 0.54 · 0.90 · 0.3 · 0.034 · 0.47 | 0.58 (h60) · 0.31 · 0.67 · 0.4 · 0.033 · 0.20 |
| `__seas_hist_w60` | silent leg, W = 60 | window plateau | 0.86 (h0) · 0.86 · 0.82 · 0.5 · 0.025 · 0.29 | 0.68 (h0) · 0.68 · 0.65 · 1.6 · 0.025 · 0.09 |
| `__seas_small` | SEAS, less liquid half | size split | 0.88 (h60) · 0.83 · 1.04 · −1.0 · 0.034 · 0.51 | 0.80 (h60) · 0.72 · 0.89 · −1.9 · 0.032 · 0.44 |
| `__seas_large` | SEAS, more liquid half | size split | 0.34 (h60) · 0.04 · 0.49 · 2.5 · 0.031 · −0.07 | 0.45 (h40) · 0.10 · 0.56 · 2.2 · 0.029 · 0.12 |
| `__seas_hist_small` | silent leg, less liquid half | size split | 0.94 (h60) · 0.85 · 0.95 · −1.6 · 0.031 · 0.55 | 0.66 (h0) · 0.66 · 0.63 · −1.5 · 0.029 · 0.29 |
| `__seas_hist_large` | silent leg, more liquid half | size split | 0.25 (h60) · 0.24 · 0.29 · 2.2 · 0.028 · −0.14 | 0.25 (h2) · 0.21 · 0.17 · 2.1 · 0.027 · −0.25 |

Coverage is 1.00 unless stated. Turnover is at the best-net half-life.

## 3. What I learned

1. **Clusters of buyers lose against single buyers. The catalogue's form is negative (styled −0.18), and so is everything that rewards breadth as such.**
   - Every reading of "more buyers is better" is flat or negative: W 10/30/60, the NB ≥ 3 indicator, tight clusters, the share of the roster, chiefs counted once.
   - The signed form that bets clusters against single buyers (`__sgn`) is −0.56, both legs losing. Ranking buyers by breadth (`__in`) is −0.51.
   - As in IN1 and IN2, the all-names IC is positive (t 2.0-2.5) while the P&L is not: buyers beat non-buyers at the median, and clusters have fat left tails.
2. **Event study** (forward 40-session excess return after each new purchase, winsorised at ±50%, 2012-2021, windows ending before 2022):

   | Distinct buyers live | 1 | 2 | 3 | 4 | 5+ |
   |---|---|---|---|---|---|
   | Name-days | 10,761 | 3,312 | 1,481 | 735 | 887 |
   | Mean, 40 sessions (bp) | +9 | −97 | −23 | −29 | −185 |
   | Median, 40 sessions (bp) | +64 | −1 | +74 | +104 | −84 |

   - The losses sit in clusters of purchases that are small for the company: two buyers below 1 bp of market cap −136 bp, five or more −237 bp. Clusters of large purchases are about flat or positive (4 buyers ≥ 1 bp: +178 bp).
   - Clusters do worse than single buyers in 7 of 10 years (all but 2013, 2017 and 2018).
   - Large clusters of insiders buying at one price on one date (an offering or placement) are not the cause: dropping them (`__xsame`) changes little.
   - So the catalogue's doubt clause ("single-buyer events as strong per name as clusters") applies, and more strongly: single buyers are stronger.
3. **Breadth signed by IN1's scale is IN1 again.** Distinct large buyers minus distinct small buyers (`__netbig`, 0.74 at h60) has P&L correlation 0.86 with IN1's main (`r2_in1_buy_scaled__ctr1_z`). Its residual after IN1's main is about 0 (−0.03). The count adds nothing to the market-cap scale.
4. **The seasonal excess, the catalogue's variant (e), is the reading that works (`__seas`: 0.86 at h60, 0.68 at h0, residual 1.09, plain 0.84).**
   - Both sides pay (long Sharpe 0.55, short 0.49 at h60).
   - Splitting it into its legs:
     - **"new for the season"** (`__seas_new`: buying now, none in the same window 1-3 years back) is weak: 0.19 at h40, −0.04 at h0.
     - **"habitual buyers now silent"** (`__seas_hist`: −SEAS on names with no buyer now) carries it: 0.83 at h0 and at h60, with momentum and reversal betas about 0.
   - This is a reading of breadth the catalogue did not state: when a firm's insiders bought in this part of the year in each of the past years and nobody buys now, the stock lags. It is the absence of the usual buyers, in the spirit of the catalogue's IN35 and IN92, not the presence of many.
5. **It is the season, not just past buying.**
   - The same constructions with off-season baselines (126, 378 and 630 sessions back) are weaker and peak unsmoothed: `__offseas` 0.54 (h2) against 0.86; `__offseas_hist` 0.61 (h2) against 0.83.
   - Past buying in general (`__past_hist`, every quarter back to three years) gives 0.70 (h2).
   - `__seas_hist` keeps a residual Sharpe of 0.83 (h60) and 0.70 (h0) after `__offseas_hist`'s P&L (correlation 0.67 and 0.32).
   - A part is common to past buying in general, but the same-season baseline adds clearly. Three years are better than one (`__seas1` 0.45).
6. **Independent of the purchase signals already built.** P&L correlations of `__seas` (styled best-gross half-life; h0 in brackets), with the residual Sharpe after each:

   | Control | Correlation | Residual Sharpe |
   |---|---|---|
   | IN1's plain purchase score (`r2_in1_buy_scaled`) | +0.43 (+0.43) | 0.96 (0.68) |
   | IN1's main (`__ctr1_z`) | −0.06 (−0.04) | 0.91 (0.72) |
   | The unscaled buyer count (`__nb`) | +0.43 (+0.52) | 1.00 (0.74) |
   | IN2's main | +0.01 (+0.03) | 0.85 (0.67) |
   | 21-day reversal control | +0.18 (+0.21) | 0.73 (0.53) |
   | All five together | | 0.99 (0.69) |

   `__seas_hist` is uncorrelated with all of them (|correlation| ≤ 0.25; residual 0.83 after all).
7. **Catalogue predictions:**
   - "Positive": no for breadth itself; yes for its seasonal excess.
   - "(a) at 30 with (c) as the sharpest": the tight cluster is the worst of the plain forms (−0.28).
   - "Stronger in the smaller half": yes, for every form. The catalogue form is −0.51 in the more liquid half and +0.09 in the less liquid. `__seas` is 0.88 in the less liquid half and 0.34 in the more liquid.
   - "Stronger when buyers include the CEO or CFO": not shown. In the event study a chief's purchase is worse for one or three buyers (single buyer −27 bp against +22 bp without a chief) and better for two, four and five or more. Counting chiefs once or twice changes no expression.
   - "Doubt it if single buyers are as strong per name as clusters": they are stronger.

## 4. Robustness of the chosen ones

**`__seas` (main):**
- **Plateau:**
  - window W 10 / 30 / 60: 0.98 / 0.86 / 0.76;
  - baseline: three years 0.86, one year 0.45, off-season 0.54;
  - chiefs once or twice: 0.86 / 0.86; with the roster scale 0.85;
  - half-lives, rising: 0.68, 0.59, 0.59, 0.64, 0.71, 0.81, 0.86 from h0 to h60.
- **Both neutralisations:** styled 0.86, plain 0.84 (residual 1.09 and 1.02).
- **Size:** the less liquid half carries it (0.88 against 0.34). By liquidity tercile at h60: low 0.61, mid 0.73, high −0.02.
- **By year (styled, h60):** 2012 −1.18, 2013 0.18, 2014 0.95, 2015 −0.01, 2016 2.56, 2017 1.02, 2018 1.81, 2019 2.43, 2020 0.82, 2021 −0.07. Seven of ten positive; the first year is the worst.
- **Factors:** momentum beta −0.12, reversal +0.01; 21-day reversal correlation +0.18 (residual 0.73).
- **Concentration:**
  - Top-1% name-days give 15% of absolute P&L. The top 10 names together lost money (share −18%), so no few names carry it.
  - Clipping daily returns at ±30% raises it (1.02).
  - Two `suspect` bars among the top name-days, both real moves: CLSN 2013-01-31 (−81%, the ThermoDox failure; seen in IN1 and IN2) and FXCM 2015-01-20 (−87%, the Swiss franc shock).

**`__seas_hist` (runner-up):**
- Window plateau W 10 / 30 / 60: 0.95 / 0.83 / 0.86. 0.83 at both h0 and h60.
- Eight of ten years positive at h60.
- Less liquid half 0.94, more liquid 0.25.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main was fixed before `cf`. Runners-up: the silent leg, and the catalogue's own form as the reference, because IN1 and IN2 both saw their one-sided catalogue form pay on `cf` while their chosen forms did not.

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · net | By year (styled, best-gross h; h0) | Gross by half-life (styled, h0 → h60) |
|---|---|---|---|---|
| `__seas` (main) | 0.32 (h60) · 0.08 · 0.53 · 1.8 · −0.06 | −0.06 (h20) · −0.22 · −0.39 | 2022 0.23 (−0.54), 2023 0.44 (0.73) | 0.08, −0.01, 0.12, 0.20, 0.30, 0.30, 0.32 |
| `__seas_hist` | 0.16 (h10) · −0.08 · 0.30 · 1.4 · −0.34 | −0.17 (h20) · −0.34 · −0.60 | 2022 −0.41 (−0.83), 2023 0.86 (0.73) | −0.08, 0.05, 0.15, 0.16, 0.13, −0.01, −0.03 |
| (none), catalogue form | 0.77 (h20) · 0.51 · 0.90 · 2.4 · 0.43 | 0.24 (h20) · 0.04 · 0.00 | 2022 0.86 (0.84), 2023 0.68 (0.19) | 0.51, 0.36, 0.52, 0.62, 0.77, 0.75, 0.66 |

- **The main expression only half confirms.**
  - Styled, it stays positive and keeps its `ex` shape: rising with smoothing, both years positive at h60.
  - At 0.32 it is far below `ex` (0.86). Plain is slightly negative.
  - On `cf` its long side pays (Sharpe 0.70) and its short side does not (−0.03).
- **The silent leg does not confirm:** 0.16 at best, 2022 negative.
- **The catalogue's form, negative on `ex` (−0.18), is the best on `cf`** (0.77 at h20, both years positive), almost all on its short side (names without clusters lag).
  - That is the third time in this catalogue: IN1 (0.81) and IN2 (1.02) saw the same thing.
  - On `cf`, "insiders bought, one-sided" paid in 2022-2023, against 10 years of `ex` where it did not. I read it as before: a 2-year sample against a 10-year one. But it is now seen in three theses built on the same events, so it is one observation about 2022-2023, not three.

## 6. Recommendation

- **Main: `r2_in5_buy_breadth__seas`.**
  - The score: the number of distinct officers and directors (chiefs twice) who made a discretionary open-market purchase known in the last 30 sessions, minus the average of the same count over the same 30-session window one, two and three years earlier. Rank-transformed.
  - `ex`: styled gross 0.86 at h60 (0.68 at h0), residual after momentum and reversal 1.09, plain 0.84. Plateau over window, chief weighting, roster scale and half-lives. Residual 0.99 after IN1, IN2, the unscaled buyer count and 21-day reversal together.
  - `cf`: 0.32 at h60 styled, 0.08 at h0; plain −0.06.
- **Runners-up:**
  - `__seas_hist`: the silent leg alone (habitual buyers absent this season). `ex` 0.83 at h0 and h60, uncorrelated with every other purchase signal; `cf` 0.16.
  - The catalogue form (no suffix), as the reference: `ex` −0.18, `cf` 0.77.
- **Expressions tried:** 35, all kept in the registry.
- **For the user to judge:**
  - **The thesis as written fails on `ex`.** More buyers predicts worse returns than one buyer, most of all when the cluster's purchases are small for the company. What works is a different reading: breadth against the firm's own seasonal habit, mostly the absence of buyers who usually buy at this time of year. That reading is the catalogue's own variant (e), not one I invented, but its mechanism (silence) is closer to IN35 and IN92 than to IN5's stated idea.
  - **The `cf` pattern across IN1, IN2 and IN5.** Every one-sided "insiders bought" score was flat or negative on `ex` and the best on `cf`. Worth one look across the purchase theses together before trusting either window.
  - **It lives in the less liquid half** (0.88 against 0.34 on `ex`), where costs are higher.
  - **`__netbig`** (0.74) is IN1's main in another form (correlation 0.86); don't count it as a separate alpha.
- **Costs** (judge on gross): turnover about 3.1% a day at h60. Net on `ex` is +0.38 for the main, and +0.51 in the less liquid half alone.

## 7. Harness gaps and data problems

- **The leak gate can't test event-table alphas**, as IN1 and IN2 found. All 35 are "untestable". I tested them with monkeypatched loaders and FL28's dense truncation pattern.
  - The gate's synthetic panel (400 rows) is also too short for any alpha with a seasonal baseline (756 sessions back). Those checks I ran directly on a 1,300-row panel.
  - A hook to seed a module's event frames, and a synthetic panel length chosen from the alpha's declared look-back, would close both gaps.
- **IC vs P&L again:** the catalogue form has IC t 2.3 and a gross of −0.18. Rank IC over a score that is mostly ties at 0 measures the median, and clusters of insider buyers have fat left tails.
- **Data:** no bad bars among the top name-days; the two flagged moves (CLSN 2013-01-31, FXCM 2015-01-20) are real.
- **No 2024+ rows were read or printed.**
  - The loaders filter `known` ≤ 2023-12-31 at the scan.
  - Every diagnostic used 2012-2021 events whose forward window ends before 2022, or `ex` evaluation rows only.
  - 2022-2023 was seen only through the three logged `cf` runs.
- **Speed:** a 15-alpha `ex` batch took about 8 minutes (about 25 s per alpha, two-way). The three `cf` runs took 45 s.
- **Process slip:** the `cf` run started with 5.6 GB available, below the brief's 6 GB floor: I chained the memory reading and the run in one command without a gate. It finished in under a minute with no problem.
