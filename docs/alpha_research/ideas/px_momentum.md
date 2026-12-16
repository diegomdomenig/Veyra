# Alpha ideas: daily prices and volume, trends and momentum (PX-M)

*Ideation agent PX-M, written 2026-12-16 before any data was seen. Designed as if at the end of 2023. Universe: top 2,000, research window 2012-2023. No return statistics were computed; the only results referred to are the old top-1,000, 2012-2019 results in the cluster brief.*

## Count of surviving theses

First pass: about 130 candidate theses. Second pass: **75 theses** kept, plus **25 conditioners**. About 35 candidates were merged into other theses as variants, 9 became conditioners, 5 went to other price agents, and 6 were cut (log at the end).

| Type | Days-weeks | ~1 month | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 2 | 18 | 26 | 46 |
| Reversal and overreaction | 0 | 1 | 2 | 5 | 8 |
| Event-driven (events read from the bars) | 0 | 1 | 3 | 3 | 7 |
| Seasonality and calendar | 2 | 6 | 0 | 0 | 8 |
| State-dependent momentum (momentum x condition) | 0 | 1 | 2 | 2 | 5 |
| Risk premia and quality | 0 | 0 | 0 | 1 | 1 |
| **Total** | **2** | **11** | **25** | **37** | **75** |

Priority: 9 A, 41 B, 25 C. Horizon is the expected holding period; formation windows are given in each block.

## Notation and conventions used in every block

**Timing.** A score for day *t* is traded into the close of *t* and uses bars up to the last completed session **u = t − 1** only. Every formula below is written as of *u*. (The repo's alphas are written on row *t* and lagged by the harness; implement at row *u* and let the harness apply the lag.) None of these theses needs the 15:30 price.

**Series** (daily, per stock, NaN where no bar or where `ret_suspect`; never forward-filled):
- `lr` = ln(1 + `ret`); `lr_on` = ln(1 + `r_on`); `lr_id` = ln(1 + `r_id`).
- `mkt` = equal-weighted mean of `lr` over universe members that session.
- `ind(x)` = mean of series x over the members with the same `sic2` that session (at least 5 members with data; otherwise the universe mean). "Leave-one-out" means the stock itself is excluded.
- `rel` = `lr` − `ind(lr)` (industry-relative return).
- `beta[s]` = 252-session OLS beta of `ret` on the equal-weighted market, at least 120 observations, estimated on sessions up to s − 1.
- `a[s]` = `lr[s]` − `beta[s]` · `mkt[s]`; **`e[s]` = `a[s]` − `ind(a)[s]`**: the return left after removing the market (with the stock's own beta) and the industry. This is "the residual" unless a block says otherwise.
- `lh[s]` = `logp[s]` + ln(`high[s]`/`close[s]`), `ll[s]` = `logp[s]` + ln(`low[s]`/`close[s]`), `lv[s]` = `logp[s]` + ln(`vwap[s]`/`close[s]`): the session's high, low and VWAP on the total-return log scale. These are safe across splits because the within-session ratio is as traded and `logp` is adjusted.
- `to[s]` = `dv[s]` / point-in-time market cap (the EDGAR share count times price, as the risk model's `_log_mcap` supplies it, with its own lag). Where the cap is missing, the block gives a fallback.
- `ats[s]` = `dv[s]` / `trades[s]` (dollars per trade).

**Windows.** For any daily series x:
- **`R_x(a, b)`** = sum of x over sessions u − a + 1 … u − b (the a − b sessions that end b sessions before u). NaN unless at least 80% of the sessions are finite. `R(a, b)` without subscript uses `lr`. So 12-1 momentum is `R(252, 21)`, 6-1 is `R(126, 21)`, the last month is `R(21, 0)`.
- **`sd_x(a, b)`** = standard deviation of x over the same sessions. **`T_x(a, b)`** = `R_x(a, b)` / (`sd_x(a, b)` · √(a − b)): the window return in units of its own volatility ("t-stat form").
- `sig` = `sd_lr(252, 0)`, the stock's daily volatility; `sig_e` = `sd_e(252, 0)`.
- Month block j (j = 1, 2, …) = sessions u − 21j + 1 … u − 21(j − 1); `m_j(x)` = sum of x over block j. Block 1 is the most recent month.

**Cross-section** (over `member & primary` stocks with a finite value that day):
- `rk(x)` = rank scaled to [−0.5, 0.5]; `pct(x)` = `rk(x)` + 0.5.
- `z(x)` = winsorise at the 1st and 99th percentiles, then z-score, then clip to ±3. `z_ind`, `rk_ind` = the same within `sic2`.
- All final scores are winsorised with `z()` or ranked before use, which handles the extreme returns of the smallest names. A NaN score means no position.

**Neutralisation.** Unless a block says otherwise, the evaluator's standard neutralisation applies (industry, beta, volatility, size). Blocks marked **[industry neutralisation off]** are about industry-level returns and must be evaluated with `neutral="market+style"`, as the old `mom_ind_12_1` was.

**Size halves.** "Top half" = ranks 1-1,000 by trailing dollar volume, "bottom half" = ranks 1,001-2,000.

**Origin tags.** *checked* = the paper was found by web search during this session (abstract or summary read, not the full text). *from memory* = not looked up.

---

## A. Which part of the past return continues

#### PM1 · `resid_mom_beta` — residual momentum with the stock's own beta removed
- **Thesis:** Firm-specific news spreads slowly, so the firm-specific part of the past year's return continues. The market and industry part of a past return is a bet on factors that reverses when the market turns, which is where momentum's crashes come from.
- **Origin:** adapted from Blitz, Huij & Martens (2011), "Residual momentum" (checked). They use monthly Fama-French residuals over 36 months; this uses a daily market-plus-industry residual.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** build `e` as in the notation (beta from sessions before each s). Score = `T_e(252, 21)`: the sum of `e` over sessions u − 251 … u − 21 divided by its daily standard deviation over the same sessions times √231. Then `z()`.
- **Variants:** (a) `T_e(252, 21)` [main]; (b) `T_e(126, 21)`; (c) `T_e(252, 5)`, a one-week skip; (d) residual from a 252-session time-series regression of `ret` on SPY and the stock's sector SPDR instead of the equal-weighted market and SIC mean; (e) the unscaled sum `R_e(252, 21)`. Expect (a) strongest: the volatility scaling is what Blitz et al. found to matter, and 12 months has the most information.
- **Predictions:** positive. Stronger in the bottom half and among stocks with low R² against the market. Smaller losses than raw 12-1 in April-June 2020 and November 2020. Doubt it if it is no better than raw `R(252, 21)` in both sub-periods, or if variant (c) beats (a) by a wide margin (that would mean the last month carries the signal, a reversal-contaminated result).
- **Closest known factor / old idea:** momentum; old `mom_resid` (0.47), which removed only the industry mean. New: the stock's own beta is removed day by day, the ETF-regression variant, and the larger universe.
- **Priority:** A. The best-documented improvement on plain momentum and only half-tested before.

#### PM2 · `resid_mom_pca` — momentum of the PCA residual
- **Thesis:** Statistical factors capture themes that SIC codes and a single beta miss (rates sensitivity, growth against value, crowded trades). The return left after removing them is closer to pure firm news, which is the part that drifts.
- **Origin:** new construction on the residual-momentum idea (Blitz, Huij & Martens 2011, checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `member`; bars up to u. The repo's `research/pca.py` engine can be reused.
- **Construction:** every 21 sessions (at session r): take members with at least 240 of the last 252 returns; standardise each stock's returns by its 252-session standard deviation; take the top K eigenvectors of the correlation matrix; eigenportfolio returns are the factor returns. Regress each stock's returns on the K factor returns over the same 252 sessions to get loadings. For the next 21 sessions, residual `e_pca[s]` = `ret[s]` − Σ_k loading_k · factor_k[s], with weights and loadings fixed at r (out of sample). Stitch these out-of-sample residuals into one daily series. Score = `T_{e_pca}(252, 21)`, then `z()`.
- **Variants:** K = 5, 15 [main], 30; `T(126, 21)`; subtract the industry mean of `e_pca` as well. Expect K = 15: enough to remove themes, not so many that firm news is absorbed.
- **Predictions:** positive, and lower correlation with the `mom` style than PM1. Stronger in the bottom half. Doubt it if the score's correlation with PM1 is above 0.9 (then it adds nothing) or if results swing with K.
- **Closest known factor / old idea:** residual momentum; old `mom_resid` (0.47) and the short-horizon `pca_s` reversal (1.09), which uses the same residual at 1-2 weeks with the opposite sign. New: the 12-month horizon on that residual.
- **Priority:** A. Same story as PM1 with a cleaner residual; the old library found PCA residuals informative.

#### PM3 · `alpha_mom` — the regression intercept over the formation window
- **Thesis:** A stock's alpha over the past year, estimated together with its factor loadings in the same window, measures how much it gained beyond the factor bets it actually had. Investors under-react to this firm-specific news.
- **Origin:** adapted from Hühn & Scholz (2018), "Alpha momentum and price momentum" (checked); they rank on three-factor alphas from daily returns.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`; ETF returns for SPY, IWM, IWD, IWF from the same bars; `sic2`. Bars up to u.
- **Construction:** over sessions u − 251 … u − 21, run an OLS regression of `ret` on a constant and four regressors: `mkt`; the stock's leave-one-out industry return minus `mkt`; IWM − SPY; IWD − IWF. Require at least 185 observations. Score = the t-statistic of the constant. Then `z()`.
- **Variants:** regressors {market}, {market, industry}, all four [main]; window 126 or 252 sessions; the constant itself instead of its t-statistic. Expect the t-statistic with all four regressors.
- **Predictions:** positive; less exposure to the market and to size and value swings than PM1, so steadier across 2016 and 2020-2022 rotations. Doubt it if it is indistinguishable from PM1 (correlation above 0.9).
- **Closest known factor / old idea:** residual momentum (PM1), old `mom_resid`. The difference from PM1: loadings are fitted inside the formation window, so the realised factor bets are removed exactly, and size and value spreads are included.
- **Priority:** B. Sound, but likely close to PM1.

#### PM4 · `specific_ret_mom` — momentum of the risk model's specific return
- **Thesis:** The book is neutral to industry, beta, volatility and size. Momentum measured on exactly the return the book can earn (the cross-sectional residual to those exposures) should predict that return best; momentum in the neutralised part is wasted signal.
- **Origin:** new (the cross-sectional analogue of residual momentum).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`, the risk model's style exposures (beta, volatility, size from prices and point-in-time market cap) as of the previous close. Bars up to u.
- **Construction:** each session s, regress `ret[s]` across members on industry dummies and the previous close's exposures to beta, volatility and size (the regression `veyra.research.risk` already runs); the residual is `eps[s]`. Score = `T_eps(252, 21)`, then `z()`.
- **Variants:** exposure set {industry, beta, volatility, size} [main] or all 16 styles of the risk model, which then includes the momentum style itself; `T_eps(126, 21)`; unscaled sum. Expect the main set; with all styles the momentum factor's own return is removed and the score should weaken.
- **Predictions:** positive; among the residual-momentum versions this one should lose least to neutralisation (highest ratio of neutralised to raw information coefficient). Doubt it if PM1 and PM2 both beat it.
- **Closest known factor / old idea:** residual momentum; old `dx_latent_factor_mom` (0.53) looked at the factor side of the same split. New: the stock-specific side.
- **Priority:** B. Cheap, since the regression exists.

#### PM5 · `mom_term_blocks` — which months of the past two years continue
- **Thesis:** The months of the formation period do not contribute equally. Novy-Marx found that months 12 to 7 predict more than months 6 to 2 ("echo"); others found this fragile. Which blocks continue in 2012-2023, in each size half, decides every other lookback choice in this catalogue.
- **Origin:** Novy-Marx (2012), "Is momentum really momentum?" and Goyal & Wahal (2015), "Is momentum an echo?" (both from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** score = `T_e(252, 126)`: the residual return over sessions u − 251 … u − 126 (months 12 to 7), in t-stat form. Then `z()`.
- **Variants:** (a) `T_e(252, 126)` [main]; (b) `T_e(126, 21)` (months 6 to 2); (c) `T_e(63, 21)` (months 3 to 2); (d) `T_e(504, 252)` (year 2); (e) (a) minus (b). Expect (a) at least as strong as (b) in the top half, and (b) stronger in the bottom half where news travels more slowly and reversal ends sooner.
- **Predictions:** (a) and (b) positive; (c) near zero or negative in the top half (reversal there reaches into month 2 and 3); (d) near zero. Doubt the echo if (a) and (b) are indistinguishable in both halves; then use the full window.
- **Closest known factor / old idea:** momentum, old `mom_12_1` (0.52). New: the term structure, on residual returns.
- **Priority:** B. Mostly a map for other ideas, but each block is a tradable score.

#### PM6 · `id_mom_term` — intraday-return momentum, industry-relative
- **Thesis:** Institutions trade during the day and their information is in open-to-close returns; overnight returns carry more noise from retail orders at the open. The intraday part of the past year's return should therefore continue.
- **Origin:** adapted from Lou, Polk & Skouras (2019), "A tug of war: overnight versus intraday expected returns" (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `r_id`, `sic2`; bars up to u.
- **Construction:** x = `lr_id` − `ind(lr_id)`. Score = `T_x(252, 21)`, then `z()`.
- **Variants:** (a) `T_x(252, 21)` [main]; (b) `T_x(126, 21)`; (c) `T_x(252, 126)`; (d) the raw sum of `lr_id` over the same sessions, as the old idea, to re-benchmark on the top 2,000; (e) x built from beta-adjusted intraday returns (`lr_id` − beta · market intraday return, then minus industry mean). Expect (a).
- **Predictions:** positive, and stronger than total-return momentum PM1 in the top half, where institutions dominate daytime volume. Keep the 21-session skip: the old `rev_id_21d` (0.99) shows that the last month of intraday return reverses. Doubt it if the industry-relative version is clearly worse than raw (the effect would then be an industry effect).
- **Closest known factor / old idea:** old `mom_id_12m` (0.78), a raw 12-1 sum. New: industry-relative, volatility-scaled, term structure, larger universe.
- **Priority:** A. The old version was the best 12-month price idea; this is its cleaned-up form.

#### PM7 · `tug_resid_z` — intraday strength against overnight strength, each on its own scale
- **Thesis:** A stock whose gains came overnight was bid up by attention-driven buyers at the open; a stock whose gains came intraday was accumulated by institutions. The first is overpriced and fades, the second is underpriced and continues.
- **Origin:** adapted from Lou, Polk & Skouras (2019) (from memory) and from the old `tug_12m` result.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `r_on`, `r_id`, `sic2`; bars up to u.
- **Construction:** xo = `lr_on` − `ind(lr_on)`; xi = `lr_id` − `ind(lr_id)`. Zo = `T_xo(252, 21)`, Zi = `T_xi(252, 21)`. Score = `rk(Zi)` − `rk(Zo)`.
- **Variants:** (a) 12-1 [main]; (b) `T(126, 21)` for both legs; (c) `T(63, 0)` for both legs; (d) the overnight leg alone, −`rk(Zo)`; (e) `rk(Zi)` − 0.5 · `rk(Zo)`. Expect (a) or (b).
- **Predictions:** positive. The overnight leg should be stronger in the bottom half and in low-priced, retail-heavy names; the intraday leg in the top half. Doubt it if everything comes from Zi (then PM6 is enough), or if the overnight leg has the wrong sign in 2020-2021, when retail overnight buying was heaviest and may have persisted for months.
- **Closest known factor / old idea:** old `tug_12m` (overnight minus intraday, −1.03, so the opposite sign was the strongest long-horizon price result) and `mom_on_12m` (−0.09). New: each leg is industry-relative and scaled by its own volatility, so the more volatile intraday leg doesn't dominate, and the legs are reported separately.
- **Priority:** A. Strong old evidence with the sign known; the rebuild tests whether it is one effect or two.

#### PM8 · `tug_pattern_slow` — the daily overnight-up, intraday-down pattern as a slow trait
- **Thesis:** In some stocks overnight gains are repeatedly sold during the day (and the reverse). The old 21-day version of this pattern predicted returns well. If it reflects a stable mix of holders, the pattern from two to six months ago should predict too; if it is a passing state, it should not.
- **Origin:** new variant of the old `tug_21d`.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `r_on`, `r_id`; bars up to u.
- **Construction:** d[s] = 1 if `r_on[s]` > 0 and `r_id[s]` < 0; −1 if `r_on[s]` < 0 and `r_id[s]` > 0; 0 otherwise (NaN if either is missing). Score = mean of d over sessions u − 125 … u − 21, then `z()`. Sign as the old idea: high share of overnight-up, intraday-down days = expected to outperform.
- **Variants:** windows (126, 21) [main], (252, 21), (63, 21); weight each day by |`r_on`| + |`r_id`|. Expect (63, 21) strongest if the effect decays.
- **Predictions:** positive but weaker than the 21-day version, decaying with the skip. The 12-month return-based result (PM7) points the other way (overnight strength is bad); if this pattern's sign flips between the 21-day and the 6-month window, that reconciles the two. Doubt it as a slow idea if the skipped versions are all near zero; then the effect is a one-month state and belongs to the short-horizon agent.
- **Closest known factor / old idea:** old `tug_21d` (1.19). New: the lookback excludes the last month, which tests persistence.
- **Priority:** C. A lookback test of an old idea, cheap to run.

#### PM9 · `late_day_accum` — persistent strength into the close over months
- **Thesis:** Large institutional and passive orders execute near the close. A stock that closes above its VWAP day after day for months is being accumulated by buyers whose programmes last quarters, so the buying, and the drift, continues. This is the slow counterpart of the one-day close-versus-VWAP reversal.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `close`, `vwap` (same session only), `sic2`; bars up to u. For names whose VWAP still falls back to the daily bar, the value is the bar's own VWAP; flag them.
- **Construction:** c[s] = ln(`close[s]`/`vwap[s]`); x = c − `ind(c)`. Score = mean of x over sessions u − 67 … u − 5 divided by `sd_x(252, 0)`, then `z()`. The last 5 sessions are skipped to stay clear of the short-horizon reversal.
- **Variants:** window 21, 63 [main] or 126 sessions; skip 5 or 10; dollar-volume-weighted mean; the morning leg ln(`vwap`/`open`) as a contrast. Expect 63.
- **Predictions:** positive, stronger in the top half where closing-auction and passive volume are larger. The morning leg should be weaker or zero. Doubt it if the sign is negative at every window; then it is only a slow form of the close-to-VWAP reversal and belongs to PX-S.
- **Closest known factor / old idea:** old `rev_close_vwap` (1.28, one day, opposite sign) and `clv_5d` (1.53). New: multi-month horizon, opposite sign, skip.
- **Priority:** B. Uses a cut of the data (VWAP against close) that worked at short horizon.

#### PM10 · `jump_mom` — drift after large firm-specific jumps
- **Thesis:** A large one-day residual move marks an information shock. Investors with limited attention under-react to it, so the direction of recent jumps continues for one to three months.
- **Origin:** adapted from Jiang & Zhu (2017), "Information shocks and short-term market underreaction" (checked). They use a formal jump test; this uses a volatility threshold.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `r_on`, `sic2`; bars up to u.
- **Construction:** s0[s] = standard deviation of `e` over sessions s − 63 … s − 1. Jump flag J[s] = 1 if |`e[s]`| > 3 · s0[s]. Jump return jr[s] = `e[s]` · J[s]. Score = (sum of jr over sessions u − 62 … u − 2) / (`sig_e` · √3). A stock with no jump scores 0. Then `z()`. The last two sessions are skipped to avoid the day-after reversal.
- **Variants:** window 21, 63 [main], 126; overnight jumps only (use the residual of `lr_on` with its own 63-session threshold; the paper found overnight jumps strongest); threshold 2.5, 3 or 4; drop jumps on days when the stock's industry mean also moved by more than 2 of its standard deviations. Expect 63 sessions, overnight jumps.
- **Predictions:** positive. Stronger in the bottom half and for jumps on quiet market days. Doubt it if the sign is negative in the bottom half (overreaction to jumps in illiquid names), or if a later cross-source check shows it is entirely earnings days, in which case it duplicates post-earnings drift.
- **Closest known factor / old idea:** post-earnings drift; old `dx_unfilled_gap_drift` (0.14) and `dx_hi52_cross_event` (0.66). New: all large residual moves, measured against the stock's own volatility, with a 3-month window.
- **Priority:** A. A documented one-to-three-month effect missing from the old library, and it fits daily point-in-time data well.

#### PM11 · `mom_ex_jump` — momentum with the biggest days removed
- **Thesis:** Over a year, news that arrived in a few dramatic days has been noticed and priced; news that arrived as many small moves has not ("frog in the pan"). Momentum built only from the ordinary days should continue more reliably than momentum from the jump days.
- **Origin:** adapted from Da, Gurun & Warachka (2014), "Frog in the pan" (from memory); the trimming construction is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** over sessions u − 251 … u − 21, sort the finite values of `e` by absolute size and drop the 10 largest. cont = sum of the remaining values. Score = cont / (`sig_e` · √221), then `z()`.
- **Variants:** drop 5, 10 [main] or 20 days; the median version, 231 × median of `e` over the window; the jump part alone (sum of the dropped days) as a contrast; `rk(cont)` − `rk(jump part)`. Expect 10.
- **Predictions:** positive; the jump part should be weaker or zero at 12 months, although recent jumps continue (PM10): the two together say jumps are absorbed within about a quarter. Doubt it if the jump part predicts as well as the continuous part.
- **Closest known factor / old idea:** old `frog` (0.60), which adjusted momentum by the balance of up and down days. New: removes days by size, on residual returns.
- **Priority:** B.

#### PM12 · `pseudo_ea_mom` — the reaction on each quarter's highest-volume day
- **Thesis:** A quarter's highest-volume day is usually the earnings announcement. The three-day residual return around it summarises the news, and prices keep drifting in that direction. A price-only version works for every name, including those with poor earnings-calendar coverage, and also catches other major news days.
- **Origin:** adapted from Chan, Jegadeesh & Lakonishok (1996), "Momentum strategies", who use the announcement-window return as an earnings-surprise measure (from memory). Finding the day from volume is new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `dv`, `ret`, `sic2`; bars up to u.
- **Construction:** abnormal volume av[s] = `dv[s]` / median of `dv` over s − 63 … s − 1. Within sessions u − 64 … u − 2, let d* be the session with the highest av; require av[d*] ≥ 3, otherwise no event and score 0. Event return = `e[d*−1]` + `e[d*]` + `e[d*+1]` (d* + 1 ≤ u − 1, so it is known). Score = event return / (√3 × the standard deviation of `e` over d* − 64 … d* − 2), then `z()`.
- **Variants:** the most recent event only [main], or the sum over the last four 63-session blocks with weights 1, 0.75, 0.5, 0.25; threshold 2, 3 or 5; the overnight gap of d* only; hold 21, 42 or 63 sessions after d*. Expect the most recent event.
- **Predictions:** positive; stronger in the bottom half and when the event return and the volume are both large. Doubt it if only real earnings days work (cross-source check) and other volume spikes reverse; then restrict it to the earnings calendar.
- **Closest known factor / old idea:** post-earnings drift; old `dx_info_day_momentum` (0.39: all high-volume days of a year against the other days) and `dx_ea_resid_reaction` (0.95, with earnings data). New: one dated event per quarter, with its 3-day window.
- **Priority:** B.

#### PM13 · `down_day_alpha` — resilience on the market's bad days
- **Thesis:** A stock that holds up, beyond what its beta implies, on the market's worst days is being bought by patient or informed investors when others sell. That demand is persistent.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** over sessions u − 251 … u − 21, D = the sessions whose `mkt` is in the lowest quarter of that window. Score = mean of `e` over D divided by (`sig_e` / √|D|), then `z()`.
- **Variants:** lowest quarter [main] or lowest tenth of market days; mean of `e` on down days minus mean on the top-quarter days; the same on monthly blocks (months when the market fell); window 504. Expect the lowest quarter.
- **Predictions:** positive, mainly in the top half. Because `e` already removes linear beta, the score measures non-linear behaviour; it may simply be low downside beta under another name, which would earn a lower, not higher, return. Doubt it if the sign is negative or if it disappears after controlling for downside beta (the risk agent's variable).
- **Closest known factor / old idea:** old `dx_downside_tail_beta` (0.62), a beta. New: the average residual on down days, read as a trend in demand.
- **Priority:** C. The sign is uncertain and it overlaps the risk agent's area.

#### PM14 · `vol_time_mom` — momentum counted in volatility time
- **Thesis:** A return earned on a calm day is more informative than the same return earned in a panic, when prices are moved by indiscriminate flows that later reverse. Dividing each day's return by the volatility prevailing that day down-weights panic episodes inside the formation window, stock by stock, without any market timing.
- **Origin:** new; it applies the idea of Barroso & Santa-Clara (2015), "Momentum has its moments" (from memory), at the level of the formation return instead of the portfolio.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** vm[s] = exponentially weighted standard deviation of `mkt` with a 21-session half-life, using sessions up to s − 1. v[s] = `e[s]` / vm[s]. Score = `T_v(252, 21)`, then `z()`.
- **Variants:** scale by market volatility [main]; by the stock's own lagged volatility (standard deviation of `e` over s − 63 … s − 1); by the cross-sectional dispersion of returns that day; half-life 10 or 42. Expect market volatility: it removes panics common to all stocks.
- **Predictions:** positive, and better than PM1 when the formation window contains August 2015, the fourth quarter of 2018 or March 2020; about equal in calm years. Doubt it if there is no improvement in 2020-2021.
- **Closest known factor / old idea:** risk-managed momentum; old `mom_12_1` scales the whole window by one volatility number. New: each day is scaled by that day's volatility.
- **Priority:** B.

#### PM15 · `clock_mom` — a lookback that runs on each stock's own clock
- **Thesis:** Under-reaction plays out in business time. A volatile, heavily traded stock goes through its cycle of drift and correction faster than a quiet one, so one fixed 12-month window is too long for the first and too short for the second.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months (adaptive)
- **Inputs:** `ret`, `dv`, point-in-time market cap, `sic2`; bars up to u.
- **Construction (variance clock):** B = the cross-sectional median, on day u, of the sum of `e`² over sessions u − 251 … u − 21. For each stock, L = the smallest number of sessions, counted back from u − 21, whose sum of `e`² reaches B, limited to 63 ≤ L ≤ 504. Score = (sum of `e` over those L sessions) / √B, then `z()`.
- **Variants:** variance clock [main]; volume clock: L = sessions, counted back from u − 21, until cumulative `to` reaches 1.0 (shares worth the whole company have traded), limited to 42 ≤ L ≤ 504, score = sum of `e` over them divided by `sig_e` · √L (fallback without market cap: until cumulative `dv` reaches 0.75 × the stock's own total `dv` of the last 504 sessions); budgets 0.5 B and 2 B. Expect the variance clock.
- **Predictions:** positive; the gain over PM1 should sit in the top and bottom thirds by volatility or turnover and be nil in the middle. Doubt it if it matches PM1 in every volatility third.
- **Closest known factor / old idea:** momentum, residual momentum. New: the window length differs by stock.
- **Priority:** B.

#### PM16 · `rank_mom` — average monthly rank
- **Thesis:** A stock that beats its industry a little in most months has shown persistent relative strength that no single event explains, and this is the under-reacted part. Averaging monthly ranks gives each month one vote, so one extreme month doesn't decide the score.
- **Origin:** new (close in spirit to return-consistency studies).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** for blocks j = 2 … 12, compute `m_j(rel)` for every stock that was a member at the end of block j, and rank it across those stocks: q_j = `rk(m_j(rel))`. Score = mean of q_j over the blocks available (at least 8), then `z()`.
- **Variants:** ranks [main]; cross-sectional z-scores of `m_j(rel)` in place of ranks; weekly blocks (weeks 5 … 52); blocks 2 … 6; residual `e` in place of `rel`. Expect ranks over 11 months.
- **Predictions:** positive; steadier than PM1 through 2020, when a few months of extreme dispersion dominate return sums. Doubt it if it is weaker than PM1 in both halves.
- **Closest known factor / old idea:** momentum, old `frog` (0.60). New: equal weight per month through ranks.
- **Priority:** B.

#### PM17 · `month_consistency` — how many months went the same way
- **Thesis:** Consistent winners (up in most months) earn more than winners with the same total return made in one or two months, because steady performance attracts gradual, not sudden, attention. A long unbroken streak is the extreme case.
- **Origin:** Grinblatt & Moskowitz (2004), "Predicting stock price movements from past returns: the role of consistency and tax-loss selling" (checked; details of their consistency measure from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** n_pos = number of blocks j = 2 … 12 with `m_j(rel)` > 0, n = number of blocks with data (at least 9). Score = (2 · n_pos − n) / n, then `z()`.
- **Variants:** pure sign count [main]; interaction `rk(R_rel(252, 21))` × (0.5 + |score|) when the two have the same sign, × 0.5 otherwise; streak: the number of consecutive blocks, counting back from block 2, with the same sign of `m_j(rel)`, signed and capped at 6; weekly signs over weeks 5 … 52. Expect the interaction.
- **Predictions:** positive; consistent winners beat inconsistent winners of equal return; streaks of four or more continue. Doubt it if it adds nothing to PM11 and the old `frog`, which count daily signs.
- **Closest known factor / old idea:** old `frog` (0.60, daily signs). New: monthly industry-relative signs and streaks.
- **Priority:** B.

## B. The shape, quality and age of a trend

#### PM18 · `trend_tstat` — how straight the line is
- **Thesis:** A residual price path that rises like a straight line is a trend made of many small pieces of good news. No single day draws attention, so the market under-reacts, and the steadiness also points to steady fundamental improvement. The t-statistic of the path's slope penalises both volatility and wobble.
- **Origin:** new as a cross-sectional signal; the slope-times-fit recipe is practitioner lore (Clenow, *Stocks on the Move*, from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** y[s] = cumulative sum of `e` over sessions u − 251 … u − 21 (231 points; a missing `e` counts as 0, and the stock needs at least 185 finite values). Regress y on a constant and the session index by OLS. Score = slope / its OLS standard error, then `z()`. (Serial correlation means this is a statistic, not a true t-test.)
- **Variants:** window (252, 21) [main], (126, 21), (504, 21); slope × R²; the raw path `logp` in place of the residual path; the share of the window's sessions on which y is above its own trailing 100-session mean. Expect (252, 21) on the residual path.
- **Predictions:** positive; stronger than PM1 in the top half, where smooth trends are institutional accumulation. Doubt it if, after volatility neutralisation, it adds nothing to PM1, or if it is only a low-volatility tilt.
- **Closest known factor / old idea:** vol-scaled momentum (`mom_12_1`, 0.52), `frog` (0.60). New: uses the whole path, not its two end points.
- **Priority:** B.

#### PM19 · `mom_drawdown_adj` — momentum per unit of worst setback
- **Thesis:** In a winner that never fell far, holders were never shaken out and no group is waiting to sell at break-even; each dip was bought. In a loser that never rallied, supply was persistent. Both describe one-sided demand that tends to continue.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** y = cumulative sum of `e` over sessions u − 251 … u − 21. MDD = the largest fall of y from an earlier peak within the window; MRU = the largest rise of y from an earlier trough. c = the cross-sectional median of MDD that day. If `R_e(252, 21)` ≥ 0: score = `R_e(252, 21)` / (MDD + c); otherwise score = `R_e(252, 21)` / (MRU + c). Then `z()`.
- **Variants:** maximum drawdown [main]; root-mean-square drawdown (Ulcer index) in its place; window (126, 21); raw path. Expect the main form.
- **Predictions:** positive. Doubt it if its correlation with PM18 is above 0.9; then keep only one.
- **Closest known factor / old idea:** vol-scaled momentum, old `frog`. New: the penalty is the worst setback, which is what holders remember, not daily volatility.
- **Priority:** B.

#### PM20 · `gamma_accel` — is the trend speeding up or slowing down
- **Thesis:** An accelerating trend shows that under-reaction is still being corrected and that new buyers keep arriving; a decelerating one is running out. Ardila, Forrò & Sornette report that the change in momentum predicts better than momentum itself.
- **Origin:** Ardila, Forrò & Sornette (2015/2021), "The acceleration effect and Gamma factor in asset pricing" (checked); the state variant is adapted from Goulding, Harvey & Mazzoleni (2023), "Momentum turning points" (checked), who apply it to the market, not to single stocks.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** recent = `R_e(147, 21)` (126 sessions); prior = `R_e(273, 147)` (the 126 sessions before). Score = (recent − prior) / (`sig_e` · √252), then `z()`.
- **Variants:** (a) 6 months against 6 months [main]; (b) 3 against 3: `R_e(84, 21)` − `R_e(147, 84)`; (c) states: slow = sign of `R_e(252, 21)`, fast = sign of `R_e(84, 21)`; score +1 if both positive, +0.25 if slow positive and fast negative, −0.25 if slow negative and fast positive, −1 if both negative; (d) `rk(R_e(252, 21))` × (0.5 + `pct`(acceleration × sign of `R_e(252, 21)`)). Expect (a) or (d).
- **Predictions:** positive in the bottom half, where attention builds slowly. This contradicts the echo result in PM5 (acceleration is long months 6-2 and short months 12-7), so in the top half the sign may be zero or negative. Doubt the acceleration story if the sign is negative in both halves; then deceleration is harmless and old returns matter more.
- **Closest known factor / old idea:** momentum; old `dx_ma_distance` (0.37). New: the difference between two halves of the formation period, and the four-state version.
- **Priority:** B. Two published claims point in opposite directions here, so the test is informative either way.

#### PM21 · `quad_curvature` — convex winners and concave losers
- **Thesis:** Investors notice a price chart that bends upward ever more steeply, and a chart that falls ever faster. These salient shapes attract trend-chasing, so convex winners and concave losers show the strongest continuation over the next months.
- **Origin:** adapted from Chen & Yu (2013), "Investor attention, visual price pattern, and momentum investing" (checked, conference version; the fit below is my own specification).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** y = cumulative sum of `e` over sessions u − 251 … u − 21. Let τ run linearly from −1 to +1 across the window. Fit y = α + β τ + γ τ² by OLS. M = `rk(R_e(252, 21))`. Score = M × (0.5 + `pct`(γ × sign(M))): winners with upward curvature and losers with downward curvature get up to 1.5 times the weight, the opposite shapes down to 0.5.
- **Variants:** interaction [main]; γ alone, in units of its standard error; window (126, 21); raw path `logp`. Expect the interaction.
- **Predictions:** positive, and better than momentum alone at 1-3 months but not at 6-12 months, where convex winners should start to give back (see PM22). Doubt it if the opposite shapes (concave winners) do as well.
- **Closest known factor / old idea:** momentum; PM20 measures the same thing with two end points. New: curvature fitted on the whole path.
- **Priority:** B.

#### PM22 · `blowoff_top` — a steep run-up on exploding volume and volatility
- **Thesis:** A price that rises faster and faster while volume and volatility multiply is driven by feedback buying, not news. Such episodes end in sharp reversals over the following months.
- **Origin:** adapted from Greenwood, Shleifer & You (2019), "Bubbles for Fama" (from memory: after sharp industry run-ups, crash probability rises and volatility, turnover and acceleration help identify the crashes), and from Sornette's work on super-exponential growth.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `ret`, `dv`; bars up to u.
- **Construction:** only for stocks with `R(252, 0)` in the top 10% of the universe: B = `pct`(`R(63, 0)` / `R(252, 0)`) × `pct`(`sd_lr(21, 0)` / `sd_lr(252, 21)`) × `pct`(mean `dv` over the last 21 sessions / mean `dv` over u − 251 … u − 21), with each `pct` taken within that top 10%. Score = −B for those stocks and 0 for all others.
- **Variants:** top 5%, 10% [main] or 20%; two of the three conditions; add the curvature γ from PM21; residual returns. Expect the top 5%: bubbles are rare.
- **Predictions:** flagged stocks underperform over 3-12 months; concentrated in the bottom half and in 2021-2022. Doubt it if flagged stocks keep rising on average (Greenwood et al. found average returns after run-ups were not negative; only the crash risk rose), which is a real possibility.
- **Closest known factor / old idea:** old `max5` (0.67) and the low-risk family. New: a joint pattern of run-up, acceleration, volume and volatility.
- **Priority:** C. Few events and an uncertain average effect, but it is the natural short-side complement to momentum.

#### PM23 · `trend_age` — young trends continue, old ones tire
- **Thesis:** Under-reaction is strongest early in a trend. As a trend ages it becomes consensus, attracts late buyers and is crowded, so its remaining drift shrinks and eventually reverses.
- **Origin:** adapted from Chen, Kadan & Kose, "Fresh momentum" (working paper, from memory); the age measure is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** for each session s, g[s] = sign of the sum of `e` over s − 125 … s (trailing 6-month residual return). Direction d = g[u − 21]. Age A = number of consecutive sessions, counting back from u − 21, on which g equalled d (capped at 756). Weight w(A) = 1 for A ≤ 189; falling linearly from 1 to 0 between 189 and 504; −0.25 above 504. Score = d × w(A) × |`T_e(126, 21)`|, then `z()`.
- **Variants:** the weight above [main]; w = 1 / (1 + A / 252); age measured as the number of consecutive month-end formation dates on which the stock was in the same extreme fifth of `R(252, 21)`; age since the last 252-session low (for uptrends) or high (for downtrends). Expect the main form.
- **Predictions:** trends 3-9 months old continue; trends older than 18-24 months are flat or reverse. Doubt it if old trends continue as well as young ones (the view of PM75, that steady compounders keep going).
- **Closest known factor / old idea:** momentum and long-term reversal. New: explicit trend age.
- **Priority:** B.

#### PM24 · `changepoint_trend` — the drift since the last break
- **Thesis:** A firm's drift changes at discrete events: new guidance, a product, a management change. Returns before the break say nothing about the new regime; returns since the break measure it. A fixed window mixes the two.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** take `e` over the n = 500 sessions u − 504 … u − 5 (missing = 0; at least 400 finite). C_k = cumulative sum of (`e` − its window mean) / its window standard deviation, k = 1 … n. Break k* = the k that maximises |C_k| subject to 21 ≤ n − k ≤ 252. Strength = |C_k*| / √n. If strength > 1.36: score = (mean of `e` over the sessions after k*) × √(n − k*) / `sig_e`. Otherwise: score = 0.5 × `T_e(252, 21)`. Then `z()`.
- **Variants:** window 500 [main] or 250; threshold 1.22 or 1.63; no fallback (score 0 without a break); break detection on the mean and on the variance together. Expect the main form.
- **Predictions:** positive; the gain over PM1 is largest when the break is 2-6 months old. Doubt it if the result is driven by breaks less than 2 months old with a negative sign (then it is the one-month reversal).
- **Closest known factor / old idea:** momentum; PM10 (jumps). New: the formation window starts at a detected break.
- **Priority:** C. Sensible but noisy to estimate.

#### PM25 · `pullback_in_trend` — a dip inside an uptrend, a bounce inside a downtrend
- **Thesis:** A short fall inside an established firm-specific uptrend is profit-taking met by informed buyers; a short rally inside a downtrend is short covering. One-month reversal is more reliable when it trades with the trend, because the short move is then less likely to be news.
- **Origin:** new as an interaction (each part is a known factor).
- **Type · horizon:** reversal · 1 month
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** slow = `rk(T_e(252, 21))`; fast = `rk(T_e(21, 0))`. If slow and −fast have the same sign: score = slow − fast. Otherwise score = 0.
- **Variants:** agreement only [main]; the plain sum slow − fast as the benchmark; fast window 5 or 10 sessions; slow = `rk(T_e(126, 21))`. Expect the main form with a 21-session fast window.
- **Predictions:** positive, with a higher Sharpe ratio than the plain sum per unit of turnover. Doubt the interaction if the cells where the two disagree (a winner that just surged) earn as much as the sum implies.
- **Closest known factor / old idea:** short-term reversal and momentum; old `rev_ind_hedged_21d` (0.70), `rev_21d` (0.94). New: trades the reversal only in the direction of the residual trend. Borders on PX-S.
- **Priority:** B.

#### PM26 · `mom_concave` — moderate winners, not extreme ones
- **Thesis:** The most extreme past winners and losers are lottery, bubble or distress names where overreaction and rebounds dominate; steady under-reaction lives in the moderate winners and losers. A wide gap between winners and losers also precedes poor momentum returns.
- **Origin:** new construction; motivated by Huang (2022), "The momentum gap and return predictability" (checked) and Yang & Zhang (2019), "Extreme absolute strength of stocks and performance of momentum strategies" (title checked, content from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** r = `rk(R_e(252, 21))` in [−0.5, 0.5] (the unscaled residual return, so that extremes are true extremes). Score = r × (1 − κ (2r)²) with κ = 0.75: the weight peaks near the 17th and 83rd percentiles and falls to a quarter of the linear weight at the ends.
- **Variants:** κ = 0.5, 0.75 [main], 1.0; shrink only the winner side; shrink only the loser side; losers only (min(r, 0)); winners only (max(r, 0)). Expect κ = 0.75.
- **Predictions:** beats linear momentum in the bottom half and in 2020-2021; no difference in the top half. Doubt it if the extreme 5% on each side carry most of momentum's return.
- **Closest known factor / old idea:** momentum, old `mom_12_1`. New: a hump-shaped response, and a test of which tail holds the alpha.
- **Priority:** B.

#### PM27 · `ma_slope` — the direction of the long moving average
- **Thesis:** The slope of a 200-day average is a slow trend measure that ignores the noise of the last weeks. Trend-followers act on changes in it with a delay, so its direction continues.
- **Origin:** new variant of moving-average signals (Avramov, Kaplanski & Subrahmanyam 2021, from memory, use the distance between averages).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `logp`; bars up to u.
- **Construction:** MA[s] = mean of `logp` over s − 199 … s (at least 160 values). Score = (MA[u] − MA[u − 63]) / (`sig` · √63), then `z()`.
- **Variants:** 200-session average over a 63-session change [main]; 100 over 21; the average of the cumulative residual path in place of `logp`; agreement: sign(`logp[u]` − MA[u]) + sign(slope). Expect the residual-path version.
- **Predictions:** positive, low turnover. Doubt it if it is indistinguishable from `R(252, 21)`, which it nearly equals by construction (the slope of a 200-day mean over 63 days is a weighted 12-month return).
- **Closest known factor / old idea:** old `dx_ma_distance` (0.37, median 0.16). New: slope instead of level gap.
- **Priority:** C.

#### PM28 · `cta_ewma_multi` — a blend of trend speeds with a capped response
- **Thesis:** No single lookback is right for every stock and period. Averaging trend signals across several speeds diversifies that choice, and a response that flattens for extreme readings avoids exhausted trends.
- **Origin:** adapted from Baz, Granger, Harvey, Le Roux & Rattray (2015), "Dissecting investment strategies in the cross section and time series" (from memory), who use it on futures.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** y = cumulative sum of `e` from the stock's first bar. For each pair (S, L) in {(32, 96), (64, 192), (128, 384)}: x = EWMA of y with span S minus EWMA of y with span L; n1 = x / (standard deviation of `e` over the last 63 sessions); n2 = n1 / (standard deviation of n1 over the last 252 sessions); resp = n2 × exp(−n2² / 4) / 0.89. Score = mean of resp over the three pairs, then `z()`.
- **Variants:** slow speeds [main]; fast speeds {(8, 24), (16, 48), (32, 96)}; without the response function (use n2); raw `logp`; a simple count of positive signs among `R_e(21, 5)`, `R_e(63, 5)`, `R_e(126, 5)`, `R_e(252, 5)`. Expect the slow set.
- **Predictions:** slow set positive; fast set zero or negative, since in single stocks it collides with one-month reversal. Doubt it if the slow set is negative.
- **Closest known factor / old idea:** momentum, old `dx_ma_distance`. New: several speeds, residual path, capped response.
- **Priority:** B.

#### PM29 · `trend_factor_fm` — a learned blend of short, medium and long trends
- **Thesis:** Short, medium and long price trends each carry information, and the best blend changes over time. Learn the blend from past cross-sections only and apply it forward.
- **Origin:** Han, Zhou & Zhu (2016), "A trend factor: any economic gains from using information over investment horizons?" (checked; regression details from memory).
- **Type · horizon:** drift · 1 month
- **Inputs:** `logp`, `ret`, `sic2`, `member`; bars up to u.
- **Construction:** signals A_L = ln(mean over the last L sessions of exp(`logp[s]` − `logp[u]`)), for L in {3, 5, 10, 20, 50, 100, 200, 400, 600, 800, 1000}, each turned into `z()` across the universe. At each month-end formation date f whose following 21-session return is complete by u: regress that 21-session `rel` return across members on the 11 signals as of f. Coefficients used at u = the mean of the last 12 such coefficient vectors. Score = Σ_L coefficient_L × A_L at u.
- **Variants:** average of the last 12 months [main], 36 months, or all months so far; ridge penalty; month-block returns `m_1` … `m_36` as the regressors instead of moving averages; separate fits for the two size halves. Expect the expanding average: 12 monthly regressions are noisy.
- **Predictions:** positive; most of the weight will fall on the short signals (reversal), so also report the part orthogonal to `rev_21d`. Doubt it if the coefficients change sign from year to year.
- **Closest known factor / old idea:** short-term reversal, momentum, long-term reversal combined; old `dx_ma_distance`. New: walk-forward weights over eleven horizons.
- **Priority:** B. Overlaps the later machine-learning stage, but as one alpha it is a useful benchmark.

#### PM30 · `path_shape_knn` — what happened after similar-looking paths
- **Thesis:** Price and volume paths contain patterns beyond return sums: bases, V-shaped bottoms, climaxes. Jiang, Kelly & Xiu showed that chart images predict returns. A nearest-neighbour search over past paths is a transparent way to use shape.
- **Origin:** adapted from Jiang, Kelly & Xiu (2023), "(Re-)Imag(in)ing price trends" (from memory); they use a convolutional network on chart images.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `dv`, `sic2`; bars up to u.
- **Construction:** features of a stock-day: (i) the cumulative residual path over the last 126 sessions, sampled every 6 sessions (21 points), starting at 0 and divided by `sig_e` · √126; (ii) the log of `dv` over its own 252-session mean, averaged in the same 21 bins. Library at u: all member stock-days sampled every 21 sessions from 2005 up to u − 84, each with its outcome, the `z()` of the next 63-session sum of `e`, which is fully known by u. Reduce the features to 10 principal components fitted on the library. Score = mean outcome of the 200 nearest library points (Euclidean distance). Refit the library and components every 21 sessions.
- **Variants:** 100, 200 [main] or 500 neighbours; path only; 252-session path; outcome horizon 21 sessions. Expect path plus volume.
- **Predictions:** positive but small; it should add most where shape matters and return sums do not. Doubt it if nothing is left after regressing the score on PM1, PM20 and one-month reversal.
- **Closest known factor / old idea:** momentum and reversal. New: shape, learned without labels.
- **Priority:** C. Closer to the machine-learning stage than to a single thesis.

#### PM31 · `ac_gated_mom` — follow the trend only in stocks that trend
- **Thesis:** Whether a stock's moves persist or revert is a slow property of its information flow and its holders. Past persistence at the monthly scale tells which sign to apply to the recent return.
- **Origin:** new at this horizon; the old library did it at 1-5 days.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** over the last 756 sessions, VR = variance of overlapping 63-session sums of `e` divided by (3 × variance of overlapping 21-session sums of `e`), minus 1 (at least 504 sessions). Gate g = 2 × `rk(VR)` in [−1, 1]. Score = g × `rk(T_e(63, 5))`.
- **Variants:** variance ratio 63 against 21 [main]; 126 against 21, gating `T_e(126, 21)`; first-order autocorrelation of non-overlapping 21-session sums, shrunk halfway to the cross-sectional mean; the gate computed per industry. Expect the industry-level gate: single-stock estimates are very noisy.
- **Predictions:** positive if persistence is a stable trait. Doubt it strongly if the gate itself does not persist (its rank correlation from one 3-year window to the next non-overlapping one is near zero); check that before the return test.
- **Closest known factor / old idea:** old `dx_ac_gated_rev` (1.47 best, 1.00 median; daily horizon). New: monthly horizon.
- **Priority:** C.

#### PM32 · `mom_window_rolloff` — the predictable change in everyone's momentum signal
- **Thesis:** Systematic momentum investors rebalance monthly on a 12-1 signal. Part of next month's change in that signal is known today: the oldest month drops out of the window and the current skip month enters. Stocks whose signal is about to rise will be bought.
- **Origin:** new.
- **Type · horizon:** event-driven (anticipated flow) · 1 month
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** Δ = `m_1(rel)` − `m_12(rel)`: the month about to enter the 12-1 window minus the month about to leave it. Score = `rk(Δ)`.
- **Variants:** Δ [main]; the two legs separately, `rk(m_1)` and −`rk(m_12)`; only stocks whose 12-1 rank is within 10 percentiles of the 20% or 80% cut-offs (where a change moves them in or out of a typical momentum portfolio); the 6-1 window (`m_1` − `m_6`). Expect the boundary version.
- **Predictions:** weak prior. The entering leg fights one-month reversal (old `rev_21d`, 0.94) and the leaving leg fights annual seasonality (old `seasonality`, 1.30), and both are well supported. The distinctive prediction is conditional: the effect should appear in the top half and when momentum is crowded. Doubt it, and drop it, if both legs have the wrong sign everywhere.
- **Closest known factor / old idea:** short-term reversal and seasonality, with the opposite sign. New: anticipating momentum traders' own rebalancing.
- **Priority:** C. Unusual and probably wrong, but cheap, and a positive result would be new.

## C. Anchors: highs, lows and cost basis

#### PM33 · `hi52_recency` — how recently the 52-week high was set
- **Thesis:** Investors use the 52-week high as an anchor and under-react to good news near it; a recently set high is the more salient anchor. Stocks that made their high recently outperform those that made it long ago.
- **Origin:** Bhootra & Hur (2013), "The timing of 52-week high price and momentum" (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `logp`; bars up to u.
- **Construction:** as of session v = u − 5: H = the latest session in v − 251 … v at which `logp` is highest. Recency = 1 − (v − H) / 251. Score = `rk`(recency).
- **Variants:** recency alone [main]; `rk`(recency) + `rk`(nearness), where nearness = `logp[v]` − max `logp`; window 126 or 504 sessions; the high measured on `lh` (intraday highs); no skip (v = u). Expect recency plus nearness.
- **Predictions:** positive, and clearly better than the old `hi52` (0.08), because it separates stocks that peaked recently from those that peaked long ago. Stronger in the bottom half. Doubt it if the no-skip version is negative and the skipped version is zero (then recency is only last month's return).
- **Closest known factor / old idea:** old `hi52` (0.08), `dx_hi52_cross_event` (0.66). New: the timing of the high, not the distance to it.
- **Priority:** A. A published refinement of an idea that failed in its plain form, and it is not in the old library.

#### PM34 · `lo52_recency` — recent lows, and rebounds from them
- **Thesis:** A recently set 52-week low marks bad news that holders are reluctant to accept (they hold losers), so the decline continues. A stock that has since rebounded strongly on volume has passed that stage.
- **Origin:** adapted from George & Hwang (2004), "The 52-week high and momentum investing" (from memory: they found the low much weaker than the high) and Bhootra & Hur (2013) (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `logp`, `dv`; bars up to u.
- **Construction:** as of v = u − 5: Lo = the latest session in v − 251 … v at which `logp` is lowest. Recency_low = 1 − (v − Lo) / 251. Score = −`rk`(recency_low).
- **Variants:** recency of the low [main]; distance above the low in volatility units, (`logp[v]` − min `logp`) / (`sig` · √63); rebound: for stocks whose low was 21-126 sessions ago, (`logp[v]` − `logp[Lo]`) / (`sig` · √(v − Lo)), predicted positive when mean `dv` since the low exceeds the mean of the 126 sessions before it; `rk`(recency of high) − `rk`(recency of low). Expect the last one.
- **Predictions:** recent-low stocks underperform over 3-12 months, except in January (tax-loss rebound, PM65). The old `dx_hi52_cross_event` went long both new highs and new lows for 1-4 weeks and was positive, so a short bounce after a new low probably comes first: the skip matters and may need to be longer (21 sessions). Doubt it if recent lows outperform at every horizon.
- **Closest known factor / old idea:** old `hi52`, `dx_hi52_cross_event`, `dx_left_tail_mom` (0.61). New: recency of the low, and the rebound state.
- **Priority:** B.

#### PM35 · `hi52_resid` — a high in relative strength, not in price
- **Thesis:** The information is in the firm-specific part of the price, but investors anchor on the price chart. A stock at a 52-week high relative to its market and industry, while its price is not at a high (because the market fell), has not yet triggered anchored selling or attention.
- **Origin:** new (the relative-strength line is practitioner lore).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** y = cumulative sum of `e`. Near_e = (y[u] − max of y over u − 251 … u) / (`sig_e` · √21), which is ≤ 0. Score = `z`(near_e).
- **Variants:** residual path [main]; relative to the sector SPDR: `logp` of the stock minus `logp` of its sector ETF; divergence flag: y at its 252-session high within the last 10 sessions while `logp` is more than 1 × `sig` · √21 below its own 252-session high; window 126. Expect the main form.
- **Predictions:** positive and better than the price-based version PM36. Doubt it if it is the same as PM1 (correlation above 0.9).
- **Closest known factor / old idea:** old `hi52` (0.08). New: the anchor is applied to the residual path.
- **Priority:** B.

#### PM36 · `hi52_refined` — nearness to the high, measured the way investors see it
- **Thesis:** Traders anchor on the published 52-week high and are slow to push a stock through it on good news. The old raw-distance version mostly ranked stocks by volatility; measured in volatility units and within industry, the anchoring part is isolated.
- **Origin:** George & Hwang (2004) (from memory); the normalisations are new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `logp`, `high`, `low`, `close`, `sic2`; bars up to u.
- **Construction:** near_h = `logp[u]` − max of `lh` over u − 251 … u (the published high is an intraday high). Score = `z_ind`(near_h / (`sig` · √21)).
- **Variants:** main; closing highs (max of `logp`); raw near_h without volatility units (the old idea, as benchmark); position in the range: (`logp[u]` − min `ll`) / (max `lh` − min `ll`) over 252 sessions. Expect the main form.
- **Predictions:** positive in the bottom half, about zero in the top half. Doubt the anchor effect altogether if this is still near zero in both halves and both sub-periods.
- **Closest known factor / old idea:** old `hi52` (0.08). New: intraday-high anchor, volatility units, within industry.
- **Priority:** C. The plain form failed; this checks whether construction was the reason.

#### PM37 · `hi_multi_horizon` — the 52-week high against the 5-year high
- **Thesis:** A stock near its 52-week high but far below its 5-year high is a recovering fallen name: under-reaction to the recovery and long-term reversal point the same way. A stock at both highs is fully recognised.
- **Origin:** adapted from Li & Yu (2012), "Investor attention, psychological anchors, and stock return predictability" (from memory), who contrast the 52-week high and the historical high for the market index.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `logp`; bars up to u (5 years of history, so bars from 2007 for 2012).
- **Construction:** near_252 = `logp[u]` − max `logp` over 252 sessions; near_1260 = `logp[u]` − max `logp` over 1,260 sessions (at least 756 available), both divided by `sig` · √21. Score = `rk`(near_252) − 0.5 × `rk`(near_1260).
- **Variants:** main; near_1260 alone, predicted mildly negative; near_504 alone; near_63 alone (a short breakout, which collides with reversal). Expect the main form.
- **Predictions:** positive; the 5-year term adds in the bottom half. Doubt it if near_1260 has no sign once near_252 is included.
- **Closest known factor / old idea:** old `hi52`; long-term reversal. New: two anchors of different age.
- **Priority:** C.

#### PM38 · `high_count` — a string of new highs
- **Thesis:** Each new 52-week high is a step in which good news overcomes the anchor. Several new highs within a quarter show persistent demand; one cross is weaker evidence. The same holds for strings of new lows.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `logp`; bars up to u.
- **Construction:** nh[s] = 1 if `logp[s]` > max of `logp` over s − 252 … s − 1; nl[s] = 1 if `logp[s]` < min over the same sessions. Score = (sum of nh − sum of nl) over sessions u − 67 … u − 5, divided by 63; then `z()`.
- **Variants:** window 21, 63 [main] or 126 sessions; highs of the residual path (PM35); 126-session highs; highs only. Expect 63 on the residual path.
- **Predictions:** positive. Doubt it if it adds nothing to the 3-month return `R(63, 5)` (which may itself be negative).
- **Closest known factor / old idea:** old `dx_hi52_cross_event` (0.66 best, 0.28 median; the first cross, held 1-4 weeks, both sides long). New: counts repeated crosses and signs lows negative.
- **Priority:** B.

#### PM39 · `stale_winner` — a 12-month winner now far below its high
- **Thesis:** Two stocks with the same 12-month return differ if one is at its high and the other peaked months ago and has fallen since. The second is a winner by arithmetic only; its trend has already turned. The mirror case is a 12-month loser now close to its high.
- **Origin:** new; George & Hwang (2004) (from memory) found that nearness to the high dominates past return.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `logp`, `ret`; bars up to u.
- **Construction:** A = `rk(R(252, 21))`; B = `rk`((`logp[u − 5]` − max of `logp` over u − 256 … u − 5) / `sig`). Score = B − A where A and B have opposite signs; 0 elsewhere.
- **Variants:** main; the plain difference B − A everywhere; residual versions of both; stale defined as a top-30% winner more than 1.5 × `sig` · √63 below its high. Expect the main form.
- **Predictions:** stale winners underperform fresh winners by more than momentum alone implies; recovering losers outperform. Doubt it if it is the same as PM20 (deceleration), which it resembles.
- **Closest known factor / old idea:** momentum against the 52-week high; PM20. New: the disagreement cells only.
- **Priority:** C.

#### PM40 · `base_breakout` — a break out of a long, tight range
- **Thesis:** A long, tight trading range means disagreement has been settled and supply at that level absorbed. A break out of it is new information, and because nobody bought higher for months there is no overhead supply to stop the drift.
- **Origin:** new as a tested signal (chart lore).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `logp`, `high`, `low`, `close`, `dv`; bars up to u.
- **Construction:** tightness T[s] = (max of `lh` − min of `ll` over s − 126 … s − 1) / (√126 × standard deviation of `lr` over s − 630 … s − 127). A base holds at s if `pct`(T[s]) < 0.3 across the universe. Breakout on day b: `logp[b]` > max of `lh` over b − 126 … b − 1, `dv[b]` > 1.5 × mean `dv` over b − 63 … b − 1, and a base held at b. Breakdown: the mirror image with `ll`. Score = (breakouts − breakdowns) over sessions u − 41 … u.
- **Variants:** hold 21, 42 [main] or 63 sessions; base length 63 or 252; no volume condition; breakouts only. Expect 42.
- **Predictions:** breakouts positive, breakdowns negative. The old cross-event idea went long both sides, so breakdowns may bounce instead; if so use the breakouts-only variant. Stronger in the bottom half.
- **Closest known factor / old idea:** old `dx_hi52_cross_event` (0.66 / 0.28). New: requires a prior tight range and holds longer.
- **Priority:** C.

#### PM41 · `anchored_vwap_gain` — price against the holders' average cost
- **Thesis:** Holders with paper gains sell too early, which holds the price below fair value and leaves drift to come; holders with paper losses refuse to sell, which holds the price above fair value. The gap between price and the volume-weighted average purchase price therefore predicts returns.
- **Origin:** adapted from Grinblatt & Han (2005), "Prospect theory, mental accounting, and momentum" (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `dv`, `vwap`, `close`, `logp`; bars up to u.
- **Construction:** over sessions u − 251 … u, with `lv` the VWAP on the total-return log scale: reference price (log) = ln(Σ `dv[s]`) − ln(Σ `dv[s]` · exp(−`lv[s]`)), which is the share-weighted mean purchase price. Gain = `logp[u]` − reference. Score = `z`(gain / (`sig` · √126)).
- **Variants:** window 126, 252 [main] or 504 sessions; the part of the gain orthogonal to `R(252, 21)` (daily cross-sectional regression residual); a volume-clock window ending when cumulative `to` reaches 1.0 (PM15); an event version: +1 for 21 sessions after the gain crosses from negative to positive. Expect the 252-session window.
- **Predictions:** positive, mostly from the loss side (large paper losses underperform) and outside January. The old V-shape idea predicts the opposite in the loss tail; if large losers outperform in most years, the V-shape is right and this linear form is wrong.
- **Closest known factor / old idea:** old `dx_vshape_overhang` (0.02, median −0.19), which went long both large gains and large losses with turnover-decay weights. New: the linear gain with a simple anchored VWAP.
- **Priority:** B.

## D. Trends read together with volume and the tape

#### PM42 · `signed_volume_co` — volume that went with the price
- **Thesis:** Overconfident investors trade more when prices confirm their view, so volume in the direction of the price move measures an overreaction that keeps building for months before it corrects. A trend with participation continues; one without it does not.
- **Origin:** Byun, Lim & Yun (2016), "Continuing overreaction and stock return predictability" (checked; weights from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `dv`, point-in-time market cap, `sic2`; bars up to u.
- **Construction:** for blocks j = 2 … 13: TO_j = sum of `to` over block j; SV_j = sign(`m_j(rel)`) × TO_j; weight w_j = 14 − j (the most recent block weighs 12, the oldest 1). Score = Σ w_j SV_j / Σ w_j TO_j, a number in [−1, 1]; then `z()`. Without market cap, use `dv` in place of `to` (the ratio is unchanged when the cap is roughly constant).
- **Variants:** blocks 2-13 [main]; blocks 1-12 as in the paper; equal weights; a daily version, Σ sign(`e[s]`) `dv[s]` / Σ `dv[s]` over sessions u − 251 … u − 21 with linearly decaying weights; 6 blocks. Expect the main form.
- **Predictions:** positive; the paper reports that it subsumes momentum. Stronger in the bottom half, where individual investors matter more. Doubt it if it adds nothing to PM17 (sign consistency without volume).
- **Closest known factor / old idea:** momentum; old `frog` (0.60), `dx_info_day_momentum` (0.39). New: sign of each month weighted by its volume, with recency weights.
- **Priority:** A. Documented, cheap and absent from the old library.

#### PM43 · `volume_lifecycle` — early-stage and late-stage momentum
- **Thesis:** Past volume tells where a stock is in its momentum cycle. Low-volume winners are early: neglected, with the drift ahead. High-volume winners are late: popular and close to reversal. For losers the order is the opposite: high-volume losers still have selling ahead.
- **Origin:** Lee & Swaminathan (2000), "Price momentum and trading volume" (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `dv`, point-in-time market cap, `sic2`; bars up to u.
- **Construction:** M = `rk(R(252, 21))`. Turnover level = mean of `to` over sessions u − 251 … u − 21; take the residual of a daily cross-sectional regression of its log on log market cap and industry dummies; V = `rk` of that residual. Score = M − 2 V |M|: for winners low volume raises the score, for losers high volume lowers it.
- **Variants:** interaction [main]; additive M − V; without market cap, V = `rk`(ln(mean `dv` over u − 251 … u − 21 / mean `dv` over u − 755 … u − 252)); formation (126, 21). Expect the interaction.
- **Predictions:** positive; early-stage momentum should decay slowly (still positive at 12 months) and late-stage quickly. Doubt it if high-volume winners do best, as the "high turnover means information" result at one month (old `strev_turnover`, 0.77) might suggest at longer horizons too.
- **Closest known factor / old idea:** momentum, the turnover effect; old `strev_turnover` (one month). New: the 12-month formation and the life-cycle reading.
- **Priority:** B.

#### PM44 · `quiet_trend` — trends on falling volume and volatility
- **Thesis:** A trend that proceeds while volume and volatility fall is not attracting attention, so the under-reaction is intact. A trend that ends in a spike of volume and volatility is a climax: late buyers or forced sellers have arrived.
- **Origin:** new (a volume-and-volatility analogue of "frog in the pan").
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `dv`, `sic2`; bars up to u.
- **Construction:** M = `rk(T_e(252, 21))`. ΔV = ln(`sd_e(84, 21)` / `sd_e(336, 84)`). ΔD = ln(mean `dv` over u − 83 … u − 21 / mean `dv` over u − 335 … u − 84). Q = −(`rk`(ΔV) + `rk`(ΔD)) / 2. Score = M × (1 + 2 Q): quiet trends up to double weight, loud ones down to zero.
- **Variants:** both [main]; ΔV only; ΔD only; range compression, ln(mean of ln(`high`/`low`) over the last 21 sessions / over the last 252); loud defined on the last 21 sessions only. Expect both.
- **Predictions:** positive; loud losers bounce and loud winners stall. Doubt it if rising-volume winners continue most (attention can also speed up continuation).
- **Closest known factor / old idea:** old `frog` (0.60), `abn_volume` (0.07). New: changes in volume and volatility as a condition on the trend.
- **Priority:** B.

#### PM45 · `tradesize_trend_mom` — who is behind the trend
- **Thesis:** Large trades come mostly from institutions, whose buying is informed and persists across quarters. A trend during which the typical trade grew larger has institutional support and continues; a trend during which trades became smaller is a retail chase and fades.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `dv`, `trades`, `close`, `ret`, `sic2`; bars up to u.
- **Construction:** for a window W, s_W = ln(mean of `ats` over W). Each day, regress s_W across members on ln(mean `close` over W) and ln(mean `dv` over W); the residual is a_W (trade size beyond what price and liquidity explain; this also removes the market-wide fall in trade size). G = a over sessions u − 146 … u − 21 minus a over sessions u − 398 … u − 147. M = `rk(T_e(252, 21))`. Score = M × (1 + 2 `rk`(G)).
- **Variants:** main; sign(M) × `rk`(G) alone; 63-session windows; the level a in place of the change. Expect the main form.
- **Predictions:** positive; strongest in 2020-2021, when retail activity rose sharply. Doubt it if trade size no longer separates institutions from retail (institutions split orders into small lots, so the measure may be noise after about 2015).
- **Closest known factor / old idea:** old `trade_size` and `abn_trades` (0.11 each, 1-4 weeks, as attention signals). New: the change in trade size as a condition on 12-month momentum.
- **Priority:** B.

#### PM46 · `accum_dist` — closing in the upper part of the range, for months
- **Thesis:** A stock that closes in the upper part of its daily range on volume, day after day, has buyers absorbing the day's supply. Over months this is slow accumulation by large holders whose buying isn't finished.
- **Origin:** new at this horizon (the money-flow indicator is chart lore).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `high`, `low`, `close`, `dv`, `sic2`; bars up to u.
- **Construction:** CLV[s] = (2 `close` − `high` − `low`) / (`high` − `low`), 0 if `high` = `low`. CMF = Σ CLV × `dv` / Σ `dv` over sessions u − 67 … u − 5. Score = `z`(CMF − `ind`(CMF)).
- **Variants:** window 21, 63 [main] or 126; unweighted mean of CLV; divergence, `rk`(CMF over 126) − `rk(R(126, 5))`: accumulation without a price gain. Expect the divergence.
- **Predictions:** positive, though the day-level version reverts (old `clv_5d`, 1.53 as a reversal). Doubt it if the sign is negative at every window; then it is a slow reversal and belongs to PX-S.
- **Closest known factor / old idea:** old `clv_5d`. New: multi-month window, skip, opposite sign.
- **Priority:** C.

#### PM47 · `adx_trend` — trend measured by range expansion
- **Thesis:** Persistent higher highs without lower lows show one-sided order flow during the day, which close-to-close returns only partly capture.
- **Origin:** new as a cross-sectional test (Wilder's directional movement index is chart lore).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `high`, `low`, `close`, `logp`; bars up to u.
- **Construction:** up[s] = `lh[s]` − `lh[s − 1]`, dn[s] = `ll[s − 1]` − `ll[s]`. +DM = up if up > dn and up > 0, else 0; −DM = dn if dn > up and dn > 0, else 0. TR = max(`lh[s]`, `logp[s − 1]`) − min(`ll[s]`, `logp[s − 1]`). Smooth each with an exponential average of weight 1/63. DI+ = smoothed +DM / smoothed TR, DI− likewise. Score = `z`((DI+ − DI−) / (DI+ + DI−)), evaluated at u − 5.
- **Variants:** smoothing 21, 63 [main] or 126; multiplied by the smoothed absolute value (trend strength); no skip. Expect 63.
- **Predictions:** positive but mostly explained by close-to-close momentum. Doubt it if nothing is left after controlling for `T_e(126, 5)`.
- **Closest known factor / old idea:** momentum. New: uses highs and lows.
- **Priority:** C.

## E. Groups and factors

#### PM48 · `ind_mom_resid` — industry momentum at 3-6 months, beta-adjusted **[industry neutralisation off]**
- **Thesis:** Industry news spreads slowly because analysts and investors specialise by company. The old tests covered 12-1 months (weak) and 1 month (negative); the middle horizon and a beta-adjusted industry return are untested.
- **Origin:** Moskowitz & Grinblatt (1999), "Do industries explain momentum?" (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** I_g[s] = leave-one-out mean of `a[s]` (beta-adjusted return) over the members of industry g. Each stock's score = `T_{I_g}(126, 5)`. Evaluate with `neutral="market+style"`.
- **Variants:** (126, 5) [main]; (252, 21); (63, 5); dollar-volume-weighted industry mean; industry mean of `lr_id` only; the stock's sector SPDR minus SPY over the same windows. Expect (126, 5).
- **Predictions:** positive for 3-6 month formation. As a check, the same score under full industry neutralisation must be near zero. Doubt it if every window is below about 0.3 gross Sharpe in both sub-periods.
- **Closest known factor / old idea:** old `mom_ind_12_1` (0.51), `mom_ind_1m` (−0.12). New: 6-month formation, beta-adjusted, leave-one-out, intraday variant.
- **Priority:** B.

#### PM49 · `ind_hi52` — an industry near its 52-week high **[industry neutralisation off]**
- **Thesis:** The 52-week-high effect is mostly under-reaction to industry news: industries near their highs keep outperforming.
- **Origin:** Hong, Jordan & Liu (2015), "Industry information and the 52-week high effect" (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** X_g = cumulative sum of the equal-weighted mean `lr` of industry g's members. Near_g = X_g[u] − max of X_g over u − 251 … u. Each stock's score = near_g of its industry. Evaluate with `neutral="market+style"`.
- **Variants:** equal-weighted index [main]; dollar-volume-weighted; the leave-one-out mean of members' own nearness (PM36) in place of the index; recency of the industry high (PM33 applied to X_g). Expect the main form.
- **Predictions:** positive, with more from industries near the high than from those far from it (the paper finds stronger under-reaction to good industry news). Doubt it if noisy: about 60 industries give little breadth.
- **Closest known factor / old idea:** old `hi52` (0.08), `mom_ind_12_1` (0.51). New: the anchor at industry level.
- **Priority:** B.

#### PM50 · `ind_breadth_confirm` — a stock trend confirmed by its industry
- **Thesis:** A winner in an industry where most stocks are rising has two slow sources of news behind it, and its gain is less likely to be a one-off spike. A loser in a broadly falling industry faces continuing sector outflows.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** B_g = share of industry g's members, leaving the stock out, whose `R(126, 21)` is above the universe median. M = `rk(R(126, 21))`. Score = M × (1 + 2 (B_g − 0.5) × sign(M)). Under industry neutralisation the score still differs within an industry: winners weigh more in strong industries, losers more in weak ones.
- **Variants:** breadth [main]; confirmation by the sign of the sector SPDR's `R(126, 21)` minus SPY's; the opposite weighting (more weight when stock and industry disagree), which is the residual-momentum view. Expect the main form, with low confidence.
- **Predictions:** positive. This competes directly with PM1, which says the firm-specific part is what continues. If the disagreement variant wins, PM1's story is confirmed and this thesis is wrong.
- **Closest known factor / old idea:** momentum, industry momentum. New: agreement between the two as a weight.
- **Priority:** C.

#### PM51 · `cluster_mom` — momentum of the stocks a stock moves with
- **Thesis:** Returns reveal economic links that SIC codes miss: supply chains, shared customers, common owners, themes. News about linked firms reaches a stock with a delay, so the past return of its closest co-movers predicts its own.
- **Origin:** new price-only construction; the price analogue of customer and text-industry momentum (Cohen & Frazzini 2008; Hoberg & Phillips 2018, both from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `member`, `cik`; bars up to u.
- **Construction:** every 21 sessions, for members with at least 200 of the last 252 values of `a` (beta-adjusted return, industry not removed): compute the correlation matrix of `a`, shrunk halfway to the identity. For stock i take the 30 most correlated other stocks, never one with the same `cik`. Peer return P_i[s] = correlation-weighted mean of the peers' `a[s]`. Score = `T_{P_i}(63, 5)`, then `z()`.
- **Variants:** formation 21, 63 [main] or 126 sessions; hard clusters (average-linkage hierarchical clustering into 100 groups) with a leave-one-out cluster mean; only peers with a different `sic2`; 10 or 50 peers. Expect 63 sessions.
- **Predictions:** positive; stronger for bottom-half stocks whose peers are in the top half; the different-industry variant should survive industry neutralisation. Doubt it as a momentum idea if only the 21-session window works; then it is lead-lag and belongs to PX-A.
- **Closest known factor / old idea:** old `rx_stat_peer_mom` (0.79, one month, built on the peer graph). New: built from the price panel alone, longer formation, cross-industry variant, top 2,000.
- **Priority:** B.

#### PM52 · `pca_factor_mom` — momentum in statistical factors
- **Thesis:** Factors that did well recently keep doing well, and stock momentum is partly the sum of this. The effect is concentrated in the largest principal components. After the book's own neutralisation, the remaining components are latent themes the risk model does not name.
- **Origin:** Ehsani & Linnainmaa (2022), "Factor momentum and the momentum factor" and Arnott, Kalesnik & Linnainmaa (2023), "Factor momentum" (both from memory).
- **Type · horizon:** drift · 1 month
- **Inputs:** `ret`, `member`; bars up to u.
- **Construction:** every 21 sessions: subtract `mkt` from member returns, standardise each stock by its own volatility, and take the top K = 10 principal components of the last 504 sessions (stocks with at least 480 values). Component returns f_k[s] over the last 252 sessions come from the current weights (the weights use no data after u). t_k = Σ f_k over the last 21 sessions / (standard deviation of f_k over 252 sessions × √21), clipped to ±2. Loadings b_ik = regression of the stock's returns on the K components over 252 sessions. Score = Σ_k b_ik t_k, then `z()`.
- **Variants:** component formation 21 [main], 126 or 252 sessions; K = 5, 10, 20; components ranked 1-5 against 6-20; sign(t_k) in place of t_k. Expect 21 sessions and the top components.
- **Predictions:** positive at one month. Doubt it if the score is about zero after neutralisation (the momentum was all in factors the book removes).
- **Closest known factor / old idea:** old `dx_latent_factor_mom` (0.53, median 0.29; named styles) and `dx_factor_daily_continuation` (2.04, 1-3 days). New: statistical factors, at one month.
- **Priority:** B.

#### PM53 · `etf_style_mom` — loading on the styles and sectors that are winning
- **Thesis:** Investors and allocators chase the recent performance of tradeable styles and sectors with a lag of months. Stocks that load on recently strong themes receive that flow.
- **Origin:** adapted from style-investing theory (Barberis & Shleifer 2003, from memory); the ETF construction is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`; bars of SPY, IWM, IWD, IWF, XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY; bars up to u.
- **Construction:** spread factors: IWM − SPY, IWD − IWF, and each of the nine sector funds minus SPY (11 spreads). For each stock, a ridge regression (penalty 10% of the mean diagonal of X'X) of `ret` − beta × SPY return on the 11 spreads over the last 252 sessions gives loadings b_ik. t_k = `T_{spread k}(63, 0)`. Score = Σ_k b_ik t_k, then `z()`.
- **Variants:** spread formation 21, 63 [main], 126 or 252 sessions; styles only (the two non-sector spreads), which survive industry neutralisation; sectors only; loadings over 126 sessions. Expect styles only under standard neutralisation.
- **Predictions:** positive; the value-minus-growth spread should contribute most after 2017. Doubt it if nothing remains after neutralisation.
- **Closest known factor / old idea:** industry momentum, factor momentum; old `dx_latent_factor_mom`. New: tradeable ETF spreads as the factors.
- **Priority:** B.

#### PM54 · `wml_beta_timing` — exposure to the momentum crowd
- **Thesis:** A stock's loading on the winners-minus-losers portfolio measures how much it moves with the momentum crowd, whatever its own past return. That exposure pays while momentum is working and hurts when the crowd unwinds.
- **Origin:** new; built on factor momentum (Ehsani & Linnainmaa 2022, from memory) and crowding (Lou & Polk 2022, checked).
- **Type · horizon:** state-dependent · 1 month
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** paper portfolio WML[s] = mean `ret` of the top tenth minus mean `ret` of the bottom tenth of `R(252, 21)` among primary members, re-formed at each month-end formation date and held the next month. b_i = beta of `e` on WML over the last 126 sessions. State S = `T_WML(126, 0)` clipped to ±2. Score = `z`(b_i) × S.
- **Variants:** main; crash rule: multiply by −1 when the 504-session sum of `mkt` is negative and the 21-session sum is positive; b_i estimated on residuals that also exclude the stock's own momentum decile; state from 21 sessions. Expect the main form.
- **Predictions:** positive in calm periods, negative after a bear market turns. Doubt it if b_i duplicates the stock's own momentum (rank correlation above 0.8).
- **Closest known factor / old idea:** momentum; factor momentum. New: a loading on the momentum factor, timed by the factor's own trend.
- **Priority:** C.

## F. When momentum fails: momentum scaled by a state

#### PM55 · `mom_state_scaled` — less momentum when the crash conditions are present
- **Thesis:** Momentum crashes are concentrated in a recognisable state: after a bear market, when volatility is high and the market rebounds, past losers (high beta, option-like) soar. Scaling momentum down in that state, and by its own recent volatility, removes most of the damage.
- **Origin:** Barroso & Santa-Clara (2015), "Momentum has its moments" and Daniel & Moskowitz (2016), "Momentum crashes" (both from memory); Huang (2022) and Lou & Polk (2022) for two of the variants (both checked).
- **Type · horizon:** state-dependent · 1-3 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u.
- **Construction:** base b_i = `z(T_e(252, 21))`. Paper WML as in PM54; v = its realised daily volatility over the last 126 sessions; v0 = the expanding median of v since 2006. Bear = 1 if the sum of `mkt` over the last 504 sessions is negative; Rebound = 1 if the sum over the last 21 sessions is positive. k = clip((v0 / v) × (1 − 1.5 × Bear × Rebound), −0.5, 1.5). Score = k × b_i. **The scale k is the idea, so scores must not be re-standardised day by day; if the evaluator does that, implement it as a gate (no position when k < 0.25).**
- **Variants:** (a) volatility scaling only; (b) bear-and-rebound only; (c) k proportional to forecast mean over forecast variance of WML, both from expanding regressions on Bear and market variance using data up to u; (d) also halve k when the gap between the 90th and 10th percentiles of `R(252, 21)` is in the top fifth of its expanding history (the momentum gap); (e) also halve k when comomentum (conditioner C4) is in its top fifth. Expect (a) plus (b).
- **Predictions:** the scaled version beats the unscaled base mainly in April-June 2020, November 2020 and early 2023. In a beta- and volatility-neutral book the gain will be smaller than in the papers, because much of the crash is a beta effect. Doubt it if there is no gain after neutralisation; then these states matter only through beta and can be dropped as signals.
- **Closest known factor / old idea:** old `mom_12_1` (0.52), which scales each stock by its own volatility but does not vary over time. New: time-varying scale from the state.
- **Priority:** B.

#### PM56 · `mom_x_ivol` — is momentum stronger where information is noisier
- **Thesis:** Under-reaction is larger when a firm is harder to value, so momentum should be stronger among volatile, young, opaque stocks. The old benchmark did the opposite: dividing by volatility gives most weight to quiet names. Which scaling is right for the top 2,000 is an open question worth settling.
- **Origin:** Zhang (2006), "Information uncertainty and stock returns" and Bandarchuk & Hilscher (2013), "Sources of momentum profits" (both from memory).
- **Type · horizon:** state-dependent · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** M = `rk(R_e(252, 21))` (the unscaled residual return). IV = `pct(sd_e(126, 0))`. Score = M × (0.5 + IV).
- **Variants:** main; the opposite weight M × (1.5 − IV); weight by low R² against the market (252 sessions) in place of IV; weight by youth (fewer than 756 sessions since the first bar). Expect the main form in the bottom half and the opposite weight in the top half.
- **Predictions:** higher gross return but lower Sharpe ratio than the vol-scaled form; better in the bottom half; worse in crash periods. Doubt it if it is worse on both measures in both halves.
- **Closest known factor / old idea:** old `mom_12_1` (vol-scaled, 0.52). New: the opposite weighting, tested side by side.
- **Priority:** B.

#### PM57 · `mom_x_max` — winners without a lottery spike, losers with one
- **Thesis:** A recent extreme up-day marks retail attention and lottery demand. In a winner it means overpricing, so its momentum fades; in a loser it is a dead-cat bounce that makes the short better.
- **Origin:** adapted from Jacobs, Regele & Weber (2015), "Expected skewness and momentum" (from memory), and the MAX effect (Bali, Cakici & Whitelaw 2011).
- **Type · horizon:** state-dependent · 1-3 months
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** M = `rk(T_e(252, 21))`. X = `pct`(mean of the 3 largest `ret` in the last 21 sessions / `sig`). Score = M × (1.5 − X) if M > 0; M × (0.5 + X) if M ≤ 0.
- **Variants:** main; the spike measured over 63 sessions; daily skewness over 63 sessions in place of the spike; for losers also the mirror (a recent extreme down-day lowers the short weight, because capitulation bounces). Expect the main form.
- **Predictions:** positive and better than M alone. Doubt the interaction if it equals the sum of momentum and the old `max5` (0.67).
- **Closest known factor / old idea:** momentum; old `max5`. New: the spike as a condition on each side of momentum.
- **Priority:** C. Overlaps the risk agent's lottery ideas.

#### PM58 · `absolute_strength` — winners by a historical yardstick
- **Thesis:** A winner should be judged against what has historically been a large move, not against today's cross-section. After a crash nobody is an absolute winner; the relative winners are only the least-bad stocks, and that is the portfolio that crashes on the rebound. Absolute cut-offs shrink the book at such times.
- **Origin:** Gulen & Petkova, "Absolute strength: exploring momentum in stock returns" (working paper; checked).
- **Type · horizon:** state-dependent · 3-12 months
- **Inputs:** `ret`, `member`; bars up to u.
- **Construction:** pool every member's `R(252, 21)` at every month-end formation date from 2005 to the latest one at or before u. q10 and q90 are the 10th and 90th percentiles of that pool, sd its standard deviation. Score = (R − q90) / sd if R > q90; (R − q10) / sd if R < q10; 0 otherwise. Do not demean or standardise before neutralisation.
- **Variants:** 10/90 [main]; 20/80; ±1 beyond the cut-offs; time-series momentum, sign(`R(252, 21)`) / `sig`; residual returns. Expect 10/90.
- **Predictions:** few positions on the long side in the second quarter of 2020 and after other sharp falls; otherwise close to relative momentum. Doubt it if dollar-neutralisation forces a balanced book and removes the effect; then apply it as a gate (trade only when each side has at least 50 names).
- **Closest known factor / old idea:** momentum. New: fixed historical cut-offs, so the size of the book varies.
- **Priority:** C.

## G. Seasonality and the calendar

#### PM59 · `seasonality_resid` — the firm-specific part of annual seasonality
- **Thesis:** Stocks have recurring annual patterns of their own (fiscal-year timing, the earnings month, product cycles, recurring flows) that are too small individually to be traded away. The old raw seasonality was the best month-horizon price idea; splitting off the firm-specific part shows where it comes from and gives an alpha less correlated with the industry and style seasonality already found.
- **Origin:** Heston & Sadka (2008), "Seasonality in the cross-section of stock returns" and Keloharju, Linnainmaa & Nyberg (2016), "Return seasonalities" (both from memory).
- **Type · horizon:** seasonality · 1 month
- **Inputs:** `ret`, `sic2`; bars back to 2004. The target window is t … t + 20; every past window used ends at t − 232 or earlier, so before u.
- **Construction:** for k = 1 … 10: W_k = sum of `e` over sessions t − 252k … t − 252k + 20 (the same 21-session window k years ago, aligned by trading days as the old `seasonality`). Score = mean of W_k over the years available (at least 3) / (`sig_e` · √21), then `z()`.
- **Variants:** (a) mean over years 1-10 [main]; (b) hit rate: share of years with W_k > 0, minus 0.5; (c) mean / standard deviation of W_k across years × √(number of years); (d) years 1-5 against years 6-15; (e) alignment by calendar dates (the same calendar month) instead of 252-session steps; (f) the raw-return version minus this one, which is the industry-and-beta part. Expect (a), with (b) more robust in the bottom half.
- **Predictions:** positive; roughly half of the raw seasonality. Doubt it if the firm-specific part is near zero; then all of it is factor seasonality, which the old library already has.
- **Closest known factor / old idea:** old `seasonality` (1.30; raw returns, years 2-10) and `dx_factor_seasonality` (1.11). New: residual returns, year 1 included, hit-rate and t-stat forms.
- **Priority:** A. Extends the strongest old result in this focus and splits it into its parts.

#### PM60 · `seasonality_quarterly_lag` — the same month of the quarter
- **Thesis:** Companies report on a fixed quarterly cycle, so the announcement month recurs every three months. A stock's tendency to rise in its announcement month, and a persistent habit of beating or missing, should make returns at lags of 3, 6 and 9 months predictive, as well as lag 12.
- **Origin:** new as a separate signal; Heston & Sadka (2008) show the full lag pattern (from memory, and I am not sure of the sign at the quarterly lags).
- **Type · horizon:** seasonality · 1 month
- **Inputs:** `ret`, `sic2`; bars up to u. The nearest window, at lag 63, ends at t − 43.
- **Construction:** lags = all multiples of 63 sessions up to 1,260 that are not multiples of 252 (15 lags). W_lag = sum of `e` over sessions t − lag … t − lag + 20. Score = mean of W_lag over the lags available (at least 6) / (`sig_e` · √21), then `z()`.
- **Variants:** all 15 lags [main]; lags 63 + 252k only; 126 + 252k only; 189 + 252k only; the last 2 years only; alignment by calendar month of the quarter. Expect all 15.
- **Predictions:** positive but smaller than the annual effect; concentrated in stocks with a regular high-volume month (PM62). The competing result is the "other months" reversal (old `dx_seasonal_reversal`, 0.37), which says non-annual lags are negative on average. Doubt this thesis if the sign is negative.
- **Closest known factor / old idea:** old `seasonality`, `dx_seasonal_reversal`. New: the quarterly lags on their own.
- **Priority:** B.

#### PM61 · `seasonality_id_on` — seasonality of the overnight and intraday parts
- **Thesis:** Recurring calendar flows have a time of day. Flows from individuals (dividend reinvestment, attention around dated events) arrive at the open; institutional rebalancing happens during the day and at the close. If the same investors return each year, the overnight seasonal pattern should recur as overnight returns and the intraday one as intraday returns.
- **Origin:** new; motivated by Lou, Polk & Skouras (2019) on the persistence of each component (from memory).
- **Type · horizon:** seasonality · 1 month
- **Inputs:** `r_on`, `r_id`, `sic2`; bars up to u.
- **Construction:** as PM59 with xo = `lr_on` − `ind(lr_on)` in place of `e`, giving S_on, and with xi = `lr_id` − `ind(lr_id)`, giving S_id; each divided by its own 252-session standard deviation × √21. Score = `z`(S_on).
- **Variants:** S_on [main]; S_id; the sum; the difference. Report all four. Expect S_on to be the more persistent.
- **Predictions:** both positive. Doubt the split if both parts are weaker than PM59 on total returns.
- **Closest known factor / old idea:** old `seasonality`. New: the return decomposition applied to seasonality.
- **Priority:** C.

#### PM62 · `volume_seasonality_premium` — the months when a stock is usually busy
- **Thesis:** Predictable surges in volume, mostly around earnings announcements, bring in attention-constrained buyers who rarely sell short, so prices rise in months with high expected volume. The months can be predicted from the stock's own volume history, without a calendar, and that also picks up other recurring attention events.
- **Origin:** Frazzini & Lamont (2007), "The earnings announcement premium and trading volume" (checked).
- **Type · horizon:** seasonality · 1 month
- **Inputs:** `dv`; bars up to u.
- **Construction:** for each lag in {63, 126, …, 756} (12 lags): V_lag = (sum of `dv` over sessions t − lag … t − lag + 20) / (21 × mean daily `dv` over the 252 sessions centred on that window, t − lag − 116 … t − lag + 135). For lag 63 and 126 the centred window would run past u; for those use the 252 sessions ending at u. Score = `z`(ln(mean of V_lag)).
- **Variants:** all 12 lags [main]; annual lags only (252, 504, 756); a 10-session target window; `trades` in place of `dv`. Expect all 12.
- **Predictions:** positive; stronger in the bottom half and in names with small average trade size. Doubt it if a cross-source test shows that the real announcement calendar explains all of it and other volume seasonality earns nothing.
- **Closest known factor / old idea:** the earnings-announcement premium; old `abn_volume` (0.07, past volume). New: predicted, not past, volume.
- **Priority:** B.

#### PM63 · `seasonality_week_of_year` — the same week in past years
- **Thesis:** If annual seasonality comes from dated events, the predictable return sits in a few days and a 21-session window dilutes it. The old daily seasonalities (weekday, day of month) show that fine calendar structure persists.
- **Origin:** new extension of Heston & Sadka (2008) (from memory).
- **Type · horizon:** seasonality · days to weeks
- **Inputs:** `ret`, `sic2`; bars up to u.
- **Construction:** target window t … t + 4. For k = 1 … 10, by calendar date: W_k = sum of `e` over the 5 sessions starting at the first session on or after the same calendar date k years earlier. Score = mean of W_k (at least 4 years) / (`sig_e` · √5), then `z()`.
- **Variants:** calendar-date alignment [main]; 252-session alignment; a 10-session window; hit rate. Expect calendar-date alignment, because 252-session steps drift by about a day a year.
- **Predictions:** positive, decaying fast, with high turnover. Doubt it on power: ten 5-day returns per stock are very noisy, so the result may be nil even if the effect exists.
- **Closest known factor / old idea:** old `seasonality` (1.30), `dx_weekday_seasonality` (1.40), `dx_dom_seasonality` (0.80). New: a weekly window by calendar date.
- **Priority:** C.

#### PM64 · `dividend_month_premium` — the weeks before a predictable ex-dividend date
- **Thesis:** Stocks earn abnormal returns in months when a dividend is predictable, because dividend-seeking investors buy ahead of the ex-date; part of the gain reverses afterwards.
- **Origin:** Hartzmark & Solomon (2013), "The dividend month premium" (checked).
- **Type · horizon:** seasonality · 1 month
- **Inputs:** `div` (the cash dividend on its ex-date session, known that session) and `close`; bars up to u. The declared date of the *next* ex-dividend day is not in this data, so it is predicted from the stock's own schedule, which is point-in-time safe.
- **Construction:** regular payer: at least 3 dividends in the last 400 sessions, excluding any dividend larger than 3 times the median of the previous four (specials), with a median gap g between ex-dates of 55-70 sessions (quarterly), 115-135 (semi-annual) or 240-265 (annual). Predicted next ex-date d̂ = last ex-date + g. Score = +1 if t ≤ d̂ ≤ t + 20; for other regular payers the score is the negative constant that makes the payers' scores sum to zero that day; 0 for non-payers.
- **Variants:** binary [main]; scaled by yield (last dividend / `close[u]`); a 10-session window; exit the day before d̂ against holding through it; −1 for the 10 sessions after an actual ex-date. Expect the yield-scaled form.
- **Predictions:** positive before the ex-date and negative after; stronger for high yields and less liquid names. Doubt it if it is near zero after 2012, or if the whole effect is in the last three days before the ex-date (then it is a short-horizon idea).
- **Closest known factor / old idea:** dividend yield (a style in the risk model); the old dividend ideas used declarations from filings. New: predicted from the bars alone, for all 2,000 names.
- **Priority:** A. A documented, sizeable calendar effect that the bars can time exactly. May overlap with the filings agent's dividend ideas.

#### PM65 · `tax_calendar_mom` — year-end selling of losers and the January rebound
- **Thesis:** Taxable investors sell the year's losers before year-end to realise losses and hold winners to defer gains. Losers are pushed down in December and rebound in January when the selling stops; winners are sold in early January.
- **Origin:** Grinblatt & Moskowitz (2004) (checked) and Sias (2007) (checked); the price-only schedule is new.
- **Type · horizon:** seasonality · 1 month
- **Inputs:** `ret`, `logp`; bars up to u; the exchange calendar.
- **Construction:** Y = year-to-date raw log return up to u, divided by `sig` · √(sessions so far this year). For t from the first session of December to the fourth-last session of the year: score = `rk`(Y). For t from the third-last session of the year to the tenth session of January: score = −`rk`(Y_prev), where Y_prev is the completed (or nearly completed) year's value. On all other days: NaN.
- **Variants:** year-to-date return [main]; the loss from the 252-session high in place of Y (an estimate of the largest embedded loss); bottom half only; the January leg for losers only; `R(756, 0)` in January (long-term losers rebound in January). Expect the bottom-half, losers-only January leg.
- **Predictions:** momentum-like in December, reversal in January; larger after years when the market fell (2015, 2018, 2022) and near zero after strong years. Doubt it on power: only twelve year-ends, of which three follow down years.
- **Closest known factor / old idea:** old `dx_tax_loss_owner_calendar` (0.23, median −0.01; needed ownership data, top 1,000). New: price only, and it includes the smaller half, where individual holders and tax selling matter most.
- **Priority:** B.

#### PM66 · `quarter_end_mom` — window dressing before the holdings snapshot
- **Thesis:** Before quarter-end reports, managers add to winners and dump losers so that their holdings look good. Momentum is therefore strongest in the last weeks of a quarter and partly reverses in the first days of the next.
- **Origin:** Sias (2007), "Causes and seasonality of momentum profits" (checked).
- **Type · horizon:** seasonality · days to weeks
- **Inputs:** `ret`; bars up to u; the exchange calendar.
- **Construction:** M = `rk(R(252, 21))` (raw return, which is what a holdings list shows). Gate = +1 if t is among the last 10 sessions of March, June, September or December; −1 if t is among the first 5 sessions of the following month; otherwise NaN. Score = gate × M.
- **Variants:** gates 10 and 5 [main], 5 and 3, 21 and 10; M from the quarter-to-date return; December only; top half only. Expect the main gates in the top half.
- **Predictions:** positive inside the gates, and a higher return per day than ungated momentum. Doubt it if the return per day is no higher inside the gate than outside.
- **Closest known factor / old idea:** old `dx_qend_window_dressing` (0.69, median 0.45; used reported holdings). New: a pure calendar gate on momentum.
- **Priority:** B.

## H. Corporate actions that can be read from the bars

#### PM67 · `dividend_growth_drift` — dividend increases, cuts, starts and stops
- **Thesis:** A change in the regular dividend is management's statement about lasting earnings, and prices keep adjusting for months. The bars show the change only on the ex-date, a few weeks after the declaration, so the first jump is missed but the drift is not.
- **Origin:** Michaely, Thaler & Womack (1995), "Price reactions to dividend initiations and omissions" (from memory).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `div`, `split`; bars up to u.
- **Construction:** at each ex-date d of a regular payer (as PM64): match the dividend 252 ± 15 sessions earlier, adjusted for the splits in between; g = ln(current / matched). Event value = +1 if g > 0.02, −1 if g < −0.02, 0 otherwise. Initiation (first dividend after at least 504 sessions of bars without one) = +1.5. Omission (a regular payer with no ex-date by d̂ + 30 sessions) = −1.5, dated d̂ + 30. Score = sum over events in sessions u − 125 … u of value × (1 − age / 126).
- **Variants:** window 63, 126 [main] or 252 sessions; value = g clipped to ±0.5; increases only after four or more equal payments; special dividends as a separate +1 event. Expect the main form.
- **Predictions:** positive; cuts and omissions strongest. Doubt it if there is no drift after the ex-date (all of it happened between declaration and ex-date).
- **Closest known factor / old idea:** dividend yield; earnings drift. New: dividend changes detected from the bars.
- **Priority:** B. Better with declaration dates from another source, but usable alone.

#### PM68 · `split_drift` — after stock splits and reverse splits
- **Thesis:** Managers split a stock when they are confident the higher price will last, and the market under-reacts to that signal for about a year. A reverse split is the opposite: a sign of distress, followed by further weakness.
- **Origin:** Ikenberry, Rankine & Stice (1996), "What do stock splits really signal?" and Desai & Jain (1997) (both from memory).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `split` (new shares per old, on the effective session); bars up to u.
- **Construction:** forward split: `split` ≥ 1.25 and within 1% of a standard ratio (5:4, 4:3, 3:2, 2:1, 3:1, 4:1, 5:1, 7:1, 10:1, 20:1). Reverse split: `split` ≤ 0.8. Score = +1 if a forward split took effect in sessions u − 251 … u − 5; −1 if a reverse split took effect in sessions u − 125 … u − 5; 0 otherwise.
- **Variants:** forward window 63, 126 or 252 [main]; forward only; reverse only; no 5-session skip. Expect reverse splits to carry most of the result.
- **Predictions:** forward positive, reverse negative. Splits are rare in 2012-2023 (a few dozen a year in the universe), and the large-company splits of 2020-2022 came with retail attention that may reverse. Doubt it on power if there are fewer than about 30 events a year.
- **Closest known factor / old idea:** momentum (splitting stocks are past winners). New: the event itself; control for `R(252, 21)`.
- **Priority:** B.

#### PM69 · `ipo_age` — young listings
- **Thesis:** Newly listed stocks underperform for one to three years as early optimism fades and locked-up shares come to market. Within the young group, the return since listing separates broken issues from successful ones; the standard 12-1 signal is not defined for them, so a momentum book ignores them.
- **Origin:** Ritter (1991), "The long-run performance of initial public offerings" (from memory); the within-group momentum is new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** the first bar date of each security, `logp`, `ret`; bars up to u. Listings can be dated only for first bars after mid-2004.
- **Construction:** age = sessions since the first bar. Young = 63 ≤ age < 504. Score for young stocks = `rk`, within the young group, of (`logp[u − 5]` − `logp` at the first close) / (`sig` · √age); NaN for all others.
- **Variants:** within-group momentum [main]; a plain −1 for 126 ≤ age < 756 and 0 for others (seasoning); the momentum variant excluding ages 105-150 (around the typical lock-up expiry); return since the first *open*. Expect the main form.
- **Predictions:** within-group momentum positive; the seasoning effect negative, strongest for the 2020-2021 cohort. Doubt it if the first bar often is not a true IPO (spin-offs, relistings, SPAC mergers, changes of identifier); that must be checked against the identity table first.
- **Closest known factor / old idea:** momentum; the new-issues effect. New: momentum for stocks too young for the standard signal.
- **Priority:** C.

#### PM70 · `universe_entry` — stocks that have just become liquid enough
- **Thesis:** A stock enters the top 2,000 because its dollar volume rose: its price ran up, its trading surged, or both. Entrants driven by a trading surge are attention stocks late in their cycle and should underperform. A stock moving up through rank 1,000 becomes eligible for more institutional mandates and should see continued demand.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `member`, `dv`, the dollar-volume rank at each formation date, `ret`; membership for a month is known on the last session of the previous month.
- **Construction:** at formation date f: entrant = member for the coming month, not a member in any of the previous 12 months, and at least 252 sessions of bars. Volume part of the entry = ln(mean `dv` over the last 63 sessions / mean `dv` over the 252 before) − `R(315, 0)` (the growth in dollar volume not explained by the price). Score = −`pct`(volume part among that date's entrants) for the 63 sessions after f; 0 for non-entrants.
- **Variants:** main; −1 for all entrants; hold 21 or 126 sessions; upward crossing of rank 1,000 (rank ≤ 1,000 now and > 1,000 at each of the previous 6 formation dates) = +1 for 63 sessions; downward crossing = −1. Expect the main form.
- **Predictions:** volume-driven entrants underperform over 1-3 months; upward crossers of rank 1,000 outperform. Doubt it if entrants simply continue (momentum dominates); then entry is only a conditioner.
- **Closest known factor / old idea:** the turnover effect, attention; index-inclusion effects. New: uses the universe's own construction as the event.
- **Priority:** C.

## I. Long-term reversal and long trends

#### PM71 · `ltrev_ind_rel` — long-term reversal within industries
- **Thesis:** Investors extrapolate several years of firm-specific success or failure too far, and the excess is corrected over the following year. Measured within industries, this is closer to overreaction to the firm and avoids multi-year sector cycles. It is also the price-only stand-in for value.
- **Origin:** De Bondt & Thaler (1985), "Does the stock market overreact?" (from memory); the gated variant follows Conrad & Yavuz (2017), "Momentum and reversal: does what goes up always come down?" (checked).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u, five years of history.
- **Construction:** score = −`T_rel(1260, 252)` (months 60 to 13, at least 756 sessions), then `z()`.
- **Variants:** (a) months 60-13 [main]; (b) months 36-13, `T_rel(756, 252)`; (c) months 24-13, where the sign is open; (d) gated: (a) × (1 − 2 |`rk(R(252, 21))`|), reversal only where there is no live momentum; (e) losers only. Expect (d).
- **Predictions:** positive mainly in the bottom half and in 2021-2022; negative in 2017-2020, when value-like signals failed (old `value_composite`, −0.10). Doubt it if no sub-period and no half is positive.
- **Closest known factor / old idea:** long-term reversal (the risk model's `ltrev` style, raw return from 755 to 252 sessions ago); value. New: industry-relative, 5 years, gated by momentum.
- **Priority:** B.

#### PM72 · `fresh_turnaround` — a new trend against the old one
- **Thesis:** A recent winner that was a long-term loser is a turnaround the market still doubts, because it anchors on the old story; the trend is also not crowded. A recent loser that was a long-term winner is a growth story breaking. Trends that merely continue a multi-year move are consensus.
- **Origin:** adapted from Chen, Kadan & Kose, "Fresh momentum" (working paper, from memory) and from the value-plus-momentum combination of Asness, Moskowitz & Pedersen (2013), who use 5-year reversal as a price-only value measure (from memory).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u, five years of history.
- **Construction:** MO = `rk(T_rel(252, 21))`; LT = `rk(T_rel(1260, 252))`. If MO and LT have opposite signs: score = MO − LT. Otherwise: score = 0.25 × MO.
- **Variants:** main; LT over months 24-13 (the original "fresh" definition); the plain difference MO − LT everywhere; residual `e` in place of `rel`. Expect the main form.
- **Predictions:** positive; fresh winners beat stale winners, and broken long-term winners are the best shorts (2022 in particular). Doubt it if stale winners do better, which is what PM75 predicts.
- **Closest known factor / old idea:** momentum and long-term reversal. New: the cells where they disagree.
- **Priority:** B.

#### PM73 · `ltrev_overnight` — is long-term reversal an overnight phenomenon
- **Thesis:** If overnight returns carry sentiment-driven overpricing (PM7), that overpricing should accumulate over years and reverse slowly. Long-term reversal should then live in the overnight part of multi-year returns, while the intraday part reflects fundamentals and need not reverse.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `r_on`, `r_id`, `sic2`; bars up to u, three years of history.
- **Construction:** xo = `lr_on` − `ind(lr_on)`. Score = −`T_xo(756, 252)`, then `z()`.
- **Variants:** overnight, 3 years [main]; the intraday counterpart −`T_xi(756, 252)` as the contrast; 5 years; skip 21 instead of 252 (months 36 to 2). Expect the main form.
- **Predictions:** the overnight version positive, the intraday version near zero. Doubt the mechanism if both reverse equally or neither does.
- **Closest known factor / old idea:** long-term reversal; old `tug_12m`. New: the decomposition at multi-year horizon.
- **Priority:** C. A cheap test of the mechanism behind PM7 and PM71.

#### PM74 · `ind_ltrev` — industries after years of high returns **[industry neutralisation off]**
- **Thesis:** Capital floods into industries after years of high returns (new capacity, new listings) and leaves after poor years; later returns suffer or recover accordingly.
- **Origin:** new as a test here; the capital-cycle argument is old.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `ret`, `sic2`, `member`; bars up to u, five years of history.
- **Construction:** I_g = equal-weighted mean of `a` (beta-adjusted return) over industry g's members. Each stock's score = −`T_{I_g}(1260, 252)`. Evaluate with `neutral="market+style"`.
- **Variants:** 5 years [main]; 3 years; dollar-volume-weighted. Expect 5 years.
- **Predictions:** weakly positive with a long holding period. Doubt it on power: about 60 industries over 12 years is few independent bets.
- **Closest known factor / old idea:** long-term reversal; industry momentum with the opposite sign and a longer window.
- **Priority:** C.

#### PM75 · `compounder_trend` — a straight multi-year relative-strength line
- **Thesis:** A firm with a durable advantage compounds steadily. A very straight three-year line of industry-relative performance is a price-only sign of persistent quality, which investors under-price because steady gains are dull. This is the opposite of long-term reversal for the same window; the difference is smoothness: jumpy multi-year winners revert, smooth ones continue.
- **Origin:** new.
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `ret`, `sic2`; bars up to u, three years of history.
- **Construction:** y = cumulative sum of `rel` over sessions u − 755 … u − 21 (at least 600 finite). Regress y on a constant and the session index. Score = slope / its OLS standard error, then `z()`.
- **Variants:** 3 years [main]; 2 or 5 years; positive side only (max(score, 0)); slope × R². Expect 3 years.
- **Predictions:** positive, and where PM71 and PM75 disagree PM75 wins. It will load on quality, profitability and low volatility; the question is what remains after neutralisation. Doubt it if the sign is negative, as long-term reversal says.
- **Closest known factor / old idea:** quality and profitability; long-term reversal with the opposite sign. New: path smoothness over a multi-year window.
- **Priority:** C.

---

## Conditioners

These are not expected to predict returns alone. Each changes how strongly other signals work and is meant as an input to the later model. C1-C10 are one number per day (the same for every stock); C11-C25 are per stock. All use bars up to u.

**Market and calendar states**

#### C1 · `bear_state` — the market's own two-year return
- **Thesis:** Momentum earns its return after rising markets and little or nothing after falling ones; overconfidence builds in up markets.
- **Origin:** Cooper, Gutierrez & Hameed (2004), "Market states and momentum" (from memory).
- **Inputs:** `ret` of members (or SPY).
- **Construction:** sum of `mkt` over the last 504 sessions; also the indicator that it is negative.
- **Variants:** 252, 504, 756 sessions; SPY in place of the equal-weighted market.
- **Strengthens / weakens:** positive state strengthens all momentum and drift theses (PM1-PM7, PM16-PM21). Negative state weakens them and strengthens one-month reversal, long-term reversal (PM71) and the January rebound (PM65).

#### C2 · `mkt_vol_state` — market volatility against its own history
- **Thesis:** High market volatility goes with fast factor rotations and forced trading, which hurt trend signals and help liquidity-provision signals.
- **Origin:** Wang & Xu (2015), "Market volatility and momentum" (from memory).
- **Inputs:** `mkt`.
- **Construction:** standard deviation of `mkt` over the last 63 sessions divided by its expanding median since 2005.
- **Variants:** 21 or 126 sessions; exponentially weighted; SPY's daily range ln(`high`/`low`).
- **Strengthens / weakens:** high values weaken momentum, trend-quality and anchoring theses; strengthen reversal theses (PM25) and the volatility-time construction's advantage (PM14).

#### C3 · `rebound_flag` — a bear market that has just turned up
- **Thesis:** After a long decline the loser portfolio is full of high-beta, option-like stocks that soar when the market rebounds; this is the momentum-crash state.
- **Origin:** Daniel & Moskowitz (2016), "Momentum crashes" (from memory).
- **Inputs:** `mkt`.
- **Construction:** 1 if the 504-session sum of `mkt` is negative and the 21-session sum is positive; a continuous version multiplies the size of the 21-session rebound by the market variance of the last 126 sessions.
- **Variants:** rebound over 5, 21 or 63 sessions; bear defined over 252 sessions.
- **Strengthens / weakens:** weakens or reverses every momentum thesis, most of all the short (loser) side; strengthens PM26 (concave), PM58 (absolute strength), PM72 (turnarounds).

#### C4 · `comomentum` — how crowded momentum is
- **Thesis:** When momentum stocks move together more than their factor exposures explain, many investors hold the same trade; momentum then overshoots and later reverses.
- **Origin:** Lou & Polk (2022), "Comomentum: inferring arbitrage activity from return correlations" (checked).
- **Inputs:** `ret`, `sic2`, `member`.
- **Construction:** at each month-end formation date take the bottom tenth of `R(252, 21)`. For each stock in it, form 5-session sums of `e` over the last 252 sessions (about 50 weekly values) and correlate them with the equal-weighted weekly residual of the other stocks in that tenth. Average the correlations. Do the same for the top tenth; comomentum = the mean of the two. Express it as a percentile of its own expanding history.
- **Variants:** loser tenth only (as the paper stresses); top and bottom fifths; daily residuals.
- **Strengthens / weakens:** low values strengthen momentum theses; high values weaken them and predict reversal over the following 6-24 months; set the sign in PM54 and the scale in PM55.

#### C5 · `momentum_gap` — how far apart winners and losers are
- **Thesis:** A very wide gap between winners' and losers' formation returns means momentum has already run far; later momentum returns are low.
- **Origin:** Huang (2022), "The momentum gap and return predictability" (checked).
- **Inputs:** `ret`, `member`.
- **Construction:** the 90th minus the 10th percentile of `R(252, 21)` across primary members, as a percentile of its expanding history.
- **Variants:** 75th minus 25th; on residual returns; divided by the median `sig` · √231.
- **Strengthens / weakens:** high values weaken all 12-month momentum theses and strengthen PM26 (concave) and long-term reversal.

#### C6 · `xs_dispersion` — the cross-sectional spread of returns
- **Thesis:** High return dispersion marks turbulent, late-cycle or turning markets, in which the momentum premium is low and the value-type premium high.
- **Origin:** Stivers & Sun (2010), "Cross-sectional return dispersion and time variation in value and momentum premiums" (checked).
- **Inputs:** `ret`, `member`.
- **Construction:** cross-sectional standard deviation of 21-session returns across members, averaged over the last three non-overlapping months, as a percentile of its expanding history.
- **Variants:** daily dispersion averaged over 63 sessions; dispersion of residual returns; within-industry dispersion.
- **Strengthens / weakens:** high values weaken momentum and strengthen long-term reversal (PM71, PM72) and short-term reversal.

#### C7 · `mkt_illiquidity` — aggregate price impact
- **Thesis:** Momentum profits are large in liquid markets and absent or negative in illiquid ones; illiquid states are when losers are oversold and snap back.
- **Origin:** Avramov, Cheng & Hameed (2016), "Time-varying liquidity and momentum profits" (checked).
- **Inputs:** `ret`, `dv`, `member`.
- **Construction:** each session, the cross-sectional median over members of |`ret`| / `dv`; average over the last 21 sessions; divide by its own mean over the previous 252 sessions.
- **Variants:** 63-session average; top half only; the median of ln(`high`/`low`) as a spread proxy.
- **Strengthens / weakens:** illiquid states weaken momentum theses and strengthen reversal and liquidity-provision theses; they also raise costs in the bottom half.

#### C8 · `wml_realised_vol` — momentum's own recent volatility
- **Thesis:** The volatility of the momentum portfolio is persistent and predicts its crashes; momentum's Sharpe ratio is highest when its own volatility is low.
- **Origin:** Barroso & Santa-Clara (2015), "Momentum has its moments" (from memory).
- **Inputs:** `ret`, `member`.
- **Construction:** daily standard deviation, over the last 126 sessions, of the paper WML portfolio defined in PM54, divided by its expanding median.
- **Variants:** 21 or 63 sessions; a WML built on residual momentum (PM1).
- **Strengthens / weakens:** high values weaken all momentum theses; used directly in PM55.

#### C9 · `mkt_near_high` — the market's distance from its own highs
- **Thesis:** Near the 52-week high the whole market under-reacts to good news; near the all-time high it has over-reacted.
- **Origin:** Li & Yu (2012), "Investor attention, psychological anchors, and stock return predictability" (from memory).
- **Inputs:** bars of SPY (or the equal-weighted market index).
- **Construction:** SPY's `logp[u]` minus its maximum over the last 252 sessions; and minus its maximum since 2004.
- **Variants:** equal-weighted index; days since the market's 52-week high.
- **Strengthens / weakens:** a market near its 52-week high strengthens anchoring and drift theses (PM33-PM38, PM10); a market far below it strengthens rebound and turnaround theses (PM34, PM72).

#### C10 · `calendar_state` — where the day sits in the year and the quarter
- **Thesis:** News and flows arrive on a calendar: earnings seasons, quarter-end reporting, the tax year. Signals that feed on news or on those flows vary with it.
- **Origin:** Sias (2007) (checked); Grinblatt & Moskowitz (2004) (checked).
- **Inputs:** the exchange calendar only.
- **Construction:** dummies for: the third month of a quarter; December; January; sessions 10-35 of each calendar quarter (the bulk of the earnings season); the last 10 and first 5 sessions of a quarter.
- **Variants:** a smooth day-of-quarter index (session number / 63).
- **Strengthens / weakens:** earnings-season weeks strengthen drift theses (PM1, PM10, PM12) because under-reaction is corrected when results arrive; quarter-end strengthens momentum (PM66); January weakens momentum and strengthens reversal (PM65, PM71).

**Stock-level conditioners**

#### C11 · `ivol_level` — idiosyncratic volatility
- **Thesis:** Volatile stocks are harder to value and to arbitrage, so both under-reaction and overreaction are larger.
- **Origin:** Zhang (2006) (from memory).
- **Inputs:** `ret`, `sic2`.
- **Construction:** `pct(sd_e(126, 0))`.
- **Variants:** 63 or 252 sessions; relative to industry.
- **Strengthens / weakens:** strengthens unscaled momentum (PM56), jump drift (PM10), anchoring (PM33-PM36) and blow-off reversal (PM22); weakens trend-quality signals, which favour quiet names.

#### C12 · `turnover_level` — how heavily the stock trades
- **Thesis:** High turnover marks disagreement and attention: momentum is stronger but shorter-lived, and last month's return continues instead of reversing.
- **Origin:** Lee & Swaminathan (2000) (from memory); Medhat & Schmeling (2022), "Short-term momentum" (checked).
- **Inputs:** `dv`, point-in-time market cap.
- **Construction:** `rk` of the mean of `to` over the last 252 sessions, after removing log market cap and industry by cross-sectional regression. Fallback without market cap: `rk` of ln(mean `dv` of 252 sessions / mean `dv` of the 504 before).
- **Variants:** 21 or 63 sessions (recent attention); `trades` per day in place of `dv`.
- **Strengthens / weakens:** high turnover strengthens momentum at 1-6 months and weakens it at 12 months and beyond; weakens one-month reversal (PM25); strengthens PM42.

#### C13 · `size_rank` — the size half and the rank within the universe
- **Thesis:** Smaller, less followed stocks absorb news more slowly; larger ones are where institutional flows dominate.
- **Origin:** Hong, Lim & Stein (2000), "Bad news travels slowly" (from memory).
- **Inputs:** dollar-volume rank at the last formation date; point-in-time market cap.
- **Construction:** rank / 2,000, and the indicator for ranks above 1,000; also `pct` of log market cap.
- **Variants:** distance from rank 1,000; the change in rank over 12 months.
- **Strengthens / weakens:** the bottom half strengthens under-reaction theses (PM1, PM10, PM33, PM42, PM59, PM65); the top half strengthens flow theses (PM6, PM9, PM66) and echo (PM5).

#### C14 · `listing_age` — sessions since the first bar
- **Thesis:** Young firms have short records and uncertain value; trends and overreactions are both larger. Seasonal and long-term signals need history that young firms lack.
- **Origin:** Zhang (2006) uses firm age as an uncertainty proxy (from memory).
- **Inputs:** first bar date (censored at 2004).
- **Construction:** min(sessions since first bar, 2,520) / 2,520.
- **Variants:** indicator for under 3 years; years of history available for PM59.
- **Strengthens / weakens:** youth strengthens momentum and blow-off reversal (PM22); it weakens (through noise) seasonality and long-term reversal.

#### C15 · `r2_market` — how much of the stock's variance is common
- **Thesis:** A stock with low R² against market and industry moves on firm-specific news, the kind that diffuses slowly.
- **Origin:** Hou, Peng & Xiong (2006), "R² and price inefficiency" (working paper, from memory).
- **Inputs:** `ret`, `sic2`.
- **Construction:** R² of a 252-session regression of `ret` on `mkt` and the leave-one-out industry return.
- **Variants:** 126 sessions; R² against the top 5 principal components.
- **Strengthens / weakens:** low R² strengthens residual momentum (PM1-PM4) and jump drift; high R² strengthens factor and group theses (PM51-PM53).

#### C16 · `price_level` — the share price
- **Thesis:** Low-priced stocks attract retail traders, who anchor on price levels and trade overnight.
- **Origin:** new as a conditioner here.
- **Inputs:** `close`.
- **Construction:** `pct`(ln `close[u]`).
- **Variants:** indicators for under $10 and over $100; price relative to the pre-split price after a split.
- **Strengthens / weakens:** low price strengthens the overnight leg of PM7, anchoring theses, PM57 and PM65; weakens institutional-flow theses.

#### C17 · `cgo_level` — holders' paper gain or loss
- **Thesis:** The disposition effect makes holders with gains quick to sell and holders with losses slow, which is one proposed source of momentum.
- **Origin:** Grinblatt & Han (2005) (from memory).
- **Inputs:** as PM41.
- **Construction:** the gain from PM41, as `rk`.
- **Variants:** 126 or 504 sessions; split into gain and loss parts.
- **Strengthens / weakens:** momentum should be stronger when gain and momentum agree (winners with gains, losers with losses); large paper losses strengthen the January rebound (PM65) and weaken long-term reversal outside January.

#### C18 · `info_discreteness` — whether the return came in small steps
- **Thesis:** Returns that arrive continuously escape attention and are under-reacted to.
- **Origin:** Da, Gurun & Warachka (2014) (from memory).
- **Inputs:** `ret`, `sic2`.
- **Construction:** sign(`R_e(252, 21)`) × (share of negative `e` days − share of positive `e` days) over the same sessions; low = continuous.
- **Variants:** monthly signs (PM17); the share of the window's absolute return made on its 10 largest days.
- **Strengthens / weakens:** continuous information strengthens every 12-month momentum thesis; discrete information strengthens PM10 only when the jumps are recent.

#### C19 · `nearness_52w` — distance to the 52-week high
- **Thesis:** Near the high, investors are reluctant to bid further on good news, so good-news drift is larger there.
- **Origin:** George & Hwang (2004) (from memory).
- **Inputs:** as PM36.
- **Construction:** the PM36 measure, as `pct`.
- **Variants:** recency of the high (PM33); nearness to the 52-week low.
- **Strengthens / weakens:** strengthens positive-jump drift (PM10, PM12), as the old `dx_ea_surprise_high` (0.63) suggested; near the low it strengthens negative-news drift.

#### C20 · `variance_ratio` — does this stock trend or revert
- **Thesis:** Persistence is a slow trait of a stock's information flow and holders.
- **Origin:** new at monthly scale (the old library used daily autocorrelation).
- **Inputs:** `ret`, `sic2`.
- **Construction:** the variance ratio VR from PM31 (63 against 21 sessions, over 756 sessions), as `rk`; also at industry level.
- **Variants:** 21 against 5 sessions; 126 against 21.
- **Strengthens / weakens:** high values strengthen trend theses and weaken reversal theses; low values the opposite.

#### C21 · `overnight_share` — how much of the stock's movement happens overnight
- **Thesis:** A large overnight share marks stocks moved by retail orders at the open and by after-hours news.
- **Origin:** new as a conditioner; the old `dx_overnight_var_share` (0.18) tested it as a signal.
- **Inputs:** `r_on`, `r_id`.
- **Construction:** sum of `lr_on`² / (sum of `lr_on`² + sum of `lr_id`²) over the last 252 sessions, as `rk_ind`.
- **Variants:** 63 sessions; share of absolute returns.
- **Strengthens / weakens:** strengthens the overnight legs of PM7, PM61 and PM73 and overnight-jump drift (PM10); weakens intraday momentum (PM6).

#### C22 · `trade_size_level` — the typical trade, given price and liquidity
- **Thesis:** Larger typical trades point to institutional participation; smaller ones to retail.
- **Origin:** new as a conditioner.
- **Inputs:** `dv`, `trades`, `close`.
- **Construction:** the residual trade size a from PM45 over the last 126 sessions, as `rk`.
- **Variants:** 21 sessions; its change (the G of PM45).
- **Strengthens / weakens:** high values strengthen PM6, PM9 and PM66; low values strengthen attention and lottery effects (PM22, PM57) and the overnight leg of PM7.

#### C23 · `industry_dispersion` — how different the stocks in an industry are
- **Thesis:** In an industry whose members' returns differ widely, firm-specific news dominates and stock selection within the industry pays; in a tight industry the stocks are near-substitutes.
- **Origin:** new.
- **Inputs:** `ret`, `sic2`, `member`.
- **Construction:** the cross-sectional standard deviation of `R(126, 21)` among the industry's members, divided by the universe-wide value; and the number of members.
- **Variants:** dispersion of residual returns; mean pairwise correlation within the industry over 252 sessions.
- **Strengthens / weakens:** high dispersion strengthens residual momentum and anchoring theses; low dispersion strengthens industry-level theses (PM48, PM49) and relative-value ideas (PX-A).

#### C24 · `wml_beta` — how much the stock moves with the momentum crowd
- **Thesis:** A high loading on the winners-minus-losers portfolio means the stock is held by, or trades with, momentum investors.
- **Origin:** new; related to Lou & Polk (2022) (checked).
- **Inputs:** as PM54.
- **Construction:** b_i from PM54, as `rk`.
- **Variants:** loading on the loser leg only; estimated over 63 sessions.
- **Strengthens / weakens:** in crash states (C3, C4 high) a high loading weakens or reverses the stock's momentum signal; in calm states it strengthens it.

#### C25 · `days_since_jump` — how fresh the last big news is
- **Thesis:** Drift is concentrated in the weeks after an information shock; a stock with no recent shock has little to under-react to.
- **Origin:** new; follows from Jiang & Zhu (2017) (checked).
- **Inputs:** `ret`, `sic2`.
- **Construction:** sessions since the last jump day as defined in PM10 (capped at 252), and the sign and size of that jump.
- **Variants:** jumps defined on volume (the event day of PM12); count of jumps in the last 126 sessions.
- **Strengthens / weakens:** recent jumps strengthen PM10, PM12 and short-window trend theses; a long time since the last jump strengthens slow, continuous-information theses (PM11, PM18).

---

## Cross-source ideas

Ideas that came up but need data outside the price card. One line each, for the cross-source agent.

1. **Earnings-day and other-day momentum.** Split the 12-month formation return into announcement windows and all other days (earnings calendar); test each. Run PM12 with true announcement dates.
2. **Momentum by analyst coverage.** Momentum and residual momentum weighted by low coverage relative to size (Hong, Lim & Stein 2000).
3. **Crowding from holdings.** Share of a stock's 13F holders that are momentum chasers, as a stock-level version of comomentum (C4); PM42 by individual against institutional ownership.
4. **Short interest on the loser side.** Losers with high short interest or high days-to-cover as the names that squeeze in rebounds: a condition for PM55 and PM26.
5. **News and no-news momentum.** Formation returns on days with and without news (Chan 2003); media coverage as a momentum amplifier (Hillert, Jacobs & Müller 2014).
6. **Classifying jumps.** PM10 with each jump labelled by news materiality (LLM scores): jumps with material news drift, the rest revert (the old `dx_jev_mat_reversal` at 1 week).
7. **Implied volatility and credit spreads as states** for PM55, in place of realised volatility.
8. **Price momentum beyond fundamental momentum.** PM1 orthogonal to earnings surprises and revisions (Novy-Marx 2015).
9. **Price clusters against economic links.** PM51's peers compared with customer-supplier, text-industry and shared-analyst peers; momentum of peers found by price but by no known link.
10. **Dividend declarations and split announcements.** PM64, PM67 and PM68 dated from the announcement (filings, news) instead of the ex-date or effective date.
11. **IPO facts.** Offer date, lock-up expiry and SPAC flags for PM69.
12. **Real index membership.** Russell reconstitution dates and ranks for PM70.
13. **Tax selling and window dressing by holder type.** PM65 by retail share; PM66 by mutual-fund ownership and fund fiscal year-ends (N-PORT).
14. **The 52-week high with other events.** Earnings surprises, analyst target prices and insider sales when the price is near its high (PM33, PM36).
15. **Insiders at turning points.** Insider buying to confirm turnarounds (PM72) and new lows (PM34); insider selling in blow-off tops (PM22).
16. **Quality behind smooth trends.** PM75 and PM18 conditioned on gross profitability and earnings stability; PM71 against book-to-price.
17. **Attention measures for quiet trends.** PM44 with Wikipedia page views or news counts in place of volume.
18. **Macro sensitivity of statistical factors.** Name the principal components of PM52 by their loadings on rates, oil and the dollar, and time factor momentum by macro regime.

## For another price agent

- **PX-S (short horizon):** returns around the typical IPO lock-up expiry (about 125 sessions after the first bar); the last three sessions before and the first sessions after an ex-dividend date (PM64 variants); reversal of quarter-end winners in the first five sessions of a quarter (PM66's second leg); the day-after reversal of a jump day (PM10 skips it); the 1-4 week bounce after a new 52-week low; PM8, PM9 and PM46 if only their short windows work.
- **PX-R (risk):** growth of share turnover over 12 months against the previous 12; the up-beta minus down-beta of past losers as a crash-risk measure; expected skewness as a condition on momentum (PM57); range tightness (PM40) as a volatility forecast; whether PM13 is only downside beta.
- **PX-A (relative value):** the laggard of a correlation cluster catching up (peer return minus own return over 1-3 months, the mirror of PM51); monthly lead-lag from industry leaders to followers, and from top-half peers to bottom-half stocks; trend divergence between two share classes of one company.

## Open questions and data we lack

1. **Shares outstanding.** Turnover (`to`) needs point-in-time market cap. Its coverage and lag for the 1,000 new names decides whether PM15, PM42, PM43 and C12 run on turnover or on the dollar-volume fallbacks. Free float would be better still.
2. **`trades` history.** Is the number of transactions populated from 2004 for every name, and is its definition stable (odd-lot reporting changed in the 2010s)? PM45 and C22 depend on it.
3. **Universe exit of losers.** The $5 price floor and the dollar-volume cut remove falling stocks from the universe before they delist. A loser that keeps falling leaves the short side. How the backtest treats a position whose stock leaves the universe mid-holding matters for every momentum thesis here, most of all in the bottom half.
4. **Scale of scores over time.** PM55, PM58 and the calendar-gated PM65 and PM66 depend on the score's scale or on days without positions. Does the evaluator re-standardise scores each day, and how does it treat a score that is NaN or zero for most stocks (PM10, PM12, PM40, PM68, PM70)?
5. **Industry-level ideas.** PM48, PM49 and PM74 need `neutral="market+style"`. Is that mode still available for the top 2,000?
6. **Exposure to the plain momentum style.** Many theses are refinements of 12-1 momentum. Reporting each one's exposure to the `mom` style, and its result after removing it, would show what is new.
7. **Industry codes.** Two-digit SIC is coarse and, per the card, taken as of the formation date. A finer and historically dated classification would sharpen `e`, the residual used almost everywhere.
8. **First bar against true listing.** PM69 and C14 need the first bar to be a real listing, not a spin-off, relisting or identifier change, and need `logp` to continue across ticker changes.
9. **History before 2004.** In 2012 a stock has at most 8 years of bars, so PM59's "years 1-10" has fewer years early in the sample and results will improve mechanically later. The pooled distribution in PM58 starts in 2005 and is dominated at first by 2008-2009.
10. **Dividend and split detail.** Declaration and announcement dates, a regular/special flag and the payment frequency would improve PM64, PM67 and PM68.
11. **Closing auction.** Auction volume and imbalance would test PM9's mechanism directly.
12. **VWAP for the new names.** Until tick data is downloaded their VWAP is the daily bar's; PM9 and PM41 should be checked for a break when the source changes.
13. **Sector ETFs.** XLRE (2015) and XLC (2018) changed what XLF, XLK and XLY contain; PM53 and the ETF variants need a dated mapping from `sic2` to sector fund.
14. **Row convention (card against code).** The card says a score for day *t* uses bars to *t* − 1; the panel docstring says row *t* is used for decisions at the close of *t*. Everything here is written as of u = *t* − 1. For these horizons the difference is small, but one convention should be fixed for the implementers.
15. **`gap_cal_days`.** It is on the card for the bars but not in the list of panel arrays. No thesis here needs it.

## Second-pass log

- **Cut (6):** VWAP-to-VWAP 12-1 momentum (plain momentum, nothing new); high-volume-day momentum on residuals (repeat of the old `dx_info_day_momentum`); continuation of extreme weekly returns (equal to 6-1 momentum); momentum of the systematic part of returns (removed by neutralisation); a winter-summer tilt between cyclical and defensive stocks (covered by the old `dx_factor_seasonality`, and the book is beta-neutral); reversal of the other calendar months (unchanged repeat of the old `dx_seasonal_reversal`).
- **Moved to other price agents (5):** turnover-growth trend; cluster laggard catch-up; share-class divergence; ex-dividend-day pattern; IPO lock-up expiry.
- **Turned into conditioners (9):** market nearness to its high; paper gains with momentum; size with momentum; age with momentum; R² with momentum; the rebound convexity of losers; price level; the earnings-season gate; industry dispersion.
- **Merged as variants (about 35),** among them: sector-ETF residual, within-industry z-score and information-ratio momentum into PM1; year-2 momentum and the echo spread into PM5; median momentum into PM11; up- and down-month alpha into PM13; the volume clock into PM15; streaks into PM17; slope × R², time above trend and the efficiency ratio into PM18; the Ulcer index into PM19; the four slow/fast states into PM20; months in the extreme fifth into PM23; trend agreement across horizons into PM28; the lag-return regression into PM29; asymmetric tails into PM26; range position into PM36; fallen angels into PM37; relative-strength-line highs into PM35; rebounds from lows into PM34; the break-even crossing into PM41; up/down volume ratio into PM42; volume trend and range compression into PM44; sector-trend confirmation into PM50; time-series momentum and extreme absolute strength into PM58; the hit rate and recent-against-distant years into PM59; the half-year lag into PM60; December winners and the January rebound of long-term losers into PM65; the month-of-quarter profile into PM66; special dividends into PM67; reversal gated by momentum into PM71; fresh momentum into PM72.
