# IN1 · `in_buy_scaled`: insider purchases scaled to the company

*Round 2, 2026-12-18, on the rebuilt panel. Code: `src/veyra/research/alphas/r2/insider_trades.py`. 39 expressions, all `r2_in1_buy_scaled[__variant]`.*

## 1. Mechanism

Officers and directors buy their own stock when they think it is cheap. The catalogue's point is about scale. A fixed dollar threshold keeps large-cap trades and drops most small-cap ones. Measuring each purchase against market cap (`LB` = ln(1 + basis points of market cap), capped at ln 51) makes a $60,000 purchase in a $300M company count like $6M in a $30B one. The question is whether that scaled size predicts drift over 1-3 months.

**Events** (catalogue I1-I5, I7):
- Form 4/5 lines, no amendments, known by 2023-12-31.
- Open-market purchases: code P, non-derivative, acquired.
- No 10b5-1 flag (`plan_fn` or `aff10b5one`).
- Price within ±20% of the reference close.
- Buyer is an officer or director and a person (the entity regex).
- A line reported by two owners counts once.
- Lines are summed per (security, owner, `K`), keeping owner-days of at least $10,000 (EV_BUY).
- About 3,000-5,000 events a year in 2012-2021, on about 1,100-1,400 names.

**Score:** the linear decay `DEC(x, H)` summed over owners. Names with no live event score 0. A session with fewer than 20 live names gets no score.

**Timing:**
- An event counts from `K`, the first session on or after `known` (public by 15:30), and is traded at the close of `K`.
- Everything price-based reads bars through K−1 only:
  - the reference close is the trade session's close, or K−1's if the trade was on K;
  - market cap is at the close of K−1;
  - dollar volume is the mean over K−63..K−1;
  - the prior return runs K−22..K−1.
- Look-back is at most 120 + 63 sessions.

**Leak checks:** `leak.check_alpha` reports every IN1 alpha as "untestable on synthetic data", because the purchase lines are read from disk with real ids. I ran all three checks (same-day, future rows, 4-year look-back) on all 39 with the line table replaced by synthetic purchases on the synthetic panel's ids. To do that I monkeypatched `_buy_lines`, with prices taken from the synthetic closes, so the panel-side code (reference price, market cap at K−1, dollar volume, prior return, decay, gates) is under test. All pass. The threshold variants needed a second run with larger synthetic purchases to have any events. Scripts: `leakcheck.py` and `leakcheck_big.py` in the scratch folder.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell: gross Sharpe at the best-gross half-life (h), gross at h0, residual Sharpe after momentum and reversal (best-gross h), IC t (all names, NW), turnover, net Sharpe.
- **Styled** = industry + beta, volatility and size (the headline).
- **Plain** = industry only.

Rank transform and rank sizing unless stated. "LB" = ln(1 + bps of mcap) capped at ln 51.

| Suffix | What is different | Why | Styled: gross (h) · h0 · resid · IC t · TO · net | Plain: gross (h) · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| (none) | DEC(LB, 40), all EV_BUY | catalogue main | 0.17 (h0) · 0.17 · 0.29 · 2.1 · 0.027 · −0.35 | 0.34 (h0) · 0.34 · 0.29 · 0.1 · 0.025 · −0.02 |
| `__h10` | H = 10 | variant (a) | 0.53 (h0) · 0.53 · 0.61 · −0.0 · 0.030 · −0.41 | 0.71 (h0) · 0.71 · 0.65 · 0.1 · 0.028 · −0.05 |
| `__h120` | H = 120 | variant (a) | 0.25 (h0) · 0.25 · 0.49 · 2.1 · 0.023 · −0.17 | 0.43 (h0) · 0.43 · 0.48 · −0.4 · 0.022 · 0.15 |
| `__dv` | x = ln(1 + value / dv63) | variant (b), trade against daily trading | 0.14 (h0) · 0.14 · 0.26 · 2.1 · 0.026 · −0.37 | 0.32 (h0) · 0.32 · 0.27 · 0.1 · 0.025 · −0.04 |
| `__cnt` | x = 1 per owner-day | variant (c) | 0.14 (h0) · 0.14 · 0.24 · 2.0 · 0.026 · −0.39 | 0.31 (h0) · 0.31 · 0.25 · 0.3 · 0.025 · −0.05 |
| `__top` | CEO/CFO/COO/president/chair only | variant (d) | −0.26 (h0) · −0.26 · −0.21 · 2.6 · 0.068 · −0.80 | −0.05 (h0) · −0.05 · −0.16 · 0.7 · 0.066 · −0.44 |
| `__bps1` | events ≥ 1 bp of mcap only | variant (e) | 0.32 (h60) · 0.29 · 0.54 · 3.8 · 0.029 · 0.04 | 0.27 (h60) · 0.26 · 0.23 · 1.6 · 0.026 · 0.11 |
| `__usd250` | 1 per owner-day ≥ $250,000 | control: the old fixed-dollar rule | 0.32 (h0) · 0.32 · 0.36 · 1.3 · 0.027 · −0.24 | 0.39 (h0) · 0.39 · 0.34 · 1.4 · 0.025 · 0.01 |
| `__z` | main, z transform | let size set the weight | 0.35 (h0) · 0.35 · 0.46 · 3.6 · 0.030 · −0.15 | 0.36 (h0) · 0.36 · 0.28 · 1.1 · 0.027 · 0.04 |
| `__in` | main, gated to names with a live event | does LB order buyers among themselves? | −0.03 (h0) · −0.03 · −0.02 · −1.6 · 0.035 · −0.38 | 0.11 (h60) · 0.07 · −0.01 · −2.0 · 0.030 · −0.04 |
| `__small` | main, gated to the less liquid half | catalogue: stronger in ranks 1,001-2,000 | 0.09 (h0) · 0.09 · 0.17 · 1.8 · 0.029 · −0.26 | 0.20 (h0) · 0.20 · 0.13 · 1.3 · 0.027 · −0.08 |
| `__large` | main, gated to the more liquid half | mirror | 0.09 (h0) · 0.09 · 0.11 · −0.8 · 0.045 · −0.39 | 0.33 (h5) · 0.29 · 0.29 · −1.3 · 0.042 · 0.03 |
| `__dip` | events after a fall (K−22..K−1 < 0) | catalogue: stronger after a fall | −0.10 (h0) · −0.10 · −0.01 · 2.6 · 0.027 · −0.46 | 0.00 (h0) · 0.00 · −0.12 · 0.1 · 0.025 · −0.20 |
| `__rise` | events after a rise | mirror of `__dip` | 0.26 (h5) · 0.23 · 0.35 · −0.9 · 0.029 · −0.18 | 0.62 (h5) · 0.55 · 0.65 · −0.2 · 0.027 · 0.25 |
| `__bps0p3` | events ≥ 0.3 bp | threshold plateau | 0.15 (h0) · 0.15 · 0.24 · 3.4 · 0.028 · −0.26 | 0.23 (h0) · 0.23 · 0.14 · 1.0 · 0.025 · −0.03 |
| `__bps3` | events ≥ 3 bp (coverage 0.73) | threshold plateau | 0.45 (h60) · 0.45 · 0.55 · 2.5 · 0.029 · 0.22 | 0.38 (h0) · 0.38 · 0.31 · 1.2 · 0.028 · 0.22 |
| `__bps10` | events ≥ 10 bp (coverage 0.10) | threshold plateau | 0.55 (h40) · 0.19 · 0.60 · 0.2 · 0.018 · 0.44 | 0.54 (h40) · 0.35 · 0.52 · 0.6 · 0.016 · 0.47 |
| `__tiny` | events < 1 bp only, count | diagnostic: what the scale discounts | −0.22 (h0) · −0.22 · −0.21 · −0.2 · 0.028 · −0.84 | 0.00 (h0) · 0.00 · −0.11 · 0.2 · 0.027 · −0.44 |
| `__bps1_cnt` | ≥ 1 bp, count | threshold vs intensity | 0.31 (h60) · 0.29 · 0.54 · 3.8 · 0.029 · 0.04 | 0.27 (h0) · 0.27 · 0.20 · 1.6 · 0.026 · 0.11 |
| `__bps1_h10` | ≥ 1 bp, H = 10 (coverage 0.38) | window | 0.54 (h0) · 0.54 · 0.63 · 0.7 · 0.047 · 0.20 | 0.57 (h2) · 0.55 · 0.49 · −0.5 · 0.045 · 0.21 |
| `__bps1_h120` | ≥ 1 bp, H = 120 | window | 0.32 (h60) · 0.27 · 0.48 · 3.2 · 0.025 · 0.01 | 0.28 (h60) · 0.27 · 0.21 · 0.3 · 0.022 · 0.12 |
| `__vol` | main, `scale="vol"` | fat left tails of buyers | 0.20 (h0) · 0.20 · 0.33 · 2.1 · 0.029 · −0.52 | 0.36 (h0) · 0.36 · 0.30 · 0.1 · 0.028 · −0.07 |
| `__bps1_vol` | ≥ 1 bp, `scale="vol"` | same | 0.24 (h0) · 0.24 · 0.35 · 3.8 · 0.032 · −0.15 | 0.20 (h60) · 0.19 · 0.12 · 1.6 · 0.030 · 0.02 |
| `__bps1_z` | ≥ 1 bp, z transform | threshold + size as weight | 0.48 (h0) · 0.48 · 0.60 · 3.8 · 0.030 · 0.11 | 0.40 (h0) · 0.40 · 0.34 · 1.5 · 0.027 · 0.16 |
| `__bps3_h120` | ≥ 3 bp, H = 120 | restore coverage of the sparse threshold | 0.44 (h60) · 0.32 · 0.48 · 3.2 · 0.027 · 0.19 | 0.31 (h60) · 0.29 · 0.20 · 0.3 · 0.023 · 0.17 |
| `__bps10_h120` | ≥ 10 bp, H = 120 (coverage 0.92) | same | 0.12 (h60) · 0.04 · 0.09 · 2.7 · 0.030 · −0.07 | 0.11 (h60) · 0.09 · −0.04 · −0.6 · 0.025 · −0.00 |
| `__bps1_z_small` | `__bps1_z`, less liquid half | size split | 0.39 (h0) · 0.39 · 0.50 · 2.8 · 0.035 · 0.01 | 0.39 (h0) · 0.39 · 0.35 · 1.1 · 0.031 · 0.06 |
| `__bps1_z_large` | `__bps1_z`, more liquid half | size split | 0.21 (h0) · 0.21 · 0.21 · 2.2 · 0.031 · 0.01 | 0.35 (h0) · 0.35 · 0.25 · −0.1 · 0.026 · 0.17 |
| `__bps1_rise_z` | ≥ 1 bp after a rise, z (coverage 0.53) | combine the two leads | 0.38 (h20) · 0.29 · 0.42 · 2.0 · 0.037 · 0.15 | 0.46 (h20) · 0.41 · 0.42 · 0.6 · 0.034 · 0.30 |
| `__ctr1` | **signed** x = ln((1 + bps) / 2): above 1 bp for, below against | the scale decides the sign | 0.76 (h60) · 0.56 · 0.82 · 3.1 · 0.028 · 0.37 | 0.48 (h0) · 0.48 · 0.48 · −0.7 · 0.027 · 0.20 |
| **`__ctr1_z`** | `__ctr1`, z transform | **main** | **0.87 (h40) · 0.73 · 0.91** · 3.1 · 0.028 · 0.53 | 0.66 (h0) · 0.66 · 0.64 · −0.5 · 0.031 · 0.37 |
| `__ctr0p3_z` | centre 0.3 bp | plateau of the centre | 0.40 (h0) · 0.40 · 0.49 · 3.9 · 0.030 · 0.07 | 0.34 (h0) · 0.34 · 0.26 · 1.0 · 0.027 · 0.10 |
| `__ctr3_z` | centre 3 bp | plateau of the centre | 0.56 (h60) · 0.43 · 0.50 · 1.1 · 0.027 · 0.26 | 0.31 (h60) · 0.26 · 0.39 · −0.3 · 0.026 · 0.05 |
| `__ctr1_z_h20` | H = 20 | window plateau | 0.93 (h60) · 0.86 · 0.95 · 2.7 · 0.032 · 0.59 | 0.81 (h0) · 0.81 · 0.82 · −0.1 · 0.031 · 0.43 |
| `__ctr1_z_h120` | H = 120 | window plateau | 0.72 (h0) · 0.72 · 0.83 · 3.2 · 0.024 · 0.37 | 0.54 (h0) · 0.54 · 0.51 · −1.4 · 0.025 · 0.24 |
| `__ctr1_z_small` | gated to the less liquid half | size split | 0.67 (h20) · 0.56 · 0.75 · 3.8 · 0.044 · 0.35 | 0.55 (h20) · 0.54 · 0.55 · 0.5 · 0.042 · 0.31 |
| `__ctr1_z_large` | gated to the more liquid half | size split | 0.86 (h60) · 0.45 · 0.84 · 1.6 · 0.027 · 0.58 | 0.66 (h60) · 0.42 · 0.67 · 1.0 · 0.025 · 0.44 |
| `__ctr1_z_xtop` | without CEO/CFO/COO/president/chair | are the "against" events token buys by chiefs? | 0.90 (h20) · 0.81 · 0.93 · 3.4 · 0.028 · 0.56 | 0.71 (h0) · 0.71 · 0.68 · 0.4 · 0.027 · 0.38 |
| `__usdctr_z` | signed ln(value / $100,000), no mcap | control: is it the scale or just the dollars? | 0.38 (h0) · 0.38 · 0.34 · −1.2 · 0.029 · −0.02 | 0.43 (h40) · 0.33 · 0.37 · 0.3 · 0.028 · 0.13 |

Coverage is 1.00 unless stated. Coverage below 1 means sessions with fewer than 20 live names, which the catalogue's I7 rule leaves unscored.

## 3. What I learned

1. **The catalogue's form is close to flat (styled 0.17), and the IC misleads.** The all-names IC is positive (t 2.1, flat over 12 lags), so buyers do beat non-buyers in rank terms. But the P&L is 97% long side with a long Sharpe of 0.12, and clipping daily returns at ±30% doubles it (0.35). Buyers have a better median and a fat left tail. Count, dollar-volume scale and LB all give the same 0.14-0.17, because they share the event set and the rank transform orders only the buyers among themselves.
2. **The scale doesn't work as a weight. It works as a sign.**
   - Ranking buyers among themselves by LB (`__in`) gives about 0.
   - Selecting by it does work: gross rises steadily with the threshold. `__tiny` (< 1 bp) −0.22, all 0.17, ≥ 0.3 bp 0.15, ≥ 1 bp 0.32, ≥ 3 bp 0.45, ≥ 10 bp 0.55 (on 10% of sessions).
   - Purchases that are small for the company are not neutral; they lose. So I scored them against: `__ctr1` = ln((1 + bps)/2), positive above 1 bp and negative below. Styled gross went from 0.17 to 0.76, and to 0.87 z-scored. Both legs pay (`__ctr1_z` long Sharpe 0.60, short 0.26).
   - The long leg now holds the large-for-the-company buys. The short leg holds names whose only insider purchases are small relative to their size.
3. **It is the market-cap scale, not the dollar size.** The same signed construction centred on a fixed $100,000 (`__usdctr_z`) gives 0.38. Its P&L correlation with `__ctr1_z` is 0.48. This is the catalogue's thesis, in a form it did not write.
4. **The "against" side is not the chief executives' token buys.** I expected small CEO/CFO purchases in large caps (IN15's "token" buys) to drive it, because `__top` alone loses money (−0.26, worst in the large-cap tercile). But dropping all chief purchases leaves `__ctr1_z_xtop` at 0.90. Directors' and other officers' small purchases carry the same negative information.
5. **Catalogue predictions that did not hold:**
   - "Stronger after a fall": `__dip` −0.10, `__rise` 0.26 styled and 0.62 plain. Purchases after a rise do better. Buying into a falling stock is closer to the catalogue's own IN15 (token buys after bad news).
   - "Stronger in ranks 1,001-2,000": for `__ctr1_z` the two halves are similar (small 0.67, large 0.86 styled), although the IC by liquidity tercile is highest in the least liquid (0.0058 / 0.0027 / 0.0013). The catalogue's own doubt clause ("the smaller half shows no more drift than the larger half") applies to the P&L, not to the IC.
   - "All of it in the first two sessions": no. The IC of `__ctr1_z` is flat from lag 1 to lag 12, and gross rises with smoothing (h0 0.73 → h40 0.87).
6. **Short windows look better unsmoothed** (`__h10` 0.53 vs 0.17 at H = 40). But the `__h10` IC is negative at lags 1-6 and positive after, and its P&L is long-only with 34% from the top 1% of name-days. I read it as noisy. For the signed score the window is a plateau (H = 20 / 40 / 120: 0.93 / 0.87 / 0.72).
7. **Inverse-volatility sizing does not fix the fat tail** (`__vol` 0.20, `__bps1_vol` 0.24). The signed score fixes it: `__ctr1_z` clipped at ±30% is 0.86 against 0.87 raw.

## 4. Robustness of the chosen ones

**`__ctr1_z`:**
- Plateau over the centre (0.3 / 1 / 3 bp: 0.40 / 0.87 / 0.56), the window (H 20 / 40 / 120: 0.93 / 0.87 / 0.72) and every half-life (0.66-0.87 from h0 to h60).
- Positive in both neutralisations (styled 0.87, plain 0.66) and in both liquidity halves.
- Positive with or without the chief executives' purchases.
- By year at h40, styled: 2012 0.93, 2013 −0.53, 2014 0.34, 2015 1.00, 2016 1.38, 2017 1.30, 2018 0.43, 2019 2.04, 2020 1.81, 2021 −0.83 (8 of 10 positive).
- Factor exposure: momentum beta +0.07, reversal −0.06, residual 0.91. Against a 21-day reversal control (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`): P&L correlation −0.16, beta −0.08, residual Sharpe 1.00. So it does not borrow 1-month reversal; the catalogue's form does (+0.35 correlation).
- Concentration: top-1% name-days give 23% of absolute P&L.
  - The largest name-day is SRPT on 2012-10-03 (+200%, the eteplirsen data; real), 10.5% of P&L at h40.
  - One `suspect` bar appears among the top name-days: CLSN 2013-01-31 (−81%, the ThermoDox trial failure; a real move flagged by the 5x rule).
  - Clipping at ±30% changes nothing (0.86).

**`__bps1_z`:**
- IC t 3.8, flat over 12 lags. Gross 0.27-0.48 across half-lives.
- 7 of 10 years positive at h0. Both legs pay.
- Momentum beta −0.15, reversal-21 correlation +0.21.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · net | By year (styled, best-gross h) | Gross by half-life (styled, h0 → h60) |
|---|---|---|---|---|
| `__ctr1_z` (main) | 0.28 (h0) · 0.28 · 0.31 · 1.8 · −0.35 | 0.06 (h0) · 0.06 · −0.33 | 2022 −0.68, 2023 1.49 | 0.28, 0.14, −0.01, −0.28, −0.67, −0.99, −1.02 |
| `__bps1_z` | 0.53 (h0) · 0.53 · 0.59 · 2.2 · 0.09 | 0.17 (h0) · 0.17 · −0.08 | 2022 −0.11, 2023 1.32 | 0.53, 0.19, 0.16, 0.08, 0.02, 0.01, 0.07 |
| (none), catalogue form | 0.81 (h60) · 0.44 · 0.93 · 1.6 · 0.43 | 0.32 (h60) · 0.15 · 0.06 | 2022 1.28, 2023 0.33 | 0.44, 0.27, 0.31, 0.40, 0.58, 0.74, 0.81 |

- **The main expression does not confirm.**
  - Unsmoothed it keeps a positive gross (0.28, IC t 1.8).
  - Its `ex` profile (better with smoothing) reverses: at its `ex` half-life (h40) it is −0.99.
  - 2022 was negative and 2023 positive.
- `__bps1_z` holds at h0 (0.53) but not smoothed.
- The catalogue's own form, flat on `ex`, does best on `cf` (0.81 at h60, both years positive). That is a 2-year sample against a 10-year one. I read `cf` as a warning on the main expression's smoothing, not as a verdict either way.

## 6. Recommendation

- **Main: `r2_in1_buy_scaled__ctr1_z`.**
  - The score: each discretionary officer or director purchase, signed by its size against market cap, ln((1 + bps)/2), so purchases above 1 bp count for and smaller ones against; decayed over 40 sessions and z-scored.
  - `ex`: styled gross 0.87 at h40 (0.73 at h0), residual 0.91, plain 0.66; plateau over centre, window, size halves and half-lives.
  - `cf`: 0.28 at h0, negative when smoothed.
- **Runners-up:**
  - `__bps1_z`: the one-sided reading (only purchases of at least 1 bp, z-scored). `ex` 0.48 at h0; `cf` 0.53 at h0.
  - The catalogue form (no suffix): the reference. `ex` 0.17, `cf` 0.81 at h60. Its P&L partly carries 1-month reversal on `ex` (correlation +0.35).
- **Expressions tried:** 39, all kept in the registry.
- **For the user to judge:**
  - whether the signed reading is IN1's thesis or partly IN15's ("small purchases for show"). The negative side is not driven by chief executives;
  - whether to trust `ex` (10 years, plateau) or `cf` (2 years) on smoothing: on `cf` the main expression only pays unsmoothed;
  - the threshold family (`__bps3`, `__bps10`) gains with the threshold but becomes sparse. The catalogue's 20-live-names rule leaves 27% and 90% of sessions unscored, and the 120-session window that restores coverage dilutes it (`__bps10_h120` 0.12);
  - `__rise` (purchases after a rise, plain 0.62), against the catalogue's "after a fall" prediction.
- **Costs** (judge on gross): turnover is about 3% a day at h40. Net on `ex` is +0.53 for the main, so this one survives 5 bps a side on `ex`.

## 7. Harness gaps and data problems

- **The leak gate can't test event-table alphas.** Every IN1 alpha is "untestable on synthetic data" because the purchase lines are read from disk with real security ids. I tested them by monkeypatching the module's line loader with synthetic purchases (`leakcheck.py`, `leakcheck_big.py` in the scratch folder). Suggestion: a hook in `leak.check_alpha` to seed a module's event frame, not only `ctx.get` arrays, would let the gate cover these alphas.
- **IC vs P&L for one-leg event scores:** the all-names IC ranked the catalogue form as working (t 2.1) while it paid 0.17. Rank IC over a score that is mostly ties at 0 measures the median, and buyers have fat left tails.
- **No data problems found** beyond the one real `suspect`-flagged move (CLSN 2013-01-31). No 2024+ rows were read or printed: every frame I built or printed is filtered to `known` ≤ 2023-12-31 at the scan.
- **Speed:** a 13-alpha `ex` batch took about 9 minutes; 3 alphas on `cf` took 20 seconds.
