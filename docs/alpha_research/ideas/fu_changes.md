# Alpha ideas: fundamentals, changes (agent FU-C)

*Ideation only, written before any data was seen and as if at the end of 2023. Focus: growth, surprises, accruals, investment, cost behaviour, fiscal-quarter effects, peer-relative changes, and the items that arrive with the 10-Q. First pass: 143 theses. Second pass: 88 kept as full blocks below, 27 merged into them as variants, 20 dropped, 8 handed to the other fundamentals agents (lists at the end).*

## Surviving theses by type and horizon

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Drift / fundamental momentum | 1 | 0 | 24 | 7 | 32 |
| Reversal / overreaction | 0 | 0 | 4 | 5 | 9 |
| Event-driven (10-Q date, pre-release, fiscal Q4) | 1 | 13 | 4 | 4 | 22 |
| Relative value / peers | 0 | 1 | 2 | 0 | 3 |
| Quality and investment (risk-premium style) | 0 | 0 | 0 | 22 | 22 |
| **Total** | **2** | **14** | **34** | **38** | **88** |

Priorities: 14 A, 47 B, 27 C. The 15 conditioners (FCc1-FCc15) are listed separately after the theses and are not in this table.

## Shared definitions

Every construction below uses these. They are written once so that the blocks stay short.

- **D1 Frame.** One row per company and period end, built with `wide([...])` over `fundamentals.parquet` and `fundamentals_ext.parquet`. `x[k]` is the same company's value k quarters earlier (`lag_join(…, k)`, tolerance 20 days). A formula with a missing input is NaN unless the block says otherwise. The score's availability is `max_avail` over **every** input, lags included. It is laid on the panel with `lay` (panel rule; older than 500 days is NaN). NaN means no position.
- **D2 Dates.** `t_R`: first session on which the quarter's `revenue_q` (else `net_income_q`) is usable; this is the release for about 77% of quarters. `t_Q`: first session on which the quarter's `assets` is usable (the 10-Q or 10-K). `gap = t_Q − t_R` in sessions; 0 when the quarter was not dated by a release.
- **D3 Changes.** `SD4(x) = x − x[4]`. `SD1(x) = x − x[1]`. `G4(x) = ln(x / x[4])` when both are positive, else `(x − x[4]) / max(|x[4]|, 0.01 × assets[4])`; clipped to [−2, 2].
- **D4 Standardised seasonal surprise.** `SUR(y) = SD4(y) / s`, where `s` is the standard deviation of the firm's previous eight values of `SD4(y)` (quarters q−1 … q−8, at least four), floored at 20% of the firm's mean `|SD4(y)|` over those quarters. Clipped to ±6. This is the recipe of `eps_sue`, applied to any quarterly series `y`.
- **D5 Scalers.** `A = assets[4]` for four-quarter changes. `A1 = assets[1]` for one-quarter flows. `AX = assets − op_lease_liab` (the lease liability taken as 0 when missing) removes most of the ASC 842 step in 2019; use `AX` wherever assets are compared across 2019. `mcap` is taken on the panel at the session before the score date.
- **D6 Holding.** `HOLD(v, h)`: v from its first usable session for h sessions, then inactive. `DECAY(v, h)`: v × (1 − age / h). A "state" signal has no holding rule: it stays until the next period replaces it.
- **D7 Exclusions and break guards.** "ex-fin" = SIC 60-67 set to NaN. A change is set to NaN when the two periods it compares straddle 2018-01-01 for `deferred_rev*`, `rpo` and (where the block says) `receivables` (ASC 606); straddle 2019-01-01 for lease items and for raw `assets` / `liabilities` (ASC 842; not needed when `AX` is used); or, for tax items, when either period ends between 2017-10-01 and 2018-12-31 (the 2017 tax act).
- **D8 Sparse signals.** Use `masked_center(x, active, mask)`: ranked among the active names, 0 (middle of the book) for the others in the universe. "0 otherwise" in a block means this.
- **D9 Fiscal quarter.** `FQ` ∈ {1, 2, 3, 4}. `FQ = 4` when the period end is the end of an annual period (a 10-K or 10-KT value in `facts.parquet`); the others are counted back 3, 6 and 9 months.
- **D10 Peer set `KNN(i)`.** Rebuilt every 30 June from panel values on that day, used July to June. Candidates: universe members with the same 2-digit SIC (same 1-digit SIC if fewer than 20), other share classes of the same company excluded. Features: ln(`mcap`), `revenue_ttm / assets`, `gross_profit_ttm / revenue_ttm` (`op_income_ttm / revenue_ttm` if missing), `rnd_ttm / revenue_ttm` (0 if missing), `capex_ttm / assets`, four-quarter log growth of `revenue_ttm`. Winsorise at 1/99%, z-score within the candidate pool, Euclidean distance, 15 nearest. A **peer statistic** at session t is the median, over peers whose value is already usable at t, of the peer's value for the **same calendar quarter** (period ends within ±45 days); at least 5 peers required.
- **D11 Expected next release `E_R`.** The `t_R` of the same fiscal quarter one year earlier plus 364 calendar days, rolled forward to a session; if missing, the last `t_R` plus 91 days. The **pre-release window w** is the set of sessions from `E_R − w` until the new quarter's `t_R` is observed (at most `E_R + 10`). Because the position is held into the close before `t_R`, the window includes the reaction to the release. Outside the window the score is 0 (D8).
- **D12 Output.** Blocks give the raw score. The platform applies the rank or z transform and the neutralisation. Winsorise at 1/99% cross-sectionally before a z transform. High score = expected to outperform.
- **A note on "against peers".** The portfolio is already industry-neutral on 2-digit SIC, so subtracting an industry mean adds nothing. Peer-relative theses here always do more: they align on the calendar quarter, scale by the dispersion among peers, or use `KNN` peers.
- **Origin marks.** *checked* = the paper was found by web search in this session (title, authors, journal and main finding confirmed from abstracts or citing sources). *from memory* = not searched.

---

## A. Fundamental momentum, growth and surprises

#### FC1 · `growth_accel_sur` — acceleration of growth, scaled by its own history
- **Thesis:** Investors anchor on the level of growth. A change in the growth rate is taken in slowly, so acceleration is followed by drift.
- **Origin:** adapted from old `dx_fund_accel` and He and Narayanamoorthy (2020), "Earnings acceleration and stock returns" (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q` (usable at `t_R`); `gross_profit_q`, `op_income_q`, `cfo_q`, `assets` (at `t_Q`).
- **Construction:** For revenue: `acc = G4(revenue_q) − G4(revenue_q)[1]`. For a profit line x: `g = SD4(x) / A`, `acc = g − g[1]`. Score = `acc / sd`, where `sd` is the standard deviation of `acc` over quarters q−1 … q−8 (at least 4), floored as in D4; clip ±6. `HOLD(score, 60)` from the availability date.
- **Variants:** (a) revenue, dated `t_R`; (b) gross profit; (c) operating income; (d) mean of the centred ranks of a-c, dated by the latest; (e) operating cash flow; (f) a three-year seasonal norm: `ln(rev/rev[1])` minus the mean of the same fiscal quarter's sequential change over the previous three years, standardised the same way. Expect (a) and (d) strongest: revenue is dated earliest and is the least noisy.
- **Predictions:** positive. Stronger in ranks 1,001-2,000, in the first 20 sessions, and when growth is positive in both quarters. Doubt it if the sign differs between the revenue and operating-income variants, or if (e) is the only one that works.
- **Closest known factor / old idea:** post-earnings drift; `dx_fund_accel` (0.74) used net income over market cap. New: revenue and operating lines, scaled by the firm's own history of acceleration.
- **Priority:** A. The old version worked on a noisier line; this is the natural extension.

#### FC2 · `op_margin_sur` — standardised change in operating margin
- **Thesis:** Margin changes reflect pricing power and cost structure and persist longer than the market assumes. The old gross-margin test was weak, but gross profit is tagged by under 60% of firms and defined unevenly; operating margin covers 75% and includes cost discipline.
- **Origin:** new construction of a known idea.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `op_income_q`, `revenue_q`, `dna_q` (all at `t_Q`).
- **Construction:** `m = op_income_q / revenue_q` if `revenue_q > 0`, clipped to [−2, 1]. Score = `SUR(m)`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) operating margin; (b) margin before depreciation, `(op_income_q + dna_q) / revenue_q`; (c) incremental margin `SD4(op_income_q) / SD4(revenue_q)`, only when `|SD4(revenue_q)| > 2%` of `revenue_q[4]`, signed by the direction of revenue; (d) hold 20 / 60 / 120. Expect (a).
- **Predictions:** positive. Stronger when `revenue_sue ≥ 0` and in smaller firms. Doubt it if its correlation with `eps_sue` is above 0.8 and nothing is left after controlling for it, or if the sign flips between h = 20 and h = 120.
- **Closest known factor / old idea:** `dx_gm_surprise` (0.25), `droa` (−0.11). Different line, wider coverage, own-history scaling.
- **Priority:** B. Plausible, but the two nearest old ideas were weak.

#### FC3 · `fund_breadth` — how many line items improve together
- **Thesis:** Improvement across many independent lines is harder to manufacture and lasts longer than a large change in one line. The market reacts mostly to headline EPS.
- **Origin:** new; related to the change signals in Piotroski (2000) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q`, `net_income_q` (`t_R`); `gross_profit_q`, `op_income_q`, `cfo_q`, `sga_q`, `receivables`, `inventory`, `assets` (`t_Q`).
- **Construction:** Ten yes/no signals per quarter (1 = improved, 0 = not, NaN if an input is missing): (1) `G4(revenue_q) > 0`; (2) `SD4(gross_profit_q / revenue_q) > 0`; (3) `SD4(op_income_q / revenue_q) > 0`; (4) `SD4(net_income_q) / A > 0`; (5) `SD4(cfo_q) / A > 0`; (6) `SD4(revenue_q / assets[1]) > 0`; (7) `SD4(sga_q / revenue_q) < 0`; (8) `G4(receivables) < G4(revenue_q)`; (9) `G4(inventory) < G4(revenue_q)`; (10) `cfo_q > net_income_q`. Score = (share of available signals equal to 1) − 0.5; at least 6 available. Dated `t_Q`. State signal.
- **Variants:** (a) as above; (b) the change in the score from the previous quarter; (c) the five income-statement signals only (1-4, 7); (d) the mean score of the last four quarters. Expect (a).
- **Predictions:** positive, lasting 1-6 months. Stronger in the smaller half. Doubt it if it adds nothing to FC1 and FC2, or if it is only a proxy for the level of profitability.
- **Closest known factor / old idea:** Piotroski's F-score (a level composite, FU-Q). This is all changes, quarterly and point in time.
- **Priority:** A. Breadth is a direct question in the brief and is cheap to build.

#### FC4 · `rev_margin_concord` — revenue and margin agree
- **Thesis:** Earnings growth backed by both higher revenue and a wider margin persists. Growth from cost cuts on flat revenue, or revenue growth with a shrinking margin, fades.
- **Origin:** adapted from Ertimur, Livnat and Martikainen (2003) and Jegadeesh and Livnat (2006), "Revenue surprises and stock returns" (both from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_sue` (`t_R`); `op_income_q`, `revenue_q` (`t_Q`).
- **Construction:** `r = clip(revenue_sue, ±3) / 3`; `m = clip(SUR(op_income_q / revenue_q), ±3) / 3`. Score = `min(r, m)` if both > 0; `max(r, m)` if both < 0; 0 otherwise. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) release-dated: `eps_sue` in place of the margin surprise, dated `t_R`; (c) "profitless growth" leg only: −1 when `r > 1/3` and `m < −1/3`; (d) "cost-cut beat" leg only: −1 when `m > 1/3` and `r < −1/3`. Expect (a).
- **Predictions:** positive for (a) and (b); (c) and (d) are expected to underperform the both-positive group over 3-6 months. Doubt it if the both-positive group does no better than high `eps_sue` alone.
- **Closest known factor / old idea:** `sue_rev` (0.63); the old `ea_rev_eps_concord` used consensus. This uses XBRL only and the margin surprise from the 10-Q.
- **Priority:** B.

#### FC5 · `seq_turn` — the sequential trend turns before the year-on-year number
- **Thesis:** Headlines and screens use year-on-year growth. Seasonally adjusted sequential growth turns first. When it has turned for two quarters while year-on-year growth still has the old sign, the coming year-on-year prints will improve (or worsen) almost mechanically.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q` (`t_R`); `op_income_q`, `assets` (`t_Q`).
- **Construction:** `g = G4(revenue_q)`; `s = g − g[1]` (seasonally adjusted sequential change). Turn-up: `g < 0`, `s > 0` and `s[1] > 0`. Turn-down: `g > 0`, `s < 0` and `s[1] < 0`. Score = `s + s[1]` in either state, 0 otherwise. `HOLD(score, 60)`.
- **Variants:** (a) revenue, two quarters; (b) revenue, one quarter (`s[1]` not required); (c) operating income, with `g = SD4(op_income_q) / A`; (d) turn-up only. Expect (a).
- **Predictions:** positive. Stronger in cyclical industries (SIC 10-39) and when the trailing 12-month return still has the sign of `g`. Doubt it if it is no better than FC1 without the condition.
- **Closest known factor / old idea:** FC1; `dx_fund_accel`. New: acceleration only where it contradicts the level, sustained two quarters.
- **Priority:** B.

#### FC6 · `sue_streak` — runs of same-sign surprises
- **Thesis:** Investors under-react to a run of surprises with the same sign, as if a reversal were due. Drift is strong when the latest surprise extends a run and negligible when it ends one.
- **Origin:** Loh and Warachka (2012), "Streaks in earnings surprises and the cross-section of stock returns", Management Science (checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue`, `revenue_q`, `op_income_q` (history; latest at `t_R`).
- **Construction:** `L` = number of consecutive quarters ending now whose `eps_sue` has the sign of the current one (a missing quarter breaks the run; cap 8). Score = `sign(eps_sue) × min(L, 6) / 6 × min(|eps_sue|, 3) / 3`. `HOLD(score, 60)` from `t_R`.
- **Variants:** (a) as above; (b) sign × L only; (c) the run in `revenue_sue`; (d) the minimum of the EPS run and the revenue run; (e) consistency: the share of the last 8 quarters with `SD4(revenue_q) > 0` and `SD4(op_income_q) > 0`, minus 0.5 (Alwathainani 2009, from memory). Expect (a) or (d).
- **Predictions:** positive. Drift concentrated in `L ≥ 2`; near zero for `L = 1`. Doubt it if names with `L = 1` drift as much as names with `L ≥ 3` at equal `|eps_sue|`.
- **Closest known factor / old idea:** post-earnings drift; `sue` (0.24). The run is the part the paper says carries about half the drift.
- **Priority:** A. A clear, published refinement of a signal that was weak here in plain form.

#### FC7 · `streak_break` — the first surprise against a long run
- **Thesis:** After four or more same-sign surprises, investors have come to expect the run. Two readings compete: the break is dismissed as noise (no drift, as Loh and Warachka find), or it forces a slow re-rating in the direction of the break.
- **Origin:** new test built on Loh and Warachka (2012) (checked) and the regime-shift model of Barberis, Shleifer and Vishny (1998) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `eps_sue` history (`t_R`).
- **Construction:** Event at `t_R` when `sign(eps_sue) ≠ sign(eps_sue[1])` and the run that ended had length `L_prev ≥ 4`. Score = `sign(eps_sue) × min(L_prev, 8) / 8`, `HOLD(score, 40)`, 0 otherwise.
- **Variants:** `L_prev ≥ 3 / 4 / 6`; the run in `revenue_sue`; require `|eps_sue| > 1`.
- **Predictions:** sign of the break (negative after a positive run ends). Stronger when a positive run ends at a firm with high trailing revenue growth. Doubt it if the result is zero (the paper's reading) or opposite.
- **Closest known factor / old idea:** post-earnings drift. This isolates the cases the streak paper says do not drift.
- **Priority:** C. A test of two readings; the published evidence points to zero.

#### FC8 · `profit_trend` — the slope of profitability over eight quarters
- **Thesis:** The trend of profitability over two years predicts returns beyond its level and beyond the latest surprise, and predicts the next surprises.
- **Origin:** Akbas, Jiang and Koch (2017), "The trend in firm profitability and the cross-section of stock returns", The Accounting Review (checked); Huang, Zhang, Zhou and Zhu, "Twin momentum: fundamental trends matter" (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `gross_profit_q`, `op_income_q`, `cfo_q`, `net_income_q`, `assets`, `equity` (`t_Q`).
- **Construction:** `y_k = gross_profit_q / assets[1]` for the last 8 quarters (all 8 required). Regress `y` on a time index 1…8 and three quarter-of-year dummies. Score = the slope on the time index. Dated `t_Q` of the latest quarter. State signal.
- **Variants:** (a) gross profit (the paper); (b) operating income, which covers more firms; (c) gross profit where tagged, else operating income, each ranked within its own group; (d) 12 quarters; (e) twin-momentum style: for each of `net_income_q / equity[1]`, `net_income_q / assets[1]`, `cfo_q / assets[1]`, `op_income_q / assets[1]`, take the mean of the last 2 quarters minus the mean of the last 8, rank each cross-sectionally and average. Expect (c) or (e).
- **Predictions:** positive, slow decay (the paper reports about eight quarters). Stronger in the smaller half. Doubt it if nothing is left after controlling for the level of profitability and FC3.
- **Closest known factor / old idea:** `droa` (−0.11), `gross_prof` (0.55). A fitted two-year slope with seasonal dummies, not one year-on-year change.
- **Priority:** A. Published, slow and distinct from the level factors.

#### FC9 · `d_asset_turnover` — change in asset turnover
- **Thesis:** In the DuPont split, a change in asset turnover predicts future profitability and returns; a change in margin does not. Turnover gains reflect better use of assets and are hard for competitors to see.
- **Origin:** Soliman (2008), "The use of DuPont analysis by market participants", The Accounting Review (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `revenue_ttm`, `assets`, `op_lease_liab`, `cash`, `st_investments`, `ppe`, `op_income_ttm` (`t_Q`).
- **Construction:** `OA = AX − cash − st_investments` (short-term investments 0 if missing). `ATO = revenue_ttm / ((OA + OA[4]) / 2)`. Score = `ATO − ATO[4]`. ex-fin.
- **Variants:** (a) operating-asset turnover; (b) total-asset turnover with `AX`; (c) `revenue_ttm / ppe` for SIC 20-39 (ASC 842 guard on `ppe`); (d) log change; (e) the margin leg `SD4(op_income_ttm / revenue_ttm)`, kept to confirm the asymmetry. Expect (a).
- **Predictions:** positive; the turnover leg stronger than the margin leg. Stronger in asset-heavy industries. Doubt it if it is only minus asset growth (nothing left after residualising on `G4(AX)`).
- **Closest known factor / old idea:** investment / `asset_growth` (−0.14). The numerator is what differs.
- **Priority:** B.

#### FC10 · `cash_vs_accrual_growth` — earnings growth split into its cash part and its accrual part
- **Thesis:** Sloan's result, applied to changes. The change in earnings is the change in cash flow plus the change in accruals. The cash part persists and the accrual part reverses, but the release prices the total, because cash flow is not known until the 10-Q.
- **Origin:** new application of Sloan (1996); related to Collins and Hribar (2000) and Livnat and Santicchia (2006) (all from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `net_income_q` (`t_R`); `cfo_q`, `capex_q`, `assets` (`t_Q`).
- **Construction:** `y = (2 × cfo_q − net_income_q) / A1`, which is cash earnings minus accruals. Score = `SUR(y)`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) accrual-driven growth only: `−SUR((net_income_q − cfo_q) / A1)` for firms with `SD4(net_income_q) > 0`, 0 otherwise; (c) TTM version: four-quarter change of `(2 × cfo_ttm − net_income_ttm) / A`; (d) free cash flow (`cfo_q − capex_q`) in place of `cfo_q`. Expect (b) to be cleanest, (a) broadest.
- **Predictions:** positive. Stronger when `gap ≥ 2`. Doubt it if it is indistinguishable from the old cash-flow surprise.
- **Closest known factor / old idea:** `accruals` (0.92), `dx_cfo_surprise_10q` (0.97). New: the difference between the two changes, so a quarter with strong earnings and weak cash scores low even if cash flow rose.
- **Priority:** A. It combines the two best pure statement ideas of the old library.

#### FC11 · `rev_sue_loss_firms` — revenue surprise where earnings say little
- **Thesis:** For loss-making and R&D-heavy firms EPS is a poor measure of progress. Revenue is the news, and it drifts.
- **Origin:** adapted from Jegadeesh and Livnat (2006) and Kama (2009) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_sue`, `eps_sue` (`t_R`); `net_income_ttm`, `rnd_ttm`, `revenue_ttm` (panel, from an earlier `t_Q`).
- **Construction:** Active if `net_income_ttm < 0` or `rnd_ttm / revenue_ttm > 0.10` on the panel at `t_R − 1`. Score = `clip(revenue_sue, ±4)` where active, 0 otherwise. `HOLD(score, 60)`.
- **Variants:** (a) as above; (b) loss firms only; (c) continuous: `revenue_sue ×` the cross-sectional rank of R&D intensity; (d) the complement: `eps_sue` in profitable firms with low R&D; (e) `revenue_sue` residualised on `eps_sue` (`cs_resid`), all firms. Expect (a).
- **Predictions:** positive, and larger per unit of surprise than in the complement set. Doubt it if the active and inactive sets drift alike.
- **Closest known factor / old idea:** `sue_rev` (0.63). The conditioning set is new, and the wider universe adds many such firms.
- **Priority:** B.

#### FC12 · `expected_sue_next` — the predictable part of the next surprise
- **Thesis:** Seasonal earnings changes are positively autocorrelated at lags one to three and negatively at lag four. Prices behave as if the next change were unpredictable, so the predictable part is earned around the next release.
- **Origin:** Bernard and Thomas (1990) (from memory); the daily pre-release implementation is ours.
- **Type · horizon:** event · weeks
- **Inputs:** `eps_sue` history (`t_R`); `E_R` (D11).
- **Construction:** With each `eps_sue` clipped to ±3: `F = 0.35 × sue + 0.20 × sue[1] + 0.10 × sue[2] − 0.25 × sue[3]` (weights fixed in advance, close to the paper's autocorrelations). Score = `F` in the pre-release window w = 15, 0 otherwise.
- **Variants:** (a) w = 15; (b) w = 5; (c) w = 30; (d) weights from an expanding pooled regression of `eps_sue` on its four lags, re-estimated each 31 December on data usable by then; (e) the lag-four term alone; (f) `revenue_sue`. Expect (a).
- **Predictions:** positive, concentrated in the three sessions around the release. Stronger in the smaller half. Doubt it if the return is spread evenly over the window (then it is ordinary drift) or if it is zero in both sub-periods.
- **Closest known factor / old idea:** post-earnings drift. This is the anticipation leg only and is zero outside the window.
- **Priority:** A. It turns a slow signal into a short event window with exact dates.

#### FC13 · `comp_difficulty` — easy and tough comparisons
- **Thesis:** Next quarter's year-on-year growth is measured against the year-ago quarter. If that base quarter was a one-off spike or dip relative to its neighbours, the next print will look weak or strong for no new reason, and headline readers do not fully adjust.
- **Origin:** new; related to the lag-four term in Bernard and Thomas (1990).
- **Type · horizon:** event · weeks
- **Inputs:** `revenue_q`, `net_income_q`, `assets` (history, all long known).
- **Construction:** The base for the coming quarter is quarter q−3. `B = G4(revenue_q)[3] − (G4(revenue_q)[2] + G4(revenue_q)[4]) / 2`: the base quarter's growth relative to the quarters either side. Score = `−B` in the pre-release window w = 20, 0 otherwise.
- **Variants:** (a) revenue; (b) net income: `SD4(net_income_q) / A` in place of `G4`; (c) w = 10 / 20 / 40; (d) held from `t_R` of the current quarter to the next `t_R`. Expect (a).
- **Predictions:** positive (an easy comparison helps). Concentrated at the release. Doubt it if there is no concentration around the release.
- **Closest known factor / old idea:** FC12's lag-four term; `dx_ea_seasonality` (0.17). This is a one-off blip in the base, not a recurring seasonal pattern.
- **Priority:** B.

#### FC14 · `opinc_sur_10q` — the operating surprise, once the 10-Q shows it
- **Thesis:** A bottom-line surprise mixes lasting operating earnings with one-off items. The operating-income surprise is the lasting part and should carry the drift.
- **Origin:** new construction.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `op_income_q`, `pretax_income_q`, `dna_q`, `assets` (`t_Q`); `eps_sue` (`t_R`).
- **Construction:** Score = `SUR(op_income_q / A1)`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) operating income; (b) pretax income; (c) operating income plus `dna_q`; (d) variant (a) residualised each session on `eps_sue` across firms whose `t_Q` fell in the last 63 sessions (`cs_resid`). Expect (d) to show what the 10-Q adds and (a) to be strongest outright.
- **Predictions:** positive. Doubt it if (d) is flat.
- **Closest known factor / old idea:** `sue` (0.24); `dx_tax_surprise` (0.88) showed that lines other than EPS carry information.
- **Priority:** B.

#### FC15 · `nonop_gap` — the earnings change that did not come from operations
- **Thesis:** The part of the change in net income not explained by operating income (gains, other income, tax, minority interests) is transitory, yet the release-day reaction prices the total.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `net_income_q` (`t_R`); `op_income_q`, `tax_expense_q`, `pretax_income_q`, `assets` (`t_Q`).
- **Construction:** `k = 0.75` for periods ending before 2018, 0.79 after. `gap = (SD4(net_income_q) − k × SD4(op_income_q)) / A`. Score = `−gap / sd`, with `sd` the standard deviation of the firm's previous 8 values of `gap` (at least 4, floored as in D4), clipped ±6. `HOLD(score, 60)` from `t_Q`. ex-fin.
- **Variants:** (a) fixed `k`; (b) firm-specific `k` = 1 − the median of `tax_expense_q / pretax_income_q` over the previous 8 quarters, bounded to [0.6, 1]; (c) only when `|SD4(net_income_q)| / A > 0.5%`; (d) positive gaps only. Expect (a).
- **Predictions:** positive for the score: a non-operating gain fades, a non-operating loss rebounds. Doubt it if the effect exists only on one side.
- **Closest known factor / old idea:** `dx_nongaap_gap` (0.40) needed consensus actuals. This is GAAP only.
- **Priority:** B.

#### FC16 · `etr_driven_change` — earnings growth from a lower tax rate
- **Thesis:** Under interim reporting rules each quarter's tax rate is the firm's estimate of its annual rate. A lower rate in fiscal Q1 is management's forecast for the year and persists; investors underweight it. Revisions in later quarters are transitory.
- **Origin:** Schmidt (2006), "The persistence, forecasting, and valuation implications of the tax change component of earnings", The Accounting Review (checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `tax_expense_q`, `pretax_income_q`, `assets` (`t_Q`); `FQ` (D9).
- **Construction:** `ETR = tax_expense_q / pretax_income_q` if `pretax_income_q > 0` and the ratio is in [0, 0.6], else NaN. `tc = −(ETR − ETR[4]) × pretax_income_q / A` (earnings gained from the lower rate). Tax-act guard (D7). Variant (a) score = `tc` when `FQ = 1`, 0 otherwise. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) fiscal Q1 only, positive sign; (b) within-year revisions: `−(ETR − ETR[1]) × pretax_income_q / A` for `FQ` 2-4, entered with a **negative** sign (fade); (c) all quarters, `−tc` (the "low quality" reading); (d) reversion: `−(median of ETR over q−1 … q−12 − ETR) × pretax_income_q / A`. Expect (a) positive; (b) and (c) are uncertain.
- **Predictions:** (a) positive. Doubt it if (a) is negative, or if (a) and (c) work with the same sign, which would contradict the fiscal-quarter split.
- **Closest known factor / old idea:** `dx_tax_surprise` (0.88) used tax expense as a second earnings signal. This uses the rate and splits by fiscal quarter.
- **Priority:** B.

#### FC17 · `cash_tax_growth` — growth in taxes actually paid
- **Thesis:** Taxable income is harder to inflate than book income. Cash taxes growing faster than book tax expense signals real profit growth.
- **Origin:** adapted from Lev and Nissim (2004), "Taxable income, future earnings, and equity values" (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `taxes_paid_ttm`, `tax_expense_ttm`, `tax_current_ttm`, `pretax_income_ttm`, `assets` (mostly 10-K; `t_Q`).
- **Construction:** Score = `(SD4(taxes_paid_ttm) − SD4(tax_expense_ttm)) / A`. Tax-act guard (D7): NaN when either TTM window ends between 2017-10-01 and 2018-12-31. Yearly steps for firms that report these annually. State signal.
- **Variants:** (a) as above; (b) `SD4(taxes_paid_ttm) / A` alone; (c) `tax_current_ttm` in place of cash paid; (d) only firms with `pretax_income_ttm > 0` in both years. Expect (a).
- **Predictions:** positive. Doubt it if negative (tax paid acting only as a cash drain).
- **Closest known factor / old idea:** `dx_tax_surprise` (0.88), `dx_btd_quality` (0.34, a level). This is a change in cash tax.
- **Priority:** B.

#### FC18 · `lt_signal_composite` — the classic fundamental signals, quarterly and point in time
- **Thesis:** Analysts' rules of thumb (inventory and receivables against sales, gross margin against sales, SG&A against sales) predict earnings changes, and prices take them in slowly.
- **Origin:** Lev and Thiagarajan (1993); Abarbanell and Bushee (1998) (both from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `revenue_q`, `gross_profit_q`, `sga_q`, `inventory`, `receivables`, `capex_ttm` (`t_Q`).
- **Construction:** Each signal signed so that positive is good: `INV = G4(revenue_q) − G4(inventory)`; `AR = G4(revenue_q) − G4(receivables)`; `GM = G4(gross_profit_q) − G4(revenue_q)`; `SGA = G4(revenue_q) − G4(sga_q)`. Score = mean of the centred cross-sectional ranks of the available signals (at least 3). State signal at `t_Q`.
- **Variants:** (a) four signals; (b) TTM flows in place of quarterly; (c) add `CAPX = G4(capex_ttm)` minus the `KNN` median of the same; (d) each signal alone, to learn which matter. Expect (b).
- **Predictions:** positive, 3-6 months. The papers found inventory, gross margin and SG&A to matter most. Doubt it if the composite is no better than its best single signal.
- **Closest known factor / old idea:** `dx_dso_shock` (0.58) is the receivables leg; `dx_gm_surprise` (0.25) is close to the margin leg.
- **Priority:** B.

#### FC19 · `two_year_stack_gap` — rebounds that only undo last year's move
- **Thesis:** A jump in year-on-year growth that merely offsets a slump a year earlier (or the reverse) is a base effect: the level is only back where it was. The market treats it like any other acceleration.
- **Origin:** new (the practitioner's "two-year stack").
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `revenue_q` (`t_R`); `op_income_q`, `assets` (`t_Q`).
- **Construction:** `g = G4(revenue_q)`; `d_now = g − g[4]`; `d_prev = g[4] − g[8]`. If `d_now` and `d_prev` have opposite signs, `offset = min(|d_now|, |d_prev|)` and score = `−sign(d_now) × offset`; otherwise 0. `HOLD(score, 60)` from `t_R`.
- **Variants:** (a) revenue; (b) operating income, with `g = SD4(op_income_q) / A`; (c) without the offset condition: `−d_now` (minus the four-quarter change in growth); (d) the complement: `d_now` where `d_prev` has the same sign (a change that builds on last year's). Expect (a); (d) should have the sign of FC1.
- **Predictions:** positive for (a): base-effect rebounds fade and base-effect slumps recover. Doubt it if rebounds drift like any acceleration.
- **Closest known factor / old idea:** FC1 with the opposite sign on a subset. The two together show whether acceleration is information or base effect.
- **Priority:** B.

#### FC20 · `fund_mom_unpriced` — improvement that the price has not followed
- **Thesis:** Price momentum and fundamental momentum overlap. The part of fundamental improvement not yet matched by the price is where the under-reaction is.
- **Origin:** adapted from Novy-Marx (2015), "Fundamentally, momentum is fundamental momentum" (from memory) and Huang, Zhang, Zhou and Zhu (checked).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue` (`t_R`); the scores of FC2 and FC8(c) (`t_Q`); daily returns from the price card.
- **Construction:** `F` = mean of the centred cross-sectional ranks of `eps_sue`, `revenue_sue`, FC2 and FC8(c) (at least 2 available). `R` = total return over sessions t−126 … t−1. Score = `cs_resid(F, R, mask)` each session.
- **Variants:** (a) `R` over 126 sessions; (b) 63; (c) 252 skipping the last 21; (d) rank difference `rank(F) − rank(R)` instead of the residual. Expect (a).
- **Predictions:** positive. Stronger in the smaller half. Doubt it if the residual earns nothing while the part of `F` explained by `R` does: then prices lead fundamentals and there is nothing to add.
- **Closest known factor / old idea:** price momentum and post-earnings drift. This is the disagreement between them.
- **Priority:** B.

#### FC21 · `sue_x_persistence` — the surprise weighted by how persistent the firm's surprises are
- **Thesis:** Drift depends on the size of a surprise and on how much of it persists. Firms with stable earnings have more persistent surprises and more drift.
- **Origin:** Cao and Narayanamoorthy (2012), "Earnings volatility, post-earnings announcement drift, and trading frictions", Journal of Accounting Research (checked); Narayanamoorthy (2006) for losses (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `eps_sue`, `net_income_q` history (`t_R`); `assets`.
- **Construction:** `ρ` = first-order autocorrelation of `SD4(net_income_q) / A` over quarters q−1 … q−16 (at least 10). `ρ* = clip(0.5 × ρ + 0.175, 0, 0.8)`. Score = `clip(eps_sue, ±4) × ρ*`. `HOLD(score, 60)` from `t_R`.
- **Variants:** (a) own autocorrelation; (b) `clip(eps_sue, ±4) × (1 − r)`, `r` the cross-sectional rank (0-1) of the standard deviation of `SD4(net_income_q) / A` over 8 quarters; (c) (a) with the weight halved when `net_income_q < 0`; (d) loss firms only, to see whether "narrowing losses" drift at all. Expect (b), which is the paper's variable.
- **Predictions:** positive; more drift per unit of surprise in the high-persistence third. Doubt it if the weight adds nothing over plain `eps_sue`.
- **Closest known factor / old idea:** `sue` (0.24).
- **Priority:** B.

#### FC22 · `profit_crossing` — the first profit after a run of losses, and the reverse
- **Thesis:** Investors under-react to loss and profit announcements. The first profit after a run of losses also changes who can own the stock: profitability screens, mandates and index rules that require positive trailing GAAP earnings.
- **Origin:** adapted from Balakrishnan, Bartov and Faurel (2010), "Post loss/profit announcement drift", Journal of Accounting and Economics (checked). The crossing event is ours.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `net_income_q` (`t_R`); `net_income_ttm`, `op_income_ttm`, `cfo_ttm`, `capex_ttm`, `assets` (`t_Q`).
- **Construction:** Up-event at `t_R` if `net_income_q > 0` and the previous four quarters were all negative. Down-event if `net_income_q < 0` and the previous four were all positive. Score = `±min(|net_income_q| / A1 / 0.01, 1)`, `HOLD(score, 120)`, 0 otherwise.
- **Variants:** (a) quarterly net income; (b) `net_income_ttm` crossing zero with the latest quarter also positive (dated `t_Q`; this mirrors the usual index rule); (c) `op_income_ttm` crossing zero; (d) `cfo_ttm − capex_ttm` crossing zero; (e) the paper's level signal: `net_income_q / A1`, extreme deciles only, held 120 sessions. Expect (b) and (a).
- **Predictions:** positive. Up-crossings strongest in mid caps; down-crossings negative. Doubt it if up-crossings reverse within 60 sessions.
- **Closest known factor / old idea:** post-earnings drift; profitability. The change of sign as an event is new here.
- **Priority:** A. Checked literature, a flow mechanism, and many more such firms in the wider universe.

#### FC23 · `earnings_peak_proximity` — distance of trailing fundamentals from their own record
- **Thesis:** An anchoring analogue of the 52-week high. When trailing revenue or operating income sets a record, forecasts are slow to move above the old peak.
- **Origin:** new; the price analogue is George and Hwang (2004) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `revenue_ttm`, `op_income_ttm`, `shares_wavg`, `assets` (`t_Q`); split factors from the price card.
- **Construction:** `v = revenue_ttm / shares_wavg`, shares adjusted to today's basis with the split factors. `peak` = the maximum of `v` over the previous 20 quarters (at least 8), the current quarter excluded. Score = `clip(v / peak − 1, −1, 0.5)`. State signal.
- **Variants:** (a) revenue per share; (b) operating income: `(op_income_ttm − its previous 20-quarter peak) / A`; (c) the number of the last 8 quarters in which `op_income_ttm` set a 20-quarter high; (d) break-out event: a new 20-quarter high after at least 8 quarters below the old one, `HOLD(1, 120)`. Expect (d).
- **Predictions:** positive. Doubt it if nothing is left after residualising on the 12-month return.
- **Closest known factor / old idea:** price momentum, 52-week high. A fundamental anchor instead of a price anchor.
- **Priority:** B.

#### FC24 · `growth_torpedo` — fast growth that starts to slow
- **Thesis:** Growth stocks are priced for continued growth and react asymmetrically to disappointment. Deceleration is the first evidence, and the re-rating takes several quarters as growth investors leave.
- **Origin:** adapted from Skinner and Sloan (2002) and Lakonishok, Shleifer and Vishny (1994) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q` (`t_R`); `revenue_ttm`, `mcap` (panel).
- **Construction:** `H` = cross-sectional rank (0-1) on the panel of `ln(revenue_ttm / revenue_ttm[8])`. `dec = G4(revenue_q) − mean(G4(revenue_q)[1…4])`. Score = `H × dec`. `HOLD(score, 60)` from `t_R`.
- **Variants:** (a) as above; (b) `H` = rank of `mcap / revenue_ttm`; (c) decelerations only (`dec < 0`); (d) `HOLD` 120; (e) `−H` alone, the plain extrapolation factor, for reference. Expect (c).
- **Predictions:** positive for the score: deceleration at high `H` is followed by underperformance. The effect of `dec < 0` should rise with `H`. Doubt it if deceleration matters equally at low `H`.
- **Closest known factor / old idea:** FC1; value against growth. The interaction is what is new.
- **Priority:** B.

#### FC25 · `margin_overextension` — margins far above the firm's norm
- **Thesis:** Competition and cost catch-up pull margins back to the firm's norm. Investors extrapolate peak margins.
- **Origin:** adapted from the mean-reversion literature on profitability, e.g. Nissim and Penman (2001) (from memory).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `op_income_ttm`, `revenue_ttm`, `gross_profit_ttm` (`t_Q`).
- **Construction:** `m = clip(op_income_ttm / revenue_ttm, −1, 1)` for `revenue_ttm > 0`. `z = (m − mean of m over q−4 … q−19) / (standard deviation over the same)` (at least 8 quarters). Score = `−z`. State signal.
- **Variants:** (a) 16 quarters; (b) 12 quarters; (c) gross margin; (d) the firm's `m` minus the `KNN` median `m`, z-scored on its own history; (e) only `|z| > 1`. Expect (a).
- **Predictions:** positive at 6-12 months. Over the first one to three months the opposite sign is likely (FC2's drift), so the decay curve should change sign. Doubt it if it never turns positive.
- **Closest known factor / old idea:** profitability (opposite sign on a change). `dx_moat_persistence` (0.36) asked which margins persist.
- **Priority:** C. Opposes a drift signal at short lags; long-horizon only.

#### FC26 · `net_margin_sue_release` — the net-margin surprise in the first days after the release
- **Thesis:** In our data the release dates only revenue, net income and EPS. The net-margin change is the one profitability signal usable in the first days, when the drift per day is largest.
- **Origin:** new construction.
- **Type · horizon:** drift · days
- **Inputs:** `net_income_q`, `revenue_q`, `eps_sue`, `revenue_sue` (`t_R`).
- **Construction:** `nm = clip(net_income_q / revenue_q, −1, 1)` for `revenue_q > 0`. Score = `DECAY(SUR(nm), 10)` from `t_R`, only for quarters with `gap ≥ 1`; 0 otherwise.
- **Variants:** (a) decay 10; (b) 5; (c) 20; (d) the mean rank of `SUR(nm)`, `revenue_sue` and `eps_sue`; (e) starting at `t_R + 1`, to separate the reaction from the drift. Expect (d).
- **Predictions:** positive, most of it in five sessions. Stronger in the smaller half. Doubt it if nothing is left in (e).
- **Closest known factor / old idea:** `sue` (0.24, held 1-3 months). A different numerator and a short decay.
- **Priority:** B.

#### FC27 · `rev_sue_x_recurring` — revenue surprise where revenue recurs
- **Thesis:** A revenue surprise at a firm with contracted, recurring revenue persists; at a transactional firm it is noisier. The market does not separate them fully.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_sue` (`t_R`); `deferred_rev_cur` (else `deferred_rev`), `rpo`, `revenue_ttm` (panel).
- **Construction:** `rec = deferred_rev_cur / revenue_ttm` on the panel at `t_R − 1`. `w` = cross-sectional rank (0-1) of `rec` among firms that tag it. Score = `clip(revenue_sue, ±4) × (0.5 + w)`, firms without the tag NaN. `HOLD(score, 60)`.
- **Variants:** (a) tagged firms only; (b) untagged firms given `w = 0` (missing treated as "no deferred revenue"; flagged, since coverage is 28-47%); (c) `w` from `rpo / revenue_ttm` (2019 on); (d) binary `rec > 0.15`. Expect (a).
- **Predictions:** positive, with more drift per unit of surprise in the top third of `rec`. Doubt it if the gradient is reversed.
- **Closest known factor / old idea:** `sue_rev` (0.63).
- **Priority:** C. Coverage is thin.

#### FC28 · `sue_fq_weighted` — drift that knows which fiscal quarter it is
- **Thesis:** Under the integral method costs are spread within the fiscal year, so a surprise predicts the next quarter's surprise more strongly when both fall in the same fiscal year. A Q4 surprise says less about the next Q1. The market ignores this, so drift is larger after Q1-Q3 surprises.
- **Origin:** Rangan and Sloan (1998), "Implications of the integral approach to quarterly reporting for the post-earnings-announcement drift", The Accounting Review (checked through citing sources only).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue` (`t_R`); `FQ` (D9).
- **Construction:** `w = 1` for `FQ` 1-3, 0.4 for `FQ = 4`. Score = `clip(eps_sue, ±4) × w`. `HOLD(score, 60)`.
- **Variants:** (a) as above; (b) `w(FQ4) = 0`; (c) `FQ = 1` only (the first estimate of the year's cost and tax rates); (d) `FQ = 4` only, as the control; (e) `revenue_sue`. Expect (a).
- **Predictions:** positive; (c) at least as strong as (d). Doubt it if Q4 surprises drift as much as the others.
- **Closest known factor / old idea:** `sue` (0.24).
- **Priority:** B.

#### FC29 · `sue_s_curve` — very large surprises are one-offs
- **Thesis:** The link between a surprise and later returns flattens for extreme surprises, because extreme earnings changes are mostly transitory items. A linear or rank signal puts the most weight where there is the least information.
- **Origin:** adapted from Freeman and Tse (1992), "A nonlinear model of security price responses to unexpected earnings" (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue` (`t_R`).
- **Construction:** `x = eps_sue`. Score = `x × exp(−(x / 3)² / 2)`, which peaks near ±3 and falls toward 0 beyond ±6. `HOLD(score, 60)`.
- **Variants:** (a) scale 3; (b) scale 2; (c) a hard version: `x` for `|x| ≤ 3`, 0 beyond; (d) the same on `revenue_sue`; (e) extreme-only control: `sign(x)` for `|x| > 4`. Expect (a).
- **Predictions:** positive, and above plain `eps_sue` in rank form. The control (e) should be near zero. Doubt it if (e) drifts as much as mid-sized surprises.
- **Closest known factor / old idea:** `sue` (0.24).
- **Priority:** C. A shape change to a weak signal.

#### FC30 · `stable_growth` — growth per unit of its own variability
- **Thesis:** Steady growers are under-priced relative to erratic ones with the same average growth: steadiness is less salient than a big quarter, and it lowers forecast risk.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `revenue_q` history (`t_R`); `op_income_q`, `assets` (`t_Q`).
- **Construction:** Over the last 12 quarters (at least 8): score = `mean(G4(revenue_q)) / max(std(G4(revenue_q)), 0.02)`, clipped to ±10. State signal.
- **Variants:** (a) revenue, 12 quarters; (b) 8 quarters; (c) operating income, with `SD4(op_income_q) / A` in place of `G4`; (d) minus the standard deviation alone (pure stability). Expect (a).
- **Predictions:** positive. Stronger where coverage is low. Doubt it if nothing is left after controlling for low volatility and profitability (both are neutralised or known).
- **Closest known factor / old idea:** quality / low volatility. FU-Q covers stability of margins and returns; this is stability of growth.
- **Priority:** C.

---

## B. What arrives with the 10-Q

*In these theses the event date is `t_Q`. Our data cannot tell whether a release already included a balance sheet or a cash-flow statement (many do). Where it did, part of the news was public at `t_R`; the tests on `gap` in the predictions are how that shows up. See the open questions.*

#### FC31 · `cfo_resid_10q` — the cash-flow news in the 10-Q beyond what the release said
- **Thesis:** The release dates earnings; cash flow arrives with the 10-Q days or weeks later. The part of the cash-flow surprise that the earnings surprise does not predict is news on the filing date, and filings get far less attention than releases.
- **Origin:** adapted from old `dx_cfo_surprise_10q`; Battalio, Lerman, Livnat and Mendenhall (2012), "Who, if anyone, reacts to accrual information?", Journal of Accounting and Economics (checked): only large traders react to accrual information in filings, and only after good earnings news.
- **Type · horizon:** event · weeks
- **Inputs:** `cfo_q`, `capex_q`, `assets` (`t_Q`); `net_income_q` (`t_R`).
- **Construction:** `c = SUR(cfo_q / A1)`; `e = SUR(net_income_q / A1)`. Each session, over the firms whose `t_Q` fell in the last 63 sessions, `r = cs_resid(c, e)`. Score = `DECAY(r, h)` from `t_Q` with h = 20; 0 otherwise.
- **Variants:** (a) h = 20; (b) h = 5; (c) h = 60; (d) free cash flow (`cfo_q − capex_q`); (e) only quarters with `gap ≥ 2`; (f) the plain difference `c − e`. Expect (a) with (e).
- **Predictions:** positive. Stronger with a longer `gap` (fiscal Q4 and the 10-K), after `eps_sue ≥ 0`, in the smaller half and on crowded filing days. Doubt it if the whole effect lands on the first session, or if it is no stronger with `gap ≥ 2` than with `gap = 0`.
- **Closest known factor / old idea:** `dx_cfo_surprise_10q` (0.97, the raw surprise held two months). New: orthogonal to earnings, and a short window.
- **Priority:** A. The nearest old idea was among the best pure statement signals.

#### FC32 · `cash_confirmation` — does cash flow confirm the earnings surprise?
- **Thesis:** After a release-day surprise, the 10-Q either backs it with cash or does not. A confirmed surprise keeps drifting; an unconfirmed one fades.
- **Origin:** new; motivated by Battalio et al. (2012) (checked).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue` (`t_R`); `cfo_q`, `assets` (`t_Q`).
- **Construction:** `e = clip(eps_sue, ±3) / 3`; `c = clip(SUR(cfo_q / A1), ±3) / 3`; `conf = sign(e) × c` (in [−1, 1]). Score = `e × (0.5 + 0.5 × conf)`: the full surprise when fully confirmed, 0 when fully contradicted. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) "fade": score = `e × conf`, which bets against a contradicted surprise; (c) `revenue_sue` in place of `eps_sue`; (d) only `|e| > 1/3`; (e) h = 20 / 120. Expect (a).
- **Predictions:** positive; the confirmed third drifts more than the unconfirmed third; (b) is at least non-negative among contradicted names. Doubt it if unconfirmed surprises drift equally.
- **Closest known factor / old idea:** `dx_cfo_surprise_late10q` (0.92 best, 0.45 median) used the earnings calendar. This uses XBRL dates only and the interaction form.
- **Priority:** A.

#### FC33 · `accruals_at_filing` — quarterly accruals on the filing date, split by the earnings news
- **Thesis:** Quarterly accruals predict returns from the filing date, beyond the earnings surprise. Informed traders act on them only when the earnings news was good, so after bad earnings news the accrual information is priced more slowly.
- **Origin:** Battalio, Lerman, Livnat and Mendenhall (2012) (checked).
- **Type · horizon:** event · weeks
- **Inputs:** `net_income_q`, `eps_sue` (`t_R`); `cfo_q`, `assets` (`t_Q`).
- **Construction:** `acc = (net_income_q − cfo_q) / ((assets + assets[1]) / 2)`. Seasonal adjustment: `acc_s = acc −` the mean of `acc[4]` and `acc[8]`. Score = `−acc_s`, `HOLD(score, 20)` from `t_Q`.
- **Variants:** (a) h = 20; (b) h = 60; (c) the unadjusted level `−acc`; (d) only names with `eps_sue < 0`; (e) only names with `eps_sue ≥ 0`; (f) only `gap ≥ 2`. Expect (a).
- **Predictions:** positive. In (e) the effect should be faster and smaller; in (d) slower and longer. Doubt it if there is no difference by `gap`.
- **Closest known factor / old idea:** `accruals` (0.92; TTM, 6-12 months). This is quarterly, seasonally adjusted, dated to the filing and held for weeks.
- **Priority:** A.

#### FC34 · `tenq_news_composite` — everything new in the 10-Q in one number
- **Thesis:** Several items appear only in the 10-Q. Each is a weak signal; together they say whether the full statements were better or worse than the release suggested.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `cfo_q`, `inventory`, `cogs_ttm`, `receivables`, `revenue_q`, `revenue_ttm`, `deferred_rev_cur`, `sbc_q`, `assets` (`t_Q`); `eps_sue`, `revenue_sue` (`t_R`).
- **Construction:** Components, each clipped to ±3 and signed so that positive is good: `+SUR(cfo_q / A1)`; `−SUR(inventory / cogs_ttm)`; `−SUR(receivables / revenue_q)`; `+SUR(deferred_rev_cur / revenue_ttm)` (ASC 606 guard); `−SUR(sbc_q / revenue_q)`. `N` = mean of the available components (at least 2). Each session, over firms whose `t_Q` fell in the last 63 sessions, `r = cs_resid_multi(N, [eps_sue, revenue_sue])`. Score = `DECAY(r, 20)` from `t_Q`; 0 otherwise.
- **Variants:** (a) h = 20; (b) h = 10; (c) h = 60; (d) not residualised; (e) balance-sheet components only (no cash flow); (f) only `gap ≥ 2`. Expect (a).
- **Predictions:** positive, over days to weeks. Stronger in the smaller half and with a longer `gap`. Doubt it if the residualised version is flat.
- **Closest known factor / old idea:** `dx_cfo_surprise_10q` (0.97) is one component. The composite and the residualising are new.
- **Priority:** A. It answers the brief's question directly.

#### FC35 · `inventory_surprise_10q` — inventory against sales, on the filing date
- **Thesis:** Inventory rising faster than cost of sales means unsold goods, markdowns and lower production ahead. Analysts miss it, and it is disclosed in the filing.
- **Origin:** Thomas and Zhang (2002), "Inventory changes and future returns" (from memory); Kesavan and Mani (2013), "The relationship between abnormal inventory growth and future earnings for U.S. public retailers", M&SOM (checked).
- **Type · horizon:** event · weeks
- **Inputs:** `inventory`, `cogs_ttm` (else `revenue_ttm`), `assets` (`t_Q`); `revenue_sue` (`t_R`).
- **Construction:** Only firms with `inventory / assets > 5%` and SIC 20-39 or 50-59. `d = 365 × inventory / cogs_ttm`. Score = `−SUR(d)`, `DECAY(score, 40)` from `t_Q`; 0 otherwise.
- **Variants:** (a) as above; (b) state version, held until the next quarter; (c) `−(G4(inventory) − G4(revenue_q))`; (d) retailers only (SIC 52-59); (e) builds only: `−max(SUR(d), 0)`, since the retail paper finds an inverted U. Expect (a) and (e).
- **Predictions:** positive for the score. Stronger when `revenue_sue ≤ 0`; strongest in retail and consumer durables. Doubt it if builds alongside accelerating revenue are just as negative.
- **Closest known factor / old idea:** `dx_inventory_composition` (0.63 best, 0.18 median) used stages of inventory; `accruals`.
- **Priority:** A.

#### FC36 · `rev_quality_10q` — was the revenue beat real?
- **Thesis:** Revenue pulled forward shows in the 10-Q as receivables growing faster than revenue and deferred revenue running down. A positive revenue surprise with those marks fades.
- **Origin:** new; the receivables leg follows the old `dx_dso_shock`.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `revenue_sue` (`t_R`); `receivables`, `deferred_rev_cur`, `revenue_q`, `revenue_ttm` (`t_Q`).
- **Construction:** `q1 = G4(receivables) − G4(revenue_q)`; `q2 = −SD4(deferred_rev_cur) / revenue_ttm` (0 when the firm does not tag deferred revenue; ASC 606 guard). `B = z(q1) + z(q2)`, z-scores taken across firms whose `t_Q` fell in the last 63 sessions. Score = `−B × clip(revenue_sue, 0, 3) / 3`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) receivables leg only; (c) two-sided: `−B × clip(|revenue_sue|, 0, 3) / 3`; (d) h = 20. Expect (a).
- **Predictions:** positive (low-quality beats underperform clean beats). Doubt it if they drift alike.
- **Closest known factor / old idea:** `dx_dso_shock` (0.58). New: conditional on the revenue surprise, with deferred revenue added.
- **Priority:** B.

#### FC37 · `billings_surprise` — billings growth against revenue growth
- **Thesis:** Billings (revenue plus the change in deferred revenue) lead revenue at subscription and contract firms. They can only be computed from the 10-Q, and outside large software few follow them.
- **Origin:** adapted from old `dx_def_rev_growth`; Prakash and Sinha (2013), "Deferred revenues and the matching of revenues and expenses", Contemporary Accounting Research (checked: citation only, findings not confirmed). A caution: Rajgopal, Shevlin and Venkatachalam (2003) (checked) find that investors **over**weight order backlog.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q`, `revenue_ttm`, `deferred_rev_cur`, `deferred_rev_noncur`, `deferred_rev` (`t_Q`).
- **Construction:** `DR = deferred_rev_cur + deferred_rev_noncur` (non-current 0 if missing; the total `deferred_rev` if only it is tagged). Only firms with `DR / revenue_ttm > 5%`. `bill = revenue_q + SD1(DR)`; `bill_ttm` = sum of the last four `bill`. Score = `G4(bill_ttm) − G4(revenue_ttm)`. ASC 606 guard: all balances used must fall on one side of 2018-01-01. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) TTM billings; (b) quarterly `SUR(bill / revenue_q)`; (c) current deferred revenue only; (d) contract length: the four-quarter change in `deferred_rev_noncur / DR`. Expect (a).
- **Predictions:** positive. Stronger outside large-cap software (SIC 73, ranks 1-500). Doubt it if negative, which the backlog paper would predict; the old growth version had a median of −0.02.
- **Closest known factor / old idea:** `dx_def_rev_growth` (0.44 best, −0.02 median) used balance growth. This uses billings relative to revenue.
- **Priority:** B.

#### FC38 · `rpo_growth_gap` — remaining performance obligations against revenue (2019 on)
- **Thesis:** Contracted but unrecognised revenue is the closest thing to a backlog in the statements. Growth in it beyond revenue growth leads revenue.
- **Origin:** new on this field; the backlog literature (Rajgopal et al. 2003, checked) warns of overpricing.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `rpo`, `revenue_ttm` (`t_Q`; `rpo` exists from 2018, so a four-quarter change from 2019).
- **Construction:** Score = `G4(rpo) − G4(revenue_ttm)`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) the four-quarter change in `rpo / revenue_ttm`; (c) sequential `ln(rpo / rpo[1])` minus the `KNN` median of the same. Expect (a).
- **Predictions:** positive under under-reaction, negative under the backlog paper. About five years of data and 22% coverage, so low power. Doubt it if the sign differs between 2019-2021 and 2022-2023.
- **Closest known factor / old idea:** `dx_def_rev_growth`. A field that did not exist in the old window.
- **Priority:** C. Short history.

#### FC39 · `payables_stretch` — paying suppliers later
- **Thesis:** A jump in days payable flatters operating cash flow for a quarter and often marks liquidity strain. Cash-flow screens read it as strength.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `payables`, `cogs_q` (else `revenue_q`), `cash`, `current_liabilities`, `mcap` (`t_Q`).
- **Construction:** `dpo = 91 × payables / cogs_q`. Score = `−SUR(dpo)`, only for firms in the bottom third of `cash / current_liabilities` on the panel; 0 otherwise. `HOLD(score, 60)`. ex-fin.
- **Variants:** (a) weak-liquidity firms; (b) all firms; (c) the opposite sign for the top third by `mcap` (bargaining power over suppliers); (d) h = 20. Expect (a).
- **Predictions:** positive for (a). Uncertain for (b). Doubt it if stretching is followed by outperformance among weak firms too.
- **Closest known factor / old idea:** `dx_ccc_spread` (0.25).
- **Priority:** C.

#### FC40 · `ffo_surprise` — the surprise in funds from operations
- **Thesis:** Operating cash flow is earnings plus non-cash charges plus the release of working capital. The first two persist; the third is lumpy. A surprise in funds from operations is a cleaner cash-earnings signal than total operating cash flow.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `net_income_q` (`t_R`); `dna_q`, `sbc_q`, `cfo_q`, `assets` (`t_Q`).
- **Construction:** `FFO = net_income_q + dna_q + sbc_q` (`sbc_q` 0 if missing; `dna_q` required). Score = `SUR(FFO / A1)`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) the working-capital release `WCR = cfo_q − FFO`: `SUR(WCR / A1)`, positive sign (the accrual reading); (c) `−SUR(WCR / A1)` only for firms with `G4(revenue_q) < 0` (liquidating working capital in a shrinking business); (d) (a) residualised on `eps_sue`. Expect (a).
- **Predictions:** positive for (a). For (b) the accrual literature says positive; (c) tests whether the sign turns when revenue is falling. Doubt it if (a) equals `eps_sue`.
- **Closest known factor / old idea:** `dx_cfo_surprise_10q` (0.97), `accruals` (0.92).
- **Priority:** C. Probably close to existing signals; (c) is the interesting part.

#### FC41 · `beat_composition` — how much of the earnings change came from sources that do not repeat
- **Thesis:** Add up the earnings gained from low-persistence sources: non-operating items, a lower tax rate, cuts in R&D and SG&A on flat sales, reserve releases, slower depreciation. The market prices the total change; its make-up is only clear in the 10-Q.
- **Origin:** new composite; components from the earnings-quality literature.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `net_income_q` (`t_R`); `op_income_q`, `pretax_income_q`, `tax_expense_q`, `rnd_q`, `sga_q`, `revenue_q`, `allowance_doubtful`, `receivables`, `dna_q`, `ppe`, `assets` (`t_Q`).
- **Construction:** With k = 0.75 (after-tax): `T1 = k × SD4(pretax_income_q − op_income_q)` (non-operating). `T2 = −(ETR − ETR[4]) × pretax_income_q` with `ETR` as in FC16, 0 where undefined (tax-act guard). `T3 = −k × SD4((rnd_q + sga_q) / revenue_q) × revenue_q`, counted only if positive and `G4(revenue_q) < 0.05` (`rnd_q` 0 for firms that never tag it). `T4 = −k × SD4(allowance_doubtful / receivables) × receivables`, only if positive. `T5 = −k × SD4(dna_q / ppe[1]) × ppe[1]`, only if positive. `LowP` = sum of the available terms (a missing term counts 0; `T1` required). Score = `−clip(LowP / (|SD4(net_income_q)| + 0.002 × A), −3, 3)`. `HOLD(score, 60)` from `t_Q`. ex-fin.
- **Variants:** (a) as above; (b) only quarters with `SD4(net_income_q) > 0`; (c) dollar form `−LowP / A`; (d) leave one term out at a time. Expect (b).
- **Predictions:** positive (earnings increases built on low-persistence sources underperform). Doubt it if they drift like other increases.
- **Closest known factor / old idea:** `dx_reserve_release` (0.25), `dx_tax_surprise`, `dx_penny_beat_quality` (−0.02, needed consensus). New: one measure, no consensus needed.
- **Priority:** B.

#### FC42 · `sbc_jump` — stock compensation growing faster than the business
- **Thesis:** A jump in stock compensation relative to revenue means dilution and a wider gap between reported and "adjusted" earnings. It is in the 10-Q cash-flow statement, not the headline.
- **Origin:** new; the level was tested in old `dx_sbc_adjusted_quality`.
- **Type · horizon:** event · weeks
- **Inputs:** `sbc_q`, `sbc_ttm`, `revenue_q`, `revenue_ttm` (`t_Q`).
- **Construction:** Only firms with `sbc_ttm / revenue_ttm > 1%`. Score = `−SUR(sbc_q / revenue_q)`, `DECAY(score, 20)` from `t_Q`; 0 otherwise.
- **Variants:** (a) short window; (b) state version, held until the next quarter; (c) slow trend: minus the slope of `sbc_ttm / revenue_ttm` over 8 quarters; (d) the opposite sign for firms with `G4(revenue_ttm) > 0.30` (compensation as a hiring signal). Expect (c).
- **Predictions:** positive for the score at 3-6 months; uncertain in the short window. Doubt it if a jump is followed by faster growth and outperformance.
- **Closest known factor / old idea:** `dx_sbc_adjusted_quality` (1.10, a level). This is the change.
- **Priority:** C.

#### FC43 · `reserve_build_bad_news` — a jump in bad-debt or warranty reserves as news about customers and products
- **Thesis:** The old reserve test bet that builds are conservative, hence good, and its median result was negative. The simpler reading: a jump in the allowance ratio or the warranty accrual says customers are paying worse or products are failing. It is disclosed only in the filing.
- **Origin:** new reading of old `dx_reserve_release`.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `allowance_doubtful`, `receivables`, `warranty`, `revenue_ttm` (`t_Q`).
- **Construction:** `a = allowance_doubtful / (receivables + allowance_doubtful)`; `w = warranty / revenue_ttm`. `J` = mean of the available `clip(SUR(a), ±6)` and `clip(SUR(w), ±6)`. Active when `J > 1.5`. Score = `−J` where active, 0 otherwise. `HOLD(score, 60)`. ex-fin.
- **Variants:** (a) as above; (b) allowance only; (c) warranty only (SIC 35-38); (d) continuous and two-sided: `−J` for all. Expect (a).
- **Predictions:** positive for the score (jumps are followed by underperformance). Doubt it if builds are followed by outperformance, the conservative reading.
- **Closest known factor / old idea:** `dx_reserve_release` (0.25 best, −0.17 median). The opposite sign, as an event.
- **Priority:** C.

#### FC44 · `under_reserving` — receivables up, allowance ratio down
- **Thesis:** Receivables growing faster than sales while the allowance ratio falls means earnings lean twice on collection assumptions.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `receivables`, `allowance_doubtful`, `revenue_q` (`t_Q`).
- **Construction:** `a` as in FC43. Active when `G4(receivables) − G4(revenue_q) > 0.10` and `SD4(a) < 0`. Score = `−(G4(receivables) − G4(revenue_q)) × |SD4(a)| / a[4]` where active, 0 otherwise. `HOLD(score, 120)`. ex-fin. ASC 606 guard on `receivables`.
- **Variants:** thresholds 0.05 / 0.10 / 0.20; without the allowance condition (reference); the product of the two cross-sectional ranks instead of the raw product.
- **Predictions:** positive for the score. Doubt it if it adds nothing to the receivables condition alone.
- **Closest known factor / old idea:** `dx_dso_shock` (0.58), `dx_reserve_release`. The conjunction is new.
- **Priority:** C.

#### FC45 · `burn_change` — loss-makers whose cash burn is slowing
- **Thesis:** For a firm burning cash, the change in the burn rate is the main operating news and is only in the 10-Q cash-flow statement. Slower burn lengthens the runway and lowers the risk of a dilutive raise.
- **Origin:** new; the level (runway) was old `dx_runway_offering_risk`.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `cfo_q`, `capex_q`, `cfo_ttm`, `capex_ttm`, `cash`, `st_investments`, `rnd_q`, `revenue_q` (`t_Q`).
- **Construction:** Active when `cfo_ttm − capex_ttm < 0`. `burn = −(cfo_q − capex_q)`. `liq = cash + st_investments` (0 if missing). Score = `clip(−SD4(burn) / liq[4], −1, 1)` where active, 0 otherwise. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) scaled by `A`; (c) half-on-half: the last two quarters' burn against the two before; (d) only where `G4(revenue_q) > 0` or `SD4(rnd_q) ≥ 0`, so the burn is not falling just because research was cut; (e) only where `liq / (4 × burn) < 2` (under two years of runway). Expect (d).
- **Predictions:** positive; strongest with a short runway. Doubt it if cuts made by slashing R&D do as well as the others.
- **Closest known factor / old idea:** `dx_runway_offering_risk` (0.45). The change, not the level; the wider universe has many more such firms.
- **Priority:** B.

#### FC46 · `dirty_surplus` — equity changes that bypass the income statement
- **Thesis:** Currency translation, pension remeasurement and marks on securities go straight to equity. They are not in EPS, get little attention, and often foreshadow later income.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `equity`, `net_income_q`, `dividends_paid_q`, `buyback_q`, `equity_issued_q`, `option_proceeds_q`, `sbc_q`, `shares_out`, `assets` (`t_Q`).
- **Construction:** `ds = SD1(equity) − net_income_q + dividends_paid_q + buyback_q − equity_issued_q − option_proceeds_q − sbc_q`, the payment and financing items taken as 0 when missing. Set `ds` to NaN when `|ds| / |equity[1]| > 0.25` or `shares_out` changed by more than 5% in the quarter after split adjustment (an untagged issue or a stock deal). Score = sum of `ds` over the last four quarters, divided by `A`. State signal.
- **Variants:** (a) four quarters; (b) one quarter; (c) scaled by `mcap`; (d) financials only (SIC 60-67), where securities marks dominate; (e) ex-fin. Expect (d) and (a).
- **Predictions:** positive. Doubt it if the residual is mostly untagged financing (the information coefficient near zero and unstable).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C. "Missing is not zero" makes the residual noisy.

#### FC47 · `capex_shock_10q` — capital spending news on the filing date
- **Thesis:** Quarterly capex is disclosed in the 10-Q cash-flow statement. A sharp rise lowers free cash flow below what the headline implied, and the investment literature says such firms underperform.
- **Origin:** new event form of the investment anomaly.
- **Type · horizon:** event · weeks
- **Inputs:** `capex_q`, `assets` (`t_Q`); `revenue_sue` (`t_R`).
- **Construction:** `x = SUR(capex_q / A1)`. Each session, over firms whose `t_Q` fell in the last 63 sessions, `r = cs_resid(x, revenue_sue)`. Score = `DECAY(−r, 40)` from `t_Q`; 0 otherwise.
- **Variants:** (a) h = 40; (b) h = 10; (c) h = 120; (d) the opposite sign for firms with `G4(revenue_q) > 0.20`. Expect (c).
- **Predictions:** positive for the score. Doubt it if a capex jump is followed by outperformance outside the growth group as well.
- **Closest known factor / old idea:** investment; `asset_growth` (−0.14).
- **Priority:** C.

#### FC48 · `sue_refresh_at_10q` — the filing as a second look at the surprise
- **Thesis:** The 10-Q is a second attention event for the same quarter. Part of the under-reaction to the release-day surprise is corrected in the days after the filing, when the full statements let cautious investors act.
- **Origin:** new.
- **Type · horizon:** event · days
- **Inputs:** `eps_sue`, `revenue_sue` (`t_R`); `t_Q`, `gap` (D2).
- **Construction:** For quarters with `gap ≥ 3`: score = `clip(eps_sue, ±4)` on sessions `t_Q … t_Q + 4`; 0 otherwise.
- **Variants:** (a) 5 sessions; (b) 10 sessions; (c) `gap ≥ 10` (mostly fiscal Q4); (d) the mean rank of `eps_sue` and `revenue_sue`; (e) placebo: the same 5 sessions shifted to start 5 sessions before `t_Q`. Expect (a).
- **Predictions:** positive, and larger per session than in the placebo (e). Doubt it if the placebo is as strong (then it is ordinary drift, with nothing special at the filing).
- **Closest known factor / old idea:** post-earnings drift. The timing around the filing is new.
- **Priority:** B. Cheap to test and uses the exact dates.

---

## C. Accruals, in parts

#### FC49 · `d_inventory_q` — the inventory accrual, quarterly, with acquisitions taken out
- **Thesis:** Among accrual components, the change in inventory carries most of the return prediction. Balance-sheet changes also pick up acquired inventory, which is not an accrual; removing deal quarters should sharpen it.
- **Origin:** Thomas and Zhang (2002) and Hribar and Collins (2002) (both from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `inventory`, `assets`, `cogs_ttm`, `acquisitions_ttm`, `goodwill` (`t_Q`).
- **Construction:** `x = SD4(inventory) / ((AX + AX[4]) / 2)`. Set to NaN when `acquisitions_ttm / A > 5%` or `SD4(goodwill) / A > 5%`. Score = `−x`. Firms that tag inventory only. State signal.
- **Variants:** (a) as above; (b) without the deal filter; (c) the build two quarters ago, `−x[2]`, to catch the reversal under way; (d) the change in the build, `−(x − x[4])`; (e) scaled by `cogs_ttm`. Expect (a).
- **Predictions:** positive for the score. Stronger in SIC 20-39 and 50-59. Doubt it if (b) works and (a) does not: then the effect is acquisitions, not accruals.
- **Closest known factor / old idea:** `accruals` (0.92). One component, with the deal filter.
- **Priority:** B.

#### FC50 · `accrual_overhang` — net operating assets above the firm's own norm
- **Thesis:** Accruals reverse. A stock of net operating assets that is high relative to sales, compared with the firm's own history, is a pile of past accruals waiting to reverse, and the reversal lands in the next few earnings reports.
- **Origin:** adapted from Hirshleifer, Hou, Teoh and Zhang (2004) (from memory) and Allen, Larson and Sloan (2013), "Accrual reversals, earnings and stock returns", Journal of Accounting and Economics (checked).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `assets`, `op_lease_liab`, `cash`, `st_investments`, `liabilities` (else `assets − equity`), `lt_debt`, `debt_current`, `goodwill`, `intangibles`, `revenue_ttm` (`t_Q`).
- **Construction:** `OA = AX − cash − st_investments`. `OL = liabilities − op_lease_liab − lt_debt − debt_current` (missing debt items 0). `NOA = OA − OL`. `r = NOA / revenue_ttm` for `revenue_ttm > 0`. `z = (r − mean of r over q−4 … q−15) / (standard deviation over the same)` (at least 8). Score = `−z`. ex-fin. State signal.
- **Variants:** (a) as above; (b) `−SD4(NOA) / A`; (c) the score of (a) only in the pre-release window w = 15, 0 otherwise; (d) `NOA` without `goodwill` and `intangibles`. Expect (a); (c) shows whether the reversal arrives through earnings.
- **Predictions:** positive for the score. In (c), concentrated at releases. Doubt it if (d) is flat and (a) is not: then it is an acquisition effect.
- **Closest known factor / old idea:** `accruals` (0.92, accruals plus net operating assets). New: the deviation from the firm's own norm, and the pre-release variant.
- **Priority:** B.

#### FC51 · `d_nco` — long-term operating accruals
- **Thesis:** Changes in non-current operating assets (capitalised costs, long-term receivables, deferred charges) are the least reliable accruals and the least persistent part of earnings.
- **Origin:** Richardson, Sloan, Soliman and Tuna (2005); Fairfield, Whisenant and Yohn (2003) (both from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `assets`, `op_lease_liab`, `current_assets`, `liabilities` (else `assets − equity`), `current_liabilities`, `lt_debt`, `goodwill`, `intangibles`, `cash`, `st_investments`, `debt_current` (`t_Q`).
- **Construction:** `NCO = (AX − current_assets) − (liabilities − op_lease_liab − current_liabilities − lt_debt)`. Score = `−SD4(NCO) / ((AX + AX[4]) / 2)`. ex-fin (banks and insurers do not tag current items).
- **Variants:** (a) as above; (b) excluding `goodwill + intangibles` from `NCO` (organic); (c) the working-capital accrual: `−SD4((current_assets − cash − st_investments) − (current_liabilities − debt_current)) / A`; (d) (a) residualised on `G4(AX)`. Expect (b).
- **Predictions:** positive for the score. Doubt it if (d) is flat: then it is only asset growth, which was weak (−0.14).
- **Closest known factor / old idea:** `accruals`, `asset_growth`.
- **Priority:** B.

#### FC52 · `pct_accruals_q` — accruals as a share of earnings
- **Thesis:** Scaling accruals by earnings instead of assets picks out firms whose profit exists only because of accruals. That is where the mispricing is concentrated.
- **Origin:** Hafzalla, Lundholm and Van Winkle (2011), "Percent accruals", The Accounting Review (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `net_income_ttm`, `cfo_ttm`, `assets`, `net_income_q`, `cfo_q` (`t_Q`).
- **Construction:** Score = `−clip((net_income_ttm − cfo_ttm) / max(|net_income_ttm|, 0.005 × assets), −10, 10)`. State signal.
- **Variants:** (a) as above; (b) the mean over four quarters of `(net_income_q − cfo_q) / max(|net_income_q|, 0.00125 × assets)`; (c) firms with `net_income_ttm > 0` only; (d) the four-quarter change in (a). Expect (a).
- **Predictions:** positive for the score. Stronger on the long side (firms with cash flow well above a small profit or loss). Doubt it if it is weaker than asset-scaled accruals in every sub-period.
- **Closest known factor / old idea:** `accruals` (0.92). A different scaler that reorders the extremes.
- **Priority:** B.

#### FC53 · `jones_resid_q` — accruals that growth and fixed assets do not explain
- **Thesis:** Normal accruals follow sales growth and the asset base. The unexplained part is where discretion sits and is what the market misprices.
- **Origin:** Xie (2001), "The mispricing of abnormal accruals"; the model is Jones (1991) with the Dechow, Sloan and Sweeney (1995) change (all from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `net_income_ttm`, `cfo_ttm`, `revenue_ttm`, `receivables`, `ppe`, `assets` (`t_Q`); 2-digit SIC.
- **Construction:** On the panel each session: `y = (net_income_ttm − cfo_ttm) / A`; `x1 = (SD4(revenue_ttm) − SD4(receivables)) / A`; `x2 = ppe / A`; `x3 = cfo_ttm / A`. Demean `y` and each `x` within 2-digit SIC (industries with at least 15 names; others dropped). `e = cs_resid_multi(y, [x1, x2, x3])`. Score = `−e`. ex-fin.
- **Variants:** (a) as above; (b) without `x3`; (c) quarterly accruals with `SD4(revenue_q)` and quarter-of-year matched within the regression by using seasonal differences of `y`; (d) regressions run within 1-digit SIC instead of demeaning. Expect (a).
- **Predictions:** positive for the score, and above raw accruals per unit of turnover. Doubt it if it is weaker than raw accruals.
- **Closest known factor / old idea:** `accruals` (0.92).
- **Priority:** B.

#### FC54 · `ni_cfo_divergence_run` — how long earnings have outrun cash
- **Thesis:** One quarter of earnings growth above cash-flow growth is noise. A run of such quarters is a pattern of aggressive recognition, and it ends in a correction.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `net_income_q`, `cfo_q`, `assets` (`t_Q`).
- **Construction:** `d = SD4(net_income_q − cfo_q) / A`. Mark +1 if `d > 0.0025`, −1 if `d < −0.0025`, 0 between. `L` = the number of consecutive quarters ending now with the current non-zero mark (cap 8; a 0 or a missing quarter ends the run). Score = `−mark × L / 8`. State signal.
- **Variants:** (a) as above; (b) threshold 0; (c) threshold 0.005; (d) the sum of `d` over 8 quarters, sign reversed (the amount rather than the run); (e) firms with `net_income_ttm > 0` only. Expect (a).
- **Predictions:** positive for the score. Doubt it if (d) is much stronger than (a): then the run adds nothing to cumulative accruals.
- **Closest known factor / old idea:** `accruals`. The run length is new, parallel to FC6.
- **Priority:** B.

#### FC55 · `inv_stage_legs` — finished goods against sales; raw materials as intent
- **Thesis:** Finished goods piling up mean demand fell short. Raw materials and work in progress rising while finished goods are lean mean the firm is preparing for orders. The old test netted the two legs over cost of sales and its median was weak; taken separately and scaled by their own history they may be cleaner.
- **Origin:** adapted from old `dx_inventory_composition`; Bernard and Noel (1991) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `inv_fg`, `inv_raw`, `inv_wip`, `cogs_ttm` (`t_Q`).
- **Construction:** `fg = 365 × inv_fg / cogs_ttm`; `rm = 365 × (inv_raw + inv_wip) / cogs_ttm` (one of the two may be missing, counted 0). Leg A = `−SUR(fg)`. Leg B = `SUR(rm)` where `SUR(fg) ≤ 0`, else 0. Score = `A + 0.5 × B`. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) leg A alone; (c) leg B alone; (d) leg B without its condition; (e) `G4` differences against `G4(revenue_q)` instead of `SUR`. Expect (b).
- **Predictions:** positive. Leg A works within one to three months. Doubt leg B if it is negative (hoarding inputs in a cost shock).
- **Closest known factor / old idea:** `dx_inventory_composition` (0.63 best, 0.18 median).
- **Priority:** B.

#### FC56 · `overproduction_gm` — margin gains that came from building inventory
- **Thesis:** Producing more than is sold spreads fixed overhead over more units and lifts gross margin today. The inventory must later be sold at a discount or written down.
- **Origin:** adapted from Roychowdhury (2006), "Earnings management through real activities manipulation" (from memory).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `gross_profit_q`, `revenue_q`, `inventory`, `inv_fg` (`t_Q`). SIC 20-39.
- **Construction:** `gm_up = SD4(gross_profit_q / revenue_q)`; `inv_ex = G4(inventory) − G4(revenue_q)`. Active when `gm_up > 0` and `inv_ex > 0.05`. Among active names, `p1` and `p2` are the percentile ranks (0-1) of `gm_up` and `inv_ex`. Score = `−p1 × p2` where active, 0 otherwise. `HOLD(score, 120)` from `t_Q`.
- **Variants:** (a) as above; (b) `inv_fg` in place of `inventory`; (c) threshold 0.10; (d) also requiring `|G4(revenue_q)| < 0.10`; (e) all firms, continuous: `−z(gm_up) × z(inv_ex)` when both are positive. Expect (d).
- **Predictions:** positive for the score: these firms underperform over 3-6 months and their gross margin falls the next year. Doubt it if they outperform (a build ahead of real demand).
- **Closest known factor / old idea:** `dx_gm_surprise` (0.25), `accruals`. The conjunction explains why a margin surprise alone was weak.
- **Priority:** B.

#### FC57 · `d_deferred_tax` — book income pulling ahead of taxable income
- **Thesis:** A rise in deferred tax expense means book income grew faster than taxable income, a sign of aggressive accounting choices.
- **Origin:** Phillips, Pincus and Rego (2003), "Earnings management: new evidence based on deferred tax expense" (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `tax_deferred_ttm`, `tax_expense_ttm`, `net_income_ttm`, `assets` (`t_Q`, mostly the 10-K).
- **Construction:** Score = `−SD4(tax_deferred_ttm) / A`. Tax-act guard (D7). Yearly steps. State signal.
- **Variants:** (a) the change; (b) the level `−tax_deferred_ttm / A`; (c) the change in the deferred share, `−SD4(tax_deferred_ttm / tax_expense_ttm)` for `tax_expense_ttm > 0`; (d) firms with `net_income_ttm > 0` only. Expect (a).
- **Predictions:** positive for the score. Doubt it if the sign differs between 2012-2016 and 2019-2023.
- **Closest known factor / old idea:** `dx_btd_quality` (0.34, a level of the book-tax gap).
- **Priority:** C.

#### FC58 · `dep_rate_change` — depreciating more slowly
- **Thesis:** A falling ratio of depreciation and amortisation to the depreciable base (longer assumed lives) raises earnings with no change in the business.
- **Origin:** new as a signal; a standard earnings-quality flag.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `dna_ttm`, `ppe`, `intangibles`, `net_income_ttm` (`t_Q`).
- **Construction:** `base = ppe + intangibles` (intangibles 0 if missing). `rate = dna_ttm / ((base + base[4]) / 2)`. Score = `rate − rate[4]` (a falling rate scores low). NaN when the comparison straddles 2019-01-01. Winsorise hard (1/99%): the `dna` tag switches in 6-8% of cases.
- **Variants:** (a) as above; (b) `ppe` only, for firms with `ppe / assets > 20%`; (c) z-score of `rate` on its own 12-quarter history; (d) only where `SD4(net_income_ttm) > 0`. Expect (b).
- **Predictions:** positive. Doubt it if the result is driven by acquisition years (a step in the base).
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C.

#### FC59 · `capitalised_cost_growth` — assets that grew with no purchase to explain them
- **Thesis:** Growth in fixed and intangible assets beyond capex and deals suggests costs being capitalised (software development, contract costs, interest), which lifts current earnings.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `ppe`, `intangibles`, `goodwill`, `dna_ttm`, `capex_ttm`, `acquisitions_ttm`, `assets` (`t_Q`).
- **Construction:** Only firm-periods with no deal: `acquisitions_ttm` missing or below 0.5% of `A`, and `SD4(goodwill) ≤ 0.5%` of `A`. `U = (SD4(ppe) + SD4(intangibles) + dna_ttm − capex_ttm) / A`. Score = `−U`. NaN when the comparison straddles 2019-01-01.
- **Variants:** (a) as above; (b) intangibles only: `−SD4(intangibles) / A` where it is positive and there was no deal; (c) event: `U > 2%`, score −1, `HOLD` 250; (d) `ppe` only. Expect (b).
- **Predictions:** positive for the score. Doubt it because finance leases and non-cash purchases also create `U` and are harmless.
- **Closest known factor / old idea:** `accruals` (long-term part); FC51.
- **Priority:** C.

#### FC60 · `cash_earnings_use` — what was done with the cash earnings
- **Thesis:** The persistence of the cash part of earnings comes from cash paid out to shareholders. Cash kept on the balance sheet is as weakly persistent as accruals.
- **Origin:** Dechow, Richardson and Sloan (2008), "The persistence and pricing of the cash component of earnings" (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `cash`, `st_investments`, `dividends_paid_ttm`, `buyback_ttm`, `equity_issued_ttm`, `option_proceeds_ttm`, `debt_repaid_ttm`, `debt_issued_ttm`, `assets` (`t_Q`).
- **Construction:** `retained = SD4(cash + st_investments) / A`. `dist = (dividends_paid_ttm + buyback_ttm − equity_issued_ttm − option_proceeds_ttm) / A`, missing items 0. Score = `dist − retained`.
- **Variants:** (a) as above; (b) `−retained` alone (the change in cash as an "accrual"); (c) adding net debt repaid, `(debt_repaid_ttm − debt_issued_ttm) / A`, to `dist`. Expect (b) to be the new part.
- **Predictions:** positive. Doubt it if `−retained` alone is flat.
- **Closest known factor / old idea:** net payout (FU-S), `dx_nef_xbrl` (0.32). Only variant (b) is clearly inside this focus.
- **Priority:** C. Overlaps the payout ideas of FU-S.

#### FC61 · `inventory_with_backlog` — builds backed by orders
- **Thesis:** An inventory build is bad news unless orders back it. Where contract liabilities or remaining performance obligations are growing faster than revenue, the build is preparation.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `inventory`, `revenue_q`, `deferred_rev_cur`, `rpo` (`t_Q`).
- **Construction:** Firms that tag `inventory` and at least one of `deferred_rev_cur`, `rpo`. `inv_ex = G4(inventory) − G4(revenue_q)`. `ord = G4(deferred_rev_cur + rpo)` (a missing one counted 0; ASC 606 guard). Score = `+0.5 × inv_ex` if `ord > G4(revenue_q) + 0.05`; `−inv_ex` if `ord ≤ G4(revenue_q)`; `−0.25 × inv_ex` between. `HOLD(score, 60)`.
- **Variants:** (a) as above; (b) deferred revenue only; (c) 2019 on with `rpo` only.
- **Predictions:** positive. Doubt it if backed builds do as badly as unbacked ones.
- **Closest known factor / old idea:** FC35; `dx_inventory_composition`.
- **Priority:** C. The overlap of the two tags is about 15% of firms.

#### FC62 · `gmroi_change` — gross margin earned per dollar of inventory
- **Thesis:** For retailers and distributors, gross margin and inventory turns trade off. Their product, gross profit per dollar of inventory, measures merchandising skill better than either. Improvements persist and are not a headline number.
- **Origin:** adapted from the retail operations literature: Gaur, Fisher and Raman (2005) and Kesavan, Gaur and Raman (2010) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `gross_profit_ttm`, `gross_profit_q`, `inventory`, `assets` (`t_Q`). SIC 50-59.
- **Construction:** `gmroi = gross_profit_ttm / ((inventory + inventory[4]) / 2)`. Score = `ln(gmroi / gmroi[4])` when both are positive. State signal; 0 outside SIC 50-59 (D8).
- **Variants:** (a) as above; (b) quarterly `SUR(gross_profit_q / inventory[1])`; (c) extended to SIC 20-39 with `inventory / assets > 10%`; (d) the level, ranked within 2-digit SIC. Expect (a).
- **Predictions:** positive. Doubt it if it adds nothing to FC35.
- **Closest known factor / old idea:** `gross_prof` (0.55), FC9 (turnover). A sector-specific efficiency change.
- **Priority:** B.

---

## D. Investment

#### FC63 · `asset_growth_by_funding` — who paid for the growth
- **Thesis:** Plain asset growth did nothing in the old test. The anomaly is about over-investment financed from outside: growth paid for with new debt and equity is the bad kind; growth paid for with retained operating cash is not.
- **Origin:** adapted from Cooper, Gulen and Schill (2008) and Bradshaw, Richardson and Sloan (2006) (both from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `assets`, `op_lease_liab`, `lt_debt`, `debt_current`, `equity_issued_ttm`, `option_proceeds_ttm`, `buyback_ttm`, `dividends_paid_ttm`, `net_income_ttm`, `capex_ttm`, `cfo_ttm` (`t_Q`).
- **Construction:** `dA = SD4(AX) / AX[4]`. `ext = (SD4(lt_debt + debt_current) + equity_issued_ttm + option_proceeds_ttm − buyback_ttm) / AX[4]` (balance-sheet debt is used because the debt-flow tags cover only about 40%; missing flow items 0). `ret = (net_income_ttm − dividends_paid_ttm − buyback_ttm) / AX[4]`. Score = `ret − ext` where `dA > 0.05`; 0 otherwise.
- **Variants:** (a) as above; (b) `−ext` alone where `dA > 0.05`; (c) the debt part and the equity part of `ext` as two alphas; (d) `−dA` among firms with `ext > 0.05` only; (e) capex beyond internal funds: `−max(capex_ttm − cfo_ttm, 0) / A`. Expect (a).
- **Predictions:** positive. Equity-funded growth worst, debt-funded next, self-funded neutral or good. Doubt it if self-funded growth does as badly.
- **Closest known factor / old idea:** `asset_growth` (−0.14), `dx_nef_xbrl` (0.32), `dx_acq_vs_organic_growth` (0.72). The interaction of growth with its funding is new, and is the brief's question.
- **Priority:** A.

#### FC64 · `asset_growth_by_side` — which assets grew
- **Thesis:** Growth in operating assets (working capital, plant, intangibles) is followed by low returns. Growth in cash is not.
- **Origin:** Cooper, Gulen and Schill (2008) (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `assets`, `op_lease_liab`, `cash`, `st_investments`, `current_assets`, `ppe`, `goodwill`, `intangibles` (`t_Q`).
- **Construction:** Over `AX[4]`: `d_cash = SD4(cash + st_investments)`; `d_wc = SD4(current_assets − cash − st_investments)`; `d_ppe = SD4(ppe)`; `d_int = SD4(goodwill + intangibles)`; missing components 0 except `ppe`. Score = `d_cash − (d_wc + d_ppe + d_int)`. ex-fin. NaN for the `ppe` term when it straddles 2019-01-01.
- **Variants:** (a) as above; (b) `−(d_wc + d_ppe)` (organic operating growth); (c) each component alone, four alphas; (d) eight-quarter changes. Expect (b).
- **Predictions:** positive. Doubt it if cash growth is as negative as operating growth.
- **Closest known factor / old idea:** `asset_growth` (−0.14); `dx_acq_vs_organic_growth` (0.72) split by deal against organic.
- **Priority:** B.

#### FC65 · `abnormal_capex` — capex against the firm's own norm
- **Thesis:** Firms that raise capital spending well above their own recent norm tend to over-invest, and their returns are low afterwards.
- **Origin:** Titman, Wei and Xie (2004), "Capital investments and stock returns" (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `capex_ttm`, `revenue_ttm`, `dna_ttm`, `capex_q`, `revenue_q`, `cash`, `assets` (`t_Q`).
- **Construction:** `ci = capex_ttm / revenue_ttm`. `CI = ci / mean(ci[4], ci[8], ci[12]) − 1`, clipped to [−1, 3]. Score = `−CI`. State signal.
- **Variants:** (a) as above; (b) `capex_ttm / dna_ttm` minus its mean over q−4 … q−15 (spending above replacement), sign reversed; (c) quarterly `−SUR(capex_q / revenue_q)` held 120 sessions; (d) only firms in the top half of `cash / assets` (the paper's free-cash-flow reading). Expect (a).
- **Predictions:** positive for the score. Stronger with high cash and low debt. Doubt it if firms that cut capex underperform.
- **Closest known factor / old idea:** investment; `asset_growth` (−0.14). Capex against the firm's own history, not total assets.
- **Priority:** B.

#### FC66 · `capex_restart` — the first step-up after a long drought
- **Thesis:** A firm that has spent less than its depreciation for two years and then raises capex sharply is reacting to demand it can see. This is the opposite case to habitual over-investors.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `capex_ttm`, `dna_ttm`, `capex_q`, `revenue_q` (`t_Q`).
- **Construction:** Drought: `capex_ttm / dna_ttm < 0.8` at each of q−1 … q−8. Event at `t_Q` when the drought holds and `G4(capex_q) > 0.25` and `G4(revenue_q) > 0`. Score = `min(G4(capex_q), 1)`, `HOLD(score, 120)`, 0 otherwise.
- **Variants:** drought threshold 0.8 / 1.0; drought length 8 / 6 quarters; without the revenue condition; requiring two consecutive quarters of higher capex.
- **Predictions:** positive, against the sign of FC65 for this subset. Doubt it if the events underperform like other capex increases.
- **Closest known factor / old idea:** FC65 with the opposite sign in a subset.
- **Priority:** C.

#### FC67 · `rnd_increase` — large unexpected increases in R&D
- **Thesis:** Firms that raise R&D sharply have positive abnormal returns and better operating performance for years afterwards. R&D is expensed, so the rise depresses earnings today and the market is slow to see the benefit.
- **Origin:** Eberhart, Maxwell and Siddique (2004), "An examination of long-term abnormal stock returns and operating performance following R&D increases", Journal of Finance (checked).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `rnd_ttm`, `rnd_q`, `revenue_ttm`, `gross_profit_ttm`, `assets` (`t_Q`).
- **Construction:** Eligible: `rnd_ttm / revenue_ttm ≥ 5%` and `rnd_ttm / assets ≥ 5%`. Among eligible firms with `G4(rnd_ttm) ≥ 0.05` and `rnd_ttm / assets` above its value a year earlier: score = `SD4(rnd_ttm) / A`; other firms 0. State signal.
- **Variants:** (a) as above; (b) binary, the paper's thresholds; (c) quarterly: `SUR(rnd_q / A1)`, `HOLD` 120 from `t_Q`; (d) only firms with gross margin above the 2-digit SIC median; (e) two-sided: `SD4(rnd_ttm) / A` for all eligible firms, so that cuts score low. Expect (a).
- **Predictions:** positive, slow. Stronger in the smaller half and with high gross margin. Doubt it if negative in both sub-periods.
- **Closest known factor / old idea:** `dx_innov_efficiency` (0.55), `dx_org_capital` (0.27). The change in R&D was not tested.
- **Priority:** B.

#### FC68 · `rnd_maintained_in_downturn` — research kept up while revenue falls
- **Thesis:** A firm that keeps funding research through a revenue decline shows commitment and protects future products. Reported earnings look worst exactly then.
- **Origin:** new; the SG&A analogue is Anderson, Banker, Huang and Janakiraman (2007) (from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `rnd_ttm`, `revenue_ttm`, `revenue_q` (`t_Q`).
- **Construction:** Active: `rnd_ttm / revenue_ttm ≥ 3%` and `SD4(revenue_q) < 0` in each of the last two quarters. Score = `G4(rnd_ttm) − G4(revenue_ttm)` where active, 0 otherwise.
- **Variants:** one or two quarters of decline; `G4(revenue_ttm) < −0.03` as the condition; binary (R&D not cut).
- **Predictions:** positive at 6-12 months. The opposite reading is a failure to adjust costs. Doubt it if negative.
- **Closest known factor / old idea:** `dx_opex_stickiness` (0.32, SG&A). R&D only.
- **Priority:** C.

#### FC69 · `intangible_vs_physical_tilt` — which kind of investment is growing
- **Thesis:** Physical investment is capitalised: earnings look fine and later returns are low. Intangible investment is expensed: it depresses earnings now and is under-valued.
- **Origin:** adapted from Penman and Zhang (2002) and Chan, Lakonishok and Sougiannis (2001) (both from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `rnd_ttm`, `sga_ttm`, `capex_ttm`, `acquisitions_ttm`, `assets` (`t_Q`).
- **Construction:** `I_int = rnd_ttm + 0.3 × sga_ttm` (a missing one 0; at least one required). `I_phys = capex_ttm + acquisitions_ttm` (acquisitions 0 if missing). Score = `(SD4(I_int) − SD4(I_phys)) / A`.
- **Variants:** (a) as above; (b) R&D only in `I_int`; (c) capex only in `I_phys`; (d) the four-quarter change in `I_int / (I_int + I_phys)`. Expect (a).
- **Predictions:** positive. Doubt it if the intangible leg alone is negative.
- **Closest known factor / old idea:** investment; `dx_org_capital` (0.27).
- **Priority:** B.

#### FC70 · `organic_rev_growth` — revenue growth after taking out what was bought
- **Thesis:** Revenue growth bought through deals is valued like organic growth at first, but is less persistent and comes with integration risk.
- **Origin:** adapted from old `dx_acq_vs_organic_growth`, which split asset growth.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `revenue_ttm`, `acquisitions_ttm`, `goodwill`, `intangibles`, `assets` (`t_Q`).
- **Construction:** `deal = max(acquisitions_ttm, SD4(goodwill + intangibles), 0)` (missing terms 0; this also catches stock deals). `acq_rev = 0.5 × deal × min(revenue_ttm[4] / assets[4], 2)` (the buyer's own turnover applied to the deal value; half a year of contribution on average). `g_org = (revenue_ttm − acq_rev − revenue_ttm[4]) / revenue_ttm[4]`; `g_acq = acq_rev / revenue_ttm[4]`. Score = `g_org − g_acq`, clipped to [−1, 1].
- **Variants:** (a) as above; (b) `g_org` alone; (c) `−g_acq` alone; (d) the contribution factor 1.0 instead of 0.5 (deals early in the year). Expect (a).
- **Predictions:** positive. Doubt it if `−g_acq` alone is flat or positive.
- **Closest known factor / old idea:** `dx_acq_vs_organic_growth` (0.72). This splits revenue growth rather than asset growth.
- **Priority:** B.

#### FC71 · `invest_x_profitability` — investment by firms that earn a good return
- **Thesis:** Investment is bad news only where the return on capital is poor. Expansion by a firm with a high return on its existing capital adds value, and the plain investment factor mixes the two.
- **Origin:** new; the q-theory view of investment and profitability (Hou, Xue and Zhang 2015, from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `assets`, `op_lease_liab`, `cash`, `st_investments`, `op_income_ttm`, `capex_ttm`, `dna_ttm` (`t_Q`).
- **Construction:** `OA = AX − cash − st_investments`. `inv = SD4(OA) / OA[4]`. `roic = op_income_ttm[4] / OA[4]` (profitability before the investment). `p` = cross-sectional rank (0-1) of `roic` on the panel. Score = `inv × (2p − 1)`. ex-fin.
- **Variants:** (a) as above; (b) `inv = (capex_ttm − dna_ttm) / A`; (c) `p` ranked within 2-digit SIC; (d) the low-return half only: `−inv` where `p < 0.5`. Expect (a).
- **Predictions:** positive. Investment is followed by low returns only in the low-`roic` half. Doubt it if the sign of `inv` does not depend on `p`.
- **Closest known factor / old idea:** `dx_roic_reinvestment` (0.19 best, −0.26 median) measured returns on the capital just added, after the fact. This uses profitability known beforehand.
- **Priority:** B.

#### FC72 · `lease_growth` — expansion through leases
- **Thesis:** Growing by leasing stores and facilities is investment that never shows in capex and, before 2019, never showed in assets. The same over-expansion logic applies.
- **Origin:** new.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `lease_commitments` (mostly annual), `op_lease_liab` (2019 on), `revenue_ttm`, `assets` (`t_Q`).
- **Construction:** `L = lease_commitments` when both compared periods end before 2019-01-01; `L = op_lease_liab` when both end on or after the first period in which the firm tags it; otherwise NaN. Only firms with `L / assets > 3%`. Score = `−(G4(L) − G4(revenue_ttm))`.
- **Variants:** (a) as above; (b) `−G4(L)`; (c) `−SD4(L) / A`; (d) SIC 52-59 only. Expect (a).
- **Predictions:** positive for the score. Doubt it because the `lease_commitments` tag switches in 6-8% of cases and the table changed in 2019.
- **Closest known factor / old idea:** `dx_hidden_liabilities` (0.36, a level).
- **Priority:** C.

#### FC73 · `countercyclical_investment` — when the closest peers are all expanding
- **Thesis:** The capital cycle: returns are poor after the firms that compete most directly have all added capacity, and good after they have cut. Because `KNN` peers are not the SIC industry, some of this survives the industry neutralisation.
- **Origin:** new as a signal; the capital-cycle idea is from practitioners.
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `capex_ttm`, `assets`, `op_lease_liab` (`t_Q`); `KNN` (D10).
- **Construction:** `own = SD4(capex_ttm) / A`. `peer` = the `KNN` median of the same (D10 alignment). Score = `−peer`.
- **Variants:** (a) as above; (b) `peer` = the `KNN` median of `G4(AX)`; (c) interaction: `z(own) × (−z(peer))`, cross-sectional z-scores; (d) `peer` over two years (`capex_ttm − capex_ttm[8]`). Expect (a).
- **Predictions:** positive for the score. Doubt it if nothing is left after industry neutralisation (expected breadth is low).
- **Closest known factor / old idea:** investment at industry level; the SIC version is removed by construction.
- **Priority:** C.

---

## E. Cost behaviour

#### FC74 · `oplev_x_rev_accel` — operating leverage times the revenue surprise
- **Thesis:** At a firm whose costs are mostly fixed, a revenue surprise turns into a much larger earnings change over the following quarters. The market applies a similar margin assumption to all firms.
- **Origin:** adapted from Banker and Chen (2006), "Predicting earnings using a model based on cost variability and cost stickiness", The Accounting Review (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q`, `revenue_sue` (`t_R`); `op_income_q` (`t_Q`, earlier quarters only).
- **Construction:** `cost = revenue_q − op_income_q`. `β` = the slope of `G4(cost)` on `G4(revenue_q)` over quarters q−1 … q−16 (at least 10), clipped to [0.2, 1.2], then shrunk half-way to the median `β` of the firm's 2-digit SIC on the panel. `f = 1 − β` (the fixed share). Score = `f × clip(revenue_sue, ±3)`. `HOLD(score, 60)` from `t_R`.
- **Variants:** (a) as above; (b) `f ×` the revenue acceleration of FC1(a); (c) `f` alone, a control that should be near zero; (d) negative revenue surprises only (leverage on the way down). Expect (a).
- **Predictions:** positive; more drift per unit of revenue surprise in the top third of `f` than in the bottom third. Doubt it if there is no gradient in `f`.
- **Closest known factor / old idea:** `sue_rev` (0.63), `dx_opex_stickiness` (0.32). Cost behaviour used as a multiplier on the surprise, not as a signal alone.
- **Priority:** B.

#### FC75 · `disc_expense_cut` — R&D or SG&A cut to make the quarter
- **Thesis:** When earnings rose only because research and overhead were cut while revenue did not fall, the increase was bought with future revenue. Such increases reverse.
- **Origin:** adapted from Roychowdhury (2006) and Bushee (1998) (both from memory). The benchmark here is last year's quarter, so no consensus is needed.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `net_income_q` (`t_R`); `rnd_q`, `sga_q`, `revenue_q`, `assets` (`t_Q`).
- **Construction:** `e = SD4(net_income_q) / A`. `cut = −0.75 × SD4(rnd_q + sga_q) / A` (`rnd_q` 0 for firms that never tag it; `sga_q` required), set to 0 when `G4(revenue_q) < −0.02`. Suspect when `cut > 0`, `e > 0` and `e − cut ≤ 0`. Score = `−cut` where suspect, 0 otherwise. `HOLD(score, 120)` from `t_Q`.
- **Variants:** (a) as above; (b) R&D only; (c) SG&A only; (d) every firm with `cut > 0`: `−cut`; (e) the mirror: firms with `cut < 0` and `e < 0` and `e − cut ≥ 0` (earnings fell only because spending rose), score `+|cut|`. Expect (a) and (e).
- **Predictions:** positive for the score: cutters underperform over 3-6 months, the mirror group outperforms. Doubt it if cutters outperform (the efficiency reading).
- **Closest known factor / old idea:** `dx_opex_stickiness` (0.32), `dx_penny_beat_quality` (−0.02, needed consensus).
- **Priority:** B.

#### FC76 · `sga_investment_vs_bloat` — SG&A growing ahead of sales: investment or bloat?
- **Thesis:** SG&A that grows faster than sales is investment in customers and brand at a high-margin firm, and bloat at a low-margin one. The classic signal treats both as bad.
- **Origin:** adapted from Anderson, Banker, Huang and Janakiraman (2007) and Banker, Huang and Natarajan (2011) (both from memory).
- **Type · horizon:** quality · 3-12 months
- **Inputs:** `sga_ttm`, `revenue_ttm`, `gross_profit_ttm`, `op_income_ttm`, `revenue_q`, `sga_q` (`t_Q`).
- **Construction:** `x = G4(sga_ttm) − G4(revenue_ttm)`. `q` = rank (0-1) of `gross_profit_ttm / revenue_ttm` within 2-digit SIC on the panel (operating margin where gross profit is missing). Score = `x × (2q − 1)`.
- **Variants:** (a) as above; (b) `q` from the firm's own record: the correlation over 16 quarters between `G4(sga_q)` and `G4(revenue_q)` four quarters later, ranked cross-sectionally; (c) the unconditional `−x`, as the reference. Expect (a).
- **Predictions:** positive. Doubt it if `−x` works equally in the high-margin half.
- **Closest known factor / old idea:** `dx_opex_stickiness` (0.32), which conditioned on the direction of revenue.
- **Priority:** C.

#### FC77 · `opex_spike_rebound` — one-quarter cost spikes
- **Thesis:** A one-off jump in the cost ratio (a legal charge, launch or integration costs) depresses the quarter. The market treats part of it as permanent, and the margin rebound next quarter is predictable.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `revenue_q`, `revenue_sue` (`t_R`); `op_income_q`, `sga_q`, `gross_profit_q` (`t_Q`).
- **Construction:** `r = (revenue_q − op_income_q) / revenue_q` for `revenue_q > 0`. `s = SUR(r)`. Active when `|s| > 2` and `revenue_sue > −0.5`. Score = `clip(s, −4, 4)` where active (a cost spike scores high, an unusually low cost quarter scores low), 0 otherwise. `HOLD(score, 60)` from `t_Q`.
- **Variants:** (a) as above; (b) `sga_q / revenue_q` in place of `r`; (c) the cost of sales ratio, `1 − gross_profit_q / revenue_q`; (d) threshold 1.5 / 3; (e) only in the pre-release window w = 20 before the next release. Expect (a).
- **Predictions:** positive. Opposes FC2 on its extremes; the test shows which wins there. Doubt it if spikes are followed by further weakness.
- **Closest known factor / old idea:** FC2 with the opposite sign at the extremes; `dx_gm_surprise` (0.25).
- **Priority:** C.

---

## F. Seasonality and the fiscal fourth quarter

#### FC78 · `q4_reversal` — a fourth quarter that reverses the year
- **Thesis:** Firms whose earnings change in Q1-Q3 reverses sign in Q4 do so more often than chance allows. Poor performers lift Q4 to rescue the year; strong performers hold Q4 back to build reserves. Managed Q4 earnings do not repeat.
- **Origin:** Das, Shroff and Zhang (2009), "Quarterly earnings patterns and earnings management", Contemporary Accounting Research (checked).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `net_income_q` for the four fiscal quarters (use each one's `avail` as given; the Q4 quarter is derived from the annual figure), `op_income_q`, `assets`; `FQ` (D9).
- **Construction:** At `FQ = 4`: `I` = the sum over fiscal Q1-Q3 of `SD4(net_income_q) / A`; `F = SD4(net_income_q) / A` for Q4. Up-reversal: `I < 0` and `F > 0`. Down-reversal: `I > 0` and `F < 0`. `m = min(|I|, |F|)`. Score = `−m` for an up-reversal, `+m` for a down-reversal, 0 otherwise. `HOLD(score, 120)` from the availability of the Q4 figure.
- **Variants:** (a) net income; (b) operating income (10-K dated); (c) up-reversals only; (d) only where the annual change is small, `|I + F| < 1%` (near the benchmark of last year's earnings); (e) `HOLD` 250. Expect (a).
- **Predictions:** positive for the score: up-reversals underperform over the next two to three quarters, down-reversals outperform. Doubt it if up-reversals drift up like any positive surprise.
- **Closest known factor / old idea:** post-earnings drift with the opposite sign in a subset.
- **Priority:** B.

#### FC79 · `q4_etr_trueup` — the tax rate that dropped in the last quarter
- **Thesis:** The annual tax rate is trued up in Q4. A drop from the rate used through Q3 raises annual earnings by just the amount needed in many cases, and that part does not persist.
- **Origin:** Dhaliwal, Gleason and Mills (2004), "Last-chance earnings management: using the tax expense to meet analysts' forecasts" (from memory); Schmidt (2006) (checked) on the transitory revised component.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `tax_expense_q`, `pretax_income_q`, `tax_expense_ttm`, `pretax_income_ttm`, `net_income_ttm`, `assets` (`t_Q`; the Q4 values with the 10-K); `FQ`.
- **Construction:** At `FQ = 4`: `etr3` = the sum of `tax_expense_q` over fiscal Q1-Q3 divided by the sum of `pretax_income_q` over the same (denominator positive; ratio in [0, 0.6]). `etrY = tax_expense_ttm / pretax_income_ttm` (same bounds). `effect = (etr3 − etrY) × pretax_income_ttm / A`. Score = `−effect`. Tax-act guard. `HOLD(score, 120)` from the 10-K.
- **Variants:** (a) two-sided; (b) drops only; (c) only where `0 ≤ SD4(net_income_ttm) / A ≤ 0.5%` (a small annual increase); (d) scaled by `|net_income_ttm|`. Expect (c).
- **Predictions:** positive for the score. Doubt it if the sign differs from FC16(b), which is the same idea on all revisions.
- **Closest known factor / old idea:** `dx_tax_surprise` (0.88).
- **Priority:** C.

#### FC80 · `rev_seasonality_xbrl` — the firm's seasonally strong quarter is coming
- **Thesis:** Returns are high around the release of a firm's seasonally largest quarter: investors under-weight a predictable seasonal high because the recent, lower quarters are more salient.
- **Origin:** Chang, Hartzmark, Solomon and Soltes (2017), "Being surprised by the unsurprising: earnings seasonality and stock returns" (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `revenue_q`, `net_income_q` history (20 quarters); `cfo_q`; `E_R` (D11); `FQ`.
- **Construction:** For the coming fiscal quarter k: in each of the last five fiscal years, the share of that year's revenue earned in quarter k, minus 0.25; `seas` = the mean over the years available (at least 3). Score = `seas` in the pre-release window w = 20, 0 otherwise.
- **Variants:** (a) revenue share; (b) the paper's measure: the rank of quarter k's net income among the four quarters of its year, averaged over five years; (c) w = 10 / 40; (d) cash-flow seasonality: the same on `cfo_q`, with the window ending at the expected 10-Q date (`E_R` plus the firm's median `gap`). Expect (b).
- **Predictions:** positive, concentrated at the release. Doubt it if it is flat on revenue and on earnings alike; the old version was weak.
- **Closest known factor / old idea:** `dx_ea_seasonality` (0.17), built on the earnings calendar. This uses XBRL only, a revenue measure, and the wider universe.
- **Priority:** C.

#### FC81 · `q4_big_bath_rebound` — after a kitchen-sink fourth quarter
- **Thesis:** Q4 is where year-end true-ups and write-offs go. A fourth quarter much worse than the firm's usual Q4 pattern clears the decks: later costs are lower and comparisons easier.
- **Origin:** new; the big-bath idea is standard.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `op_income_q`, `revenue_q`, `net_income_q` (`t_Q` or as given); `FQ`.
- **Construction:** At `FQ = 4`: `m4 = op_income_q / revenue_q` for Q4; `m123` = the sum of `op_income_q` over Q1-Q3 divided by the sum of `revenue_q` over Q1-Q3; `d = m4 − m123`. `norm` = the mean of `d` over the previous three fiscal years (at least 2). `bath = d − norm`. Active when `|bath| > 0.05`. Score = `−bath` where active, 0 otherwise; held on sessions 21 to 250 after the 10-K becomes usable (the first 20 are skipped, since bad news drifts first).
- **Variants:** (a) as above; (b) no skip; (c) baths only (`bath < −0.05`); (d) net income in place of operating income. Expect (c).
- **Predictions:** positive for the score, with the rebound concentrated at the next year's releases. Doubt it if baths keep drifting down past 60 sessions.
- **Closest known factor / old idea:** FC77 at the fiscal year end; `dx_goodwill_impairment_risk` (0.56) is about the write-down before it happens.
- **Priority:** C.

---

## G. Changes against peers, and nowcasts

#### FC82 · `early_reporter_nowcast` — what early reporters say about late ones
- **Thesis:** Close peers share demand and cost shocks, so the surprises of those that report first are a nowcast for those that report later. Under-reaction to that nowcast shows as drift into the late reporter's own release.
- **Origin:** Ramnath (2002), "Investor and analyst reactions to earnings announcements of related firms" (from memory). A caution: Thomas and Zhang (2008), "Overreaction to intra-industry information transfers?", Journal of Accounting Research (checked), find that late announcers' prices overreact and correct at their own release, and later work finds that effect has decayed.
- **Type · horizon:** event · weeks
- **Inputs:** peers' `revenue_sue`, `eps_sue` (each at its own `t_R`); `KNN` (D10); `E_R` (D11).
- **Construction:** Firm i is "waiting" for calendar quarter Q from the day the first of its peers reports Q until its own `t_R` for Q (its expected period end is its last period end plus 91 days; peers' period ends within ±45 days of that). `N` = the mean over peers that have reported Q of `clip(revenue_sue, ±3)`; at least 3 such peers. Score = `N` while waiting, 0 otherwise.
- **Variants:** (a) `revenue_sue`, `KNN` peers; (b) `eps_sue`; (c) 2-digit SIC peers weighted by `mcap`; (d) the news in the nowcast: `N` minus the same peers' mean surprise in the previous quarter; (e) exit two sessions before `E_R`, to separate the drift before the release from the reaction to it. Expect (a) and (d).
- **Predictions:** positive under under-reaction. Under the overreaction paper the leg before the release is already priced and the release leg is negative; (e) against (a) separates them. Stronger for late reporters in the smaller half. Doubt it if the release leg is negative.
- **Closest known factor / old idea:** the `rx_fund_*` peer-return ideas (1.2-1.7) use peers' returns. This uses peers' reported fundamentals and no returns.
- **Priority:** A. The peer ideas were the strongest in the old library, and this is their fundamental counterpart.

#### FC83 · `offcycle_nowcast` — peers whose quarter ended a month or two earlier
- **Thesis:** About a quarter of firms have fiscal quarters that do not end in March, June, September or December. A peer whose quarter ended a month earlier reports weeks before the firm does, and its quarter covers two of the same three months.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** peers' `revenue_sue`, `eps_sue` and period ends (each at its own `t_R`); 2-digit SIC and `KNN`.
- **Construction:** For firm i with upcoming period end `e_i` (last period end plus 91 days): lead peers are firms in the same 2-digit SIC whose latest reported quarter ends 20-70 days before `e_i`. Weight 2/3 if the offset is 20-45 days (two shared months), 1/3 if 46-70 days (one shared month). `N` = the weighted mean of their `clip(revenue_sue, ±3)`; at least 2 lead peers. Score = `N` from the day it is available until i's own `t_R`, 0 otherwise.
- **Variants:** (a) as above; (b) `KNN` peers; (c) `eps_sue`; (d) equal weights; (e) general overlap: any peer that has already reported a quarter sharing at least one month with i's coming quarter, weighted by the share of months in common (this nests FC82). Expect (a).
- **Predictions:** positive. Stronger where off-cycle firms are common: retail, technology hardware, semiconductors, software (SIC 35, 36, 52-59, 73). Doubt it if it adds nothing to FC82.
- **Closest known factor / old idea:** FC82. The fiscal-calendar offset is the new part.
- **Priority:** B.

#### FC84 · `share_gain_knn` — growing faster than the nearest peers
- **Thesis:** Growth relative to the firm's closest competitors, measured for the same calendar quarter, is a gain in share. Share gains persist, and the market mostly prices growth, not growth against the right benchmark.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `revenue_q`, `revenue_ttm` (own and peers', each at its own `t_R` or `t_Q`); `KNN`.
- **Construction:** `own = G4(revenue_q)`. `peer` and `iqr` = the median and interquartile range of `G4(revenue_q)` over `KNN` peers for the same calendar quarter (D10; at least 5 reported). Score = `(own − peer) / max(iqr, 0.02)`. It becomes available when both the firm and 5 peers have reported, and is updated as more peers report. State signal.
- **Variants:** (a) as above; (b) the mean of the gap over the last four quarters; (c) the change in the gap from the previous quarter; (d) 2-digit SIC peers; (e) share: the four-quarter change in the firm's `revenue_ttm` divided by the sum over itself and its peers. Expect (a) or (b).
- **Predictions:** positive. Doubt it if its correlation with plain `G4(revenue_q)` after industry neutralisation is above 0.9 and nothing is left.
- **Closest known factor / old idea:** revenue growth; `dx_moat_persistence` (0.36).
- **Priority:** B.

#### FC85 · `peer_rel_margin_change` — the margin change against peers in the same quarter
- **Thesis:** A margin move shared by close peers (input costs, the cycle) is mostly transitory. The firm-specific part reflects execution and persists.
- **Origin:** new construction; the old `droa` tested the raw change.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `op_income_q`, `revenue_q`, `gross_profit_q`, `net_income_q`, `assets` (own and peers', `t_Q`); `KNN`.
- **Construction:** `own = SD4(op_income_q / revenue_q)`. `peer`, `iqr` = the `KNN` median and interquartile range of the same for the same calendar quarter (at least 5). Score = `(own − peer) / max(iqr, 0.01)`. State signal.
- **Variants:** (a) operating margin; (b) gross margin; (c) return on assets, `SD4(net_income_q) / A`; (d) the common part as a reversal: `−peer` given to every member of the peer set; (e) 2-digit SIC peers. Expect (a).
- **Predictions:** positive for (a)-(c); (d) positive if shared margin shocks revert. Doubt it if the raw change does as well as the peer-relative one.
- **Closest known factor / old idea:** `droa` (−0.11), `dx_gm_surprise` (0.25).
- **Priority:** B.

#### FC86 · `peer_inventory_days` — an inventory build beyond the peers'
- **Thesis:** When the whole peer group is restocking, a build is not firm-specific news. A build beyond the peers' is unsold product.
- **Origin:** new; benchmarking against peers follows Kesavan and Mani (2013) (checked).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `inventory`, `cogs_ttm`, `assets` (own and peers', `t_Q`); `KNN`.
- **Construction:** Firms with `inventory / assets > 5%`. `d = 365 × inventory / cogs_ttm`; `own = SD4(d) / d[4]`. `peer`, `iqr` = the `KNN` median and interquartile range of the same for the same calendar quarter (at least 5 peers that tag inventory). Score = `−(own − peer) / max(iqr, 0.03)`. State signal.
- **Variants:** (a) as above; (b) 2-digit SIC peers; (c) the common part: `−peer` for every member (a glut across the group brings price cuts); (d) finished goods (`inv_fg`) only. Expect (a).
- **Predictions:** positive for the score. Doubt it if it is no better than FC35.
- **Closest known factor / old idea:** FC35; `dx_inventory_composition`.
- **Priority:** B.

#### FC87 · `next_q_rev_nowcast` — leading indicators of next quarter's revenue, held into the release
- **Thesis:** The balance sheet holds leading indicators of the next quarter's revenue: deferred revenue, inventory by stage, the quality of receivables, and the current trend. Combined, they give a nowcast that is earned around the next release.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `deferred_rev_cur`, `revenue_ttm`, `inv_raw`, `inv_wip`, `inv_fg`, `cogs_ttm`, `receivables`, `revenue_q` (`t_Q`); `E_R` (D11).
- **Construction:** Components, each clipped to ±3: `L1 = SUR(deferred_rev_cur / revenue_ttm)` (ASC 606 guard); `L2 = SUR((inv_raw + inv_wip) / cogs_ttm)`; `L3 = −SUR(inv_fg / cogs_ttm)`; `L4 = −SUR(receivables / revenue_q)`; `L5` = the score of FC1(a). `C` = the mean of the available components (at least 2). Score = `C` in the pre-release window w = 15, 0 otherwise.
- **Variants:** (a) as above; (b) w = 5; (c) w = 30; (d) held all quarter (a state signal from `t_Q`); (e) weights from an expanding pooled regression of the next quarter's `revenue_sue` on the components, re-estimated each 31 December on data usable by then; (f) without `L5`. Expect (a).
- **Predictions:** positive, concentrated at the release. Doubt it if there is no concentration at the release, or if (f) is flat.
- **Closest known factor / old idea:** FC12 (which uses only past surprises); `dx_def_rev_growth` (0.44).
- **Priority:** B.

#### FC88 · `peer_pair_fund_price_gap` — fundamentals moved against peers, the price did not
- **Thesis:** When a firm's fundamentals improve relative to its closest peers but its price has not moved relative to theirs, the gap tends to close. It is a pairs idea with a fundamental anchor.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `eps_sue`, `revenue_sue` (`t_R`); the score of FC2 (`t_Q`); daily returns from the price card; `KNN`.
- **Construction:** `F_i` = the mean of the centred cross-sectional ranks of `eps_sue`, `revenue_sue` and FC2 (at least 2). `dF = F_i −` the mean of `F` over `KNN` peers (same calendar quarter, at least 5). `dR` = the firm's return over sessions t−63 … t−1 minus the equal-weighted mean return of the same peers. Each session, cross-sectional z-scores `z(dF)` and `z(dR)`. Score = `z(dF) − z(dR)`, active for 40 sessions after the firm's `t_Q` and only when at least 5 peers have reported; 0 otherwise.
- **Variants:** (a) as above; (b) `dR` over 21 sessions; (c) `dR` over 126 sessions; (d) the residual of `dF` on `dR` (`cs_resid`) in place of the difference; (e) active for 20 sessions. Expect (a).
- **Predictions:** positive. Stronger for peer sets with high past return correlation. Doubt it if the whole result comes from `−z(dR)` (then it is peer reversal, which the price cluster already has).
- **Closest known factor / old idea:** `rx_fund_rev*` (peer reversal, 1.2-1.7) and FC20. The fundamental anchor is what is added.
- **Priority:** B.

---

## Conditioners

*Variables that may not predict returns alone but should change how strongly other signals work. No sign prediction. Same definitions (D1-D12) as above.*

#### FCc1 · `info_age` — how old the latest fundamental information is
- **Thesis:** A fundamental signal is strongest just after it becomes public and fades as the next report approaches. Firms have different fiscal calendars, so on any day the cross-section mixes fresh and stale numbers.
- **Origin:** new.
- **Inputs:** `since` from `lay` for `revenue_q` (gives `t_R`) and `assets` (gives `t_Q`); the period end.
- **Construction:** Three arrays: sessions since `t_R`; sessions since `t_Q`; calendar days since the period end of the latest usable balance sheet.
- **Variants:** raw; capped at 63 sessions; as a share of the firm's usual reporting cycle (sessions since `t_R` divided by sessions from `t_R` to `E_R`).
- **Should strengthen / weaken:** fresh information strengthens every drift signal here (sections A, B). Stale information should strengthen price-based reversal and weaken value and quality levels.
- **Closest known factor / old idea:** none; implicit in every `HOLD`.
- **Priority:** A.

#### FCc2 · `release_filing_gap` — how long the 10-Q came after the release
- **Thesis:** The longer the wait between release and filing, the more of the 10-Q's content is still unknown on the filing day.
- **Origin:** new.
- **Inputs:** `t_R`, `t_Q` (D2); `FQ`.
- **Construction:** `gap` for the latest quarter; the firm's median `gap` over the last 8 quarters; a flag for `gap = 0` (no separate release, or release and filing together).
- **Variants:** raw sessions; `gap` minus the firm's median (a filing later than usual is FU-S's signal; here it is only a weight); the `FQ = 4` flag.
- **Should strengthen / weaken:** long `gap` strengthens FC31-FC36, FC47 and FC48. `gap = 0` moves their news to the release day.
- **Closest known factor / old idea:** `dx_cfo_surprise_late10q`.
- **Priority:** A.

#### FCc3 · `filing_crowding` — how many firms filed on the same day
- **Thesis:** Attention is limited. On the peak days of the filing season (around the 40-day deadline) each 10-Q gets less of it, so under-reaction is larger.
- **Origin:** adapted from Hirshleifer, Lim and Teoh (2009), "Driven to distraction", and DellaVigna and Pollet (2009) on Fridays (both from memory).
- **Inputs:** `clean/sec/filings.parquet` (form, filing date, acceptance time).
- **Construction:** For each 10-Q or 10-K: the number of 10-Q and 10-K filings by universe members with the same `t_Q`; the same count within the 2-digit SIC; a Friday flag; a flag for acceptance after 16:00 New York time.
- **Variants:** raw count; the percentile of the count within the last 250 sessions; the count weighted by `mcap`.
- **Should strengthen / weaken:** strengthens all section B signals and FC10; weakens the share of the reaction that lands on the first session.
- **Closest known factor / old idea:** none in the fundamentals library.
- **Priority:** B.

#### FCc4 · `op_leverage` — the share of costs that is fixed
- **Inputs / construction:** `f` from FC74 (the firm's cost elasticity over 16 quarters, shrunk to its industry).
- **Thesis:** With high fixed costs, revenue news matters more for earnings, and earnings are more cyclical.
- **Origin:** Banker and Chen (2006) (from memory).
- **Variants:** raw `f`; the industry median only; a version from `sga_q` alone.
- **Should strengthen / weaken:** strengthens revenue-based signals (FC1(a), FC11, FC82-FC84) and macro or demand signals from other clusters; weakens margin signals as a sign of skill.
- **Closest known factor / old idea:** `dx_opex_stickiness`.
- **Priority:** B.

#### FCc5 · `earnings_persistence` — how persistent and how volatile the firm's earnings changes are
- **Inputs / construction:** `ρ*` and the 8-quarter standard deviation of `SD4(net_income_q) / A` from FC21.
- **Thesis:** A surprise means more where earnings are stable and changes persist.
- **Origin:** Cao and Narayanamoorthy (2012) (checked).
- **Variants:** the same on revenue; 12 or 16 quarters; a loss-quarter share over 8 quarters.
- **Should strengthen / weaken:** high persistence and low volatility strengthen every surprise and drift signal; low persistence strengthens the reversal theses (FC15, FC19, FC77).
- **Closest known factor / old idea:** earnings stability (FU-Q).
- **Priority:** A.

#### FCc6 · `peer_dispersion` — how much the peers' results disagree this quarter
- **Inputs / construction:** The interquartile range, over `KNN` peers that have reported the same calendar quarter, of `revenue_sue` and of `G4(revenue_q)` (D10; at least 5).
- **Thesis:** When peers' results scatter widely, common shocks explain little and firm-specific news matters more; nowcasts from peers are less reliable.
- **Origin:** new.
- **Variants:** 2-digit SIC peers; dispersion of margin changes; the change in dispersion from the previous quarter.
- **Should strengthen / weaken:** high dispersion weakens FC82, FC83 and FC87 and strengthens FC84-FC86 and the firm's own surprise.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### FCc7 · `loss_and_growth_stage` — which numbers matter for this firm
- **Inputs / construction:** Flags on the panel: `net_income_ttm < 0`; `cfo_ttm − capex_ttm < 0`; `G4(revenue_ttm) > 0.30`; `rnd_ttm / revenue_ttm > 0.10`; the number of consecutive loss quarters (cap 12).
- **Thesis:** Revenue and cash burn carry the news at early-stage and loss-making firms; margins and accruals carry it at mature firms.
- **Origin:** new; see FC11.
- **Variants:** a continuous version (ranks of each).
- **Should strengthen / weaken:** loss and growth flags strengthen revenue signals and FC45; weaken EPS-based surprises, accrual signals scaled by earnings (FC52) and tax signals.
- **Closest known factor / old idea:** `dx_runway_offering_risk`.
- **Priority:** B.

#### FCc8 · `comparability_break` — is this year-on-year comparison clean?
- **Inputs / construction:** Flags per firm-quarter: the comparison straddles an ASC 606 or ASC 842 adoption (D7); either period falls in the tax-act window; a deal in the last four quarters (`acquisitions_ttm / A > 5%` or `SD4(goodwill) / A > 5%`); a fiscal-year change (a 10-KT or 10-QT in `facts.parquet` in the last 8 quarters); the winning tag of `revenue` changed between the two periods.
- **Thesis:** A change measured across a break in accounting or in the firm's perimeter is partly an artefact.
- **Origin:** new.
- **Variants:** a count of flags; each flag alone.
- **Should strengthen / weaken:** weakens every change signal in this file; the deal flag in particular weakens the accrual and investment signals.
- **Closest known factor / old idea:** `dx_reporting_opacity` (0.28).
- **Priority:** A.

#### FCc9 · `fiscal_position` — fiscal quarter and fiscal calendar
- **Inputs / construction:** `FQ` (D9) as four dummies; a flag for a fiscal year not ending in December; the month offset of the firm's quarter end from the calendar quarter (0, 1 or 2).
- **Thesis:** Q4 numbers are audited, derived by subtraction and filed later; Q1 carries the year's first cost and tax estimates; off-cycle firms report when few others do.
- **Origin:** Rangan and Sloan (1998) (checked through citing sources).
- **Variants:** dummies; the off-cycle flag interacted with the number of peers reporting that week.
- **Should strengthen / weaken:** `FQ = 4` weakens surprise drift (FC28) and strengthens the 10-K-date signals; off-cycle strengthens attention to the firm's own release and makes it a lead peer (FC83).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### FCc10 · `tenq_news_magnitude` — how much the 10-Q differed from what the release implied
- **Inputs / construction:** The absolute value of FC34's residualised composite `r`; also the number of its components with `|SUR| > 2`.
- **Thesis:** A filing with nothing new confirms the release; a filing with much new raises uncertainty about the firm's numbers.
- **Origin:** new.
- **Variants:** absolute value; squared; the count of large components.
- **Should strengthen / weaken:** a quiet filing strengthens the continuation of the release-day surprise (FC6, FC48); a noisy one weakens it and may strengthen short-horizon reversal after the filing.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### FCc11 · `seasonality_strength` — how seasonal the business is
- **Inputs / construction:** Over the last 20 quarters (at least 12): the share of the variance of `ln(revenue_q / revenue_q[1])` explained by quarter-of-year dummies.
- **Thesis:** In strongly seasonal firms year-on-year measures are the only meaningful ones, and base effects are large.
- **Origin:** new.
- **Variants:** on `net_income_q / A1`; on `cfo_q / A1`.
- **Should strengthen / weaken:** strengthens FC13, FC19 and FC80; weakens any sequential measure and FC31's cash-flow surprise where the seasonal pattern of working capital is strong.
- **Closest known factor / old idea:** `dx_ea_seasonality`.
- **Priority:** C.

#### FCc12 · `peer_investment_cycle` — how hard the peer group is investing
- **Inputs / construction:** `peer` from FC73 (the `KNN` median of `SD4(capex_ttm) / A`); also the 2-digit SIC median of `G4(AX)`.
- **Thesis:** High margins persist when peers are not adding capacity and fade when they are.
- **Origin:** the capital-cycle idea (practitioner).
- **Variants:** one or two years; capex or total assets.
- **Should strengthen / weaken:** heavy peer investment weakens margin and profitability drift (FC2, FC8) and strengthens FC25; light investment does the reverse.
- **Closest known factor / old idea:** investment at industry level.
- **Priority:** C.

#### FCc13 · `recurring_share` — how much of revenue is contracted in advance
- **Inputs / construction:** `rec = deferred_rev_cur / revenue_ttm` and `rpo / revenue_ttm` on the panel (NaN where not tagged).
- **Thesis:** Contracted revenue makes surprises persistent and makes billings the leading number.
- **Origin:** new; see FC27.
- **Variants:** a binary cut at 0.15; treating untagged as 0.
- **Should strengthen / weaken:** strengthens revenue surprise drift, FC37 and FC87; weakens inventory signals.
- **Closest known factor / old idea:** `dx_def_rev_growth`.
- **Priority:** C.

#### FCc14 · `accrual_intensity` — how much of earnings is accrual, in absolute terms
- **Inputs / construction:** The mean over 8 quarters of `|net_income_q − cfo_q| / A1`.
- **Thesis:** Where accruals are large in either direction, earnings are a noisier measure of performance.
- **Origin:** new; related to accrual quality (Dechow and Dichev 2002, from memory).
- **Variants:** the standard deviation of `(net_income_q − cfo_q) / A1` instead of the mean absolute value.
- **Should strengthen / weaken:** weakens EPS-based surprises; strengthens cash-flow signals (FC31, FC32, FC40) and FC10.
- **Closest known factor / old idea:** `accruals`; accrual quality belongs to FU-Q as a level.
- **Priority:** B.

#### FCc15 · `statement_coverage` — how much of the statements the firm tags
- **Inputs / construction:** The number of the items in sections 1 and 3 of the card with a value in the latest period, divided by the median of that count in the firm's 2-digit SIC; and its change over four quarters.
- **Thesis:** Sparse tagging means a thinner information set for machine readers and less reliable composites here.
- **Origin:** new.
- **Variants:** core items only; extended items only.
- **Should strengthen / weaken:** low coverage weakens every composite (FC3, FC18, FC34, FC41, FC87); it may strengthen under-reaction to the headline numbers.
- **Closest known factor / old idea:** `dx_reporting_opacity` (0.28).
- **Priority:** C.

---

## Cross-source ideas

1. **Consensus against the seasonal random walk** (earnings estimates). The XBRL surprise minus the consensus surprise: where the firm beat last year but not the consensus, the "surprise" in FC6, FC12 and FC21 was expected. The gap itself may be a signal.
2. **Confirmed release dates** (earnings calendar). Replace the estimated `E_R` in FC12, FC13, FC80, FC82, FC83 and FC87 with confirmed dates.
3. **Did the release include the full statements?** (filings text, exhibit 99.1). Split FC31-FC36 and FC47 by whether the balance sheet and cash-flow statement were already in the release. This is the cleanest test of the whole of section B.
4. **Price reaction on the filing day** (prices, intraday bars). FC34's composite against the return from the 10-Q's acceptance time to the close: large news with no reaction should drift most. EDGAR acceptance times would also allow an intraday version.
5. **Supply-chain links** (peer and link graphs). Customers' inventory build and capex growth as a nowcast for suppliers' revenue; suppliers' receivables against customers' payables; FC82 run over customer-supplier links instead of `KNN`.
6. **Better peer sets** (peer graphs). The fundamental-similarity and text-based graphs in place of `KNN` in FC82-FC88, FC73 and FCc6.
7. **Short interest and ownership** (short interest, 13F). Accrual and beat-composition signals (FC33, FC41, FC56) conditioned on whether short sellers are already positioned; FC22 conditioned on index and quality-fund ownership before the crossing.
8. **Insider trades.** Discretionary cuts (FC75) and overproduction (FC56) with insider selling; a capex restart (FC66) or sustained R&D (FC68) with insider buying.
9. **Input costs and currencies** (macro, ETFs, geographic segments). Split a margin change into the part explained by commodity or currency moves (transitory, shared with peers) and the rest; this sharpens FC2, FC85(d) and FC46.
10. **Options.** Implied volatility before the 10-Q date for firms where much is still unknown (long `gap`, volatile accruals): is the filing day under-priced as an event?
11. **News and LLM scores.** Whether the release or the call flagged one-off items (FC15, FC41, FC77), and whether guidance agrees with the nowcast of FC87.
12. **Analyst coverage** as a conditioner for all 10-Q-date and peer nowcast signals: they should be stronger where few analysts read the filing.

---

## For another fundamentals agent

**FU-S (structure, actions, reporting):**
1. EPS growth that came from a smaller share count rather than from net income (`SD4(eps_q)` against `SD4(net_income_q)` per split-adjusted share).
2. The change in the implied interest rate (`interest_expense_q` over average debt) as news on the 10-Q date, especially in 2022-2023.
3. The first quarter in which a firm tags an impairment or restructuring charge, as an event; this would complement FC81.
4. Goodwill or total assets jumping with little cash paid (stock deals), by quarter.
5. Growth measured on restated comparatives against growth on first-reported ones: when last year's quarter is revised down in the new filing, reported growth is flattered (needs the vintage tables).
6. The release-to-filing gap lengthening against the firm's own norm (used here only as a weight, FCc2).

**FU-Q (levels):**
7. The change in unrecognised tax benefits as a sign of tax aggressiveness (annual).
8. Stability of margins and of earnings as a level; FC30 and FCc5 are the growth-side cousins.

---

## Open questions and data we lack

**Unclear or possibly wrong in the card or brief**
- **Fiscal Q4 dating.** The card says release-dated items are usable from the release, and also that a derived quarter is usable when both of its filings are. Fiscal Q4 is derived (annual minus three quarters). It is not clear whether the Q4 `net_income_q`, `eps_q` and `revenue_q` are dated by the Q4 release or by the 10-K. FC28, FC78 and FC81 depend on it; I wrote them to use the `avail` in the table as given.
- **`earnings_ann`.** "Value = that day's number" does not say which number. I used only its date.
- **Quarterly rows for flows.** I assumed every flow item in sections 1 and 3 has `_q` and `_ttm` rows in the tables (`cfo_q`, `capex_q`, `op_income_q`, `gross_profit_q`, `cogs_q`, `sga_q`, `rnd_q`, `dna_q`, `sbc_q`, `tax_expense_q`, `pretax_income_q`, `buyback_q` and so on), although only a few are on the panel list in section 7.
- **Accounting-change dates.** The card gives ASC 606 as 2018 and ASC 842 as 2019. Adoption was by fiscal year (years starting after 15 December 2017 and 2018), so a guard on 1 January is off by up to 11 months for off-cycle firms. A per-company adoption period would be better.
- **Horizon.** The brief gives FU-C "days to 6 months". Several accrual and investment theses are naturally 6-12 months; I kept them and labelled them 3-12 months.
- **Filing-day timing.** Statement items are usable the day after the filing date even when the filing was accepted early in the day. That is safe, but for the days-to-weeks signals in section B it gives away up to one session. Using the acceptance time, as the segment table does, would help.

**Data that would make this cluster more useful**
- A flag per release for whether it contained a balance sheet and a cash-flow statement (from exhibit 99.1). Without it, section B cannot separate "new on the filing day" from "already public".
- The working-capital lines of the cash-flow statement (changes in receivables, inventories, payables). They give accruals free of acquisitions and currency effects, which balance-sheet differences are not.
- Other comprehensive income, for FC46; and the lines between operating income and pretax income (interest income, gains and losses, equity-method income, discontinued operations), for FC15 and FC41.
- The right-of-use asset, to remove the ASC 842 step exactly; `AX` is an approximation.
- A fiscal-period label (`fp`) and fiscal-year-end month in the statement tables; D9 infers them.
- Advertising expense, capitalised software, inventory reserves, order backlog before 2018, and employee counts before 2020.
- Segments for the full top 2,000, to run FC1, FC3 and FC84 at segment level.

---

## Second-pass record

First pass: 143 theses. Kept as blocks: 88. Merged as variants: 27. Dropped: 20. Handed to FU-S and FU-Q: 8 (listed above).

**Merged into a surviving thesis (27)**

| First-pass idea | Now in |
|---|---|
| Gross-profit and operating-income acceleration | FC1 (b, c) |
| Cash-flow acceleration | FC1 (e) |
| Revenue surprise against a three-year sequential norm | FC1 (f) |
| Twin-momentum moving-average trend | FC8 (e) |
| Count of quarters with growth (consistency) | FC6 (e) |
| Change in profit margin, the other DuPont leg | FC9 (e) |
| Revenue share of the peer set | FC84 (e) |
| Free-cash-flow surprise at the 10-Q | FC31 (d) |
| Free cash flow or operating income crossing zero | FC22 (c, d) |
| Tax rate reverting to the firm's norm | FC16 (d) |
| Pretax and EBITDA surprise | FC14 (b, c) |
| Lag-four surprise reversal alone | FC12 (e) |
| Accrual reversal timed to the release | FC50 (c) |
| Capex against depreciation | FC65 (b) |
| Capex beyond internal funds | FC63 (e) |
| Trend in stock-compensation intensity | FC42 (c) |
| One-off collapse in gross margin | FC77 (c) |
| Cash-flow seasonality | FC80 (d) |
| Change in return on assets against peers | FC85 (c) |
| Warranty spike | FC43 (c) |
| Intangibles growing without a deal | FC59 (b) |
| Shift toward non-current deferred revenue | FC37 (d) |
| Raw materials as a lead indicator | FC55 (c, d) |
| Drift in narrowing losses | FC21 (d) |
| Extrapolation of past sales growth | FC24 (e) |
| First-fiscal-quarter surprises | FC28 (c) |
| Cash flow from liquidating working capital | FC40 (c) |

**Dropped (20)**

| First-pass idea | Reason |
|---|---|
| Plain XBRL earnings-surprise drift | old `sue` unchanged; a known factor with nothing added |
| Plain asset growth | old `asset_growth` unchanged |
| Plain gross-margin surprise | old `dx_gm_surprise` unchanged |
| Plain DSO shock | old `dx_dso_shock` unchanged (it survives as a leg of FC18 and FC36) |
| Plain deferred-revenue growth | old `dx_def_rev_growth` unchanged |
| SG&A stickiness by the direction of revenue | old `dx_opex_stickiness` unchanged |
| Return on the capital just added | old `dx_roic_reinvestment` unchanged |
| Surprise minus the 2-digit SIC mean surprise | identical to the raw surprise after industry neutralisation |
| Capital cycle at SIC-industry level | removed by industry neutralisation; kept with `KNN` peers (FC73) and as FCc12 |
| Employee growth | not tagged before 2020 |
| Advertising cuts | no item on the card |
| Order backlog before 2018 | no item on the card |
| Changes in the LIFO reserve | no item on the card |
| Fourth-quarter inventory write-downs | no item on the card |
| Changes in pension cost | too sparse on the card |
| A base-effect rule for 2020-2021 | built around one known episode; generalised as FC19 |
| Changes in short-term borrowing | the card says these flows are not available |
| Purchases growth (cost of sales plus inventory change) | algebraically the inventory build |
| Change in the cash conversion cycle | the sum of legs already present; old `dx_ccc_spread` |
| Release numbers against 10-Q numbers | hidden by the first-reported rule; the vintage version is FU-S's |
