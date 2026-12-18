# NW1 · `nonews_reversal`: one-day moves with no article revert

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/news.py` (new module; `FILE_TAGS` entry `r2/news.py` added). All names start with `r2_nw1_nonews_reversal`. Benzinga data are used only as article ids, timestamps, ticker links and channel labels (counts); no headline or article text is read.*

## 1. Mechanism

A move on a day with no article is mostly liquidity or noise trading and should revert; a move on a news day carries information and should revert less. The absence of news is the signal.

**Data and timing.**
- Benzinga article x ticker links (`news_tickers`), joined to the article's channels (`news`: id, channels, `id_lag_days` only). An article about one share class counts for every line of the same CIK.
- LIST articles (6+ tickers, or a WRAP channel: markets, movers, pre-market outlook, after-hours center) are counted separately (catalogue N1). Articles with `id_lag_days` > 7 are dropped.
- I place each article myself from its New York publication time, in two windows (catalogue N2):
  - **K-window** of row t: published from the 15:30 cut-off of t−1 to the cut-off of t (12:30 on early closes; `veyra.qa.nyse_calendar.early_closes`). It is never earlier than Benzinga's own `known` session, so it is known at the decision.
  - **R-window** of session k: published in (close of k−1, close of k] (16:00, or 13:00 on early closes), matching the close-to-close return of k. It holds articles published after 15:30 of k, so it is used from row k+1 only.
- `NONEWS[k]`: no non-LIST and no LIST article in the R-window of k. `NEWS[k]`: at least one non-LIST article.
- Returns (N5):
  - `ar` = return (`ret_suspect` bars dropped) minus the equal-weighted mean of the same 2-digit SIC among members (8+ names, else all members).
  - `σ63` = std of `ar` over the 63 sessions before.
  - `z = ar / σ63`, clipped at ±6.
  - `z1530[t]` is the same for the close(t−1)→15:30 move of t (`r_1530`), with σ through t−1.

**Sanity check (2012-2021, primary universe name-days).**
- 81-89% of name-days are NONEWS (small half 86-93%, large half 76-86%), 8-12% are NEWS and 3-8% LIST-only.
- 89-92% have no non-LIST article known by 15:30.
- Mean |z| is 0.66 on NONEWS days and 1.22 on NEWS days.

**Leak checks.**
- `leak.check_alpha` passes for every NW1 alpha except `__ctrl_news`. Against the synthetic panel the article counts are all zero, so most alphas are tested on their price side only, and `__ctrl_news` (which needs news) is "untestable".
- So I also ran the same-day, future-rows and look-back checks with synthetic article counts seeded through the `ctx.get` keys:
  - the K-window counts (`r2nw_kx`, `r2nw_kl`) as known at 15:30 (`seed`);
  - the R-window counts (`r2nw_rx`, `r2nw_rl`, `r2nw_rc`, `r2nw_rxa`, `r2nw_rern`) as post-cut-off data (`post_cutoff`: perturbed at row t like the close).
- All 29 alphas pass every seeded check. `tests/test_alpha_lookback_static.py` and `tests/test_alpha_map.py` pass.

## 2. Expressions tried (`ex`, 2012-2021)

How to read the table:
- **Styled** (the headline: industry + beta, volatility and size) cells show gross Sharpe at the best-gross half-life (that half-life in brackets) · gross at h0 · residual Sharpe after momentum and 5-day reversal (best-gross h).
- **Plain** (industry only) cells show gross best (h) · gross at h0.
- **IC t** is the styled Newey-West IC t over all names. **TO** is the daily turnover at the best-gross half-life. **Net** is the styled best-net Sharpe.
- All are `transform="z"` and `gated=True` (0 outside the live set) unless noted. Controls are marked.

| Suffix | What is different | Why | Styled | Plain | IC t | TO | Net |
|---|---|---|---|---|---|---|---|
| (none) | −z[t−1] on NONEWS[t−1], no non-LIST article known on t (catalogue a) | the catalogue's formula | 0.89 (5) · 0.55 · 0.49 | 0.71 (2) · 0.25 | −0.34 | 0.49 | −0.26 |
| `__z1` | main, \|z\| ≥ 1 (b) | tails carry the reversal? | 0.92 (5) · 0.35 · 0.49 | 0.73 (5) · 0.12 | 0.12 | 0.36 | 0.01 |
| `__small` | main, small half only | the catalogue predicts it is strongest there | 0.84 (10) · 0.50 · 0.50 | 0.67 (5) · 0.26 | −1.35 | 0.36 | −0.16 |
| `__small_z1` | small half and \|z\| ≥ 1 | the catalogue's expected best | 0.98 (10) · 0.45 · 0.65 | 0.78 (5) · 0.23 | −0.77 | 0.23 | 0.19 |
| `__half` | standardised within size half (e) | size halves on their own scale | 0.90 (5) · 0.55 · 0.52 | 0.77 (2) · 0.30 | −0.28 | 0.49 | −0.25 |
| `__rank` | main, rank transform | z puts the weight on the largest moves | 0.91 (2) · 0.63 · 0.46 | 0.72 (2) · 0.30 | −0.12 | 0.78 | −0.31 |
| `__spread` | −z·(1 − 2·NEWS) for every name (d), not gated | adds NW2's continuation leg | 0.99 (10) · 0.30 · 0.72 | 0.75 (5) · 0.11 | −0.51 | 0.36 | −0.33 |
| `__nohard` | "news" = a non-LIST CORP article only | is soft or analyst news "no news"? | 0.85 (2) · 0.49 · 0.34 | 0.65 (2) · 0.19 | −0.24 | 0.76 | −0.30 |
| `__quiet5` | main, and no non-LIST article in the 5 sessions before t−1 | a longer silence (NWC3) | 0.99 (2) · 0.73 · 0.63 | 0.78 (2) · 0.38 | 0.46 | 0.75 | −0.19 |
| `__av` | main, dollar volume of t−1 ≥ 1.5x its 63-session mean | volume without news (catalogue prediction) | **1.09 (10)** · 0.36 · 0.74 | 0.79 (5) · 0.20 | 2.52 | 0.18 | 0.16 |
| `__av2` | the same at 2x | plateau check | 0.68 (20) · 0.30 · 0.46 | 0.49 (20) · 0.04 | −0.19 | 0.09 | −0.05 |
| `__avw` | main x max(ln av, 0) | volume as a weight, not a gate | 1.10 (2) · 0.62 · 0.78 | 0.90 (2) · 0.39 | −0.90 | 0.65 | −0.23 |
| `__d2` | −(z[t−2] + z[t−1]), both NONEWS | the edge looked multi-day | 1.07 (2) · 0.88 · 0.86 | 0.88 (2) · 0.64 | 0.09 | 0.56 | 0.00 |
| `__d3` | −Σz over t−3..t−1, all three NONEWS (c) | three quiet days | **1.20 (0)** · 1.20 · 0.94 | 1.00 (0) · 1.00 | 1.46 | 0.93 | 0.13 |
| `__d5` | the same over five days | plateau check | 0.94 (0) · 0.94 · 0.47 | 0.79 (0) · 0.79 | 0.65 | 0.76 | 0.19 |
| `__d5part` | −Σz over t−5..t−1 of NONEWS days only (news days add 0) | keep names with some news | 0.89 (0) · 0.89 · 0.43 | 0.73 (0) · 0.73 | 0.07 | 0.74 | 0.06 |
| `__d3_av` | `__d3` and mean av over the 3 days ≥ 1.25 | quiet days with heavy volume | 0.97 (10) · 0.52 · 0.63 | 0.82 (2) · 0.60 | 1.85 | 0.16 | 0.19 |
| `__1530` | −z1530[t], no article of any kind known by 15:30 of t | today's quiet move is fresh; the close-based z[t−1] is a day old at the trade | 0.93 (5) · 0.61 · 0.52 | 0.62 (5) · 0.27 | 3.24 | 0.49 | −0.28 |
| `__1530_d2` | −(z1530[t] + z[t−1]), both quiet | 1530 plus the previous day | 1.08 (2) · 0.76 · 0.74 | 0.73 (5) · 0.31 | 2.71 | 0.57 | 0.07 |
| **`__1530_d4`** | −(z1530[t] + Σz over t−3..t−1), all quiet | 1530 plus three quiet days | **1.31 (0) · 1.31 · 1.04** | 0.98 (0) · 0.98 | 3.55 | 0.84 | 0.29 |
| `__1530_d6` | 1530 plus five quiet days | plateau check | 1.14 (0) · 1.14 · 0.84 | 0.87 (0) · 0.87 | 2.71 | 0.72 | 0.32 |
| `__1530_d4_nl` | `__1530_d4` with LIST articles allowed | mask definition | 1.14 (0) · 1.14 · 0.81 | 0.81 (2) · 0.81 | 3.31 | 0.82 | 0.26 |
| `__1530_d4_vol` | `__1530_d4`, `scale="vol"` | sizing | 1.31 (0) · 1.31 · 1.04 | 0.96 (0) · 0.96 | 3.55 | 0.84 | 0.24 |
| `__ctrl_all` (control) | −z[t−1], every name | plain 1-day reversal on the same z | 0.79 (5) · 0.36 · 0.33 | 0.60 (5) · 0.11 | −0.28 | 0.51 | −0.26 |
| `__ctrl_news` (contrast) | −z[t−1] on NEWS[t−1] only | the thesis says this reverts less | 0.36 (2) · 0.34 · −0.10 | 0.24 (2) · −0.01 | −0.62 | 0.60 | −0.82 |
| `__ctrl_d3` (control) | −Σz over t−3..t−1, every name | control for `__d3` | 0.89 (2) · 0.86 · 0.53 | 0.72 (2) · 0.69 | 1.03 | 0.44 | 0.06 |
| `__ctrl_d5` (control) | −Σz over t−5..t−1, every name | control for `__d5` | 0.74 (0) · 0.74 · −0.19 | 0.60 (0) · 0.60 | 0.26 | 0.62 | 0.08 |
| `__ctrl_av` (control) | −z[t−1] where av ≥ 1.5, news or not | control for `__av` | 0.83 (10) · 0.04 · 0.44 | 0.58 (20) · −0.11 | 2.34 | 0.19 | 0.04 |
| `__ctrl_1530_d4` (control) | −(z1530 + Σz over t−3..t−1), every name | control for `__1530_d4` | 0.86 (2) · 0.79 · 0.40 | 0.65 (2) · 0.53 | 2.65 | 0.38 | 0.18 |

Total: 29 registered alphas, of which 23 are expressions and 6 are controls or contrasts.

**By era** (styled gross at the best-gross half-life; 2012-14 / 2015-19 / 2020-21):
- `__1530_d4`: 1.01 / 0.77 / 1.22
- `__d3`: 0.99 / 0.66 / 1.12
- `__av`: 0.16 / 1.60 / 1.21
- main: 0.67 / 0.19 / 0.77
- `__ctrl_all`: 0.37 / 0.48 / 0.94
- `__ctrl_news`: −0.32 / −0.46 / 0.15

## 3. What I learned

1. **The thesis holds in its simplest test.**
   - Reversal after no-news days beats reversal after news days. The main expression's styled gross is 0.89 (h0 0.55); the news-day contrast's is 0.36 (h0 0.34), with a residual of −0.10 after momentum and reversal.
   - Plain reversal on all names (`__ctrl_all`) sits in between, at 0.79 (h0 0.36). The full spread (`__spread`), which adds news-day continuation, reaches 0.99 only when smoothed (h10); unsmoothed it is 0.30.
   - The news-day leg does not continue in the short run here; that is NW2's question.
2. **The catalogue's formula is mostly plain reversal.**
   - About 88% of name-days are NONEWS, so the mask drops few names. The main's P&L correlates 0.94 with `__ctrl_all` and 0.84 with a 1-month reversal control.
   - Regressed on `__ctrl_all`, the main keeps a residual Sharpe of 0.72 at h0, but −0.23 at its best (h5).
   - The mask improves the unsmoothed one-day trade. Once that is smoothed, plain reversal already does the same job.
3. **Why the catalogue's one-day formula is weak: the move is a day old when traded.**
   - z[t−1] is the close-to-close move of t−1, traded at the close of t, so the first day of the reversal is already gone. Its h0 gross is only 0.55, and IC t is about 0.
   - Two fixes both helped:
     - add the fresh 15:30 move of t (`__1530`: IC t 3.2);
     - sum the move over several quiet days (`__d2` 1.07, `__d3` 1.20, `__d5` 0.94).
   - Combining them gives `__1530_d4`, 1.31 at h0: the 15:30 move of t plus the three earlier sessions, all without an article.
4. **The no-news mask adds most where the move is multi-day.** Each expression against its own all-names control (same z, same window; regression of daily P&L):
   - `__d3` on `__ctrl_d3`: correlation 0.93, residual Sharpe 1.06 at h0 (1.15 after also removing the 1-month reversal and `pca_s` books).
   - `__1530_d4` on `__ctrl_1530_d4`: correlation 0.92, residual Sharpe **1.47** at h0 (1.56 with the 1-month reversal and `pca_s` also removed). At the smoothed best it drops to 0.47.
   - `__d5` on `__ctrl_d5`: residual 0.63 at h0.
   - So a quiet multi-day drift reverts noticeably more than the same drift with news inside it. The gain is clearest unsmoothed, and it is what the thesis predicts.
5. **Volume without news is a different, slower reading.**
   - `__av` (no news, dollar volume of t−1 at least 1.5x normal) peaks at h10 with 1.09. Its P&L correlates only 0.59 with plain reversal and 0.61 with `__1530_d4`. Its residual is 0.74.
   - Its own control, high volume with or without news (`__ctrl_av`), gives 0.83. Removing the news days adds about 0.26, and the regression residual on `__ctrl_av` is 0.59 at best-h.
   - It is weak unsmoothed (h0 0.36) and weak in 2012-14 (0.16). At 2x (`__av2`) the gross falls to 0.68 (best at h20): no plateau beyond 1.5x.
   - Using volume as a weight (`__avw`, 1.10 at h2) brings the correlation with plain reversal back to 0.84.
6. **The small-half prediction fails.**
   - `__small` (0.84) and `__small_z1` (0.98) are no better than the whole universe.
   - By liquidity tercile the main's styled Sharpe is 0.30 / 1.04 / 0.90 (low / mid / high), and `__d3`'s is 0.72 / 0.98 / 1.23.
   - Only the 15:30 versions lean to the least liquid names (`__1530_d4`: 1.44 / 0.81 / 0.81), probably because the 15:30 move of thin names holds more bid-ask and flow noise.
7. **What counts as news matters a little.**
   - Counting only hard corporate articles as news (`__nohard`) is worse (0.85 vs 0.89 at best-h, 0.49 vs 0.55 at h0): soft and analyst articles also mark informed moves.
   - Allowing LIST-only days (`__1530_d4_nl`) costs 0.17 (1.14 vs 1.31).
   - A longer silence (`__quiet5`) helps the one-day form (0.99, h0 0.73).
8. **Not driven by a few names.**
   - `__1530_d4`: top 1% of name-days give 14% of absolute P&L, the top 10 names about 0%, and clipping returns at ±30% gives 1.34.
   - The largest name-days are March 2020 moves and real biotech jumps. None carries the `suspect` flag.
   - Both sides pay (long Sharpe 1.32, short 0.90).

## 4. Robustness of the chosen ones

- **`__1530_d4`:**
  - Window plateau: 15:30 alone 0.93, + 1 day 1.08, + 3 days 1.31, + 5 days 1.14. The days-only forms are 1.07 / 1.20 / 0.94.
  - By year (styled, h0): positive in 9 of 10 years (2012 3.5, 2013 2.7, 2014 0.4, 2015 1.9, 2016 1.2, 2017 1.8, 2018 1.3, 2019 −0.4, 2020 2.2, 2021 0.6).
  - Both neutralisations are positive (styled 1.31, plain 0.98). Volatility sizing gives the same 1.31. The mask variant without LIST articles gives 1.14.
  - The gross falls slowly with smoothing (1.31 / 1.21 / 1.14 / 1.10 / 0.93 at h0 / 2 / 5 / 10 / 20). Net is best at h20 (0.29; turnover 0.14), against −1.59 at h0 (turnover 0.84).
  - Its P&L correlates **0.99** with `__d3`: the 15:30 move adds a little Sharpe but does not make a different strategy. `__d3` is the close-only version of the same trade.
- **`__av`:**
  - Positive at every half-life from h2 (0.89 / 1.05 / 1.09 / 1.00 / 0.77 at h2 / 5 / 10 / 20 / 40).
  - Positive in 8 of 10 years at best-h, but uneven: 2014 −1.5, 2019 −0.2.
  - More concentrated than `__1530_d4`: top 1% of name-days give 19% of absolute P&L. Clipping returns at ±30% gives 1.20.
- **Main (catalogue a):** at its best half-life it adds nothing over plain reversal (point 2). At h0 it beats `__ctrl_all` (0.55 vs 0.36).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · IC t · net | Plain: gross (h) · h0 · resid · net | By year, styled (best-h / h0) |
|---|---|---|---|
| `__1530_d4` (main) | 0.37 (60) · 0.10 · 0.65 · 0.4 · −0.01 | 0.95 (2) · 0.92 · −0.08 · 0.23 | 2022 0.34 / −0.24; 2023 0.45 / 0.65 |
| `__av` | 0.85 (10) · 0.61 · 0.89 · 1.6 · 0.00 | 0.83 (2) · 0.40 · 0.19 · 0.09 | 2022 0.70 / −0.22; 2023 1.03 / 1.46 |
| main (catalogue a) | 0.41 (0) · 0.41 · 0.35 · 0.4 · −0.44 | 1.21 (2) · 0.97 · 0.58 · −0.04 | 2022 0.51 / 0.51; 2023 0.29 / 0.29 |

- **`__1530_d4` keeps its sign on both versions, but the styled headline weakens to 0.37 (h0 0.10).**
  - The plain version holds (0.95, h0 0.92), but its residual after momentum and reversal is −0.08: in 2022-23 its industry-only P&L is plain reversal.
  - The gap between the versions suggests that in 2022-23 much of the reversal went through the style exposures (volatility and size) that the styled version removes.
- **`__av` holds best:** 0.85 styled at h10 (`ex` 1.09), residual 0.89, plain 0.83, positive in both years at best-h.
- **The catalogue's main** holds at a similar size: 0.41 styled, 1.21 plain.

## 6. Recommendation

- **Main: `r2_nw1_nonews_reversal__1530_d4`.** Minus the industry-adjusted standardised move from the close of t−4 to 15:30 of t, on names with no article over those days (no non-LIST or LIST article in the R-windows of t−3..t−1, none known by 15:30 of t).
  - `ex`: styled 1.31 (h0, also best), residual 1.04; plain 0.98.
  - Over its own all-names control it adds a residual Sharpe of 1.47 at h0.
  - `cf`: weaker styled (0.37), plain 0.95.
- **Runner-up 1: `__av`** (no news, but heavy dollar volume on t−1; best at h10).
  - `ex` 1.09, residual 0.74; `cf` 0.85, residual 0.89.
  - The most distinct NW1 reading (correlation 0.6 with plain reversal and with the main) and the one that held best on `cf`.
- **Runner-up 2: the catalogue's own formula (main name)**, run on `cf` as the reference: `ex` 0.89, `cf` 0.41 / 1.21 plain.
  - `__d3` (`ex` 1.20) is not a separate runner-up: its P&L correlates 0.99 with `__1530_d4`.
  - `__d3` is the close-only form, useful if the 15:30 snapshot is not wanted.
- **Total:** 29 alphas registered (23 expressions, 6 controls or contrasts); nothing dropped.
- **For the user to judge:**
  1. NW1 is mostly a better-filtered reversal. Every expression correlates 0.6-0.95 with plain reversal. Its value is the filter's increment (residual about 1.0-1.5 Sharpe over a same-window control at h0), not a new return source. In a combination with the reversal family, the increment is what counts.
  2. The best forms pay unsmoothed and are expensive (h0 turnover 0.84). Levers: smoothing (h10-h20 keeps 0.93-1.10 gross at turnover 0.14-0.19), the 15:30 execution, and trading only the low-liquidity tercile where the gross is highest (1.44) but costs are too.
  3. The `cf` weakening of the styled `__1530_d4` against a steady plain version.

## 7. Harness gaps or data problems

- **The leak gate cannot see news counts.** `leak.check_alpha` runs news alphas against synthetic ids, so the article counts are zero. It tests their price side, and calls a news-only alpha (`__ctrl_news`) untestable. I seeded the count keys myself (K-window as known, R-window as post-cut-off; script pattern from FQ2).
  - Suggestion: let `disk_inputs` seed `r2nw_*` keys with random counts, the R-window ones as `post_cutoff`.
- **Each leak check reads the 5-million-row link table from disk** (about 10-15 s per synthetic context), so the gate takes about 3-4 minutes for a batch of 14 news alphas. A process-level cache keyed by the panel dates would help.
- **Not used:** `known_safe` (the edit-time rule). NW1 counts articles and uses channel labels, which can be edited after publication (the latest version is stored). The catalogue makes `known` the main version for counts; a `known_safe` robustness variant was not run.
- **Size halves** are by market cap at the close of t−1 among primary members (`min(1000, half the universe)`, so the rule also works on small test panels). Liquidity terciles come from the evaluator.
- **Dollar volume ratio** `av` uses the 63-session mean, not the median as in catalogue N5 (no rolling-median helper; LC11 did the same).
