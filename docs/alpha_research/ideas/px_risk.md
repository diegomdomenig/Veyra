# Alpha ideas: daily prices and volume, risk, volatility and the shape of returns (PX-R)

*Ideation agent PX-R, round 2 (top 2,000, 2012-2023). Written before any data was seen, as of the end of 2023. No statistics on returns were computed. Papers marked "checked" were found by web search; the rest are cited from memory.*

## Summary

**67 theses** survived the second pass, plus **20 conditioners** (listed separately, no sign predicted). The first pass had 166 ideas; the appendix shows what happened to each group.

| Type | Weeks or less | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|
| Risk premium | 0 | 9 | 18 | 27 |
| Reversal and overreaction (incl. lottery overpricing) | 5 | 10 | 10 | 25 |
| Event-driven | 4 | 2 | 1 | 7 |
| Drift | 2 | 3 | 0 | 5 |
| Interaction (a conditioner built into the score) | 1 | 2 | 0 | 3 |
| **Total** | **12** | **26** | **29** | **67** |

- "Weeks or less" is 11 theses at 1-4 weeks and one at days (PR17).
- No relative-value or pairs theses: that type belongs to PX-A.
- Priority: 7 A, 32 B, 28 C. The A theses are PR2, PR3, PR17, PR20, PR37, PR46 and PR58.
- Conditioners: 11 A, 8 B, 1 C, ranked by usefulness to other signals.

**How this catalogue deals with the neutraliser.** The evaluator removes industry (2-digit SIC), 252-session beta, log 63-session volatility and log market cap from every score by linear regression (`src/veyra/research/risk.py`, set `core`). So a plain volatility or beta level is removed before it is tested. The theses here are built on what is left:

- the *composition* of risk (overnight or intraday, upside or downside, jump or diffusive, noise or information);
- *changes* in risk, measured against the stock's own history;
- *non-linear* and *interaction* forms that a linear regression does not remove;
- *exposures* to market-wide risk (variance, liquidity, tails);
- *events* in risk (spikes, crushes, predictable jump days).

Each block says whether the variable should predict **returns**, or only **risk** (useful for sizing and as a model input).

## Notation used in every block

- `t` is the score day. Every window ends at session t−1: a "W-window" is sessions t−W … t−1. Nothing from session t is used.
- `r` = `ret`, with `ret_suspect` bars set to NaN. `lr` = ln(1 + r). `r_on`, `r_id`, `r_vwap` are the card's return pieces, masked the same way and used in logs.
- `m` = equal-weighted mean of `r` over `primary` members (the library's `Ctx.mkt`). `I_i` = equal-weighted mean `r` of stock i's `sic2` group, leaving i out; where the group has fewer than 5 members, `I_i = m`.
- `e` = residual return: `e_s = r_s − b·m_s − c·(I_s − m_s)`, with `(b, c)` from a 252-session OLS ending at s−1 (at least 120 observations). `e_s` is therefore out of sample.
- `σ_W` = standard deviation of `lr` over a W-window. `iv_W` = standard deviation of `e` over a W-window. `R(S, L)` = ln(iv_S / iv_L), where iv_L is measured over the L sessions *before* the S-window (no overlap).
- A window statistic needs at least 70% valid observations, otherwise NaN.
- Range variance of one session, from that session's as-traded prices: `PK = ln(high/low)² / (4 ln 2)` (Parkinson); `GK = 0.5·ln(high/low)² − (2 ln 2 − 1)·ln(close/open)²` (Garman-Klass).
- `dv` = dollar volume. `A = 10⁶·|r| / dv` (daily Amihud). `A_oc = 10⁶·|r_id| / dv` (open-to-close Amihud).
- `mcap` = point-in-time market cap, lagged one session. `to = dv / mcap` (turnover), capped at 0.5; this is the library's `px_price.turnover`.
- `CGO` = capital-gains overhang: (P − RP) / P, where the reference price RP is the turnover-weighted average of past prices over 756 sessions (weights `to_s·Π_{u>s}(1 − to_u)`), on the `logp` scale. The library's `px_price.overhang` gives the gain and loss parts; CGO = gain + loss.
- `SMAX` = mean of the 5 largest `r` in a 21-window, divided by σ_63 (the old `max5`).
- **Half L** = universe ranks 1-1,000; **half S** = ranks 1,001-2,000.
- `xr(x)` = cross-sectional rank among members on day t, mapped to [−0.5, +0.5]. `z(x)` = cross-sectional z-score after winsorising at the 1st and 99th percentiles. `x ⟂ y` = the residual of a cross-sectional OLS of x on y and a constant, among members that day.
- Unless a block says otherwise the final score is `xr(raw)`, NaN means no position, and high score = expected to outperform.
- In **Predictions**, "positive" means the score *as built* should be followed by higher returns; the words in brackets say what that means for the underlying variable.
- In **Closest known factor / old idea**, numbers in brackets are the old best gross Sharpe ratios from the brief (top 1,000, 2012-2019).

**Market-level series** (one value per session, known at that session's close):

- `u_MV` (market variance shock): MV_s = SPY's GK variance plus its squared overnight log return; `u_MV,s = ln(MV_s) − mean of ln(MV)` over s−21 … s−1.
- `u_CIV` (common idiosyncratic variance shock): CIV_s = cross-sectional mean of e_s² over primary members, winsorised at that day's 99th percentile; `u_CIV,s = ln(CIV_s) − mean of ln(CIV)` over s−21 … s−1.
- `AC` (average correlation proxy): variance of `m` over 21 sessions divided by the mean of the members' own 21-session variances.
- `u_L` (market liquidity shock): ML_s = cross-sectional median of ln(A_s) over primary members with dv > 0; `u_L,s = −(ML_s − mean of ML over s−21 … s−1)`. Positive = the market became more liquid.
- `STRESS_t` = 1 if SPY's 21-session realised volatility at t−1 is above the 80th percentile of its trailing 504 sessions, or SPY is 8% or more below its 126-session high; else 0.

---

## A. Volatility: level done cleanly, composition and changes

#### PR1 · `ivol_vwap_clean` — idiosyncratic volatility without the closing-price noise
- **Thesis:** Part of measured idiosyncratic volatility is bid-ask bounce and closing-auction noise, which is a liquidity effect with the opposite expected sign. Volatility of VWAP-to-VWAP residuals isolates the "true" speculative volatility that the low-risk anomaly is about.
- **Origin:** adapted from Ang, Hodrick, Xing & Zhang (2006) and Han & Lesmond (2011) (from memory); VWAP construction new.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `r_vwap`, `sic2`, `primary`; bars to t−1.
- **Construction:** m_v = equal-weighted mean of `r_vwap`; I_v the industry analogue. e_v = residual of `r_vwap` on m_v and (I_v − m_v), 252-session rolling OLS as for `e`. Raw = −ln(std of e_v over W). Score = xr(raw). VWAP that is a daily-bar fallback is set to NaN.
- **Variants:** W = 21, 63 (expected best: matches the neutraliser's window, so only the VWAP-versus-close difference remains), 126; residuals from 5 principal components instead of market + industry; cross-sectional-rank volatility (std of the daily cross-sectional percentile of `r`, robust to outliers); raw ⟂ SMAX.
- **Predictions:** positive score = low clean ivol outperforms. Stronger in half S and in the top ivol quintile (short leg). **Returns and risk.** Doubt it if the close-based old `ivol` beats it at every W, which would mean the anomaly *is* the noise.
- **Closest known factor / old idea:** low volatility; old `ivol` (0.94), which used 21-session close-to-close industry-relative returns. New: bounce-free returns, and a clean split from PR9.
- **Priority:** B. Sound, but close to a known factor; the value is in the comparison with PR9.

#### PR2 · `lowrisk_short_leg_kink` — the low-risk anomaly as a kink, not a slope
- **Thesis:** The low-risk anomaly comes from the most speculative names, which are overpriced and hard to short; below the top quintile, risk is priced roughly flat. A linear volatility neutraliser removes the slope but leaves the kink.
- **Origin:** adapted from Stambaugh, Yu & Yuan (2015) and Bali, Cakici & Whitelaw (2011) (from memory); kinked form new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`, `dv`, `mcap`; bars to t−1.
- **Construction:** p_x = cross-sectional percentile (0-1) of x among members. Raw = −[max(0, p_iv63 − 0.8) + max(0, p_SMAX − 0.8) + max(0, p_to63 − 0.8)] / 0.2, where to63 is the 63-session mean turnover. Stocks below all three kinks score 0. Score = raw minus its cross-sectional mean.
- **Variants:** kink at 0.7, 0.8 (expected best), 0.9; each component alone; a smooth version, −(p_iv63)⁴.
- **Predictions:** positive (the kinked tail underperforms). Stronger in half S, after market run-ups, and in names with low price. **Returns.** Doubt it if the long-short return comes evenly from both sides of the kink, or if it vanishes once linear `resvol` is removed.
- **Closest known factor / old idea:** low volatility, MAX; old `ivol`, `max5` (0.67). New: tests the tail only, which is what survives the neutraliser.
- **Priority:** A. Directly matched to how the book is built; cheap to test.

#### PR3 · `ivol_term_structure` — volatility against the stock's own norm
- **Thesis:** A jump in a stock's idiosyncratic volatility above its own norm marks a burst of disagreement and attention; with short-sale limits the optimists set the price, and it drifts down as the burst fades.
- **Origin:** adapted from Ang et al. (2006) and Miller (1977) (from memory); self-normalised ratio new.
- **Type · horizon:** reversal/overreaction · weeks
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Raw = −R(S, L) = −ln(iv_S / iv_L), non-overlapping windows. Score = xr(raw).
- **Variants:** (S, L) = (5, 63), (21, 252) (expected best), (10, 126); upside only, −max(R, 0); "unexpected" volatility: actual ln(iv_21) minus a pooled HAR forecast from ln iv_5, ln iv_21, ln iv_126 as of t−22, coefficients refitted each formation date on an expanding window; stock shock minus the median shock of its `sic2` group.
- **Predictions:** positive (volatility spike → underperformance). Stronger in half S, for high turnover, and when the spike came with a price *rise*. **Returns and risk** (it also forecasts that volatility falls back). Doubt it if the sign flips between (5, 63) and (21, 252), or if it is only the 5-session reversal in disguise (check after removing `rev`).
- **Closest known factor / old idea:** low volatility. Under the 63-session volatility neutraliser the old `ivol` (0.94) is already close to this ratio; here it is made explicit and given proper lookbacks.
- **Priority:** A. Probably the real content of the old `ivol` result.

#### PR4 · `vol_crush_all_clear` — drift after uncertainty resolves
- **Thesis:** While a stock's volatility is elevated, risk-limited investors stay away. When volatility falls back from a spike, they return gradually, and the price recovers the uncertainty discount.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** For each session s let R_s = ln(iv_5 ending at s / iv_126 ending at s−5). Peak = max of R_s over s ∈ [t−63, t−11]. Raw = max(0, Peak − R_{t−1}) if Peak ≥ ln 1.75, else 0. Score = raw minus its cross-sectional mean, then ⟂ the 63-session cumulative `e`.
- **Variants:** peak threshold ln 1.5, ln 1.75, ln 2.5; split by the sign of the cumulative `e` over the 5 sessions ending at the peak (expected best: after a *negative* spike); look-back for the peak 42 or 126 sessions.
- **Predictions:** positive. Stronger after negative-news spikes, in half S, and when volume has also normalised. **Returns.** Doubt it if returns are no better than for names still at their peak.
- **Closest known factor / old idea:** none close; PR3 is the opposite phase of the same cycle. Short-term reversal overlaps after negative spikes, hence the residualisation.
- **Priority:** B. New and has a clear mechanism; the state definition may need tuning.

#### PR5 · `vol_trend_slope` — a slow rise in risk
- **Thesis:** A steady climb in idiosyncratic volatility over many months signals a deteriorating or more uncertain business that investors re-price slowly.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Sample ln(iv_21) every 21 sessions at t−1, t−22, …; fit an OLS line on the last K points; slope = b. Raw = −b ⟂ [cumulative lr over the same span]. Score = xr(raw).
- **Variants:** K = 6, 12 (expected best), 24; range-based volatility (21-session mean of PK) in place of iv_21; slope scaled by the residual standard error (a t-statistic).
- **Predictions:** positive (rising risk → underperformance). Stronger in half S and in loss-making or young firms (not observable here; proxy: low price, high ivol). **Returns and risk.** Doubt it if the effect disappears after the residualisation on past return (then it is only the leverage effect of losers).
- **Closest known factor / old idea:** momentum (losers get more volatile). New: the volatility path itself, net of the return.
- **Priority:** B.

#### PR6 · `vol_of_vol_range` — uncertainty about risk, from daily ranges
- **Thesis:** Investors dislike not knowing how risky a stock is; yet stocks with unstable volatility have been found to earn *less*, consistent with optimists setting prices when risk is ambiguous.
- **Origin:** Baltussen, van Bekkum & van der Grient (2018), JFQA (checked); they used option-implied volatility, the range version is new.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `high`, `low`, `r_on`; bars to t−1.
- **Construction:** v_s = ln(5-session mean of (PK + r_on²) ending at s). vov_W = std of v_s over a W-window, sampled every 5 sessions. Raw = −vov_W ⟂ ln σ_63. Score = xr(raw).
- **Variants:** W = 63, 126 (expected best), 252; std of the 21-session change in ln σ_21 over 504 sessions; skewness of the changes in v (volatility that jumps up).
- **Predictions:** positive (unstable volatility underperforms). Stronger in half S. **Returns and risk.** Doubt it if the sign differs between W = 63 and 252.
- **Closest known factor / old idea:** old `vol_of_vol` used 5-minute bars to 15:30 from 2011. This uses daily ranges, so it has history from 2004 and covers every new name.
- **Priority:** B.

#### PR7 · `semivar_asym_long` — whose volatility is it: downside or upside?
- **Thesis:** Two stocks with the same volatility differ in how it is split. Investors pay up for upside volatility and demand a premium for downside volatility.
- **Origin:** adapted from Bollerslev, Li & Zhao (2020), JFQA (checked), who use intraday data at a weekly horizon; the long-window daily version is new.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** DS_W = Σ e²·1[e < 0] / Σ e² over a W-window. Raw = DS_W ⟂ [Σ e over the window]. Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; total returns `lr` in place of `e`; skip the latest 21 sessions.
- **Predictions:** positive (downside-heavy volatility outperforms). Stronger among high-volatility names, where the split matters. **Returns.** Doubt it if the sign changes with W, or if it is fully explained by PR41.
- **Closest known factor / old idea:** idiosyncratic skewness; old `dx_exp_idio_skew` (0.38). New: a variance split, more stable than a third moment.
- **Priority:** B.

#### PR8 · `rsj_halfday` — signed variation over the last weeks, from half-day returns
- **Thesis:** When most of a stock's recent variance came from up-moves, attention-driven buyers have pushed it too far; it gives the gain back over the next weeks.
- **Origin:** Bollerslev, Li & Zhao (2020) (checked); using overnight and intraday returns as two observations per day is new.
- **Type · horizon:** reversal/overreaction · weeks
- **Inputs:** `r_on`, `r_id`; bars to t−1.
- **Construction:** Over a W-window pool x = {ln(1+r_on), ln(1+r_id)} (2W observations). RSJ = (Σ x²·1[x>0] − Σ x²·1[x<0]) / Σ x². Raw = −RSJ ⟂ [Σ lr over the window]. Score = xr(raw).
- **Variants:** W = 5, 10, 21 (expected best after residualisation); without the residualisation (overlaps reversal); market-adjusted x (x − b·market piece).
- **Predictions:** positive (negative RSJ outperforms). Stronger in half S and in high-turnover names. **Returns.** Doubt it if nothing is left after removing the window's return.
- **Closest known factor / old idea:** short-term reversal; old `rev_5d` (0.74), `rev_21d` (0.94). New: the *shape* of the move, net of its size.
- **Priority:** B.

#### PR9 · `close_noise_share` — how much of the variance is closing noise
- **Thesis:** The gap between close-to-close and VWAP-to-VWAP variance measures transitory noise at the close. Holders of noisy-close stocks bear a real cost and are paid for it before costs.
- **Origin:** new; related to Asparouhova, Bessembinder & Kalcheva (2013) on noisy prices (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `ret`, `r_vwap`, `r_on`, `r_id`; bars to t−1.
- **Construction:** N_W = ln(var_W(lr) / var_W(ln(1 + r_vwap))). OVS_W = Σ r_on² / (Σ r_on² + Σ r_id²). Raw = N_W ⟂ [OVS_W, ln σ_63]. Score = xr(raw). NaN where VWAP is a daily-bar fallback.
- **Variants:** W = 63, 126 (expected best), 252; change, N_63 − N_252 (a rising noise share is a liquidity shock, expected sign negative, see PR58).
- **Predictions:** positive, small. Stronger in half S. **Returns (weak) and a strong conditioner** for close-based reversal signals. Doubt it if it is unrelated to dollar volume and spread proxies (then it is not measuring liquidity).
- **Closest known factor / old idea:** illiquidity premium; old `rev_close_vwap` (1.28) uses the same gap day by day. New: the gap as a slow characteristic.
- **Priority:** B. Needs complete tick VWAP for the new names.

#### PR10 · `range_cc_ratio` — intraday excursions that come back
- **Thesis:** When the daily range is large relative to the open-to-close move, prices wander and return within the day: transient price impact and wide spreads. That is a liquidity cost, with a premium before costs.
- **Origin:** new; the range-versus-variance logic follows Corwin & Schultz (2012) (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `open`, `high`, `low`, `close` within each session; bars to t−1.
- **Construction:** Q_W = ln(mean_W(PK) / var_W(ln(close/open))). For a random walk Q ≈ 0. Raw = Q_W ⟂ ln(close_{t−1}) (tick-size effect). Score = xr(raw).
- **Variants:** W = 21, 63 (expected best), 252; "wick share": mean of 1 − |ln(close/open)| / ln(high/low); change Q_21 − Q_252.
- **Predictions:** positive, small. Stronger in half S and for low-priced names. **Returns (weak) and a conditioner** for intraday reversal. Doubt it if the sign differs between the halves.
- **Closest known factor / old idea:** illiquidity premium; old `clv_5d` (1.53) uses candle shape at 5 days. New: a slow characteristic, not a 5-day signal.
- **Priority:** C. Plausible but the premium may be all cost.

#### PR11 · `variance_ratio_noise` — multi-day noise share
- **Thesis:** A variance ratio below one means part of the daily variance reverses within a week. Stocks with more such noise are harder to hold, and liquidity providers in them earn more.
- **Origin:** adapted from Lo & MacKinlay (1988) and Hou & Moskowitz (2005) (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** VR_k = var of overlapping k-session sums of `e` over a 252-window / (k · var of `e`). Raw = −VR_k. Score = xr(raw).
- **Variants:** k = 5 (expected best), 10, 21; window 504; using `r_vwap` residuals to exclude the bounce.
- **Predictions:** positive, small. Stronger in half S. **Mostly a conditioner** (reversal signals should work where VR is low, momentum where it is high). Doubt it as a standalone if VR has no persistence from year to year.
- **Closest known factor / old idea:** old `dx_ac_gated_rev` (1.47) used the stock's autocorrelation as a gate. New: the level as a characteristic.
- **Priority:** C.

#### PR12 · `overnight_share_shift` — variance moving between night and day
- **Thesis:** When a stock's variance shifts from overnight (news) to intraday (trading), speculative day-trading interest has risen. The premia that accrue intraday are the speculative ones, and they are negative.
- **Origin:** new; motivated by Hendershott, Livdan & Rösch (2020) and Lou, Polk & Skouras (2019) (from memory).
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `r_on`, `r_id`; bars to t−1.
- **Construction:** OVS_W as in PR9. Raw = OVS_63 − OVS_252, the 252-window ending at t−64. Score = xr(raw).
- **Variants:** (21, 126), (63, 252) (expected best), (126, 504); idiosyncratic pieces (overnight and intraday returns net of b·market pieces).
- **Predictions:** positive (a shift towards intraday variance → underperformance). Stronger in half S and in high-turnover names. **Returns (uncertain) and risk.** Doubt it if the sign is unstable across the three pairs.
- **Closest known factor / old idea:** old `dx_overnight_var_share` (level; 0.18 best, 0.04 median). New: the change, not the level.
- **Priority:** C. The level was weak; the change is a different question but a long shot.

#### PR13 · `on_id_cancel_share` — variance that cancels between night and day
- **Thesis:** If overnight moves are regularly undone during the day (or the reverse), part of the stock's variance is price pressure at the open. That is a cost borne by holders, with a premium before costs.
- **Origin:** new; related to Akbas, Boehmer, Jiang & Koch (2022) on overnight returns and daytime reversals (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `r_on`, `r_id`; bars to t−1.
- **Construction:** K_W = −2·cov_W(r_on, r_id) / (var_W(r_on) + var_W(r_id)). Raw = K_W. Score = xr(raw).
- **Variants:** W = 63, 126 (expected best), 252; one-sided: only sessions with r_on > 0 (retail buying at the open, faded intraday), expected sign for this one negative per the sentiment story.
- **Predictions:** positive, small. Stronger in half S. **Returns (weak) and a conditioner** for overnight/intraday signals. Doubt it if K is not persistent.
- **Closest known factor / old idea:** old `tug_21d` (1.19) is the signed 21-session version. New: unsigned, slow, a liquidity characteristic.
- **Priority:** C.

#### PR14 · `jump_share` — how lumpy the returns are
- **Thesis:** Stocks whose variance arrives in a few jumps are event-driven and lottery-like, attract speculative holders, and are overpriced. (The opposite view: jump days carry the whole equity premium, so jump-prone stocks earn more; see PR17.)
- **Origin:** adapted from Barndorff-Nielsen & Shephard (2004) bipower variation and Jiang & Yao (2013) (from memory).
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Over a W-window: RV = Σ e²; BV = (π/2)·Σ |e_s|·|e_{s−1}|. JS = max(0, 1 − BV/RV). Raw = −JS. Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; kurtosis of `e`; concentration = sum of the 5 largest e² / Σ e²; overnight jumps only (|residual r_on| above 3 of its own 63-session standard deviations).
- **Predictions:** positive (lumpy underperforms). Stronger in half S. **Returns (two-sided prior) and risk.** Doubt it if the sign is negative: then the jump-premium view holds and PR17 is the right way to trade it.
- **Closest known factor / old idea:** MAX, idiosyncratic kurtosis; old `frog` (0.60) uses signed smoothness for momentum. New: unsigned lumpiness as a characteristic.
- **Priority:** C.

#### PR15 · `ret_vol_corr_leverage` — does volatility rise when the price rises?
- **Thesis:** For most stocks volatility rises after falls. A stock whose volatility rises after *gains* is being chased: momentum buyers and call buyers are setting the price, a bubble-like state that unwinds.
- **Origin:** new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`, `high`, `low`; bars to t−1.
- **Construction:** For each session s ≤ t−2: Δv_s = ln(PK_{s+1} + 10⁻⁸) − ln(mean of PK over s−5 … s−1 + 10⁻⁸). ρ_W = rank correlation of lr_s with Δv_s over a W-window (s from t−W−1 to t−2). Raw = −ρ_W. Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; ln(mean PK on up days / mean PK on down days); ρ computed on `e`.
- **Predictions:** positive (inverse-leverage stocks underperform). Stronger for recent winners and high-turnover names. **Returns and risk.** Doubt it if ρ is not persistent or the effect is confined to one year.
- **Closest known factor / old idea:** skewness (positive return-volatility correlation creates positive skew). New: a dynamic measure of who is trading.
- **Priority:** B. Original and cheap; uncertain.

#### PR16 · `vol_volume_elasticity` — volatility that comes with volume
- **Thesis:** When a stock's big moves always come with heavy volume, its volatility is produced by disagreement trading, and disagreement with short-sale limits means overpricing.
- **Origin:** new; related to Miller (1977) and Llorente, Michaely, Saar & Wang (2002) (from memory).
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`, `dv`, `sic2`; bars to t−1.
- **Construction:** Over a 252-window regress ln(|e_s| + 10⁻⁴) on ln(dv_s / median dv over s−63 … s−1); slope = k. Raw = −k. Score = xr(raw).
- **Variants:** window 126, 252 (expected best), 504; share of Σ e² on sessions with below-median volume ("moves on air"), sign positive.
- **Predictions:** positive (low elasticity outperforms). Stronger in half S. **Returns (weak) and a conditioner** (volume-conditioned reversal). Doubt it if the slope is mechanically tied to volatility level.
- **Closest known factor / old idea:** turnover; old `rev_volume_5d` (0.79), `abn_volume` (0.07). New: a structural relation, not a single shock.
- **Priority:** C.

#### PR17 · `predicted_jump_premium` — long ahead of the stock's own predictable jump days
- **Thesis:** A typical stock earns its whole yearly return on a handful of jump days, mostly scheduled announcements. Those days recur about every 91 calendar days and can be predicted from the stock's own past price and volume alone.
- **Origin:** Kapadia & Zekhnini (2019), JFE (checked); Frazzini & Lamont (2007) volume-predicted announcement months (from memory). The price-only daily calendar is new.
- **Type · horizon:** event · days
- **Inputs:** `ret`, `dv`, `sic2`, session calendar dates; bars to t−1.
- **Construction:** Event day for stock i: |e_s| > 3·iv_63 (iv ending at s−1) and dv_s > 2 × median dv over s−63 … s−1. Let d be the calendar date of t. For q = 1 … 4 set h_q = 1 if some past event date x satisfies −9 ≤ d − (x + 91q) ≤ +3 calendar days. P = mean of h_q. Raw = P if P ≥ 0.5, else 0. Score = raw minus its cross-sectional mean.
- **Variants:** enter early and exit before the day (window −9 … −1 only); volume-only events (dv > 3 × median); signed version, raw × sign of the mean `e` on the matched past event days; q up to 8 (expected best: 4 quarters with P ≥ 0.5).
- **Predictions:** positive. Stronger in half S, for high-ivol names and where past event days were large. **Returns** (a risk premium for bearing announcement risk) **and risk** (a strong volatility forecast). Doubt it if the return is zero on the matched days themselves and only appears in the run-up.
- **Closest known factor / old idea:** earnings-announcement premium. Old `dx_ea_winner_runup` (0.09) used the calendar and past winners. New: no calendar needed, full history from 2004, full coverage of the new 1,000 names.
- **Priority:** A. A documented premium, and our daily data makes the timing exact.

#### PR18 · `seasonal_variance_premium` — the months when a stock is risky
- **Thesis:** Some stocks carry most of their yearly risk in the same calendar months (seasonal businesses, fixed announcement months). If risk is paid when it is borne, their returns are higher in those months.
- **Origin:** new; a risk-based reading of Heston & Sadka (2008) return seasonality (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `ret`, `sic2`; bars to the last session of the previous month.
- **Construction:** At each month end, for the coming calendar month c: share = (Σ e² over sessions in month c in the past 5 years) / (Σ e² over all sessions in those 5 years) − 1/12. Need at least 3 years. Raw = share, held for the month. Score = xr(raw).
- **Variants:** 5 years (expected best), 8 years; share ⟂ the stock's mean return in month c over the same years (what is new beyond return seasonality); weekday version (share of variance by weekday, daily holding).
- **Predictions:** positive. Stronger for stocks with a strongly uneven variance calendar. **Returns (uncertain) and risk (certain).** Doubt it if nothing remains after removing return seasonality.
- **Closest known factor / old idea:** old `seasonality` (1.30), `dx_weekday_seasonality` (1.40). New: asks whether risk seasonality is the source.
- **Priority:** B. The old seasonality results were strong and this tests a mechanism for them.

#### PR19 · `peer_vol_spillover` — the peers' volatility arrives next
- **Thesis:** Uncertainty spreads between related stocks with a lag. When a stock's closest co-movers have had a volatility spike and it has not, its own risk is about to rise and its price to adjust.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Peers of i = the 20 members with the highest correlation of market-residual returns (r − b·m) with i over the 252-window, rebuilt at each formation date. PeerShock = median over peers of R(5, 63). Raw = −(PeerShock ⟂ own R(5, 63)). Score = xr(raw).
- **Variants:** 10, 20 (expected best), 50 peers; R(10, 126); peers' shock weighted by the sign of their 5-session `e` (spillover of bad-news volatility only).
- **Predictions:** positive (peer shock → underperformance). Stronger in half S and for peers in half L (large leads small). **Mainly risk**; return effect expected small. Doubt the return effect if only own volatility responds.
- **Closest known factor / old idea:** old `rx_stat_*` lead-lag ideas work on returns. New: lead-lag in volatility.
- **Priority:** C. Useful as a risk forecast even if it does not predict returns.

---

## B. Betas, tails and exposures to market-wide risk

#### PR20 · `semibeta_spread` — good and bad downside betas
- **Thesis:** Beta mixes four things. Falling with a falling market is the risk investors are paid for; rising when the market falls is a hedge they pay for. The old downside beta added the two together and blurred both.
- **Origin:** Bollerslev, Patton & Quaedvlieg (2022), JFE (checked). They use intraday data; the daily and half-day versions are the adaptation.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** With x⁺ = max(x, 0), x⁻ = min(x, 0), over a W-window: βN = Σ r⁻·m⁻ / Σ m²; βP = Σ r⁺·m⁺ / Σ m²; βM⁺ = −Σ r⁻·m⁺ / Σ m²; βM⁻ = −Σ r⁺·m⁻ / Σ m². (β = βN + βP − βM⁺ − βM⁻.) Raw = (βN − βM⁻) ⟂ β. Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; two observations per day (overnight and intraday pieces of stock and market); βN ⟂ β alone; −βM⁻ alone.
- **Predictions:** positive. Stronger in half L, where betas are measured well. **Returns and risk** (a book long this score loses more in sell-offs). Doubt it if βN and −βM⁻ have opposite signs.
- **Closest known factor / old idea:** downside beta; old `dx_downside_tail_beta` (0.62 best, 0.38 median) mixed (β⁻ − β) with coskewness. New: the four-way split.
- **Priority:** A. The best-founded new measure in the beta family, and not yet tried here.

#### PR21 · `tail_beta_kj` — loading on market-wide tail risk
- **Thesis:** The thickness of the left tail across all stocks moves through time. Stocks whose future returns load on it are tail-risk-sensitive and earn a premium.
- **Origin:** Kelly & Jiang (2014), RFS (from memory). The old library notes it was never built.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** At each formation date f pool all members' daily `e` over the last 21 sessions; u_f = their 5th percentile; λ_f = mean of ln(e / u_f) over observations with e < u_f. For each stock regress its next-month log return (f to f+1) on λ_f over the trailing 60 months whose return month is complete (at least 36): slope b. Raw = b. Score = xr(raw), updated monthly.
- **Variants:** 60 (expected best) or 120 months; λ from raw `r`; contemporaneous version: slope of the monthly return on the change in λ, sign negative (hedges earn less).
- **Predictions:** positive. Stronger in half S. **Returns and risk.** Doubt it if b is not persistent from one year to the next (60 monthly points is thin).
- **Closest known factor / old idea:** downside beta. New: a tail measure taken from the cross-section, not from the stock's own few tail days.
- **Priority:** B. Well documented but noisy at our sample length.

#### PR22 · `tail_dependence_asym` — crashing together with the market
- **Thesis:** Some stocks have their worst days exactly when the market has its worst days, beyond what beta implies. Crash-averse investors require a premium for them.
- **Origin:** Chabi-Yo, Ruenzi & Weigert (2018), JFQA (checked); Jiang, Wu & Zhou (2018), JFQA (checked). The count-based estimate is a simplification of their copulas.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** Over a W-window: q_i, q_m = 10th percentiles of lr_i and m; LTD = #(lr_i < q_i and m < q_m) / #(m < q_m). UTD the same with 90th percentiles and ">". Raw = (LTD − UTD) ⟂ β. Score = xr(raw).
- **Variants:** W = 504 (expected best), 1260; LTD alone; exceedance-correlation gap (correlation on days both below their means minus on days both above); hybrid tail covariance Σ over days with lr_i < q_i of (lr_i − q_i)(m − q_m) (Bali, Cakici & Whitelaw 2014, from memory); the stock's sector SPDR in place of the market.
- **Predictions:** positive. Stronger in half L. **Returns and risk.** Doubt it if it is indistinguishable from PR20.
- **Closest known factor / old idea:** downside beta, coskewness; old `dx_downside_tail_beta`. New: dependence in the tail only.
- **Priority:** B.

#### PR23 · `cokurtosis` — exposure to market extremes of both signs
- **Thesis:** A stock that moves most when the market makes its largest moves adds fat tails to a portfolio; investors require a premium.
- **Origin:** Dittmar (2002), JF (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** Over a W-window let ε = in-window residual of lr on m, and m̃ = m − mean. CK = mean(ε·m̃³) / (std(ε)·std(m̃)³). Raw = CK. Score = xr(raw).
- **Variants:** W = 504 (expected best), 1260; weekly (5-session) returns.
- **Predictions:** positive. **Returns (weak) and risk.** Doubt it if the sign flips with W.
- **Closest known factor / old idea:** coskewness (old V2). New: the fourth co-moment, tested alone.
- **Priority:** C.

#### PR24 · `highvol_state_beta` — beta that rises when markets are turbulent
- **Thesis:** A stock whose beta is higher in turbulent periods than in calm ones is riskier than its average beta says, and should earn more. A book neutral to average beta is exposed to this.
- **Origin:** new; in the spirit of conditional-CAPM tests (Jagannathan & Wang 1996, from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, SPY bars; bars to t−1.
- **Construction:** Over a 756-window mark sessions s as turbulent if SPY's 21-session realised volatility at s−1 is in the top third of the window. β_H = OLS beta of r on m over turbulent sessions; β_C over the rest. Raw = β_H − β_C. Score = xr(raw).
- **Variants:** window 504, 756 (expected best), 1260; top fifth in place of top third; STRESS_s as the state.
- **Predictions:** positive, small. **Mainly risk**: the long side will have a higher realised beta in the next turbulent period. Doubt the return effect if the long-short return is entirely earned in calm periods and lost in turbulent ones.
- **Closest known factor / old idea:** downside beta. New: conditions on the volatility state, not on the sign of the market return.
- **Priority:** C. Most useful as a risk-model input.

#### PR25 · `industry_convexity` — concave or convex against its own industry
- **Thesis:** A stock that falls more than its peers when its industry falls and rises less when it rises bears the industry's tail risk; one that does the opposite is an industry lottery ticket and is overpriced.
- **Origin:** new; a Treynor-Mazuy (1966) regression applied to industry-relative returns.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Over a 504-window regress (r_i − m) on (I_i − m) and (I_i − m)²; γ = coefficient on the square. Raw = −γ / its standard error (a t-statistic, to down-weight noisy fits). Score = xr(raw).
- **Variants:** window 252, 504 (expected best), 1260; the stock's sector SPDR in place of the `sic2` mean; market version (coskewness-like, for comparison only).
- **Predictions:** positive (concave outperforms). Stronger in industries with at least 20 members. **Returns (uncertain) and risk.** Doubt it if it only reflects past return (winners look convex).
- **Closest known factor / old idea:** coskewness. New: measured against the industry, which survives the industry neutraliser.
- **Priority:** C.

#### PR26 · `bad_times_alpha` — the price of having held up in sell-offs
- **Thesis:** Stocks that beat their beta on the market's worst days are valued as insurance, and insurance has a cost: lower returns the rest of the time.
- **Origin:** new; the coskewness logic of Harvey & Siddique (2000) (from memory) measured as a residual, not a beta.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Over a W-window let D = the 5% of sessions with the lowest m. BTA = mean of `e` over D, divided by iv_252. Raw = −BTA. Score = xr(raw).
- **Variants:** W = 504 (expected best), 1260; worst 10% of sessions; the days with the largest u_MV in place of the lowest m; skip the latest 63 sessions.
- **Predictions:** positive (past shelters underperform), outside stress periods. **Returns and risk**: the score loses in the next sell-off by design. Doubt it if the return is positive in sell-offs too (then BTA is simply quality, and the sign should be flipped).
- **Closest known factor / old idea:** coskewness, quality. New: residual behaviour on stress days.
- **Priority:** B. Simple, and either sign of the result is informative.

#### PR27 · `stress_playbook` — in a sell-off, investors run the last sell-off's playbook
- **Thesis:** In each stress period investors rush to the stocks that sheltered them last time and dump those that hurt. So during stress, past shelters keep outperforming.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `ret`, `sic2`, SPY bars; bars to t−1.
- **Construction:** BTA_old = PR26's BTA over a 1260-window that skips the latest 21 sessions. Raw = BTA_old if STRESS_t = 1, else 0. Score = xr(raw) on stress days, 0 on other days.
- **Variants:** stress threshold at the 80th (expected best) or 90th volatility percentile; drawdown-only definition; BTA from the single worst past episode (the 21 sessions with the lowest cumulative m in the window).
- **Predictions:** positive on stress days. Stronger in half L (where flight to quality goes). **Returns, in one regime only.** Doubt it if it is zero or negative in more than half of the stress episodes; there are few episodes in 2012-2023, so judge by episode, not by day.
- **Closest known factor / old idea:** low volatility, quality. New: a regime-switched use of PR26 with the opposite sign.
- **Priority:** C. Few independent episodes; cheap once PR26 exists.

#### PR28 · `junk_rebound_after_stress` — the sell-off's residual losers lead the rebound
- **Thesis:** In a sell-off some stocks are dumped beyond what their beta explains, by forced and panicked sellers. When the market turns, that pressure lifts and they recover fastest.
- **Origin:** adapted from Daniel & Moskowitz (2016) on momentum crashes (from memory); the residual, beta-neutral form is new.
- **Type · horizon:** reversal/overreaction · weeks
- **Inputs:** `ret`, `sic2`, SPY bars; bars to t−1.
- **Construction:** Rebound state at t: STRESS was 1 on some session in t−42 … t−1; SPY's log total-return index at t−1 is at least 7% above its 63-session low; and SPY's 5-session realised volatility is below its 21-session one. Let p = the session of SPY's 126-session high before the low, and l = the session of the low. Loss = Σ e over p … l. Raw = −Loss in the rebound state, for at most 42 sessions after it first turns on; else 0. Score = xr(raw) when active.
- **Variants:** rebound trigger 5%, 7% (expected best), 10%; Loss from total return net of beta only (r − b·m), keeping the industry part; holding 21 or 42 sessions.
- **Predictions:** positive when active. Stronger in half S and in high-ivol names. **Returns, in one regime only.** Doubt it if residual losers keep losing in most rebounds.
- **Closest known factor / old idea:** short-term and one-month reversal; momentum crashes. New: timed by the market state and measured over the episode, not over a fixed window.
- **Priority:** B. Few episodes, but a well-known pattern and a different clock from fixed-window reversal.

#### PR29 · `mktvar_beta` — exposure to market variance shocks
- **Thesis:** Stocks that do well when market volatility jumps are hedges against bad times, so investors accept lower returns on them.
- **Origin:** Ang, Hodrick, Xing & Zhang (2006), JF (from memory); they use VIX changes, the range-based shock from SPY bars is the adaptation.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `ret`, SPY bars; bars to t−1.
- **Construction:** Regress r_i on m and (u_MV ⟂ m, time-series residual within the window) over a W-window; b_MV = second slope. Raw = −b_MV. Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; the daily return of a VIX-futures ETN from the bars (VXX or VIXY, from 2009-2011) as the shock; weekly sums.
- **Predictions:** positive. Stronger in half L. **Returns (modest) and risk.** Doubt it if b_MV is not persistent between adjacent years.
- **Closest known factor / old idea:** low volatility, downside beta. New here: not tried in the old library.
- **Priority:** B.

#### PR30 · `civ_beta` — exposure to the common factor in idiosyncratic volatility
- **Thesis:** Firm-level volatilities rise and fall together, and a rise is bad news for under-diversified households. Stocks that pay off when it rises are hedges and earn less.
- **Origin:** Herskovic, Kelly, Lustig & Van Nieuwerburgh (2016), JFE (checked).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Monthly version (as in the paper): at each formation date CIVm = mean over members of iv_21²; shock = change in ln CIVm, made orthogonal to the change in ln(21-session variance of m). Regress the stock's monthly log returns on the monthly m and the shock over 60 months (at least 36); b_CIV = slope. Raw = −b_CIV. Score = xr(raw).
- **Variants:** monthly 60 months (expected best); daily version with u_CIV over a 252-window; cross-sectional dispersion of r (std across members) in place of CIV.
- **Predictions:** positive. **Returns (modest) and risk.** Doubt it if daily and monthly versions disagree in sign.
- **Closest known factor / old idea:** low idiosyncratic volatility. New here.
- **Priority:** B.

#### PR31 · `avgcorr_beta` — exposure to rising correlations
- **Thesis:** When correlations rise, diversification fails. Stocks that gain when correlations rise are hedges against that and earn less.
- **Origin:** adapted from Driessen, Maenhout & Vilkov (2009) correlation risk (from memory); price-only proxy new.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** ΔAC_s = AC_s − AC_{s−5}. Over a 504-window regress the stock's 5-session log return (sampled every 5 sessions) on the 5-session m and ΔAC; b_AC = slope on ΔAC. Raw = −b_AC. Score = xr(raw).
- **Variants:** window 504 (expected best), 1260; 21-session changes.
- **Predictions:** positive, small. **Returns (weak) and risk.** Doubt it if it collapses into PR29 (the two shocks are highly correlated).
- **Closest known factor / old idea:** PR29. New: separates correlation from variance, as Chen & Petkova (2012) (from memory) argue only one of them is priced.
- **Priority:** C.

#### PR32 · `liq_beta` — exposure to market-wide liquidity
- **Thesis:** Stocks that fall when the whole market becomes illiquid are worst exactly when investors need to sell. They earn a premium.
- **Origin:** Pástor & Stambaugh (2003), JPE (from memory); the Amihud-based market series is a simplification.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `dv`; bars to t−1.
- **Construction:** Regress the stock's 5-session log return (sampled every 5 sessions) on the 5-session m and the 5-session sum of u_L over a 504-window; b_L = slope on liquidity. Raw = b_L. Score = xr(raw).
- **Variants:** window 504 (expected best), 1260; monthly, 60 months; market liquidity from A_oc; market liquidity as the cross-sectional mean of each stock's volume-signed reversal coefficient (the original construction).
- **Predictions:** positive. Stronger in half S. **Returns and risk.** Doubt it if half S shows nothing.
- **Closest known factor / old idea:** old `amihud_chg` (−0.24) was filed under "illiquidity change and liquidity beta" but only the change was built. New: the beta itself.
- **Priority:** B.

#### PR33 · `liq_fragility_cov` — liquidity that disappears when the market falls
- **Thesis:** A stock whose own liquidity dries up in down markets is costly to exit when it matters; its holders require a premium.
- **Origin:** Acharya & Pedersen (2005), JFE (from memory), their third and fourth liquidity betas.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `dv`, `r_id`; bars to t−1.
- **Construction:** a_w = ln(5-session mean of A_oc), sampled every 5 sessions; Δa_w its change. Over a 504-window regress Δa_w on the same week's 5-session m; slope k (negative = fragile). Raw = −k. Score = xr(raw).
- **Variants:** window 504 (expected best), 1260; ln(dv) in place of A_oc (volume that dries up); commonality: slope of Δa_w on the change in ML.
- **Predictions:** positive. Stronger in half S. **Returns (modest) and risk.** Doubt it if k is not persistent.
- **Closest known factor / old idea:** illiquidity premium. New here.
- **Priority:** C.

#### PR34 · `beta_uncertainty` — betas that will not sit still
- **Thesis:** When a stock's beta moves around a lot, investors cannot hedge it reliably. Models of learning about factor loadings predict such stocks are priced higher and earn less.
- **Origin:** Armstrong, Banerjee & Corona (2013), RFS (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** Compute 12 non-overlapping 63-session OLS betas on m over a 756-window. U = their standard deviation. Raw = −(U ⟂ ln iv_252) (the residualisation removes pure estimation noise). Score = xr(raw).
- **Variants:** 8, 12 (expected best) or 20 quarters; mean absolute quarter-to-quarter change.
- **Predictions:** positive (unstable beta underperforms). **Returns (weak) and risk** (the beta neutraliser is least reliable for these names). Doubt it if nothing is left after the residualisation.
- **Closest known factor / old idea:** idiosyncratic volatility. New here.
- **Priority:** C.

#### PR35 · `beta_shock` — a recent jump in beta
- **Thesis:** A stock whose beta has just risen has been pulled into a market-wide trade (baskets, index products, risk-on positioning). Prices pushed by such flows give some of it back, and the book's 252-session beta understates the stock's current exposure.
- **Origin:** new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** β_63 from the 63-window, β_252 from the 252 sessions before it. Raw = −(β_63 − β_252). Score = xr(raw).
- **Variants:** (63, 252) (expected best), (21, 126), (126, 504); correlation change in place of beta change (isolates co-movement from volatility).
- **Predictions:** positive, small. **Mainly risk.** Doubt the return effect if the long-short return has a market beta far from zero out of sample (then it is only mis-measured beta).
- **Closest known factor / old idea:** betting against beta; old `bab` (0.43). New: the change, self-normalised.
- **Priority:** C. Keep as a risk-model input.

#### PR36 · `price_delay_premium` — stocks that take days to absorb market news
- **Thesis:** Stocks that respond to market news with a delay are neglected: few investors watch them, and those who hold them require a premium.
- **Origin:** Hou & Moskowitz (2005), RFS (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `ret`, `dv`; bars to t−1.
- **Construction:** Over a 252-window regress r_i,s on m_s and m_{s−1} … m_{s−5}. D1 = 1 − R²(m_s only) / R²(all six). Raw = D1 ⟂ [ln of the 63-session mean dv]. Score = xr(raw).
- **Variants:** window 252, 504 (expected best: delay is slow-moving and noisy); adding lags of I_i; lag share, Σ lag betas / Σ all betas.
- **Predictions:** positive. Stronger in half S; near zero in half L. **Returns.** Doubt it if it is absent in half S.
- **Closest known factor / old idea:** size, illiquidity. Old `dx_delay_gated_catchup` (0.52) used delay as a gate for a 1-5 day catch-up. New: delay as a slow premium.
- **Priority:** B. The wider universe is where this effect was documented.

---

## C. Lottery demand, skewness and the tails of the stock's own returns

#### PR37 · `max_on_vs_id` — intraday spikes against overnight gaps
- **Thesis:** A spike that happens during the session is seen live and chased by attention-driven buyers; it fades. A gap at the open is mostly news, set by informed prices before most people can trade; it should not fade and may drift.
- **Origin:** new; builds on Bali, Cakici & Whitelaw (2011) MAX (from memory) and the overnight/intraday split.
- **Type · horizon:** reversal/overreaction · weeks
- **Inputs:** `r_on`, `r_id`; bars to t−1.
- **Construction:** MAXid = mean of the 5 largest r_id in the 21-window / std of r_id over the 63-window. MAXon the same with r_on. Raw = −(MAXid ⟂ MAXon). Score = xr(raw).
- **Variants:** 21-window with 5 days (expected best); 63-window with 10 days; the single largest; the companion score +(MAXon ⟂ MAXid); market-adjusted pieces.
- **Predictions:** positive (intraday MAX underperforms); the companion overnight score positive or zero. Stronger in half S and in low-priced, high-turnover names. **Returns.** Doubt it if overnight MAX is as negative as intraday MAX (then the split adds nothing to `max5`).
- **Closest known factor / old idea:** MAX; old `max5` (0.67). New: where in the day the extreme return happened, which the papers could not see.
- **Priority:** A. Uses our decomposition on a known effect, with a sharp, falsifiable prediction.

#### PR38 · `max_volume_confirmed` — lottery days that everyone saw
- **Thesis:** Lottery demand needs attention. An extreme up-day on several times normal volume puts the stock on every screen and attracts more buyers than the same move on quiet volume, so the overpricing and the later give-back are larger.
- **Origin:** adapted from Bali, Hirshleifer, Peng & Tang (2021) on attention and lottery stocks (from memory).
- **Type · horizon:** reversal/overreaction · weeks
- **Inputs:** `ret`, `dv`; bars to t−1.
- **Construction:** For the 5 largest r in the 21-window, AV_s = ln(dv_s / median dv over s−63 … s−1). MAXhv = Σ r_s·1[AV_s > ln 2] / (5·σ_63); MAXlv = Σ r_s·1[AV_s ≤ ln 2] / (5·σ_63). Raw = −(MAXhv ⟂ MAXlv). Score = xr(raw).
- **Variants:** volume threshold 2× (expected best), 3×; trades in place of dollar volume (many small trades = retail), using `transactions`; continuous version, Σ r_s·AV_s.
- **Predictions:** positive (high-volume MAX underperforms more). Stronger in half S. **Returns.** Doubt it if high-volume MAX days are followed by *drift* (then they are news days; flip the sign and treat it as an event-drift signal).
- **Closest known factor / old idea:** MAX; old `abn_volume` (0.07). New: the interaction.
- **Priority:** B.

#### PR39 · `max_recency_decay` — how long a lottery reputation lasts
- **Thesis:** The appeal of a recent extreme return fades over a few weeks. Measuring MAX away from the latest week separates lottery demand from one-week reversal and shows how long it lasts.
- **Origin:** adapted from Bali et al. (2011) (from memory); the recency profile is new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** SMAX_a,b = mean of the 5 largest r over sessions t−a … t−b, divided by σ_63. Raw = −SMAX_26,6. Score = xr(raw).
- **Variants:** windows (26, 6) (expected best), (63, 22), (126, 64); exponentially decayed maximum, max over s of (r_s / σ_63)·exp(−(t−s)/τ) with τ = 10, 21, 42.
- **Predictions:** positive, declining with the age of the window. **Returns.** Doubt it if the (63, 22) version is stronger than (26, 6), which would point to a slow characteristic, not attention.
- **Closest known factor / old idea:** old `max5`. New: excludes the reversal week and maps the decay.
- **Priority:** B.

#### PR40 · `max_frequency` — stocks that keep producing extreme days
- **Thesis:** A stock that often lands among the day's biggest winners gets a standing reputation as a lottery ticket, and a standing clientele that overpays for it.
- **Origin:** new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Each session s, u_s = e_s / iv_63 (iv ending at s−1). n_top = number of sessions in the W-window with u_s above that session's cross-sectional 95th percentile; n_bot the same below the 5th. Raw = −(n_top ⟂ [n_bot, Σ e over the window]). Score = xr(raw).
- **Variants:** W = 63, 126 (expected best), 252; raw returns in place of standardised (then ⟂ ln σ as well); thresholds 90th/10th.
- **Predictions:** positive (frequent top-rankers underperform). Stronger in half S. **Returns.** Doubt it if n_bot has the same sign and size (then it is only fat tails, see PR14).
- **Closest known factor / old idea:** MAX. New: frequency in the cross-section, standardised by the stock's own volatility.
- **Priority:** C.

#### PR41 · `quantile_skew` — robust skewness of residual returns
- **Thesis:** Investors overpay for positively skewed stocks. Moment-based skewness on daily data is dominated by one or two days; a quantile measure captures the persistent asymmetry.
- **Origin:** adapted from Boyer, Mitton & Vorkink (2010) and Ghysels, Plazzi & Valkanov (2016) (from memory).
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** Over a W-window, with Q the quantiles of `e`: QS = (Q90 + Q10 − 2·Q50) / (Q90 − Q10). Raw = −(QS ⟂ Σ e over the window). Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; Q95/Q5; on overlapping 5-session sums of `e`; (mean of 5 best + mean of 5 worst days) / σ over 126 sessions.
- **Predictions:** positive (positive skew underperforms). Stronger in half S. **Returns.** Doubt it if 5-session and daily versions disagree in sign.
- **Closest known factor / old idea:** old `dx_exp_idio_skew` (0.38 best, 0.23 median) used a regression forecast. New: a direct robust measure.
- **Priority:** B.

#### PR42 · `overnight_gap_skew` — skewness that comes from news
- **Thesis:** A lottery buyer hopes for a big overnight jump on news. So it is the skewness of overnight returns, not of intraday trading noise, that should be overpriced.
- **Origin:** new.
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `r_on`, `r_id`; bars to t−1.
- **Construction:** x_on = ln(1+r_on) − b·(equal-weighted mean overnight return), x_id likewise, b the 252-session beta. QS_on, QS_id = quantile skewness (as PR41) of each over a W-window. Raw = −(QS_on ⟂ QS_id). Score = xr(raw).
- **Variants:** W = 252 (expected best), 504; count of positive overnight jumps (x_on above 3 of its own 63-session standard deviations) minus count of negative ones; count of positive jumps only.
- **Predictions:** positive (positive overnight skew underperforms). Stronger in sectors with binary news (health care, technology). **Returns.** Doubt it if intraday skew carries the effect instead.
- **Closest known factor / old idea:** idiosyncratic skewness. New: the overnight/intraday split of the third moment.
- **Priority:** C.

#### PR43 · `excursion_asymmetry` — upside reach that does not hold
- **Thesis:** If a stock regularly trades far above its open but does not hold the gain, sellers are meeting every rally (or lottery buyers are bidding for upside that never sticks). Persistent rejected highs come before weakness; persistent rejected lows come before strength.
- **Origin:** new; a daily-bar stand-in for the intraday realised skewness of Amaya, Christoffersen, Jacobs & Vasquez (2015) (from memory).
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `open`, `high`, `low`, `close` within each session, `r_id`; bars to t−1.
- **Construction:** u_s = ln(high/open), d_s = ln(open/low). XS_W = (Σ u² − Σ d²) / (Σ u² + Σ d²). Raw = −(XS_W ⟂ Σ ln(1+r_id) over the window). Score = xr(raw).
- **Variants:** W = 21, 63 (expected best), 126; shadow version: US = ln(high / max(open, close)), LS = ln(min(open, close) / low), SA = (ΣUS − ΣLS) / (ΣUS + ΣLS); volume-weighted sums.
- **Predictions:** positive (upside-heavy excursions underperform). Stronger in half S. **Returns.** Doubt it if the 21- and 126-session versions disagree.
- **Closest known factor / old idea:** old `clv_5d` (1.53) is the 5-day close-location signal. New: a 1-3 month characteristic built from the path inside the day, net of the intraday return.
- **Priority:** B. The short-horizon cousin was among the strongest old ideas.

#### PR44 · `jackpot_prob` — predicted probability of a jackpot
- **Thesis:** Stocks with a high predicted chance of doubling are bought as lottery tickets and are overpriced. A fitted probability pools the lottery characteristics better than any one of them.
- **Origin:** Conrad, Kapadia & Xing (2014), JFE (from memory); price-only predictors and walk-forward fitting are the adaptation.
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `ret`, `dv`, `close`, `mcap`; bars to t−1.
- **Construction:** Outcome: log return over the next 252 sessions > ln 1.7 (jackpot), < ln 0.3 (crash), else neither; a delisting return is included. Predictors at month ends, each as xr: return t−252 … t−22; σ_126; skewness of lr over 126; turnover (126-session mean minus the prior 378-session mean); ln mcap; ln min(close, 15); drawdown from the 252-session high; return t−756 … t−253; sessions since the first bar (capped at 2,520). Fit a three-outcome multinomial logit on member-months from 2005 whose outcome window ended before the refit date; refit each December. Raw = −P(jackpot). Score = xr(raw).
- **Variants:** thresholds ±70% in logs (expected best, as Jang & Kang), +100% simple return, or 126 sessions with ±50%; gradient-boosted trees in place of the logit; P(jackpot) ⟂ [ln σ_63, ln mcap] before ranking.
- **Predictions:** positive (high jackpot probability underperforms). Stronger in half S. **Returns.** Doubt it if nothing is left after the residualisation on volatility and size.
- **Closest known factor / old idea:** MAX, skewness; old `dx_exp_idio_skew`. New: an out-of-sample probability of the event lottery buyers care about.
- **Priority:** B.

#### PR45 · `crash_prob` — predicted probability of a crash
- **Thesis:** Stocks with a high predicted chance of an extreme loss are overpriced: they are in a speculative run that insiders to the trade ride until it breaks.
- **Origin:** Jang & Kang (2019), JFE (checked).
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** as PR44.
- **Construction:** The same fitted model as PR44. Raw = −P(crash). Score = xr(raw).
- **Variants:** as PR44; −[P(crash) + P(jackpot)] (both tails); P(crash) ⟂ P(jackpot).
- **Predictions:** positive (high crash probability underperforms). Stronger in half S and after run-ups. **Returns and risk.** Doubt it if the crash and jackpot scores are more than 0.9 correlated (then one model, one score).
- **Closest known factor / old idea:** old `dx_left_tail_mom` (0.61), which uses the realised left tail. New: a forward-looking probability that also uses run-up, turnover and age.
- **Priority:** B.

#### PR46 · `lottery_x_cgo` — lottery stocks are overpriced only where holders sit on losses
- **Thesis:** Investors in the red take gambles to get back to even, so they overpay for lottery-like stocks; investors with gains do not. The lottery anomalies should be strong among stocks with a capital loss overhang and weak or reversed among those with gains.
- **Origin:** An, Wang, Wang & Yu (2020), Management Science (checked); Wang, Yan & Yu (2017), JFE (checked) for the risk version.
- **Type · horizon:** interaction · 1-3 months
- **Inputs:** `ret`, `logp`, `dv`, `mcap`; bars to t−1.
- **Construction:** Lot = mean of xr(SMAX), xr(QS_252 from PR41), xr(iv_63). G = xr(CGO). Raw = Lot × G. Score = raw minus its cross-sectional mean. (Among losses, G < 0, a high Lot gives a negative score; among gains, a positive one.)
- **Variants:** loss side only, Lot × min(G, 0) (expected best: the papers find the gain side weak); Lot replaced by xr(β_252) or xr(σ_252) (the risk-return trade-off version); the 252-session high or the 252-session mean VWAP-weighted price as the reference; left-tail measure (mean of the worst 5% of lr over 252) in place of Lot.
- **Predictions:** positive. Stronger in half S and in high-retail names (proxy: low price, small average trade size `dv / trades`). **Returns.** Doubt it if the lottery effect is the same size in both CGO halves.
- **Closest known factor / old idea:** MAX, disposition effect; old `dx_vshape_overhang` (0.02) used CGO alone. New: CGO as the switch for the lottery family. A product of two ranks is not removed by the linear neutraliser.
- **Priority:** A. Strong published interaction, built from parts the library already has.

#### PR47 · `lottery_january` — gambling at the turn of the year
- **Thesis:** Investors gamble more at the start of a new year, so lottery-like stocks do well in early January, the opposite of the rest of the year; in late December losers among them are sold for tax reasons.
- **Origin:** Doran, Jiang & Peterson (2012), Review of Finance (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `ret`, `logp`, session calendar; bars to t−1.
- **Construction:** Lot as in PR46, frozen at the last session of November. Raw = +Lot on the first 10 sessions of January; 0 on all other days. Score = xr(raw) on active days.
- **Variants:** first 5, 10 (expected best) or all January sessions; December leg: −Lot × 1[return since January 1 < 0] on the last 15 sessions of December; low price in place of Lot.
- **Predictions:** positive in the January window. Stronger in half S and among the year's losers. **Returns, on a few days a year.** Doubt it early: 12 Januaries is a small sample; read it by year.
- **Closest known factor / old idea:** January effect, tax-loss selling; old `dx_spec_weekday_tilt` (0.80) tilts speculative stocks by weekday, `dx_tax_loss_owner_calendar` (0.23). New: the new-year window for the lottery composite.
- **Priority:** C.

#### PR48 · `nominal_price_lottery` — a low share price looks like a cheap ticket
- **Thesis:** Investors treat low-priced shares as having more room to rise and overpay for them, independently of firm size.
- **Origin:** Birru & Wang (2016), JFE (from memory); Kumar (2009) (from memory).
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `close` at t−1 (a level on one session, compared across stocks, so splits do not matter), `ret`.
- **Construction:** Raw = ln(close_{t−1}) ⟂ [return t−252 … t−22]. Score = xr(raw). (The evaluator removes size and volatility.)
- **Variants:** continuous (expected best); buckets $5-10, $10-20, above $20; price relative to the `sic2` median price.
- **Predictions:** positive (low price underperforms). Stronger in half S. **Returns (weak).** Doubt it if it disappears with the momentum residualisation, which is likely.
- **Closest known factor / old idea:** size, momentum (low price = past losers). New: tested net of both.
- **Priority:** C.

#### PR49 · `split_events` — forward and reverse splits
- **Thesis:** A forward split signals management's confidence and draws in small investors; the market under-reacts. A reverse split is a move of last resort to stay listed or investable, and under-reaction runs the other way.
- **Origin:** Ikenberry, Rankine & Stice (1996); Kim, Klein & Rosenfeld (2008) for reverse splits (both from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `split_factor` (new shares per old share, known on the ex session; the announcement is earlier but not in this data).
- **Construction:** Event at session s if split_factor ≥ 1.25 (forward, +1) or ≤ 0.8 (reverse, −1). Raw at t = event sign × (1 − k/H) for k = t − s = 1 … H; 0 otherwise. Score = raw minus its cross-sectional mean.
- **Variants:** H = 63, 126, 252 (expected best: the literature finds drift for a year); forward only; fade version, −1 for forward splits whose SMAX in the 21 sessions after the ex day is in the top quintile (split-induced lottery demand).
- **Predictions:** positive. Reverse-split leg stronger but sparse in the top 2,000. **Returns.** Doubt it if forward splits show nothing in 2012-2023 (they became rare, and then common again in 2020-2022 among large growth stocks, which makes the sample uneven).
- **Closest known factor / old idea:** momentum (splits follow run-ups). New here: no split event in the old library.
- **Priority:** B. Sparse, but an exact event with no extra data.

#### PR50 · `ivol_x_reversal` — the volatile winners are the ones that reverse
- **Thesis:** One-month reversal is price pressure being undone, and pressure moves volatile, hard-to-arbitrage stocks furthest. The low return of high-ivol stocks is largely the reversal of their recent winners.
- **Origin:** Huang, Liu, Rhee & Zhang (2010), RFS (from memory).
- **Type · horizon:** interaction · weeks
- **Inputs:** `ret`, `sic2`; bars to t−1.
- **Construction:** E21 = Σ e over the 21-window / (iv_63·√21). Raw = −E21 × (0.5 + xr(iv_63)). Score = xr(raw).
- **Variants:** winners only, −max(E21, 0) × (0.5 + xr(iv_63)) (expected best); 5- and 10-session versions; weight by xr(SMAX) in place of ivol.
- **Predictions:** positive. Stronger in half S. **Returns.** Doubt it if it does not beat the plain −E21.
- **Closest known factor / old idea:** short-term reversal; old `rev_21d` (0.94), `ivol` (0.94). New: tests whether the two old results are one effect.
- **Priority:** B.

#### PR51 · `ivol_x_mispricing` — volatility amplifies mispricing in both directions, but more on the short side
- **Thesis:** High idiosyncratic volatility deters arbitrage. So among overpriced stocks high ivol means lower returns, and among underpriced stocks higher returns; because shorting is harder, the first effect is larger.
- **Origin:** Stambaugh, Yu & Yuan (2015), JF (from memory); their mispricing score uses accounting anomalies, the price-only proxy is the adaptation.
- **Type · horizon:** interaction · 1-3 months
- **Inputs:** `ret`, `logp`, `sic2`; bars to t−1.
- **Construction:** Over = mean of xr(−return t−252 … t−22), xr(SMAX), xr(return t−756 … t−253) (high = overpriced). Raw = −xr(iv_63) × Over − 0.5·Over. Score = xr(raw).
- **Variants:** pure interaction, −xr(iv_63) × Over (expected best for what is new); overpriced side only, −max(xr(iv_63), 0) × max(Over, 0); Over from momentum alone.
- **Predictions:** positive. Stronger in half S. **Returns.** Doubt it if the pure interaction has no return of its own.
- **Closest known factor / old idea:** momentum, long-term reversal, low volatility. New: the interaction, which the linear neutraliser leaves in place.
- **Priority:** B. Overlaps the momentum agent's conditioners; kept here for the ivol side.

#### PR52 · `peer_skew_expected` — hoping to be the next big winner in the group
- **Thesis:** When a few stocks in a group have just made huge gains, investors bid up the others hoping for the same. The recent cross-sectional skewness of a stock's peers is its expected skewness, and it is overpriced.
- **Origin:** Zhang (2005), working paper on individual skewness from peer cross-sections (from memory); correlation-based peers are new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`; bars to t−1.
- **Construction:** Peers of i = the 30 members with the highest correlation of (r − b·m) with i over the 252-window, rebuilt at each formation date. PS = quantile skewness (as PR41) of the pooled 21-session log returns of the peers at t−1, t−22 and t−43 (90 observations). Raw = −(PS ⟂ own 63-session return). Score = xr(raw).
- **Variants:** 30 (expected best) or 50 peers; share of peers with a 63-session return above +50%; peers within the same `sic2` and size third.
- **Predictions:** positive (high peer skew underperforms). Stronger in half S and for peers' laggards. **Returns (uncertain).** Doubt it if it is only industry momentum with the sign reversed.
- **Closest known factor / old idea:** industry momentum (opposite sign), expected skewness. New: peer-based expected skew that survives industry neutralisation.
- **Priority:** C.

---

## D. Risk in the price path: drawdowns, highs and run-ups

#### PR53 · `drawdown_excess` — deeper drawdowns than the volatility implies
- **Thesis:** Investors and risk managers react to drawdowns, not to standard deviations: stop-losses and mandate limits force sales after a deep fall. A stock whose worst drawdown was deeper than its volatility and net return imply was sold by such holders and carries a discount.
- **Origin:** new.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `logp`, `ret`; bars to t−1.
- **Construction:** Over a W-window, MDD = max over s of (running maximum of logp up to s − logp_s). X = ln(MDD / (σ_W·√W)). Raw = X ⟂ [logp_{t−1} − logp_{t−W}]. Score = xr(raw).
- **Variants:** W = 126, 252 (expected best), 504; drawdown of the residual index Σ e in place of logp; number of sessions spent more than 20% below the running high.
- **Predictions:** positive, with low confidence. Stronger in half S. **Returns (uncertain) and risk.** Doubt it if the sign is negative: that would be loss persistence, the same effect as the old left-tail momentum.
- **Closest known factor / old idea:** old `dx_left_tail_mom` (0.61), `hi52` (0.08). New: the path's worst loss, net of volatility and of the net return.
- **Priority:** C.

#### PR54 · `capitulation_all_clear` — a beaten-down stock whose selling has dried up
- **Thesis:** After a large relative fall, the end of forced selling shows up as falling volatility and falling volume while the price stops making new lows. From there the stock recovers part of the excess fall.
- **Origin:** new.
- **Type · horizon:** reversal/overreaction · 1-3 months
- **Inputs:** `ret`, `dv`, `sic2`; bars to t−1.
- **Construction:** q_s = cumulative sum of `e` up to s. DD = max of q over the 252-window − q_{t−1}. L = number of sessions since the minimum of q in the 252-window. Calm = −ln(iv_10 / iv_63) − ln(mean dv over 10 / mean dv over 63), the 63-windows ending before the 10-windows. Raw = z(Calm) if DD ≥ 0.25 and L ≥ 10, else 0. Score = raw minus its cross-sectional mean.
- **Variants:** DD ≥ 0.20, 0.25 (expected best), 0.40; L ≥ 5, 10, 21; on logp in place of q (includes market and industry falls).
- **Predictions:** positive. Stronger in half S. **Returns.** Doubt it if qualifying stocks with a *low* Calm value do as well (then it is plain reversal of losers and the "all clear" adds nothing).
- **Closest known factor / old idea:** long-term reversal, old `hi52`. New: uses the volatility and volume state to time the turn.
- **Priority:** B.

#### PR55 · `quiet_high_vs_blowoff` — new highs made quietly against new highs made loudly
- **Thesis:** A stock near its 52-week high on falling volatility and normal volume is being accumulated steadily and tends to continue. One near its high on rising volatility and surging turnover is in a speculative blow-off.
- **Origin:** new; in the spirit of George & Hwang (2004) (from memory) with a risk-state split.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `logp`, `ret`, `dv`, `mcap`, `sic2`; bars to t−1.
- **Construction:** Near = 1 if logp_{t−1} ≥ max of logp over the 252-window + ln 0.95. VS = R(21, 126) + ln(mean `to` over 21 / mean `to` over the 126 sessions before). Raw = −z(VS) if Near = 1, else 0. Score = raw minus its cross-sectional mean.
- **Variants:** within 5% (expected best) or 10% of the high; volatility part only; turnover part only; residual index high (q from PR54) in place of logp.
- **Predictions:** positive. Stronger in half S. **Returns.** Doubt it if quiet and loud highs do equally well.
- **Closest known factor / old idea:** old `hi52` (0.08), `dx_hi52_cross_event` (0.66 best, 0.28 median). New: the risk state decides the sign.
- **Priority:** B. Gives the weak 52-week-high idea a conditioner with a clear story.

#### PR56 · `bubble_signature` — run-ups with rising volatility and acceleration
- **Thesis:** A very large run-up does not by itself predict low returns, but it raises the odds of a crash, and the run-ups that crash are the ones with rising volatility, accelerating prices and heavy turnover.
- **Origin:** Greenwood, Shleifer & You (2019), JFE (checked); they work with industries, the stock-level version is the adaptation.
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `ret`, `logp`, `dv`, `mcap`, `sic2`; bars to t−1.
- **Construction:** Run = Σ (lr − ln(1+m)) over the 504-window. Flag = 1 if Run ≥ ln 2. Attributes: a1 = ln(σ_126 / σ_126 measured 378 sessions earlier); a2 = (return over the last 126 sessions) − (return over the 126 before); a3 = ln(mean `to` over 126 / mean `to` over the 378 before). Raw = −[z(a1) + z(a2) + z(a3)] / 3 − 0.5 if Flag = 1, else 0. Score = raw minus its cross-sectional mean.
- **Variants:** Run ≥ ln 1.7, ln 2 (expected best), ln 2.5; 252-window with ln 1.7; industry version: flag stocks in a `sic2` group whose equal-weighted return net of market is ≥ ln 1.5 over 504 sessions, then rank the attributes within the group; attributes alone without the −0.5 shift.
- **Predictions:** positive (flagged names with bubble attributes underperform), with large negative skew in the short leg's P&L. Stronger in half S. **Returns and risk.** Doubt it if the flagged names with *low* attributes underperform as much.
- **Closest known factor / old idea:** long-term reversal, momentum crashes. New: conditions the reversal on risk attributes of the run-up.
- **Priority:** B. Sparse and lumpy; 2020-2021 will dominate the sample.

#### PR57 · `price_floor_5` — falling towards the $5 line
- **Thesis:** Many institutions, margin rules and screens treat $5 as a floor. A stock sliding towards it faces selling by holders who must leave before it crosses, on top of whatever is driving the fall.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `close` at t−1, `logp`; bars to t−1.
- **Construction:** Raw = −(7.5 − close_{t−1}) / 2.5 if 5 ≤ close_{t−1} ≤ 7.5 and logp_{t−1} − logp_{t−64} < ln 0.85; else 0. Score = raw minus its cross-sectional mean.
- **Variants:** band $5-7.5 (expected best), $5-6.5, $5-10; companion: +1 for 21 sessions after a stock that closed below $5 in the past 126 sessions closes above $6 (newly eligible again).
- **Predictions:** positive (names near the floor underperform until they leave the universe). Half S only. **Returns (uncertain) and risk** (these names are about to exit the universe; the book must close them). Doubt it if it is no stronger than for equally weak stocks at $10-15.
- **Closest known factor / old idea:** momentum, nominal price. New: a threshold effect tied to our own universe rule.
- **Priority:** C.

---

## E. Liquidity as a characteristic, a shock and a risk

#### PR58 · `liq_shock` — the market under-reacts to a change in a stock's liquidity
- **Thesis:** When a stock suddenly becomes more liquid, its required return falls and its price should rise at once; investors notice slowly, so the price drifts up for months. The reverse holds for a fall in liquidity.
- **Origin:** Bali, Peng, Shen & Tang (2014), RFS (checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ret`, `dv`, `r_id`; bars to t−1.
- **Construction:** IL_k = mean of A over the k-th most recent non-overlapping 21-session block (k = 0 is the 21-window). LIQU = −(IL_0 − mean of IL_1 … IL_12) / std of IL_1 … IL_12. Raw = LIQU, winsorised at ±5. Score = xr(raw).
- **Variants:** A (as the paper) or A_oc (expected best, cleaner); ln(mean dv over 21 / mean dv over the 252 before) (volume only); LIQU ⟂ [21-session return, 21-session Σ|r|] (a shock in volume, not in price); the change in the spread proxy of PR62, sign negative; exponential average of LIQU with a 63-session half-life (the paper finds drift up to six months).
- **Predictions:** positive (liquidity improvement → outperformance). Stronger in half S and in low-attention names. **Returns.** Doubt it if the volume-only and Amihud versions disagree in sign.
- **Closest known factor / old idea:** old `amihud_chg` (−0.24) was scored with illiquidity *up* as good; its negative result agrees with this thesis. The risk model's `liqtrend` style is the volume-only variant (not in the default neutraliser). New: the standardised shock, the right sign, the wider universe.
- **Priority:** A. A published effect that the old result supports once the sign is read correctly.

#### PR59 · `ocam_premium` — the illiquidity premium, measured during trading hours
- **Thesis:** Holders of stocks that are costly to trade require a higher return before costs. Measuring price impact from open-to-close returns, when the volume actually trades, gives a cleaner measure and a larger premium than the classic ratio.
- **Origin:** Barardehi, Bernhardt, Ruchti & Weidenmier (2021), RAPS (checked); Amihud (2002).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `r_id`, `dv`, `transactions`; bars to t−1.
- **Construction:** OCAM_W = mean of A_oc over a W-window, sessions with dv > 0. Raw = ln(OCAM_W) ⟂ [ln σ_63] (the evaluator removes size). Score = xr(raw), ranked within each half separately and then stacked.
- **Variants:** W = 63, 126, 252 (expected best); impact per trade, mean of |r_id| / `transactions`; classic A for comparison; ranked across the whole universe.
- **Predictions:** positive. In half S; near zero in half L. **Returns before costs.** This is the clearest case of a gross premium that costs may fully absorb: report it by half and by dollar-volume decile. Doubt it if half S shows nothing.
- **Closest known factor / old idea:** size, illiquidity. Not tested as a level in the old library (top 1,000 only).
- **Priority:** B. The new half of the universe is where it should exist.

#### PR60 · `volume_component` — is it price impact or just low volume?
- **Thesis:** The Amihud ratio is priced because of its volume part, not its price-impact part: low-turnover stocks are neglected and under-priced, high-turnover stocks are crowded with optimists.
- **Origin:** Lou & Shu (2017), RFS (checked); Datar, Naik & Radcliffe (1998) (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `dv`, `mcap`, `ret`; bars to t−1.
- **Construction:** TO = ln(mean of `to` over a 252-window). Raw = −TO. Score = xr(raw). Companion (for the horse race): Imp = ln(mean A over 252) ⟂ [TO, ln σ_252, ln mcap]; raw = Imp.
- **Variants:** window 63, 126, 252 (expected best); turnover relative to the `sic2` median; share turnover from `volume` × close in place of `dv`.
- **Predictions:** positive for −TO; about zero for Imp if Lou and Shu are right. Stronger in half S. **Returns.** Doubt the thesis if Imp carries the return and −TO does not.
- **Closest known factor / old idea:** turnover; the risk model's `liquidity` style (not in the default neutraliser). Old `strev_turnover` (0.77) used turnover to condition reversal. New: the level, and the decomposition.
- **Priority:** B.

#### PR61 · `amihud_down_up` — illiquidity when selling
- **Thesis:** What investors fear is not being able to sell. Price impact on down days is the priced part of illiquidity.
- **Origin:** Brennan, Huh & Subrahmanyam (2013), RAPS (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `r_id`, `dv`; bars to t−1.
- **Construction:** Over a 252-window, A⁻ = mean of A_oc on sessions with r_id < 0; A⁺ on sessions with r_id > 0 (at least 60 sessions each). Raw = ln(A⁻) − ln(A⁺). Score = xr(raw).
- **Variants:** difference (expected best, since the level is PR59); ln(A⁻) ⟂ ln(A⁺); window 126 or 504; sign of the day from r − m.
- **Predictions:** positive. Stronger in half S. **Returns (modest).** Doubt it if the asymmetry is not persistent.
- **Closest known factor / old idea:** illiquidity. New here.
- **Priority:** C.

#### PR62 · `spread_proxy_premium` — an effective-spread estimate from daily bars
- **Thesis:** A wider bid-ask spread is a direct holding cost and should be paid for before costs. A *widening* spread is a negative liquidity shock that the market under-reacts to.
- **Origin:** Abdi & Ranaldo (2017), RFS; Corwin & Schultz (2012), JF (both from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `high`, `low`, `close`, `open` within each session, `r_on`; bars to t−1.
- **Construction:** η_s = (ln high_s + ln low_s) / 2 and c_s = ln close_s. Write the next mid-range relative to today's close with adjusted returns: η_{s+1} − c_s = ln(1 + r_on,s+1) + (η_{s+1} − ln open_{s+1}). S²_W = 4 × mean over the W-window of (c_s − η_s)·(c_s − η_{s+1}); S = √max(S², 0). Raw = ln(S + 10⁻⁴) ⟂ [ln σ_63, ln close_{t−1}]. Score = xr(raw).
- **Variants:** W = 63, 126 (expected best), 252; Corwin-Schultz two-day high-low estimator; change, −(S_21 − S_252) (the shock, sign as PR58).
- **Predictions:** level positive and small, in half S; change version positive. **Returns before costs, and a strong conditioner.** Doubt the level if the estimate is zero for most of half L (expected: the estimator is noisy for liquid names).
- **Closest known factor / old idea:** illiquidity. New here as a signal; proposed as a feature in the old catalogue.
- **Priority:** C as a signal, high value as a conditioner (see C8).

#### PR63 · `liquidity_variability` — bursty volume
- **Thesis:** Stocks whose volume comes in bursts are traded on episodes of attention. Episodic attention brings optimistic buyers and overpricing, so bursty-volume stocks earn less.
- **Origin:** Chordia, Subrahmanyam & Anshuman (2001), JFE (from memory); Akbas, Armstrong & Petkova (2011), working paper (checked), find the *opposite* sign with the daily Amihud ratio.
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `dv`, `ret`; bars to t−1.
- **Construction:** Over a W-window detrend ln(dv_s) with a linear time trend; CVV = std of the residuals. Raw = −(CVV ⟂ ln σ_63). Score = xr(raw).
- **Variants:** W = 126, 252 (expected best); std / mean of daily A over 63 sessions (the Akbas measure; predicted sign positive by their account, so report it separately); skewness of detrended ln(dv) (bursts up, not down).
- **Predictions:** positive (bursty volume underperforms). Stronger in half S. **Returns (two-sided prior).** Doubt it if the two measures agree with Akbas instead; then it is a risk premium for uncertain liquidity and the sign flips.
- **Closest known factor / old idea:** turnover. New here.
- **Priority:** C.

#### PR64 · `liquidity_trend_long` — years of rising liquidity are already in the price
- **Thesis:** A multi-year rise in a stock's liquidity lowers its required return and lifts its price along the way. Once the rise is complete, the stock earns the lower return that its new liquidity warrants.
- **Origin:** new; the long-horizon mirror of PR58.
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** `dv`, `logp`; bars to t−1.
- **Construction:** Sample v_k = ln(mean dv over 63 sessions) every 63 sessions for 12 points, each minus that date's cross-sectional mean over members. Slope = OLS slope of v_k on k. Raw = −(Slope ⟂ [logp_{t−1} − logp_{t−757}]). Score = xr(raw).
- **Variants:** 8, 12 (expected best) or 20 quarters; turnover in place of dollar volume (removes the price part).
- **Predictions:** positive, small. **Returns (uncertain).** Doubt it if the sign matches PR58's (then liquidity changes drift at all horizons and there is no reversal).
- **Closest known factor / old idea:** long-term reversal. New: the liquidity path, net of the price path.
- **Priority:** C.

#### PR65 · `universe_rank_migration` — climbing or sliding in the liquidity ranking
- **Thesis:** A stock that has climbed fast in the dollar-volume ranking, or just entered the universe, is at a peak of attention; attention fades and so does the price. A stock sliding down the ranking is becoming neglected and cheap.
- **Origin:** new; related to Lee & Swaminathan (2000) on volume and glamour (from memory).
- **Type · horizon:** reversal/overreaction · 3-12 months
- **Inputs:** universe membership and rank at each formation date (known at that month end), `logp`.
- **Construction:** p_f = percentile rank (0 = most liquid) of the stock in the universe ordering at the latest formation date; p_{f−6} six formations earlier (1.05 if it was not a member). Raw = (p_f − p_{f−6}) ⟂ [logp change over the same six months]; a positive value = slid down. Score = xr(raw), constant within the month.
- **Variants:** 3, 6 (expected best), 12 formations; new-entrant dummy: −1 for the first 3 months of a stock that was a member at none of the previous 12 formations; +/−1 for 3 months after crossing rank 1,000 downwards/upwards.
- **Predictions:** positive (sliders outperform, climbers and entrants underperform). Stronger in half S. **Returns (uncertain).** Doubt it if the sign agrees with PR58 at this horizon too.
- **Closest known factor / old idea:** turnover, the risk model's `liqtrend`. New: rank-based, uses our own universe boundaries as events.
- **Priority:** C.

---

## F. Dividends, from the price file

*These use the `dividend` field of the bars. They are outside the core of this focus but no other price agent covers the field. A dividend is seen here only on its ex session; the declaration is earlier and not in this data, so all timing below is late, never early.*

#### PR66 · `dividend_window_premium` — buying pressure ahead of a predictable ex-dividend day
- **Thesis:** Investors who want the dividend buy in the weeks before the ex day and sell after it. For regular payers the ex day is predictable from the stock's own history, so the pressure is too.
- **Origin:** Hartzmark & Solomon (2013), JFE (checked); they work with months, the day-level window is the adaptation.
- **Type · horizon:** event · weeks
- **Inputs:** `dividend` on past ex sessions, session calendar; bars to t−1.
- **Construction:** Regular payer: at least 3 ex sessions in the past 300 calendar days with gaps of 80-100 days between consecutive ones. Predicted next ex date a = (ex date four payments back + 364 days) if available, else (last ex date + 91 days). With d the calendar date of t: Raw = +1 if 1 ≤ a − d ≤ 21 and the predicted dividend has not yet gone ex; Raw = −0.5 for the 20 sessions after an actual ex session; else 0. Score = raw minus its cross-sectional mean.
- **Variants:** pre-window 21 (expected best), 10 or 42 calendar days; without the post-ex leg; weight the +1 by the trailing dividend yield (dividends of the past 252 sessions over close).
- **Predictions:** positive. Stronger for high-yield names and when rates are low. **Returns.** Doubt it if the pre-window return is no higher than the same stocks' return in other weeks.
- **Closest known factor / old idea:** dividend yield, seasonality (a quarterly cycle). Old `seasonality` (1.30) may contain part of it. New: the event window itself.
- **Priority:** B. Predictable, recurring, and needs only the bar file.

#### PR67 · `dividend_change_drift` — increases, cuts, initiations and omissions
- **Thesis:** A change in the regular dividend is a statement by management about lasting earnings. The market under-reacts, and prices drift in the direction of the change.
- **Origin:** Michaely, Thaler & Womack (1995), JF (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `dividend`, `split_factor`; an event is known at the close of the ex session (the omission at the close of the last session checked).
- **Construction:** Put past dividends in current shares by dividing by the cumulative `split_factor` since. g = (dividend_s / previous regular dividend) − 1. Events: increase (g > 5%), +1; cut (g < −5%), −1; initiation (first dividend in 504 sessions), +1; omission (regular payer as in PR66 and no dividend by 30 calendar days after the predicted date a), −1; a dividend more than 3 times the regular one, off schedule, is a special and gets 0. Raw at t = sign × (1 − k/63) for k = 1 … 63 sessions after the event. Score = raw minus its cross-sectional mean.
- **Variants:** holding 21, 63 (expected best), 126; cuts and omissions only; size-weighted, sign × min(|g|, 0.5).
- **Predictions:** positive. Cuts and omissions stronger than increases. **Returns.** Because we see the change weeks after it is declared, the effect will be weaker than in the papers. Doubt it if nothing is left at our late timing.
- **Closest known factor / old idea:** post-earnings drift. New here from the price file; the filings agents can time it at the declaration.
- **Priority:** C. Late by construction; listed for completeness and as a cross-source hand-off.

---

## Conditioners

*No sign is predicted for these alone. Each is a state variable that should change how well other signals work, and an input to the later machine-learning model. C1-C7 are one value per session for the whole market; the rest are per stock. All use bars to t−1.*

#### PRC1 · `mkt_vol_regime` — market volatility state
- **Thesis:** When market volatility is high, liquidity providers pull back and are paid more, and trend signals break down.
- **Origin:** Nagel (2012), RFS; Daniel & Moskowitz (2016) (both from memory).
- **Inputs:** SPY bars.
- **Construction:** Percentile of SPY's 21-session realised volatility (square root of the mean of GK + squared overnight return) within its trailing 504 sessions. Also the raw level and its 5-session change.
- **Variants:** 5, 21, 63-session volatility; percentile window 252, 504, 1260.
- **Strengthens / weakens:** strengthens reversal, close-versus-VWAP and residual-reversion signals; weakens momentum; raises the pay-off of PR27 and the cost of PR26.
- **Closest known factor / old idea:** VIX-based gates in the macro cluster. This one needs only bars.
- **Priority:** A.

#### PRC2 · `mkt_drawdown_rebound` — where the market is in a sell-off cycle
- **Thesis:** Losers and high-risk stocks behave differently in a fall, at the low and in the rebound.
- **Origin:** Daniel & Moskowitz (2016); Cooper, Gutierrez & Hameed (2004) (from memory).
- **Inputs:** SPY bars.
- **Construction:** (a) SPY drawdown from its 252-session high; (b) SPY gain from its 63-session low; (c) STRESS; (d) the rebound flag of PR28; (e) SPY's trailing 504-session return (up or down market).
- **Variants:** equal-weighted `m` in place of SPY (small caps lead in rebounds).
- **Strengthens / weakens:** rebound state weakens momentum and low-risk tilts, strengthens loser-reversal (PR28, PR54); up markets strengthen lottery overpricing (PR2, PR37-PR46).
- **Closest known factor / old idea:** market-state momentum gates.
- **Priority:** A.

#### PRC3 · `xs_dispersion` — cross-sectional dispersion of returns
- **Thesis:** When stocks move far apart, there is more to gain from picking among them and more mispricing to correct.
- **Origin:** Stivers & Sun (2010) (from memory).
- **Inputs:** `ret`, `sic2`.
- **Construction:** Cross-sectional standard deviation of `e` over members each session (winsorised at 1/99), averaged over 21 sessions; its percentile in the trailing 504 sessions. Also within-industry dispersion per `sic2` group, mapped back to each stock.
- **Variants:** 5, 21, 63 sessions; raw `r` in place of `e`; by half.
- **Strengthens / weakens:** strengthens reversal and pairs signals (larger deviations to trade), but high and rising dispersion means relationships are breaking, which weakens cointegration-based signals.
- **Closest known factor / old idea:** u_CIV in PR30 is its shock.
- **Priority:** A.

#### PRC4 · `avg_correlation` — how much stocks move together
- **Thesis:** When everything moves together, stock-specific signals have little room and idiosyncratic information is absorbed slowly.
- **Origin:** Pollet & Wilson (2010) (from memory).
- **Inputs:** `ret`.
- **Construction:** AC (see Notation) over 21 and 63 sessions; its percentile in the trailing 504 sessions; per industry, the same ratio within the `sic2` group.
- **Variants:** share of variance explained by the first principal component over 63 sessions.
- **Strengthens / weakens:** high AC weakens most stock-selection signals and strengthens lead-lag from market and sector to slow stocks; falling AC after a peak strengthens residual momentum.
- **Closest known factor / old idea:** PCA-based regime measures in the stat-arb work.
- **Priority:** B.

#### PRC5 · `mkt_illiquidity` — market-wide illiquidity
- **Thesis:** When the whole market is illiquid, price pressure is larger and reverses more.
- **Origin:** Amihud (2002); Pástor & Stambaugh (2003) (from memory).
- **Inputs:** `ret`, `dv`.
- **Construction:** ML (see Notation), as a z-score against its trailing 252 sessions; separately for half L and half S; the gap between the two halves.
- **Variants:** median of the spread proxy S of PR62 across members; median OCAM.
- **Strengthens / weakens:** strengthens reversal and liquidity-shock signals (PR58); a wide S-minus-L gap strengthens everything in half S, at higher cost.
- **Closest known factor / old idea:** PRC1; kept separate because illiquidity can rise without volatility.
- **Priority:** B.

#### PRC6 · `beta_dispersion` — how spread out betas are
- **Thesis:** When betas are compressed, funding is tight and the low-beta trade is crowded or unwinding.
- **Origin:** Frazzini & Pedersen (2014) (from memory).
- **Inputs:** `ret`.
- **Construction:** Cross-sectional standard deviation of β_252 (and of β_63) across members; its percentile in the trailing 1,260 sessions; the 63-session change.
- **Variants:** inter-quintile range; within half L only.
- **Strengthens / weakens:** times beta- and volatility-related scores (PR2, PR20, PR35).
- **Closest known factor / old idea:** betting against beta; old `bab`.
- **Priority:** C.

#### PRC7 · `aggregate_disagreement` — market-wide speculative trading
- **Thesis:** When disagreement is high across the market, the high-beta and lottery stocks are the most overpriced.
- **Origin:** Hong & Sraer (2016), JF; Fong & Toh (2014) on sentiment and MAX (both from memory).
- **Inputs:** `dv`, `mcap`, `logp`.
- **Construction:** (a) Cross-sectional median of ln(`to`), minus its trailing 504-session mean; (b) share of members within 5% of their 252-session high; (c) share of dollar volume traded in the top decile of SMAX names.
- **Variants:** each alone; half S only.
- **Strengthens / weakens:** strengthens PR2, PR37-PR46 and PR56 when high; weakens them after market falls.
- **Closest known factor / old idea:** sentiment indices (not in this data).
- **Priority:** B.

#### PRC8 · `spread_and_impact` — the stock's own trading cost
- **Thesis:** Price pressure and its reversal are larger where trading is costly; so are limits to arbitrage.
- **Origin:** Abdi & Ranaldo (2017); Amihud (2002); Barardehi et al. (2021, checked).
- **Inputs:** bars as in PR59 and PR62.
- **Construction:** S_63 from PR62, ln(OCAM_63) from PR59, N_126 from PR9, Q_63 from PR10, each as xr within the universe and within the half.
- **Variants:** the first principal component of the four.
- **Strengthens / weakens:** strengthens every short-horizon reversal signal and most mispricing signals; also the main cost predictor, so it tells which gross edges will survive.
- **Closest known factor / old idea:** size and dollar-volume rank; this is finer.
- **Priority:** A.

#### PRC9 · `own_vol_regime` — the stock's volatility against its own history
- **Thesis:** A stock in a high-volatility state is digesting news; price moves in that state are more likely information than noise.
- **Origin:** new.
- **Inputs:** `ret`, `high`, `low`.
- **Construction:** Percentile of iv_21 within the stock's own trailing 504 sessions; R(5, 63); sessions since R(5, 63) last exceeded ln 2.
- **Variants:** range-based volatility; overnight-only volatility.
- **Strengthens / weakens:** high state weakens plain reversal and strengthens drift after events; low state (compression) strengthens breakout and trend signals.
- **Closest known factor / old idea:** PR3 uses the same variable as a signal.
- **Priority:** A.

#### PRC10 · `idio_share` — how idiosyncratic the stock is, and whether that is changing
- **Thesis:** Stocks driven by their own news absorb it slowly and are poorly hedged by peers.
- **Origin:** Roll (1988); Asness, Frazzini, Gormsen & Pedersen (2020) (from memory).
- **Inputs:** `ret`, `sic2`.
- **Construction:** 1 − R² of r on m and (I − m) over 252 sessions; the same over 63 sessions minus over the previous 252 (change); share explained by the industry term alone.
- **Variants:** five principal components as regressors.
- **Strengthens / weakens:** high idio share strengthens drift and lead-lag-from-news signals and weakens pairs and residual reversion (the hedge is poor); a falling idio share says the stock is being traded as part of a basket.
- **Closest known factor / old idea:** old `dx_bac_smax` (0.22) tested low correlation as a signal.
- **Priority:** B.

#### PRC11 · `overnight_share` — whether risk arrives as news or as trading
- **Thesis:** Overnight variance is mostly information; intraday variance contains more price pressure.
- **Origin:** Barardehi et al. (2021, checked); Lou, Polk & Skouras (2019) (from memory).
- **Inputs:** `r_on`, `r_id`.
- **Construction:** OVS_126 (see PR9), as xr within industry.
- **Variants:** 63, 252 sessions; idiosyncratic pieces.
- **Strengthens / weakens:** low OVS strengthens intraday and close-based reversal; high OVS strengthens gap and news-drift signals.
- **Closest known factor / old idea:** old `dx_overnight_var_share` (0.18) and `dx_onvar_gated_rev` (0.83), which already used it as a gate with some success.
- **Priority:** B.

#### PRC12 · `jump_clock` — time since the last idiosyncratic jump
- **Thesis:** Right after a jump, prices drift and volatility is high; long after, the stock is in a quiet, noise-dominated state.
- **Origin:** Jiang & Zhu (2017) (from memory); Kapadia & Zekhnini (2019, checked).
- **Inputs:** `ret`, `dv`, `sic2`.
- **Construction:** Sessions since the last event day as defined in PR17, capped at 126; the sign and standardised size of that event's `e`; whether it was overnight (|residual r_on| > |r_id|).
- **Variants:** jump threshold 2.5, 3, 4 standard deviations.
- **Strengthens / weakens:** switches reversal off and drift on in the first 5-21 sessions; long quiet spells strengthen reversal.
- **Closest known factor / old idea:** old `dx_info_day_momentum` (0.39), `dx_jev_mat_reversal` (0.84) with news data.
- **Priority:** A.

#### PRC13 · `predicted_event_window` — a scheduled jump is coming
- **Thesis:** Before a predictable announcement, volatility is about to rise and price moves carry positioning, not news.
- **Origin:** as PR17.
- **Inputs:** as PR17.
- **Construction:** P from PR17 (0 to 1); sessions to the nearest predicted event; share of the stock's past-504-session Σ e² that fell within ±1 session of its event days ("scheduled-risk concentration").
- **Variants:** with the dividend window of PR66 as a second calendar.
- **Strengthens / weakens:** weakens reversal and pairs in the window (do not fade a pre-announcement move); feeds the volatility forecast.
- **Closest known factor / old idea:** earnings-calendar gates in the earnings cluster; this one covers names and years the calendar lacks.
- **Priority:** A.

#### PRC14 · `pinned_price` — a stock that has stopped moving
- **Thesis:** A stock whose volatility has collapsed to a fraction of its norm with a flat price is usually a cash takeover target; its price is set by the deal, and no other signal applies.
- **Origin:** new.
- **Inputs:** `ret`, `high`, `low`.
- **Construction:** Flag = 1 if iv_10 < 0.25 × iv_252 (252 sessions ending before the 10), the mean daily range ln(high/low) over 10 sessions is below 1%, and the stock had an |e| above 4·iv_63 within the 126 sessions before the quiet spell began.
- **Variants:** thresholds 0.2-0.35; without the prior-jump condition.
- **Strengthens / weakens:** switches every signal off for flagged names (a filter). Also removes a known source of false "low-risk" longs.
- **Closest known factor / old idea:** merger filters from filings; this is the price-only fallback.
- **Priority:** A as a filter.

#### PRC15 · `lottery_composite` — how lottery-like the stock is
- **Thesis:** Mispricing of every kind is larger where speculative holders dominate and arbitrage is hard.
- **Origin:** Kumar (2009); Stambaugh, Yu & Yuan (2015) (from memory).
- **Inputs:** `ret`, `close`, `dv`, `mcap`.
- **Construction:** Lot from PR46 plus xr(−ln close_{t−1}) and xr(`to` over 63), averaged.
- **Variants:** each component; average trade size `dv / transactions` as a retail proxy (small = retail).
- **Strengthens / weakens:** strengthens momentum, drift after bad news, and overpricing signals; weakens risk-premium signals (PR20-PR33), which need rational pricing.
- **Closest known factor / old idea:** old G18 lottery composite (proposed, not run).
- **Priority:** B.

#### PRC16 · `autocorr_regime` — is this stock currently trending or reverting?
- **Thesis:** A stock's recent return autocorrelation tells whether flows in it are persistent or transient.
- **Origin:** as PR11; old `dx_ac_gated_rev`.
- **Inputs:** `ret`, `sic2`.
- **Construction:** VR_5 from PR11 over 126 and 252 sessions; first-order autocorrelation of `e` over 63 sessions; the fraction of the last 20 high-volume days (dv above twice the 63-session median) whose `e` was more than half reversed over the next 5 sessions ("resilience").
- **Variants:** on `r_vwap` residuals.
- **Strengthens / weakens:** low VR and high resilience strengthen reversal; high VR strengthens momentum and drift.
- **Closest known factor / old idea:** old `dx_ac_gated_rev` (1.47), one of the best old ideas, used exactly this kind of gate.
- **Priority:** A.

#### PRC17 · `payer_status` — dividend payer and yield, from the bar file
- **Thesis:** Regular dividend payers are mature, held by income investors, and less prone to speculative mispricing.
- **Origin:** Baker & Wurgler (2006) (from memory).
- **Inputs:** `dividend`, `close`.
- **Construction:** Regular-payer flag from PR66; trailing yield = dividends of the past 252 sessions in current shares / close_{t−1}; years of uninterrupted payment (capped at 10).
- **Variants:** yield within industry.
- **Strengthens / weakens:** weakens lottery and bubble signals among payers; strengthens PR66; marks the "safe" names for PR26-PR27.
- **Closest known factor / old idea:** the risk model's `divyld` style.
- **Priority:** B.

#### PRC18 · `size_liquidity_position` — where the stock sits in the universe
- **Thesis:** Everything in this catalogue is predicted to differ between the halves, and names near a boundary face entry and exit flows.
- **Origin:** data card.
- **Inputs:** universe rank at each formation date.
- **Construction:** Half (L or S); percentile rank; distance in ranks to 1,000 and to 2,000; months as a member (capped at 60).
- **Variants:** rank by market cap in place of dollar volume.
- **Strengthens / weakens:** half S strengthens almost every thesis here, at higher cost; new members have short histories, so long-window scores are noisier for them.
- **Closest known factor / old idea:** size.
- **Priority:** A.

#### PRC19 · `factor_own_vol` — the recent volatility of a signal's own returns
- **Thesis:** A long-short portfolio's volatility is persistent while its mean is not, so scaling down when its recent volatility is high raises its Sharpe ratio.
- **Origin:** Moreira & Muir (2017), JF; Barroso & Santa-Clara (2015), JFE (both from memory).
- **Inputs:** the daily returns of each score's own long-short portfolio (computed by the evaluator from past data only).
- **Construction:** 21- and 63-session realised volatility of the signal's past long-short return, as a ratio to its trailing 504-session level.
- **Variants:** downside volatility only.
- **Strengthens / weakens:** scales the lottery, momentum and bubble scores, whose losses cluster; little effect expected on reversal.
- **Closest known factor / old idea:** old `mom_12_1` was already risk-managed this way.
- **Priority:** B.

#### PRC20 · `risk_forecasts` — variables that predict risk only
- **Thesis:** Several variables in this catalogue forecast a stock's future volatility or beta better than its trailing value does, without predicting its return. They belong in position sizing and in the neutraliser.
- **Origin:** Corsi (2009) HAR; Vasicek (1973) shrinkage (from memory).
- **Inputs:** as the theses named.
- **Construction:** (a) HAR forecast of ln iv_21 from PR3; (b) β forecast = 0.6·β_252 + 0.2·β_63 + 0.2·industry median β; (c) PR24's β_H − β_C; (d) PR35's beta shock; (e) PR19's peer shock; (f) the slope of the stock's ln iv_21 on ln of the market's 21-session volatility over 756 sessions ("volatility beta"); (g) PRC13.
- **Variants:** range-based inputs.
- **Strengthens / weakens:** not a return conditioner; improves risk targeting for every signal and tells which names' volatility will blow up in stress.
- **Closest known factor / old idea:** the risk model's `beta` and `resvol`.
- **Priority:** A for the risk model.

---

## Cross-source ideas

*Each needs a source outside the price card. Listed briefly for the cross-source agent.*

1. **Volatility outside announcement windows** (earnings calendar): split ivol into announcement-day and other-day parts. The speculative, overpriced part should be the non-announcement volatility; the announcement part is the paid risk of PR17. Also replaces PR17's inferred dates with real ones where the calendar exists.
2. **Lottery stocks and short interest** (short selling): the lottery and bubble scores (PR2, PR37-PR46, PR56) should work best where short interest is low relative to the overpricing signal, or where the daily short-volume share shows shorts stepping back.
3. **Lottery stocks and retail ownership** (13F): low institutional ownership as the direct measure of the retail clientele assumed in PR37-PR48.
4. **Uncertainty measured two ways** (analyst actions, estimates): ivol shocks (PR3) with and without a matching rise in price-target or estimate dispersion; a volatility spike with no change in analyst views is more likely noise.
5. **Beta is paid on macro days** (macro calendar): the semibeta and tail scores (PR20-PR22) should earn their premium on scheduled macro days; extends old `dx_aday_beta_gate` (0.79).
6. **Funding conditions and the low-risk tail** (rates, credit spreads): time PR2 and PRC6 with the TED or credit spread.
7. **Distance to default** (fundamentals): equity volatility plus debt gives a Merton distance to default. Distress with rising ivol (PR5) should be worse than rising ivol alone.
8. **Volatility spikes with and without news** (news): PR3 conditional on whether the spike days had material news; no-news spikes should reverse, news spikes drift. Extends old `dx_jev_mat_reversal`.
9. **Dividend changes at the declaration date** (filings, news): PR67 timed at the 8-K or press release, weeks earlier than the ex day.
10. **Split announcements** (filings, news): PR49 timed at the announcement.
11. **Rate, oil and dollar betas** (macro ETFs): exposures to TLT, USO, UUP as risk descriptors and as premia in the PR29 style.
12. **Insider trades during a volatility spike** (insider trades): buying by insiders while ivol is elevated marks the spike as an over-reaction (strengthens PR4).
13. **Intraday realised measures** (intraday bars): true realised skewness, jump variation and semibetas from 5-minute bars for PR7, PR8, PR14 and PR20, where the daily versions are noisy.

## For another price agent

- **PX-S:** the daily form of PR9 (close-versus-VWAP gap), PR10 (wicks) and PR13 (overnight move undone intraday) as 1-5 day signals; volume-conditioned reversal using the elasticity of PR16; do not fade moves inside PRC13 windows or on PRC14 names; leveraged-ETF and option-expiry flows in high-beta names.
- **PX-S:** the day after an idiosyncratic volatility spike (PR3's event form): fade the move if it came on low volume, follow it if it came with an overnight gap.
- **PX-M:** momentum scaled by the stock's own volatility (return over volatility, or the share of up days) in place of raw return; momentum conditioned on PRC9 and PRC2; efficiency ratio (net move over the sum of absolute daily moves); time under water since the 252-session high.
- **PX-M:** momentum built only from the predicted event days of PR17 against momentum from all other days.
- **PX-M:** signed dollar-volume share (volume on up days against down days) over 3-6 months.
- **PX-A:** pairs and residual reversion should be gated by PRC3, PRC4 and PRC10; share-class pairs' spread volatility as a sizing input; volatility lead-lag (PR19) as a warning that a pair's relationship is about to loosen.
- **PX-A:** the stock's residual against its sector SPDR on the market's worst days (PR26) as a relative-value entry after the stress ends.

## Open questions and data we lack

1. **Is `vwap` flagged when it is a daily-bar fallback?** PR1 and PR9 need the tick-based VWAP only. The card says the fallback exists for the new names but not how to tell it apart. Until tick VWAP is complete for ranks 1,001-2,000 these two cannot be read in half S.
2. **Which volatility does the neutraliser remove?** The code (`risk.py`) says log 63-session total volatility, z-scored and clipped at ±3, in a linear regression. The theses assume this. If the evaluator moves to the `barra` set (which adds `liquidity`, `liqtrend`, `mom`, `rev`, `divyld`), PR58, PR60, PR65 and PR66 lose part of their content and should be read under both sets.
3. **Is the VIX-futures ETN (VXX, VIXY) in the bar files?** The card says every US-listed stock and ETF; ETNs may be missing. PR29 has a bars-only fallback.
4. **Declaration dates of dividends and splits** are not in the price data. PR49, PR66 and PR67 are late by days to weeks.
5. **Option-implied data** (implied volatility, skew, the variance risk premium per stock) would be the single most useful addition for this focus: most published "risk" predictors that work at short horizons are option-based. None is on any card.
6. **Bid-ask quotes at the close** would replace the spread estimates of PR62 and PRC8, which are noisy for liquid names.
7. **Number of independent stress episodes.** PR27 and PR28 depend on perhaps five to eight episodes in 2012-2023. They should be read by episode. A longer run from 2005 (which includes 2008-2009) would help, if results before 2012 may be looked at for these two only.
8. **Market cap coverage.** About 9% of members have imputed market cap (foreign filers, some multi-class firms). Turnover-based inputs (CGO, `to`) are less reliable there; blocks that use them should set those names to NaN or use the imputed value consistently.
9. **A point on the brief.** The old `amihud_chg` result (−0.24) is listed under "illiquidity change and liquidity beta", but only the change was built, and with the sign that treats rising illiquidity as good. Read with the opposite sign it supports PR58.
10. **A point on the brief.** `vol_of_vol` exists in the code (`px_vol.py`, V3) but is not in the table of old results, so its old result is unknown to this agent.

---

## Appendix: what the second pass did to the first-pass list

The first pass produced 166 distinct ideas. The second pass kept 67 as theses and 20 as conditioners (above), handed 13 to the cross-source agent and 7 to other price agents (above), merged 40 into kept theses as variants, and removed 19.

**Merged into a kept thesis as a variant (40)**

1. Ivol from principal-component residuals → PR1
2. Rank-based (outlier-robust) volatility → PR1
3. Ivol net of MAX (horse race) → PR1
4. Unexpected volatility against a HAR forecast → PR3
5. Stock volatility shock minus its industry's → PR3
6. Upside-only volatility shock → PR3
7. Skewness of volatility changes → PR6
8. Change in the closing-noise share → PR9
9. Wick share of the daily range → PR10
10. Overnight moves faded intraday, one-sided → PR13
11. Idiosyncratic kurtosis → PR14
12. Concentration of variance in the five largest days → PR14
13. Overnight gap-jump share of variance → PR14
14. Range on up days against down days → PR15
15. Share of variance on low-volume days → PR16
16. Volume-predicted announcement windows (Frazzini-Lamont) → PR17
17. Predicted jump signed by the stock's event-day history → PR17
18. Run-up only, exit before the predicted day → PR17
19. Weekday variance share → PR18
20. Hybrid tail covariance → PR22
21. Exceedance-correlation asymmetry → PR22
22. Tail dependence against the sector SPDR → PR22
23. Beta to a VIX-futures ETN → PR29
24. Beta to cross-sectional dispersion → PR30
25. Market liquidity from the reversal coefficient (original Pástor-Stambaugh) → PR32
26. Commonality in liquidity → PR33
27. Lag share of beta (Dimson) → PR36
28. Trade-count version of the attention-confirmed MAX → PR38
29. Extreme-day asymmetry, (best 5 + worst 5) / σ → PR41
30. Overnight jump-count asymmetry → PR42
31. Candle-shadow asymmetry → PR43
32. Both-tails probability (crash + jackpot) → PR45
33. Risk-return trade-off by capital gains (beta, volatility × CGO) → PR46
34. Left tail × CGO → PR46
35. December tax-loss leg for lottery losers → PR47
36. Split-induced lottery demand (fade) → PR49
37. Industry-level bubble flag → PR56
38. Re-crossing above $5 → PR57
39. Volume-only and spread-based liquidity shocks → PR58
40. New-entrant and rank-1,000 crossing events → PR65

**Removed (19)**

1. Total volatility level: the neutraliser removes it by construction.
2. Market beta level / betting against beta: neutralised; old `bab` unchanged.
3. MAX5 / σ as is: old `max5` unchanged.
4. 21-session industry-relative ivol as is: old `ivol` unchanged.
5. Downside beta minus beta, and coskewness with the market: old `dx_downside_tail_beta` unchanged.
6. Correlation with the market (betting against correlation): old `dx_bac_smax` unchanged; kept only as conditioner PRC10.
7. Overnight variance share, level: old `dx_overnight_var_share` unchanged; kept as conditioner PRC11.
8. Overnight beta against intraday beta: old `dx_overnight_beta` (negative); nothing new to add from daily bars.
9. Expected idiosyncratic skewness by regression: old `dx_exp_idio_skew` unchanged.
10. Expected shortfall level: old `dx_left_tail_mom` unchanged.
11. Salience and prospect-theory value: old ideas, weak to negative, and not a risk measure.
12. Momentum from jump days only: near-duplicate of old `dx_info_day_momentum`; passed to PX-M in a different form.
13. Ivol residualised on size, price, industry and turnover: this is what the neutraliser already does.
14. Price-only distress score (past return, volatility, price, size): after neutralisation it is momentum plus nominal price (PR48).
15. Per-stock Hill tail index: about a dozen tail observations a year; the data cannot support it. PR21 takes the tail from the cross-section instead.
16. EGARCH expected ivol (Fu 2009): the published result has look-ahead in the estimation; the point-in-time version reduces to PR3's HAR variant.
17. Zero-return and zero-volume day counts: almost none occur in the top 2,000 above $5; the useful part is conditioner PRC14.
18. Hurst exponent and rough-volatility measures: no story for why they should predict returns.
19. Option-implied volatility, skew and variance premium: no data (see open questions).
