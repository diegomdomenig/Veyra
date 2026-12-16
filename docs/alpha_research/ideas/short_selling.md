# Alpha ideas: short selling (SH)

*Ideation agent SH, prefix `SH`. Written 2026-12-16, before any data was seen, as if at the end of 2023. Inputs: the shared instructions, the short-selling data card and brief, the price card (for the fields this cluster may borrow), and the code for exact fields and for what the old short-selling alphas did (`src/veyra/finra/*.py`, `src/veyra/sec/ftd.py`, `src/veyra/research/alphas/dx/fl_short.py`, `docs/daily_ideas/market_relations.md` theme S). No returns were analysed, no data file was opened and no results were read other than the old results in the brief.*

**First pass:** 153 theses. **Second pass:** 111 survive (93 alphas and 18 conditioners); 42 were removed or merged, listed with reasons in the last section.

**Paper references.** *Checked* means I found the paper's record or abstract by web search on 2026-12-16 (I did not read full texts). *Old catalogue* means the paper is cited as verified in `docs/daily_ideas/market_relations.md` and I did not re-check it. *From memory* means neither.

**How to read the catalogue.**
- Three of the four sources are short. Every block built on short interest carries the tag **[short history: 2018-2023]**, and every block built on ATS volume carries **[short history: 2022-2023]**. Their results can't be split into 2012-2019 and 2020-2023.
- The evaluator removes industry (2-digit SIC), beta, volatility and size from every score by regression. So a score that is only "this stock's shorting against its industry's" is the same as the plain score after neutralisation; blocks are written to add something beyond that.
- The old library's sign for short flow was "more shorting, lower returns", and it worked (`dx_svr_slow` 1.37, `dx_svr_ex_retail` 1.40, `dx_short_into_weakness` 1.19). That is the default sign here. Blocks that rely on the opposite mechanism (off-exchange short volume as retail buying) say so.
- In **Predictions**, "positive" means the score *as built* should be followed by higher returns; the words in brackets say what that means for the underlying variable.
- In **Closest known factor / old idea**, numbers in brackets are the old best gross Sharpe ratios from the brief (top 1,000, 2012-2019).

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Drift | 7 | 14 | 18 | 3 | 42 |
| Reversal | 4 | 6 | 3 | 0 | 13 |
| Event | 7 | 8 | 5 | 0 | 20 |
| Relative value | 0 | 3 | 1 | 0 | 4 |
| Risk premium | 0 | 0 | 12 | 2 | 14 |
| **All alphas** | **18** | **31** | **39** | **5** | **93** |
| Conditioners | | | | | 18 |
| **All surviving theses** | | | | | **111** |

- **By priority (alphas):** 16 A, 45 B, 32 C. **Conditioners:** 3 A, 11 B, 4 C.
- **By history (alphas):** 67 run on the whole window (2012-2023); 20 need short interest (2018-2023 only), of which SH40 and SH58 have a full-window variant; 6 need ATS volume (2022-2023 only). SH23, SH72-SH74, SH77, SH78 and SH87 run on the whole window and also have a short-interest variant.
- A block spanning two horizons is counted under its main one.

## Shared definitions

Every block uses these. They are meant to be enough for an implementer.

**Timing.**
- `t` is the score day: the score is computed at 15:30 on *t* and traded into the close of *t*. `d = t−1` is the last completed session. Every daily window ends at `d` unless a block says otherwise.
- FINRA's short-volume file for trade date `d` is `known` on *t*, and bar `d` is complete, so daily short volume and daily bars share the same last date. An implementation that lays FINRA values on the trade-date row must shift them one row (the old `lag_known`).
- **ON-t:** the open of day *t*, and so the overnight return `r_on[t]`, may be used where a block flags it.
- Short interest, fails-to-deliver, ATS and threshold rows are used only when `known ≤ t`.
- `L(s)`, the settlement lag in sessions: 3 for trade dates before 2017-09-05, 2 from then on. The trade date behind settlement date *s* is *s* − L sessions.

**Daily short-volume series.** Per security and trade date, after summing rows that map to the same `security_id` and date:
- `SV` = `short_volume`, `SX` = `short_exempt_volume`, `TV` = `total_volume` (all off-exchange).
- `V` = consolidated `volume` from the bars, `dv` = dollar volume, `n` = `transactions`, `P` = `close_clean`, `sh` = point-in-time shares outstanding (market cap / close, lagged one session).
- A day is **valid** when the bar exists and is not `ret_suspect`, `TV ≥ 5,000` shares and `SV ≤ TV`. On other days every ratio below is NaN. Nothing is forward-filled.
- `svr = SV / TV`. `q = logit(clip(svr, 0.02, 0.98))`.
- `q* = q −` the median of `q` over universe members that day. This removes the drift in the market-wide level (0.43 to 0.51) and the day's market-wide swing.
- `offx = min(TV / V, 1)`: the off-exchange share of the day's volume.
- `sto = SV / sh` (short turnover), `lto = (TV − SV) / sh` (off-exchange turnover whose seller was long), `to = V / sh`.
- `xs = SX / SV` (2012 on; NaN when `SV = 0`). I take FINRA's `short_volume` to include the exempt volume; the implementer should confirm `SX ≤ SV` on all rows and otherwise use `SX / (SV + SX)`.
- `tsz = ln(dv / n)`: log average trade size in dollars (consolidated). Small means retail-sized and odd-lot trading.

**Operators.**
- `M_w(x)`: mean of *x* over sessions d−w+1 … d, needing at least 2w/3 valid values.
- `Q_w`: the volume-weighted short ratio over the same sessions, `logit(clip(ΣSV / ΣTV, 0.02, 0.98))`, minus its cross-sectional median that day.
- `E_h(x)`: exponentially weighted mean with half-life *h* sessions, started after *h* valid values.
- `Z_w(x)`: own-history surprise, `(x_d − mean) / max(sd, s0)`, with mean and sd taken over d−w … d−1 (at least w/2 values), `s0` the 20th percentile of that sd across members on day *d*, and the result clipped to ±5.
- `a = Z_63(q*)`: the **abnormal short ratio**. It is the building block of most fast ideas.
- `asto_d = (SV_d − median of SV over d−63 … d−1) / sh_d`: **abnormal short turnover**, in fractions of the shares outstanding.
- `xr(x)`: cross-sectional rank among members on the day, mapped to [−0.5, +0.5]. `xz(x)`: cross-sectional z-score after winsorising at the 1st and 99th percentiles, clipped to ±3. `x ⟂ {y, …}`: the residual of a cross-sectional OLS of *x* on the listed variables and a constant, among members that day, all inputs winsorised at the 1st and 99th percentiles.
- Unless a block says otherwise the final score is `xr(raw)`, NaN means no position, and a high score means expected to outperform.

**Returns.**
- `r` = `ret` (NaN where `ret_suspect`), `lr = ln(1 + r)`.
- `rr` = `lr` minus the equal-weighted mean `lr` of the other members of the stock's `sic2` (at least 5 others; otherwise the universe mean): the industry-relative return.
- `RR_w` = the sum of `rr` over d−w+1 … d. `σ` = standard deviation of `lr` over 63 sessions (at least 40).
- **Half L** = universe ranks 1-1,000; **half S** = ranks 1,001-2,000.

**Structural controls** `K` = {`M_21(offx)`, `M_21(tsz)`, `ln P`, `ln M_63(dv)`, `ln σ`}. They describe where and how a stock trades, which sets most of the level of its short ratio. "The structural residual of *x*" means `x ⟂ K`.

**Short interest** (2018-2023 only). For report *j* of a security, after summing `short_interest` and `prev_short_interest` over its symbols:
- `s_j` = settlement date, `k_j` = `known`.
- `sir_j = SI_j / sh(s_j)`, capped at 1.
- `dsi_j = (SI_j − SIprev_j) / sh(s_j)`. If `split_flag = S`, or a `split_factor ≠ 1` falls between `s_{j−1}` and `s_j`, use `SI_j / sh(s_j) − SI_{j−1} / sh(s_{j−1})` instead.
- `dtc_j = SI_j /` the mean of `V` over the 21 sessions ending at `s_j`.
- The **period** of report *j* is the trade dates after `s_{j−1} − 2` up to and including `s_j − 2` (sessions).
- On the daily panel a report's values run from `k_j` to the day before `k_{j+1}`, for at most 25 sessions, then NaN. `age` = sessions since `k_j`.
- `u_j` = the **short-interest surprise**: `dsi_j` divided by the standard deviation of the stock's `dsi` over its previous 12 reports (at least 6; floored at the 20th percentile of that figure across stocks), clipped to ±5.
- Rows with `revision_flag = R` hold revised values. Keep them by default; each short-interest block should be re-run once with those reports dropped.

**Fails to deliver.**
- `F(s)` = the sum of `quantity` over the security's rows for settlement date *s*; 0 where no row exists and *s* is covered by a published file; NaN on the settlement dates of the two missing half-month files (mask by the file's period, about 1-14 October 2019 and 15-31 August 2023).
- `fs(s) = F(s) / sh(s)`: fails as a fraction of the shares outstanding.
- At session *t* the **visible** settlement dates are those of all files with `known ≤ t`. A **W-window** is the *W* most recent visible settlement dates, needing at least 0.7·W that are not NaN. W = 10 is about the latest file.
- `fm_W` = mean of `fs`; `fx_W` = its maximum; `fd_W(c)` = the share of dates with `fs ≥ c`; `frun_W` = the longest run of consecutive settlement dates with `F ≥ 10,000` and `fs ≥ 0.5%` (the Reg SHO threshold condition); `fend` = `fs` on the newest visible date.
- If the newest visible settlement date is more than 60 sessions before *t* (a late file), every fails statistic is NaN.
- Rows with `publication_basis` `lag_rule` or `last_modified` only; `quarterly` rows may warm up long windows; `backfill` rows are never used.

**Gauges used by several blocks.**
- `PSI`: pseudo short interest from daily flow, defined in SH2. Available for the whole window.
- `SHT`: how heavily shorted a stock is. `SHT-flow = xr(PSI)` (whole window). `SHT-pos = xr(sir)` (2018 on). A block names the one it uses; "SHT" alone means SHT-pos where it exists and SHT-flow before.
- `CI`: the short-constraint index, defined in SH77.
- `dsv`, `fac`: directional and facilitation parts of the short ratio, defined in SH26.

## A. Daily short flow: level, trend and frequency (2012-2023)

#### SH1 · `svr_level_structural` — the persistent level of short flow, net of where the stock trades
- **Thesis:** Shorting that stays high for months comes from patient, informed sellers, and prices adjust to it slowly. The level only means something after removing what the stock's venue mix and clientele put into it.
- **Origin:** Wang, Yan & Zheng (2020), JFE (checked: shorting flow still predicts lower returns in 2010-2015, lasting about a year; long-term flow is more informative than short-term); Boehmer, Jones & Zhang (2008), JF (old catalogue).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `TV` (known the next session); `V`, `dv`, `n`, `P` from the bars.
- **Construction:** `raw = −(Q_63 ⟂ K)`.
- **Variants:** (a) windows 21, 63, 126, 252; (b) `M_w(q*)` (mean of daily ratios) in place of the volume-weighted `Q_w`; (c) `SV / V` in place of `SV / TV`, dropping `offx` from K; (d) control for `offx` only, which is closest to the old construction. I expect 126 sessions, volume-weighted, with the full K to be strongest: the slow part is the informed part, and K removes more of the retail and venue level than one control does.
- **Predictions:** positive (persistently heavy short flow is followed by low returns); still visible six months after formation; stronger in half S and among volatile names. Doubt it if the sign depends on whether `offx` is controlled (then the level is venue mix), or if it holds only in 2012-2015.
- **Closest known factor / old idea:** `dx_svr_slow` (1.37), low volatility and quality (shorts target junk). New here: no tick data (the off-exchange share comes from FINRA's own `TV` against the bars), a logit scale with the market level removed, volume weighting, the 252-session window, and the top 2,000.
- **Priority:** A. The old result was strong and stable across windows; this is its rebuild on the new universe with only this card's data.

#### SH2 · `pseudo_short_interest` — a stock of positions built from daily flow
- **Thesis:** We have no short interest before 2018. A stock's normal short turnover is market making and nets out within the day; the excess over its own baseline is what can build into positions. A decayed sum of that excess stands in for short interest across the whole window.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `SV`, `sh`, `V`.
- **Construction:**
  1. Baseline `b_d` = median of `sto` over d−252 … d−64 (at least 120 values).
  2. Excess `e_d = sto_d − b_d`, winsorised across members each day at the 1st and 99th percentiles.
  3. `PSI_d = Σ_{k=0..251} 0.5^(k/63) · e_{d−k}`.
  4. `raw = −(PSI ⟂ {M_63(to), K})`.
- **Variants:** half-life 21, 63, 126; excess measured on the ratio, `e_d = (svr_d − median svr over d−252 … d−64) · TV_d / sh_d`, which ignores days when all volume rises together; an undecayed 126-session sum. Expected strongest: half-life 63 on the ratio form.
- **Predictions:** positive (a large built-up stock is followed by low returns); slow decay; stronger in half S. A check on the inputs, not on returns: in 2018-2023 the six-month change in `sir` should correlate positively with PSI across stocks. Doubt the thesis if that correlation is near zero, because then PSI is not measuring positions.
- **Closest known factor / old idea:** `dx_svr_slow` (1.37). This is in shares against the stock's own baseline, not a ratio to volume, and it gives every other block a positions proxy for 2012-2017.
- **Priority:** B. Useful mostly as the pre-2018 input to the squeeze and crowding blocks.

#### SH3 · `svr_band_decomposition` — which frequency of short flow carries the information
- **Thesis:** After the daily file became public in 2009, the fast part of short flow should have been competed away and the slow part should remain. Splitting the abnormal ratio into non-overlapping frequency bands tests that directly and gives a later model four nearly uncorrelated inputs.
- **Origin:** adapted from Wang, Yan & Zheng (2020) (checked: abnormal short-term flow does not predict returns).
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`.
- **Construction:** with `E_h` applied to `q*`: `fast = E_2 − E_10`, `mid = E_10 − E_42`, `slow = E_42 − E_168`, `base = E_168 ⟂ K`. Each band is its own score: `raw = −band`.
- **Variants:** the four bands; a fifth score that is the sum of `mid`, `slow` and `base` in units of their own cross-sectional standard deviations; bands built on `dsv` (SH26) in place of `q*`.
- **Predictions:** positive for `slow` and `base`; weakly positive for `mid`; near zero for `fast`, and possibly negative in half S and in stocks with a high off-exchange share (there a jump in the short ratio is wholesalers filling retail buys). Doubt the reading if `fast` is the strongest band.
- **Closest known factor / old idea:** `dx_svr_slow` (1.37) and `dx_svr_ex_retail` (1.40) tested overlapping means of 5-126 sessions. The bands don't overlap, so they say where the information sits.
- **Priority:** A. Cheap, and it organises every other flow idea by horizon.

#### SH4 · `svr_trend` — a stock that is acquiring short sellers
- **Thesis:** The level of the short ratio is partly structural. A rise against the stock's own norm means new sellers have arrived, and that is news the level can't show.
- **Origin:** new; the surprise idea follows Hanauer, Lesnevski & Smajlbegovic (2023) for short interest (checked).
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`.
- **Construction:** for a short window *s* and a long window *l*: `tr = (M_s(q*) − m_l) / (sd_l / √s)`, where `m_l` and `sd_l` are the mean and standard deviation of daily `q*` over the *l* sessions before the short window. `raw = −tr`, clipped to ±5 before ranking.
- **Variants:** (s, l) = (5, 63), (21, 126), (63, 252); the same on `ln(sto)`. Expected strongest: (21, 126).
- **Predictions:** positive (rising shorting, lower returns) over 2-6 weeks for (21, 126). Doubt it if (5, 63) has the opposite sign from the others; that would say short bursts are facilitation and only the slow drift is shorting.
- **Closest known factor / old idea:** `dx_short_into_weakness` (1.19) used the abnormal ratio only on down days. This is the unconditional change at a monthly scale; SH14 and SH15 condition it on price.
- **Priority:** B.

#### SH5 · `svr_yoy_shift` — becoming, or ceasing to be, a short target
- **Thesis:** A stock whose place in the cross-section of shorting has moved a long way in a year has changed character for short sellers. That shift is slow, low in turnover and not the same as a high level: a stock can be heavily shorted for structural reasons for years.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `SV`, `TV`, bars.
- **Construction:** `R_d = xr(Q_63 ⟂ K)` today and `R_{d−252}` the same a year earlier (the stock must have been a member then). `raw = −(R_d − R_{d−252})`.
- **Variants:** 126-session measures a year apart; a two-year change; "confirmed" shifts only, where `R_d` and `R_{d−63}` are both above (or both below) `R_{d−252}`.
- **Predictions:** positive (a stock that has moved up the shorting ranks underperforms) over 3-12 months; stronger in half L, where the structural part is stable. Doubt it if the shift is fully explained by the change in `M_63(offx)` over the same year.
- **Closest known factor / old idea:** `dx_svr_slow` (level). This is the year-over-year change in the level.
- **Priority:** B.

#### SH6 · `stealth_short_steady` — steady shorting against bursts
- **Thesis:** A seller who expects to be right over months spreads the trade over many days to hide it. A hedge, an arbitrage or an index event shows up as a burst. The same total abnormal shorting should say more when it is spread evenly.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`.
- **Construction:** over the last 21 sessions, with `a_k` the daily abnormal short ratio:
  1. `H = Σ (|a_k| / Σ|a_k|)²`, and `H̃ = (H − 1/21) / (1 − 1/21)` (0 = even, 1 = one day).
  2. `steady = M_21(a) · (1 − H̃)`; `burst = M_21(a) · H̃`.
  3. `raw = −steady`.
- **Variants:** windows 10, 21, 42; a run-length form (the longest run of days with `a > 0` in the last 21, minus the longest run with `a < 0`); `−burst` as its own score.
- **Predictions:** positive for `steady` and larger than for plain `M_21(a)`; `burst` near zero. Doubt it if the burst part is the stronger one.
- **Closest known factor / old idea:** `dx_svr_ex_retail` and `dx_short_into_weakness` sum the abnormal ratio. This weights by how the sum was spread over days.
- **Priority:** B.

#### SH7 · `short_absence` — the good news in missing short sellers
- **Thesis:** When short sellers stay away from a stock that is easy to short, they see nothing wrong with it. That positive information is public and still slow to be priced.
- **Origin:** adapted from Boehmer, Huszár & Jordan (2010), JFE (checked: heavily traded stocks with low short interest earn positive abnormal returns, often larger than the negative returns of heavily shorted stocks). Here on daily flow, for the whole window.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `TV`, bars, fails.
- **Construction:** `base = Q_63 ⟂ K`. A stock qualifies when `xr(base) ≤ −0.3` (the least-shorted 20%), `fm_63 = 0` (no visible fails) and its universe dollar-volume rank is 1,500 or better. `raw = −xr(base)` for qualifying stocks and 0 for the rest.
- **Variants:** least-shorted 10%, 20%, 30%; without the easy-to-short screen; a 126-session base.
- **Predictions:** positive; this long-only side should earn at least half of what SH1 earns in total; stronger in half L. Doubt it if SH1's return comes entirely from the heavily shorted side.
- **Closest known factor / old idea:** the long leg of `dx_svr_slow`, isolated and screened for stocks where shorting is unconstrained.
- **Priority:** B.

#### SH8 · `svr_unexplained_by_traits` — shorting that price-based traits don't explain
- **Thesis:** Short sellers favour volatile, lottery-like, high-turnover stocks and recent winners. That part of shorting restates known anomalies. The part those traits don't explain reflects information that is not in the price history.
- **Origin:** adapted from the abnormal-short-interest construction of Karpoff & Lou (2010), JF (from memory), applied to daily flow.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `TV`, bars, market cap.
- **Construction:** `y = Q_63 ⟂ K`. `X` = {`ln σ`; the mean of the 5 largest `r` in 21 sessions divided by σ; `RR_252` excluding the last 21 sessions; `RR_21`; `ln M_63(to)`; log market cap; 252-session beta}. `raw = −(y ⟂ X)`.
- **Variants:** windows 21, 63, 126; squared terms added to X; the fitted part alone, as a diagnostic.
- **Predictions:** positive, and at most a third smaller than SH1. Doubt it if nothing is left; then SH1 is the low-risk and lottery anomalies seen through shorting.
- **Closest known factor / old idea:** SH1, idiosyncratic volatility, `max5`.
- **Priority:** B.

## B. Daily short flow and price: fast ideas (2012-2023)

#### SH9 · `svr_surprise_fast` — yesterday's abnormal short ratio
- **Thesis:** A jump in a stock's short ratio against its own norm is informed selling, followed by lower returns over the next days. The competing reading is that it is wholesalers selling short to fill retail buys, followed by higher returns. This is the plain version every other fast block should beat.
- **Origin:** Diether, Lee & Werner (2009), RFS (old catalogue); the competing reading is SqueezeMetrics, "Short Is Long" (2018) (old catalogue).
- **Type · horizon:** drift · days
- **Inputs:** `SV`, `TV`.
- **Construction:** `raw = −M_w(a)`, w ∈ {1, 3, 5}.
- **Variants:** the three windows; a rank-change form, `xr(q*)_d` minus the mean of `xr(q*)` over the previous 21 sessions.
- **Predictions:** positive and small; weaker than SH12-SH15, which add price. In half S and in high-`offx` names it may be zero or negative. If it is negative overall, facilitation dominates and SH26-SH28 are the right forms.
- **Closest known factor / old idea:** `dx_short_into_weakness` (1.19) used down days only; `dx_svr_ex_retail` (1.40) needed tick data.
- **Priority:** B. A baseline more than a candidate.

#### SH10 · `abn_short_turnover` — abnormal shorting in shares, not as a ratio
- **Thesis:** A ratio hides size. A day when shorts sell 1% of the company matters more than a high ratio on a thin day. Abnormal short volume in share terms measures the new supply short sellers brought.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `V`, `sh`.
- **Construction:** `x_w = Σ_w asto / M_63(to)` (abnormal short volume over *w* sessions, in multiples of a normal day's turnover). `v_w = Σ_w (V − median V over the prior 63) / sh / M_63(to)` (abnormal total volume, same units). `raw = −(x_w ⟂ {v_w})`.
- **Variants:** w ∈ {5, 10, 21}; without the volume control. Expected strongest: w = 10 with the control.
- **Predictions:** positive (abnormal short supply, lower returns). Doubt it if nothing is left after the volume control. Without the control it may be negative, because volume spikes themselves tend to be followed by higher returns.
- **Closest known factor / old idea:** volume-shock signals in the price cluster. The short part of the shock is what is new.
- **Priority:** B.

#### SH11 · `short_absorbed_quiet` — heavy shorting that did not move the price
- **Thesis:** When abnormal shorting meets no price fall, buyers absorbed it. If those buyers are uninformed, the shorts' information is still ahead of the price. Informed sellers also trade patiently to avoid moving it.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** `A = M_10(a)`; `move = RR_10 / (σ·√10)`; `quiet = max(0, 1 − |move|)`. `raw = −max(A, 0) · quiet`.
- **Variants:** windows 5, 10, 21; `x_w` of SH10 in place of `A`; the half with `move ≥ 0` only.
- **Predictions:** positive, and larger per unit of `A` than for the same `A` when the price has already fallen. Doubt it if quiet heavy shorting is followed by rises; then it is retail buying.
- **Closest known factor / old idea:** `dx_short_into_weakness` took shorting on down days. This takes shorting with no price response.
- **Priority:** B.

#### SH12 · `supplied_rally_reversal` — a rise that short sellers leaned against
- **Thesis:** When a stock rises on an abnormally high short ratio, buyers demanded liquidity and short sellers supplied it. Liquidity suppliers are paid by a reversal, and contrarian shorts are right on average. When a stock rises and short sellers stay away, nobody was willing to lean against the move, and it is more likely news.
- **Origin:** adapted from Diether, Lee & Werner (2009) and Comerton-Forde, Jones & Putniņš (2016), JFE (both old catalogue). The daily-file construction is new.
- **Type · horizon:** reversal · days
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** for w ∈ {1, 3, 5}: `up = max(RR_w / (σ·√w), 0)`, `A = M_w(a)`. `raw = −up · A`, and 0 where `RR_w ≤ 0`. Final score `xz(raw)`.
- **Variants:** the three windows; a flag form (top fifth of `RR_w` and top third of `A` scores −1, top fifth of `RR_w` and bottom third of `A` scores +1); a 15:30 form in which `up` uses the return from the close of *d* to 15:30 on *t* with `A` from *d*.
- **Predictions:** positive (shorted winners give the rise back, unshorted winners keep it); strongest at 1-3 sessions; stronger in half S. Doubt it if winners with high shorting keep rising, which would be squeezes.
- **Closest known factor / old idea:** short-term reversal (`rev_1d`, `rev_5d`). `dx_short_into_weakness` scored down days only; this is the up-day half, and it tells reversal which winners to sell.
- **Priority:** A. It rests on the same mechanism as an old result that worked, applied to the half that wasn't tested.

#### SH13 · `long_seller_selloff_rebound` — a fall that short sellers did not join
- **Thesis:** A fall on an abnormally low short ratio is holders selling what they own: liquidations, redemptions, retail panic. That is price pressure, and it reverses. A fall on a high short ratio is informed selling and continues (the old result).
- **Origin:** new; the continuation half is the old `dx_short_into_weakness`.
- **Type · horizon:** reversal · days
- **Inputs:** `SV`, `TV`, `V`, returns.
- **Construction:** `dn = max(−RR_w / (σ·√w), 0)`, `A = M_w(a)`. `raw = dn · max(−A, 0)`, and 0 elsewhere. Final score `xz(raw)`.
- **Variants:** w ∈ {1, 3, 5}; the two-sided form `−dn · A`; only days with `V` above 1.5 times its 63-session median (a liquidation needs volume).
- **Predictions:** positive (losers with little shorting rebound); stronger in half S and on high-volume days. Doubt it if they keep falling.
- **Closest known factor / old idea:** short-term reversal; `dx_short_into_weakness` (1.19). This is the low-shorting half of the down days, which the old idea scored as zero.
- **Priority:** A.

#### SH14 · `rally_shorted_divergence` — a month-long rise with shorting rising into it
- **Thesis:** Over a month, a stock that climbs while its shorting climbs is being sold by contrarians who think it has overshot. A stock that climbs while shorting falls has lost its sceptics, and the rise stands.
- **Origin:** adapted from Diether, Lee & Werner (2009) (old catalogue) at a monthly scale.
- **Type · horizon:** reversal · weeks
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** `up = max(RR_21 / (σ·√21), 0)`; `T` = the trend `tr` of SH4 with (s, l) = (21, 126). `raw = −up · T`; 0 where `RR_21 ≤ 0`.
- **Variants:** (10, 63), (21, 126), (63, 252) with the return window equal to *s*; `M_s(a)` in place of `T`; only stocks within 10% of their 126-session high.
- **Predictions:** positive over 2-8 weeks. Doubt it if shorted rallies in half S kept rising in 2020-2021 (squeezes); SH74 and SH75 cover that case.
- **Closest known factor / old idea:** short-term reversal and momentum. It adds the short sellers' vote on whether a month's rise is overdone.
- **Priority:** A.

#### SH15 · `selloff_abandoned` — a month-long fall after which shorting dries up
- **Thesis:** When a stock has fallen and short sellers stop adding, they judge the price about right. What selling is left comes from holders, and it runs out.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** `dn = max(−RR_21 / (σ·√21), 0)`; `T` as in SH14. `raw = dn · (−T)`; 0 where `RR_21 ≥ 0`.
- **Variants:** as SH14.
- **Predictions:** positive (losers with falling shorting recover; losers with rising shorting keep falling). Note that short volume shows only new short sales, never covering, so "dries up" means no new shorts, not that old ones have closed. Doubt it if the two halves don't differ.
- **Closest known factor / old idea:** `dx_short_into_weakness` at a slower scale, plus the rebound side.
- **Priority:** B.

#### SH16 · `short_response_slope` — does this stock's shorting chase falls or lean against rises?
- **Thesis:** In some stocks shorting rises on down days (sellers with bad news, taking liquidity). In others it rises on up days (contrarians and market makers, supplying liquidity). The first kind of stock has informed bears in it and should keep underperforming.
- **Origin:** new; built on the old result that shorting into weakness predicts lower returns.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** per stock, over 126 sessions (at least 80 valid), OLS of `q*_s` on `rr_s / σ` and `|rr_s| / σ`. `β₁` is the coefficient on the signed return. `raw = β₁ /` its standard error.
- **Variants:** windows 63, 126, 252; the mean of `a` on down days minus the mean on up days (negated); the slope on the last 21 sessions minus the slope on the 126 before (a change in who shorts).
- **Predictions:** positive (stocks where shorting rises on down days, a negative `β₁`, underperform). Doubt it if the slope is only a function of volatility or size. It is also a conditioner: reversal buys of losers should work less well in low-`β₁` stocks.
- **Closest known factor / old idea:** `dx_short_into_weakness` (1.19) as a slow stock characteristic.
- **Priority:** B.

#### SH17 · `jump_day_short_response` — a price jump that shorts did, or did not, sell
- **Thesis:** After a jump, short sellers pile in when they think it is overdone. If they stay away, the news is real or too risky to fight, and the drift continues.
- **Origin:** adapted from Engelberg, Reed & Ringgenberg (2012), JFE (old catalogue: shorts' edge is in reading public news), without news data.
- **Type · horizon:** event · weeks
- **Inputs:** `SV`, `TV`, `V`, returns.
- **Construction:** an event is a session *s* with `rr_s ≥ max(3σ, 5%)` and `V_s ≥ 2 ×` its 63-session median. `A_ev` = the mean of `a` over *s* and *s*+1. From the session after *s*+1 is known, `raw = −A_ev · max(1 − age/h, 0)` with h = 10; 0 for stocks without an event.
- **Variants:** h ∈ {5, 10, 21}; three sessions in `A_ev`; the two halves separately (`A_ev > 0` and `A_ev < 0`).
- **Predictions:** positive: unshorted jumps drift up, shorted jumps give some back; stronger in half S. Doubt it if shorted jumps keep rising.
- **Closest known factor / old idea:** `dx_short_news_day` (0.36) needed news flags and summed all news days. This is anchored on the price jump itself and keeps the sign of the move.
- **Priority:** B.

#### SH18 · `crash_day_short_response` — extreme shorting on an extreme fall
- **Thesis:** Ordinary shorting into a fall continues (the old result). At the extreme it may overshoot: aggressive shorts push through thin bids, the Rule 201 restriction then stops them pressing, and the price recovers over a few days.
- **Origin:** adapted from Shkilko, Van Ness & Van Ness (2012), "Short selling and intraday price pressures" (from memory).
- **Type · horizon:** reversal · days
- **Inputs:** `SV`, `TV`, `V`, returns.
- **Construction:** an event is a session *s* ∈ {d, d−1} with `rr_s ≤ −max(3σ, 5%)` and `V_s ≥ 2 ×` its 63-session median. `raw = max(a_s − 1.5, 0)` for 3 sessions after the event; 0 elsewhere.
- **Variants:** the linear continuation form `−a_s` for comparison; excluding days that fell 10% or more (Rule 201 days, see SH82); holding 1, 3, 5 sessions.
- **Predictions:** positive for 1-3 sessions, turning negative by two weeks. Doubt it if the most-shorted crashes keep falling in the first three sessions; then the old continuation result holds at every size.
- **Closest known factor / old idea:** `dx_short_into_weakness` (linear, continuation). This tests whether the relation bends at the extreme.
- **Priority:** C. It goes against an old result that worked.

#### SH19 · `volume_shock_seller_mix` — in a volume spike, who was selling?
- **Thesis:** On a day of very high volume, off-exchange selling splits into short sales and sales by holders. If the extra selling was short, wholesalers and contrarians were filling a wave of buying, which is attention that fades. If the extra selling was by holders, it was liquidation, which rebounds.
- **Origin:** new; the volume premium is Gervais, Kaniel & Mingelgrin (2001), JF (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `SV`, `TV`, `V`, `sh`.
- **Construction:** an event is a session *s* with `V_s ≥ 3 ×` its 63-session median. `ΔS = (SV_s − median SV) / sh`, `ΔL = ((TV − SV)_s − median (TV − SV)) / sh`, medians over the prior 63 sessions. `mix = (ΔS − ΔL) / (|ΔS| + |ΔL|)`. `raw = −mix · max(1 − age/10, 0)`; 0 without an event.
- **Variants:** threshold 2, 3, 5 times; up-days and down-days separately; hold 5, 10, 21.
- **Predictions:** positive over 2-4 weeks (short-dominated spikes fade, holder-dominated spikes recover). Doubt it if the mix adds nothing to the day's return sign.
- **Closest known factor / old idea:** high-volume return premium in the price cluster. The split of the sellers is new.
- **Priority:** B.

#### SH20 · `short_then_gap` — yesterday's shorting confirmed overnight
- **Thesis:** Some shorts position ahead of overnight news. If abnormal shorting yesterday is followed by a gap down this morning, the news confirmed them, and under-reaction to overnight news means the drift continues.
- **Origin:** new.
- **Type · horizon:** drift · days
- **Inputs:** `SV`, `TV` for *d*; `r_on[t]` (ON-t).
- **Construction:** `g = r_on[t] /` the 63-session standard deviation of `r_on`. `raw = −max(a_d, 0) · max(−g, 0)`; 0 elsewhere. Hold 1-3 sessions.
- **Variants:** hold 1, 3; the squeezed leg `+max(a_d, 0) · max(g, 0)` as its own score (sign uncertain); `M_3(a)` in place of `a_d`.
- **Predictions:** positive for the confirmed leg. Doubt it if gap-downs after heavy shorting reverse intraday like other gap-downs.
- **Closest known factor / old idea:** overnight-gap signals in the price cluster. The prior day's short flow is the addition.
- **Priority:** C.

#### SH21 · `short_pressure_exhaustion` — after a wave of shorting ends
- **Thesis:** If shorting moves prices by pressure and not by information, the price should recover once a wave of abnormal shorting stops. If short sellers are informed there is no rebound. The sign of this test separates the two.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** `wave` = the mean of `a` over d−14 … d−5; `now = M_5(a)`. Condition: `wave > 1`, `now < 0` and the sum of `rr` over d−14 … d is negative. `raw = (wave − now)` where the condition holds, 0 elsewhere, held 10 sessions.
- **Variants:** wave thresholds 0.75, 1, 1.5; without the price condition; half S only.
- **Predictions:** positive, with low conviction. A negative result supports SH1 (information, not pressure) and is worth knowing.
- **Closest known factor / old idea:** the opposite bet to `dx_short_into_weakness`.
- **Priority:** C.

#### SH22 · `short_at_52w_high` — shorting at the 52-week high
- **Thesis:** Investors anchor on the 52-week high, so stocks near it under-react to good news and drift up. Short sellers who sell there are betting against that drift, and contrarian shorts are right on average. Shorting should split the near-high group: those being shorted stall, the others keep drifting.
- **Origin:** adapted from George & Hwang (2004), JF (from memory) and Diether, Lee & Werner (2009).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `SV`, `TV`, `logp`.
- **Construction:** `near = 1` when `logp_d ≥` its 252-session maximum − 0.05. `raw = −near · M_21(a)`; 0 elsewhere. Final score `xz(raw)`.
- **Variants:** bands of 0.03, 0.05, 0.10; the trend `T` of SH14 in place of `M_21(a)`; the mirror at 52-week lows as its own score (`−far · M_21(a)`).
- **Predictions:** positive. Doubt it if near-high stocks with heavy shorting drift up as much as the rest.
- **Closest known factor / old idea:** the 52-week-high effect and momentum. Shorting is the conditioner that says when it fails.
- **Priority:** B.

#### SH23 · `short_cost_basis_gain` — are the recent short sellers winning or losing?
- **Thesis:** Short sellers close winning positions too early, so stocks in which shorts sit on gains under-react to the bad news and keep falling. Shorts sitting on losses were on average uninformed. Neither needs lending data if a cost basis can be built from when the abnormal shorting happened.
- **Origin:** adapted from von Beschwitz & Massa (2015/2020), "Biased Shorts" (checked: stocks with high short-sale capital gains have negative later returns) and Gargano, Sotes-Paladino & Verwijmeren (working paper 2022; checked: gain-making short interest predicts negative returns, loss-making does not). Both used lending data; the flow-weighted basis is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `vwap`, `logp`.
- **Construction:**
  1. Opening proxy `o_s = max(SV_s − median of SV over the prior 63 sessions, 0)`.
  2. Weight `w_s = o_s · 0.5^((d−s)/42)` for *s* in the last 126 sessions.
  3. `lv_s = logp_s + ln(vwap_s / close_s)`: the total-return index at that day's VWAP.
  4. `G = Σ w_s · (lv_s − logp_d) / Σ w_s`. `G > 0` means the price is below where the shorts sold: they are winning.
  5. `raw = −(G ⟂ {RR_5, RR_21, RR_63, RR_126})`.
- **Variants:** half-life 21, 42, 84; multiplied by `(xr(PSI) + 0.5)` so that it counts only where shorting is large; from 2018, weights from positive `dsi_j` per report with the period's mean VWAP as the price **[short history: 2018-2023]**. Expected strongest: half-life 42, weighted by PSI.
- **Predictions:** positive (stocks where shorts are winning keep underperforming, after removing plain past returns); stronger where PSI or `sir` is high. Doubt it if the sign is the opposite, which would mean winners' covering lifts the price.
- **Closest known factor / old idea:** momentum and capital-gains overhang (the long holders' version). The residual step removes those; what is left is whether the shorting came before the move.
- **Priority:** A. Two papers support it, and nothing like it was in the old library.

#### SH24 · `short_flow_hit_rate` — stocks whose short sellers have been right
- **Thesis:** Some stocks are followed by skilled short sellers. Where abnormal shorting has recently been followed by falls, it should be again.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** per stock, over the 252 sessions ending at d−6, the correlation `ρ` between `a_s` and the forward return `Σ rr` over *s*+1 … *s*+5, shrunk by the factor `n / (n + 250)`. `skill = −ρ`. `raw = −M_5(a) · max(skill, 0)`.
- **Variants:** windows 126, 252, 504; forward returns of 1, 5, 10 sessions; a fully signed form `−M_5(a) · skill` (where `ρ > 0`, shorting has preceded rises, which is facilitation, and the sign flips).
- **Predictions:** positive, but the correlation is estimated with a lot of noise. Doubt it if `skill` shows no persistence from one year to the next (a check on the input).
- **Closest known factor / old idea:** none in the old library. Also listed as a conditioner input.
- **Priority:** C.

#### SH25 · `tug_of_war_short` — shorts on the daytime side of the overnight-intraday split
- **Thesis:** A stock that keeps rising overnight and falling during the day has retail buying at the open and institutions selling through the day. If short sellers are among the daytime sellers, the daytime side is the informed one, and the overpricing corrects slowly.
- **Origin:** adapted from Lou, Polk & Skouras (2019), JFE (checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `r_on`, `r_id`, `SV`, `TV`.
- **Construction:** `tw = Σ_63 (ln(1 + r_on) − ln(1 + r_id)) / (σ·√63)`. `raw = −max(xz(tw), 0) · xz(Q_63 ⟂ K)`.
- **Variants:** windows 21, 63, 126; `tw` alone (a price-cluster idea, for comparison).
- **Predictions:** positive (overnight-driven stocks that are also heavily shorted underperform). Doubt it if the product adds nothing to its two parts.
- **Closest known factor / old idea:** overnight-minus-intraday signals in the price cluster; SH1.
- **Priority:** C.

## C. Whose flow is it? Retail and venue proxies from the same file (2012-2023)

#### SH26 · `svr_deretailed_proxy` — directional shorting without tick data
- **Thesis:** Off-exchange short volume mixes bearish shorting with wholesalers selling short to fill retail buys. The old best result removed the second part with tick data. The same split can be approximated with this card alone: facilitation scales with how retail a stock and a day are, and several proxies for that are in the FINRA file and the bars.
- **Origin:** adapted from the old `dx_svr_ex_retail`; the mechanism is in SqueezeMetrics (2018) and FINRA's Information Notice of 10 May 2019 (both old catalogue). The tick-free split is new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`, `V`, `dv`, `n`, `P`, returns.
- **Construction:**
  1. Each day *d*, a cross-sectional regression among members of `q*` on {`offx_d`, `tsz_d`, `ln P_d`, `|rr_d| / σ`, `max(rr_d, 0) / σ`, `ln(V_d /` its 63-session median`)`} plus `sic2` dummies.
  2. The residual is `dsv_d` (directional). The fitted value, without the intercept and dummies, is `fac_d` (facilitation).
  3. `raw = −M_w(Z_63(dsv))`.
- **Variants:** w ∈ {5, 10, 21}; `M_w(dsv)` without the own-history step; a per-stock rolling regression (126 sessions) of `q*` on `offx`, `tsz` and the volume surprise, whose residual captures day-to-day retail swings inside one stock. Expected strongest: w = 10 with both steps.
- **Predictions:** positive, and stronger than SH9; the gain over SH9 should be largest in half S and in 2020-2021, when retail trading was heaviest. Doubt it if it does no better than `−M_w(a)`; then the proxies don't isolate facilitation.
- **Closest known factor / old idea:** `dx_svr_ex_retail` (1.40), which used sub-penny retail volume. This needs no tick data, so it runs on all 2,000 names, including those whose tick data is not yet downloaded.
- **Priority:** A.

#### SH27 · `facilitation_component` — the retail-buying part as its own signal
- **Thesis:** The part of the short ratio explained by retail proxies is a measure of retail net buying. Retail order imbalance is followed by higher returns over the next week.
- **Origin:** adapted from Boehmer, Jones, Zhang & Zhang (2021), JF (checked: weekly retail imbalance predicts the cross-section of returns over the next weeks).
- **Type · horizon:** drift · days
- **Inputs:** as SH26.
- **Construction:** `raw = +M_w(Z_63(fac))`, w ∈ {1, 3, 5}.
- **Variants:** the three windows; `fac` from the per-stock regression of SH26.
- **Predictions:** positive for 1-5 sessions, fading or reversing by a month; stronger in half S. Doubt it if it is negative from the first day; then the fitted part is not retail buying.
- **Closest known factor / old idea:** retail order-imbalance signals from the intraday cluster (`ix_retail_oib_*`). This is their tick-free shadow.
- **Priority:** B.

#### SH28 · `svr_sign_by_clientele` — one signal, opposite meanings
- **Thesis:** In stocks traded mostly by retail, a high short ratio is mostly wholesalers filling buys, which is bullish for a few days. In stocks traded mostly by institutions it is directional, which is bearish. A single score with the sign set by clientele should beat either reading alone.
- **Origin:** new.
- **Type · horizon:** drift · days
- **Inputs:** `SV`, `TV`, `V`, `dv`, `n`, `P`.
- **Construction:** retail intensity `RI = xr(xz(M_63(offx)) − xz(M_63(tsz)) − xz(ln P))`, in [−0.5, +0.5]. `raw = 2 · RI · M_w(a)`: in institutional names (RI < 0) the score is `−a`, in retail names it is `+a`.
- **Variants:** w ∈ {1, 3, 5, 10}; `RI` from `offx` only; a three-bucket form using the top and bottom thirds of `RI`.
- **Predictions:** positive; the retail side lasts at most five sessions, the institutional side weeks. Doubt it if `−a` works equally in both thirds; then there is no flip, as the old top-1,000 results suggest, and SH9 is enough.
- **Closest known factor / old idea:** `dx_svr_ex_retail`. That removed retail from the measure; this keeps it and changes the sign.
- **Priority:** B.

#### SH29 · `svr_when_offx_low` — shorting on days when retail is absent
- **Thesis:** On days when unusually little of a stock's volume is off-exchange, wholesaler flow is light, so that day's off-exchange short ratio reflects dark-pool, institutional selling. Those days should carry the information.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`, `V`.
- **Construction:** `o_s = Z_63(logit(offx_s))`; day weight `g_s = clip(1 − 0.5·o_s, 0, 2)`. `raw = −Σ g_s·a_s / Σ g_s` over the last 10 sessions.
- **Variants:** windows 5, 10, 21; a hard split (the mean of `a` over days with `o < 0`); the complement (days with `o > 0`) as its own score.
- **Predictions:** positive, and larger than the complement, which should be near zero or of the opposite sign. Doubt it if the two halves are alike.
- **Closest known factor / old idea:** SH26 does this across stocks; this does it across days within a stock.
- **Priority:** B.

#### SH30 · `offx_level_slow` — the off-exchange share as a mark of retail ownership
- **Thesis:** After controlling for price and size, a stock with a persistently high off-exchange share is one that retail investors trade heavily. Stocks retail investors favour tend to be overpriced.
- **Origin:** new on this data; the overpricing of retail favourites is Barber & Odean (2008), RFS, and Kumar (2009), JF (both from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `TV`, `V`, bars.
- **Construction:** `raw = −(logit(Σ_63 TV / Σ_63 V) ⟂ {ln P, ln M_63(dv), ln σ, M_63(tsz)})`.
- **Variants:** windows 21, 63, 252; without the trade-size control.
- **Predictions:** positive (a high off-exchange share is followed by low returns); stronger in half S. Doubt it if the sign flips in half L, where off-exchange volume is more dark pools than wholesalers.
- **Closest known factor / old idea:** lottery and attention factors (`max5`, turnover); the tick-based retail share in the intraday cluster. This one exists for every stock from 2009.
- **Priority:** B.

#### SH31 · `offx_surprise` — a jump in the off-exchange share as an attention shock
- **Thesis:** A sudden rise in the share of a stock's volume that trades off-exchange is retail attention arriving. Attention-driven buying lifts the price for a few days and then fades.
- **Origin:** adapted from Barber & Odean (2008) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `TV`, `V`, returns.
- **Construction:** `o = Z_63(logit(offx))`; `x = M_5(o)`. `raw = −x · max(RR_5 / (σ·√5), 0)`: attention with a rising price is sold.
- **Variants:** the unsigned `−x`; a fast continuation form `+M_2(o)` held 1-3 sessions; the dip form `+x · max(−RR_5 / (σ·√5), 0)` (retail buying into a fall, which the retail-imbalance literature says is followed by higher returns).
- **Predictions:** positive over 1-4 weeks for the main form; stronger in half S. Doubt it if attention with a rising price keeps rising for a month.
- **Closest known factor / old idea:** abnormal-volume and attention signals in the price cluster. The venue split says the attention is retail.
- **Priority:** B.

#### SH32 · `offx_updown_asymmetry` — do off-exchange traders chase or buy dips?
- **Thesis:** If a stock's off-exchange share rises on up days, its off-exchange traders chase. If it rises on down days, they buy dips. Dip buyers supply liquidity and are paid for it; chasers pay.
- **Origin:** adapted from Kaniel, Saar & Titman (2008), JF (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `TV`, `V`, returns.
- **Construction:** per stock over 126 sessions, OLS of `logit(offx_s)` on `rr_s / σ` and `|rr_s| / σ`; `b` is the coefficient on the signed return. `raw = −b /` its standard error.
- **Variants:** windows 63, 126, 252.
- **Predictions:** positive (stocks whose off-exchange traders chase underperform). Doubt it if `b` is the same for nearly all stocks.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### SH33 · `offx_long_sale_pressure` — holders selling off-exchange
- **Thesis:** `TV − SV` is off-exchange volume whose seller owned the shares: retail sales filled by wholesalers and institutional sales in dark pools. An abnormal amount means holders are leaving quietly. If that selling is informed, lower returns follow; if it is liquidation, a rebound follows.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`, `V`, `sh`.
- **Construction:** `alt_s = ((TV − SV)_s −` its median over the prior 63 sessions`) / sh`. `x = Σ_5 alt / M_63(to)`. `raw = −(x ⟂ {v_5, RR_5})`, with `v_5` the abnormal total volume of SH10.
- **Variants:** windows 5, 10, 21; without the controls.
- **Predictions:** weakly positive (abnormal holder selling, lower returns). A clearly negative result means it is pressure, and the flipped score is the signal.
- **Closest known factor / old idea:** none. It is the mirror image of every short-volume signal.
- **Priority:** C.

#### SH34 · `exempt_share_shift` — a jump in short-exempt volume outside Rule 201 days
- **Thesis:** Outside days when the Rule 201 restriction applies, "short exempt" marks come from particular desks: riskless-principal and VWAP facilitation, arbitrage, odd-lot market making. A jump in the exempt share flags a programme trade or an arbitrage hedge. That selling carries no view, so any pressure it caused should reverse.
- **Origin:** new; the exemptions are those of Rule 201(c) and (d) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `SX`, `SV`, `sh`, daily lows (to exclude trigger days). 2012 on.
- **Construction:** a session is unrestricted when its low and the previous session's low are each above 0.9 times the prior close (adjusted for a split or dividend going ex). Among unrestricted sessions, `pct` = the percentile of `xs_s` in the stock's previous 126 unrestricted sessions. Event: `pct ≥ 0.98` and `SX_s / sh ≥ 0.02%`. `raw = max(−rr_s / σ, 0)` for 5 sessions after an event; 0 elsewhere.
- **Variants:** the unsigned event flag; `−a_s` on event days (the event as ordinary shorting); thresholds 0.95 and 0.99.
- **Predictions:** positive (a fall on an exempt-heavy day is given back). Doubt it if exempt-heavy days behave like any other heavy-shorting day.
- **Closest known factor / old idea:** none; `short_exempt_volume` was used in the old library only as a check on Rule 201 days.
- **Priority:** C. The meaning of the field outside trigger days is the weak point.

## D. Across stocks: market, peers and ETFs

#### SH35 · `idio_short_flow` — shorting that market-wide and industry-wide shorting don't explain
- **Thesis:** Some stocks are shorted as part of baskets: when shorting rises across the market or the industry, theirs rises too, and it says nothing about them. Removing each stock's own sensitivity to market and industry short flow leaves the firm-specific part.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`.
- **Construction:**
  1. `mq_s` = the cross-sectional median of `q` on day *s*. `iq_s` = the mean of `q` over the other members of the stock's `sic2`, minus `mq_s`.
  2. Per stock, over 126 sessions, OLS of `q_s` on `mq_s` and `iq_s`; `ε_s` is the residual, and the coefficients are the stock's loadings.
  3. Out of sample: `ε_d` uses loadings fitted through d−1.
  4. `raw = −M_w(ε / sd(ε))`, w ∈ {5, 21}.
- **Variants:** windows 5, 21, 63; the size of the loadings as a conditioner (high loading = basket name).
- **Predictions:** positive, and better than `−M_w(a)` among stocks with high loadings. Doubt it if it is indistinguishable from SH9 after the evaluator's industry neutralisation, which already removes the industry mean.
- **Closest known factor / old idea:** `dx_peer_short_flow` (−0.11) bet that peers' shorting spills over; its consistently negative result says firm-specific shorting is what counts, which is this block's premise.
- **Priority:** B.

#### SH36 · `short_singled_out` — a stock taking an outsized share of its industry's short dollars
- **Thesis:** When one stock takes far more of its industry's abnormal short dollars than its share of trading, short sellers have picked a target. The own-history surprise can't show this: a small stock can have a large surprise on trivial dollars.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `SV`, `vwap`, `dv`, `sic2`.
- **Construction:** `xd_i = Σ_10 max(SV_s − median SV over the prior 63, 0) · vwap_s`. `share_i = xd_i / Σ xd` over the industry (at least 8 members). `base_i` = the stock's share of the industry's 63-session dollar volume. `raw = −ln((share_i + 0.01) / (base_i + 0.01))`.
- **Variants:** windows 5, 10, 21; market-cap share as the base; industry crossed with size half.
- **Predictions:** positive (the singled-out stock underperforms its industry). Doubt it if it only picks the most volatile stock of each industry.
- **Closest known factor / old idea:** `dx_peer_short_flow`. This is a within-industry concentration measure in dollars.
- **Priority:** B.

#### SH37 · `corr_peer_short_spread` — a pair trade with a reason
- **Thesis:** Two stocks normally move together, and one is being shorted abnormally while the other isn't. The shorted one should lag over the following weeks. This gives a pairs position a cause, where a price-spread rule has none.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `SV`, `TV`, returns.
- **Construction:** peers `P(i)` = the 10 stocks with the highest 252-session correlation of `rr` with *i* (at least 200 common sessions, a different `cik`, rebuilt every 21 sessions). `D_i = M_10(a_i) −` the mean of `M_10(a_j)` over `P(i)`. `raw = −D_i`.
- **Variants:** windows 5, 10, 21; only when the stock has not yet lagged its peers (`RR_10` of *i* minus the peers' mean is ≥ 0); 5 or 20 peers.
- **Predictions:** positive; stronger when the stock has not yet lagged. Doubt it if the spread in shorting says nothing beyond the stock's own surprise.
- **Closest known factor / old idea:** pairs and cluster reversion in the price cluster; `dx_peer_short_flow`. Peers here come from return correlation, not text, and the bet is on the difference, not the spillover.
- **Priority:** B.

#### SH38 · `share_class_short_gap` — which share class is being shorted
- **Thesis:** Where a company has two listed classes, short sellers and arbitrageurs choose the richer or the more liquid one. A move in relative shorting between the classes marks a move in relative richness, and the classes converge.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `SV`, `TV`, `cik`, both classes' bars.
- **Construction:** for a company with two classes A and B in the universe: `D = M_21(q_A) − M_21(q_B)`, minus the mean of that difference over the previous 252 sessions. Score A with `−D`, B with `+D`; all other stocks NaN.
- **Variants:** windows 10, 21, 63; only when the price ratio of the classes is also away from its 252-session mean in the same direction.
- **Predictions:** positive, on very few pairs. Doubt it if the gap in shorting only tracks relative liquidity.
- **Closest known factor / old idea:** share-class pairs in the price cluster. Shorting gives the direction.
- **Priority:** C. Very few names.

#### SH39 · `etf_short_spillover` — shorting of a sector ETF and the stocks tied to it
- **Thesis:** A bearish sector view is often put on through the liquid ETF first: it is cheap to borrow and carries no single-stock risk. Abnormal shorting of an ETF should be followed by weakness in the stocks most tied to it, beyond their industry average.
- **Origin:** adapted from Li & Zhu (2022), "Short Selling ETFs", RAPS (checked: ETFs are used to bet against hard-to-short constituents).
- **Type · horizon:** drift · weeks
- **Inputs:** FINRA short-volume rows by `symbol` for ETFs (the table holds all NMS symbols; ETF rows have no `security_id`); ETF and stock bars.
- **Construction:**
  1. ETF set: SPY, QQQ, IWM, the sector SPDRs (XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY) and industry ETFs with long histories (XBI, IBB, SMH, KRE, KBE, XRT, XOP, OIH, XHB, ITB, XME, IYT, KIE).
  2. For each ETF *e*: `a_e = Z_63` of its `q`, minus the median of that across the ETF set that day.
  3. For each stock, every 63 sessions, regress `lr_i` on SPY's return and on each sector or industry ETF's return orthogonal to SPY (126 sessions). Pick the ETF `e(i)` with the highest partial R², and keep its slope `b_i`.
  4. `raw = −M_5(a_{e(i)}) · xr(b_i)`.
- **Variants:** windows 5, 10, 21; the sum over all ETFs of `b_ie · a_e`; only stocks in the top third of `CI` (the hard-to-short ones).
- **Predictions:** positive; stronger among hard-to-short and half-S names. Doubt it if ETF shorting is followed by *strength* in the constituents (ETF shorts as hedges for long stock baskets).
- **Closest known factor / old idea:** ETF-flow ideas in the macro and ETF cluster. Short flow in the ETF is from this card.
- **Priority:** B.

#### SH40 · `etf_substitute_short` — ETF short positions as hidden demand to short constrained stocks
- **Thesis:** When a stock is hard to borrow, pessimists short an ETF that holds it. So a rise in the short interest or the fails of an ETF, read through to the constrained stocks most tied to that ETF, measures shorting demand in those stocks that their own data can't show.
- **Origin:** Li & Zhu (2022) (checked). On ETF fails, Evans, Moussawi, Pagano & Sedunov (working paper 2019; checked) find the "operational shorting" part has no relation to later returns, which is the reason for the low priority.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** short-interest rows for ETFs by `symbol` **[short history: 2018-2023]**; FTD rows for ETFs by `symbol` (2012 on); `e(i)` and `CI`.
- **Construction:** `zsi_e` = the ETF's `SI` minus its mean over the previous 24 reports, over their standard deviation. `raw = −zsi_{e(i)} · max(xr(CI_i), 0)`; 0 for stocks in the lower half of `CI`.
- **Variants:** ETF fails in place of short interest (the 21-date mean of `F_e` against its 252-date mean), which runs from 2012; all stocks, not only constrained ones.
- **Predictions:** positive. Doubt it if the unconstrained stocks respond as much as the constrained ones (then it is a sector effect and SH39 covers it).
- **Closest known factor / old idea:** SH39 (flow); this is the positions version aimed at constrained names.
- **Priority:** C.

#### SH41 · `hidden_short_comovement` — shorting we can't see, inferred from co-movement
- **Thesis:** We see only off-exchange short sales, and no positions before 2018. But stocks held short by the same funds move together when those funds cut risk. A stock that co-moves with the heavily shorted basket, beyond what its own measured shorting explains, is probably shorted in ways our data misses (on exchange, or through swaps).
- **Origin:** new; inferring crowding from co-movement follows Lou & Polk, "Comomentum" (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `PSI` (SH2), returns.
- **Construction:**
  1. Each day *s*, the factor `f_s` = the mean `rr` of the top tenth by `xr(PSI)` as of *s*−1, minus the mean `rr` of the bottom tenth.
  2. Per stock, over 126 sessions, OLS of `rr_i` on `f` (the stock's own weight in the factor is negligible); `c_i` = the slope over its standard error.
  3. `raw = −(c_i ⟂ {xr(PSI_i), K})`.
- **Variants:** windows 63, 126, 252; the factor built on `sir` from 2018; the slope on days when `f > 0` only (squeeze days).
- **Predictions:** positive (hidden-shorted stocks underperform like visibly shorted ones). In 2018-2023, `c_i` should predict the stock's later `sir` (a check on the input). Doubt it if `c_i` is only volatility or beta under another name.
- **Closest known factor / old idea:** idiosyncratic volatility and beta, which the evaluator removes; factor-loading ideas in the price cluster. The factor here is built from this card.
- **Priority:** B.

## E. Short interest [short history: 2018-2023]

*Every block in this section and the next is **[short history: 2018-2023]**: six in-sample years, about 144 reports, and no clean 2012-2019 against 2020-2023 split. All use reports only from `known`.*

#### SH42 · `si_pct_shares_level` — short interest as a share of the company
- **Thesis:** Heavily shorted stocks are overpriced: short sellers are informed, and where shorting is costly the price reflects the optimists.
- **Origin:** Asquith, Pathak & Ritter (2005), JFE (old catalogue); Desai, Ramesh, Thiagarajan & Balachandran (2002), JF (from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `short_interest`, `known`; `sh`. **[short history: 2018-2023]**
- **Construction:** `raw = −ln(sir + 0.001)`.
- **Variants:** the structural residual `−(ln(sir + 0.001) ⟂ K)`; a top-heavy form that scores only the most-shorted 5% and 10% (the papers find the effect in the tail); the 3-report mean.
- **Predictions:** positive (high short interest, low returns), concentrated in the most-shorted tenth and in half S. Doubt it if the relation is flat outside 2020-2021.
- **Closest known factor / old idea:** `dx_si_dtc` (0.30, days to cover on two years). The share-of-company form was never run; it is the reference for the rest of this section.
- **Priority:** B. Well known; needed as the benchmark.

#### SH43 · `si_lightly_shorted` — the long side of short interest
- **Thesis:** A liquid stock that almost nobody is short has passed the short sellers' inspection. That good news is public and slowly priced.
- **Origin:** Boehmer, Huszár & Jordan (2010), JFE (checked).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `short_interest`, `sh`, `V`. **[short history: 2018-2023]**
- **Construction:** qualify when `xr(sir) ≤ −0.4` (the least-shorted 10%) and `xr(M_63(to)) ≥ 0`. `raw = −xr(sir)` for qualifying stocks, 0 for the rest.
- **Variants:** least-shorted 5%, 10%, 20%; without the turnover screen; with `fm_126 = 0` added (never failing, so clearly unconstrained).
- **Predictions:** positive; at least as large in absolute size as the most-shorted side of SH42. Doubt it if the long side earns nothing.
- **Closest known factor / old idea:** the long leg of SH42; SH7 is the same idea on flow for the whole window.
- **Priority:** B.

#### SH44 · `si_unexplained` — short interest that characteristics don't explain
- **Thesis:** Much of short interest is explained by size, volatility, turnover and past returns. The unexplained part is where short sellers know something that is not yet public.
- **Origin:** Akbas, Boehmer, Erturk & Sorescu (2017), Financial Management (checked: short interest predicts returns partly through undisclosed unfavourable information); Karpoff & Lou (2010) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `short_interest`, `sh`, bars, market cap. **[short history: 2018-2023]**
- **Construction:** `raw = −(ln(sir + 0.001) ⟂ X)`, with `X` = {log market cap, `ln σ`, `ln M_63(to)`, `RR_252`, the mean of the 5 largest `r` in 21 sessions over σ, `ln P`, `M_63(offx)`} and `sic2` dummies.
- **Variants:** add the stock's own mean `ln sir` over the previous 12 reports to X (this turns it into a surprise in the level, as in Hanauer et al. 2023); add `PSI` to X (what positions show beyond the flow).
- **Predictions:** positive; a larger share of it should survive in half L than for SH42. Doubt it if the fitted part does all the work.
- **Closest known factor / old idea:** SH42; SH8 is the flow version.
- **Priority:** B.

#### SH45 · `si_surprise_event` — drift after an unexpected change in short interest
- **Thesis:** The release date is known in advance; the number is not. Investors anchor on the last report, so a change that is large against the stock's own history of changes is priced over days, not at once.
- **Origin:** Hanauer, Lesnevski & Smajlbegovic (2023), "Surprise in short interest", JFM (checked: the surprise negatively predicts returns; investors anchor on past short interest); Senchack & Starks (1993), JFQA (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `short_interest`, `prev_short_interest`, `split_flag`, `known`; `sh`. **[short history: 2018-2023]**
- **Construction:** `raw = −u_j · max(1 − age/h, 0)`, h = 10 sessions.
- **Variants:** h ∈ {5, 10, 20}; the change scaled by the period's volume, `(SI_j − SIprev_j) / ΣV`; the log change `ln(SI_j / SIprev_j)` against its own history; unreacted surprises only (the overnight return into `k_j`, `r_on[k_j]`, has the wrong sign or is under half its usual size).
- **Predictions:** positive (an unexpected rise is followed by lower returns), most of it in the first five sessions; stronger in half S. Doubt it if the whole effect is in the first overnight move, which a 15:30 trade can't capture.
- **Closest known factor / old idea:** `dx_si_dtc` (0.30) was a level. The change against the stock's own history was not tested.
- **Priority:** A. A recent paper, an event with a known date, and six years of reports to test it.

#### SH46 · `si_trend` — a position built over several reports
- **Thesis:** Short sellers build over months. A steady climb across several reports is a growing conviction, and it says more than one large change.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `short_interest`, `sh`. **[short history: 2018-2023]**
- **Construction:** the OLS slope of `sir` on report number over the last *n* reports, divided by its standard error. `raw = −slope`, n = 6.
- **Variants:** n ∈ {4, 6, 12}; the year-over-year change (24 reports); the number of the last 6 reports with `dsi > 0`.
- **Predictions:** positive. Doubt it if only the latest change matters (SH45).
- **Closest known factor / old idea:** SH45 (one report), SH4 (flow trend).
- **Priority:** B.

#### SH47 · `si_own_extreme` — short interest at the top or bottom of its own range
- **Thesis:** Short interest at a one-year high means short sellers have never been more convinced, and may be near the limit of what can be borrowed. At a one-year low they have given up, which is the good news of SH43 arriving in one stock.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `short_interest`, `sh`. **[short history: 2018-2023]**
- **Construction:** `pct` = the percentile of `sir_j` within the stock's last 24 reports (at least 12). `raw = −(pct − 0.5)`.
- **Variants:** 12, 24, 48 reports; flags only (a new 24-report high scores −1, a new low +1); the ratio of `sir` to its highest value since the data starts.
- **Predictions:** positive; the "new low" side should work mainly in stocks that were heavily shorted a year earlier. Doubt it if own-range extremes add nothing to the level and the latest change.
- **Closest known factor / old idea:** SH42 and SH45.
- **Priority:** B.

#### SH48 · `si_build_by_price_path` — positions added into strength or into weakness
- **Thesis:** Short sellers who add as a stock rises are contrarians acting on valuation. Those who add as it falls are either following bad news or late. Splitting increases by the price path over the reporting period shows which are informed.
- **Origin:** Curtis & Fargher (2014), Management Science (checked: increases in short interest after price declines line up with overpricing, not with piling on); Diether, Lee & Werner (2009).
- **Type · horizon:** drift · weeks
- **Inputs:** `short_interest`, `prev_short_interest`, `sh`, returns over the report's period. **[short history: 2018-2023]**
- **Construction:** `ret_j` = the sum of `rr` over the period of report *j*, divided by σ·√(sessions in the period). `u⁺ = max(u_j, 0)`. Two scores, each held 20 sessions with linear decay:
  - (a) into strength: `raw = −u⁺ · max(ret_j, 0)`;
  - (b) into weakness: `raw = −u⁺ · max(−ret_j, 0)`.
- **Variants:** hold 10, 20, 40; the two combined.
- **Predictions:** both positive as built. (a) should be the stronger at 1-2 months, because the price has not yet moved the shorts' way; (b) is partly in the price already. Doubt (b) if those stocks rebound.
- **Closest known factor / old idea:** SH45, split by the path. SH14 is the flow version.
- **Priority:** A.

#### SH49 · `si_cover_by_price_path` — covering in a squeeze or to take profits
- **Thesis:** A fall in short interest while the price rose is forced covering, and the buying it brought was temporary. A fall in short interest while the price fell is profit-taking: the shorts think the fall is complete.
- **Origin:** Hong, Kubik & Fishman (2012), JFE (checked: heavily shorted stocks overshoot after good news because shorts cover); Boehmer, Duong & Huszár (2018), JFQA (checked: in Japan, a positive reaction to covering that only partly reverses).
- **Type · horizon:** reversal · weeks
- **Inputs:** as SH48. **[short history: 2018-2023]**
- **Construction:** `u⁻ = max(−u_j, 0)`. Two scores, each held 20 sessions with linear decay:
  - (a) squeeze: `raw = −u⁻ · max(ret_j, 0)`;
  - (b) profit-taking: `raw = +u⁻ · max(−ret_j, 0)`.
- **Variants:** (a) only where `sir` at the previous report was in the top fifth; hold 10, 20, 40.
- **Predictions:** both positive as built. Doubt (a) if squeezed stocks keep rising, and (b) if they keep falling.
- **Closest known factor / old idea:** `dx_implied_covering` (0.12) bet that covering continues; (a) bets it reverses.
- **Priority:** B.

#### SH50 · `dtc_decomposition` — days to cover: the position or the exit?
- **Thesis:** Days to cover is short interest over volume. It can rise because the position grew or because volume dried up. Short sellers who stay while the exit narrows are accepting more risk, which takes conviction. The volume-driven part is the untested one.
- **Origin:** adapted from Hong, Li, Ni, Scheinkman & Yan (2015), "Days to Cover and Stock Returns" (old catalogue).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `short_interest`, `sh`, `V`. **[short history: 2018-2023]**
- **Construction:** `raw = −xz(ln(sir + 0.001)) · (1 − xz(ln M_63(to)) / 3)`: short interest counts for more where turnover is low.
- **Variants:** (b) the exit-narrowing change: `vfall_j = −(ln V̄_j − ln V̄_{j−2})`, with `V̄_j` the mean volume in the period of report *j*; `raw = −vfall_j · (xr(sir) + 0.5)`; (c) plain `−ln(dtc)` with 21 and 63-session volume, for reference only (it is the old idea).
- **Predictions:** positive for the main form and for (b). A caution: low turnover alone goes with *higher* returns, so plain days to cover mixes two opposite effects; the interaction form keeps them apart. Doubt it if (c) beats the interaction.
- **Closest known factor / old idea:** `dx_si_dtc` (0.30), now with six years, and separated into its parts.
- **Priority:** B.

#### SH51 · `si_x_industry_si` — the most shorted stocks in the most shorted industries
- **Thesis:** Short sellers act on industry information as well as firm information. A stock that is heavily shorted within an industry that is itself heavily shorted has both against it.
- **Origin:** Huszár, Tan & Zhang (2017), J. Empirical Finance (old catalogue: the most-shorted stocks in the most-shorted industries earn lower returns over six months).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `short_interest`, `sh`, market cap, `sic2`. **[short history: 2018-2023]**
- **Construction:** `w_i` = the z-score of `ln(sir + 0.001)` within the stock's `sic2`. `R_ind` = the rank in [0, 1] of the industry's market-cap-weighted mean `sir` among industries. `raw = −w_i · (0.5 + R_ind)`.
- **Variants:** the industry's change in mean `sir` over 6 reports in place of its level; only the three most-shorted industries.
- **Predictions:** positive, and the within-industry signal should be visibly stronger in the top third of industries than in the bottom third. Doubt it if the industry weight makes no difference.
- **Closest known factor / old idea:** SH42. Industry neutralisation removes the industry's own return, so what is tested is the interaction.
- **Priority:** B.

#### SH52 · `si_pair_spread` — a change in relative short interest between close peers
- **Thesis:** When short interest rises in one of two stocks that move together and not in the other, the market's bears have chosen between them.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `short_interest`, `sh`, returns; peers `P(i)` of SH37. **[short history: 2018-2023]**
- **Construction:** `D_i = ln(sir_i + 0.001) −` the mean of the same over `P(i)`, minus the mean of that difference over the previous 12 reports. `raw = −D_i`.
- **Variants:** 5, 10, 20 peers; the latest change only.
- **Predictions:** positive. Doubt it if it adds nothing to SH45.
- **Closest known factor / old idea:** SH37 (flow version).
- **Priority:** C.

#### SH53 · `most_shorted_list_entry` — joining the "most shorted" tables at a release
- **Thesis:** Screens and squeeze-hunters rank stocks by short interest after each release. A stock that newly enters the top of the table gets a few days of attention buying. That is not information, so it reverses.
- **Origin:** new; the behaviour was widely described in 2020-2021.
- **Type · horizon:** event · days
- **Inputs:** `short_interest`, `sh`, `known`. **[short history: 2018-2023]**
- **Construction:** at report *j*, `entry = 1` when the stock is among the 50 members with the highest `sir` and was not among the top 100 at report *j*−1. `raw = +entry` for ages 0-2; 0 otherwise.
- **Variants:** top 25, 50, 100; ranked by `dtc`; the reversal leg (`−entry` for ages 3-15) as its own score; only entries with `RR_5 > 0`.
- **Predictions:** weakly positive for 1-3 sessions, then negative; stronger in 2020-2023 than in 2018-2019. Doubt it if returns are negative from day 0; then information dominates and SH45 covers it.
- **Closest known factor / old idea:** none. Few events.
- **Priority:** C.

## F. Flow against positions [short history: 2018-2023]

#### SH54 · `si_change_unexplained_by_flow` — the part of a short-interest release the daily file did not show
- **Thesis:** The daily file already tells the market roughly how much shorting there was. The news in a short-interest release is the part of the position change that the daily flow didn't predict: positions built on exchange, positions held instead of closed within the day, or covering, which no public flow data shows.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `short_interest`, `prev_short_interest`, `sh`, `known`; `SV` over the report's period. **[short history: 2018-2023]**
- **Construction:** at each release, across all stocks with a report:
  1. `x1` = the sum of `asto` over the period; `x2` = the sum of `sto` over the period; `x3 = sir_{j−1}`.
  2. Cross-sectional OLS of `dsi_j` on `x1`, `x2`, `x3`; residual `ε_j`.
  3. `raw = −xz(ε_j) · max(1 − age/10, 0)`.
- **Variants:** hold 5, 10, 20; `x1` built from `dsv` (SH26); `ε_j` divided by the stock's own standard deviation of past residuals; the fitted part as its own score.
- **Predictions:** positive, and larger than SH45. Doubt it if the fitted part is the informative one; that would mean the market under-reacts to the daily file, not to the release.
- **Closest known factor / old idea:** `dx_implied_covering` (0.12). That subtracted the change in short interest from scaled gross short volume. Gross short volume over two weeks is many times the change in positions, so the old measure mostly ranked stocks on short turnover. This isolates the unexpected part by regression and treats it as news.
- **Priority:** A.

#### SH55 · `short_retention_rate` — how much of a stock's short volume becomes positions
- **Thesis:** In some stocks nearly all short volume is opened and closed within the day. In others a visible fraction stays as positions. The signed fraction says which way positions moved for each unit of flow, and its size says how directional the stock's short flow is.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `short_interest`, `prev_short_interest`, `sh`; `SV` per period. **[short history: 2018-2023]**
- **Construction:** `ρ_j = dsi_j /` the sum of `sto` over the period. `raw = −xr(`the mean of `ρ` over the last 4 reports`)`.
- **Variants:** 2, 4, 8 reports; the directionality form `−M_5(a) · (xr(`mean of `|ρ|` over 12 reports`) + 0.5)`, which weights the fast flow signal by how much of the stock's flow usually sticks.
- **Predictions:** positive for both; for the second, the fast signal should be clearly stronger in the top third of directionality. Doubt it if `ρ` is noise (no persistence from one half-year to the next).
- **Closest known factor / old idea:** `dx_implied_covering`. The ratio is new, and so is its use as a weight.
- **Priority:** B.

#### SH56 · `short_holding_period` — patient positions against fast ones
- **Thesis:** Short interest divided by daily short volume is roughly how long a short position is held. Positions held for a long time pay borrow costs for longer, so their owners expect more; they are the fundamental shorts. Fast-turning positions are market makers and traders.
- **Origin:** new; the logic is Diamond & Verrecchia (1987), JFE (from memory): costly shorting leaves the better-informed.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `short_interest`, `sh`; `SV` per period. **[short history: 2018-2023]**
- **Construction:** `hp_j = SI_j /` the mean daily `SV` over the period. `raw = −xz(ln(sir + 0.001)) · (xr(ln hp) + 0.5)`: short interest counts for more where positions are held long.
- **Variants:** (b) `−(ln hp ⟂ {ln(sir + 0.001)})`: for a given position, is less daily flow better or worse? (c) the mean of `ln hp` over 6 reports.
- **Predictions:** positive for the main form; the level signal of SH42 should be clearly stronger in the top third of `hp`. Variant (b) is an honest test with an uncertain sign: SH1 says more flow is worse, this says more flow per position is churn. Doubt the thesis if holding period makes no difference to SH42.
- **Closest known factor / old idea:** `dx_si_dtc` divides by total volume (exit cost). This divides by short volume (turnover of the short base), a different quantity.
- **Priority:** A. New, simple, and it uses the two sources together in a way neither can do alone.

#### SH57 · `si_nowcast_pre_publication` — trading the release before it comes out
- **Thesis:** Positions at a settlement date are fixed seven business days before they are public, and the daily flow up to then is already known. If flow predicts the change in short interest even modestly, a nowcast lets us hold the release's expected direction before the release.
- **Origin:** new.
- **Type · horizon:** event · days
- **Inputs:** all published reports (`known ≤ t`) for fitting; `SV` and returns for the open period. **[short history: 2018-2023]**
- **Construction:**
  1. At *t*, fit a pooled cross-sectional OLS on the last 12 published reports: `dsi` on `x1`, `x2`, `x3` (as SH54) and the period's `ret_j` (as SH48).
  2. For the period that has closed (trade date `s_j − 2` is in the past) but is not yet published, compute the fitted `n̂`.
  3. `raw = −xz(n̂)` from the day the period's last flow is known until the session before `k_j`; NaN at other times.
- **Variants:** an expanding fit; a running nowcast inside the open period (partial sums scaled up); hold through `k_j`.
- **Predictions:** positive. First check the input: if the model's out-of-sample cross-sectional R² for `dsi` is under about 2%, the nowcast is empty and the thesis should be dropped.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### SH58 · `fresh_short_initiation` — a burst of shorting in a stock nobody was short
- **Thesis:** The first short sellers in a stock are news. Adding to a short that is already crowded is not. A burst of abnormal shorting should say most where the existing short base is small.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `SV`, `TV`; `sir` (2018 on) or `PSI` (whole window). **[short history: 2018-2023]**
- **Construction:** `base = xr(sir)`. `raw = −max(M_10(a), 0) · max(−2·base, 0)`: the burst gets full weight in the least-shorted stock and none at the median or above.
- **Variants:** `base = xr(PSI)`, which runs on 2012-2023 and is not short history; windows 5, 10, 21; `Z_63(dsv)` in place of `a`; the mirror (weight `max(2·base, 0)`: bursts in crowded shorts) as its own score.
- **Predictions:** positive, and larger than the mirror. Doubt it if bursts in crowded shorts say more.
- **Closest known factor / old idea:** `dx_svr_ex_retail` and SH9, which ignore the existing position.
- **Priority:** A. The PSI variant gives it the full twelve years.

#### SH59 · `stale_short_base` — a large short position with no new shorting
- **Thesis:** When a heavily shorted stock stops seeing new short sales, either the borrow has run out (pessimists are shut out and the stock stays overpriced) or the shorts have lost conviction (covering will follow). Fails tell the two apart.
- **Origin:** new.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `sir`, `SV`, `TV`, fails. **[short history: 2018-2023]**
- **Construction:** `x = max(xr(sir) − 0.3, 0) · max(−M_21(a), 0)`. `raw = −x` where `fm_21 > 0` (fails present: borrow exhausted) and `raw = +x` where `fm_21 = 0`.
- **Variants:** each side as its own score; `fd_42(0.05%) > 0.25` as the fails condition.
- **Predictions:** positive on both sides as built. Doubt it if the two sides have the same sign.
- **Closest known factor / old idea:** `dx_ftd_constraint` (0.60) and SH42, combined with the absence of flow.
- **Priority:** C.

## G. Fails to deliver and threshold lists (2012-2023)

*Fails reach us 2-6 weeks late, so nothing here is fast. Before December 2020 the `known` date is a rule (period end + 24 days), not an observed posting time; results for 2012-2020 carry that small uncertainty. Fails arise on long sales too, so each block says how it tries to keep the short-constraint part.*

#### SH60 · `ftd_persistence` — fails that persist, not fails that spike
- **Thesis:** A one-day spike in fails is usually operational. Fails that stay for many settlement days mean the shares can't be found: borrow is scarce, pessimists are shut out, and the stock is overpriced.
- **Origin:** Autore, Boulton & Braga-Alves (2015), Financial Review (old catalogue); Evans, Geczy, Musto & Reed (2009), RFS (from memory); Miller (1977).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `quantity`, `known`, `settlement_date`; `sh`.
- **Construction:** `raw = −[fd_42(0.05%) + 0.5·1(fend ≥ 0.05%)]`. Stocks with no fails in the window score 0 (they are not NaN: no row means no fails).
- **Variants:** thresholds 0.01%, 0.05%, 0.2% of shares; windows 10, 21, 42, 63; the median of `fs` in place of the day count (it also ignores spikes); the longest run of days above the threshold. Expected strongest: 42 dates at 0.05%.
- **Predictions:** positive (persistent fails, low returns); stronger in half S, among volatile names and, from 2018, where `sir` is high. Doubt it if the spike part (`fm_42` minus the median) says more than the persistence.
- **Closest known factor / old idea:** `dx_ftd_constraint` (0.60) used the mean of fails over shares in the latest file, which one spike can dominate. This counts days.
- **Priority:** A. The old version worked moderately with the cruder measure.

#### SH61 · `ftd_threshold_reconstructed` — Reg SHO threshold status rebuilt for every exchange
- **Thesis:** The threshold lists we hold miss NYSE-listed stocks. The condition can be rebuilt from the fails file: five consecutive settlement days with at least 10,000 shares and 0.5% of shares failing. By the time we see it, any forced close-out at day 13 has happened; the buying it forced has passed, and the stock is still one where shorting was blocked. Both point the same way.
- **Origin:** adapted from Autore, Boulton & Braga-Alves (2015) (old catalogue: stocks reaching threshold-level fails become overvalued and later underperform).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `quantity`, `known`; `sh`.
- **Construction:** `raw = −[1(frun_42 ≥ 5) + 1(frun_42 ≥ 13)]`, held while the run is inside the 42-date window; 0 otherwise.
- **Variants:** a near-threshold version at 0.25% of shares; windows 21, 42, 63; split by whether the run had ended before the newest visible date.
- **Predictions:** positive. A check on the input: for Nasdaq-listed stocks the rebuilt status should match the Nasdaq threshold list on most days. Doubt the thesis if returns after `known` are positive (close-outs still running).
- **Closest known factor / old idea:** `dx_ftd_constraint` listed a threshold flag as a variant; it was not among the cells tested.
- **Priority:** B. Rare in half L, less so in half S.

#### SH62 · `ftd_onset` — the first sizeable fails after a clean stretch
- **Thesis:** When a stock that never fails starts failing, demand to short has just outrun the supply of shares to borrow. The shorts could not sell as much as they wanted, so their view is not yet fully in the price. Fails also cover every venue, so this catches shorting the off-exchange file misses.
- **Origin:** new; that fails behave like informed short sales is Stratmann & Welborn (2016), J. Empirical Finance (old catalogue), and Fotak, Raman & Yadav (2014), JFE (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `quantity`, `known`; `sh`.
- **Construction:** onset at a file's `known` date when `fm_10 ≥ 0.05%` and, over the 126 visible dates before that file, `fd(0.01%) ≤ 5%`. `raw = −(1 + ln(fm_10 / 0.05%)) · max(1 − age/42, 0)`; 0 without an onset.
- **Variants:** hold 21, 42, 63; onset thresholds 0.02%, 0.05%, 0.2%; only when the price has not fallen since the fails' trade dates.
- **Predictions:** positive (an onset is followed by lower returns). Doubt it if onsets cluster on a few calendar dates (index rebalances, option expiries); those are mechanical and should be excluded first.
- **Closest known factor / old idea:** `dx_ftd_constraint` (level). This is the event of becoming constrained.
- **Priority:** B.

#### SH63 · `ftd_per_short_volume` — fails against the short sales reported that day
- **Thesis:** When fails are large against the off-exchange short sales reported for the same trade date, the failing sales came from somewhere we can't see: exchange shorts, market makers shorting without a locate, or sales that could not be delivered. A high ratio marks shorting demand that the lending market could not meet.
- **Origin:** new.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `quantity`, `known`; `SV` on the trade dates (*s* − L).
- **Construction:** over a 21-date window: `newf(s) = max(F(s) − F(s−1), 0)` (new fails, approximated by the rise in the balance). `ratio = Σ newf(s) / Σ SV(s − L)`. `raw = −xr(ln(ratio + 0.001))` among stocks with any fails in the window; 0 for stocks with none.
- **Variants:** the mean balance over the mean `SV`; consolidated `V` as the denominator (the share of a day's volume that failed); windows 10, 21, 63.
- **Predictions:** positive. Doubt it if it only ranks stocks by how little of their volume is off-exchange (control for `M_21(offx)` to check).
- **Closest known factor / old idea:** `dx_ftd_constraint` scaled by shares outstanding. Scaling by short volume asks a different question.
- **Priority:** B.

#### SH64 · `ftd_after_spike_uncorrected` — fails after a price spike that has not been given back
- **Thesis:** Fails cluster after price spikes: sellers rush in and the borrow can't keep up. If, by the time we see the file, the price has not come back, the overpricing those sellers saw is still there, and so probably is the constraint that stopped them.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `quantity`, `known`; `sh`; returns.
- **Construction:** in the 21-date window, let `s*` be the date of the largest `fs`, needing `fs(s*) ≥ 0.2%`. `pre` = the sum of `rr` over the 5 sessions ending at the trade date `s* − L`. `post` = the sum of `rr` from the next session to *d*. Episode when `pre ≥ 1.5·σ·√5`. `raw = −clip(1 + post/pre, 0, 2)` in an episode; 0 otherwise.
- **Variants:** run-up thresholds 1, 1.5, 2.5; without the correction weight (a plain flag); windows 10, 21, 42.
- **Predictions:** positive (uncorrected spikes with fails fall back). Doubt it if they do no worse than spikes without fails; then fails add nothing to plain reversal.
- **Closest known factor / old idea:** medium-term reversal and `max5`. Fails mark which spikes met blocked selling.
- **Priority:** B.

#### SH65 · `ftd_episode_end` — when a constraint is released
- **Thesis:** While fails persist, pessimists can't short. When the fails clear, they can. If the stock was overpriced because of the constraint, it falls after the constraint goes.
- **Origin:** adapted from Ofek & Richardson (2003), JF (checked: lock-up expiries loosen the constraint and prices fall) and Miller (1977).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `quantity`, `known`; `sh`.
- **Construction:** episode end at a file's `known` date when, in the 42 visible dates before the latest file, `fd(0.05%) ≥ 0.5`, and in the latest file `fs = 0` on at least 8 of its last 10 dates. `raw = −max(1 − age/42, 0)`; 0 otherwise.
- **Variants:** hold 21, 42, 63; require `RR` since the episode began to be positive (still overpriced).
- **Predictions:** positive, with low conviction: the overpricing may already have gone. Doubt it if stocks rise after fails clear.
- **Closest known factor / old idea:** `dx_ftd_constraint`, which would score these stocks as newly unconstrained and neutral.
- **Priority:** C.

#### SH66 · `ftd_chronic` — a year of small fails
- **Thesis:** Some stocks fail a little almost every week: small float, concentrated holders, retail ownership held in margin accounts. Their lending market is always tight. That is a slow characteristic which keeps overpricing in place.
- **Origin:** new.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `quantity`, `known`; `sh`.
- **Construction:** `raw = −xr(fd_252(0.01%) ⟂ K)`.
- **Variants:** windows 126, 252, 504; dropping settlement dates within two sessions of a quarter end or of the settlement of a monthly option expiry (mechanical fails).
- **Predictions:** positive; stronger in half S; slow to decay. Doubt it if it is only a small-size or low-price effect after the controls.
- **Closest known factor / old idea:** `dx_ftd_constraint` (latest file). This is the year-long count.
- **Priority:** B.

#### SH67 · `ftd_change` — borrow stress rising or easing
- **Thesis:** A rise in fails from one file to the next says the constraint is tightening now; a fall says it is easing.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `quantity`, `known`; `sh`.
- **Construction:** `Δ = (fm_10 − fm_10` of the 10 dates before`) / (fm_42 + 0.01%)`. `raw = −Δ`.
- **Variants:** 21 against 21 dates; rises only; falls only.
- **Predictions:** positive (rising stress, lower returns), with low conviction: easing also lets pessimists in, which points the other way for the "falls" half. The two halves should be read separately.
- **Closest known factor / old idea:** `dx_ftd_constraint` listed the change as an untested variant.
- **Priority:** C.

#### SH68 · `ftd_t35_closeout` — a buy-in window 35 days after a large fail
- **Thesis:** Rule 204 allows some fails up to 35 calendar days after the trade date before a close-out is required. If a large fail is still open, buying is due by that day. For fails late in a half-month the file is public before the deadline.
- **Origin:** new; the 35-day provision is Rule 204(a)(2) (from memory), and the trading claim is market lore, not a paper.
- **Type · horizon:** event · days
- **Inputs:** `quantity`, `known`, `settlement_date`; `sh`.
- **Construction:** a spike is a visible date `s*` with `fs(s*) ≥ 0.5%`, a rise of at least 0.25% of shares from the date before, and a balance on the newest visible date of at least half the spike. Deadline = the trade date (`s* − L`) plus 35 calendar days. `raw = +1` on sessions from 3 before the deadline to the deadline, provided they fall on or after `known`; 0 otherwise.
- **Variants:** windows [−5, 0] and [−1, +1] around the deadline; 13 settlement days after `s*` (the threshold close-out) where the file is known in time, which is rare.
- **Predictions:** positive in the window and zero outside it. I expect little; it is cheap to test and often claimed.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### SH69 · `ftd_volatility_short_risk` — unstable borrow as a risk to shorts
- **Thesis:** A short seller fears a recall or a fee jump as much as a high fee. Stocks where the lending market swings between easy and tight carry that risk, are shorted less than they should be, and stay overpriced.
- **Origin:** adapted from Engelberg, Reed & Ringgenberg (2018), JF (checked: stocks with more short-selling risk, measured by the variance of loan fees, have lower returns). We have no fees; the variability of fails is the proxy.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `quantity`, `known`; `sh`.
- **Construction:** `raw = −xr(sd of fs over the 126-date window ⟂ {fm_126, K})`.
- **Variants:** windows 63, 126, 252; the number of separate fail episodes (moves from zero to above 0.05%) in 252 dates.
- **Predictions:** positive (unstable fails, lower returns), beyond the level of fails. Doubt it if nothing is left after controlling for the level.
- **Closest known factor / old idea:** `dx_ftd_constraint`.
- **Priority:** C. The proxy is far from the paper's measure.

#### SH70 · `threshold_list_run` — the published threshold list as a fast event
- **Thesis:** The threshold list is known the next session, so it is the only fast sign of borrow stress we have. A stock on the list for 13 settlement days faces a mandatory close-out: buying before day 13, and its end after.
- **Origin:** new on this table; the mechanism is Rule 203(b)(3).
- **Type · horizon:** event · days
- **Inputs:** `threshold.parquet`: `date`, `known`, `run_days`, `day13`.
- **Construction:** `raw = +1` while `run_days` is 8-13; `raw = −1` for 10 sessions after `day13` first holds or after the stock leaves the list; 0 otherwise.
- **Variants:** entry only (`−1` for 21 sessions from `run_days = 1`, the constraint reading); the close-out window as 10-13.
- **Predictions:** positive for both legs. With 9-22 universe stocks a year on any list, and almost none NYSE-listed, this can only be read as an event study, not as a Sharpe ratio.
- **Closest known factor / old idea:** none; the table was not used in the old library.
- **Priority:** C.

#### SH71 · `ftd_to_short_interest` — how much of the short base is failing [short history: 2018-2023]
- **Thesis:** The same fails mean more in a stock with little short interest (the few shorts there are can't deliver) than in one where they are a sliver of a large, well-supplied short base.
- **Origin:** new.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `quantity`, `short_interest`, both from `known`; `sh`. **[short history: 2018-2023]**
- **Construction:** `ratio = fm_10 / (sir + 0.001)`. `raw = −xr(ln(ratio + 0.0001))` among stocks with fails in the window; 0 for stocks with none.
- **Variants:** `fm_21`; `fx_21` in the numerator.
- **Predictions:** positive, beyond SH60. Doubt it if the ratio is high mainly where long sales fail (low short interest, a fail spike, no price effect).
- **Closest known factor / old idea:** SH60 and SH42 combined as a ratio.
- **Priority:** C.

## H. Constraints, crowding and squeezes

#### SH72 · `short_factor_delever` — when short sellers have just lost money
- **Thesis:** Short sellers who lose money cut positions, including in stocks that did nothing. After a week in which heavily shorted stocks beat lightly shorted ones by a wide margin, covering spreads across the heavily shorted group for a few more days.
- **Origin:** Richardson, Saffi & Sigurdsson (2017), JFQA (checked: highly shorted stocks have large positive returns when funding is scarce); Gargano, Sotes-Paladino & Verwijmeren (working paper 2022; checked: losses reduce later short selling).
- **Type · horizon:** drift · days
- **Inputs:** `SHT`; returns.
- **Construction:**
  1. Daily factor `f_s` = the mean `rr` of the top tenth by SHT (as of *s*−1) minus that of the bottom tenth.
  2. `F5 = Σ_5 f /` the standard deviation of 5-session sums of `f` over the past 252 sessions.
  3. `raw = (xr(SHT)) · max(F5 − 1, 0)`; 0 when `F5 ≤ 1`.
- **Variants:** SHT-flow (2012-2023) and SHT-pos (2018-2023); the symmetric form `xr(SHT) · F5` (the short factor has momentum in both directions); the after-leg, `−xr(SHT)` for 10 sessions once `F5` has fallen below 0.5 from above 1.5.
- **Predictions:** positive for 1-5 sessions, and the after-leg positive over the following two weeks. Doubt it if heavily shorted stocks fall back at once.
- **Closest known factor / old idea:** factor momentum in the price cluster. The factor here is the short-selling one, and the mechanism is the shorts' own losses.
- **Priority:** B.

#### SH73 · `short_derisk_vol_spike` — a volatility jump in a heavily shorted stock
- **Thesis:** Risk limits scale with volatility. When a heavily shorted stock's volatility jumps without a crash, short sellers cut, and their buying lifts it for a few days.
- **Origin:** adapted from Engelberg, Reed & Ringgenberg (2018) (checked).
- **Type · horizon:** event · days
- **Inputs:** `SHT`; returns.
- **Construction:** condition: `xr(SHT) ≥ 0.3`; the root mean square of `rr` over the last 3 sessions is at least 2.5·σ; and `Σ_3 rr ≥ −σ`. `raw = xr(SHT)` for 3 sessions where the condition holds; 0 elsewhere.
- **Variants:** volatility ratios 2, 2.5, 3; only up-moves; the after-leg (`−xr(SHT)` on sessions 5-20).
- **Predictions:** positive for 1-3 sessions. Doubt it if these stocks fall (the volatility is bad news arriving).
- **Closest known factor / old idea:** volatility-spike signals in the price cluster; shorting sets the direction.
- **Priority:** C.

#### SH74 · `squeeze_aftermath` — after a rally in a heavily shorted stock stalls
- **Thesis:** A sharp, high-volume rally in a heavily shorted stock is partly forced covering, and forced buying overshoots. When the rally stops, the price falls back.
- **Origin:** Hong, Kubik & Fishman (2012) (checked).
- **Type · horizon:** reversal · weeks
- **Inputs:** `SHT`; returns; `V`.
- **Construction:** set-up: `xr(SHT) ≥ 0.3` as of d−10; `RR_10 ≥ 2·σ·√10`; and `Σ_10 V ≥ 1.5 ×` the usual 10-session volume. Trigger: the set-up holds and `rr_d ≤ 0`. From the trigger, `raw = −(RR_10 / (σ·√10)) · (xr(SHT) + 0.5) · max(1 − age/21, 0)`; 0 otherwise.
- **Variants:** SHT-flow and SHT-pos; from 2018, also require `dsi < 0` in the latest report (covering confirmed); thresholds 1.5 and 3; hold 10, 21, 42.
- **Predictions:** positive; strongest in half S and in 2020-2021. Doubt it if the control (the same rally in lightly shorted stocks) falls back just as much.
- **Closest known factor / old idea:** short-term and medium-term reversal. Short positioning says which rallies were forced.
- **Priority:** B.

#### SH75 · `squeeze_in_progress` — while the rally is still running
- **Thesis:** While a squeeze runs, each rise forces more covering. New short sellers entering during the rally add fuel.
- **Origin:** new; the feedback is in Hong, Kubik & Fishman (2012).
- **Type · horizon:** drift · days
- **Inputs:** as SH74, plus `a`.
- **Construction:** the set-up of SH74 holds and `rr_d > 0`. `raw = (xr(SHT) + 0.5) · (1 + max(a_d, 0))` for 2 sessions; 0 otherwise.
- **Variants:** without the `a_d` term; hold 1, 2, 3.
- **Predictions:** positive, with low conviction: continuation for a day or two, before SH74 takes over. Doubt it if the first day after is already negative.
- **Closest known factor / old idea:** short-term momentum in extreme winners.
- **Priority:** C.

#### SH76 · `constraint_x_disagreement` — overpricing needs both
- **Thesis:** A short-sale constraint only causes overpricing when investors disagree: then the price is set by the optimists. Either condition alone does little.
- **Origin:** Boehme, Danielsen & Sorescu (2006), JFQA (checked: overvaluation appears only where both conditions hold); Miller (1977).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `CI` (SH77); `V`, `sh`, `SV`, `TV`.
- **Construction:** disagreement `DIS = xr(xz(ln M_63(to)) + xz(sd of a over 63 sessions))`: high turnover, and short sellers whose activity swings. `raw = −max(xr(CI), 0) · max(DIS, 0)`.
- **Variants:** `DIS` from turnover only; `CI` from fails only (2012-2023); the minimum of the two in place of the product.
- **Predictions:** positive, and larger than `−CI` alone and `−DIS` alone added together in the corner where both are high. Doubt it if the product adds nothing to the two parts.
- **Closest known factor / old idea:** `dx_ftd_constraint` (0.60); turnover. The interaction is the claim.
- **Priority:** A.

#### SH77 · `short_constraint_index` — one gauge of how hard a stock is to short
- **Thesis:** We have no borrow fees. Several weak signs of a tight lending market, combined, should mark the stocks where pessimists are shut out and the price is too high.
- **Origin:** Miller (1977); Nagel (2005), JFE (from memory); the combination is new.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** fails statistics; `sir` (2018 on); `SV`, `TV`; first bar date.
- **Construction:** `CI` = the mean of the available components, each as `xz`:
  1. `fd_42(0.05%)` (persistent fails, SH60);
  2. `ln(fm_126 + 0.00001)` (the level of fails over six months);
  3. `1(frun_42 ≥ 5)` (rebuilt threshold status, SH61);
  4. `max(−M_21(a), 0) · 1(fd_42(0.05%) > 0)` (shorting fell while fails were present: the borrow ran out);
  5. `1(`fewer than 252 sessions since the first bar`)` (a young stock, little to lend);
  6. from 2018, `ln(sir + 0.001)`.

  `raw = −CI`.
- **Variants:** fails only (components 1-3), for 2012-2023 on one definition; with and without `sir`; weights from the first principal component of the components over the trailing 504 sessions.
- **Predictions:** positive (constrained stocks underperform); stronger in half S. Doubt it if the components disagree in sign when tested one at a time.
- **Closest known factor / old idea:** `dx_ftd_constraint` (0.60) was one component. `dx_short_utilisation` (0.08) needed 13F data and had two years.
- **Priority:** A. It is also the main conditioner (SHC1).

#### SH78 · `flow_position_stress_agreement` — when all three speeds say "shorted"
- **Thesis:** Each source is noisy in its own way: flow includes market making, positions are late, and fails include long sales. When all three point the same way, the reading is real.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `TV`; `sir` or `PSI`; fails.
- **Construction:** `Fz = xz(Q_63 ⟂ K)`, `Pz = xz(ln(sir + 0.001))` (before 2018, `xz(PSI)`), `Sz = xz(ln(fm_42 + 0.00001))`. `agree` = the smallest of the three when all are positive, the largest when all are negative, and 0 otherwise. `raw = −agree`.
- **Variants:** two-way (flow and stress) on one definition for 2012-2023; the mean of the three times an all-same-sign flag.
- **Predictions:** positive, and with a better ratio of return to risk than any of the three alone. Doubt it if agreement is so rare that the score is mostly zero in half L.
- **Closest known factor / old idea:** `dx_svr_slow`, `dx_si_dtc`, `dx_ftd_constraint`, each tested alone.
- **Priority:** B.

#### SH79 · `flow_in_constrained_names` — short flow says more where shorting is costly
- **Thesis:** When shorting is expensive or hard, only sellers with strong information bother. So the same abnormal short flow should predict more in constrained stocks.
- **Origin:** Diamond & Verrecchia (1987) (from memory); the brief's question.
- **Type · horizon:** drift · weeks
- **Inputs:** `SV`, `TV`; `CI`.
- **Construction:** `raw = −M_10(a) · (xr(CI) + 1)`: the weight runs from 0.5 in the least constrained stock to 1.5 in the most.
- **Variants:** windows 5, 10, 21; `CI` from fails only; size half as the constraint proxy; `Z_63(dsv)` in place of `a`.
- **Predictions:** positive, and the plain `−M_10(a)` should earn at least 1.5 times as much in the top third of `CI` as in the bottom third. Doubt it if flow says *less* in constrained stocks (possible if the only sellers left there are market makers, who are exempt from the locate rule).
- **Closest known factor / old idea:** `dx_short_into_weakness`, `dx_svr_ex_retail`; neither was split by constraint.
- **Priority:** A.

#### SH80 · `float_expansion_x_constraint` — new shares in a stock that was hard to short
- **Thesis:** A large rise in shares outstanding (an offering, a conversion, shares issued in a deal) adds to what can be lent. In a stock that was hard to short, that loosens the constraint, and the pessimists arrive.
- **Origin:** adapted from Ofek & Richardson (2003) (checked).
- **Type · horizon:** event · 1-3 months
- **Inputs:** point-in-time share counts (from the card's section 6); `CI`.
- **Construction:** event when the share count known at *d* is at least 10% above the count known 63 sessions earlier (split-adjusted). `raw = −(xr(CI at d−63) + 0.5) · max(1 − age/42, 0)`; 0 without an event.
- **Variants:** thresholds 5%, 10%, 20%; all stocks (no constraint weight), which is close to the known issuance effect and is only for comparison.
- **Predictions:** positive, and larger in constrained stocks than in the rest. EDGAR share counts arrive with a reporting lag, so the event is dated late; that weakens it. This block leans on a fundamental input and could move to the cross-source agent.
- **Closest known factor / old idea:** net issuance. The constraint weight is the addition.
- **Priority:** C.

#### SH81 · `young_stock_short_ramp` — a recently listed stock that has become shortable
- **Thesis:** Early in a stock's listed life there is little to borrow: insiders are locked up and few institutions hold it. Shorting is constrained and the price is set by optimists. When short flow ramps up against the stock's own first weeks, the constraint has eased and the correction begins.
- **Origin:** adapted from Ofek & Richardson (2003) (checked) and the IPO lock-up literature (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** first bar date; `SV`, `sh`; fails.
- **Construction:** a stock is young when its first bar is 60-400 sessions before *d*. `ramp = ln(M_21(sto) /` the mean of `sto` over its sessions 10-60`)`. `raw = −xz(ramp)` computed among young stocks only; NaN for the rest.
- **Variants:** ages 60-250; a calendar form (`−1` on sessions 115-135 after the first bar, around a 180-day lock-up); `ramp` on `svr` in place of `sto`.
- **Predictions:** positive (a ramp is followed by lower returns) among young stocks. Doubt it if the ramp only tracks total turnover.
- **Closest known factor / old idea:** IPO-age effects in the price cluster. Short flow dates the easing of the constraint.
- **Priority:** B.

## I. Rule 201 and the calendar

#### SH82 · `ssr_lift_pentup` — the day the short-sale restriction lifts
- **Thesis:** When a stock trades 10% below the previous close, short sales may execute only above the best bid for the rest of that day and all of the next. Short sellers who were held back return when it lifts.
- **Origin:** new as a trade on the lift. The old `rule201_trigger` (in `fl_short.py`, not in this brief's table) bought on the trigger day from intraday lows; Barardehi, Bird, Karolyi & Ruchti (working paper; old catalogue) find no reversal when the restriction lifts, which is the case against this block.
- **Type · horizon:** event · days
- **Inputs:** daily `low` and close with `split_factor` and `dividend` (the reference close is adjusted as the exchanges do); `SX`, `SV`, `sh` for the trigger day.
- **Construction:** trigger on session *d* when `low_d ≤ 0.9 ×` the adjusted close of *d*−1. The restriction covers *d* and *t* = *d*+1, and lifts for *t*+1. `pent = 1 + min(SX_d / sh / 0.05%, 2)`: more exempt volume on the trigger day means more shorting carried on under the restriction. `raw = −pent` on *t* for triggered stocks; 0 for stocks whose low was 8-10% below (the near-miss control, scored 0 so the comparison is with them); NaN elsewhere.
- **Variants:** without the exempt-volume weight; hold 1, 2, 5 sessions; excluding stocks that trigger again on *t* (15:30 low of *t* at least 10% below the close of *d*), where the restriction rolls on.
- **Predictions:** positive (triggered stocks underperform near-misses once shorting is free again). Doubt it, and expect to, if the working paper's "no reversal" holds here.
- **Closest known factor / old idea:** one-day reversal after large falls; the old `rule201_trigger`.
- **Priority:** B.

#### SH83 · `short_through_exdiv` — shorts who stay short through the ex-dividend date
- **Thesis:** A short open over the ex-date pays the dividend and risks a recall. Shorts who keep selling into the ex-date anyway are convinced. The old test bet on covering before the ex-date and lost consistently, which is at least consistent with informed shorts not covering.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `dividend` on the ex-date bar (known on the ex-date itself; no declaration dates are used); `SV`, `TV`.
- **Construction:** ex-date *e* with `dividend / close_{e−1} ≥ 0.4%`. `A_pre` = the mean of `a` over *e*−5 … *e*−1. `raw = −A_pre · min(yield / 1%, 3) · max(1 − age/10, 0)` from *e*; 0 otherwise.
- **Variants:** hold 5, 10, 21; yield thresholds 0.4%, 1%; special dividends (yield ≥ 3%) alone.
- **Predictions:** positive. Doubt it if shorting before ex-dates says no more than shorting on other days.
- **Closest known factor / old idea:** `dx_short_exdiv_cover` (−0.18, median −0.61). Different mechanism, and positioned after the ex-date, not before.
- **Priority:** C.

#### SH84 · `weekday_shorted_names` — the old weekend result, the other way round
- **Thesis:** The old test predicted that heavily shorted stocks rise into Friday and fall into Monday (shorts covering before the weekend). The opposite happened, consistently, across all six variants. One explanation: these are stocks retail investors trade; attention builds over the weekend and brings buying on Monday, while new shorts are opened on Fridays. The sign here is taken from the old result; the test is whether it holds on names and years the old test did not see.
- **Origin:** the old `dx_short_weekend` reversed. The original prediction was Chen & Singal (2003), JF (old catalogue). Birru (2018), JFE (checked) predicts speculative stocks do well on Fridays and badly on Mondays, so this goes against the literature.
- **Type · horizon:** event · days
- **Inputs:** `SV`, `TV`, bars; the calendar.
- **Construction:** `Pz = xr(Q_63 ⟂ K)` (high = heavily shorted). On the session before a week's last session: `raw = −Pz`. On a week's last session: `raw = +Pz`. Other sessions: 0.
- **Variants:** `Pz` from `M_63(dsv)` (directional) and from `M_63(fac)` (facilitation) separately, which says whose pattern it is; windows 32, 63, 126; sessions before market holidays treated as week-ends.
- **Predictions:** positive on both legs, in 2020-2023 and in half S as well as in the old sample. If the facilitation variant carries it, the retail story stands; if the directional one does, it is the shorts' own timing. Doubt it if it disappears outside the top 1,000 in 2012-2019.
- **Closest known factor / old idea:** `dx_short_weekend` (−1.45, median −1.47); weekday seasonality in the price cluster, which should be controlled for.
- **Priority:** B. An unusually consistent old result, but the mechanism is a guess.

#### SH85 · `friday_short_flow` — shorts opened before a weekend
- **Thesis:** A short opened on the last session of the week has to be carried through two days of news with no chance to trade. Market makers flatten before the weekend; whoever stays short means it. Abnormal shorting on week-ending sessions should say more than on other days.
- **Origin:** new.
- **Type · horizon:** drift · days
- **Inputs:** `SV`, `TV`; the calendar.
- **Construction:** `a_F` = the value of `a` on the most recent week-ending session. `raw = −a_F` on each session of the following week.
- **Variants:** the same with `a` from the most recent Wednesday (the control); a weighted `M_5(a)` with triple weight on the week-ending session; sessions before holidays.
- **Predictions:** positive, and larger than the Wednesday control. Doubt it if the two are equal.
- **Closest known factor / old idea:** SH9.
- **Priority:** C.

#### SH86 · `opex_week_short_unwind` — shorting in option-expiry week that is only a hedge
- **Thesis:** In the week before monthly expiry, dealers hedge customers' options with stock. Customer put buying makes dealers sell stock short, and those hedges are lifted at expiry. Abnormal shorting in expiry week is partly hedging, and its price pressure reverses the week after.
- **Origin:** new. We have no options data, so "likely to have active options" is proxied by size.
- **Type · horizon:** reversal · days
- **Inputs:** `SV`, `TV`; the calendar (third Friday); universe rank and price.
- **Construction:** `A_opex` = the mean of `a` over the 5 sessions ending on the monthly expiry Friday. For stocks in half L with `P ≥ $10`: `raw = +A_opex` on the 5 sessions after expiry; 0 at other times and for other stocks.
- **Variants:** quarterly expiries only; the last 3 sessions of expiry week; the same measure taken in non-expiry weeks as the control (expected sign: the opposite).
- **Predictions:** positive in the week after expiry, against a negative control. Doubt it if expiry weeks look like any other week.
- **Closest known factor / old idea:** expiry-week effects in the price cluster.
- **Priority:** C.

#### SH87 · `year_end_short_covering` — tax timing by short sellers
- **Thesis:** A short seller with a gain owes tax when the position is closed, so closes in January, not December. One with a loss closes in December to realise it. So heavily shorted stocks where shorts are losing get buying in December, and heavily shorted stocks where shorts are winning get it in early January.
- **Origin:** new; the mirror image of tax-loss selling by holders.
- **Type · horizon:** event · weeks
- **Inputs:** `SHT`; `G` of SH23 computed over 252 sessions with no decay; the calendar.
- **Construction:** `Gz = xz(G)`. In December sessions: `raw = (xr(SHT) + 0.5) · max(−Gz, 0)`. In the first 10 sessions of January: `raw = (xr(SHT) + 0.5) · max(Gz, 0)`. 0 at other times.
- **Variants:** the last 10 sessions of December only; the first 5 of January; SHT-flow and SHT-pos.
- **Predictions:** positive in both windows. Twelve year-ends is a thin sample. Doubt it if the January leg is no more than the usual January bounce of losers (control for `RR_252`).
- **Closest known factor / old idea:** January reversal and tax-loss selling in the price cluster.
- **Priority:** C.

## J. Where off-exchange volume trades: ATS and wholesalers [short history: 2022-2023]

*Every block here is **[short history: 2022-2023]**: two in-sample years, and data that is `known` 3-5 weeks after the week it describes. These are slow characteristics at best, and none can be rated above C on two years.*

**Definitions for this section.** Per stock and week: `A_sh`, `A_tr`, `A_not` = shares, trades and notional for `venue = ATS`; `O_sh`, `O_tr`, `O_not` the same for `venue = OTC`. `V_w` and `dv_w` = consolidated share and dollar volume over the week's sessions (from `week_start`). `ats_share = A_sh / V_w`; `otc_share = O_sh / V_w`; `ats_tsz = A_not / A_tr`; `otc_tsz = O_not / O_tr`; `ats_px = A_not / A_sh`; `otc_px = O_not / O_sh`; `vwap_w = dv_w / V_w`. A week with a split inside it is NaN. Each quantity is the mean of the last 4 known weeks unless a block says otherwise, carried to the next known week and for at most 10 sessions after that.

#### SH88 · `otc_share_retail_intensity` — the wholesaler share of volume
- **Thesis:** The non-ATS off-exchange share is where retail orders are filled. A stock with a high or rising wholesaler share is a retail favourite, and those tend to be overpriced.
- **Origin:** adapted from Barber & Odean (2008) and Kumar (2009) (both from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** ATS table (`venue = OTC`), `known`; bars. **[short history: 2022-2023]**
- **Construction:** `raw = −(logit(otc_share) ⟂ {ln P, ln M_63(dv), ln σ})`.
- **Variants:** the surge (the last 4 known weeks minus the 12 before); `O_tr` per share outstanding (retail trade count).
- **Predictions:** positive (a high wholesaler share, lower returns); stronger in half S. Doubt it if it is the same as SH30 on these two years, which would mean the daily `offx` already carries it.
- **Closest known factor / old idea:** SH30 uses the whole off-exchange share from 2009. This separates wholesalers from dark pools.
- **Priority:** C.

#### SH89 · `ats_share_shift` — volume moving from wholesalers to dark pools
- **Thesis:** When a stock's off-exchange volume shifts from wholesalers towards dark pools, institutions have become more active in it. Institutional trading runs for weeks in one direction, so the shift, signed by the price move, should continue.
- **Origin:** adapted from the venue pecking order of Menkveld, Yueshen & Zhu (2017), JFE (checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** ATS table, `known`; returns over the same weeks. **[short history: 2022-2023]**
- **Construction:** `mix = A_sh / (A_sh + O_sh)`. `shift` = the mean `mix` of the last 4 known weeks minus that of the 12 before. `ret4` = the sum of `rr` over those 4 weeks, over σ·√20. `raw = xz(shift) · ret4`.
- **Variants:** unsigned `shift` as a conditioner; 2 and 8-week windows.
- **Predictions:** positive (an institutional shift with a rising price continues). Doubt it on principle: the data is a month old when it arrives.
- **Closest known factor / old idea:** momentum; the venue shift is the conditioner.
- **Priority:** C.

#### SH90 · `ats_trade_size_blocks` — larger trades in dark pools
- **Thesis:** A rise in the average dark-pool trade size means block-sized institutional orders are being worked. Signed by the price move over the same weeks, it marks institutional accumulation or distribution.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** ATS table, `known`; returns. **[short history: 2022-2023]**
- **Construction:** `Δ = ln(ats_tsz`, last 4 known weeks`) − ln(ats_tsz`, the 12 before`)`. `raw = xz(Δ) · ret4` (as SH89).
- **Variants:** trade size in shares; unsigned `Δ` as a conditioner.
- **Predictions:** positive. Doubt it if average dark-pool trade size barely moves from week to week.
- **Closest known factor / old idea:** block-trade and large-trade signals from the intraday cluster.
- **Priority:** C.

#### SH91 · `otc_trade_size_retail_influx` — more and smaller wholesaler trades
- **Thesis:** A jump in the number of wholesaler trades with a fall in their average size is a wave of small retail orders. When it comes with a rising price it is a retail frenzy, and it fades.
- **Origin:** adapted from Barber & Odean (2008) (from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** ATS table (`venue = OTC`), `known`; `sh`; returns. **[short history: 2022-2023]**
- **Construction:** `inflow = xz(Δ ln(O_tr / sh)) − xz(Δ ln(otc_tsz))`, each change being the last 4 known weeks against the 12 before. `raw = −inflow · max(ret4, 0)`.
- **Variants:** unsigned `−inflow`; the dip side `+inflow · max(−ret4, 0)`.
- **Predictions:** positive. Doubt it if the frenzy is still running when the data arrives.
- **Closest known factor / old idea:** SH31 (daily, from 2012). This has the trade counts SH31 lacks.
- **Priority:** C.

#### SH92 · `venue_price_vs_vwap` — did each venue trade at the week's highs or lows?
- **Thesis:** The table gives shares and notional per venue, and so an average price per venue. If wholesaler volume traded above the week's VWAP, retail traded most when the price was high: chasing. Below it: dip buying. The same reading for dark pools says when institutions were most active.
- **Origin:** new; it uses a by-product of how the data is reported.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** ATS table, `known`; `dv_w`, `V_w`. **[short history: 2022-2023]**
- **Construction:** `g_O = ln(otc_px / vwap_w)` and `g_A = ln(ats_px / vwap_w)`, each summed over the last 4 known weeks and divided by σ. `raw = −xz(g_O)`.
- **Variants:** `+xz(g_A)` (dark pools active at the highs = institutions buying strength); `xz(g_A) − xz(g_O)`.
- **Predictions:** positive (stocks where retail traded at the highs underperform). Doubt it if `g` is noise: check that it is persistent from month to month before reading returns.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### SH93 · `svr_net_of_wholesaler_share` — the short-flow level with the true wholesaler share removed
- **Thesis:** SH1 removes venue effects with proxies. For 2022-2023 the actual wholesaler and dark-pool shares exist. If controlling for them improves the level signal, the proxies are missing something, and that tells us how much of the 2012-2021 result to trust.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SV`, `TV`, bars; ATS table, `known`. **[short history: 2022-2023]**
- **Construction:** `raw = −(Q_63 ⟂ {K, logit(otc_share), logit(ats_share)})`, with the two shares as means of the last 8 known weeks.
- **Variants:** the wholesaler share only; the 21-session `Q`.
- **Predictions:** positive, and compared with SH1 on the same two years. Its use is as a check on SH1 and SH26 more than as an alpha.
- **Closest known factor / old idea:** `dx_svr_slow` (controlled for the tick-based TRF share).
- **Priority:** C.

## Conditioners

*No sign is predicted for these alone. Each is a state variable that should change how well other signals work, and an input to the later machine-learning model. SHC6-SHC9 and SHC15 are one value per session for the whole market (SHC9 is a calendar flag); the rest are per stock. All use data to d = t−1 and rows with `known ≤ t`.*

*Four quantities defined in alpha blocks should also be exported as conditioners, unchanged: `β₁` of SH16 (does the stock's shorting chase falls?), `|ρ|` of SH55 (how much of its short flow sticks), `hp` of SH56 (how long positions are held) and `skill` of SH24 (how right its short flow has been).*

#### SHC1 · `constraint_gate` — how hard the stock is to short
- **Thesis:** Overpricing can only persist where selling it short is hard. So anomalies that work through their short leg should work mainly in constrained stocks.
- **Origin:** Miller (1977); Stambaugh, Yu & Yuan (2015), JF (checked: the negative volatility-return relation is among overpriced stocks, more so where shorting is harder); Nagel (2005), JFE (from memory).
- **Inputs:** `CI` of SH77.
- **Construction:** `xr(CI)`; also its fails-only version (one definition for 2012-2023), and the flag `xr(CI) ≥ 0.3`.
- **Variants:** each component of `CI` alone.
- **Strengthens / weakens:** strengthens the short legs of lottery (`max5`), idiosyncratic-volatility, loser-momentum, issuance and accrual signals, and drift after bad news; strengthens SH79. Says nothing for long legs. It also marks where a short position will be expensive to hold.
- **Closest known factor / old idea:** K7 in `docs/daily_ideas/market_relations.md`; `dx_ftd_constraint`.
- **Priority:** A.

#### SHC2 · `shortedness_crowding` — how heavily shorted the stock already is
- **Thesis:** A large existing short position changes how a stock responds to news: good news forces covering and overshoots; bad news is partly anticipated.
- **Origin:** Hong, Kubik & Fishman (2012) (checked); Hanson & Sunderam (2014), RFS (checked: short interest reveals how much arbitrage capital is in a strategy).
- **Inputs:** `SHT-flow` (2012-2023), `SHT-pos` (2018-2023).
- **Construction:** `xr(PSI)`; `xr(sir)`; `dtc` rank; the product `xr(sir) · xr(σ)` (squeeze risk).
- **Variants:** levels and 6-report changes.
- **Strengthens / weakens:** strengthens reversal after sharp rises (SH74) and after good earnings news; weakens momentum in losers (crash risk when shorts cover); weakens further gains from any short leg that is already crowded.
- **Closest known factor / old idea:** `dx_si_dtc`.
- **Priority:** A.

#### SHC3 · `svr_stability` — how stable the stock's short ratio usually is
- **Thesis:** A short ratio that barely moves is mechanical market making, and a departure from it is rare and meaningful. A ratio that swings daily is noise.
- **Origin:** new; a brief question.
- **Inputs:** `SV`, `TV`.
- **Construction:** the standard deviation of `q*` over 126 sessions; the first-order autocorrelation of `q*` over 126 sessions (persistent shocks suggest sellers scaling in over days).
- **Variants:** 63, 126, 252 sessions.
- **Strengthens / weakens:** low deviation strengthens every signal built on `a`; high autocorrelation strengthens SH6 and SH4.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### SHC4 · `retail_share_proxy` — how retail the stock's trading is
- **Thesis:** In retail-traded stocks, off-exchange short volume is mostly facilitation, attention effects are larger, and mispricing lasts longer.
- **Origin:** Boehmer, Jones, Zhang & Zhang (2021) (checked); new as a FINRA-only proxy.
- **Inputs:** `TV`, `V`, `dv`, `n`, `P`.
- **Construction:** `RI` of SH28; its parts `M_63(offx)`, `M_63(tsz)`, `ln P`; the 21-session change in `M_21(offx)`.
- **Variants:** from 2022, `otc_share` of section J **[short history: 2022-2023]**.
- **Strengthens / weakens:** flips or weakens fast short-flow signals (SH9, SH10); strengthens attention reversals, lottery signals and SH27; weakens slow-information drifts that need institutions to act.
- **Closest known factor / old idea:** the tick-based retail share in the intraday cluster.
- **Priority:** A.

#### SHC5 · `exempt_share_level` — how much of the stock's shorting is marked exempt
- **Thesis:** Short-exempt volume outside Rule 201 days is arbitrage, riskless-principal and VWAP facilitation: shorting with no view. Where it is a large part of a stock's short volume, short flow and short interest say less.
- **Origin:** new.
- **Inputs:** `SX`, `SV`; daily lows to drop trigger days. 2012 on.
- **Construction:** the mean of `xs` over the last 126 unrestricted sessions (as defined in SH34); its rank across stocks.
- **Variants:** 63, 252 sessions.
- **Strengthens / weakens:** weakens SH1, SH9, SH42 and the other flow and position signals.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### SHC6 · `mkt_short_flow_regime` — market-wide abnormal shorting
- **Thesis:** When shorting is abnormal across the whole market it is hedging and de-risking, single-stock flow is noise, and liquidity providers are paid more.
- **Origin:** new; the market-level reading of dark short volume is SqueezeMetrics (2018) (old catalogue).
- **Inputs:** `SV`, `TV`, `dv` for all members.
- **Construction:** (a) the cross-sectional median of `q` (before de-medianing) as a z-score against its own 252 sessions; (b) breadth, the share of members with `a > 1`; (c) the dollar-weighted short ratio of half L, `Σ SV·vwap / Σ TV·vwap`, against its 252-session history.
- **Variants:** 5-session means; the same for the ETF set of SH39.
- **Strengthens / weakens:** high readings strengthen reversal and residual-reversion signals and weaken fast short-flow signals; low readings do the opposite.
- **Closest known factor / old idea:** market-volatility gates in the price and macro clusters.
- **Priority:** B.

#### SHC7 · `short_crowding_comovement` — are the heavily shorted stocks moving as one?
- **Thesis:** When heavily shorted stocks start moving together more than their industries and betas explain, the same funds hold them and a forced unwind is more likely.
- **Origin:** adapted from Lou & Polk, "Comomentum" (from memory).
- **Inputs:** `SHT`; returns.
- **Construction:** the mean pairwise correlation of `rr` over 63 sessions among the top tenth by SHT, minus the same among a size-and-industry-matched set from the middle of the SHT ranking.
- **Variants:** 21, 63, 126 sessions; the bottom tenth as a second series.
- **Strengthens / weakens:** high readings weaken the short legs of crowded anomalies and of SH1 and SH42; strengthen SH72 and SH74.
- **Closest known factor / old idea:** crowding gates in the price cluster.
- **Priority:** B.

#### SHC8 · `short_factor_recent_return` — are short sellers winning or losing right now?
- **Thesis:** Short sellers who are losing cut positions; those who are winning add. The recent return of the shorted-minus-unshorted portfolio sets the state for every short-side signal.
- **Origin:** Richardson, Saffi & Sigurdsson (2017) (checked); Hanson & Sunderam (2014) (checked: arbitrage capital responds to past strategy returns).
- **Inputs:** `f` of SH72.
- **Construction:** `F5` and the 21-session equivalent `F21`; the 126-session drawdown of the cumulative factor (with the sign of a short seller's P&L).
- **Variants:** factor built on SHT-flow or SHT-pos.
- **Strengthens / weakens:** a large loss for shorts weakens all short-leg signals for days and strengthens squeeze signals; a run of gains strengthens the slow short-flow and short-interest signals.
- **Closest known factor / old idea:** factor-momentum states in the price cluster.
- **Priority:** B.

#### SHC9 · `calendar_noise_days` — days when short volume is mechanical
- **Thesis:** On index rebalances, option expiries and month-end and quarter-end sessions, a large share of short volume is hedging and facilitation of programme trades. Surprises on those days should count for less.
- **Origin:** new.
- **Inputs:** the calendar.
- **Construction:** flags for: the third Friday of each month; the third Fridays of March, June, September and December (quarterly index rebalances and expiries); the last Friday of June (Russell reconstitution); the last session of each month and quarter; the first two sessions of each month.
- **Variants:** a single "any of these" flag; the day before each.
- **Strengthens / weakens:** weakens every signal built on `a` from a flagged day (drop or down-weight those days in the windows); strengthens SH86.
- **Closest known factor / old idea:** calendar gates in the price cluster.
- **Priority:** B.

#### SHC10 · `short_data_staleness` — how old the slow data is
- **Thesis:** A short-interest figure is 10-14 days old when published and up to four weeks old before the next one. A fails figure is 2-10 weeks old. Signals from them should fade with age, and faster in volatile stocks.
- **Origin:** new.
- **Inputs:** `known` and `settlement_date` of the latest report and file.
- **Construction:** sessions since `k_j`; sessions since `s_j`; sessions since the newest visible fails date; each times σ.
- **Variants:** none.
- **Strengthens / weakens:** weakens all section E, F and G signals as age rises.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### SHC11 · `abs_short_surprise` — unusual short activity, either way
- **Thesis:** An unusual short ratio in either direction means the mix of traders in the stock has changed. That goes with news and with higher volatility ahead.
- **Origin:** new.
- **Inputs:** `SV`, `TV`.
- **Construction:** `M_5(|a|)`; the share of the last 10 sessions with `|a| > 2`.
- **Variants:** 1, 5, 21 sessions.
- **Strengthens / weakens:** strengthens event-drift signals and weakens plain reversal (the move is more likely information); predicts volatility, so useful for sizing.
- **Closest known factor / old idea:** abnormal-volume conditioners in the price cluster.
- **Priority:** B.

#### SHC12 · `industry_short_dispersion` — is shorting concentrated in one stock or spread across the industry?
- **Thesis:** When abnormal shorting is spread across an industry it is a sector view; when it is concentrated in a few names it is firm-specific. The two call for different signals.
- **Origin:** new; a brief question.
- **Inputs:** `SV`, `TV`, `sic2`.
- **Construction:** per industry and day: the mean of `M_21(a)` over its members (breadth of shorting) and their cross-sectional standard deviation (concentration). Each stock takes its industry's values.
- **Variants:** 5, 21, 63 sessions; dollar-weighted.
- **Strengthens / weakens:** high concentration strengthens SH35-SH37 and firm-specific signals in general; a high industry mean strengthens industry-level momentum and lead-lag signals in other clusters.
- **Closest known factor / old idea:** `dx_peer_short_flow` used the peer mean as a signal; here it is a state.
- **Priority:** B.

#### SHC13 · `fractional_volume_flag` — fractional shares in the FINRA file
- **Thesis:** Recent FINRA files carry fractional share volumes. A fractional part in a stock's off-exchange volume means retail fractional-share orders traded in it that day: a direct, if crude, sign of small-account retail presence.
- **Origin:** new; a by-product of how the file is produced.
- **Inputs:** `total_volume`, `short_volume` (Float64).
- **Construction:** the share of the last 63 sessions on which `TV` or `SV` is not a whole number. Before FINRA began reporting fractions the flag is NaN (the implementer should find the first date on which any symbol shows a fraction).
- **Variants:** 21, 63 sessions.
- **Strengthens / weakens:** as SHC4, for the recent years only.
- **Closest known factor / old idea:** none.
- **Priority:** C. It only says "present", not "how much".

#### SHC14 · `dark_share_weekly` — the dark-pool share of volume [short history: 2022-2023]
- **Thesis:** Uninformed institutional orders go to dark pools first; informed and urgent orders go to exchanges. A stock with a high dark-pool share has a different information environment.
- **Origin:** Menkveld, Yueshen & Zhu (2017) (checked); Zhu (2014), RFS (from memory).
- **Inputs:** ATS table, `known`.
- **Construction:** `ats_share` and `ats_share / (ats_share + otc_share)`, the mean of the last 8 known weeks.
- **Variants:** 4-week changes.
- **Strengthens / weakens:** a high dark share should strengthen SH1 and SH26 (more of the off-exchange short volume is institutional) and weaken attention signals.
- **Closest known factor / old idea:** SHC4.
- **Priority:** C.

#### SHC15 · `agg_short_interest_regime` — market-wide short interest [short history: 2018-2023]
- **Thesis:** When short interest is high across the market, short sellers collectively expect falls, and arbitrage capital on the short side is abundant.
- **Origin:** Rapach, Ringgenberg & Zhou (2016), JFE (from memory).
- **Inputs:** `short_interest`, `sh` for all members.
- **Construction:** the equal-weighted mean of `ln(sir + 0.001)` across members at each release, minus its mean over the previous 24 releases.
- **Variants:** value-weighted; the cross-sectional dispersion of `sir`.
- **Strengthens / weakens:** high readings weaken further gains on short legs and raise squeeze risk; low readings strengthen SH42-SH48.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C. One series, 144 points.

#### SHC16 · `ssr_active_flag` — is the Rule 201 restriction in force today?
- **Thesis:** While the restriction applies, short sellers can't hit bids. Short volume that day is distorted (more is marked exempt), and selling pressure is lighter than it would have been.
- **Origin:** Rule 201; Barardehi, Bird, Karolyi & Ruchti (working paper; old catalogue).
- **Inputs:** daily lows and closes; the 15:30 low of *t* where available.
- **Construction:** 1 when the trigger of SH82 fired on *d* (so the restriction covers *t*), or when the low of *t* by 15:30 is at least 10% below the close of *d*.
- **Variants:** the number of triggers in the last 21 sessions.
- **Strengthens / weakens:** strengthens one-day reversal buys of large losers; signals built on `a` should drop flagged days from their windows.
- **Closest known factor / old idea:** the old `rule201_trigger`.
- **Priority:** B.

#### SHC17 · `flow_position_disagreement` — do the three sources tell the same story?
- **Thesis:** When flow, positions and fails disagree about a stock, each is probably measuring something other than directional shorting there.
- **Origin:** new.
- **Inputs:** `Fz`, `Pz`, `Sz` of SH78.
- **Construction:** the standard deviation of the three z-scores; the flag "not all of the same sign".
- **Variants:** two-way (flow and fails) for 2012-2023.
- **Strengthens / weakens:** high disagreement weakens every signal in this catalogue for that stock.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### SHC18 · `basket_loading` — is the stock shorted as part of baskets?
- **Thesis:** A stock whose short ratio moves with the market's and its industry's is being shorted in baskets and hedges. Its short flow says little about it.
- **Origin:** new.
- **Inputs:** the loadings of SH35.
- **Construction:** the R² of the 126-session regression in SH35; the two loadings.
- **Variants:** 63, 252 sessions.
- **Strengthens / weakens:** a high R² weakens SH1, SH9 and SH26 for that stock and strengthens SH35.
- **Closest known factor / old idea:** none.
- **Priority:** B.

## Cross-source ideas

These need a source outside this card. One line each, for the cross-source agent.

1. **Short flow net of tick-based retail volume** (intraday trades): rebuild `dx_svr_ex_retail` on the top 2,000, and compare it with the tick-free SH26 name by name. Where they differ, which is right?
2. **Shorting around earnings** (earnings calendar): abnormal shorting on the announcement day and the two days after should split post-earnings drift (shorts read public news well: Engelberg, Reed & Ringgenberg 2012). The pre-announcement form was `dx_short_pre_ea` (0.19).
3. **Good earnings news in heavily shorted stocks overshoots** (earnings, short interest): Hong, Kubik & Fishman (2012). A positive surprise in a top-fifth `sir` stock is sold after the first few days.
4. **Short-interest surprise timed against the earnings date** (earnings): a surprise in the release just before earnings says more than one just after.
5. **Shorts against analysts** (analyst actions): abnormal shorting before a downgrade (Christophe, Ferri & Hsieh 2010, from memory); a stock upgraded while shorting rises.
6. **Shorts against insiders** (insider trades): insider selling with rising short interest; insider buying in a heavily shorted stock.
7. **Lendable supply** (institutional holdings): `dx_short_utilisation` (0.08) and `dx_arb_net_position` (−0.12) on six years; passive holders only as the supply; and N-PORT's securities-on-loan fields from 2019-10 as a direct, if partial, measure of shares actually lent.
8. **Shorting unexplained by fundamentals** (fundamentals): SH8 and SH44 with accruals, profitability, issuance and valuation added to the controls (Dechow, Hutton, Meulbroek & Sloan 2001, from memory).
9. **Convertible and equity offerings** (filings): the arbitrage shorting at issuance is a hedge; its price pressure reverses. SH34's exempt-share jump may date these.
10. **Stock-financed mergers** (filings, events): merger arbitrageurs short the acquirer; the pressure lifts at completion (Mitchell, Pulvino & Stafford 2004, from memory).
11. **Lock-up expiry dates** (filings): the exact dates for SH81.
12. **Proxy record dates** (filings): lenders recall shares to vote, the borrow tightens, and shorts cover just before the record date.
13. **Declared dividends** (dividends): SH83 with the declaration date, so the position can be opened before the ex-date.
14. **Shorting on news days** (news): `dx_short_news_day` (0.36), split by the sign of the news and by whether the shorting came before or after it.
15. **Short sellers and bad disclosures** (filing text, 8-K items): abnormal `PSI` or `sir` ahead of restatements, auditor changes and going-concern language (Karpoff & Lou 2010, from memory).
16. **Shorting along supply chains** (company links): abnormal shorting of a customer as a lead for its suppliers. The old `dx_peer_short_flow` used text peers and failed; economic links are a different graph.
17. **Index changes** (index events): short flow in the days around an addition or deletion is hedging and should be masked out of every signal built on `a`.
18. **Retail attention** (Wikipedia page views): SH31's off-exchange surge with a page-view surge as confirmation.
19. **Funding stress** (macro): SH72 and SHC8 conditioned on credit spreads and volatility indices.
20. **ETF holdings** (ETF data): SH39 and SH40 with true holdings weights in place of return betas.
21. **Dark-pool share around earnings** (earnings calendar, 2022-2023 only): a rise in the dark-pool share in the weeks before an announcement as a sign of institutional positioning. The data arrives 3-5 weeks late, so only the post-announcement drift can use it.

## Open questions and data we lack

**Things in the card or brief that were unclear or look inconsistent.**
- The brief says it "contains a table of agents"; it has none (there is one agent). No action needed.
- The card gives `total_volume` as a median 22-27% of consolidated volume; the docstring of `short_volume.py` says "roughly 30-50%". The card's figure is presumably the measured one.
- Does `short_volume` include `short_exempt_volume`? I assumed yes. `xs` in SH34, SH82 and SHC5 depends on it.
- The two missing fails files are described by calendar days (1-14 October 2019, 15-31 August 2023), but `ftd.py` says second-half files often start on the 15th. The mask should come from the file's own period, not from fixed days.
- For 2009-07 to 2020-11 the fails `known` date is a rule. A sensitivity run with `known` moved 10 sessions later would show whether any fails result depends on it.
- The old `rule201_trigger` idea is in `fl_short.py` but not in the brief's table of old ideas, and its result is not given. SH82 would be easier to place with it.
- When did FINRA begin reporting fractional volumes (SHC13)?
- The first short-interest report (settlement 2017-12-29) is `known` in January 2018, and the surprise `u_j` needs six earlier reports, so most section E and F signals start around April 2018, not January.
- The threshold lists hold 9-22 universe stocks a year. SH70 can only be an event study; the evaluator's Sharpe ratio will not mean much.

**Data that would make this cluster much stronger.**
- **Securities lending:** borrow fee, utilisation, lendable supply, recalls. Every constraint block here is a proxy for these.
- **Exchange short volume.** Cboe's exchanges publish daily short volume files free of charge; Nasdaq and NYSE sell theirs. Exchange shorts are reported to be more informative than off-exchange ones (Reed, Samadi & Sokobin 2020, JFQA; checked), so even the Cboe share would help, and the ratio of exchange to off-exchange shorting would be a new signal.
- **FINRA's monthly short-sale transaction files.** I recall FINRA posting, with about a month's delay, every off-exchange short sale with time, price and size. That would give trade size (retail against institutional shorts), time of day, and shorting into intraday weakness directly, for the slow signals at least. Worth confirming that the files exist and how far back they go.
- **Short interest before 2018.** The exchanges sold it; any archive (Nasdaq's site for Nasdaq-listed names, Compustat's supplemental short-interest file) would double the sample for sections E and F.
- **ATS history for 2014-2021** (needs a FINRA account) and **per-ATS rows**, which would separate block venues from broker pools.
- **Per-facility short volume.** Before 2018-08 the raw files are per facility (two TRFs and the ADF). Keeping them apart would give a venue split of short flow for 2009-2018 at no cost.
- **Options data:** put-call volume and implied borrow would tell hedging shorts from directional ones (SH86) and give a second constraint gauge.
- **Free float.** Short interest and fails over float, not shares outstanding, is what the literature uses for constrained names.
- **NYSE threshold lists after 2015**, or acceptance that SH61's rebuilt status replaces them.
- **Short interest as first published**, so that the 0.7% of revised rows carry no look-ahead.

## Second-pass log: first-pass theses removed or merged (42)

| # | First-pass thesis | What happened | Why |
|---|---|---|---|
| 1 | `sv_over_consolidated` (short volume over consolidated volume, level) | merged into SH1 (c) | same idea with another denominator |
| 2 | `svr_252_level` | merged into SH1 (a) | a lookback |
| 3 | `short_turnover_slow` (short volume per share, net of turnover) | merged into SH1 (c) and SH2 | after the turnover control it equals short volume over volume |
| 4 | `svr_explained_component` (the part of shorting explained by price traits) | removed; kept as a diagnostic in SH8 | plain known factors (volatility, lottery, momentum) |
| 5 | `svr_rank_change` | merged into SH9 | a variant of the surprise |
| 6 | `two_day_spike_collapse` | merged into SH6 | it is the burst part |
| 7 | `svr_firm_minus_industry` (cross-sectional industry demeaning) | removed | identical to SH9 once the evaluator removes industry; SH35 keeps the time-series form |
| 8 | `industry_short_flow_timing` | removed; kept as SHC12 | industry neutralisation removes it |
| 9 | `peer_short_flow_leadlag` | removed | repeat of `dx_peer_short_flow` (−0.11); its result is used in SH35 |
| 10 | `agg_short_flow_x_beta` | removed; kept as SHC6 | market timing, removed by beta neutralisation |
| 11 | `covering_from_low_short_volume` | removed | the data can't support it: short volume shows short sales being opened, never covering |
| 12 | `ftd_level_over_shares` | removed | exact repeat of `dx_ftd_constraint` |
| 13 | `ftd_end_of_file_balance` | merged into SH60 | one term of its score |
| 14 | `ftd_over_volume` | merged into SH63 | a variant denominator |
| 15 | `ftd_publication_attention` | merged into SH62 | every fails block is already dated from `known` |
| 16 | `ftd_fast_closeout` (buy-ins due 1-3 days after settlement) | removed | the file arrives weeks after those deadlines |
| 17 | `ftd_around_exdiv` | removed | same reason |
| 18 | `si_dtc_level` | removed; reference variant in SH50 | exact repeat of `dx_si_dtc` |
| 19 | `implied_covering` | removed; replaced by SH54 | repeat of `dx_implied_covering` |
| 20 | `si_publication_overnight_reaction` | merged into SH45 | a variant |
| 21 | `si_yoy_change` | merged into SH46 | a lookback |
| 22 | `si_near_capacity` | merged into SH47 | a variant |
| 23 | `svr_net_of_positions` (high flow with low short interest) | merged into SH56 (b) | the inverse of the holding period |
| 24 | `si_settlement_window_dressing` | removed | no mechanism: US short positions are not disclosed by holder |
| 25 | `si_listing_market_class` | removed | no thesis |
| 26 | `squeeze_risk_premium` | merged into SH69 and SHC2 | near-duplicate |
| 27 | `ssr_exempt_intensity` | merged into SH82 | its weight |
| 28 | `month_end_short_window_dressing` | removed; flag kept in SHC9 | no mechanism for shorts |
| 29 | `turn_of_month_short_flow` | moved to SHC9 | a noise flag, not a signal |
| 30 | `ats_tier_change_event` | removed | an index-membership event (another cluster); labels changed in 2023 |
| 31 | `venue_specific_svr` (short ratio by reporting facility) | removed; in open questions | the clean table sums the facilities |
| 32 | `short_utilisation` | moved to cross-source 7 | needs 13F holdings |
| 33 | `arb_net_position` | moved to cross-source 7 | needs 13F holdings |
| 34 | `shorting_around_earnings` | moved to cross-source 2-4 | needs the earnings calendar |
| 35 | `short_news_day` | moved to cross-source 14 | needs news; old idea |
| 36 | `convertible_arbitrage_short` | moved to cross-source 9 | needs filings |
| 37 | `merger_arb_acquirer_short` | moved to cross-source 10 | needs deal data |
| 38 | `proxy_record_date_recall` | moved to cross-source 12 | needs proxy filings |
| 39 | `exdiv_cover_declared` | removed; replaced by SH83 | exact repeat of `dx_short_exdiv_cover`; needs declaration dates |
| 40 | `short_weekend` as first signed | removed; reversed in SH84 | exact repeat of `dx_short_weekend` |
| 41 | `ats_share_around_earnings` | moved to cross-source 21 | needs the earnings calendar |
| 42 | `universe_rank_crossing_short_flow` | removed | no thesis specific to shorting |
