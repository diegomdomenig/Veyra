# Alpha ideas: daily prices and volume, short horizon (PX-S)

*Ideation agent PX-S, round 2 (top 2,000, 2012-2023). Focus: reversal, liquidity and microstructure from daily bars, 1-10 days. Written before any data was seen, as of the end of 2023. No statistics on returns were computed. Papers marked "checked" were found by web search (bibliographic record and abstract); the rest are cited from memory.*

## Summary

77 theses survive the second pass (first pass: 152 candidates), plus 17 conditioners.

| Type | 1-2 d | 3-5 d | 5-10 d | 2-4 w | Total |
|---|---|---|---|---|---|
| Reversal and overreaction | 13 | 15 | 11 | 0 | 39 |
| Momentum and drift | 2 | 3 | 2 | 0 | 7 |
| Event-driven | 1 | 10 | 5 | 0 | 16 |
| Calendar and scheduled flows | 6 | 6 | 2 | 1 | 15 |
| **Total** | **22** | **34** | **20** | **1** | **77** |

No relative-value or pure risk-premium theses: those belong to PX-A and PX-R. Priority: 14 A, 37 B, 26 C. The A list is PS2, PS3, PS6, PS11, PS14, PS18, PS31, PS33, PS34, PS42, PS45, PS55, PS56 and PS62. What was merged or removed is in the second-pass log at the end.

**What changed against the old library, and how this catalogue responds.**

- **The one-day wait.** Signals are now decided at 15:30 on bars to the previous close. A reversal seen in yesterday's bar has already had a full session to play out before we trade. Many theses below are built for that: reversal measured to today's open (PS3), gates on the autocorrelation at the lag we actually trade (PS56), multi-day accumulation of closing pressure (PS34), and events whose effect lasts several days. Each block is written on "bar d", so the same formula runs on the close panel (d = t−1) and on the 15:30 panel (d = t).
- **The smaller half.** Ranks 1,001-2,000 are new. News-driven continuation, attention spikes and tax-loss effects are expected there; order-splitting, index flow and option effects in the top half. Every block says which half it expects.
- **Old winners are taken apart, not repeated.** Close location (`clv_5d`), close-vs-VWAP (`rev_close_vwap`), gated reversals and weekday seasonality were the strongest old ideas. The blocks here ask what in each one carries the signal (PS2, PS33, PS34, PS56, PS62) and add states the old tests did not see: volume per day, trade size, liquidity shocks, rule-driven events and the calendar of forced flows.

## Notation used in every block

**Timing**

- `t` is the score day: the score is known at 15:30 of t and traded into the close of t. The first return earned is close t → close t+1.
- `d` is the **latest bar the score may use**. On the close panel d = t−1. On the 15:30 panel (`exec1530.panel_1530`) d = t, with the bar cut at 15:30. All formulas are written in d and need no change between the two.
- **[open-t]** marks a thesis that also uses the open of day t (`open`, `r_on` of t). The open prints at 09:30, so it is known at 15:30 of t on the close panel too. On the 15:30 panel it is simply part of bar d.

**Returns**

- `r`, `r_on`, `r_id`, `r_vw` = ln(1 + `ret`), ln(1 + `r_on`), ln(1 + `r_id`), ln(1 + `r_vwap`). Bars flagged `ret_suspect` are NaN.
- `x` = industry-relative return: `r` minus the equal-weighted mean of `r` over members with the same `sic2` that day. If fewer than 5 valid peers, the mean over all members is used. `x_on`, `x_id` are the same for the two legs.
- `σ(d)` = standard deviation of `x` over sessions d−63 … d−1 (at least 40 valid). It never includes bar d. `σ_on`, `σ_id` are the same for the legs.
- `z(d)` = clip(x(d)/σ(d), ±6). `z_on`, `z_id` likewise.
- `Z_k(d)` = clip( Σ_{j=0..k−1} x(d−j) / (σ(d−k+1)·√k), ±6 ): the k-day residual move in units of its own prior volatility. At least k−1 valid days.
- `mkt` = equal-weighted mean `r` over members. `β` = 252-session beta of `r` on `mkt` (at least 126), ending d−1.

**Volume and trades**

- `ADV(d)` = median `dv` over d−63 … d−1 (at least 40).
- `av(d)` = ln(dv(d)/ADV(d)) minus the cross-sectional median of that quantity over members on d. Subtracting the median removes market-wide volume days. `av_k(d)` = the same with the mean `dv` over d−k+1 … d against ADV(d−k+1).
- `nt(d)` = ln(trades(d) / median trades over d−63 … d−1), minus its cross-sectional median.
- `tsz(d)` = trade-size shock: ln(ats(d) / median ats over d−63 … d−1) minus its cross-sectional median, where `ats = dv / trades`.
- On the 15:30 panel volumes cover 09:30-15:30 on every session, so the norms are like for like.

**Bar shape (as-traded prices, within one session only)**

- `hl` = ln(high/low). `CLV` = (2·close − high − low)/(high − low), set to 0 when high = low.
- `cv` = ln(close/vwap). `ov` = ln(vwap/open). So `r_id = ov + cv`. `cvx`, `ovx` = `cv`, `ov` minus their industry means.
- **VWAP source.** For names whose `vwap` falls back to the daily bar (after-hours trades included) `cv` and `ov` are less clean. Every thesis using `vwap` should report results for tick-VWAP names and fallback names separately.

**Levels across days (split-safe)**

- `H*(d)` = logp(d) + ln(high(d)/close(d)); `L*(d)` = logp(d) + ln(low(d)/close(d)); `V*(d)` = logp(d) + ln(vwap(d)/close(d)); `O*(d)` = logp(d) + ln(open(d)/close(d)). These are the day's high, low, VWAP and open on the total-return scale and can be compared across days.

**Cross-section and events**

- `R(v)` = cross-sectional rank of v among members with a valid value on that day, mapped to [−0.5, +0.5]. `U(v)` = R(v) + 0.5, in [0, 1].
- `v ⟂ w` = residual of a cross-sectional OLS of v on w and a constant among members that day.
- `carry(ev, H)` = Σ_{j=0..H−1} (1 − j/H)·ev(d−j): an event value held for H sessions with linear decay; overlapping events add.
- **Top half** = universe ranks 1-1,000. **Bottom half** = ranks 1,001-2,000.

**Defaults**

- A stock is scored only if it is a `member` on d. If an input for the newest bar is NaN the score is NaN (no position). Returns are never forward-filled. Window statistics need the stated minimum of valid days.
- Sign: a high score means the stock is expected to outperform. The evaluator neutralises industry, beta, volatility and size afterwards, so the blocks don't.
- Unless a block says otherwise the final score is the raw value described; ranking or winsorising at the 1st/99th percentile before use is left to the harness, and every construction is already bounded or clipped.
- Horizon labels: **1-2 d**, **3-5 d**, **5-10 d**, **2-4 w** (only for calendar and event windows that run longer).

---

## A. Which part of a short move reverts

#### PS1 · `rev_kernel` — recency-weighted residual reversal
- **Thesis:** Price pressure from liquidity demand decays over several days. A reversal score should weight recent days more than a flat 5-day sum does, and with a one-day wait between bar and trade the best weighting is an open question.
- **Origin:** adapted from Lehmann (1990) and Jegadeesh (1990) (from memory); the kernel form is new.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** K(d) = Σ_{j=0..9} w_j·x(d−j)/σ(d−j), with w_j = 2^(−j/h). Missing days contribute 0 and the weights are renormalised; at least 7 of 10 days valid. Score = −K.
- **Variants:** h ∈ {1, 2, 4} days. A "difference kernel" with weights (+1, +1, −⅔, −⅔, −⅔) on days 0-4, scored −K: it tests whether a move that has already begun to revert has less left. Raw `r` in place of `x`. Expected strongest: h = 2 on the close panel (one day of reversal is already gone), h = 1 on the 15:30 panel.
- **Predictions:** positive. Stronger in the bottom half and for high-σ names. On the 15:30 panel the information coefficient should fall steadily as h grows. Doubt it if the flat 5-day sum beats every kernel, or the sign differs between halves.
- **Closest known factor / old idea:** short-term reversal; `rev_1d`, `rev_5d`, `rev_resid_5d`. Adds the kernel shape and per-day volatility scaling. It is the baseline the other blocks are compared with.
- **Priority:** B — a benchmark more than a discovery.

#### PS2 · `rev_three_leg` — overnight, open-to-VWAP and VWAP-to-close legs
- **Thesis:** The three legs of a day mix news and pressure differently. The overnight leg is mostly news and did not revert (`rev_on_5d`, −0.16). The VWAP-to-close leg is end-of-day pressure and reverted strongly (`rev_close_vwap`, 1.28). The open-to-VWAP leg has never been tested alone and should sit between them.
- **Origin:** new decomposition. The overnight/intraday split follows Lou, Polk & Skouras (2019, from memory).
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `r_on`, `open`, `vwap`, `close`, `sic2`; known at the close of d.
- **Construction:** for each day, a = x_on/σ_on, b = ovx/σ_id, c = cvx/σ_id. Score = Σ_{j=0..k−1} 2^(−j/2)·[λ·a − b − 2c](d−j), with λ = +0.5.
- **Variants:** k ∈ {1, 3, 5}; λ ∈ {−0.5, 0, +0.5}. The three single legs are registered as diagnostics; −b alone is the new one. Expected strongest: k = 3, λ = +0.5.
- **Predictions:** the c leg is strongest, the b leg is positive at about half the size, the a leg is near zero or slightly continuing. The b leg is stronger in the bottom half. Doubt it if −b has no information once −c is controlled for.
- **Closest known factor / old idea:** `rev_id_5d`, `rev_close_vwap`, `rev_on_5d`. Adds the open-to-VWAP leg and joint weights.
- **Priority:** A — splits the library's strongest cheap signal along a line nobody has tested.

#### PS3 · `rev_open_to_open` — reversal measured to today's open [open-t]
- **Thesis:** At 15:30 the freshest daily datum on the close panel is today's open. A reversal built on the open-to-open return includes the overnight leg that a close-to-close signal ending yesterday cannot see, and shortens the wait from one day to six hours.
- **Origin:** new; specific to the 15:30 timing.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `r_id` of t−1 (known at that close); `r_on` of t (known at 09:30 of t); `ret` history.
- **Construction:** 1-day: score = −clip( (x_id(t−1) + x_on(t)) / σ(t−1), ±6 ). k-day: with O*(t) = logp(t−1) + r_on(t), score = −[ (O*(t) − O*(t−k)) minus its industry mean ] / (σ(t−1)·√k).
- **Variants:** k ∈ {1, 3, 5}; gap-only: −z_on(t) where |z_on(t)| < 2, else 0 (small gaps without news). Expected strongest: k = 1.
- **Predictions:** positive. On the close panel it beats the same lookback measured close-to-close to t−1. On the 15:30 panel it adds nothing (the bar already contains today). Stronger in the bottom half. Doubt it if open-to-open is weaker than close-to-close: that would mean today's gap is mostly news that continues.
- **Closest known factor / old idea:** `rev_1d`, `rev_on_5d`. Different measurement point.
- **Priority:** A — a direct answer to the new timing rule.

#### PS4 · `tug_mag` — overnight gains sold through the day, by size
- **Thesis:** A day that gaps up and is sold all session shows daytime sellers leaning against overnight buyers. Akbas et al. find the daytime side overcorrects, so a stock with many such days outperforms afterwards. The old count version over 21 sessions scored 1.19; weighting by size and using 5-10 days should make it faster.
- **Origin:** adapted from Akbas, Boehmer, Jiang & Koch (2022, checked).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `r_on`, `r_id`; known at the close of d.
- **Construction:** per day u = min(max(r_on, 0), max(−r_id, 0))/σ (the gap-up that was given back) and v = min(max(−r_on, 0), max(r_id, 0))/σ (the gap-down that was bought back). T_k = Σ_{j=0..k−1} (u − v)(d−j). Score = +T_k.
- **Variants:** k ∈ {5, 10, 21}; the u leg only; the count version at k = 5 and 10; T_k ⟂ Σ x_id (what is left after plain intraday reversal). Expected strongest: k = 10.
- **Predictions:** positive. The u leg carries it and the v leg is weak, as in the paper. Stronger in the bottom half. Doubt it if nothing is left after controlling for intraday reversal.
- **Closest known factor / old idea:** `tug_21d` (count, 21 sessions), `rev_id_5d`. Adds magnitude, shorter windows and the residual diagnostic.
- **Priority:** B — the old version worked; this is a faster variant, not a new mechanism.

#### PS5 · `rev_convex` — reversal that fades out for extreme moves
- **Thesis:** Small and medium residual moves are mostly pressure and revert. Very large ones are mostly news and do not. A reversal score that grows with the move and then falls back to zero should beat a linear one.
- **Origin:** new construction. Motivation: Savor (2012, checked); Pritamani & Singal (2001, from memory).
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** q = Σ_{j=0..k−1} x(d−j)/(σ(d−k+1)·√k), not clipped. Score = −q·exp(−q²/(2c²)).
- **Variants:** k ∈ {1, 3, 5}; c ∈ {1.5, 2.5}; the hard version −clip(q, ±2). Expected strongest: k = 3, c = 2.5.
- **Predictions:** positive, with more information per unit of turnover than −Z_k. The advantage is larger in the bottom half, where jumps are more common. Doubt it if the linear score earns more in the |q| > 3 tail than in the middle.
- **Closest known factor / old idea:** `rev_resid_5d`. Adds the shape.
- **Priority:** B — cheap, and the shape test is informative whatever the result.

#### PS6 · `rev_ex_jump` — revert the ordinary days, follow the jump days
- **Thesis:** A jump day on heavy volume is news, which prices absorb slowly. Ordinary days are noise and pressure. Splitting the last week into the two kinds and giving them opposite signs should beat treating the week as one number.
- **Origin:** new on daily bars. Related: Jiang, Li & Wang (2021), "Pervasive underreaction" (from memory); the old `dx_jev_mat_reversal` did this with news data.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** for j = 0 … k−1, J_j = 1 if |z(d−j)| > 3 and av(d−j) > 0.7, else 0. D = Σ (1 − J_j)·x(d−j)/σ(d−j); Jmp = Σ J_j·z(d−j). Score = −D/√k + γ·Jmp.
- **Variants:** k ∈ {5, 10}; γ ∈ {0, 0.5, 1}; jump threshold 2.5, 3 or 4; without the volume condition. Expected strongest: k = 5, γ = 0.5, with the volume condition.
- **Predictions:** −D has a higher information coefficient than −Z_k. The jump term is positive (drift) in the bottom half and near zero in the top half. Doubt it if jumps revert (best γ < 0) in both halves.
- **Closest known factor / old idea:** `rev_5d`, `dx_jev_mat_reversal`, the planned M7 `jump_drift`. This needs no news or intraday data, so it covers all 2,000 names from 2004.
- **Priority:** A — separates the two forces that fight inside every reversal signal.

#### PS7 · `rev_asym_legs` — rebounds against fades
- **Thesis:** Liquidity is scarcer for sellers than for buyers: forced selling comes in bursts, and the investors who would normally buy a dip pull back after losses. Cheng et al. show reversal among losers depends on who is left to provide liquidity. So rebounds of losers and fades of winners should differ in size and should be tested apart.
- **Origin:** adapted from Cheng, Hameed, Subrahmanyam & Titman (2017, checked); Avramov, Chordia & Goyal (2006, from memory).
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** loser leg: score = max(−Z_k, 0). Winner leg: score = −max(Z_k, 0). Each is tested as its own alpha.
- **Variants:** k ∈ {1, 5}; the loser leg only for stocks whose 63-session industry-relative return to d−k is in the bottom third (Cheng et al.: stronger after a losing quarter). Expected strongest: loser leg, k = 5.
- **Predictions:** the loser leg has the higher information coefficient, more so in 2020-2023 and in the bottom half. The winner leg may dominate among low-priced, retail-heavy names where spikes fade. Doubt it if the two legs are equal within noise.
- **Closest known factor / old idea:** `rev_5d`. Adds the asymmetry.
- **Priority:** B — the split also tells the later model whether to treat the two sides differently.

#### PS8 · `streak_rev` — run length of same-sign days
- **Thesis:** A run of same-sign residual days is the footprint of an order worked over several days. The longer the run, the more pressure has built and the nearer its end. Because it ignores size, one news day cannot dominate it.
- **Origin:** new (trader folklore; no paper known to me).
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** s(d) = number of consecutive sessions ending at d on which x has the same sign as x(d); a NaN or zero ends the run. Score = −sign(x(d))·min(s, 6).
- **Variants:** cap at 4, 6 or 8; runs of x_id only; level version: number of consecutive sessions closing at a new 21-session low (score positive) or high (negative); score × U(av_5). Expected strongest: cap 6 on x.
- **Predictions:** positive, and non-linear: most of the effect at runs of 4 or more. Stronger in the top half, where institutions split orders. Doubt it if nothing is left after controlling for Z_5.
- **Closest known factor / old idea:** `rev_5d`. Path-dependent and size-free.
- **Priority:** B.

#### PS9 · `updays_share_rev` — share of up days
- **Thesis:** The share of up days in a window measures persistent one-sided pressure without letting a single large day set the sign.
- **Origin:** new.
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** p_k = (number of days with x > 0 minus number with x < 0)/k over d−k+1 … d (at least k−1 valid). Score = −p_k − 0.01·Z_k (the second term only breaks ties).
- **Variants:** k ∈ {5, 10}; the residual version −(p_k ⟂ Z_k). Expected most informative: k = 10 residual.
- **Predictions:** positive; the residual version smaller but still positive. Doubt it if the residual version is zero or negative.
- **Closest known factor / old idea:** `rev_5d`; the count used in `tug_21d`.
- **Priority:** C — probably subsumed by PS1 and PS8, but nearly free to test.

#### PS10 · `path_efficiency_rev` — smooth weeks against choppy weeks
- **Thesis:** A smooth one-directional week is a worked order and should revert when the order completes. A choppy week with the same net move has already been tested by two-sided flow. At monthly horizons the frog-in-the-pan result says the opposite (smooth moves continue), so the sign at one week is worth knowing.
- **Origin:** new at this horizon; mirrors Da, Gurun & Warachka (2014, from memory).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** ER_k = |Σ x| / Σ|x| over d−k+1 … d, in [0, 1]. Score = −Z_k·(0.5 + ER_k).
- **Variants:** k ∈ {5, 10}; the opposite hypothesis as a registered diagnostic: −Z_k·(1.5 − ER_k). Expected strongest: k = 5.
- **Predictions:** smooth moves revert more than choppy ones in the top half. In the bottom half smooth moves may continue (slow information), so the gate may flip there. Doubt it if −Z_k earns the same in the high and low thirds of ER.
- **Closest known factor / old idea:** `rev_5d`, `frog`.
- **Priority:** B.

#### PS11 · `voltime_rev` — reversal on a volume clock
- **Thesis:** Pressure builds and decays with traded volume, not with days. After a burst of volume the "last week of trading" is two days long; in a quiet stretch it is ten. Measuring the lookback in units of normal daily volume adapts the window by itself.
- **Origin:** new. The volume clock comes from Easley, López de Prado & O'Hara (2012, from memory).
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** q_j = dv(d−j)/ADV(d). Walk back from j = 0, adding q_j, until the sum reaches m; stop at 15 days at most. The last day is taken in proportion (if only 30% of its volume is needed, 30% of its x is used). X = sum of x over the span. Score = −X/(σ(d)·√m).
- **Variants:** m ∈ {2, 5, 10} ADV-days. Expected strongest: m = 5.
- **Predictions:** positive. Among stocks with |av_5| > 0.5, where the two clocks differ, it beats −Z_5; elsewhere they are the same. Doubt it if it never beats the calendar version in that subset.
- **Closest known factor / old idea:** `rev_5d`, `rev_volume_5d`. The old idea scaled the score by volume; this changes the clock.
- **Priority:** A — a different way to cut the same data, with a sharp test.

#### PS12 · `rev_vs_nday_vwap` — distance from what recent traders paid
- **Thesis:** The N-day VWAP is the average price recent traders paid. A close far above it means marginal buyers chased and recent buyers sit on gains; far below, recent buyers are under water. The distance is a reversal measure that weights each day by how much traded.
- **Origin:** new formulation (practitioner "anchored VWAP").
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `vwap`, `close`, `dv`, `logp`, `sic2`; known at the close of d.
- **Construction:** for j = 0 … N−1, p_j = exp(V*(d−j) − logp(d)) and share weight w_j ∝ dv(d−j)/p_j, normalised to sum to 1. D_N = −ln(Σ w_j·p_j). Score = −(D_N minus its industry mean)/σ(d).
- **Variants:** N ∈ {3, 5, 10, 21}; anchored: N = sessions since the last day with |z| > 3 and av > 1, capped at 21. Expected strongest: N = 5.
- **Predictions:** positive. It adds to −Z_N mainly when volume was uneven over the window. Doubt it if its rank correlation with −Z_N is above 0.95.
- **Closest known factor / old idea:** `rev_vwap_5d`, `rev_5d`; `dx_vshape_overhang` did the same over years.
- **Priority:** B.

#### PS13 · `range_position` — place of the close in the N-day range
- **Thesis:** Where the close sits between the highest high and lowest low of the last N days is a bounded reversal measure that uses intraday extremes. A close at the top of a 10-day range marks short-term buyers running out.
- **Origin:** practitioner indicator (stochastic %K, Williams %R); from memory.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `high`, `low`, `close`, `logp`, `sic2`; known at the close of d.
- **Construction:** HH = max H*(d−j), LL = min L*(d−j), j = 0 … N−1. P = (logp(d) − LL)/(HH − LL) − 0.5, set to 0 if HH = LL. Score = −(P minus its industry mean).
- **Variants:** N ∈ {5, 10, 21}. Expected strongest: N = 10.
- **Predictions:** positive, weaker than `clv_5d`, with thinner tails than −Z because it is bounded. Doubt it if the sign flips at N = 21 in the bottom half (short breakouts continuing).
- **Closest known factor / old idea:** `clv_5d` (one-day range), `rev_5d`.
- **Priority:** B.

#### PS14 · `liq_matched_horizon_rev` — lookback matched to the stock's liquidity
- **Thesis:** Dai et al. find that high-volatility stocks revert quickly and only on the latest days, while low-turnover stocks revert slowly and for longer. So the reversal lookback should lengthen as turnover falls and shorten as volatility rises.
- **Origin:** adapted from Dai, Medhat, Novy-Marx & Rizova (2023, NBER working paper 30917, checked).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `dv`, `sic2`; point-in-time market cap for turnover (allowed for scaling); all known at the close of d.
- **Construction:** turn = ADV/market cap (if cap is missing, use ADV). slow = U( R(−turn) − R(σ) ), in [0, 1]. Score = −[(1 − slow)·Z_2 + slow·Z_10].
- **Variants:** lookback pairs (Z_1, Z_5), (Z_2, Z_10), (Z_5, Z_21); slow from turnover only or from volatility only. Expected strongest: (Z_2, Z_10).
- **Predictions:** positive, and better than either fixed lookback. The interaction term (Z_2 − Z_10)·(slow − 0.5) is positive when tested alone. Doubt it if a fixed Z_5 is as good.
- **Closest known factor / old idea:** `dx_auction_horizon_rev`, which set the clock from the closing-auction share. Here the clock comes from daily data and a published result.
- **Priority:** A.

#### PS15 · `dip_in_trend` — short moves against the longer trend
- **Thesis:** A short move against the stock's own 3-12 month trend is more likely profit-taking or a dip than news, so it reverts. A short move with the trend is more likely continuation. A pullback on falling volume is the cleanest case.
- **Origin:** new combination (practitioner "buy the dip in an uptrend").
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `logp`, `dv`, `sic2`; known at the close of d.
- **Construction:** M = R( industry-relative (logp(d−5) − logp(d−126)) ), in [−0.5, 0.5]. g = 1 − 2·M·sign(Z_5), in [0, 2]: 2 when the 5-day move opposes a strong trend, 0 when it agrees. Score = −Z_5·g.
- **Variants:** trend window 63, 126 or 252 (always skipping the last 5 days); with volume: g·(1.5 − U(av_5)); a 3-day dip. Expected strongest: 126 with volume.
- **Predictions:** positive; counter-trend moves revert more than with-trend moves in both halves. Doubt it if with-trend moves revert as much, or if momentum-crash periods (spring 2020) turn it strongly negative.
- **Closest known factor / old idea:** the product of `rev_5d` and `mom_12_1`. Adds the explicit interaction and the volume condition.
- **Priority:** B.

#### PS16 · `rev_bucket_momentum` — reversal where it has been paying
- **Thesis:** Reversal profit is the wage of liquidity provision, and that wage persists by segment: where capital was scarce last month it is probably still scarce. Tilting the reversal toward the segments where it has recently paid follows the scarcity.
- **Origin:** new. Motivation: Nagel (2012, from memory), who ties reversal returns to liquidity-provider capital.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `sic2`, universe rank; known at the close of d.
- **Construction:** buckets b = SIC division (first digit of `sic2`) × universe half, up to 20. For each session s, π_b(s) = mean over stocks in b of −Z_3(s−2)·x(s)/σ(s): the payoff of a signal seen at bar s−2 and earned on s. T_b(d) = mean(π_b)/std(π_b)·√L over s = d−L+1 … d. Score_i = −Z_3,i(d)·(1 + clip(T_b/2, −1, 1)).
- **Variants:** L ∈ {21, 63, 126}; buckets by σ quintile instead. Expected strongest: L = 63.
- **Predictions:** positive, and the tilt term −Z_3·clip(T_b/2, −1, 1) is positive alone. Doubt it if the tilt term is zero or negative (reversal pay rotates across segments instead of persisting).
- **Closest known factor / old idea:** none for reversal; `dx_latent_factor_mom` did this for style factors.
- **Priority:** B.

#### PS17 · `rev_industry_load` — residual moves when the whole industry moved
- **Thesis:** Liquidity providers in a sector share a balance sheet. When the whole industry is sold they are already loaded, so a stock that falls further than its peers is cushioned less: its excess move is larger and reverts more.
- **Origin:** adapted from Andrade, Chang & Seasholes (2008, from memory) on cross-stock price pressure.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** I_k = industry mean of (r − β·mkt) summed over d−k+1 … d, divided by the standard deviation of that k-day sum over the previous 252 sessions → zI. Score = −Z_k·(1 + 0.5·clip(sign(Z_k)·zI, −2, 2)).
- **Variants:** k ∈ {1, 3, 5}; the market move in place of the industry move. Expected strongest: k = 3.
- **Predictions:** residual moves in the industry's direction revert more than those against it, mostly on the downside. The competing story is slow spread of industry news, in which same-direction residuals continue; the test separates them. Doubt the pressure story if the gate term is negative.
- **Closest known factor / old idea:** `rev_resid_5d`, `rev_ind_hedged_21d`.
- **Priority:** C — two stories with opposite signs.

## B. Moves with and without volume

#### PS18 · `lowvol_move_rev` — fade the part of the move made on thin volume
- **Thesis:** A price move made on unusually little volume was made by a thin book, not by broad agreement, and is the part most likely to revert. The old `rev_volume_5d` weighted the other way (more reversal after high-volume weeks) and barely beat plain reversal, so the per-day opposite is worth testing.
- **Origin:** adapted from Campbell, Grossman & Wang (1993) and Cooper (1999) (both from memory). They disagree on the sign; Cooper finds low-volume reversals stronger among large stocks.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** per-day weight ω_j = clip(1 − av(d−j), 0, 2), higher when volume was below normal. X = Σ_{j=0..k−1} ω_j·x(d−j)/σ(d−j). Score = −X/√k.
- **Variants:** k ∈ {1, 3, 5}; weights from `nt` (trade count) instead of dollar volume; the mirror ω' = clip(1 + av, 0, 2) as a registered diagnostic. Expected strongest: k = 3.
- **Predictions:** positive. Low-volume weighting beats the mirror in the top half. In the bottom half high-volume moves may revert more (attention spikes), so the mirror may win there. Doubt it if the mirror wins in both halves.
- **Closest known factor / old idea:** `rev_volume_5d`, which used the week's total volume and the opposite tilt. Here each day carries its own weight.
- **Priority:** A.

#### PS19 · `excess_impact_rev` — moves larger than their volume explains
- **Thesis:** Each stock has a normal price move per dollar traded. A day that moved far more than its volume explains hit a thin book, and the excess reverts. A day that moved less than its volume explains saw heavy two-sided trading that absorbed the pressure, and that move is more likely to stand.
- **Origin:** new; built on Amihud (2002) and square-root price impact.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** λ(d) = |x(d)| / √(dv(d)/ADV(d)). λ̄(d) = median of λ over d−63 … d−1. E(d) = clip(ln(λ(d)/λ̄(d)), ±3), set to 0 when |z(d)| < 0.25. Score = −Σ_{j=0..k−1} 2^(−j)·sign(x(d−j))·max(E(d−j), 0)·min(|z(d−j)|, 4).
- **Variants:** k ∈ {1, 3}; linear impact |x|/dv; adding a continuation term +sign(x)·max(−E, 0)·min(|z|, 4) for absorbed moves. Expected strongest: k = 3, square-root.
- **Predictions:** positive, strongest in the bottom half. The absorbed-move term is weakly positive. Doubt it as a separate idea if it matches PS18 within noise (then merge them).
- **Closest known factor / old idea:** `amihud_chg` (unsigned level change, monthly, −0.24). A signed daily excess is new.
- **Priority:** B.

#### PS20 · `dyn_volret_forecast` — each stock's own volume-return dynamics
- **Thesis:** Llorente et al. show the link between volume and next-day return differs by stock. Where trading is mostly speculative, high-volume moves continue; where it is mostly hedging and rebalancing, they reverse. Estimating each stock's own coefficients and forecasting with them uses that difference directly.
- **Origin:** adapted from Llorente, Michaely, Saar & Wang (2002, checked); Pástor & Stambaugh (2003) for the alternative regressor (from memory).
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** for each stock, OLS over pairs (s, s+h) with s+h ≤ d in the last L sessions: x(s+h) = c0 + c1·x(s) + c2·x(s)·av(s). Use h = 2 on the close panel (the return actually earned) and h = 1 on the 15:30 panel. Shrink c1 and c2 halfway to their cross-sectional medians. Score = (c1 + c2·av(d))·x(d)/σ(d).
- **Variants:** L ∈ {126, 252}; the Pástor-Stambaugh form with regressor sign(x(s))·dv(s)/ADV(s); no shrinkage; the c2 term alone. Expected strongest: L = 252 with shrinkage.
- **Predictions:** positive. c2 is higher (more continuation on volume) in the bottom half. Doubt it if it is no better than one common coefficient for all stocks, which would mean the stock-level estimates are noise.
- **Closest known factor / old idea:** `dx_ac_gated_rev` (lag-1 autocorrelation, negative part only). Adds the volume interaction, both signs and the traded lag.
- **Priority:** B.

#### PS21 · `signed_volume_imbalance` — who was the aggressive side
- **Thesis:** If a stock's up days carried more volume than its down days, buyers were the aggressive side over the window. Net of the return itself, this estimated order imbalance measures pressure that has not yet been paid back.
- **Origin:** adapted from Chordia & Subrahmanyam (2004, from memory), with daily-bar proxies; bulk volume classification from Easley, López de Prado & O'Hara (2012, from memory).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** OI_k = Σ_j dv(d−j)·(2Φ(z(d−j)) − 1) / Σ_j dv(d−j), j = 0 … k−1, Φ the normal distribution function. Score = −(OI_k ⟂ Z_k).
- **Variants:** k ∈ {5, 10, 21}; sign(x) in place of 2Φ(z) − 1; not residualised; the plain gap between the volume-weighted and the equal-weighted mean of x. Expected strongest: k = 10, residualised.
- **Predictions:** positive, stronger in the bottom half. Doubt it if the residualised version has no information.
- **Closest known factor / old idea:** `rev_volume_5d`. Per-day signing and removal of the return itself are new.
- **Priority:** B.

#### PS22 · `accum_dist_flow` — volume-weighted close location
- **Thesis:** Close location in the day's range reverts (`clv_5d`, 1.53). If it measures pressure, days with more volume should count more. Volume-weighted close location is the dollar-weighted version of the same signal.
- **Origin:** practitioner indicator (Chaikin money flow), from memory; new as a reversal test.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `high`, `low`, `close`, `dv`, `sic2`; known at the close of d.
- **Construction:** CMF_k = Σ_j CLV(d−j)·dv(d−j) / Σ_j dv(d−j), j = 0 … k−1. Score = −(CMF_k minus its industry mean).
- **Variants:** k ∈ {3, 5, 10}; the pure volume tilt: −(CMF_k − mean CLV over the same days). Expected strongest: k = 5.
- **Predictions:** positive, and better than equal-weighted CLV if the pressure reading is right. The pure tilt is positive alone. Doubt the pressure reading if the tilt is zero or negative.
- **Closest known factor / old idea:** `clv_5d`. Adds volume weighting.
- **Priority:** B.

#### PS23 · `ret_vol_corr` — volume that chases price
- **Thesis:** When a stock's volume rises on its up days and falls on its down days for a few weeks, its buyers are arriving because it is rallying. Demand of that kind lifts the price above what holders without the excitement would pay, and it comes back.
- **Origin:** practitioner signal (price-volume correlation), from memory; the story is Barber & Odean (2008, checked).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** ρ = rank correlation of x(s) with ln(dv(s)/dv(s−1)) over s = d−k+1 … d (at least 80% valid). Score = −ρ.
- **Variants:** k ∈ {10, 21, 42}; Pearson correlation; correlation of x with av instead of the change. Expected strongest: k = 21.
- **Predictions:** positive, stronger in the bottom half and for high-σ names. Doubt it if the sign differs between halves and between 2012-2019 and 2020-2023.
- **Closest known factor / old idea:** none in the library.
- **Priority:** C.

#### PS24 · `quiet_volume_premium` — volume shocks without a price move
- **Thesis:** A volume shock makes a stock visible to more investors and widens its pool of buyers for weeks. The old 5-over-252 version was flat (0.07), probably because most volume spikes come with large moves that revert. The visibility effect should show in volume shocks that came without a price move.
- **Origin:** adapted from Gervais, Kaniel & Mingelgrin (2001, checked).
- **Type · horizon:** drift · 5-10 d
- **Inputs:** `dv`, `ret`, `sic2`; known at the close of d.
- **Construction:** ev(d) = clip(av(d), −2, 3) if |z(d)| < 0.75, else 0. Score = carry(ev, H).
- **Variants:** H ∈ {5, 10, 20}; the paper's indicator: +1 if dv(d) is among the top 5 of the last 50 sessions, −1 if among the bottom 5, whatever the return; av ⟂ |z| instead of the cut-off; the stock's share of its industry's dollar volume in place of dv. Expected strongest: H = 10 with the quiet condition.
- **Predictions:** positive on both sides (low-volume shocks are followed by lower returns). Stronger in the bottom half and for names with few trades. Doubt it if the quiet version is no better than the old `abn_volume`.
- **Closest known factor / old idea:** `abn_volume`. Conditions on no price move and defines the shock by day.
- **Priority:** B.

#### PS25 · `attention_spike_fade` — after the crowd arrives
- **Thesis:** Individuals are net buyers of whatever grabs attention: an extreme one-day return in either direction, on abnormal volume, in many small trades. Their buying lifts the price for a day or two and then fades.
- **Origin:** adapted from Barber & Odean (2008, checked); Seasholes & Wu (2007, from memory).
- **Type · horizon:** event · 3-5 d
- **Inputs:** `ret`, `dv`, `trades`, `sic2`; known at the close of d.
- **Construction:** event when |z(d)| > 2 and av(d) > 0.7. A(d) = min(|z(d)|, 6)/3 + max(av(d), 0) + max(−tsz(d), 0). ev(d) = A(d) on event days, else 0. Score = −carry(ev, H).
- **Variants:** H ∈ {3, 5, 10}; up events only; down events only; without the trade-size term. Expected strongest: H = 5.
- **Predictions:** positive after both up and down events, stronger after up events, in the bottom half and for low-priced names. Doubt the unsigned form if down events rebound strongly; then keep only the up events.
- **Closest known factor / old idea:** `abn_trades`, `max5`. Event-based, unsigned and short.
- **Priority:** B.

#### PS26 · `second_day_confirmation` — what the next day says about a big move
- **Thesis:** The day after a big move shows what the move was. If volume stays high and the price holds or extends, information is still being traded and the move continues. If volume collapses and the price gives ground, it was a liquidity shock and the reversal continues.
- **Origin:** new.
- **Type · horizon:** event · 3-5 d
- **Inputs:** `ret`, `dv`, `sic2`; the event bar is d−1 and the confirmation bar is d.
- **Construction:** event at e = d−1: |z(e)| > 2.5 and av(e) > 0.7. hold = clip(sign(z(e))·z(d), ±3)/3. keep = clip(av(d) − 0.5·av(e), −1, 1). C = hold + keep. ev(d) = sign(z(e))·C·min(|z(e)|, 6)/3. Score = carry(ev, H).
- **Variants:** H ∈ {3, 5}; price-only C; volume-only C; the event two days back with both later days averaged. Expected strongest: H = 5, both parts.
- **Predictions:** positive, mostly from the continuation side and the bottom half. Doubt it if nothing is left after controlling for −z(d), since "held its ground" is partly just yesterday's return.
- **Closest known factor / old idea:** `dx_unfilled_gap_drift`. That used the fill within the gap day; this uses the following day's price and volume.
- **Priority:** B.

#### PS27 · `capitulation_day` — climax volume at the end of a slide
- **Thesis:** After a multi-day slide, a day of extreme volume and range that closes off its low marks forced sellers finishing: margin calls and stops have been hit and someone absorbed them. With those sellers gone the price recovers. The mirror at tops is a blow-off: climax volume after a run, closing off the high.
- **Origin:** practitioner (selling climax), from memory; new as a test.
- **Type · horizon:** event · 3-5 d
- **Inputs:** `ret`, `dv`, `high`, `low`, `close`; known at the close of d.
- **Construction:** climax(d) = av(d) > 1 and hl(d) > 2 × median hl over d−63 … d−1. Bottom: Z_10(d−1) < −1.5, climax(d), CLV(d) > 0 → ev = +min(av(d), 3). Top: Z_10(d−1) > 1.5, climax(d), CLV(d) < 0 → ev = −min(av(d), 3). Score = carry(ev, H).
- **Variants:** H ∈ {3, 5, 10}; without the CLV condition; a "flush" form without the prior slide: lower wick ln(min(open, close)/low) > 3σ_id and CLV > 0. Expected strongest: H = 5, full conditions.
- **Predictions:** positive; bottoms stronger than tops; bottom half. Sparse: under 1% of stock-days. Doubt the story if dropping the CLV condition improves it (then a close at the low rebounds more, which is plain reversal).
- **Closest known factor / old idea:** `rev_5d` with `abn_volume`. The three-part event is new.
- **Priority:** B.

#### PS28 · `breakout_on_volume` — new short-term highs with and without volume
- **Thesis:** A close at a new N-day high normally fades (PS13). When it comes on abnormal volume, a broad set of traders has accepted the level and attention follows, so it continues. Without volume it is a thin probe that fails.
- **Origin:** new at this horizon; practitioner.
- **Type · horizon:** drift · 3-5 d
- **Inputs:** `high`, `low`, `close`, `logp`, `dv`; known at the close of d.
- **Construction:** up-break if logp(d) > max H*(d−N … d−1); down-break if logp(d) < min L*(d−N … d−1); sign s = +1 or −1. ev(d) = s·clip(av(d) − 0.5, −1.5, 2): follow the break when volume is above about 1.65 times normal, fade it otherwise. Score = carry(ev, H).
- **Variants:** N ∈ {10, 21, 63}; H ∈ {3, 5, 10}. Expected strongest: N = 21, H = 5.
- **Predictions:** positive. The follow side is stronger in the bottom half, the fade side in the top half. Doubt it if high-volume breaks fade more than low-volume ones, as the old `rev_volume_5d` hints.
- **Closest known factor / old idea:** `dx_hi52_cross_event` (252 sessions, 0.66 best). Short windows and a volume-dependent sign.
- **Priority:** B.

#### PS29 · `impact_asym` — a thinner bid than offer
- **Thesis:** If a stock has lately moved more per dollar on its down days than on its up days, the bid side of its book is thinner than the offer: buyers have stepped back or sellers are impatient. That imbalance in liquidity supply lasts for days, so the stock keeps slipping.
- **Origin:** adapted from Brennan, Huh & Subrahmanyam (2013, from memory), who price sell-side illiquidity as a monthly premium.
- **Type · horizon:** drift · 3-5 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** over d−k+1 … d: λ⁻ = mean of |x|/dv on days with x < 0, λ⁺ = the same on days with x > 0 (at least 3 days each). IA = ln(λ⁻/λ⁺). Score = −(IA minus its industry mean).
- **Variants:** k ∈ {10, 21, 42}; range-based: ln(open/low)/dv against ln(high/open)/dv, averaged over all days. Expected strongest: k = 21.
- **Predictions:** positive at 1-5 days. At one month the premium story predicts the opposite sign, so the decay curve should cross zero. Doubt it if IA is −Z_k in disguise (rank correlation above 0.8).
- **Closest known factor / old idea:** `amihud_chg`. The signed asymmetry is new.
- **Priority:** C.

#### PS30 · `vol_slope_x_move` — moves that gain or lose participants
- **Thesis:** A week-long move on which volume shrinks day by day is running out of participants and should revert. One on which volume grows each day is drawing new traders in and should last longer.
- **Origin:** new (practitioner "volume confirms the trend").
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** b_k = OLS slope of av(d−j) on time over the k days (positive = rising volume), divided by the cross-sectional standard deviation of b_k that day, clipped to ±2. Score = −Z_k·(1 − 0.5·b_k).
- **Variants:** k ∈ {5, 10}; the slope of `nt`. Expected strongest: k = 5.
- **Predictions:** moves on shrinking volume revert more. Doubt it if the gate term Z_k·b_k has no information alone.
- **Closest known factor / old idea:** `rev_volume_5d` (volume level). The trend of volume inside the window is new.
- **Priority:** C.

## C. Trade size and trade count

#### PS31 · `ats_signed_move` — small-trade moves against large-trade moves
- **Thesis:** The average trade size shows who drove a day. A move made in smaller trades than usual was retail or noise and reverts. A move made in larger trades than usual was institutional, and institutions work an order over several days, so it continues.
- **Origin:** new. Related: Kyle & Obizhaeva's trade-size invariance and the retail-trading literature (from memory).
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `ret`, `dv`, `trades`, `sic2`; known at the close of d.
- **Construction:** Score = Σ_{j=0..k−1} 2^(−j)·z(d−j)·clip(tsz(d−j), −1.5, 1.5). A positive trade-size shock follows the move; a negative one fades it.
- **Variants:** k ∈ {1, 3, 5}; only days with |z| > 1; a week version: Z_5 × (mean of tsz over the 5 days). Expected strongest: k = 3.
- **Predictions:** positive in both halves; the fade side stronger in the bottom half and for low prices. Trade sizes fell through 2012-2023 (odd lots, fractional shares); the 63-session own median and the cross-sectional median remove that drift. Doubt it if the sign is negative (large-trade moves revert because blocks demand liquidity).
- **Closest known factor / old idea:** `trade_size` (unsigned level change over 5 against 252 sessions, 0.11). The interaction with the signed return is new.
- **Priority:** A — uses a field (`trades`) that almost nothing in the library uses, on a clear story.

#### PS32 · `retail_frenzy_fade` — many more trades, each smaller
- **Thesis:** A sudden jump in the number of trades with a falling average trade size is a retail crowd arriving. Crowds buy, the price is lifted, and it falls back within days. The old versions used 5-over-252 windows and a 1-4 week horizon; the effect should be largest right after the daily spike.
- **Origin:** adapted from Barber & Odean (2008, checked); the old `abn_trades` and `trade_size`.
- **Type · horizon:** event · 3-5 d
- **Inputs:** `trades`, `dv`, `ret`; known at the close of d.
- **Construction:** F(d) = max(nt(d), 0)·max(−tsz(d), 0). ev(d) = F(d)·(1 + max(z(d), 0)). Score = −carry(ev, H).
- **Variants:** H ∈ {2, 5, 10}; without the up-move multiplier; a 2-day spike (mean of F over d−1, d). Expected strongest: H = 5 with the multiplier.
- **Predictions:** positive (frenzy names underperform), concentrated in 2020-2021 and in the bottom half; near zero in the top half in 2012-2019. Doubt it if frenzy names keep rising for a week or more in the bottom half.
- **Closest known factor / old idea:** `abn_trades`, `trade_size`. Daily spike, both conditions together, short horizon.
- **Priority:** B.

## D. Close location, VWAP and the shape of the bar

#### PS33 · `clv_resid` — what in close location carries the signal
- **Thesis:** `clv_5d` was one of the best old signals, but close location is correlated with the day's return and with close-vs-VWAP, both known to revert. The part of close location that neither explains shows whether "where in the range" matters by itself.
- **Origin:** new construction on the old `clv_5d`.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `high`, `low`, `close`, `vwap`, `r_on`, `ret`; known at the close of d.
- **Construction:** each day, u = CLV ⟂ (z, cv/σ_id, x_on/σ_on). Score = −Σ_{j=0..k−1} 2^(−j/2)·u(d−j).
- **Variants:** k ∈ {1, 3, 5}; weighting wide-range days more: u·(0.5 + U(hl / median hl over 63)). Expected strongest: k = 3.
- **Predictions:** positive but smaller than `clv_5d`. If it is near zero, close location adds nothing to return plus close-vs-VWAP, and the library is double-counting. Doubt it as a separate signal in that case.
- **Closest known factor / old idea:** `clv_5d`. Orthogonalised and faster.
- **Priority:** A — tells us what the library's best cheap signal is made of.

#### PS34 · `cvwap_run` — closing pressure that builds over days
- **Thesis:** One day's close above VWAP reverts the next day (1.28). Several days in a row of closing above VWAP mean someone is buying into every close, typically benchmarked or index-related flow. That pressure accumulates and unwinds over days once the buyer is done, so a multi-day sum should survive the one-day wait better than the single day.
- **Origin:** new extension of `rev_close_vwap`.
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `close`, `vwap`, `dv`, `sic2`; known at the close of d.
- **Construction:** P = Σ_{j=0..k−1} 2^(−j/h)·cvx(d−j)/σ_id(d−j). Score = −P.
- **Variants:** (k, h) ∈ {(1, –), (3, 2), (5, 3), (10, 5)}; dollar-pressure weights: cvx·clip(1 + av, 0, 3); range-normalised: cv/hl. Expected strongest: (5, 3).
- **Predictions:** positive, decaying more slowly than `rev_close_vwap`. Stronger in the top half, where closing-auction flow concentrates. Doubt the accumulation story if all the information is in j = 0.
- **Closest known factor / old idea:** `rev_close_vwap` (one day).
- **Priority:** A.

#### PS35 · `vwap_in_range` — where in the day's range the volume traded
- **Thesis:** VWAP near the top of the day's range means buyers paid up at the highs. The old intraday version of this (VWAP against the time-weighted price) was negative in every cell and its sign flip was registered. A daily-bar proxy reaches back to 2004 and covers every name.
- **Origin:** new on daily bars; relative of the old M11 `vwap_twap_accum` and its flip `vwap_twap_rev`.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `high`, `low`, `vwap`, `close`, `ret`; known at the close of d.
- **Construction:** vloc = (2·vwap − high − low)/(high − low), clipped to [−1, 1], 0 when high = low. u = vloc ⟂ (CLV, z). Score = −Σ_{j=0..k−1} 2^(−j)·u(d−j).
- **Variants:** k ∈ {1, 3, 5}; raw vloc; vwap against (open + high + low + close)/4. Expected strongest: k = 3 residual.
- **Predictions:** positive, small. Only meaningful for tick-VWAP names. Doubt it if the residual version is zero.
- **Closest known factor / old idea:** `vwap_twap_rev` (post-hoc, 5-minute data from 2011).
- **Priority:** C.

#### PS36 · `wick_rejection` — prices the session refused
- **Thesis:** A long upper wick means the stock traded well above where it could hold: sellers rejected those prices. A long lower wick is buyers rejecting low prices. That says where resting supply and demand sit, which the close alone does not.
- **Origin:** practitioner candlestick reading (from memory); new as a test.
- **Type · horizon:** drift · 1-2 d
- **Inputs:** `open`, `high`, `low`, `close`, `ret`; known at the close of d.
- **Construction:** up = ln(high/max(open, close)); lo = ln(min(open, close)/low). W = (lo − up)/σ_id(d): positive when low prices were rejected. u = W ⟂ (z, CLV). Score = +Σ_{j=0..k−1} 2^(−j)·u(d−j).
- **Variants:** k ∈ {1, 3}; raw W, expected to have the opposite sign because it behaves like close location (diagnostic); only wicks longer than 1σ_id. Expected strongest: k = 1 residual.
- **Predictions:** weakly positive. Doubt it if the residual has no information or the sign is negative (then wicks are just close location).
- **Closest known factor / old idea:** `clv_5d`.
- **Priority:** C.

#### PS37 · `close_at_extreme` — closing on the high or the low
- **Thesis:** Closing within a hair of the day's high or low on a wide-range day is a discrete state: the buying or selling had not finished at the bell. The old close-location result says the push is then given back. The question is whether the extreme state pays more than a straight line through close location implies.
- **Origin:** new event form of close location.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `high`, `low`, `close`; known at the close of d.
- **Construction:** ev(d) = −1 if CLV(d) ≥ 0.9; +1 if CLV(d) ≤ −0.9; else 0; multiplied by 0.5 + U(hl(d) / median hl over d−63 … d−1). Score = carry(ev, H).
- **Variants:** threshold 0.8, 0.9 or 0.97; H ∈ {1, 3, 5}; only when av(d) > 0. Expected strongest: 0.9, H = 3.
- **Predictions:** positive, with a larger payoff per event than linear close location implies. Doubt the convexity if the payoff is just proportional to CLV.
- **Closest known factor / old idea:** `clv_5d`.
- **Priority:** C.

#### PS38 · `inside_day_breakout` — a break out of narrow ranges
- **Thesis:** A run of narrowing daily ranges means traders are waiting. The first close outside the compressed range tends to follow through: orders that were waiting on both sides are released one way, and stops sit just outside.
- **Origin:** practitioner (Crabel's narrow-range and inside days), from memory. The old catalogue's M13 `quiet_range_run` used intraday ranges.
- **Type · horizon:** drift · 3-5 d
- **Inputs:** `high`, `low`, `close`, `logp`, `dv`; known at the close of d.
- **Construction:** comp(d−1) = clip(1 − mean(hl over d−n … d−1) / median(hl over d−63 … d−n−1), 0, 0.8). Break at d: +1 if logp(d) > max H*(d−n … d−1); −1 if logp(d) < min L*(d−n … d−1); else 0. ev(d) = break·comp(d−1)/0.8. Score = carry(ev, H).
- **Variants:** n ∈ {3, 5, 7}; H ∈ {2, 5}; requiring av(d) > 0. Expected strongest: n = 5, H = 5, with volume.
- **Predictions:** positive (continuation), one of the few continuation theses here; stronger in the bottom half. Doubt it if breaks out of compression revert like any other close at a range extreme.
- **Closest known factor / old idea:** PS13 gives the unconditional, opposite-signed result.
- **Priority:** C.

#### PS39 · `failed_break_sweep` — through the old low and back
- **Thesis:** Stop orders cluster just beyond a recent low. A day that trades through the prior N-day low and closes back above it has triggered those stops and found buyers: the mechanical sellers are done, and whoever absorbed them is long. The mirror holds at highs.
- **Origin:** practitioner ("turtle soup", Raschke & Connors), from memory; new as a test.
- **Type · horizon:** event · 3-5 d
- **Inputs:** `high`, `low`, `close`, `logp`; known at the close of d.
- **Construction:** LLp = min L*(d−N … d−1); HHp = max H*(d−N … d−1). Down-sweep: L*(d) < LLp and logp(d) > LLp → ev = +clip((LLp − L*(d))/σ(d), 0, 3). Up-sweep: H*(d) > HHp and logp(d) < HHp → ev = −clip((H*(d) − HHp)/σ(d), 0, 3). Score = carry(ev, H).
- **Variants:** N ∈ {10, 21, 63}; H ∈ {2, 5}; requiring av(d) > 0. Expected strongest: N = 21, H = 5.
- **Predictions:** positive in both halves, stronger on abnormal volume. Doubt it if it adds nothing to what CLV and Z_k of the same day already predict (test the residual).
- **Closest known factor / old idea:** PS13, `clv_5d`. Uses the level structure across days.
- **Priority:** B.

#### PS40 · `close_pressure_gap_confirm` — yesterday's closing push, judged by today's open [open-t]
- **Thesis:** Yesterday's close-vs-VWAP push usually reverts. If this morning's open gapped further the same way, the push was informed and the reversal bet is off. If the open already gave it back, the reversal is done. What is left to earn sits in the names that opened flat.
- **Origin:** new.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `close`, `vwap` of t−1 (known at that close); `r_on` of t (known at 09:30 of t).
- **Construction:** c = cvx(t−1)/σ_id(t−1), the push. g = sign(c)·x_on(t)/σ_on(t−1), the gap in the push's direction. q = sign(c)·x_on(t)/|cvx(t−1)|, the gap as a fraction of the push. Reversal weight A: if q ≤ 0 (the open gave some back), A = clip(1 + q, 0, 1), the share of the push still standing; if q > 0 (the open extended it), A = clip(1 − g, 0, 1). Follow weight B = clip(g − 1, 0, 2). Score = −c·A + 0.5·c·B.
- **Variants:** the reversal term only; hard thresholds at g = 0.5, 1, 1.5 in place of the ramps. Expected strongest: both terms.
- **Predictions:** positive, and better than −c(t−1) alone on the close panel. Doubt it if conditioning on the gap does not help.
- **Closest known factor / old idea:** `rev_close_vwap`, used one day late.
- **Priority:** B.

#### PS41 · `trend_day_followthrough` — one-way days
- **Thesis:** On a trend day the stock opens at one end of its range and closes at the other with little retracement. One side was in control all session, as when a large order is worked through the day. Such orders often take more than one day, so trend days should revert less than ordinary days of the same size, or continue.
- **Origin:** new; the practitioner notion of a trend day.
- **Type · horizon:** drift · 1-2 d
- **Inputs:** `open`, `high`, `low`, `close`, `ret`, `dv`; known at the close of d.
- **Construction:** TD = |ln(close/open)|/hl, in [0, 1], 0 when hl = 0. Score = z(d)·(TD(d) − 0.6) when |z(d)| > 0.5, else 0: follow one-way days, fade two-way days.
- **Variants:** pivot 0.5, 0.6 or 0.75; only when av(d) > 0; the opposite hypothesis −z·TD as a diagnostic. Expected strongest: 0.6 with volume.
- **Predictions:** uncertain. My prior: one-way days on high volume continue for 1-3 days in the top half and revert in the bottom half. This competes with close location, which says a close at the extreme reverts. Doubt it if −z earns the same in the high and low thirds of TD.
- **Closest known factor / old idea:** `clv_5d` (opposite prediction for the same days).
- **Priority:** C.

## E. Gaps, extreme days and rule-driven events

#### PS42 · `extreme_day_info_split` — big moves with and without news, told from the bar
- **Thesis:** Savor shows that large moves with news drift and large moves without news reverse. From bars alone the best news proxy is how the move arrived: mostly in the overnight gap and on heavy volume means news; an intraday slide on ordinary volume means pressure.
- **Origin:** adapted from Savor (2012, checked); Chan (2003) and Pritamani & Singal (2001) (from memory).
- **Type · horizon:** event · 3-5 d
- **Inputs:** `ret`, `r_on`, `dv`, `sic2`; known at the close of d.
- **Construction:** event when |z(d)| > 3 (z not clipped here, capped at 8). gs = clip(x_on(d)/x(d), 0, 1), the share of the move that came overnight. info = 0.5·gs + 0.5·clip(av(d)/2, 0, 1), in [0, 1]. ev(d) = sign(z)·min(|z|, 8)/3·(2·info − 1): follow when info is high, fade when low. Score = carry(ev, H).
- **Variants:** H ∈ {3, 5, 10}; threshold 2.5, 3 or 4; gap share only; volume only; a "recurring date" flag that sets info = 1 when the stock also had a |z| > 3 day within ±3 sessions of 63, 126, 189 or 252 sessions earlier (an earnings-like cadence). Expected strongest: H = 5, threshold 3, both proxies.
- **Predictions:** positive. The drift side is stronger in the bottom half and for bad news; the fade side is stronger in the top half. Doubt it if the info score does not separate the two (both sides earn the same sign).
- **Closest known factor / old idea:** `dx_jev_mat_reversal` (needs news, 0.84 best), `dx_unfilled_gap_drift`. Bars only, from 2004, for all 2,000 names.
- **Priority:** A.

#### PS43 · `gap_today_drift` — a very large gap this morning [open-t]
- **Thesis:** A very large gap at this morning's open is almost always news. Under-reaction to news shows as drift over the next days. Using today's open, the position is entered at today's close, one day earlier than a signal that waits for the full bar.
- **Origin:** adapted from the post-announcement drift literature; the old `dx_unfilled_gap_drift` waited for the close and held for weeks.
- **Type · horizon:** event · 3-5 d
- **Inputs:** `r_on` of t (known at 09:30 of t); `σ_on` from earlier bars.
- **Construction:** g = x_on(t)/σ_on(t−1). Event when |g| > 4. ev(t) = sign(g)·min(|g|, 10)/4. Score(t) = Σ_{j=0..H−1} (1 − j/H)·ev(t−j).
- **Variants:** threshold 3, 4 or 6; H ∈ {1, 3, 5, 10}; on the 15:30 panel, multiply ev by the share of the gap still standing at 15:30: clip(1 + x_id(t)/x_on(t), 0, 1.5). Expected strongest: threshold 4, H = 5.
- **Predictions:** positive, stronger for gaps down and in the bottom half; near zero for the top half in 2012-2019, as the old result suggests. Doubt it if the sign is negative at H = 1-3 in both halves (gaps overshoot).
- **Closest known factor / old idea:** `dx_unfilled_gap_drift` (0.14 best). Rare extreme events, earlier entry, shorter hold.
- **Priority:** B.

#### PS44 · `gap_fill_state` — gaps the session accepted or rejected
- **Thesis:** A gap that the session fills completely was rejected by the day's traders. A gap that opens beyond yesterday's range and never trades back into it was accepted. Acceptance and rejection should lead to opposite follow-through, for moderate gaps as well as extreme ones.
- **Origin:** practitioner; new test at 1-5 days. The old `dx_unfilled_gap_drift` tested only the accepted side, over 10-42 sessions.
- **Type · horizon:** event · 3-5 d
- **Inputs:** `open`, `high`, `low`, `close`, `logp`, `r_on`; known at the close of d.
- **Construction:** gap up if O*(d) > H*(d−1); gap down if O*(d) < L*(d−1). Accepted (breakaway): gap up and L*(d) > H*(d−1), or gap down and H*(d) < L*(d−1) → ev = sign(gap)·min(|z_on(d)|, 3). Rejected (filled): gap up and logp(d) ≤ logp(d−1), or gap down and logp(d) ≥ logp(d−1) → ev = −0.5·sign(gap)·min(|z_on(d)|, 3). Otherwise 0. Score = carry(ev, H).
- **Variants:** H ∈ {2, 5}; gap defined by |z_on| > 1.5 instead of yesterday's range; accepted side only. Expected strongest: H = 5.
- **Predictions:** the accepted side is positive in the bottom half. The rejected side is uncertain; my prior is that the rejection continues for a day or two. Doubt it if both sides simply revert the day's net move.
- **Closest known factor / old idea:** `dx_unfilled_gap_drift`.
- **Priority:** C.

#### PS45 · `rule201_trigger_daily` — the short-sale circuit breaker, from the daily low
- **Thesis:** When a stock trades 10% below its prior close, Rule 201 bars short sales at or below the bid for the rest of that day and all of the next. Bird et al. compare stocks just past the threshold with near-misses and find about 35 basis points a day of extra return while restricted, with no give-back after. The trigger can be computed from the daily low.
- **Origin:** adapted from Bird, Ruchti, Barardehi & Karolyi (Office of Financial Research working paper 23-08, October 2023, checked). The old catalogue planned this on minute bars (S6) and did not build it from daily bars.
- **Type · horizon:** event · 1-2 d
- **Inputs:** `low`, `open`, `r_on`, `split`, `div`; known at the close of d. In reality the trigger is public the moment it happens, so on the 15:30 panel a breach before 15:30 is known at 15:30.
- **Construction:** m(d) = (1 + R_on(d))·low(d)/open(d) − 1, with R_on the raw field `r_on` (not its log): the day's low against the prior close. Set m to NaN on days with a split or a dividend, because the rule uses the unadjusted prior close. Triggered: m ≤ −0.10. Near-miss: −0.10 < m ≤ −0.07. ev(d) = +1 if triggered, −1 if near-miss, else 0 (the pair is matched on a large fall). Score = ev held for H sessions without decay.
- **Variants:** H ∈ {1, 2, 3}; near-miss band (−0.10, −0.08]; triggered names alone; an "after expiry" leg: bar d−2 triggered and bar d−1 not re-triggered, scored −1, to test for delayed shorting. Expected strongest: H = 1 on the 15:30 panel, where the position is held through the restricted day. On the close panel the restricted day has already passed, so that panel tests the "no give-back" claim.
- **Predictions:** positive at H = 1 on the 15:30 panel; about zero and not negative afterwards. Most events come from the bottom half and high-σ names. Doubt it if triggered stocks do worse than near-misses on the restricted day.
- **Closest known factor / old idea:** none built. A rule with a sharp threshold and a matched control.
- **Priority:** A.

#### PS46 · `halt_resume` — the first day back after missing sessions
- **Thesis:** A stock that returns after missing one or more full sessions reopens to a thin, one-sided market. The first day's move overshoots, and part of it reverts as normal trading returns.
- **Origin:** new. Related: Lee, Ready & Seguin (1994) on trading halts (from memory).
- **Type · horizon:** event · 3-5 d
- **Inputs:** `gap_cal_days`, the bar calendar, `ret`; known at the close of d.
- **Construction:** event bar d: the stock has no bar on at least one exchange session between its previous bar and d (count sessions on the panel calendar; `gap_cal_days` is the quick flag). σ* = σ measured over the 63 sessions before the missing stretch. ev(d) = −clip(x(d)/σ*, ±6)/3. Score = carry(ev, H).
- **Variants:** H ∈ {2, 5, 10}; follow instead of fade when |x(d)| > 20% (halts for major news). Expected strongest: H = 5.
- **Predictions:** positive and sparse: probably tens of events a year, mostly in the bottom half. Doubt it if there are fewer than about 100 events in all, or if the missing bars turn out to be data gaps and not halts (check a sample first).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### PS47 · `max_day_recency` — the day a stock tops the movers list
- **Thesis:** On the day a stock posts its largest gain in three months it enters screens and "top movers" lists. Demand for lottery-like stocks peaks right after that day, not evenly through the following month, so the overpricing and its correction should be dated from the event.
- **Origin:** adapted from Bali, Cakici & Whitelaw (2011, from memory); Kumar, Ruenzi & Ungeheuer, "Daily winners and losers" (from memory).
- **Type · horizon:** event · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** up event: r(d) is the maximum of r over d−W+1 … d and z(d) > 2 → ev = −z(d)/3. Down event: r(d) is the minimum over the same window and z(d) < −2 → ev = −κ·z(d)/3. Score = carry(ev, H).
- **Variants:** W ∈ {21, 63, 126}; H ∈ {3, 5, 10}; κ ∈ {0, 0.5, 1}; a cross-sectional form: the day's top 1% and bottom 1% of raw r among members. Expected strongest: W = 63, H = 5, κ = 0.5.
- **Predictions:** positive. Winners fall back more than losers rebound in the bottom half; the reverse in the top half. Doubt it if it is no different from the ordinary decay of −z.
- **Closest known factor / old idea:** `max5` (mean of the top 5 days in 21, monthly, 0.67). Event timing is new.
- **Priority:** B.

#### PS48 · `squeeze_signature` — a spike out of a depressed base
- **Thesis:** A sharp multi-day spike on exploding volume in a stock that had been falling for months is usually forced buying, such as short covering, and not a change in value. Forced buying ends abruptly and the price falls back.
- **Origin:** new price-only proxy (short interest is not on this card).
- **Type · horizon:** event · 5-10 d
- **Inputs:** `ret`, `logp`, `dv`, `sic2`; known at the close of d.
- **Construction:** base: R( industry-relative (logp(d−5) − logp(d−68)) ) ≤ −0.3 (bottom fifth over the prior quarter, skipping the spike). Spike: Z_5(d) > 2.5 and av_5(d) > 1. ev(d) = −Z_5(d)/2.5 when both hold, else 0. Score = carry(ev, H).
- **Variants:** H ∈ {5, 10}; base window 63 or 126; without the base condition (any blow-off), to show whether the base matters. Expected strongest: base 63, H = 10.
- **Predictions:** positive (spikes fade); the base condition raises the payoff per event; bottom half; clustered in 2020-2021. Doubt it if spikes from a depressed base continue (turnaround news).
- **Closest known factor / old idea:** `rev_5d`. A conjunction of base, spike and volume.
- **Priority:** B.

#### PS49 · `inferred_event_day` — earnings-like days recovered from volume
- **Thesis:** Most stocks have a day about every 63 sessions with abnormal volume and range: the earnings day. Stocks earn a premium into predictable high-volume dates as attention and buying build. The date can be forecast from the stock's own bars, with no calendar.
- **Origin:** adapted from Frazzini & Lamont (2007) on the announcement premium and volume (from memory); the inference from bars is new.
- **Type · horizon:** event · 5-10 d
- **Inputs:** `dv`, `ret`; history only.
- **Construction:** a(s) = av(s) + |z(s)|/2. Past event days: local maxima of a with a > 2, at least 40 sessions apart. Regular if the last 4 spacings are all in [55, 70]. Predicted next event p = last event + median spacing. conc = mean av on the last 4 event days. Score(t) = conc if t+1 ∈ [p−5, p−1] and the stock is regular, else 0. A new detected event resets p.
- **Variants:** windows [p−10, p−1] and [p−3, p−1]; adding p and p+1; a post-event leg −conc on [p+1, p+5] for stocks that rose into p. Expected strongest: [p−5, p−1].
- **Predictions:** positive before the event, more so for names whose volume is concentrated on those days. Doubt it if the premium is zero here while the earnings agent's calendar version shows it; then the inference is too noisy.
- **Closest known factor / old idea:** the earnings cluster's calendar ideas. This one needs bars only, and it gives every other block here a news-day flag.
- **Priority:** C as an alpha; useful as a device.

#### PS50 · `lockup_expiry_inferred` — six months after the first bar
- **Thesis:** Most IPO lock-ups end 180 calendar days after listing. Insiders and early investors can then sell, and prices fall around the date even though it is known in advance. The first bar in our data dates the listing.
- **Origin:** adapted from Field & Hanka (2001) on lock-up expiry (from memory); Bradley, Jordan & Ritter (2003) for the quiet-period variant (from memory).
- **Type · horizon:** event · 5-10 d
- **Inputs:** date of the stock's first bar (must be after 2004-06-30, so it is a real listing and not the start of the data); `ret`.
- **Construction:** E = first-bar date + 180 calendar days, moved to the next session. run = logp(E−10 sessions) − logp(first bar). Score(t) = −(1 + max(run, 0)) if t+1 is within [E−5, E+5] sessions, else 0.
- **Variants:** windows [E−5, E+1], [E−10, E+10]; without the run-up weight; quiet-period leg: +1 for t+1 in sessions 15-19 after the first bar (analysts start coverage 25 calendar days after an IPO). Expected strongest: [E−5, E+5] with run-up.
- **Predictions:** positive (the stock underperforms around expiry), stronger for stocks well above their first price. The first bar of a spin-off or a direct listing is not an IPO; expect noise from those, and from lock-ups of other lengths. Doubt it if the effect is zero for the largest listings, where it is best documented.
- **Closest known factor / old idea:** the filings agent may do this with true IPO dates; this is the bars-only version.
- **Priority:** C.

#### PS51 · `split_event` — around the ex-date of a split
- **Thesis:** A forward split brings a lower price, more small trades and attention around its ex-date. A reverse split usually comes from a weak company protecting its listing and is followed by further weakness.
- **Origin:** Grinblatt, Masulis & Titman (1984); Kim, Klein & Rosenfeld (2008) (both from memory).
- **Type · horizon:** event · 5-10 d
- **Inputs:** `split`; known at the close of the ex-date bar d (splits are announced earlier, but only the ex-date is in our data).
- **Construction:** ev(d) = +1 if split(d) > 1; −1 if split(d) < 1; else 0. Score = carry(ev, H).
- **Variants:** H ∈ {5, 10, 21}; for forward splits, +1 for 3 sessions then −1 to session 10 (attention fades). Expected strongest: H = 10.
- **Predictions:** positive, with few events (tens a year). Doubt it if the forward-split effect reverses within a week.
- **Closest known factor / old idea:** none in the price library.
- **Priority:** C.

#### PS52 · `universe_entry_overheat` — new entrants to the top 2,000
- **Thesis:** A stock that enters the top 2,000 by dollar volume this month got there through a burst of trading. Bursts of attention fade, and entrants that arrived on a volume surge with a price run are the ones priced highest against their own history.
- **Origin:** new; uses our own universe rule as an attention event.
- **Type · horizon:** event · 5-10 d
- **Inputs:** `member` and universe rank at each formation date f (the last session of a month, known then); `ret`, `dv`.
- **Construction:** entrant: a member for the coming month and not a member in any of the previous 3 months. Among entrants, heat = R(logp(f) − logp(f−21)) + R(ln(mean dv over 21 / mean dv over 252)). Score = −(1 + heat) for entrants during the first H sessions of the new month, 0 for everyone else.
- **Variants:** H ∈ {5, 10, 21}; all members: −R(improvement in universe rank over the month) for H sessions; stocks crossing rank 1,000 upward. Expected strongest: entrants, H = 10.
- **Predictions:** positive, concentrated in entrants with price run-ups and in 2020-2021. Doubt it if entrants keep outperforming (momentum).
- **Closest known factor / old idea:** `abn_volume`. An event defined by the universe rule itself.
- **Priority:** B.

#### PS53 · `five_dollar_floor` — fallen stocks near $5
- **Thesis:** Many institutions and margin rules treat $5 as a floor. As a fallen stock nears it, constrained holders sell ahead of a breach, and that selling is not about value. Names just above $5 after a decline should be more oversold than names that fell as much from higher prices.
- **Origin:** new; institutional low-price constraints (from memory).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** as-traded `close` of bar d (used as a level on one day only); `ret`.
- **Construction:** near(d) = 1 if 5 ≤ close(d) < 6.5 and Z_21(d) < −1. Score = near·min(|Z_21|, 4), re-evaluated daily (no carry); 0 otherwise. Compare with the same fall among stocks priced $8-15.
- **Variants:** bands [5, 6) and [5, 7.5); the opposite sign as a diagnostic (selling speeds up into the floor). Expected strongest: [5, 6.5).
- **Predictions:** uncertain; my prior is a weak rebound. Bottom half only, small sample. A stock that drops below $5 stays in the panel until the next formation date, so its losses are counted. Doubt it if the sign is negative.
- **Closest known factor / old idea:** `rev_21d`. Adds the price floor.
- **Priority:** C.

#### PS54 · `round_number_close` — closes just below and just above a round price
- **Thesis:** Bhattacharya et al. show that traders who take liquidity buy heavily when the price is just below a round number and sell just above it, and that returns over the next day differ by price point. A close at x.95 has been pushed up by buyers who see it as cheap; a close at x.05 has met sellers.
- **Origin:** adapted from Bhattacharya, Holden & Jacobsen (2012, checked; the direction of the next-day return is from memory).
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** as-traded `close` of bar d (one day only, so splits are not an issue).
- **Construction:** c = close − floor(close). below = 1 if c ≥ 0.90; above = 1 if 0 < c ≤ 0.10. w = 2 if the nearest integer is a multiple of 10, 1.5 if a multiple of 5, else 1. Score = w·(above − below), held one session.
- **Variants:** bands of 5, 10 or 20 cents; only close < $30; a crossing event with its own sign: the close moved above a multiple of $10 today with av > 0, scored +1 for 3 sessions (attention). Expected strongest: 10 cents, price under $30.
- **Predictions:** positive and small, stronger for low-priced names. The paper's effect lasts about a day, so this is mainly a test for the 15:30 panel; on the close panel it should be near zero. Doubt it if it is zero on both.
- **Closest known factor / old idea:** none.
- **Priority:** C.

## F. Liquidity state as a gate, and liquidity shocks

#### PS55 · `rev_gate_illiq_shock` — reversal when the stock's liquidity has just worsened
- **Thesis:** Liquidity providers charge more when a stock's own liquidity has just deteriorated: a wider estimated spread and lower volume than its norm. Residual moves in that state are larger for the same order flow and revert more.
- **Origin:** adapted from Nagel (2012) and Avramov, Chordia & Goyal (2006) (from memory). The spread estimator is Abdi & Ranaldo (2017, checked).
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `high`, `low`, `close`, `logp`, `dv`, `ret`; known at the close of d.
- **Construction:** η*(s) = (H*(s) + L*(s))/2. Daily spread term q(s) = max(4·(logp(s) − η*(s))·(logp(s) − η*(s+1)), 0); it needs the next day's range, so the latest usable term is s = d−1. S_5 = √(mean q over d−5 … d−1); S_63 = √(mean q over d−63 … d−1). I = R(ln(S_5/S_63)) + R(−av_5(d)), in [−1, 1]. Score = −Z_k·(1 + I).
- **Variants:** k ∈ {1, 3, 5}; spread part only; volume part only; the level R(S_63) in place of the shock. Expected strongest: k = 3, both parts.
- **Predictions:** positive, and the gate term −Z_k·I is positive alone, more so in the bottom half. Doubt it if the gate term is zero or negative.
- **Closest known factor / old idea:** `dx_ac_gated_rev`, `dx_onvar_gated_rev` (gates on autocorrelation and on the overnight share of variance). A liquidity-state gate is new.
- **Priority:** A.

#### PS56 · `rev_gate_ac_lag` — gate on the autocorrelation at the lag we trade
- **Thesis:** The best old gate used each stock's lag-1 autocorrelation (1.47). With the decision at 15:30 on yesterday's bar, the return we earn is two days after the signal bar. The gate should be the stock's autocorrelation at that lag, and it should be allowed both signs.
- **Origin:** new adaptation of the old K19 `dx_ac_gated_rev`.
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** ρ_h = correlation of x(s) with x(s+h) over pairs with s+h ≤ d in the last w sessions (at least 70% valid). On the close panel ρ = mean(ρ_2, ρ_3); on the 15:30 panel ρ = ρ_1. Score = z(d)·clip(ρ, −0.3, 0.3)/0.3: follow when ρ > 0, fade when ρ < 0.
- **Variants:** w ∈ {63, 126, 252}; the negative part only (the old form); Z_3 × mean(ρ_2 … ρ_4); ρ shrunk halfway to the industry median. Expected strongest: w = 126, both signs.
- **Predictions:** positive, and better than the lag-1 gate on the close panel. The continuation side contributes in the bottom half. Doubt it if the lag-1 gate still wins on the close panel.
- **Closest known factor / old idea:** `dx_ac_gated_rev`.
- **Priority:** A.

#### PS57 · `id_to_on_gate` — stocks whose day moves are undone overnight
- **Thesis:** We enter at the close, so the first leg we hold is the overnight one. Some stocks' intraday moves are regularly undone overnight (day traders and intraday pressure), others' are extended (news followed up after hours). Each stock's own intraday-to-overnight relation says which way today's move should be traded.
- **Origin:** new. Motivated by the overnight/intraday clientele split of Lou, Polk & Skouras (2019, from memory).
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `r_id`, `r_on`, `sic2`; known at the close of d.
- **Construction:** φ = OLS slope of x_on(s+1) on x_id(s) over pairs with s+1 ≤ d in the last w sessions, shrunk halfway to the cross-sectional median. Score = φ·x_id(d)/σ_id(d).
- **Variants:** w ∈ {126, 252}; adding the next intraday leg (slope of x(s+1) on x_id(s)); φ times cvx(d) instead of x_id(d). Expected strongest: w = 252.
- **Predictions:** positive on the 15:30 panel, where x_id(d) is today's move to 15:30. On the close panel the overnight leg has passed, so the test becomes whether φ also describes the second day; expect it to be weak there. Doubt it if stock-level φ does no better than the cross-sectional median.
- **Closest known factor / old idea:** `rev_id_5d`, `dx_onvar_gated_rev`.
- **Priority:** B.

#### PS58 · `rev_gate_variance_ratio` — reversal in names whose prices wander and return
- **Thesis:** A stock whose 5-day variance is well below five times its 1-day variance, or whose range-based volatility far exceeds its close-to-close volatility, has prices that wander and come back. Reversal bets belong in such names. These are steadier measures of the same property than a single autocorrelation.
- **Origin:** adapted from Lo & MacKinlay (1988) and Roll (1984) (from memory).
- **Type · horizon:** reversal · 3-5 d
- **Inputs:** `ret`, `high`, `low`, `r_id`, `sic2`; known at the close of d.
- **Construction:** over the w sessions ending d−1: VR = variance of overlapping 5-day sums of x divided by 5 × variance of x. PK = √(mean(hl²)/(4 ln 2)) divided by the standard deviation of r_id. G = R(−VR) + R(PK), in [−1, 1]. Score = −Z_k·(1 + G).
- **Variants:** w ∈ {63, 126, 252}; k ∈ {1, 3}; VR only; PK only; Roll's measure, minus the covariance of x(s) with x(s−1). Expected strongest: w = 126, both.
- **Predictions:** positive; the gate term is positive alone. Doubt it if the gate term is zero or fully explained by σ and size.
- **Closest known factor / old idea:** `dx_ac_gated_rev`.
- **Priority:** B.

#### PS59 · `spread_shock_drift` — slow pricing of a liquidity shock
- **Thesis:** A sudden deterioration in a stock's liquidity is bad news that the market prices slowly. Bali et al. show this monthly, and the old `amihud_chg` had the matching sign (−0.24 for buying illiquidity rises). At 5-10 days, with a spread estimate next to Amihud's measure, the under-reaction should be visible sooner.
- **Origin:** adapted from Bali, Peng, Shen & Tang (2014, from memory).
- **Type · horizon:** drift · 5-10 d
- **Inputs:** `high`, `low`, `close`, `logp`, `dv`, `ret`; known at the close of d.
- **Construction:** sh = ln(S_5/S_63) as in PS55. am = ln( mean(|x|/dv over d−4 … d) / median(|x|/dv over d−63 … d−5) ). L = R(sh ⟂ (Z_5, |Z_5|)) + R(am ⟂ (Z_5, |Z_5|)). Score = −L.
- **Variants:** spread only; Amihud only; a 10-day shock; a recovery leg: +1 when S_5 has fallen below 70% of its value 5 sessions earlier after a spike and Z_10 < 0 (liquidity returning after a sell-off). Expected strongest: both parts, 5-day.
- **Predictions:** positive (liquidity shocks are followed by lower returns for 5-10 days), stronger in the bottom half. Doubt it if the sign is reversed, which would mean the illiquidity premium arrives at once. This overlaps PX-R's remit on illiquidity shocks; it is the weekly, spread-estimator version.
- **Closest known factor / old idea:** `amihud_chg` (21 against 252 sessions).
- **Priority:** B.

## G. Signed variation at weekly horizon

#### PS60 · `rsj_daily` — good minus bad volatility from daily data
- **Thesis:** Bollerslev, Li & Zhao find that stocks whose recent variance came mostly from up-moves underperform afterwards, and those whose variance came from down-moves outperform, beyond the weekly reversal. They use 5-minute data. A proxy from the two legs of each day over 2-4 weeks tests whether the effect survives coarse sampling.
- **Origin:** adapted from Bollerslev, Li & Zhao (2020, checked; the weekly horizon is from memory).
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `r_on`, `r_id`, `sic2`; known at the close of d.
- **Construction:** take x_on and x_id of each day as two observations y. RSJ_k = (Σ y²·1[y > 0] − Σ y²·1[y < 0]) / Σ y² over the 2k observations of d−k+1 … d. Score = −RSJ_k.
- **Variants:** k ∈ {5, 10, 21}; daily x only; −(RSJ_k ⟂ Z_k). Expected strongest: k = 10, residual.
- **Predictions:** positive; survives the control for Z_k; stronger for small and illiquid names, as in the paper. Doubt it if the residual version is zero.
- **Closest known factor / old idea:** `rev_5d`; `dx_exp_idio_skew` (long horizon).
- **Priority:** B.

#### PS61 · `updown_range_asym` — upside against downside excursions within the day
- **Thesis:** The distance from the open to the high is the upside the session traded, and from the open to the low the downside. A week of large upside excursions that did not hold shows supply meeting every rally. It is a within-day version of good and bad volatility that daily bars do contain.
- **Origin:** new proxy for PS60 from open, high and low.
- **Type · horizon:** reversal · 5-10 d
- **Inputs:** `open`, `high`, `low`, `close`; known at the close of d.
- **Construction:** up = ln(high/open); dn = ln(open/low). RA_k = (Σ up² − Σ dn²)/(Σ up² + Σ dn²) over d−k+1 … d. Score = −(RA_k ⟂ (Z_k, mean CLV over the k days)).
- **Variants:** k ∈ {5, 10, 21}; not residualised. Expected strongest: k = 10 residual.
- **Predictions:** positive; rank correlation with PS60 between 0.4 and 0.7. Doubt it if the residual is zero.
- **Closest known factor / old idea:** `clv_5d`, PS60.
- **Priority:** B.

## H. Calendar and scheduled flows

All calendar inputs (weekday, trading day of the month, holidays, expiry Fridays, index-rebalance dates) come from the exchange calendar and published schedules and are known in advance. Returns used are from bars at or before d.

#### PS62 · `weekly_lag_cont` — the same weekday in the last few weeks
- **Thesis:** Institutions that trade on a weekly schedule do the same thing on the same weekday. Bogousslavsky shows daily return autocorrelations turn positive at multiples of five days while neighbouring lags are negative. The old weekday seasonality skipped the last 20 sessions and averaged over years; these recent lags are exactly what it left out.
- **Origin:** adapted from Bogousslavsky (2016, checked; the lag-5 pattern is from memory); Heston, Korajczyk & Sadka (2010, from memory).
- **Type · horizon:** calendar · 1-2 d
- **Inputs:** `ret`, `sic2`; the bars used are t−4, t−9, … and are complete on both panels.
- **Construction:** the return earned is that of session t+1. Score(t) = Σ_{m=1..M} x(t+1−5m)/σ(t+1−5m).
- **Variants:** M ∈ {1, 2, 4, 8}; by calendar: the last M sessions that fell on the same weekday as t+1 (differs in holiday weeks); net of neighbours: the lag-5m terms minus the mean of lags 5m−2, 5m−1, 5m+1, 5m+2, which strips plain reversal. Expected strongest: M = 4, by calendar.
- **Predictions:** positive at exact multiples of 5 and negative at the neighbours; stronger in the top half, where institutional schedules dominate. Doubt it if the lag-5 coefficient cannot be told from its neighbours'.
- **Closest known factor / old idea:** `dx_weekday_seasonality` (2-8 years, skipping the last 20 sessions, 1.40). The lags are complementary.
- **Priority:** A.

#### PS63 · `monthly_lag_cont` — the same trading day of the month, recent months
- **Thesis:** Monthly schedules (contributions, payroll-driven flows, monthly rebalancing) repeat on the same trading day of the month. The most recent few months should carry more than the multi-year average the old test used.
- **Origin:** adapted from Keloharju, Linnainmaa & Nyberg (2016, from memory); the old `dx_dom_seasonality`.
- **Type · horizon:** calendar · 1-2 d
- **Inputs:** `ret`, `sic2`; bars at least 15 sessions old.
- **Construction:** index the session t+1 by trading day of the month as the old test did: days 1-10 counted from the start, the last 10 counted from the end; mid-month days score 0. Score(t) = mean over the last M months of x on the session with the same index, divided by σ(t−1).
- **Variants:** M ∈ {1, 3, 6, 12}; averaging the index and its two neighbours. Expected strongest: M = 6 with neighbours.
- **Predictions:** positive, concentrated around the turn of the month. Doubt it if M = 1-3 is negative (then it is only the one-month reversal).
- **Closest known factor / old idea:** `dx_dom_seasonality` (M = 24-96, 0.80 best).
- **Priority:** B.

#### PS64 · `month_window_seasonality` — a stock's own turn-of-month exposure
- **Thesis:** Etula et al. tie the turn-of-month pattern to institutions' month-end cash needs: selling before the last settlement day, buying once cash returns. Stocks differ in how much those institutions hold them, and that exposure is stable. A stock's average relative return in each window, pooled over years, estimates the exposure with much less noise than per-day averages.
- **Origin:** adapted from Etula, Rinne, Suominen & Vaittinen (2020, checked).
- **Type · horizon:** calendar · 3-5 d
- **Inputs:** `ret`, `sic2`; bars at least 21 sessions old.
- **Construction:** T = last session of the month. Windows: W1 = [T−8, T−4], W2 = [T−3, T], W3 = [T+1, T+3], W4 = [T+4, T+8]. For stock i and window w, m_iw = t-statistic of x over all sessions in window w in the past Y years, skipping the last 21 sessions. Score(t) = m_iw for the window containing t+1; 0 mid-month.
- **Variants:** Y ∈ {3, 5, 8}; from 5 September 2017 (two-day settlement) move the W1/W2 boundary one session later; a single contrast: c_i = m_i,W3 − m_i,W1, scored −c_i in W1 and +c_i in W3. Expected strongest: Y = 5, contrast.
- **Predictions:** positive, stronger in the top half (fund-held, liquid names). Doubt it if the exposures do not persist between the first and second half of the sample.
- **Closest known factor / old idea:** `dx_dom_seasonality`. Pooled windows set by the settlement calendar.
- **Priority:** B.

#### PS65 · `tom_pressure_rev` — the stocks sold hardest before month end
- **Thesis:** The stocks sold hardest in the month-end liquidation window are the ones that bounce when cash returns after the turn. A reversal on exactly that window's return, held only over the turn, should pay more per day than an always-on reversal.
- **Origin:** adapted from Etula et al. (2020, checked). The old catalogue listed it (F7 `tom_cash_reversal`) but it was not built.
- **Type · horizon:** calendar · 3-5 d
- **Inputs:** `ret`, `sic2`; the window return is complete at the close of T−4.
- **Construction:** X = Σ x over [T−8, T−4] / (σ(T−9)·√5). Score(t) = −X for every t whose bar d ≥ T−4 and t ≤ T+2; 0 otherwise. On the close panel the first score day is T−3.
- **Variants:** pressure window [T−8, T−4] or [T−6, T−3]; hold to T+1 or T+3; multiply by 0.5 + U(ADV) (liquid names are sold first). Expected strongest: the base case.
- **Predictions:** positive, with a higher payoff per day than −Z_5 on mid-month days; top half and liquid names. Doubt it if the payoff per day is no higher than ordinary reversal.
- **Closest known factor / old idea:** `rev_5d`, restricted to a window with a known flow.
- **Priority:** B.

#### PS66 · `period_end_markup` — holding the quarter's winners into the last close
- **Thesis:** Funds lift the closing prices of stocks they already hold on the last day of the quarter (mutual funds) or month (hedge funds), and the lift is gone the next morning. The stocks marked up are the period's winners and, for hedge funds, less liquid names. The lift can be owned by holding those names into the final close, entering the day before.
- **Origin:** adapted from Carhart, Kaniel, Musto & Reed (2002, checked) and Ben-David, Franzoni, Landier & Moussawi (2013, checked).
- **Type · horizon:** calendar · 1-2 d
- **Inputs:** `ret`, `logp`, `dv`, `sic2`; bars to Q−2 for a score on Q−1.
- **Construction:** Q = last session of a calendar quarter. Mark-up leg: Score(t = Q−1) = R(industry-relative return from the quarter's first session to bar d) + 0.5·R(−ADV(d)); 0 on other days. Give-back leg: Score(t = Q) = −R(the same quarter-to-date return to bar d); 0 on other days.
- **Variants:** quarter ends only; all month ends; year end only; without the liquidity term; each leg alone. Expected strongest: mark-up leg at quarter ends.
- **Predictions:** mark-up leg positive, concentrated at year and quarter ends. Give-back leg positive: the give-back happens at the next open, and a position entered at the marked close holds through it; the weakness is that we proxy the marked stocks by the quarter's winners. Probably weaker after the mid-2000s scrutiny. Only 48 quarter ends in 2012-2023: read with care. Doubt it if the mark-up leg is zero or negative.
- **Closest known factor / old idea:** `dx_qend_window_dressing` and the planned O1 `hf_qend_mark` both need holdings. This is price-only.
- **Priority:** C.

#### PS67 · `qend_dressing_price_only` — window dressing and its unwind
- **Thesis:** Before quarter-end reports, managers add to the quarter's winners and drop its losers so that holdings look good. The trades carry no information and reverse in the first days of the new quarter.
- **Origin:** adapted from Lakonishok, Shleifer, Thaler & Vishny (1991) on window dressing (from memory).
- **Type · horizon:** calendar · 5-10 d
- **Inputs:** `logp`, `sic2`; bars to Q−6.
- **Construction:** W = R(industry-relative return over the quarter up to session Q−6). Dressing leg: Score(t) = +W for t+1 ∈ [Q−5, Q]. Unwind leg: Score(t) = −W for t+1 ∈ [Q+1, Q+5]. 0 otherwise.
- **Variants:** legs of 5 or 10 sessions; fourth quarter only; losers only (W < −0.17). Expected strongest: unwind leg, 5 sessions.
- **Predictions:** both legs positive, stronger in the fourth quarter and the top half. The January unwind overlaps PS74. Doubt it if the unwind leg is zero or negative.
- **Closest known factor / old idea:** `dx_qend_window_dressing` (0.69 with holdings).
- **Priority:** C.

#### PS68 · `flow_day_rev` — moves made on index-rebalance days
- **Thesis:** On scheduled index-rebalance days a large part of the volume is index funds trading at the close whatever the price. A stock-specific move on abnormal volume on such a day is flow by construction, so it should revert more reliably than the same move on an ordinary day.
- **Origin:** new. Index-flow price pressure: Harris & Gurel (1986); Chang, Hong & Liskovich (2015) (from memory).
- **Type · horizon:** calendar · 3-5 d
- **Inputs:** `ret`, `close`, `vwap`, `dv`; a hard-coded list of dates; known at the close of d.
- **Construction:** flow days F = third Friday of March, June, September and December (S&P quarterly rebalance); last session of February, May, August and November (MSCI reviews); the Russell reconstitution Friday in late June (dates from the published schedule, 2004-2023). If d ∈ F: ev(d) = clip(−z(d)·max(av(d), 0), ±6), else 0. Score = carry(ev, H).
- **Variants:** H ∈ {2, 5, 10}; each calendar alone; cvx(d)/σ_id in place of z(d) (the closing push). Expected strongest: H = 5 on the closing push.
- **Predictions:** positive, with a larger payoff per event than the same construction on the Fridays one week before and after (placebo). On the close panel the first day of reversal is missed. Doubt it if the placebo pays the same.
- **Closest known factor / old idea:** `rev_volume_5d`, `dx_auction_horizon_rev`. A dated, known non-information flow.
- **Priority:** B.

#### PS69 · `opex_pin` — pinning to strikes on expiry Friday
- **Thesis:** On option-expiration Fridays, hedging by option market makers pulls optionable stocks toward the nearest strike. A stock sitting slightly above a strike going into Friday tends to drift down to it, and one slightly below tends to drift up.
- **Origin:** adapted from Ni, Pearson & Poteshman (2005, checked).
- **Type · horizon:** calendar · 1-2 d
- **Inputs:** as-traded `close` of bar d (one day only, so splits are not an issue); the expiry calendar.
- **Construction:** strike spacing g = 2.5 if close < 25; 5 if 25 ≤ close < 200; 10 otherwise. K = nearest multiple of g. δ = (close(d) − K)/g, in [−0.5, 0.5]. Score(t) = −δ if |δ| ≤ 0.3 and t+1 is the monthly expiry session (third Friday, or the Thursday before when that Friday is a holiday); 0 otherwise.
- **Variants:** spacing of $1 below $50 and $5 above; every Friday from 2012 for top-half names (weekly options); an unpin leg for the following Monday: −x(Friday)/σ for stocks that closed within 0.1·g of a strike. Expected strongest: monthly, standard spacing, top half.
- **Predictions:** positive in the top half only (option-active names), stronger the smaller |δ|. On the close panel the level is a day stale (Wednesday's close for a Thursday decision); the 15:30 panel is the proper test. Doubt it if the payoff equals that on non-expiry Thursdays (placebo).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### PS70 · `opex_week_seasonality` — a stock's own expiry-week pattern
- **Thesis:** Stivers & Sun find option-active large caps earn more in expiration week than in other weeks, and give some back the week after. With bars only, the handle is the stock's own past expiry-week relative returns.
- **Origin:** adapted from Stivers & Sun (2013, checked).
- **Type · horizon:** calendar · 3-5 d
- **Inputs:** `ret`, `sic2`; bars at least 21 sessions old.
- **Construction:** expiry week = the five sessions ending on the third Friday. m_i = t-statistic of the difference between mean x in expiry-week sessions and in all other sessions over the past Y years, skipping the last 21 sessions. Score(t) = m_i if t+1 is in an expiry week; −0.5·m_i if t+1 is in the week after; 0 otherwise.
- **Variants:** Y ∈ {3, 5, 8}; a characteristic form with U(ADV) in place of m_i, to be read before size neutralisation because size removes most of it. Expected strongest: Y = 5.
- **Predictions:** positive, top half only. Doubt it if the stock-level exposure does not persist.
- **Closest known factor / old idea:** the `dx_weekday_seasonality` family, on a different calendar.
- **Priority:** C.

#### PS71 · `preholiday_tilt` — speculative stocks before a market holiday
- **Thesis:** The session before a market holiday has thin, cheerful, retail-heavy trading and short covering ahead of the break. Speculative stocks gain and give it back afterwards. Birru's Friday and Monday result (`dx_spec_weekday_tilt`, 0.80) should be at least as strong around the nine or so holidays a year.
- **Origin:** adapted from Ariel (1990) on the holiday effect and Birru (2018) (both from memory).
- **Type · horizon:** calendar · 1-2 d
- **Inputs:** `ret`, as-traded `close` of bar d, `sic2`.
- **Construction:** spec = R(σ) + R(−close(d)) + R(max of r over d−20 … d). Score(t) = +spec if t+1 is the last session before an exchange holiday; −spec if t+1 is the first session after one; 0 otherwise.
- **Variants:** each component alone; including early-close sessions; own history: the stock's mean x on pre-holiday sessions over the past 8 years. Expected strongest: the composite.
- **Predictions:** positive, bottom half. About 110 event days in the sample: low power. The evaluator's volatility neutralisation removes part of the tilt, so report it before and after. Doubt it if the sign differs between 2012-2019 and 2020-2023.
- **Closest known factor / old idea:** `dx_spec_weekday_tilt`.
- **Priority:** C.

#### PS72 · `thin_session_rev` — moves made when nobody was trading
- **Thesis:** In sessions where the whole market trades far below normal volume (around holidays, late December, late August) few are watching and books are thin. Stock-specific moves in such sessions are noise and revert more than usual once normal trading resumes.
- **Origin:** new.
- **Type · horizon:** calendar · 3-5 d
- **Inputs:** `ret`, `dv`, `sic2`; known at the close of d.
- **Construction:** mv(d) = (sum of dv over members on d) / (median of that sum over d−63 … d−1). If mv(d) < 0.75: ev(d) = −z(d)·clip((1 − mv(d))/0.25, 1, 3); else 0. Score = carry(ev, H).
- **Variants:** threshold 0.7 or 0.8; H ∈ {1, 3, 5}; scheduled early closes only. Expected strongest: 0.75, H = 3.
- **Predictions:** positive, with a larger payoff per unit of move than −z on ordinary days. Sparse: perhaps 10-15 sessions a year. Doubt it if the payoff is no higher than ordinary reversal.
- **Closest known factor / old idea:** `rev_1d`, on selected days.
- **Priority:** C.

#### PS73 · `weekend_inventory_rev` — moves made before a break
- **Thesis:** A liquidity provider who absorbs Friday's order flow carries the position over two days without trading and wants more compensation for it. Friday's residual moves should therefore revert more than other days'.
- **Origin:** new; inventory-risk reasoning.
- **Type · horizon:** calendar · 1-2 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** Score = −z(d) if bar d is the last session before a break of two or more calendar days; 0 otherwise.
- **Variants:** an always-on form with weight 1.5 before a break and 1 otherwise; weight 2 before breaks of three or more days; Z_3 in place of z. Expected strongest: the isolated form on the 15:30 panel.
- **Predictions:** positive on the 15:30 panel (Friday's move to 15:30 reverting by Monday's close). On the close panel the question is whether Friday's move is still reverting from Monday to Tuesday. Doubt it if −z on pre-break bars earns no more per day than on other bars.
- **Closest known factor / old idea:** `rev_1d`, `dx_spec_weekday_tilt`.
- **Priority:** C.

#### PS74 · `year_end_tax_trading` — losers sold in December, bought back in January
- **Thesis:** Taxable holders sell their losers before year end and put off selling winners until January. Losers are pressed in late November and December and rebound from the last sessions of the year; winners sag in the first days of January. The effect sits in smaller, retail-held names: the half of the universe the old test did not have.
- **Origin:** tax-loss selling: Roll (1983); Poterba & Weisbenner (2001) (from memory). The old `dx_tax_loss_owner_calendar` (0.23) used owner type.
- **Type · horizon:** calendar · 2-4 w
- **Inputs:** `logp`, `vwap`, `close`, `dv`; known at the close of d.
- **Construction:** G(d) = weighted mean over sessions s from the first session of the calendar year to d of [logp(d) − V*(s)], with weights dv(s)/exp(V*(s) − logp(d)) (a proxy for shares traded): the average unrealised return of this year's buyers. Loss = R(−G). Score(t) = −Loss when t+1 is between 1 December and the fifth-last session of the year; +Loss when t+1 is between the fourth-last session of the year and the fifth session of January, with G frozen at the year's last session; 0 otherwise.
- **Variants:** selling window from 15 November; rebound window to the tenth session of January; G replaced by the distance below the 52-week high. Expected strongest: the base case.
- **Predictions:** both legs positive; bottom half far stronger than top half; stronger after down years. Twelve year ends: low power. Doubt it if the rebound leg loses in most years.
- **Closest known factor / old idea:** `dx_tax_loss_owner_calendar`; `dx_vshape_overhang` for the cost-basis idea. Price-only, tax-year cost basis.
- **Priority:** B for the new bottom half.

#### PS75 · `mtd_rebalance_rev` — month-to-date winners into month end
- **Thesis:** Strategies and model portfolios that rebalance monthly to fixed weights sell the month's winners and buy its losers in the last sessions of the month. That flow presses against the month-to-date move.
- **Origin:** new for single stocks; the rebalancing literature is at index level.
- **Type · horizon:** calendar · 3-5 d
- **Inputs:** `ret`, `sic2`; known at the close of d.
- **Construction:** MTD(d) = Σ x from the month's first session to d, divided by σ·√n (n = sessions so far). Score(t) = −MTD(d) if t+1 is one of the last 3 sessions of the month; 0 otherwise.
- **Variants:** last 2, 3 or 5 sessions; a second leg: +MTD (the full month) for the first 2 sessions of the next month, to test whether the flow is undone. Expected strongest: last 3 sessions.
- **Predictions:** positive, and larger per day than −Z of the same length on mid-month days. The second leg fights the one-month reversal and is expected to be weak. Doubt it if the first leg is no stronger than mid-month reversal.
- **Closest known factor / old idea:** `rev_21d`.
- **Priority:** C.

#### PS76 · `ex_div_window` — into and out of a predicted ex-dividend date
- **Thesis:** Dividend-seeking buyers bid stocks up in the days before the ex-date, and the pressure reverses afterwards. Ex-dates repeat on a near-fixed quarterly schedule, so the next one can be predicted from the stock's own dividend history.
- **Origin:** adapted from Hartzmark & Solomon (2013, from memory).
- **Type · horizon:** calendar · 5-10 d
- **Inputs:** `div` on past ex-date bars; as-traded `close` on those bars. Only past ex-dates and the bar of an ex-date that has happened are used.
- **Construction:** regular payer: at least 3 of the last 4 gaps between ex-dates within 58-68 sessions. p = last ex-date + median gap. y = last dividend / close on its ex-date bar. Score(t) = +U(y) if t+1 ∈ [p−7, p−1]; −U(y) for H = 5 sessions after a bar with div > 0; 0 otherwise.
- **Variants:** pre-window of 3, 7 or 15 sessions; post-window H ∈ {3, 5, 10}; a flag in place of the yield rank. Expected strongest: [p−7, p−1].
- **Predictions:** both legs positive, stronger for high yields. The predicted date can be off by a few sessions; the filings agent with declared dates should do better, and the two should be compared. Doubt it if the pre-leg is zero or negative.
- **Closest known factor / old idea:** the old filing-based dividend ideas. This is the bars-only version.
- **Priority:** C.

## I. Basket flow

#### PS77 · `etf_volume_basket_rev` — the basket part of a move on heavy ETF volume
- **Thesis:** When a sector ETF trades far above its normal volume, part of that day's move in its constituents is basket flow passed through by arbitrage, not stock news. Stocks that took more of the basket move should give it back. On ordinary days the old library found the factor part of a move continues (`dx_factor_daily_continuation`, 2.04), so the sign should depend on ETF volume.
- **Origin:** adapted from Ben-David, Franzoni & Moussawi (2018, from memory); the old K4 `footprint_rev` used intraday R².
- **Type · horizon:** reversal · 1-2 d
- **Inputs:** `ret` and `dv` of the stock and of the sector SPDRs (XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY, plus XLRE and XLC once listed), SPY and IWM, from the same bars; known at the close of d.
- **Construction:** at each formation date assign the stock the ETF with the highest 126-session correlation of r. b = 126-session beta of r on that ETF, ending d−1. avE(d) = ln(ETF dv(d) / median ETF dv over d−63 … d−1). B(d) = b·r_ETF(d)/σ(d). Score = −Σ_{j=0..k−1} 2^(−j)·B(d−j)·max(avE(d−j), 0). After industry neutralisation, what is left is the spread in b and in ETF assignment within an industry.
- **Variants:** k ∈ {1, 3}; IWM for the bottom half; the mirror on quiet ETF days, +B·max(−avE, 0) (continuation). Expected strongest: k = 3.
- **Predictions:** positive on heavy ETF-volume days and the mirror positive on quiet days. Doubt it if the basket part continues whatever the ETF volume.
- **Closest known factor / old idea:** `dx_factor_daily_continuation`, `footprint_rev`. Daily bars only, with the sign set by ETF volume.
- **Priority:** B.

---

## Conditioners

These are not expected to predict returns alone. They change how well other signals work and are meant as inputs to the later model. Each is a daily value per stock unless marked market-wide. Market-wide ones cannot be tested in a cross-sectional evaluator that rescales each day; they need a time-series test or the model.

#### PSC1 · `xs_dispersion_state` — market-wide stress (market-wide)
- **Thesis:** Reversal pay is the price of liquidity and rises when providers are short of capital, which shows in high cross-sectional dispersion and market volatility.
- **Origin:** Nagel (2012, from memory).
- **Inputs:** `ret` of all members; known at the close of d.
- **Construction:** disp(d) = cross-sectional standard deviation of x over members; state = ln(mean disp over d−4 … d / median disp over d−252 … d−5). Also mv = 21-session standard deviation of `mkt`.
- **Variants:** 5 or 21-session numerator; dispersion within the stock's industry (this one is cross-sectional).
- **Strengthens / weakens:** strengthens every reversal block (A, B, F); weakens continuation blocks (PS28, PS38).
- **Priority:** A.

#### PSC2 · `mkt_decline_state` — after market falls (market-wide)
- **Thesis:** Liquidity dries up after market declines, and reversals pay more.
- **Origin:** Hameed, Kang & Viswanathan (2010, from memory).
- **Inputs:** `mkt`.
- **Construction:** sum of `mkt` over d−4 … d, divided by its 252-session standard deviation; negative part only.
- **Variants:** 5 or 21 sessions.
- **Strengthens / weakens:** strengthens loser-side reversals (PS7, PS27) and gated reversals (PS55).
- **Priority:** B.

#### PSC3 · `vol_and_turnover_level` — the stock's volatility and turnover
- **Thesis:** High volatility gives strong, fast reversals on the latest days; low turnover gives slower, longer ones.
- **Origin:** Dai, Medhat, Novy-Marx & Rizova (2023, checked).
- **Inputs:** `ret`, `dv`, market cap.
- **Construction:** R(σ) and R(ADV/market cap), kept as two inputs.
- **Variants:** 21 or 63-session windows.
- **Strengthens / weakens:** sets the best lookback of every reversal block; PS14 uses it explicitly.
- **Priority:** A.

#### PSC4 · `relative_tick` — tick size against price
- **Thesis:** For low-priced stocks one cent is a large share of the price: the bid-ask bounce is bigger, so reversals on closing prices look better than they trade, while a wide tick also pays market makers to post depth.
- **Origin:** new as a conditioner; tick-size literature (from memory).
- **Inputs:** as-traded `close` of bar d.
- **Construction:** 0.01/close(d), ranked.
- **Variants:** an indicator for close < $10.
- **Strengthens / weakens:** flags reversal blocks on closing prices (PS1, PS5, PS33) as partly bounce; VWAP-based blocks (PS2, PS34) are less affected.
- **Priority:** B.

#### PSC5 · `overnight_news_intensity` — how much of the recent variance came overnight
- **Thesis:** A stock whose recent variance arrived overnight is in a news phase; its moves are information and reversal bets work less.
- **Origin:** old `dx_overnight_var_share` and K5; here the short window against the stock's own norm.
- **Inputs:** `r_on`, `r_id`.
- **Construction:** share_k = Σ r_on² / (Σ r_on² + Σ r_id²) over k sessions; value = share_5 − share_126.
- **Variants:** k ∈ {5, 10}; level share_63.
- **Strengthens / weakens:** weakens reversal blocks; strengthens drift blocks (PS42, PS43, PS26).
- **Priority:** B.

#### PSC6 · `volume_concentration` — eventful against steady trading
- **Thesis:** A stock whose monthly volume came in one or two days had an event; one with even volume did not. Signals mean different things in the two states.
- **Origin:** new.
- **Inputs:** `dv`.
- **Construction:** Herfindahl index of daily dv shares over d−20 … d.
- **Variants:** share of the top 2 days; 63-session window.
- **Strengthens / weakens:** high concentration weakens plain reversal and strengthens event blocks (PS25, PS42, PS47).
- **Priority:** B.

#### PSC7 · `days_since_extreme` — time since the last attention day
- **Thesis:** Attention decays over days to weeks after an extreme day; behaviour shortly after an event differs from quiet-state behaviour.
- **Origin:** new.
- **Inputs:** `ret`, `dv`.
- **Construction:** sessions since the last day with |z| > 3 and av > 0.7, capped at 63; also the sign and size of that day.
- **Variants:** threshold 2.5 or 4.
- **Strengthens / weakens:** short values weaken reversal blocks and switch on PS26, PS42, PS47; long values mark the quiet state in which PS24 and PS38 apply.
- **Priority:** B.

#### PSC8 · `signal_bar_weekday` — weekday and break length after the signal bar (market-wide)
- **Thesis:** A move made before a weekend or holiday faces a longer wait and different liquidity than one made mid-week.
- **Origin:** new.
- **Inputs:** exchange calendar.
- **Construction:** weekday of bar d; calendar days from d to the next session; flags for month end, quarter end and expiry week.
- **Variants:** none.
- **Strengthens / weakens:** modulates all 1-2 day blocks; PS73 is its isolated test.
- **Priority:** B.

#### PSC9 · `earnings_season_proxy` — calendar weeks dense with reports (market-wide) and the stock's inferred event distance
- **Thesis:** During reporting weeks more moves are news, so reversal works less; liquidity providers also demand more just before a stock's own announcement.
- **Origin:** So & Wang (2014, from memory) for the pre-announcement rise in reversal pay.
- **Inputs:** calendar; PS49's predicted event day p.
- **Construction:** (a) share of members with an inferred event day (PS49) in d−2 … d+2; (b) per stock, sessions from t to p, signed, capped at ±20.
- **Variants:** real dates from the earnings cluster replace the inference when sources are crossed.
- **Strengthens / weakens:** (a) weakens reversal blocks; (b) just before p strengthens reversal of pre-event pressure, just after p strengthens drift blocks.
- **Priority:** B.

#### PSC10 · `volume_buildup_in_range` — rising volume in a tight range
- **Thesis:** Volume building while the range stays narrow precedes a large move; the direction is unknown, but the state says a breakout is likely to be real.
- **Origin:** practitioner; new.
- **Inputs:** `dv`, `high`, `low`.
- **Construction:** av_5(d) × max(1 − mean(hl over 5)/median(hl over 63), 0).
- **Variants:** 3 or 10 sessions.
- **Strengthens / weakens:** strengthens PS28 and PS38; warns reversal blocks off the next extreme move.
- **Priority:** C.

#### PSC11 · `spread_estimate_level` — estimated effective spread
- **Thesis:** Wide-spread names offer more reversal and cost more; the level is also the main cost input.
- **Origin:** Abdi & Ranaldo (2017, checked); Corwin & Schultz (2012, from memory).
- **Inputs:** `high`, `low`, `close`, `logp`.
- **Construction:** S_63 from PS55, ranked.
- **Variants:** S_21; the Corwin-Schultz high-low estimator.
- **Strengthens / weakens:** strengthens gross reversal in every block; raises expected cost.
- **Priority:** B.

#### PSC12 · `open_noise_ratio` — noisy opens
- **Thesis:** In some stocks the open is far noisier than the close (retail orders at the open); signals built on the open or the overnight leg mean less there.
- **Origin:** Amihud & Mendelson (1987, from memory).
- **Inputs:** `open`, `logp`, `ret`.
- **Construction:** variance of open-to-open returns (differences of O*) divided by variance of close-to-close returns over 126 sessions.
- **Variants:** 63 or 252 sessions.
- **Strengthens / weakens:** weakens the [open-t] blocks (PS3, PS40, PS43) where the ratio is high; strengthens fading the overnight leg in PS2.
- **Priority:** C.

#### PSC13 · `comovement_spike` — trading as a basket
- **Thesis:** A stock whose correlation with the market has jumped is being traded as part of a basket; its own news is being ignored and its residual is small and noisy.
- **Origin:** new.
- **Inputs:** `ret`, `mkt`.
- **Construction:** R² of r on mkt over 10 sessions minus R² over 126 sessions.
- **Variants:** against the sector ETF; 21 sessions.
- **Strengthens / weakens:** strengthens PS77; weakens residual reversal blocks.
- **Priority:** C.

#### PSC14 · `universe_position` — half, rank and tenure
- **Thesis:** The two halves behave differently, and so do recent entrants.
- **Origin:** the data card.
- **Inputs:** universe rank, `member` history.
- **Construction:** rank/2000; months since entry; a flag for ranks within 100 of 1,000 or 2,000.
- **Variants:** none.
- **Strengthens / weakens:** bottom half strengthens attention, drift and tax blocks; top half strengthens flow, option and order-splitting blocks.
- **Priority:** A.

#### PSC15 · `vwap_source_flag` — tick VWAP or bar fallback
- **Thesis:** Close-vs-VWAP signals are cleaner where VWAP covers regular hours only.
- **Origin:** the data card.
- **Inputs:** which source filled `vwap` for the bar.
- **Construction:** 1 if tick-summary VWAP, 0 if daily-bar fallback.
- **Variants:** none.
- **Strengthens / weakens:** all VWAP blocks (PS2, PS12, PS33-PS35, PS40) should be stronger where the flag is 1.
- **Priority:** A (hygiene).

#### PSC16 · `market_volume_state` — thin and heavy sessions (market-wide)
- **Thesis:** Moves in thin sessions are noise; moves on market-wide heavy-volume days are flow or macro news.
- **Origin:** new.
- **Inputs:** `dv` of all members.
- **Construction:** mv(d) from PS72.
- **Variants:** 21 or 63-session norm.
- **Strengthens / weakens:** low values strengthen reversal (PS72); very high values strengthen PS68 and PS77.
- **Priority:** B.

#### PSC17 · `trade_size_level` — who trades the stock
- **Thesis:** A stock traded in small lots is retail-heavy; attention effects and overnight sentiment matter more there.
- **Origin:** new as a conditioner.
- **Inputs:** `dv`, `trades`.
- **Construction:** R(median ats over 63 sessions), within year, since trade sizes drift down over time.
- **Variants:** relative to price (shares per trade).
- **Strengthens / weakens:** low values strengthen PS4, PS25, PS32, PS47, PS54; high values strengthen PS8, PS31's follow side, PS34.
- **Priority:** B.

## Cross-source ideas

Ideas that need data beyond this card. Listed briefly for the cross-source agent.

- **The last half hour and the closing auction.** Return and volume from 15:30 to the close, and the auction's share of volume, would sharpen PS34, PS66 and PS68: the closing push is what reverts. Needs intraday bars or the tick summary.
- **After-hours activity.** The tick summary separates regular-hours volume; the daily bar's volume and VWAP include extended hours. Their difference flags after-close news, which would tell a news gap from a noise gap in PS3, PS42 and PS43 without news data.
- **Reversal against the real earnings calendar.** Liquidity providers demand more before announcements (So & Wang 2014): reversal of pre-announcement moves should pay more. Replace PS49's inferred dates with the earnings cluster's.
- **Reversal against news and filings.** PS6 and PS42 with a true news flag (the old `dx_jev_mat_reversal`), and with 8-K dates.
- **Rule 201 with short-sale data.** PS45 with FINRA daily short volume and short-exempt volume to confirm the trigger and measure how much shorting was blocked.
- **Squeezes with short interest.** PS48 with days-to-cover and fails-to-deliver.
- **Pinning with option open interest.** PS69 needs open interest by strike to know where and whether a stock will pin; without it only the strike grid is used.
- **Flow days with index membership and holdings.** PS68 with S&P and Russell membership changes and ETF weights; PS66 and PS67 with 13F holdings (as the old `dx_qend_window_dressing`).
- **Retail order flow.** PS25, PS31 and PS32 with the tick-summary retail buy and sell volumes in place of trade-size proxies.
- **Tax-loss selling with owner type.** PS74 with institutional ownership: the effect should sit in names held by taxable individuals.
- **Dividends with declared dates.** PS76 with declaration and ex-dates from filings.
- **Lock-ups with true IPO dates and terms.** PS50 with S-1 and 424B data.
- **Leveraged-ETF rebalancing.** On days of large sector moves, leveraged ETFs must trade in the move's direction near the close; needs intraday bars and fund sizes.

## For another price agent

- **PX-A (relative value):** yesterday's return of a stock's industry-by-size cohort continuing while the stock-specific part reverts; a stock's overnight gap against beta times the market's gap (catch-up); residual reversal against a tight peer set; share-class pairs around closing pressure.
- **PX-M (momentum):** momentum in universe rank by dollar volume; drift after crossing rank 1,000; overnight-only momentum at 1-12 months; short-term acceleration as a momentum-quality measure.
- **PX-R (risk):** the level of the estimated spread as a premium; sell-side against buy-side illiquidity at monthly horizon (PS29 at long windows); volatility of volume; the open-noise ratio (PSC12) as a priced characteristic.

## Open questions and data we lack

1. **How the harness treats [open-t].** PS3, PS40 and PS43 use the open of day t on the close panel. The card allows "anything genuinely known by 15:30"; the implementer should confirm the panel exposes `r_on` of t at score time, and that these alphas are not also lagged a day.
2. **Rule 201 reference price.** PS45 compares the low with the prior close through `r_on`, and drops ex-dividend and split days. The official trigger uses the listing market's prior closing price; `close_clean` may differ from it on repaired days. A check against the exchanges' published trigger lists (if obtainable) would validate the proxy.
3. **Missing bars.** PS46 assumes a missing session is a halt. It could be a data gap. A count of missing sessions by year and half would settle whether the idea is testable.
4. **VWAP for the new 1,000 names.** Until tick data is in, their `vwap` includes after-hours trades. Blocks PS2, PS12, PS33-PS35 and PS40 should be run again when the download finishes.
5. **Trade counts over time.** `trades` grew and trade sizes fell through the sample (odd lots reported to the tape from December 2013; commission-free and fractional trading from 2019). The shocks here are relative to each stock's last 63 sessions and to the day's cross-sectional median, which should absorb it, but a look at the raw series for breaks would be prudent.
6. **Does `volume` include extended hours and auctions?** The answer changes the meaning of av on days with after-hours news.
7. **Data that would help most:** the time of the day's high and low; opening- and closing-auction volume and price; regular-hours volume next to total volume; an optionable flag with strike lists; a halt and circuit-breaker log; index membership with effective dates.
8. **Market-wide conditioners.** PSC1, PSC2, PSC8, PSC9(a) and PSC16 vary over time, not across stocks. The cross-sectional evaluator cannot score them; they need a time-series test of each alpha's daily return on the state, or the later model.

## Second-pass log

The first pass produced 152 candidate theses, plus 8 ideas conceived as conditioners from the start. The sceptical review kept 77 as blocks above and 17 conditioners (the 8, and 9 theses moved there). The other 66 candidates were merged, handed on or removed:

- **Merged as variants of a kept block (35):** short acceleration, and "a reversal already in progress" (PS1); overnight-minus-intraday return over a week, and runs of same-direction gaps (PS4); consecutive new lows (PS8); VWAP anchored at the last event (PS12); short-window channel breakout (PS13, PS28); pullback on low volume (PS15); low-trade-count days (PS18); the day's Amihud ratio against its norm (PS19); the Pástor-Stambaugh coefficient (PS20); up-volume minus down-volume, and bulk volume classification (PS21); the one-day Gervais indicator, low-volume drift, and the industry volume share (PS24); volume retention after a shock (PS26); blow-off tops, and intraday flush wicks (PS27); block-trade days, and a rising trade-size trend (PS31); a fall in trade size without a price move (PS32); closing dollar pressure (PS34); give-back from the day's best price (PS36); open-drive days (PS41); non-linear gap response, and news-gap continuation (PS42, PS43); breakaway gaps (PS44); weekly MAX (PS47); crossing a round number (PS54); volume dry-up as a gate (PS55); the range-to-close volatility ratio, and Roll's measure (PS58); liquidity recovery after a shock (PS59); a liquidity tilt at the turn of the month (PS64, PS65).
- **Moved to conditioners (9):** reversal by market direction; tick size; volume concentration; volume build-up; the overnight news phase; weekday of the signal bar; earnings-season weeks; the open-noise ratio; co-movement spikes.
- **Passed to another price agent (6):** cohort continuation, gap catch-up and tight-peer residuals (PX-A); dollar-volume rank momentum (PX-M); the spread level as a premium and monthly sell-side illiquidity (PX-R).
- **Moved to cross-source (6):** last half-hour pressure; after-hours activity; Russell membership; intraday periodicity at half-hour lags; leveraged-ETF rebalancing; ETF premium to net asset value.
- **Removed (19):**
  - *known factors adding nothing (3):* plain overnight-return persistence (no net close-to-close effect, already tested as `rev_on_5d` and `mom_on_12m`); residual reversal restated as "overshoot against beta"; the 5-day return times abnormal volume (an exact repeat of `rev_volume_5d` and `strev_turnover`).
  - *duplicates (4):* the gap between close-to-close and VWAP-to-VWAP returns (identical to the change in close-vs-VWAP); return scaled by the day's range (close location again); reversal on mid-range prices; a jump in dollar-volume rank (kept only as the cross-sectional median inside `av`).
  - *data cannot support (5):* zero-return and stale-price days (too rare in the top 2,000); the `close` against `close_clean` repair flag (not visible in the panel); a persistent opening overshoot (it reverses the same day, before 15:30); first-day-of-month inflows (no cross-sectional handle without holdings); names about to leave the universe (cannot be held after exit).
  - *too weak a story to register (7):* realised skewness from five daily returns (replaced by PS60); a gate learned from each stock's own response to close location (three estimated layers); price clustering as a spread proxy; price impact per trade; volume around dividend capture; Friday's closing strength into Monday; weekday patterns in volume.
