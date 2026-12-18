# SH1 · `svr_level_structural`: the level of short flow, net of where the stock trades

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/short_selling.py`. 24 expressions on `ex`, 3 on `cf`.*

## 1. Mechanism

Shorting that stays heavy for weeks or months comes from patient, informed sellers, and prices adjust to it slowly. FINRA's daily off-exchange short ratio `SV / TV` is mostly set by where and how a stock trades (venue mix, retail clientele, price, liquidity, volatility). So the level is read only after removing those structural controls: `raw = −(Q_w ⟂ K)`.
- `Q_w`: the logit of the volume-weighted short ratio `ΣSV / ΣTV` over the last `w` valid sessions (at least 2w/3 of them), minus its median over members that day.
- `K`: the 21-session mean off-exchange share `min(TV / V, 1)`, the 21-session mean log trade size `ln(dv / trades)`, log price, log 63-session dollar volume and log 63-session volatility.
- The residual comes from a cross-sectional OLS among members, with every input winsorised at the 1st and 99th percentiles.
- A valid day has a bar that is not `ret_suspect`, `TV ≥ 5,000` and `SV ≤ TV` (catalogue shared definitions).

**Timing.** FINRA's file for trade date d is posted by 18:00 and is `known` the next session. On 2012-2021 every trade date's `known` is the next NYSE session; the one longer gap is Hurricane Sandy, still the next session.
- Everything is built on the trade-date row d, from the FINRA file of d and the full bar of d, then delayed one row.
- The score of t therefore reads FINRA files and bars through t−1 only, and nothing of day t.
- The longest look-back is 252 sessions plus one row (`__w252`, `__w21_x252`).

**Leak checks.**
- `leak.check_alpha` reports every SH1 alpha as "untestable on synthetic data": the FINRA arrays are read against synthetic ids and are all NaN. `library.run` evaluated them with that warning.
- The loader now skips the disk cache when no FINRA row matches the panel's ids. Before that fix, the gate's write guard turned the cache write into an error, which would have held the alphas back.
- I therefore ran the same-day, future-rows and look-back checks myself, seeding the three `ctx.get` keys of the as-of FINRA arrays (`r2sh_sv`, `r2sh_tv`, `r2sh_sx`) with a synthetic short and total volume panel.
  - The arrays are seeded as `post_cutoff`: day d's file is full-day information on row d, so the same-day test perturbs it at row t together with the close.
  - They are also passed as `seed` to the future-rows and look-back tests.
  - All 24 alphas pass, with a finite score on 46-90% of synthetic cells.
- Negative control: the main score without its one-row delay fails the seeded same-day test (row 202's full-day data moved the score of row 202). So the seeded test does detect a missing lag.
- Scripts: `leakchk.py` and `leakneg.py` in the scratch folder.
- `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_sh1_svr_level_structural`. Each cell shows:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and 5-day reversal (best-gross half-life);
- IC t (Newey-West, all names);
- daily turnover at the best-net half-life;
- net Sharpe.

**Styled** means industry plus beta, volatility and size; it is the headline, since SH1 is not a style thesis. **Plain** means industry only. All are rank-transformed and rank-sized unless noted.

| Suffix | What is different | Why | Styled: gross · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net |
|---|---|---|---|---|
| (none) | w = 126, full K | the catalogue's expected best | 0.93 (h0) · 0.93 · 0.75 · 1.5 · 0.024 · 0.56 | 0.97 (h0) · 0.97 · 0.86 · 2.2 · 0.021 · 0.63 |
| `__w5` | w = 5 | window curve | 0.98 (h0) · 0.98 · 0.77 · 0.7 · 0.031 · 0.51 | 1.04 (h0) · 1.04 · 0.90 · 1.3 · 0.030 · 0.59 |
| `__w10` | w = 10 | plateau around 21 | 1.07 (h0) · 1.07 · 0.88 · 1.6 · 0.031 · 0.55 | 1.08 (h0) · 1.08 · 0.95 · 2.1 · 0.031 · 0.62 |
| `__w21` | w = 21 | variant (a) | 1.11 (h0) · 1.11 · 0.94 · 2.3 · 0.027 · 0.57 | 1.12 (h0) · 1.12 · 1.00 · 2.8 · 0.027 · 0.64 |
| `__w42` | w = 42 | plateau around 21 | 1.01 (h0) · 1.01 · 0.84 · 2.4 · 0.024 · 0.51 | 1.06 (h0) · 1.06 · 0.95 · 3.0 · 0.024 · 0.60 |
| `__w63` | w = 63 | variant (a) | 0.89 (h0) · 0.89 · 0.72 · 2.0 · 0.023 · 0.53 | 0.96 (h0) · 0.96 · 0.85 · 2.7 · 0.022 · 0.61 |
| `__w252` | w = 252 | variant (a): the slowest level | 0.69 (h2) · 0.68 · 0.48 · 0.9 · 0.023 · 0.34 | 0.76 (h5) · 0.75 · 0.62 · 1.7 · 0.022 · 0.45 |
| **`__ew10`** | exponentially weighted ΣSV / ΣTV, half-life 10, cut at 126 sessions | the w = 21 centre with smooth edges | **1.17 (h0) · 1.17 · 0.99 · 2.4 · 0.030 · 0.57** | **1.20 (h0) · 1.20 · 1.07 · 3.0 · 0.030 · 0.65** |
| `__mq` | w = 126, mean of daily logit ratios `q*` | variant (b): unweighted | 0.86 (h5) · 0.85 · 0.62 · 1.0 · 0.023 · 0.52 | 0.90 (h5) · 0.88 · 0.75 · 1.6 · 0.021 · 0.59 |
| `__svv` | w = 126, `SV / V`, K without off-exchange share | variant (c): consolidated denominator | 0.32 (h0) · 0.32 · 0.27 · 0.7 · 0.027 · −0.00 | 0.38 (h0) · 0.38 · 0.29 · 1.6 · 0.022 · 0.12 |
| `__offx` | w = 126, K = off-exchange share only | variant (d): the old construction | 0.94 (h0) · 0.94 · 0.68 · 0.7 · 0.028 · 0.55 | 0.88 (h0) · 0.88 · 0.77 · 1.6 · 0.027 · 0.56 |
| `__nok` | w = 126, no controls | what K removes | 0.87 (h0) · 0.87 · 0.61 · 0.4 · 0.027 · 0.49 | 0.78 (h0) · 0.78 · 0.66 · 0.9 · 0.026 · 0.45 |
| `__z` | w = 126, z transform | do the tails carry it? | 0.88 (h0) · 0.88 · 0.70 · 1.7 · 0.024 · 0.53 | 0.94 (h0) · 0.94 · 0.82 · 2.3 · 0.023 · 0.61 |
| `__vol` | w = 126, `scale="vol"` | risk-equalised sizing | 0.80 (h0) · 0.80 · 0.59 · 1.5 · 0.033 · 0.34 | 0.89 (h0) · 0.89 · 0.74 · 2.2 · 0.029 · 0.45 |
| `__xq21` | Q_126 ⟂ (K, Q_21) | is the slow part the informed part (Wang, Yan and Zheng)? | 0.57 (h20) · 0.35 · 0.33 · 0.3 · 0.028 · 0.10 | 0.62 (h20) · 0.41 · 0.47 · 1.0 · 0.027 · 0.21 |
| `__w21_x252` | Q_21 ⟂ (K, Q_252) | the recent level against the stock's own long-run level | 1.12 (h0) · 1.12 · 1.00 · 2.9 · 0.034 · 0.55 | 1.07 (h0) · 1.07 · 0.98 · 2.8 · 0.033 · 0.56 |
| `__w21_xrev` | Q_21 ⟂ (K, 5- and 21-session returns) | is it reversal? | 1.08 (h0) · 1.08 · 0.89 · 2.1 · 0.027 · 0.56 | 1.09 (h0) · 1.09 · 0.95 · 2.5 · 0.026 · 0.62 |
| `__w21_dk` | Q_21 ⟂ (K, 21- minus 126-session off-exchange share and trade size) | is the 2020-21 weakness a retail surge? | 1.06 (h0) · 1.06 · 0.87 · 2.1 · 0.027 · 0.53 | 1.09 (h0) · 1.09 · 0.96 · 2.6 · 0.027 · 0.62 |
| `__small` | w = 126, less liquid half only (gated, hold 5) | catalogue: stronger in half S | 1.20 (h2) · 1.17 · 1.05 · 1.6 (event 2.3) · 0.031 · 0.86 | 1.23 (h2) · 1.21 · 1.10 · 0.9 · 0.030 · 0.90 |
| `__large` | w = 126, more liquid half only | mirror | 0.78 (h0) · 0.78 · 0.54 · 2.8 (event 2.2) · 0.022 · 0.40 | 0.79 (h0) · 0.79 · 0.71 · 3.8 · 0.019 · 0.50 |
| `__hivol` | w = 126, above-median volatility only | catalogue: stronger among volatile names | 1.04 (h20) · 1.00 · 0.84 · 2.4 (event 2.9) · 0.031 · 0.73 | 0.96 (h20) · 0.95 · 0.85 · 2.6 · 0.029 · 0.69 |
| `__w21_small` | w = 21, less liquid half | the best window in the stronger half | 1.21 (h5) · 1.14 · 1.06 · 2.0 (event 2.2) · 0.038 · 0.77 | 1.22 (h5) · 1.14 · 1.10 · 1.4 · 0.037 · 0.83 |
| `__w21_large` | w = 21, more liquid half | mirror | 1.05 (h0) · 1.05 · 0.81 · 3.7 (event 3.2) · 0.027 · 0.49 | 1.01 (h0) · 1.01 · 0.91 · 4.1 · 0.025 · 0.55 |
| `__w21_hivol` | w = 21, above-median volatility | as `__hivol` | 1.04 (h5) · 0.97 · 0.89 · 2.5 (event 2.9) · 0.034 · 0.70 | 0.97 (h5) · 0.90 · 0.90 · 2.8 · 0.032 · 0.64 |

For gated alphas, the IC t in brackets ("event") is the IC over the subset; the all-names IC also ranks the zeros.

## 3. What I learned

1. **The thesis works, and every reading keeps its sign.** All 24 expressions have positive gross returns both ways, and all but `__svv` and `__xq21` have a gross Sharpe of 0.69-1.23. Turnover is low (2-4% a day at h0), so every expression except `__svv` is net-positive at 5 bps (0.10-0.90).
2. **The informative level is the last month's, not the last six months'.** This is the opposite of the catalogue's expectation (126 sessions) and of the "long-term flow is the informed part" reading.
   - The window curve (styled, best gross) is a clean plateau peaking near 21 sessions: 0.98 / 1.07 / 1.11 / 1.01 / 0.89 / 0.93 / 0.69 for w = 5 / 10 / 21 / 42 / 63 / 126 / 252.
   - `__xq21` removes the last month from the 126-session level and loses most of the edge (h0 0.35).
   - Yet the P&L of all windows from 21 to 252 correlates 0.93-0.99: one book, whose freshest part carries the return.
   - The exponentially weighted version (`__ew10`, half-life 10) is the best unconditional reading: 1.17 / 1.20.
3. **Removing the structural level (K) adds IC more than Sharpe, and the sign does not depend on it.**
   - No controls (`__nok`): 0.87 gross, IC t 0.4.
   - Off-exchange share only (`__offx`, the old construction): 0.94, IC t 0.7.
   - Full K: 0.93, IC t 1.5.
   - The catalogue's doubt ("if the sign depends on whether `offx` is controlled, the level is venue mix") is not borne out.
4. **The denominator matters.** `SV / V` (`__svv`) falls to 0.32. Dividing by consolidated volume mixes the short ratio with the off-exchange share, which varies a lot across stocks and time (11-44%). Off-exchange shorting has to be read against off-exchange volume.
5. **It is not reversal, momentum or residual reversion.**
   - P&L correlation at h0: 0.03-0.04 with the 21-session reversal control (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`) and about 0.10 with `pca_s` (`r2_pa1_pca_s_ctrl`).
   - Removing both leaves a gross Sharpe of 1.08 for `__ew10` (0.84 for the main).
   - `mr_r2` is 0.02-0.13, and adding the 5- and 21-session returns to the regression (`__w21_xrev`) leaves 1.08.
   - The style correlations are small (momentum 0.16, 5-day reversal −0.35 as a position correlation, liquidity −0.14).
6. **Both legs earn; the long leg earns more.** For `__ew10` at h0 (against the equal-weighted market), the long leg makes 1.2% a year (Sharpe 1.47) and the short leg 0.6% (Sharpe 0.71). The lightly shorted names are about two thirds of the P&L.
7. **The catalogue's conditioners help a little.**
   - The less liquid half beats the more liquid half: `__small` 1.20 against `__large` 0.78, and `__w21_small` 1.21 against `__w21_large` 1.05.
   - Above-median volatility helps at w = 126 (`__hivol` 1.04 against 0.93) but not at w = 21 (1.04 against 1.11).
   - The IC behaves the other way: it is largest in the more liquid names (`__w21_large` IC t 3.7 / 4.1). So the small half earns more through bigger spreads in return, not a tighter ranking.
   - Both halves are clearly positive, so this is not a small-cap artefact.
8. **The weak era is 2020-21, and the losses are short squeezes and crashes.** The h0 gross Sharpe by era for `__ew10` is 3.14 (2012-14), 1.51 (2015-19) and −0.16 (2020-21). Every variant loses in 2018 and 2020.
   - By month (`__w21`), the losses sit in March 2020 (−145 bp), April 2020 (−74 bp) and January 2021 (−144 bp, the GameStop squeeze). 2018 loses in March-June and October-November.
   - These are exactly the episodes the catalogue's crowding and squeeze conditioners (SHC7, SHC8) are meant to catch.
   - Controlling for a surge in retail trading (`__w21_dk`) did not change 2020-21. Neither did reversal (`__w21_xrev`).
   - Only `__w21_x252` (the recent level against the stock's own long-run level) is flat in 2020-21 (+0.07). It is also the most orthogonal reading: residual 1.00, `mr_r2` 0.02, P&L correlation 0.64 with the main and 0.78 with `__ew10`.
9. **Sizing and shape:** `z` (0.88) and `scale="vol"` (0.80) are both below the rank default (0.93). No extreme scores drive the result: the top 1% of name-days give 11% of absolute P&L, and the ±30% clip changes nothing.
10. **The largest name-days are real biotech jumps, not bad bars**, and none is flagged `suspect`: MGNX on 2020-05-06 (+231%), PBYI on 2014-07-23, ICPT on 2014-01-09, ITCI on 2019-12-23 and KRYS on 2021-11-29. They fall on both sides of the book.

## 4. Robustness of the chosen ones

- **`__ew10` (main):**
  - Window plateau: w = 10 / 21 / 42 give 1.07 / 1.11 / 1.01, and the w = 21 box has P&L correlation 0.99 with it.
  - Half-life plateau, styled: 1.17 / 1.07 / 1.01 / 0.97 / 0.94 / 0.90 / 0.86 for h = 0-60 (plain 1.20 to 0.90).
  - Both neutralisations agree: styled 1.17, plain 1.20, styled-plain P&L correlation 0.96. It is not a style bet.
  - By year (best gross): 2012 3.32, 2013 1.66, 2014 4.21, 2015 2.10, 2016 1.66, 2017 2.56, 2018 −0.24, 2019 1.76, 2020 −0.89, 2021 1.02. That is 8 of 10 years positive.
  - IC by liquidity tercile (low / mid / high): 0.0002 / 0.0018 / 0.0046.
  - IC decay is flat out to lag 10 (0.0018 → 0.0015), a slow signal.
- **`__w21_small`:**
  - Half-life plateau: 1.14 to 1.21 from h0 to h20.
  - 8 of 10 years positive; 2018 −0.07 and 2020 −0.14 are only slightly negative.
  - It shares its weak years with the main.
- **`__w21_x252`:**
  - Half-life plateau: 1.00 to 1.12 at every half-life.
  - 9 of 10 years positive (2018 −0.43); its 2015-19 is weaker than the main's (h0 era Sharpe 0.84).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross · h0 · resid · IC t · TO · net | Plain: gross · h0 · resid · IC t · TO · net | By year (styled, best gross) |
|---|---|---|---|
| `__ew10` (main) | 1.88 (h20) · 1.36 · 1.95 · 2.3 · 0.033 · **1.53** | 1.46 (h20) · 1.03 · 1.79 · 2.4 · 0.028 · 1.20 | 2022 2.55, 2023 1.11 |
| `__w21_small` | 1.84 (h60) · 0.70 · 1.86 · 1.2 (event 1.7) · 0.031 · 1.55 | 1.47 (h60) · 0.26 · 1.39 · 0.0 · 0.030 · 1.18 | 2022 1.44, 2023 2.25 |
| `__w21_x252` | 1.76 (h60) · 0.16 · 1.76 · 0.4 · 0.036 · 1.31 | 1.56 (h60) · 0.13 · 1.76 · 0.6 · 0.036 · 1.17 | 2022 2.90, 2023 0.51 |

- All three hold their sign on `cf`, with gross Sharpes of 1.8-1.9 and net Sharpes of 1.3-1.55, positive in both years.
- The main is positive at h0 too (1.36 styled, 1.03 plain). Its `cf` residual after momentum and reversal (1.95) is as high as its gross, so it is not a momentum or reversal ride in 2022-23 either.
- The two runners-up are weak unsmoothed on `cf` (h0 0.70 and 0.16) and pay only when smoothed (best at h60). On `ex` they were flat across half-lives. Their `cf` edge is slower than on `ex`.
- Both legs earn on `cf` for the main (long 2.0% a year, short 1.6% a year at the best-net half-life).

## 6. Recommendation

- **Main: `r2_sh1_svr_level_structural__ew10`.**
  - Score: minus the exponentially weighted (half-life 10 sessions) logit off-exchange short ratio, net of the market's median and of the stock's trading structure (off-exchange share, trade size, price, liquidity, volatility). Styled neutralisation, rank, held unsmoothed or with a short half-life.
  - `ex`: gross 1.17 styled / 1.20 plain (h0), residual 0.99 / 1.07, IC t 2.4 / 3.0, turnover 3% a day, net 0.57 / 0.65.
  - `cf`: gross 1.88 (h20) / 1.36 (h0), net 1.53.
  - It is the catalogue's own idea with a shorter window than the catalogue expected. The w = 21 box (`__w21`) is the same book (P&L correlation 0.99) if a simpler form is preferred.
- **Runners-up:**
  - `__w21_small`: the same score in the less liquid half (the catalogue's predicted conditioning). Highest `ex` gross (1.21) and net (0.77 / 0.83); `cf` 1.84 but only when smoothed.
  - `__w21_x252`: the recent level against the stock's own long-run level. The most orthogonal reading (`mr_r2` 0.02, P&L correlation 0.78 with the main) and the only one flat in 2020-21. `cf` 1.76, smoothed only.
- **Expressions tried:** 24, all kept in the registry. The catalogue's main form, `r2_sh1_svr_level_structural` (w = 126), is the reference (0.93 / 0.97).
- **For the user to judge:**
  - The edge has weakened through time on `ex` (3.1 → 1.5 → −0.2 by era), then came back strongly in 2022-23. Its losses are concentrated in squeeze and crash months: March-April 2020, January 2021 and 2018. A crowding or short-factor-drawdown conditioner (SHC7, SHC8) is the natural next test, and a candidate input for the model.
  - Whether to keep the catalogue's 126-session form alongside the 21-session one. They are one book (0.96), so probably not both in a combination.
  - This is a long-led signal: the lightly shorted names earn twice what the heavily shorted ones lose.

## 7. Harness gaps or data problems

- **The leak gate cannot test FINRA-based alphas:** the synthetic panel's ids match no FINRA row, so the score is all NaN and the gate reports "untestable" and lets them through. I seeded the as-of arrays myself (section 1).
  - Suggestion: let `disk_inputs` seed the `r2sh_sv` / `r2sh_tv` / `r2sh_sx` keys as `post_cutoff` (they are full-day data of row d), so the gate covers this catalogue itself.
- **The gate and disk caches:** an alpha whose loader writes a disk cache (the dx FINRA cache, `_fl_data.finra`) would error under the gate's write guard and be held back. It also spends minutes scanning 36M FINRA rows per run against synthetic ids. I added a cheap "any row for these ids?" check (memoised per panel) before the cached loader, so on a synthetic panel the arrays are all NaN with no read of the full table and no write.
- **Short-exempt volume** (`short_exempt_volume`) has a reserved key (`r2sh_sx`) but is not used: its median share of short volume is 0-0.3%, too small to change the ratio.
- No data problems seen: the largest name-days are real moves, and FINRA `known` is always the next session on 2012-2021.
