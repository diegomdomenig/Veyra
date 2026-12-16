# Alpha ideas: macro, rates and ETFs (MA)

*Ideation agent MA, round 2 (top 2,000, 2012-2023), prefix `MA`. Written 2026-12-16, before any data was seen, as if at the end of 2023. Inputs: the shared instructions, the macro data card and brief, and the code for exact fields and for what the old macro alphas did (`src/veyra/macro/*.py`, `src/veyra/research/alphas/dx/fl_calendar.py`, `fl_flow.py`, `_px_bars.py`, `src/veyra/research/exec1530.py`). No returns were analysed, no data file was opened, and no results were read other than the old results in the brief.*

**Paper references.** *Checked* means I found the paper's record or abstract by web search on 2026-12-16 (I did not read full texts). *From memory* means I did not check it.

## Summary

**70 theses** survived the second pass, plus **22 conditioners** (listed separately, no sign predicted). The first pass had 179 ideas; the appendix shows what happened to each group.

| Type | Days (1-5 sessions) | Weeks (1-4) | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Drift and slow reaction (exposure × shock) | 12 | 9 | 10 | 0 | 31 |
| Risk premium (exposure as a characteristic) | 2 | 0 | 4 | 5 | 11 |
| Event-driven (release days, FOMC) | 4 | 4 | 0 | 0 | 8 |
| Reversal and flow pressure | 5 | 2 | 0 | 0 | 7 |
| State × exposure (the price of a risk × the loading on it) | 0 | 0 | 5 | 2 | 7 |
| Momentum (factor trends passed through exposures) | 0 | 1 | 4 | 0 | 5 |
| Relative value | 1 | 0 | 0 | 0 | 1 |
| **Total** | **24** | **16** | **23** | **7** | **70** |

- Priority: 9 A, 39 B, 22 C. The A theses are MA4, MA15, MA16, MA21, MA25, MA26, MA31, MA56 and MA63.
- Conditioners: 22 (MAC1-MAC22): 11 A, 10 B, 1 C, ranked by usefulness to other signals.
- Sections: A exposure × shock (MA1-MA20), B release days and the FOMC (MA21-MA41), C exposures as characteristics and priced states (MA42-MA61), D ETFs as information (MA62-MA70).

## How this catalogue turns a common series into a difference between stocks

Five choices run through every block. They are stated once here.

1. **Exposures are estimated on residual returns.** The evaluator removes industry (2-digit SIC), 252-session beta, log 63-session volatility and log market cap from every score. So every stock-side exposure here is a beta of the stock's return *after* the market and its SIC2 industry (`e`, below), and most scores use the exposure *relative to the SIC2 median* (`Bw`). What is tested is therefore a within-industry difference, which the neutraliser leaves in place.
   - **2-digit SIC is coarse, and that helps.** Many macro-relevant splits sit inside one SIC2 code: exploration against oil services (13), pharma against chemicals and fertiliser (28), semiconductors against appliances (36), autos against aerospace (37), airlines against air freight (45), electric against gas utilities and merchant power (49), banks of different rate sensitivity (60), life against property insurers (63), staffing against software (73). A lot of what looks like an "industry" macro bet survives SIC2 neutralisation.
2. **"Implied minus actual" is not used raw.** A gap `β·F − own return` is dominated by the own-return term, so it is mostly short-term reversal under another name (this applies to old `dx_release_window_catchup`). Here the tested object is the implied move itself, `IMP = β·F`, and its part orthogonal to the stock's own move, `IMP⟂`. If `IMP⟂` predicts returns, the stock is reacting late to the factor; plain reversal cannot explain it.
3. **Four timing classes**, marked in each block:
   - **[C]** closes (ETF bars, FRED `close` series, Cboe): the last usable value is for session *t*−1.
   - **[O]** the open of session *t*: an ETF's or stock's overnight return is known from 09:30 on *t*, well before 15:30. **This is the main new tool.** The overnight ETF return holds the market's reaction to every 08:30 release and to the Asian and European sessions, and it is legitimately known at 15:30. The old ideas used the same-day close instead and are now lagged a session.
   - **[1530]** the 15:30 price (`last_1530`): checked for SPY, TLT, HYG, GLD, USO and XLE only; for stocks it needs the tick summaries.
   - **[R]** releases through `asof` (strict vintages); a release before 15:30 is usable the same day.
4. **Few events.** Release-day and FOMC ideas rest on 97-150 dates. Guards used throughout: shocks are winsorised at ±3 of their own trailing standard deviations; unscheduled FOMC statements are excluded from anything positioned in advance; each event thesis should be reported with and without 2020-03 and with and without 2022; and a thesis that works for only one release type is treated as doubtful.
5. **Regimes.** The fed funds floor (to 2015-12 and 2020-03 to 2022-03), the sign of the stock-bond correlation, and the 2021-2023 inflation and hiking cycle change several relations. Blocks say where the sign is assumed constant and where it is not.

## Shared definitions

Every block uses these. They are written so that an implementer needs nothing else.

**Time.**
- `t` is the score day: computed at 15:30 on *t*, traded into the close of *t*, earning from the close of *t* onwards. `d = t−1` is the last completed session. Unless a block is marked [O], [1530] or [R], nothing from session *t* is used.
- "Hold *h*": an event score is placed on its row and carried forward for the next *h*−1 rows. On all other rows the score is 0 for universe members (the alpha is flat), NaN for non-members.

**Stock returns.**
- `x = ln(1 + ret)`, NaN where the bar is missing or `ret_suspect`. Never forward-filled. `x_on`, `x_id` are the same from `r_on`, `r_id`.
- `U` = `primary & member`. `mkt` = equal-weighted mean of `x` over `U`. `ind_i` = equal-weighted mean of `x` over the other `U` members of *i*'s `sic2` (at least 5 others, otherwise `mkt`).
- `e_i[s] = x_i[s] − b_i·mkt[s] − c_i·(ind_i[s] − mkt[s])`, with `(b_i, c_i)` from a 252-session OLS ending at *s*−1 (at least 120 observations). Out of sample by construction.
- `e_on_i[t]`: the same with overnight returns of the stock, market and industry and the same coefficients. `e_1530_i[t]`: the same from the close of *d* to `last_1530` on *t* (stocks with tick summaries only).
- `σe_i` = 63-session standard deviation of `e_i`.
- Half L = universe ranks 1-1,000; half S = ranks 1,001-2,000.

**Factor series** (one value per session). ETFs are selected by `security_id`, never by ticker. `g_X[s]` = log total return of ETF X on session *s*; `g_X^on[t]` = its overnight part (previous close to open, dividends included); `g_X^1530[t]` = `g_X^on[t] + ln(last_1530/open)`. FRED and Cboe series are read with `asof` on the score date, so a value for day *s* is used from *s*+1.

| Tag | Definition | Timing classes |
|---|---|---|
| `DUR` | `g_TLT` (bond return; positive = long yields fall) | C, O, 1530 |
| `LVL` | change in `DGS10`, basis points | C |
| `SHT` | change in `DGS2`, bp | C |
| `SLP` | change in `DGS10 − DGS2`, bp (variant `DGS10 − DGS3MO`) | C |
| `REAL` | change in `DFII10`, bp | C |
| `BE` | change in `T10YIE`, bp | C |
| `CRD` | `g_HYG − g_IEF` (variant: minus the change in `BAA10Y`) | C, O; 1530 for HYG alone |
| `OIL` | `g_USO` (variant: log change of `DCOILWTICO`) | C, O, 1530 |
| `GAS` | `g_UNG` (variant: log change of `DHHNGSP`) | C, O |
| `GLD` | `g_GLD` | C, O, 1530 |
| `USD` | `g_UUP` (variant: `−g_FXE`) | C, O (no 15:30 price) |
| `VOL` | log change of VIX (Cboe close); tradable variant `g_VXX` (the two VXX securities spliced by `security_id`; VIXY as a check) | C; O for VXX |
| `CYC` | `(g_XLI + g_XLY + g_XLB)/3 − (g_XLP + g_XLU + g_XLV)/3` (the old code used `g_XLI − g_XLP`) | C, O |
| Countries | `g_EFA`, `g_EEM`, `g_EWJ`, `g_EWG`, `g_FXI`, `g_EWZ` | C, O |

- **Market-purged factor** `F⊥[s] = F[s] − a[s]·g_SPY[s]`, with `a[s]` the slope of F on `g_SPY` over the 252 sessions ending *s*−1. The same for overnight (`F^on⊥`, purged with `g_SPY^on`) and 15:30 versions. Every exposure and every shock below uses `F⊥` unless stated.
- A shock is winsorised at ±3 of its trailing 252-session standard deviation `σ_F`.

**The standard exposure** `B_i(F)`.
- Data: overlapping 5-session sums of `e_i` and of `F⊥` over the 504 sessions ending at the last session before the shock window (so a shock is never inside its own beta). At least 60% of the sums must be valid.
- `b_i` = OLS slope; `se_i` = its OLS standard error × √5 (for the overlap); `tB_i = b_i / se_i`.
- Shrinkage to the industry: `B_i = w_i·b_i + (1 − w_i)·m_ind`, where `m_ind` is the SIC2 median of `b` (at least 5 names, otherwise the universe median), `w_i = τ² / (τ² + se_i²)`, and `τ²` is the cross-sectional variance of `b` over `U` minus the mean of `se²`, floored at 10% of that variance.
- **Within-industry exposure:** `Bw_i = B_i − m_ind`.
- Variants named in blocks: `[D]` daily data with one lag (the sum of the lag-0 and lag-1 slopes, 252 sessions); `[756]` a three-year window; `[joint]` one ridge regression on several factors at once (penalty 0.1 × the mean diagonal of X′X).
- **Event exposure** `B_i^R`: the slope of `e_i` on the shock over the last N events of type R only (N = 36 for monthly releases, 24 for FOMC), shrunk the same way.

**The standard signals.**
- `IMP_i(F; k)[t] = Bw_i(F) · Σ F⊥[s]` over the *k* sessions *d*−*k*+1 … *d*: the move the stock's exposure implies.
- `OWN_i(k)[t] = Σ e_i[s]` over the same sessions.
- `IMP⟂` = the residual of a cross-sectional OLS of `IMP` on `OWN` and a constant over `U` that day.
- Open and 15:30 forms: `IMP^on_i(F)[t] = Bw_i(F)·F^on⊥[t]`, made orthogonal to `e_on_i[t]`; `IMP^1530` likewise with `F^1530⊥[t]` and `e_1530_i[t]`.
- `LAGF_i(F)[t]`, the **lag-beta forecast**, fitted with matched lags: regress `e_i[s]` on `F⊥[s−2]`, `F⊥[s−3]` and `Σ F⊥[s−4 … s−6]` over the 504 sessions ending at *d*; shrink each coefficient to its SIC2 median as above; the forecast for the return earned after the close of *t* is `c1·F⊥[d] + c2·F⊥[d−1] + c3·Σ F⊥[d−4 … d−2]`.

**Events.**
- `REL(R)`: the headline dates of release R. Rule: for the release's main series (payrolls `PAYEMS`, CPI `CPIAUCSL`, PPI `PPIFIS` or `PPIACO` before its first vintage, retail sales `RSAFS`, industrial production `INDPRO`, housing starts `HOUST`, new home sales `HSN1F`, durable goods `DGORDER`, GDP `A191RL1Q225SBEA`, claims `ICSA`), take the `realtime_start` of the first non-backfill vintage of each observation period. One date per period; FRED's extra publication rows are ignored. Check against `releases.parquet`.
- `FOMC`: rows of `fomc.parquet` with `type == "meeting"` and a non-null `statement_date`, excluding the dates in `calendar.UNSCHEDULED_TIMES`. Schedules are public months ahead, so a position may be taken before them.
- **A-days** = `FOMC ∪ REL(payrolls) ∪ REL(CPI)`. The **eve** of an event is the session before it; a score on the eve earns the event day's close-to-close return.
- **Statistical surprise** `SURP_R` of a release: the first print of the release's transformed value *y* (monthly percentage change, or the change in thousands for payrolls, or the level for claims and survey indexes) minus the mean of the last 3 values of *y* (4 for weekly series) as they stood in the vintage known on the previous session; divided by the standard deviation of the last 36 such surprises (expanding, at least 24).
- **Market surprise** of an 08:30 release: `g_TLT^on⊥[t]` and `g_SPY^on[t]` on the release morning [O].

**Cross-section and output.**
- `xr(v)` = rank across `U` on day *t*, mapped to [−0.5, +0.5]. `z(v)` = cross-sectional z-score after winsorising at the 1st and 99th percentiles. `zt(v)` = a time-series z-score of a market-level series against its own trailing window (window given in the block), clipped at ±3.
- Unless a block says otherwise the final score is `xr(raw)`; NaN means no position; high score = expected to outperform.
- In **Predictions**, "positive" means the score *as built* should be followed by higher returns.
- In **Closest known factor / old idea**, numbers in brackets are the old best gross Sharpe ratios from the brief (top 1,000, 2012-2019). Five of them (`dx_geo_segment_mom`, `dx_macro_shock_diffusion`, `dx_credit_to_equity`, `dx_inflation_beta_signed`, `dx_release_window_catchup`) used the same-day ETF close and overstate what is possible at 15:30.

---

## A. Exposure × shock: who reacts late to a macro move

The old library tested this once, as an average of five factors with daily betas and the same-day close (`dx_macro_shock_diffusion`, 0.38). The theses here separate the factors, estimate exposures on residual returns with shrinkage, test the implied move net of the stock's own move, and use the open or the 15:30 price where the shock is from today.

#### MA1 · `rate_level_diffusion` — late reaction to a move in long yields
- **Thesis:** Stocks in one industry differ in how they respond to long yields (funding mix, how far out their cash flows lie, who their customers are). After the 10-year yield moves, the more exposed stock should move by its exposure times the shock. Investors who follow the stock and not the bond market complete that move over several days.
- **Origin:** new construction of a known mechanism (slow diffusion of information across markets: Hong, Torous & Valkanov 2007, from memory).
- **Type · horizon:** drift · days
- **Inputs:** `DGS10` [C] (the change for day *d* is known at *t*); TLT bars [C], open [O] and `last_1530` [1530]; stock returns to *d*.
- **Construction:** `Bw_i(LVL)`; score = `xr(IMP⟂(LVL; 3))`. `LVL` is in basis points, positive when yields rise, so a positive `IMP` means the stock should have risen.
- **Variants:** k ∈ {1, 3, 5}; plain `IMP` (not orthogonalised), as the benchmark; `DUR` in place of `LVL`, including `IMP^1530(DUR)` from today's TLT move to 15:30; only names with `|tB| > 1.5`. I expect the 15:30 form with k = 1 to be strongest, in half S.
- **Predictions:** positive; stronger in half S, in SIC2 49 and 60-63, and for high `|tB|`; similar in floor and non-floor years (long yields moved throughout). Doubt it if only the plain `IMP` works (then it is reversal or an industry leak), or if the sign differs between k = 1 and k = 5.
- **Closest known factor / old idea:** `dx_macro_shock_diffusion` (0.38). Different: one factor, weekly shrunk betas on residual returns, within industry, orthogonal to the own move, a 15:30 form.
- **Priority:** B. Clean and cheap, but the old average of factors was weak.

#### MA2 · `curve_slope_diffusion` — late reaction to curve steepening and flattening
- **Thesis:** The slope of the curve and the short rate drive lenders' margins, insurers' reinvestment yields and brokers' income on client cash. Within financials, stocks differ a lot in slope exposure. Margin expectations are revised over weeks, so the price reaction to a slope move completes late.
- **Origin:** new; bank rate sensitivity as in Flannery & James (1984, from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `DGS2`, `DGS10`, `DGS3MO` [C].
- **Construction:** `[joint]` exposures on `LVL` and `SLP`. Score = `xr(IMP⟂(SLP; 10))` over `U`.
- **Variants:** k ∈ {3, 5, 10, 21}; `SHT` in place of `SLP`; the 3-month slope; curvature `2·DGS5 − DGS2 − DGS10`; the first three principal components of daily changes in `DGS2`, `DGS5`, `DGS10`, `DGS30` (756 sessions) in place of `LVL` and `SLP`; a version ranked only within SIC2 60-67 (others NaN). I expect k = 10 within financials to be strongest.
- **Predictions:** positive; stronger in SIC2 60-63 and for small banks (half S); stronger in 2016-2019 and 2022-2023 than in the floor years, when `DGS2` hardly moved. Doubt it if it works only in the all-stock version and not within financials.
- **Closest known factor / old idea:** none for the slope; MA1 for the level.
- **Priority:** B. Real within-industry dispersion in exposure; fewer names.

#### MA3 · `real_vs_breakeven_split` — which half of a yield move do stocks under-react to
- **Thesis:** A nominal yield move is a real-yield move plus a breakeven move. The real part is a discount-rate shock and should hit long-duration stocks. The breakeven part is noisier (oil, TIPS liquidity). If investors treat both alike, stocks continue after real-yield-implied moves and stall or reverse after breakeven-implied ones.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `DFII10`, `T10YIE` [C] (backfilled market closes before 2014; fine with `known_est`).
- **Construction:** `[joint]` exposures on `REAL` and `BE`. Main score = `xr(IMP⟂(REAL; 5))`. Second score, reported separately = `xr(IMP⟂(BE; 5))`.
- **Variants:** k ∈ {3, 5, 10}; `BE` also purged of `OIL` (the breakeven move that oil does not explain: closer to real inflation news); 5-year series (`DFII5`, `T5YIE`); combined `xr(IMP⟂(REAL)) − 0.5·xr(IMP⟂(BE))`.
- **Predictions:** `REAL` score positive; `BE` score near zero or negative; both stronger in 2022-2023 when real yields drove equities. Doubt it if the `REAL` and `LVL` scores are indistinguishable (correlation above 0.9 and equal performance).
- **Closest known factor / old idea:** `dx_inflation_beta_signed` (−0.60) was a premium on breakeven beta signed by regime; this is a short-horizon reaction split with no regime sign.
- **Priority:** B.

#### MA4 · `credit_leads_equity` — stocks follow the credit market late
- **Thesis:** Credit investors price default and funding risk before equity investors do. When credit moves by more or less than the equity market's move that day implies, the stocks whose residual returns load on credit should follow, and they do so with a delay.
- **Origin:** adapted from the credit-leads-equity evidence (Acharya & Johnson 2007 on CDS, from memory) and from old `dx_credit_to_equity`.
- **Type · horizon:** drift · days
- **Inputs:** HYG, IEF, SPY bars [C], opens [O]; HYG, SPY, TLT `last_1530` [1530].
- **Construction:** `Bw_i(CRD)` on `CRD⊥`; score = `xr(IMP⟂(CRD; 3))`.
- **Variants:** k ∈ {1, 3, 5}; the open form; the 15:30 form with shock `g_HYG^1530 − a·g_SPY^1530 − c·g_TLT^1530` (a, c from a 252-session regression of HYG's daily return on SPY and TLT) and exposures on that same purged HYG return; the decompression factor `g_HYG − g_LQD`; minus the change in `BAA10Y` (slower, FRED); un-demeaned `B_i`. I expect the 15:30 form with k = 1 and the close form with k = 3 to be strongest.
- **Predictions:** positive; stronger in half S, after negative credit shocks, and when `BAA10Y` is above its trailing 504-session median. Doubt it if it exists only in 2020-03, or if it disappears when the shock is purged of `VOL` as well as SPY.
- **Closest known factor / old idea:** `dx_credit_to_equity` (0.65; same-day close; exposure × leverage from statements). Here the exposure is from returns alone, within industry, with 15:30 timing. The leverage interaction is cross-source idea 5.
- **Priority:** A. The old version worked with coarser betas, and HYG has a verified 15:30 price.

#### MA5 · `oil_shock_within_industry` — oil moves reach indirect users late
- **Thesis:** An oil move hits producers, service firms, refiners, airlines, chemical makers and shippers differently, often inside one SIC2 code. Energy specialists reprice at once; the second-order users and the small names are repriced by investors who notice later.
- **Origin:** new construction; oil and stock returns as in Driesprong, Jacobsen & Maat (2008, from memory).
- **Type · horizon:** drift · days
- **Inputs:** USO bars [C], open [O], `last_1530` [1530]; `DCOILWTICO` through `asof` as a check.
- **Construction:** `Bw_i(OIL)`; score = `xr(IMP⟂(OIL; 3))`.
- **Variants:** k ∈ {1, 3, 5, 10}; the 15:30 form; spot WTI in place of USO (it reaches FRED some days late); only shocks with `|OIL⊥| > 1.5σ_F`; un-demeaned `B` ranked within SIC2 13, 28, 29, 44, 45, 49 only. I expect k = 3 and the 15:30 form.
- **Predictions:** positive; stronger in half S and outside SIC2 13 (indirect exposures are noticed later); stronger after large shocks. Doubt it if the whole effect sits inside SIC2 13.
- **Closest known factor / old idea:** `dx_macro_shock_diffusion` (0.38), the slow-follower ideas (0.52-0.62).
- **Priority:** B.

#### MA6 · `natgas_and_oil_gas_ratio` — natural gas and the oil-to-gas ratio
- **Thesis:** Natural gas is a feedstock for fertiliser and chemicals, the fuel that sets the power price for merchant generators, and the product of gas producers. The oil-to-gas ratio sets the cost advantage of US petrochemical makers that crack ethane. Few equity investors watch gas daily, so the reaction is slow.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** UNG bars [C] (from 2007-04); `DHHNGSP` through `asof`; USO.
- **Construction:** `[joint]` exposures on `GAS` and `OIL`. Score = `xr(IMP⟂(GAS; 10))`.
- **Variants:** k ∈ {5, 10, 21}; Henry Hub spot in place of UNG (UNG's roll losses distort long windows); the ratio factor `g_USO − g_UNG`; ranked only within SIC2 13, 28, 29, 49.
- **Predictions:** positive; stronger in SIC2 28 and 49. Doubt it if UNG-based and spot-based exposures disagree in sign for most stocks.
- **Closest known factor / old idea:** none.
- **Priority:** C. Few exposed names and a noisy factor.

#### MA7 · `gold_to_miners` — gold moves and the stocks that load on gold
- **Thesis:** Gold moves pass into miners and royalty companies in proportion to their operating leverage, and the smaller miners follow late. A few stocks outside mining carry a stable gold loading (negative for some).
- **Origin:** new.
- **Type · horizon:** drift · days
- **Inputs:** GLD bars [C], open [O], `last_1530` [1530]; GDX bars [C] (the security that has traded as GDX since 2006-05).
- **Construction:** `Bw_i(GLD)`; score = `xr(IMP⟂(GLD; 3))`.
- **Variants:** k ∈ {1, 3, 5}; the 15:30 form; a second factor `g_GDX − a·g_GLD − c·g_SPY` (the miners' own factor) with its own exposure; a **dislocation** form: the residual of GLD's 21-session return on the 21-session changes in `DFII10` and in UUP (252-session regression), times `−Bw_i(GLD)` (gold that is rich against real yields and the dollar reverts, and miners follow).
- **Predictions:** positive; concentrated in SIC2 10 and half S. Doubt it if fewer than 10 names carry the whole result.
- **Closest known factor / old idea:** `dx_macro_shock_diffusion` (gold was one of five).
- **Priority:** B. Clean mechanism, thin breadth.

#### MA8 · `dollar_shock_returns_beta` — dollar moves through return-based exposure
- **Thesis:** A stronger dollar hurts exporters and firms with foreign earnings and helps importers. Translation effects reach reported numbers only at the next earnings date, so prices may adjust slowly.
- **Origin:** new construction of old `dx_fx_sales_shock`, with exposure from returns.
- **Type · horizon:** drift · weeks
- **Inputs:** UUP bars [C] (from 2007-02; no 15:30 price), FXE, FXY bars [C].
- **Construction:** `Bw_i(USD)`; score = `xr(IMP⟂(USD; 10))`.
- **Variants:** k ∈ {5, 10, 21}; `−g_FXE` and `−g_FXY` as separate factors; the weekly H.10 indexes `DTWEXBGS`, `DTWEXEMEGS` (up to a week stale; for k = 21 only).
- **Predictions:** positive; stronger in half L (multinationals have the exposure) but slower in half S. Doubt it if exposures are unstable (rank autocorrelation of `B` over 252 sessions below 0.3).
- **Closest known factor / old idea:** `dx_fx_sales_shock` (0.14; median −0.04).
- **Priority:** C. The old result was weak and return-based dollar betas are small.

#### MA9 · `vix_spike_confirmed_or_transitory` — rebound after a volatility spike the term structure does not confirm
- **Thesis:** Some stocks fall on a volatility spike by more than their market beta explains, because they are sold when risk limits bind. When the spike is seen as passing — spot VIX jumps but three-month VIX hardly moves — the selling is temporary and these stocks rebound. When the term structure confirms the spike, the pressure continues.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** VIX, VIX3M (Cboe closes) [C]; VXX bars [C].
- **Construction:**
  1. `Bw_i(VOL)` on `VOL⊥` (log VIX change purged of SPY).
  2. Spike day: `VOL⊥[d] > 1.5σ_F`. Confirmation `c[d] = Δln VIX3M[d] / Δln VIX[d]`, clipped to [0, 1], then turned into its percentile `p` among the last 60 spike days.
  3. On a spike day, `raw_i = Bw_i(VOL)·VOL⊥[d]·(2p − 1)`: follow the implied move when confirmed, fade it when not. Hold 3. Score = `xr(raw)` on those rows.
- **Variants:** hold {1, 3, 5}; `g_VXX[d] / Δln VIX[d]` as the confirmation; `VIX9D/VIX` above 1 as "transitory"; thresholds 1σ and 2σ; the unconditional fade `−IMP` and follow `+IMP` as benchmarks.
- **Predictions:** positive; stronger in half S and high-volatility names. Doubt it if the unconditional fade does as well (then the term structure adds nothing), or if 2020 carries the result.
- **Closest known factor / old idea:** `dx_vix_vov_beta` (0.17) priced the level of VIX beta; this is a response to spike days.
- **Priority:** B.

#### MA10 · `macro_lag_beta_forecast` — estimate each stock's delayed response and forecast with it
- **Thesis:** Some stocks respond to rates, credit, oil and the other factors with a measurable lag, and the lag is a stable property of the stock (who follows it, how it trades). Estimating the lagged response directly gives a forecast that needs no assumption about what the "right" contemporaneous reaction was.
- **Origin:** adapted from Hou & Moskowitz (2005) price delay (from memory), applied to macro factors.
- **Type · horizon:** drift · days
- **Inputs:** factor ETF bars [C], opens [O] for a variant.
- **Construction:** for F in {`DUR`, `CRD`, `OIL`, `GLD`, `USD`, `VOL`, `CYC`} compute `LAGF_i(F)[t]`. Score = `xr(Σ_F LAGF_i(F) / σe_i)`.
- **Variants:** each factor alone; an open form that adds `F^on⊥[s−1]` as a regressor (the overnight return of the day before the predicted return, known at 15:30); a 756-session window; the first three principal components of the purged factor set in place of the raw factors. I expect the sum with the open regressor.
- **Predictions:** positive; stronger in half S and low dollar volume. Internal check: across stocks, the lag coefficient `c1` should correlate positively with the contemporaneous `B_i`; if it does not, the forecast is noise. Doubt it if coefficients flip sign between non-overlapping estimation windows.
- **Closest known factor / old idea:** `rx_stat_lagbeta_*` (lag to the market), `dx_macro_shock_diffusion` (0.38). New: a fitted lag structure per macro factor, with matched lags for 15:30.
- **Priority:** B.

#### MA11 · `etf_panel_leadlag` — a wide ETF panel as lagged predictors
- **Thesis:** Industry, style, country, bond and commodity ETFs carry information that reaches related stocks a day or more later. A wide panel with regularised loadings can find links that nobody mapped by hand.
- **Origin:** adapted from Hong, Torous & Valkanov (2007) and Rapach, Strauss & Zhou (2013) (both from memory).
- **Type · horizon:** drift · days
- **Inputs:** bars of every ETF listed in section 6 of the card [C], each as a purged return, from its first bar.
- **Construction:** every 21 sessions: principal components of the standardised purged ETF returns over 756 sessions; keep 10. For each stock, ridge-regress `e_i[s]` on the components at *s*−2 and on their sums over *s*−6 … *s*−3 (20 regressors); shrink coefficients to the SIC2 median. Score = `xr` of the forecast for the return after the close of *t*.
- **Variants:** 5, 10 or 15 components; an open form (components of overnight returns at lag 1); lasso on the raw spreads; coefficients pooled at SIC2 level (an industry bet: evaluate it without industry neutralisation and report it separately).
- **Predictions:** positive but small; stronger in half S. Doubt it if the fitted coefficients are unstable between consecutive refits (cross-sectional correlation of forecasts from adjacent refits below 0.5).
- **Closest known factor / old idea:** PA22 (stocks predicting stocks); here an external ETF panel.
- **Priority:** C. Flexible and prone to overfitting.

#### MA12 · `macro_bad_news_slow` — negative macro-implied news travels more slowly
- **Thesis:** Holders are slow to sell at a loss, short sellers are constrained, and nobody promotes bad news. So the continuation after an exposure-implied move should be stronger when the implied move is negative.
- **Origin:** adapted from Hong, Lim & Stein (2000) (from memory).
- **Type · horizon:** drift · days
- **Inputs:** as MA1, MA4, MA5, MA7, MA8 [C].
- **Construction:** `A_i = Σ_F IMP_i(F; 3) / sd_F`, where `sd_F` is that day's cross-sectional standard deviation of `IMP(F; 3)` and F runs over {`LVL`, `CRD`, `OIL`, `USD`, `GLD`}. Take `A⟂` (orthogonal to `OWN(3)`), then `z(A⟂)`, and set positive values to 0. Score = that truncated z (not ranked).
- **Variants:** k ∈ {1, 3, 5}; the positive side only, as the control; two-sided; only stocks whose 252-session return is below their SIC2 median (holders sitting on losses).
- **Predictions:** positive (the negative-implied names keep falling); the downside leg stronger than the upside control; stronger in half S. Doubt it if the two sides are equal.
- **Closest known factor / old idea:** MA1-MA8 combined; asymmetry is the addition.
- **Priority:** B.

#### MA13 · `factor_trend_vs_jump` — under-reaction to macro factors that moved in small steps
- **Thesis:** Investors under-react to information that arrives in small pieces. A factor that drifted steadily for a month has gone unnoticed by stock investors; one that moved in a jump made the headlines.
- **Origin:** adapted from Da, Gurun & Warachka (2014) "Frog in the pan" (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** factor series [C].
- **Construction:** for F in {`LVL`, `CRD`, `OIL`, `USD`, `GLD`} over sessions *d*−20 … *d*: `T_F = Σ F⊥`; `ID_F = sign(T_F) × (share of sessions with F⊥ < 0 − share with F⊥ > 0)`; weight `w_F = (1 − ID_F)/2`. `raw_i = Σ_F w_F · z(Bw_i(F)) · T_F / (σ_F·√21)`. Score = `xr(raw)`.
- **Variants:** windows 21, 42, 63; the jump share `max|F⊥| / Σ|F⊥|` in place of `ID`; unweighted (this is MA19 at W = 21); a **trend-break** form: on a day when `F⊥` moves more than 2σ against its 63-session trend, `IMP(F; 1)` held 5 sessions (crowded macro trades unwind over days).
- **Predictions:** positive; the weighted version beats the unweighted one; stronger in half S. Doubt it if continuous and jumpy trends predict equally.
- **Closest known factor / old idea:** MA19; PX frog-in-the-pan on the stock's own path.
- **Priority:** B.

#### MA14 · `confirmed_macro_move` — follow macro moves that other assets confirm
- **Thesis:** A move in one macro asset that the others confirm (yields up with the dollar up and gold down) is news. An isolated move is more likely a flow. Stocks should follow confirmed moves and need not follow isolated ones.
- **Origin:** new.
- **Type · horizon:** drift · days
- **Inputs:** factor ETF bars [C].
- **Construction:** standardise `DUR`, `CRD`, `OIL`, `USD`, `GLD` (purged) by `σ_F`. Principal components over the 504 sessions ending *d*−1; keep 2. On *d*, `F̂` = the fitted value of each factor from the two components; `c_F = clip(F̂·F / F², 0, 1)`. `raw_i = Σ_F Bw_i(F)·(F⊥[d]/σ_F)·(2c_F − 1)`. Hold 3. Score = `xr(raw)`.
- **Variants:** 1 or 3 components; follow-only (weights `c_F`); 3-session sums of the factors.
- **Predictions:** positive; the confirmed leg positive, the isolated leg zero or negative. Doubt it if the two legs are equal.
- **Closest known factor / old idea:** `dx_macro_shock_diffusion` (0.38).
- **Priority:** C. The mechanism is plausible but the split is noisy.

#### MA15 · `overnight_macro_gap` — the macro news in today's open that the stock has not priced
- **Thesis:** Most macro news arrives outside US hours: 08:30 releases, foreign sessions, central banks. Macro ETFs reprice at the open, in liquid and closely watched markets. A stock's own open is set in a thin auction by people watching the stock, so its macro exposure is under-reflected at the open and through the day. At 15:30 both the ETF's overnight move and the stock's own are known, so the rest of the adjustment can be traded without look-ahead.
- **Origin:** new. It replaces the old same-day-close designs with information that is public at 09:30.
- **Type · horizon:** drift · days
- **Inputs:** opens on *t* of TLT, HYG, IEF, USO, GLD, UUP, SPY [O]; stock opens on *t* [O]; stock `last_1530` for a variant [1530].
- **Construction:**
  1. `[joint]` exposures `Bw_i(F)` for F in {`DUR`, `CRD`, `OIL`, `GLD`, `USD`}, from close-to-close data through *d*.
  2. `IMPon_i = Σ_F Bw_i(F)·F^on⊥[t]`.
  3. Take the residual of `IMPon` on `e_on_i[t]` across `U`. Score = `xr` of it. Hold 1.
- **Variants:** each factor alone; orthogonal to `e_1530_i[t]` instead (what the stock has done by 15:30); the sum of the last 3 sessions' `IMPon`; only sessions with `|F^on⊥|` above its own 1σ; Mondays and sessions after holidays; `VOL` added through the VXX open. I expect the joint sum, orthogonal to the 15:30 move, in half S.
- **Predictions:** positive; stronger in half S, on sessions with an 08:30 release, and after large gaps; gone within 1-3 sessions. Doubt it if the unorthogonalised version is much stronger (own-gap reversal is leaking in), or if HYG's opening print drives it (drop `CRD` to check).
- **Closest known factor / old idea:** `dx_release_window_catchup` (0.41; release days only, same-day close, raw gap); overnight and intraday return patterns (Lou, Polk & Skouras 2019, from memory). New: the macro-explained part of the overnight return, every day, from the open.
- **Priority:** A. It is the one same-day macro shock that is known at 15:30 for every major factor.

#### MA16 · `foreign_overnight_gap` — foreign sessions reach US stocks with foreign exposure late
- **Thesis:** Asia and Europe trade while the US is closed. US-listed country ETFs open at the foreign session's result. A US firm that behaves like a foreign stock should gap with them, but its own open under-reflects this, most of all when it is small or little followed.
- **Origin:** adapted from old `dx_geo_segment_mom` and from Rapach, Strauss & Zhou (2013, from memory); the open-based construction is new.
- **Type · horizon:** drift · days
- **Inputs:** opens on *t* of EFA, EEM, EWJ, EWG, FXI, EWZ, SPY [O] (none has a verified 15:30 price, and none is needed); stock opens [O].
- **Construction:**
  1. `[joint]` exposures of weekly `e_i` on the six purged country returns; `Bw_i(c)`.
  2. Overnight shocks `g_c^on⊥[t]` (purged with SPY's overnight return; slope from 252 sessions of overnight on overnight).
  3. `IMPon_i = Σ_c Bw_i(c)·g_c^on⊥[t]`; residual on `e_on_i[t]`; score = `xr`. Hold 1.
- **Variants:** EFA and EEM only; Asia only (EWJ, FXI: their home session is entirely over before the US open, the cleanest case); 3-session accumulation; `[756]`; un-demeaned `B`; an **EM-stress** form with the factors `g_EEM − g_EFA` and `g_EMB − g_IEF`.
- **Predictions:** positive; stronger in half S and for the Asian factors. Doubt it if return-based foreign exposures do not persist (rank autocorrelation of `B` across 252 sessions below 0.5).
- **Closest known factor / old idea:** `dx_geo_segment_mom` (2.01 best, 1.28 median, with the same-day close and segment sales). This is the in-cluster form: exposure from returns, shock from the open. The segment-weighted form is cross-source idea 1.
- **Priority:** A. The old idea was the strongest in the area and its timing flaw has a direct fix.

#### MA17 · `oil_shock_type` — supply-driven and demand-driven oil moves
- **Thesis:** An oil rise driven by demand comes with good news for cyclical firms; one driven by supply is a cost shock for users. The market sees the oil price, not its cause, so users' stocks should react late to supply shocks in particular.
- **Origin:** adapted from Ready (2018), "Oil prices and the stock market" (checked): demand shocks are oil producers' returns orthogonal to VIX changes; supply shocks are the rest of the oil move.
- **Type · horizon:** drift · weeks
- **Inputs:** XLE, USO bars [C]; VIX [C].
- **Construction:**
  1. `D[s]` = residual of `g_XLE[s]` on `Δln VIX[s]` (slope from the 252 sessions ending *s*−1). `SUP[s]` = residual of `g_USO[s]` on `D[s]` and `Δln VIX[s]`. Neither is purged of SPY.
  2. `[joint]`, `[756]` exposures of `e_i` on `D` and `SUP`.
  3. Score = `xr(IMP⟂(SUP; 5))`. `IMP⟂(D; 5)` is reported separately.
- **Variants:** k ∈ {3, 5, 10}; a sign rule (oil and SPY the same sign that day = demand, opposite = supply); XOP in place of XLE.
- **Predictions:** the supply score positive and stronger than the demand score; strongest for users (negative `SUP` exposure: SIC2 45, 28, 20, 53-59). Doubt it if both scores match MA5.
- **Closest known factor / old idea:** MA5.
- **Priority:** C. The decomposition from US data alone is rough.

#### MA18 · `refined_product_cracks` — crack spreads, refiners and fuel users
- **Thesis:** A refiner's margin is the crack spread; an airline's or trucker's cost is the product price. Crack spreads are public every day, but they reach earnings estimates slowly, over the quarter.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `DGASNYH`, `DJFUELUSGULF`, `DCOILWTICO`, `DCOILBRENTEU` through `asof` [C] (these reach FRED some days late; `asof` handles it).
- **Construction:** `CRK = ln DGASNYH − ln DCOILWTICO`; `JET = ln DJFUELUSGULF − ln DCOILWTICO`; `BW = ln DCOILBRENTEU − ln DCOILWTICO`. `[joint]`, `[756]` exposures of weekly `e_i` on the weekly changes of the three. `raw_i = Σ_k B_i(k) × (change in spread k over the last 42 sessions) / (its trailing 756-session standard deviation of 42-session changes)`. Ranked within SIC2 13, 29, 42, 44, 45, 47; others NaN.
- **Variants:** 21, 42, 63 sessions; `CRK` only within SIC2 29; an all-stock version with `Bw`.
- **Predictions:** positive; strongest in the month before the firm's earnings date (cross-source). Doubt it if the eligible set is under 40 names: error bars will be wide.
- **Closest known factor / old idea:** none.
- **Priority:** B. A specific, slow information channel.

#### MA19 · `macro_factor_momentum_via_betas` — factor trends passed through exposures
- **Thesis:** Macro factors trend: yields, commodities, the dollar and credit all show time-series momentum. Stocks reflect a factor's trend late. So exposure times the factor's own trend is a momentum signal distinct from the stock's own momentum: it isolates the part of past returns that came from a persistent source.
- **Origin:** adapted from Moskowitz, Ooi & Pedersen (2012) and Ehsani & Linnainmaa (2022) (both from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** factor series [C].
- **Construction:** for F in {`LVL`, `SLP`, `REAL`, `CRD`, `OIL`, `GAS`, `GLD`, `USD`, `CYC`}: `T_F(W) = Σ F⊥ over d−W+1 … d, divided by σ_F·√W`. `raw_i = Σ_F z(Bw_i(F))·T_F(W)`, W = 63. Score = `xr(raw)`.
- **Variants:** W ∈ {21, 63, 126, 252}; skipping the last 5 sessions; `[joint]` exposures; each factor alone (which trends pass through?); a decomposition of the 63-session residual return into the macro-explained part `Σ_F Bw·ΣF` and the rest (the rest is the price agents' object).
- **Predictions:** positive; W = 63 strongest; `OIL`, `CRD` and `LVL` carry most. Doubt it if the stock's own 6-12 month residual momentum subsumes it (report the correlation), or if the sign flips across W.
- **Closest known factor / old idea:** momentum; `dx_macro_shock_diffusion` tested windows of 1-6 sessions only.
- **Priority:** B.

#### MA20 · `macro_twin_reversal` — reversal against peers with the same macro exposures
- **Thesis:** Two stocks in one industry with the same macro exposures should move together on macro news. A gap between a stock and its macro twins is more likely noise than news, because the macro part is matched away. Peers chosen by exposure share less idiosyncratic history than peers chosen by return correlation.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** factor series [C]; stock returns to *d*.
- **Construction:**
  1. `v_i = (tB_i(LVL), tB_i(SLP), tB_i(CRD), tB_i(OIL), tB_i(USD), tB_i(GLD), tB_i(VOL), tB_i(CYC))`, each clipped at ±4. Rebuilt every 21 sessions.
  2. Twins: the 10 nearest stocks by Euclidean distance on `v`, within the same SIC2 if it has at least 15 names, otherwise across `U`; never the same `cik`.
  3. `u_i = OWN_i(5) − mean of the twins' OWN(5)`. Score = `xr(−u_i / σe_i)`.
- **Variants:** 5, 10 or 20 twins; windows 3, 5, 10; twins across industries; only stocks with `‖v_i‖ ≥ 2` (those with real macro exposure).
- **Predictions:** positive; its edge over plain residual reversal is largest when macro moves dominate the cross-section (MAC11 high). Doubt it if its correlation with 5-session residual reversal exceeds 0.9.
- **Closest known factor / old idea:** `rev_resid_5d` (0.81); PA24 and PA25 use correlation peers and clusters. The peer definition is the difference.
- **Priority:** B.

## B. Release days, the FOMC and the news in the data itself

The old library has the announcement-day beta (`dx_aday_beta_gate`, 0.79), the FOMC cycle (0.32), a release-day catch-up measured at the close (0.41), GDPNow revisions × cyclical exposure (0.82 best, 0.17 median) and two weak FOMC ideas. The theses here measure the release shock from the open, give each stock an exposure estimated on release days, and build surprise measures from first prints, since there are no consensus forecasts.

#### MA21 · `release_morning_gap` — the 08:30 surprise, measured at the open, against each stock's release-day exposure
- **Thesis:** An 08:30 release moves bonds and index futures before the open. TLT's overnight return that morning is the market's own measure of the surprise. Each stock has a typical response to that kind of surprise. Where the stock's own gap falls short of it, the rest follows over the next sessions.
- **Origin:** adapted from old `dx_release_window_catchup`; the market-reaction surprise follows Gürkaynak, Kısacıkoğlu & Wright (2020, from memory).
- **Type · horizon:** event-driven · days
- **Inputs:** `REL` dates for payrolls, CPI, PPI, retail sales and the advance GDP estimate (all 08:30); TLT and SPY opens on *t* [O]; stock opens [O]; stock `last_1530` for a variant.
- **Construction:**
  1. Event set E = the union of those release dates.
  2. Exposure `B_i^E`: the slope of the event day's `e_i` on that morning's `g_TLT^on⊥`, over the last 100 events in E (about two years), shrunk as standard; `Bw_i^E` is its within-industry part.
  3. On *t* in E: `IMP_i = Bw_i^E·g_TLT^on⊥[t]`; take the residual on `e_on_i[t]`; score = `xr`. Hold 2.
- **Variants:** exposures per release type (N = 36); the standard `Bw_i(DUR)` in place of the event exposure; orthogonal to `e_1530_i[t]`; hold {1, 2, 3}; the statistical `SURP_R` in place of the market surprise; a second term `S_i·g_SPY^on[t]` with `S_i` from MA26.
- **Predictions:** positive; stronger on CPI days in 2021-2023 and on payroll days throughout; stronger in half S. Doubt it if the event exposure does no better than the all-day `Bw(DUR)` (then MA15 covers it), or if fewer than 10 dates carry it.
- **Closest known factor / old idea:** `dx_release_window_catchup` (0.41 best, 0.16 median; same-day close, raw gap, now lagged a session). MA15 is the every-day version; this one uses exposures measured on release days.
- **Priority:** A. The old idea's timing flaw is removed and its noisy gap replaced.

#### MA22 · `fomc_afternoon_catchup` — the statement's first ninety minutes against each stock's policy exposure
- **Thesis:** The statement comes at 14:00 and the press conference at 14:30. By 15:30 bonds and the index have moved. Stocks with policy exposure have moved only in part. The remainder arrives into the close and over the next sessions.
- **Origin:** new; cross-sectional FOMC reactions as in Bernanke & Kuttner (2005, from memory).
- **Type · horizon:** event-driven · days
- **Inputs:** `FOMC` dates; TLT and SPY opens and `last_1530` on *t* [1530]; stock open and `last_1530` on *t*.
- **Construction:**
  1. Shock: TLT's open-to-15:30 log return on *t*, minus `a` times SPY's (a = the 252-session slope of TLT on SPY, daily returns).
  2. Exposure `B_i^FOMC`: the slope of `e_i` on the full-day `DUR⊥` over the last 24 scheduled FOMC days, shrunk; `Bw_i^FOMC`.
  3. `IMP_i = Bw_i^FOMC × shock`; take the residual on the stock's own open-to-15:30 residual return (`e_1530 − e_on`); score = `xr`. Hold 2.
- **Variants:** hold {1, 2, 5}; the standard `Bw(DUR)` and `Bw(SHT)`; meetings with projections only (`sep`), which were the only ones with a press conference in 2012-2018; minutes days (`minutes_released`, 14:00) as extra events.
- **Predictions:** positive; stronger at `sep` meetings before 2019 and in 2022-2023. Doubt it for the event count (97) and if the sign differs between 2012-2019 and 2020-2023. In 2012 the statement came at 12:30 or 14:15: still before 15:30.
- **Closest known factor / old idea:** `dx_fomc_constrained_lag` (0.01; next-day 2-year change × a constraint rank); `dx_mp_exposure_premium` (0.15). New: same-day timing at 15:30 and return-based exposure.
- **Priority:** B.

#### MA23 · `fomc_shock_type_drift` — policy shocks and information shocks drift differently
- **Thesis:** A statement that pushes yields up and stocks down is a policy shock. Yields up with stocks up is news about the economy. After a policy shock, rate-sensitive stocks keep moving the same way for two to three weeks; after an information shock, cyclical stocks do.
- **Origin:** adapted from Jarociński & Karadi (2020, checked) for the classification and Neuhierl & Weber (2018, "Monetary momentum", checked) for the drift.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `FOMC` dates; the change in `DGS2` on the statement day [C] (known the next session); SPY bar [C].
- **Construction:** on the session after statement day *f*: `y = ΔDGS2[f]/σ_y`, `m = g_SPY[f]/σ_m` (σ over the last 24 FOMC days). Policy part `P = (y − m)/2`, information part `I = (y + m)/2`. `raw_i = Bw_i(SHT)·P + Bw_i(CYC)·I`. Hold 15. Score = `xr(raw)`.
- **Variants:** hold {5, 10, 15}; a sign rule (P = y if y and m have opposite signs, else 0; I the reverse); `Bw(DUR)` with the TLT move; a **day-after reversal** test: hold 1 with the sign reversed.
- **Predictions:** positive, small; the policy leg stronger in hiking and cutting cycles. Doubt it for the event count; if the day-after reversal variant is positive, the statement-day move is an overreaction, not the start of a drift.
- **Closest known factor / old idea:** `dx_fomc_constrained_lag` (0.01).
- **Priority:** B.

#### MA24 · `policy_path_momentum` — a repricing policy path and short-rate exposure
- **Thesis:** The Fed moves in long cycles and the market prices them gradually. The 2-year yield minus the current target shows the hikes or cuts priced in. When that gap has widened for months, more usually follows, and stocks exposed to the short rate drift with it.
- **Origin:** adapted from Neuhierl & Weber (2018, checked).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `DGS2`, `DFEDTARU`, `DFEDTARL` [C].
- **Construction:** `PP = DGS2 − (DFEDTARU + DFEDTARL)/2`. `T = (PP[d] − PP[d−63]) / (standard deviation of 63-session changes in PP over the last 2,520 sessions)`. Exposure `Bw_i(SHT)`, `[756]`. Score = `xr(Bw_i(SHT)·T)`.
- **Variants:** 21, 63, 126 sessions; the change in `DGS2` alone; set to zero while the target is at its floor and `|PP| < 0.25` points; only names with positive `B(SHT)` (firms that earn on cash and deposits).
- **Predictions:** positive; concentrated in 2015-2019 and 2021-2023; nothing in the floor years. Doubt it if it equals MA19 run on `SHT`.
- **Closest known factor / old idea:** `dx_mp_exposure_premium` (0.15) was a premium on FOMC-day bond beta; this is a trend times an exposure.
- **Priority:** B.

#### MA25 · `release_day_return_seasonality` — the same stocks win on each release day of a kind
- **Thesis:** Hedging and positioning around a scheduled event repeat. The same investors cut the same exposures before each CPI or FOMC day and rebuild them after, and any premium for bearing that announcement's risk accrues to the same names. So a stock's average residual return on past events of one type should predict its return on the next.
- **Origin:** adapted from Keloharju, Linnainmaa & Nyberg (2016), "Return seasonalities" (checked), and Heston & Sadka (2008, from memory), moved from calendar months to the macro calendar. I know of no paper that does this.
- **Type · horizon:** event-driven · days
- **Inputs:** `FOMC` and `REL` dates (schedules are public in advance); stock returns to *d*.
- **Construction:** for each type R in {FOMC, payrolls, CPI}: `m_i^R` = mean of `e_i` over the last 24 events of type R before *t* (at least 16 present); `s_i^R = m_i^R / (their standard deviation / √n)`. On the eve of an R-day, score = `xr(s_i^R)`; if two types fall on the same day, average the two `s`. Hold 1.
- **Variants:** N ∈ {12, 24, 48}; one pooled mean over all A-days; `e_on` on the event morning in place of `e` (for 08:30 releases the premium may accrue overnight; the trade is the same); PPI, retail sales and advance GDP as further types; leaving out the most recent event; `sep` meetings only; minutes days.
- **Predictions:** positive; FOMC strongest; type-specific means beat the pooled mean. **Control:** the same score applied on the eve of non-event days must earn nothing; if it earns the same, this is persistent alpha, not seasonality.
- **Closest known factor / old idea:** `dx_aday_beta_gate` (0.79) bets on beta; this uses the stock's own realised event-day residual, net of beta and industry.
- **Priority:** A. No exposure to estimate, a large cross-section per event, and a built-in control.

#### MA26 · `aday_beta_spread` — announcement-day beta minus everyday beta
- **Thesis:** Market beta is paid on announcement days. What should count is a stock's beta *on those days*. Some stocks' betas rise on announcement days (macro-sensitive businesses, stocks held as macro proxies) and some fall. The neutraliser removes the ordinary 252-session beta, which leaves the gap between announcement-day and everyday beta as a clean exposure.
- **Origin:** adapted from Savor & Wilson (2014, checked) and old `dx_aday_beta_gate`.
- **Type · horizon:** risk premium · days
- **Inputs:** A-day dates; stock and market returns to *d*.
- **Construction:** over the 756 sessions ending *d*: `β_A` = slope of `x_i` on `mkt` on A-days only (at least 60 of them); `β_N` = the slope on the other days. `S_i = β_A − β_N`, shrunk to the SIC2 median with the standard rule (using the standard error of the difference). On A-day eves, score = `xr(S_i)`. Hold 1.
- **Variants:** windows 504, 756, 1,260; PPI and advance GDP added to the A-days; an every-day version (the spread as a standing characteristic); `β_A` from A-days with a negative market only; evaluated under the standard neutraliser and under industry-only neutralisation.
- **Predictions:** positive on A-days and about zero on other days; stronger on FOMC days; it should survive beta neutralisation, because `S` is close to orthogonal to the 252-session beta. Doubt it if `S` does not persist (rank correlation between non-overlapping 756-session windows below 0.2).
- **Closest known factor / old idea:** `dx_aday_beta_gate` (0.79 best, 0.76 median, industry-neutral only). The spread replaces the level.
- **Priority:** A. The level version was the steadiest macro result in the old library; this one is built to pass the full neutraliser.

#### MA27 · `release_specific_exposure_premium` — is sensitivity to one release paid on that release's days
- **Thesis:** If announcement risk is priced, stocks that respond most to a given release, beyond their market beta, should earn more on that release's days.
- **Origin:** adapted from Savor & Wilson (2014, checked) and Ai & Bansal (2018, from memory).
- **Type · horizon:** risk premium · days
- **Inputs:** `REL` and `FOMC` dates; TLT, SPY bars [C].
- **Construction:** `B_i^R` = slope of `e_i` on `DUR⊥` over the last 36 events of type R (24 for FOMC). On the eve of an R-day, score = `xr(|tB_i^R|)`. Hold 1.
- **Variants:** a signed form `−B_i^R × sign(ρ)`, with ρ the 63-session SPY-TLT correlation (when bonds hedge stocks, a stock that rises with bonds is a hedge and should earn less); `[D]` exposure on all days as the benchmark.
- **Predictions:** unsigned: weakly positive. Doubt it because the neutraliser removes volatility, to which unsigned sensitivity is close, and because the signed form resembles `dx_inflation_beta_signed` (−0.60).
- **Closest known factor / old idea:** `dx_aday_beta_gate` (0.79); `dx_mp_exposure_premium` (0.15).
- **Priority:** C. Theory gives no firm sign for exposure that is not market beta.

#### MA28 · `pre_release_derisk_rebound` — macro-sensitive stocks sold before an event come back over it
- **Thesis:** Before a large scheduled event, investors cut the positions most exposed to it. That depresses those stocks for a few days. When the event arrives the pressure lifts, as the pre-announcement drift in the index shows. Macro-sensitive stocks that fell in the days before an event should rebound over it.
- **Origin:** adapted from Hu, Pan, Wang & Zhu (2022, checked) and Lucca & Moench (2015, from memory).
- **Type · horizon:** reversal · days
- **Inputs:** A-day dates; stock returns to *d*; VIX [C] for a variant.
- **Construction:** on the eve *t* of an A-day of type R: `P_i = OWN_i(3)`; `sens_i = xr(|tB_i^R|) + 0.5` (in [0, 1], `B^R` as in MA27); `raw_i = −(P_i/σe_i)·sens_i`. Score = `xr(raw)`. Hold 1.
- **Variants:** windows 2, 3, 5; only when VIX rose over the window (`ln VIX[d] − ln VIX[d−3] > 0`); only when `VIX9D/VIX > 1`; hold 2; `sens = 1` (plain pre-event reversal, the control).
- **Predictions:** positive; larger than the same reversal on non-event eves; larger with the VIX gate; FOMC strongest. Doubt it if it equals non-event reversal.
- **Closest known factor / old idea:** short-term reversal; PA12 (residuals made on big market days).
- **Priority:** B.

#### MA29 · `event_vol_crush_beneficiaries` — stocks that gain when implied volatility falls, held over events
- **Thesis:** Implied volatility falls after a scheduled announcement whatever the outcome, because uncertainty resolves. Stocks whose residual returns rise when VIX falls by more than the market's move implies should gain on those days.
- **Origin:** new.
- **Type · horizon:** event-driven · days
- **Inputs:** A-day dates; VIX, VIX9D [C].
- **Construction:** on A-day eves, score = `xr(−Bw_i(VOL))`. Hold 1.
- **Variants:** scaled by `max(ln(VIX9D/VIX)[d], 0)` (the event premium priced the day before); FOMC only; `[D]` exposures.
- **Predictions:** positive on A-days, zero elsewhere. Doubt it if the exposure does not persist; the level of VIX beta earned little in the old library.
- **Closest known factor / old idea:** `dx_vix_vov_beta` (0.17; every day, one month).
- **Priority:** C.

#### MA30 · `payroll_revision_underreaction` — the revisions inside the employment report
- **Thesis:** Each employment report revises the two previous months. The headline gets the attention. The revisions say as much about the trend and get less notice. Cyclical stocks should under-react to the revision part.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `PAYEMS` vintages [R] (08:30: usable on the release day).
- **Construction:** on *t* in `REL(payrolls)`, with `v0` the vintage known on *t*−1, `v1` the vintage known on *t*, and M the newest month in `v1`:
  1. `REV = PAYEMS_v1(M−1) − PAYEMS_v0(M−1)` (thousands: the net revision to the two prior monthly changes).
  2. `HEAD = [PAYEMS_v1(M) − PAYEMS_v1(M−1)] − mean of the last 3 monthly changes in v0`.
  3. Standardise each by the standard deviation of its last 36 values. If `v1` also changes month M−4 or earlier (the annual benchmark), set `REV` to NaN.
  4. `REVn` = residual of `REV` on `HEAD` (expanding regression on past events).
  5. Score = `xr(Bw_i(CYC)·REVn)`. Hold 10.
- **Variants:** hold {5, 10, 21}; raw `REV`; `HEAD` alone as the benchmark; the same design for the second and third GDP estimates (`A191RL1Q225SBEA` vintages) and for retail sales revisions; the event exposure `B_i^payrolls` in place of `Bw(CYC)`.
- **Predictions:** positive; the drift per unit of `REV` larger than per unit of `HEAD`. Doubt it for the event count (about 140) and if `HEAD` works and `REV` does not.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### MA31 · `homebuilt_surprise_index_cyclical` — a surprise index from first prints, times cyclical exposure
- **Thesis:** Without consensus forecasts, a surprise index can still be built from first prints against real-time trends. Runs of surprises persist, because forecasters and investors anchor, and the economy's momentum reaches cyclical firms' earnings over the next quarter. Stocks with cyclical exposure within their industry should drift with the index.
- **Origin:** adapted from surprise-index practice (Scotti 2016, from memory) and old `dx_nowcast_cyclical`; the point-in-time construction from ALFRED first prints is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** [R] `PAYEMS`, `UNRATE`, `ICSA`, `RSAFS`, `INDPRO`, `NEWORDER`, `HOUST`, `PERMIT`, `HSN1F`, the Philadelphia and Empire activity indexes (`GACDFSA066MSFRBPHI`, `GACDISA066MSFRBNY`), and GDPNow revisions from `surveys.parquet` (2014-08 on). Each on its `known` session.
- **Construction:**
  1. `SURP_R` for each release (signs flipped for `UNRATE` and `ICSA`); a GDPNow revision is the change in the nowcast for the same target quarter, standardised by its trailing standard deviation.
  2. `S[s]` = sum of the surprises known on session *s*. `ESI[t] = Σ_{s ≤ t} S[s]·exp(−(t − s)/30)`.
  3. `zESI = zt(ESI; 1,260 sessions)`.
  4. Score = `xr(Bw_i(CYC)·zESI[t])`.
- **Variants:** decay 15, 30, 60 sessions; the 21-session change in `ESI` in place of its level; exposure from the stock's own response to past surprises (slope of the 5-session sum of `e_i` starting on the release day on `S`, over 504 sessions); strict vintages only (drops the two surveys before 2014-2015); labour-only and production-only indexes; `CFNAIMA3` (first prints), `WEI` (2020 on) or `RECPROUSM156N` (sign reversed) in place of `ESI`.
- **Predictions:** positive; stronger in half S. Doubt it if 2020 alone carries it, or if the level and change versions disagree in sign.
- **Closest known factor / old idea:** `dx_nowcast_cyclical` (0.82 best, 0.17 median; GDPNow only, from 2014). More releases, the full window, same-day timing.
- **Priority:** A. It widens the information behind the one old variant that worked.

#### MA32 · `inflation_surprise_index` — runs of inflation surprises, times inflation exposure
- **Thesis:** Inflation surprises come in runs. A run of upside surprises raises input costs and expected policy rates, and that separates stocks by their inflation exposure for months.
- **Origin:** new construction; the exposure follows Boons et al. (2020, checked).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** [R] `CPILFESL`, `CPIAUCSL`, `PPIFIS`, `IR`, `CES0500000003`, `PCEPILFE` (monthly percentage changes) and prices paid (`PPCDFSA066MSFRBPHI`, `PPCDISA066MSFRBNY`, levels).
- **Construction:** `ISI` built like `ESI` in MA31 from these. Exposure `Bw_i(BE)`. Score = `xr(Bw_i(BE)·zt(ISI; 1,260))`.
- **Variants:** decay 30, 60; exposure from CPI-day reactions (`B_i^CPI` of MA37); exposure to the purged `g_DBC` (commodities) in place of `BE`; core series only.
- **Predictions:** positive; concentrated in 2021-2023 and small in 2012-2019. Doubt it if it is negative in 2012-2019, as the old inflation beta was.
- **Closest known factor / old idea:** `dx_inflation_beta_signed` (−0.60) was an unconditional premium signed by the stock-bond correlation. This conditions on realised inflation news.
- **Priority:** B.

#### MA33 · `sector_release_news_drift` — releases about one part of the economy and the stocks tied to it
- **Thesis:** Some releases describe one part of the economy: retail sales, housing starts and new home sales, capital-goods orders, industrial production, vehicle sales, jobless claims. The stocks tied to that part should drift after a surprise, because sector analysts fold macro data into their estimates slowly.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** [R] the series below; ETF bars [C].
- **Construction:**

  | Release (series) | Exposure factor Φ |
  |---|---|
  | Retail sales (`RSXFS`) | `g_XRT − g_SPY` |
  | Housing starts and permits (`HOUST`, `PERMIT`), new home sales (`HSN1F`) | `g_ITB − g_SPY` |
  | Core capital-goods orders (`NEWORDER`), manufacturing output (`IPMAN`) | `g_XLI − g_SPY` |
  | Vehicle sales (`TOTALSA`; release time unknown, so known the next session) | event exposure `B_i^R` only |
  | Initial claims (`ICSA`), temporary help (`TEMPHELPS`) | event exposure `B_i^R` only |

  `N_R[t] = Σ` over past releases of R of `SURP_R·exp(−(t − s)/10)`. `raw_i = Σ_R Bw_i(Φ_R)·N_R[t]`. Score = `xr(raw)`. Exposures are on `e`, so they pick up differences inside a SIC2 code.
- **Variants:** decay 5, 10, 21; event exposures for every release; one release at a time; XHB in place of ITB.
- **Predictions:** positive; housing and retail strongest (clear ETF spreads). Sanity test that uses no stock returns: `SURP_R` should correlate with the matching ETF spread's overnight move on release mornings; if not, the statistical surprise is too noisy and the market surprise of MA21 should be used.
- **Closest known factor / old idea:** `dx_nowcast_cyclical` (0.82 / 0.17).
- **Priority:** B.

#### MA34 · `gdpnow_component_news` — nowcast revisions by GDP component
- **Thesis:** GDPNow publishes a nowcast for each GDP component several times a month. A revision to residential investment, equipment investment, goods consumption or exports is news for the matching firms. It is public and free, and few stock analysts use it.
- **Origin:** new; extends old `dx_nowcast_cyclical`.
- **Type · horizon:** drift · weeks
- **Inputs:** `surveys.parquet`, source GDPNow (37 series; public from 2014-07-31; known the session after the forecast date) [R].
- **Construction:** for component *k* in {goods consumption, residential investment, equipment investment, nonresidential structures, exports} (take the series whose names match; list them from the file): `rev_k` = change in the nowcast for the same target quarter since the previous forecast date, standardised by its trailing standard deviation, placed on its `known` session. `N_k[t]` = sum decayed at 10 sessions. Exposure factors: goods consumption → `g_XRT − g_SPY`; residential → `g_ITB − g_SPY`; equipment and structures → `g_XLI − g_SPY`; exports → `−USD⊥`. `raw_i = Σ_k Bw_i(Φ_k)·N_k[t]`. Score = `xr(raw)`.
- **Variants:** decay 5, 10, 21; the total nowcast × `CYC` (the old idea, as the benchmark); only revisions on days with a matching data release.
- **Predictions:** positive, from 2014-08 only. Doubt it if the component version is no better than the total.
- **Closest known factor / old idea:** `dx_nowcast_cyclical` (0.82 / 0.17).
- **Priority:** B.

#### MA35 · `regional_survey_orders_and_prices` — the first activity data of the month
- **Thesis:** The Empire State, Philadelphia and Dallas surveys are the month's first activity data and come out before 15:30. New orders lead production; prices paid lead input costs. Manufacturers with cyclical or commodity exposure should respond over the following weeks.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** [R] new orders `NOCDFSA066MSFRBPHI`, `NOCDISA066MSFRBNY`, `VNWOSAMFRBDAL`; prices paid `PPCDFSA066MSFRBPHI`, `PPCDISA066MSFRBNY`, `PRMSAMFRBDAL`; future activity `GAFDFSA066MSFRBPHI`, `GAFDISA066MSFRBNY`, `FBACTSAMFRBDAL`. Releases at 08:30 or 10:30: usable the same day. First vintages are 2015-04, 2014-03 and 2016-01; earlier values are backfilled (use `known_est`).
- **Construction:** on each survey release: `news_O` = first print of new orders minus the mean of the previous 3 months as then known, over the standard deviation of the last 36 such values; `news_P` likewise for prices paid. `N_O[t]`, `N_P[t]` = sums over the three surveys, decayed at 10 sessions. `raw_i = Bw_i(CYC)·N_O + Bw_i(DBC)·N_P`, where `DBC` is the purged `g_DBC`. Score = `xr(raw)`.
- **Variants:** orders only; prices only; future minus current activity (the expectations gap); decay 5, 10, 21; ranked within SIC2 20-39 only; strict vintages only (starts 2016).
- **Predictions:** positive; the orders leg strongest among manufacturers. Doubt it if nothing shows in the first sessions and the effect only appears weeks later (then MA31 covers it).
- **Closest known factor / old idea:** `dx_nowcast_cyclical`.
- **Priority:** B.

#### MA36 · `claims_trend_cyclicals` — weekly jobless claims
- **Thesis:** Weekly claims are the timeliest labour data, known at 08:30 every Thursday. A turn in claims shows before payrolls do. Stocks exposed to the cycle should follow a sustained move in claims.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** [R] `ICSA`, `IC4WSA`, `CCSA`.
- **Construction:** each release: `news = −SURP(ICSA)`; `N[t]` decayed at 10 sessions. `trend = −(IC4WSA now − IC4WSA 13 weeks earlier, both as known at t)`, over the standard deviation of such changes in the last 520 weeks, clipped at ±3. Score = `xr(Bw_i(CYC)·(N + trend)/2)`.
- **Variants:** `news` only (weeks); `trend` only (1-3 months); continuing claims; the event exposure to claims surprises in place of `Bw(CYC)`; excluding 2020-03 to 2020-12, when the levels broke every scale.
- **Predictions:** positive. Doubt it if 2020 carries it.
- **Closest known factor / old idea:** `dx_nowcast_cyclical`.
- **Priority:** B.

#### MA37 · `cpi_day_inflation_beta` — inflation exposure measured on CPI days
- **Thesis:** A stock's reaction to breakeven moves on CPI days measures its inflation exposure more cleanly than a daily beta to a noisy TIPS spread. Theory says the price of inflation risk changes sign with the nominal-real covariance: when inflation is good news for growth, inflation-exposed stocks should earn a premium, and the reverse.
- **Origin:** Boons, Duarte, de Roon & Szymanowska (2020, checked), with event-day exposures.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** `REL(CPI)`; the change in `T10YIE` on CPI days [C]; SPY, TLT bars [C].
- **Construction:** `B_i^CPI` = slope of `e_i` on the CPI-day change in `T10YIE` over the last 60 CPI days, shrunk. ρ = 63-session SPY-TLT correlation at *d*. Score = `xr(B_i^CPI) × (−sign(ρ))`.
- **Variants:** N = 36, 60, 96; the TIP minus IEF return as the shock; unsigned `+B^CPI`; unsigned `−B^CPI` (the direction the old result points to, for another reason: stocks bought as inflation hedges are overpriced); held only on CPI eves.
- **Predictions:** by theory the signed form is positive. The old signed daily-beta form earned −0.60, so I expect weak or negative. Report all three signs: this tests whether a cleaner exposure changes the old verdict.
- **Closest known factor / old idea:** `dx_inflation_beta_signed` (−0.60).
- **Priority:** C.

#### MA38 · `month_end_rebalance_pressure` — stock-bond rebalancing hits stocks in proportion to index weight over volume
- **Thesis:** Pension and balanced funds rebalance between stocks and bonds near month-end. After a month in which stocks beat bonds they sell stocks through index products, so each stock is sold in proportion to its index weight. The pressure on a stock is its weight relative to its trading volume, and it reverses in the first days of the new month.
- **Origin:** adapted from Etula, Rinne, Suominen & Vaittinen (2020, checked) and the pension-rebalancing literature (from memory).
- **Type · horizon:** reversal · days
- **Inputs:** SPY, AGG bars [C]; point-in-time market cap (for scaling); dollar volume.
- **Construction:** let T be the last session of a month.
  1. On rows *t* = T−4 … T−1: `G = Σ (g_SPY − g_AGG)` from the month's first session to *d*, divided by the standard deviation of full-month values over the last 60 months. `q_i = xr(ln(mcap_i / median dv_i over 63 sessions))`. Score = `−G·q_i`.
  2. On rows *t* = T, T+1, T+2: score = `+G_T·q_i`, both frozen at T.
- **Variants:** quarter-ends only, with quarter-to-date `G`; starting at T−6; TLT in place of AGG; only when `|G| > 1`; a 5-session reversal leg.
- **Predictions:** positive; stronger at quarter-ends, in months with large `|G|`, and in half L. **Control:** `q_i` held with a fixed sign over the same days must earn nothing.
- **Closest known factor / old idea:** `tom_cash_reversal` (turn of the month by fund ownership). The size neutraliser removes log market cap but not market cap over volume.
- **Priority:** B.

#### MA39 · `spf_revision_exposure` — revisions to professional forecasts
- **Thesis:** SPF medians change slowly and appear at 10:00 on a known date. A revision to expected growth, housing starts or long yields is a shift in the consensus that company estimates then follow.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `surveys.parquet`, source SPF: `growth:RGDP*`, `level:HOUSING*`, `level:TBOND*`, `level:CPROF*` (names are `level:` or `growth:` plus the Philadelphia Fed column header; the digit is the horizon) [R].
- **Construction:** for a variable V, the revision is this survey's mean forecast for the next four quarters minus the previous survey's forecast for the same calendar quarters (horizons shifted by one), over the standard deviation of the last 40 revisions. On the release session and for 42 sessions: `raw_i = Bw_i(CYC)·rev(RGDP) + Bw_i(g_ITB − g_SPY)·rev(HOUSING) − Bw_i(DUR)·rev(TBOND)`. Score = `xr(raw)`.
- **Variants:** each term alone; `rev(CPROF) × Bw(CYC)`; hold 21, 42, 63.
- **Predictions:** positive. Doubt it for the event count (48).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### MA40 · `sce_household_expectations` — household spending expectations
- **Thesis:** The NY Fed survey asks households about expected spending, income, access to credit and job loss. Changes in expected spending lead consumer demand, and discretionary consumer stocks should follow.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `surveys.parquet`, source SCE (public from 2014; `known` is an estimate, the 15th of the next month; the history is the current vintage, a mild look-ahead in levels, so only changes are used).
- **Construction:** `ΔE` = 3-month change in median expected household spending growth (the series on the file's spending sheet), over its trailing 36-month standard deviation (at least 18 months). Score = `xr(Bw_i(g_XLY − g_XLP)·ΔE)`, updated on each `known` date.
- **Variants:** a 5-session safety lag; the share expecting harder credit × `−Bw(CRD)`; the probability of job loss × `−Bw(CYC)`; one-year inflation expectations × `Bw(BE)`.
- **Predictions:** positive, weak. Doubt it for the short history, the estimated dates and the revised vintage.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### MA41 · `sloos_bank_dependents` — tighter bank lending and the firms that co-move with regional banks
- **Thesis:** When banks tighten lending standards, firms that depend on bank credit lose funding over the following quarters. Dependence on banks shows in returns as a loading on regional banks.
- **Origin:** new; the bank-lending channel.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `DRTSCILM` [R] (quarterly; 14:00, usable the same day); KRE, SPY bars [C].
- **Construction:** on each release: `ΔT` = change in the net share tightening from the previous quarter (as then known), over the standard deviation of the last 40 changes. Exposure `Bw_i(g_KRE − g_SPY)` for stocks outside SIC2 60-67 (others NaN). Score = `xr(−Bw_i·ΔT)`. Hold 63.
- **Variants:** the level (`zt` over 60 quarters) in place of the change; hold 42, 63, 126; `Bw(CRD)` as the exposure.
- **Predictions:** positive; stronger in half S. Doubt it for the event count (48); 2020 and 2023 will dominate.
- **Closest known factor / old idea:** `dx_fomc_constrained_lag` (0.01) used a constraint rank from statements.
- **Priority:** C.

## C. Exposures as characteristics, and the price of a risk times the loading on it

The old library priced four exposures unconditionally: uncertainty (0.56), VIX and vol-of-vol (0.17), FOMC-day bond beta (0.15) and breakeven beta signed by regime (−0.60). The theses here add exposures it did not test, estimate all of them on residual returns, and add a second form — *state × exposure* — in which the loading is paid only when the price of that risk is high. A state × exposure score has the same sign for no two stocks by construction: the state is common, the exposure is the cross-section.

#### MA42 · `yield_beta_duration_premium` — equity duration measured from returns
- **Thesis:** A stock's response to real yields is the market's own measure of its duration. Long-duration stocks have earned less on average, and they are bid up further when investors reach for growth or for bond-like safety.
- **Origin:** adapted from Gormsen & Lazarus (2023, checked) and Weber (2018, from memory), who measure duration from accounts and dividend claims; measuring it from yield betas is the change.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `DFII10`, `DGS10` [C]; TLT bars [C].
- **Construction:** `Bw_i(REAL)`, `[756]`. Score = `xr(Bw_i(REAL))`: stocks that rise when real yields rise (short duration) are long.
- **Variants:** `LVL` in place of `REAL`; `−Bw(DUR)`; windows 504, 756, 1,260; a **reach-for-yield** scaling, times `1 −` the percentile of `DGS10` in its trailing 1,260 sessions (bond-like stocks are most overpriced when yields are low); a **crowding** scaling by the positive part of the 252-session return of `g_USMV − g_SPY` (SPLV before 2011-10); un-demeaned `B`.
- **Predictions:** positive; stronger when yields are low (2012-2016, 2019-2021) and realised sharply in 2022. Doubt it if value and profitability subsume it (a cross-source check), or if it reverses for most of 2012-2019.
- **Closest known factor / old idea:** value, profitability, low risk (duration is said to lie behind all three). It needs no accounting data; FQ62 in the fundamentals catalogue is the accounting version.
- **Priority:** B.

#### MA43 · `credit_beta_level` — stocks that trade like junk credit
- **Thesis:** A stock that moves with high-yield credit beyond what its market beta explains is being priced as distressed. Distressed stocks have earned low returns: lottery seekers hold them and they are costly to short.
- **Origin:** adapted from Campbell, Hilscher & Szilagyi (2008, from memory), with the exposure taken from returns and not from a default model.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** HYG, IEF, SPY bars [C].
- **Construction:** `Bw_i(CRD)`, `[756]`. Score = `xr(−Bw_i(CRD))`.
- **Variants:** window 504; exposure from weeks with `CRD⊥ < 0` only; the factor `g_HYG − g_LQD`; `B_i / σe_i` (exposure as a share of the stock's own risk).
- **Predictions:** positive (high credit beta underperforms); stronger in half S; negative during junk rallies (2016, mid-2020). Doubt it if nothing is left once the neutraliser has removed volatility.
- **Closest known factor / old idea:** distress, low volatility. `dx_credit_to_equity` (0.65) was shock × exposure; this is the level as a characteristic. MA54 is its conditional counterpart, with the opposite sign when spreads are wide.
- **Priority:** B.

#### MA44 · `credit_beta_rise` — a stock that starts to move with credit
- **Thesis:** When a stock's residual returns begin to move with credit, credit investors have started to worry about the firm before the accounts show why. A rise in credit exposure is an early sign of distress.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** HYG, IEF, SPY bars [C].
- **Construction:** `recent` = the `[D]` slope of `e_i` on `CRD⊥` over the 126 sessions ending *d*; `base` = the same over the 378 sessions before those. `Δ_i = (recent − base) / sqrt(se_recent² + se_base²)`, minus its SIC2 median. Score = `xr(−Δ_i)`.
- **Variants:** recent window 63, 126, 252; weekly data; only when `recent > 0`; the same for `VOL` (a rise in sensitivity to volatility) and for the loading on `g_KRE − g_SPY` (a rise in dependence on banks).
- **Predictions:** positive; stronger in half S. Doubt it if `Δ` is only a change in the stock's volatility (check its correlation with PR5, the slow rise in risk).
- **Closest known factor / old idea:** PR35 (a jump in market beta). Here the exposure is to credit.
- **Priority:** B.

#### MA45 · `downside_factor_betas` — exposure in the bad state only
- **Thesis:** Investors care about exposure in bad states. A stock whose residual falls with credit when credit sells off but does not rise with it when credit rallies carries the risk without the benefit, and should be paid for it.
- **Origin:** adapted from Ang, Chen & Xing (2006, from memory), on credit and volatility in place of the market.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** HYG, IEF, SPY bars; VIX [C].
- **Construction:** weekly sums over 756 sessions. `b⁻` = slope of `e_i` on `CRD⊥` in weeks with `CRD⊥ < 0`; `b⁺` in the other weeks. `A_i = b⁻ − b⁺`, shrunk and demeaned by SIC2 as standard. Score = `xr(A_i)`.
- **Variants:** `VOL` (slope in weeks when VIX rose minus slope when it fell; sign reversed); `DUR`; `b⁻` alone.
- **Predictions:** positive if this is a risk premium, negative if the distress view of MA43 holds; the test separates them. Doubt it if `A` does not persist between non-overlapping windows.
- **Closest known factor / old idea:** PR20 (market semibetas).
- **Priority:** C. Asymmetry estimates are noisy.

#### MA46 · `vix_term_slope_beta` — exposure to the slope of the VIX curve
- **Thesis:** The slope of the VIX term structure moves with fear of imminent stress, apart from the level of VIX. Stocks that fall when the curve flattens or inverts are exposed to stress episodes and should earn a premium.
- **Origin:** a new variant on Ang, Hodrick, Xing & Zhang (2006, from memory).
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** VIX, VIX3M (from 2009-09, so exposures from 2011) [C].
- **Construction:** `TS = Δ(ln VIX3M − ln VIX)`, purged of SPY and of `Δln VIX` (252-session regression on both). `B_i(TS)` as standard. Score = `xr(Bw_i(TS))`.
- **Variants:** `Δln VVIX` purged the same way; the change in a variance-premium proxy (VIX² minus SPY's 21-session realised variance, annualised); `VIX9D/VIX`.
- **Predictions:** weakly positive. Doubt it because VIX and VVIX beta earned 0.17 at best before.
- **Closest known factor / old idea:** `dx_vix_vov_beta` (0.17).
- **Priority:** C.

#### MA47 · `skew_index_beta` — exposure to the price of tail protection
- **Thesis:** Exposure to changes in the market's implied skewness is priced, and the Cboe SKEW index gives a daily series for it back to 1990.
- **Origin:** Chang, Christoffersen & Jacobs (2013, checked): stocks with high exposure to innovations in implied market skewness earn low returns. SKEW rises when implied skewness becomes more negative, so high exposure to skewness is a *negative* loading on changes in SKEW.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** SKEW, VIX [C].
- **Construction:** `ΔSKEW`, purged of SPY and of `Δln VIX`. `B_i` as standard. Score = `xr(Bw_i(ΔSKEW))`.
- **Variants:** windows 504, 756; `[D]`; monthly rebalancing as in the paper.
- **Predictions:** positive under the paper's finding and the mapping above. The implementer should verify the mapping against the paper's definition before reading the result. Doubt it if the exposure does not persist.
- **Closest known factor / old idea:** `dx_vix_vov_beta` (0.17).
- **Priority:** C.

#### MA48 · `ovx_beta` — exposure to oil-price uncertainty
- **Thesis:** Uncertainty about the oil price tightens intermediaries' funding and delays investment well beyond the energy sector. Stocks that do well when oil volatility rises are hedges and earn less; stocks that fall earn more.
- **Origin:** Christoffersen & Pan (2018, checked): a negative price of oil-volatility risk after the financialisation of commodities.
- **Type · horizon:** risk premium · 1-3 months
- **Inputs:** OVX (Cboe, from 2009-09; `OVXCLS` on FRED) [C]; USO, SPY bars; VIX.
- **Construction:** `Δln OVX`, purged of SPY, `OIL` and `Δln VIX` (252-session regression on the three). `B_i` as standard. Score = `xr(−Bw_i)`.
- **Variants:** GVZ (gold) and `EVZCLS` (euro) the same way; `[756]`; not purged of VIX.
- **Predictions:** positive, and present outside SIC2 13 and 29 (the paper's claim is that it is market-wide). Doubt it if it sits only in energy.
- **Closest known factor / old idea:** `dx_vix_vov_beta` (0.17); PR29 (market variance beta).
- **Priority:** B. A published result on a series the old library did not use.

#### MA49 · `nfci_beta` — exposure to financial conditions, from first prints
- **Thesis:** Tighter financial conditions hurt firms that rely on outside funding. Their stocks carry that risk and should be paid for it.
- **Origin:** new; intermediary and funding-risk pricing (He, Kelly & Manela 2017, from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `NFCI` vintages [R] (Wednesdays 08:30, for the week ending the previous Friday).
- **Construction:** for observation week *w*: `c_w` = the first print for *w* minus the value for *w*−1 shown in the same vintage. `R_iw` = sum of `e_i` over the sessions of week *w*. `b_i` = slope of `R_iw` on `c_w` (purged of SPY's return that week) over the last 260 weeks (at least 156), shrunk as standard. Score = `xr(−Bw_i)`: stocks hurt by tightening are long.
- **Variants:** `ANFCI`; the sub-indexes `NFCICREDIT`, `NFCILEVERAGE`, `NFCIRISK`; first prints of `STLFSI4`; 156 weeks.
- **Predictions:** weakly positive. Doubt it because first-print changes are noisy (each observation passes through about 300 vintages) and weekly betas are weak.
- **Closest known factor / old idea:** `dx_hf_crowding_unwind` (1.22) used funding stress as a regime with holdings data; this is the stock's own exposure.
- **Priority:** C.

#### MA50 · `funding_spread_beta` — exposure to short-term funding spreads
- **Thesis:** When funding is scarce, leveraged investors sell what they hold on margin. Stocks whose residual returns fall when funding spreads widen are exposed to those episodes.
- **Origin:** adapted from Frazzini & Pedersen (2014) and Adrian, Etula & Muir (2014) (both from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `DCPF3M`, `DTB3` [C]; `TEDRATE` to 2022-01.
- **Construction:** `FS = DCPF3M − DTB3`; its weekly change, purged of SPY. `B_i`, `[756]`. Score = `xr(−Bw_i)`.
- **Variants:** the TED spread to 2022-01; `DCPN3M`; a shock form among SIC2 60-62 and 67: `xr(IMP⟂(ΔFS; 5))`.
- **Predictions:** weakly positive as a premium; the shock form positive in stress only. Doubt it because commercial-paper rates are sticky and the spread hardly moves outside stress.
- **Closest known factor / old idea:** betting against beta (removed here by beta neutralisation).
- **Priority:** C.

#### MA51 · `net_liquidity_beta` — the Fed's balance sheet net of the Treasury account and reverse repo
- **Thesis:** Bank reserves rise when the Fed's balance sheet grows and fall when the Treasury's cash account or the reverse-repo facility absorbs them. Practitioners tie this "net liquidity" to speculative stocks. If that is right, stocks whose residual returns load on it should follow its recent change.
- **Origin:** new (practitioner lore, untested here).
- **Type · horizon:** state × exposure · 1-3 months
- **Inputs:** `WALCL`, `WTREGEN`, `WRESBAL` [R] (H.4.1, Thursdays 16:30, so known on Friday); `RRPONTSYD` [R].
- **Construction:** `NL = WALCL − WTREGEN − RRPONTSYD`, all on the H.4.1 Wednesday dates. Weekly change `ΔNL/NL`. `b_i` = slope of the stock's weekly sum of `e_i` (Thursday to Wednesday) on `ΔNL/NL` over 156 weeks (at least 104), shrunk. `state = zt(13-week change in NL; 260 weeks)`. Score = `xr(Bw_i·state)`.
- **Variants:** `WRESBAL` alone; 4, 13, 26 weeks; from 2021 only (when reverse repo became large).
- **Predictions:** weakly positive, mostly in 2020-2023. Doubt it because weekly betas on a slow series are close to noise and 2012-2019 has little variation.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### MA52 · `epu_state_exposure` — uncertainty exposure is paid after uncertainty has been high
- **Thesis:** When policy uncertainty is high, stocks hurt by uncertainty are discounted; as it normalises, they recover. The premium for uncertainty exposure should be earned mostly after uncertainty has been high.
- **Origin:** adapted from Pástor & Veronesi (2013, from memory) and Bali, Brown & Tang (2017, checked); old `dx_uncertainty_beta`.
- **Type · horizon:** state × exposure · 1-3 months
- **Inputs:** `USEPUINDXD` through `asof` [R] (backfilled before 2014).
- **Construction:** `E[s]` = 21-session mean of ln EPU as known at *s*. Factor `Uf` = weekly change in the 5-session mean of ln EPU, purged of SPY and of `Δln VIX`. `B_i(Uf)`, `[756]`. `state = zt(E; 1,260)`. Score = `xr(−Bw_i(Uf)·state)`.
- **Variants:** one-sided (`max(state, 0)`); exposure from weeks with `Uf > 0` only; the unconditional `−Bw` (the old idea with weekly betas, as the benchmark); a 126-session mean for the state.
- **Predictions:** positive, and better than the unconditional benchmark. Doubt it if the benchmark does as well.
- **Closest known factor / old idea:** `dx_uncertainty_beta` (0.56 best, 0.25 median; unconditional, daily betas).
- **Priority:** B.

#### MA53 · `vol_level_x_vol_beta` — volatility exposure is paid when volatility is high
- **Thesis:** The price of volatility risk rises with volatility. When an implied-volatility index is high against its own history, the stocks that suffer from that volatility are discounted, and since volatility reverts, they recover.
- **Origin:** new; conditional pricing of volatility risk (Campbell, Giglio, Polk & Turley 2018, from memory).
- **Type · horizon:** state × exposure · 1-3 months
- **Inputs:** VIX, RVX, VXN, OVX, GVZ [C].
- **Construction:** for V in {VIX, RVX/VIX, VXN/VIX, OVX, GVZ}: `state_V = zt(ln V[d]; 504)`; factor = `Δln V`, purged of SPY (and of `Δln VIX` for the last four); `Bw_i(V)`. `raw_i = −Σ_V z(Bw_i(V))·state_V`. Score = `xr(raw)`.
- **Variants:** each V alone; state windows 252, 504, 1,260; only `state > 1`; a "past the peak" trigger (V at least 15% below its 21-session high with `state > 0.5`).
- **Predictions:** positive; the VIX and RVX/VIX legs strongest. Doubt it if it reduces to residual reversal after stress (compare with PR28).
- **Closest known factor / old idea:** `dx_vix_vov_beta` (0.17, unconditional); PR29.
- **Priority:** B.

#### MA54 · `credit_spread_level_x_credit_beta` — credit exposure is paid when spreads are wide
- **Thesis:** Wide credit spreads mean a high price of default risk. Stocks that load on credit then have high expected returns as spreads normalise. When spreads are tight they have no cushion.
- **Origin:** new at stock level; spreads as a predictor follow Fama & French (1989, from memory).
- **Type · horizon:** state × exposure · 3-12 months
- **Inputs:** `BAA10Y` [C] (before 2014 build it as `DBAA − DGS10`); HYG, IEF bars.
- **Construction:** `state = zt(BAA10Y[d]; 1,260)`. Score = `xr(Bw_i(CRD)·state)`.
- **Variants:** only once spreads are falling (`BAA10Y[d] < BAA10Y[d−63]`); the 252-session drawdown of the cumulative `g_HYG − g_IEF` as the state; windows 756, 1,260, 2,520.
- **Predictions:** positive, from a handful of episodes (2016, 2020, 2022-2023). Doubt it for that reason: three or four independent episodes.
- **Closest known factor / old idea:** MA43 is the unconditional level, with the opposite sign. Together they say: credit beta is bad to hold unless spreads are wide.
- **Priority:** B.

#### MA55 · `factor_uncertainty_x_abs_exposure` — large exposure of either sign to a factor that has turned volatile
- **Thesis:** When a macro factor becomes volatile, every stock with a large exposure to it, of either sign, becomes harder to hold and risk managers cut it. That discount is earned back when the factor calms.
- **Origin:** new.
- **Type · horizon:** state × exposure · 1-3 months
- **Inputs:** TLT, USO, GLD, UUP bars [C]; OVX, GVZ, `EVZCLS` [C].
- **Construction:** for F in {`DUR`, `OIL`, `GLD`, `USD`}: `v_F = zt(ln(21-session standard deviation of F⊥); 504)`. `raw_i = Σ_F xr(|tB_i(F)|)·v_F`. Score = `xr(raw)`.
- **Variants:** implied volatility in place of realised (OVX, GVZ, `EVZCLS`); each factor alone; signed by the direction of the stock's loss in the factor's last 21 sessions.
- **Predictions:** weakly positive. Doubt it because unsigned exposure is close to idiosyncratic volatility, which the neutraliser removes.
- **Closest known factor / old idea:** PR3 (volatility against the stock's own norm).
- **Priority:** C.

#### MA56 · `slope_x_bank_slope_beta` — the curve and lenders' margins, over quarters
- **Thesis:** Lenders' margins follow the slope of the curve with a lag of several quarters, as assets and deposits reprice. Reported margins and analysts' estimates adjust slowly. Within financials, the stocks most exposed to the slope should drift in the direction of its recent change and level.
- **Origin:** new construction; bank rate sensitivity as in Flannery & James (1984) and English, Van den Heuvel & Zakrajšek (2018) (both from memory).
- **Type · horizon:** state × exposure · 3-12 months
- **Inputs:** `DGS10`, `DGS3MO`, `DGS2` [C].
- **Construction:** within SIC2 60-67 only (others NaN).
  1. `[joint]`, `[756]` exposures on `LVL` and on `SLP3 = Δ(DGS10 − DGS3MO)`; `B_i(SLP3)` is used un-demeaned, since the score is ranked within the set.
  2. With `S = DGS10 − DGS3MO`: `c = (S[d] − S[d−126]) / (standard deviation of 126-session changes over 2,520 sessions)`; `l = zt(S[d]; 2,520)`.
  3. `raw_i = B_i(SLP3)·(c + 0.5·l)`. Score = rank within the set, mapped to [−0.5, 0.5].
- **Variants:** the change only (63, 126, 252 sessions); the level only; the 2s10s slope; SIC2 60 only; insurers (SIC2 63) with `B_i(LVL)` × the 126-session change in `DGS10`; an all-stock version with `Bw`.
- **Predictions:** positive; stronger for smaller banks; the flattening and inversion of 2018-2019 and 2022-2023 and the steepening of 2013 and 2016 are the main episodes. Doubt it if it adds nothing to MA2: the claim is that the drift runs for quarters.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** A. A group of 150-250 names with wide dispersion in exposure, a slow accounting channel, and a score that is within-industry by construction.

#### MA57 · `mortgage_rate_housing_chain` — mortgage rates and the housing chain
- **Thesis:** Mortgage rates move housing demand with a lag of one to two quarters: applications, then orders, closings, and spending on furnishing and improvement. The weekly Freddie Mac rate is known at noon on Thursdays. Stocks along the housing chain should drift after a sustained change.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `MORTGAGE30US` [R] (usable the same day); `DGS10` [C]; ITB, SPY bars [C].
- **Construction:** `M` = change in `MORTGAGE30US` over the last 13 weekly prints, over the standard deviation of such changes in the last 520 weeks. Exposure `Bw_i(g_ITB − g_SPY)`. Score = `xr(−Bw_i·M)`.
- **Variants:** 4, 13, 26 weeks; XHB; a direct exposure (slope of weekly `e_i` on weekly mortgage-rate changes, 156 weeks); ranked within SIC2 15-17, 24, 25, 52, 57 only; for SIC2 61, the change in the primary-secondary spread (`MORTGAGE30US − DGS10`), sign positive (lenders' margin).
- **Predictions:** positive; main episodes 2013, 2018, 2022. Doubt it if the ITB spread prices the rate change in the same week, leaving no drift in the names behind it.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### MA58 · `gasoline_consumer_squeeze` — wholesale gasoline leads the consumer's budget
- **Thesis:** Pump prices act as a tax on lower-income households, and they follow wholesale gasoline with a lag of weeks. Today's wholesale price shows where pump prices and spare household budgets are heading. Retailers and restaurants that depend on those households should respond late.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `DGASNYH` through `asof` [C]; `GASREGW` [R] (Mondays 17:00, so known on Tuesday).
- **Construction:** `W` = 21-session log change in `DGASNYH` (as known), over its trailing 756-session standard deviation. Exposure: `[756]` slope of weekly `e_i` on weekly log changes in `DGASNYH` purged of SPY; `Bw`; ranked within SIC2 52-59, 70, 78, 79 (others NaN). Score = `xr(Bw_i·W)`.
- **Variants:** the 13-week change in `GASREGW`; the pass-through gap (21-session wholesale change minus 4-week retail change: the pump-price rise still to come); `OIL` in place of gasoline; an all-stock version.
- **Predictions:** positive; stronger for discount retail and restaurants (inside SIC2 53 and 58). Doubt it if it equals the `OIL` leg of MA19.
- **Closest known factor / old idea:** MA19.
- **Priority:** B.

#### MA59 · `oil_roll_yield_producers` — backwardation, contango and oil-exposed stocks
- **Thesis:** An oil curve in backwardation signals scarce inventories; contango signals a glut. USO holds futures, so its return against spot shows the roll yield. Producers' fortunes over the next months depend on scarcity, which the futures curve may read better than the stock market.
- **Origin:** adapted from Gorton, Hayashi & Rouwenhorst (2013, from memory).
- **Type · horizon:** state × exposure · 1-3 months
- **Inputs:** USO bars [C]; `DCOILWTICO` through `asof` [C].
- **Construction:** with *d\** the latest spot date known: `RY = Σ g_USO over the 63 sessions to d* − (ln WTI[d*] − ln WTI[d*−63])`. `state = zt(RY; 1,260)`. Score = `xr(Bw_i(OIL)·state)`.
- **Variants:** 21, 63, 126 sessions; UNG against `DHHNGSP` for gas; ranked within SIC2 13 and 29 only.
- **Predictions:** positive. Doubt it because USO changed what it holds in 2020-04 (several contract months), so `RY` is not comparable across that date; run 2012-2019 and 2020-2023 with separate `zt` windows.
- **Closest known factor / old idea:** MA19.
- **Priority:** C.

#### MA60 · `copper_gold_ratio_cyclicals` — copper against gold as a growth barometer
- **Thesis:** Copper relative to gold sets industrial demand against fear, and it tends to lead bond yields. A rise favours cyclical stocks, and holders of individual cyclical names follow with a delay.
- **Origin:** new (a practitioner indicator).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** a copper or base-metals ETF from the bars (CPER, from about 2011-11, or DBB, from 2007: check the first bar and select by `security_id`); GLD bars [C]. Fallback: `PCOPPUSDM` (monthly, stale).
- **Construction:** `CG = g_copper − g_GLD`. `T = Σ CG over 42 sessions / (σ_CG·√42)`. Score = `xr(Bw_i(CYC)·T)`.
- **Variants:** 21, 42, 63 sessions; the stock's exposure to `CG` itself.
- **Predictions:** weakly positive. Doubt it if MA31 or MA19 already contains it.
- **Closest known factor / old idea:** MA19, MA31.
- **Priority:** C.

#### MA61 · `flight_to_safety_unwind` — the stocks bought as shelters give back when the VIX curve normalises
- **Thesis:** In stress, investors overpay for stocks that hold up — low credit exposure, bond-like, insensitive to volatility — and oversell the rest. While stress builds the flight continues. Once the VIX curve returns to its normal shape the flight unwinds and the shelters give back.
- **Origin:** new; flight-to-safety episodes as in Baele, Bekaert, Inghelbrecht & Wei (2020, from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** VIX, VIX3M [C]; SPY, TLT, HYG, IEF bars [C].
- **Construction:**
  1. `SAFE_i` = mean of `xr(−Bw_i(CRD))`, `xr(Bw_i(VOL))` and, only when the 63-session SPY-TLT correlation is negative, `xr(Bw_i(DUR))`.
  2. Phase, with `r = VIX/VIX3M` at *d*: **build** (`U = +1`) when `r > 1` and VIX is at or above its level 5 sessions earlier; **unwind** (`U = −1`) for 21 sessions from the first session `r` falls back below 1 after at least 3 sessions above it, while VIX stays above its 252-session median; otherwise `U = 0`.
  3. Score = `U·xr(SAFE_i)`.
- **Variants:** the unwind leg only; threshold 0.95; an unwind trigger of VIX 20% below its 21-session high; 10, 21, 42 sessions.
- **Predictions:** positive; the unwind leg carries most of it. Doubt it for the number of episodes (2015-08, 2016-02, 2018-02, 2018-12, 2020-03 and a few in 2022: under ten).
- **Closest known factor / old idea:** PR28 (the sell-off's price losers lead the rebound). Here safety is defined from macro exposures and the trigger from the VIX curve.
- **Priority:** B.

## D. ETFs as information about stocks

The card has no ETF holdings, flows or share counts, so every link from an ETF to a stock here comes from return regressions. Since those regressions are run on the stock's residual after its SIC2 industry, the loadings measure membership of groups *finer than or cutting across* SIC2, which is what the neutraliser leaves.

#### MA62 · `etf_volume_shock_reversal` — moves that arrived with heavy ETF volume come back
- **Thesis:** Sector and industry ETFs move on flows as well as news. A large ETF move on abnormal ETF volume is more likely a flow. Arbitrage passes it to the stocks in the basket, and the price impact fades within days. Stocks that moved with the ETF on such a day, without unusual volume of their own, should give the move back.
- **Origin:** adapted from Ben-David, Franzoni & Moussawi (2018, checked): the price impact of ETF arbitrage decays after a few days.
- **Type · horizon:** reversal · days
- **Inputs:** returns and dollar volume of the ETF set J = the sector SPDRs plus SMH, IBB, XBI, OIH, XOP, KBE, KRE, XHB, ITB, XRT, GDX [C]; stock returns and dollar volume to *d*.
- **Construction:**
  1. Every 21 sessions, map each stock to `E(i)`, the ETF in J whose daily returns correlate most with `x_i` over 252 sessions (as `_px_bars.map_from_returns`). `h_i` = 252-session slope of `x_i − b_i·mkt` on `g_E⊥`.
  2. `AV_E[s] = ln(dv_E[s] / median dv_E over s−63 … s−1)`; `AVo_i[s]` the same for the stock.
  3. Flow day for E: `AV_E[s] > 0.5` and `|g_E⊥[s]| > σ_F`.
  4. `raw_i = −Σ_{s = d−2 … d} h_i·g_E⊥[s]·1{flow day}·clip(1 − AVo_i[s]/AV_E[s], 0, 1)`.
  5. Score = `xr(raw)`.
- **Variants:** 1, 3, 5 sessions; thresholds 0.3 and 0.7; the opposite test on TLT, USO and GLD (for macro ETFs, heavy volume should mark information and so *continuation* of `IMP`); evaluated with and without industry neutralisation, since all stocks mapped to one ETF share a sign.
- **Predictions:** positive; stronger in half L, where ETF arbitrage is most active. Doubt it if flow days and other days revert equally.
- **Closest known factor / old idea:** `dx_footprint_rev` (0.84) and `dx_basket_footprint_rev` (0.66), both from intraday bars. This is a daily-bar version keyed on the ETF's own volume.
- **Priority:** B.

#### MA63 · `subindustry_etf_momentum` — industry momentum below the level the neutraliser removes
- **Thesis:** Industry momentum is strong, but the neutraliser removes it at SIC2 level. Industry ETFs define groups finer than SIC2 and cutting across it: semiconductors, biotech, regional banks, oil services, homebuilders, retailers, gold miners. A stock's residual return, after its SIC2 industry, still loads on these groups, and the groups have momentum of their own.
- **Origin:** adapted from Moskowitz & Grinblatt (1999, from memory); using ETF spreads to get below SIC2 is new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** bars of industry ETFs [C]: SMH, IBB, XBI, OIH, XOP, KBE, KRE, XHB, ITB, XRT, GDX, plus any other security typed `ETF` with at least 756 sessions of bars and a median dollar volume above $5M at the date of use, whose `name` marks it as a single US industry fund. The list is fixed from names before any returns are seen.
- **Construction:**
  1. Spread `s_j` = residual of `g_j` on `g_SPY` and on the sector SPDR most correlated with *j* (252-session regression ending the session before).
  2. Loadings `L_ij`: `[joint]` ridge regression of weekly `e_i` on all `s_j`, 504 sessions.
  3. `raw_i = Σ_j L_ij·Σ s_j over d−125 … d`. Score = `xr(raw)`.
- **Variants:** windows 21, 63, 126, and 252 skipping the last 21; the top loading only; the card's eleven ETFs only.
- **Predictions:** positive; the 126-session and 252-skip-21 windows strongest; strongest where SIC2 is mixed (13, 28, 36, 60, 73). Check first that the spreads explain something: the mean R² of `e_i` on the spreads should exceed 2%. Doubt it if it does not.
- **Closest known factor / old idea:** industry momentum (removed at SIC2 by the neutraliser); PA21 (momentum in newly formed statistical co-movement).
- **Priority:** A. A strong known effect, cut so the neutraliser cannot take it out.

#### MA64 · `style_etf_daily_continuation` — yesterday's style move continues
- **Thesis:** Daily factor returns are positively autocorrelated, because large investors trade style baskets over several days. Style ETFs give a traded, real-time measure of a style move, and a stock's loading on them says whether it is in the basket.
- **Origin:** adapted from factor momentum (Ehsani & Linnainmaa 2022; Gupta & Kelly 2019; both from memory), at daily frequency.
- **Type · horizon:** drift · days
- **Inputs:** MTUM and VLUE (2013-04), QUAL (2013-07), USMV (2011-10), IWF, IWD, SPY bars [C]; opens [O] for a variant.
- **Construction:** spreads `g_MTUM − g_SPY`, `g_IWD − g_IWF`, `g_QUAL − g_SPY`, `g_USMV − g_SPY`. Loadings `L_ij`: `[joint]` ridge of daily `e_i` on the spreads with one lag, 252 sessions. `raw_i = Σ_j L_ij·s_j[d]`. Score = `xr(raw)`. Before 2013-07 only the value and low-volatility spreads exist.
- **Variants:** sums over 1, 3, 5 sessions; today's overnight spread returns [O]; the `LAGF` form of MA10 on the spreads; `g_VLUE − g_SPY` for value.
- **Predictions:** positive and small. The low-volatility leg should vanish under the neutraliser; if it is the only leg that works, the result is a neutralisation leak.
- **Closest known factor / old idea:** MA10; PA20 (continuation of mid-spectrum eigenportfolios).
- **Priority:** B.

#### MA65 · `style_etf_shock_fade` — a violent style move on heavy volume reverts
- **Thesis:** A violent multi-day move in a style spread on heavy ETF volume is the footprint of forced de-risking by quantitative investors. Such episodes have reverted within one to two weeks.
- **Origin:** adapted from Khandani & Lo (2011, from memory) on August 2007.
- **Type · horizon:** reversal · weeks
- **Inputs:** as MA64, plus the style ETFs' dollar volume.
- **Construction:** for each style spread: `c_j = Σ s_j over 5 sessions`, `zc_j = c_j / (σ_j·√5)`. Trigger: `|zc_j| > 2.5` and the ETF's 5-session mean dollar volume above its 63-session median. `raw_i = −Σ_j L_ij·c_j·1{trigger}`. Hold 10. Score = `xr(raw)`.
- **Variants:** thresholds 2 and 3; hold 5, 10, 21; no volume condition.
- **Predictions:** positive. Doubt it if there are fewer than 15 triggers in the window.
- **Closest known factor / old idea:** the reverse of MA64 at the extremes.
- **Priority:** C.

#### MA66 · `cap_vs_equal_weight_etf_spread` — rotation down the size scale inside an industry
- **Thesis:** A cap-weighted and an equal-weighted ETF on the same industry differ by the relative return of its small names. When the equal-weighted fund pulls ahead, money is moving down the size scale in that industry, and such rotations run for weeks.
- **Origin:** new.
- **Type · horizon:** momentum · weeks
- **Inputs:** the pairs (XOP, XLE), (KBE, XLF), (XBI, IBB), (XHB, ITB), and (RSP, SPY) if RSP is in the bars [C]; the first of each pair is the equal-weighted fund.
- **Construction:** `q_p = g_equal − g_cap`, purged of SPY. `L_ip`: `[joint]` weekly loading of `e_i` on the `q_p`, 504 sessions. `raw_i = Σ_p L_ip·Σ q_p over 21 sessions`. Score = `xr(raw)`.
- **Variants:** 10, 21, 42 sessions; the sign reversed at 5 sessions.
- **Predictions:** weakly positive. Doubt it because the size neutraliser removes most of what it measures.
- **Closest known factor / old idea:** size (neutralised); MA63.
- **Priority:** C.

#### MA67 · `country_etf_momentum_returns_beta` — foreign markets' momentum through return-based exposure
- **Thesis:** Foreign markets' medium-term moves reach US firms with business abroad over one to three months, as the old segment-weighted result showed. Return-based exposure gives a version that needs no statements and uses only closes known at 15:30.
- **Origin:** adapted from old `dx_geo_segment_mom` and from Li, Richardson & Tuna (2014, from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** EFA, EEM, EWJ, EWG, FXI, EWZ, SPY bars to *d* [C].
- **Construction:** `[joint]`, `[756]` exposures on the six purged country returns; `Bw_i(c)`. `raw_i = Σ_c Bw_i(c)·Σ g_c⊥ over d−62 … d`. Score = `xr(raw)`.
- **Variants:** 21, 63, 126 sessions; EFA and EEM only; un-demeaned `B`; an EM-stress form (`g_EEM − g_EFA`, `g_EMB − g_IEF`).
- **Predictions:** positive; weaker than the segment version, because return-based exposure is noisier, but with honest timing. Doubt it if exposures do not persist.
- **Closest known factor / old idea:** `dx_geo_segment_mom` (2.01 best, 1.28 median, same-day close). MA16 is the one-day form from the open.
- **Priority:** B.

#### MA68 · `leveraged_etf_rebalance_fade` — the close pushed by leveraged funds comes back the next day
- **Thesis:** Leveraged and inverse ETFs must trade in the direction of the day's move near the close to reset their leverage, bull and bear funds alike. Where these funds are large relative to the stocks' own volume, the close is pushed further in the day's direction and part of it is given back the next day.
- **Origin:** Cheng & Madhavan (2009, from memory); Tuzun (2013, Federal Reserve working paper, checked); Barbon, Beckmeyer, Buraschi & Moerke (checked: end-of-day momentum that reverts at the next open).
- **Type · horizon:** reversal · days
- **Inputs:** dollar volume of leveraged and inverse funds: securities typed `ETF` or `ETN` whose `name` contains "2X", "3X", "Ultra", "UltraPro", "UltraShort", or "Daily" with "Bull" or "Bear"; leverage *k* parsed from the name (2, 3, −1, −2, −3) [C]. Stock `last_1530` and, where it exists, the benchmark ETF's `last_1530` [1530].
- **Construction:**
  1. Each leveraged fund is assigned the benchmark S (among SPY, QQQ, IWM, the sector SPDRs and the industry ETFs of MA62) with the highest absolute correlation of daily returns over 252 sessions.
  2. Intensity `I_S[d] = Σ over funds on S of (k² − k)·(21-session median dollar volume) / Σ over stocks mapped to S of their 21-session median dollar volume`. Fund assets are not on the card; dollar volume stands in for them.
  3. Stocks are mapped to S with loading `h_i` as in MA62. For SPY, QQQ and IWM every stock is mapped, with `h_i` replaced by `xr(ln(mcap_i/dv_i)) + 0.5`.
  4. The day's move by 15:30: `m_S[t] = g_S^1530[t]` where S has a 15:30 price, otherwise the dollar-volume-weighted mean of the mapped stocks' returns from the close of *d* to `last_1530`.
  5. `raw_i = −I_S·m_S[t]·h_i`. Score = `xr(raw)`. Hold 1.
- **Variants:** only `|m_S|` above 1.5 of its standard deviation; sector groups only; index groups only; a lagged form from the full-day move of *d* (to show what 15:30 timing is worth).
- **Predictions:** positive; stronger where `I_S` is high (semiconductors, biotech, gold miners, regional banks, energy) and on large-move days. Doubt it if `I_S` ranks groups implausibly (the volume proxy has failed).
- **Closest known factor / old idea:** the last-half-hour reversal ideas (`ix_rev_last30`); here the reversal is predicted from the leveraged funds' footprint.
- **Priority:** B.

#### MA69 · `new_exposure_underreaction` — the market still uses a stock's old macro sensitivity
- **Thesis:** When a stock's macro exposure changes — a new hedging programme, an acquisition, a shift in business mix — investors go on using the old sensitivity. The stock's reaction to the next macro moves is then too small in the direction of the *change* in exposure.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** factor series [C].
- **Construction:** for F in {`LVL`, `CRD`, `OIL`, `USD`}: `new` = the `[D]` slope over the 126 sessions ending *d*−5; `old` = the standard `B_i(F)` from the 504 sessions before those. `ΔB = new − old`, set to 0 where `|ΔB|` is below one combined standard error. `raw_i = Σ_F ΔB_i(F)·(Σ F⊥ over d−4 … d) / σ_F`. Score = `xr(raw)`.
- **Variants:** recent windows 63, 126, 252; 10-session shocks; sign flips only (`new` and `old` of opposite sign, both with `|t| > 1.5`).
- **Predictions:** positive, weak. Check first that `ΔB` carries information: it should predict the next 126-session beta beyond `old`. Doubt it if it does not.
- **Closest known factor / old idea:** MA1-MA8 use the level of exposure; this uses its change. PR35 (a jump in market beta).
- **Priority:** B.

#### MA70 · `subindustry_overnight_gap` — a stock that did not gap with its sub-industry
- **Thesis:** A sub-industry's ETF gaps at the open on a peer's earnings, a foreign competitor or a commodity move. Stocks in the group that did not gap with it follow later. The ETF's overnight move is known at 09:30.
- **Origin:** new; the open-based counterpart of the old slow-follower ideas.
- **Type · horizon:** drift · days
- **Inputs:** opens on *t* of the industry ETFs of MA63, the sector SPDRs and SPY [O]; stock opens [O].
- **Construction:** overnight spreads `s_j^on[t]`, using the purge coefficients of MA63 on overnight returns. `raw_i = Σ_j L_ij·s_j^on[t]` with `L_ij` from MA63 (data to *d*). Take the residual on `e_on_i[t]`. Score = `xr`. Hold 1. NaN for a stock whose own `|e_on_i[t]|` exceeds 4·`σe_i` (it may be the cause of the gap).
- **Variants:** orthogonal to `e_1530_i[t]`; the top loading only; only ETFs with median dollar volume above $20M (their opening prints are reliable).
- **Predictions:** positive; stronger in half S and in earnings season (cross-source). Doubt it if thin ETF opening prints drive it.
- **Closest known factor / old idea:** `dx_intraday_delay_d_etf` (0.62), `dx_delay_gated_catchup` (0.58), both from intraday bars. This needs opens only and works below SIC2.
- **Priority:** B.

---

## Conditioners

No sign is predicted. Each is a market-level series (the same for every stock on a day) or a stock-level descriptor, meant as an input to the later model. All market-level series use values known at 15:30 on *t* under the card's rules.

#### MAC1 · `vix_level_regime` — the level of VIX against its own history
- **Thesis:** The return to providing liquidity rises with VIX.
- **Origin:** Nagel (2012, checked).
- **Type · horizon:** conditioner · daily
- **Inputs:** VIX [C].
- **Construction:** `zt(ln VIX[d]; 504)` and its percentile over 1,260 sessions.
- **Variants:** VXN, RVX; windows 252, 504, 1,260.
- **Strengthens / weakens:** strengthens residual reversal and pairs; weakens momentum and slow drift signals (crash risk).
- **Closest known factor / old idea:** PRC1 uses realised volatility from bars; this is implied.
- **Priority:** A.

#### MAC2 · `vix_term_structure` — the shape of the VIX curve
- **Thesis:** An inverted curve marks acute stress; a high 9-day VIX against the 30-day marks a priced event.
- **Origin:** new as a conditioner here.
- **Type · horizon:** conditioner · daily
- **Inputs:** VIX9D, VIX, VIX3M, VIX6M, VIX1Y [C].
- **Construction:** `ln(VIX/VIX3M)`, `ln(VIX9D/VIX)`, `ln(VIX1Y/VIX)` at *d*; a dummy for `VIX/VIX3M > 1`; sessions since it last was.
- **Variants:** 5-session means.
- **Strengthens / weakens:** inversion strengthens reversal and weakens drift; `VIX9D/VIX` strengthens the event theses MA25-MA29; the phase variable of MA61.
- **Closest known factor / old idea:** none.
- **Priority:** A.

#### MAC3 · `vvix_and_skew` — the price of volatility-of-volatility and of tail protection
- **Thesis:** High VVIX and SKEW mean investors are paying up for protection against a break.
- **Origin:** new as a conditioner; the old library tested VVIX only as a beta (0.17).
- **Type · horizon:** conditioner · daily
- **Inputs:** VVIX, SKEW [C].
- **Construction:** `zt(ln VVIX; 504)`, `zt(SKEW; 504)`.
- **Variants:** 21-session changes.
- **Strengthens / weakens:** tail and crash-risk signals (PR21, PR22, PR45), crowded-long unwinds, lottery overpricing.
- **Closest known factor / old idea:** `dx_vix_vov_beta`.
- **Priority:** B.

#### MAC4 · `variance_risk_premium` — implied minus realised market variance
- **Thesis:** The gap between implied and realised variance tracks risk aversion.
- **Origin:** Bollerslev, Tauchen & Zhou (2009, from memory).
- **Type · horizon:** conditioner · daily
- **Inputs:** VIX [C]; SPY bars [C].
- **Construction:** `(VIX[d]/100)² − 252 × mean of g_SPY² over 21 sessions`; `zt` over 504.
- **Variants:** 63-session realised variance.
- **Strengthens / weakens:** strengthens risk-premium and quality signals; weakens speculative momentum.
- **Closest known factor / old idea:** MAC1.
- **Priority:** B.

#### MAC5 · `credit_spread_state` — the level and direction of credit spreads
- **Thesis:** The price of default risk changes how leverage, distress and quality are rewarded.
- **Origin:** standard.
- **Type · horizon:** conditioner · daily
- **Inputs:** `BAA10Y`, `DBAA`, `DAAA` [C]; HYG, IEF bars [C].
- **Construction:** `zt(BAA10Y; 1,260)`; its 21- and 63-session changes; `DBAA − DAAA`; the 63-session sum of `CRD`.
- **Variants:** the 252-session drawdown of cumulative `CRD`.
- **Strengthens / weakens:** leverage, distress and quality signals; MA43 against MA54; value in recoveries.
- **Closest known factor / old idea:** `dx_credit_to_equity`.
- **Priority:** A.

#### MAC6 · `financial_conditions` — NFCI and stress indexes from first prints
- **Thesis:** Tight financial conditions force crowded and levered positions to unwind together.
- **Origin:** the old holdings-based ideas used funding stress as the regime (1.22, 1.40).
- **Type · horizon:** conditioner · weekly
- **Inputs:** `NFCI`, `ANFCI`, `NFCILEVERAGE`, `STLFSI4`, `KCFSI` through `asof` [R].
- **Construction:** the latest first-print level; the 4-week real-time change (latest print minus the value four weeks earlier in the same vintage).
- **Variants:** sub-indexes; strict vintages only.
- **Strengthens / weakens:** crowding and holder-pressure signals, funding-sensitive stocks, short-squeeze signals.
- **Closest known factor / old idea:** `dx_hf_crowding_unwind`, `dx_own_press_stress`.
- **Priority:** A.

#### MAC7 · `funding_stress_and_quarter_end` — short-term funding spreads and the calendar of balance-sheet dates
- **Thesis:** Funding tightens at quarter-ends and in stress, when dealers shrink their balance sheets.
- **Origin:** new as a conditioner.
- **Type · horizon:** conditioner · daily
- **Inputs:** `DCPF3M`, `DTB3`, `TEDRATE` (to 2022-01), `RRPONTSYD`, `SOFR` (2018 on), `DFF` [C / R].
- **Construction:** `zt(DCPF3M − DTB3; 504)`; a flag for the last 3 and first 2 sessions of a quarter; the jump in `RRPONTSYD` against its 21-session mean; `SOFR − DFF`.
- **Variants:** month-ends.
- **Strengthens / weakens:** short-horizon reversal and closing-price signals near quarter-end; crowding unwinds.
- **Closest known factor / old idea:** MAC6.
- **Priority:** B.

#### MAC8 · `curve_and_policy_regime` — where policy stands
- **Thesis:** Rate-linked relations are muted at the floor and change between hiking and cutting cycles.
- **Origin:** the brief's regime-break pitfall.
- **Type · horizon:** conditioner · daily
- **Inputs:** `DGS10`, `DGS3MO`, `DGS2`, `DFEDTARU`, `DFEDTARL` [C].
- **Construction:** `DGS10 − DGS3MO` and a dummy for inversion; a floor dummy (`DFEDTARU ≤ 0.25`); the change in the target over 126 sessions (hiking, on hold, cutting); `DGS2` minus the target midpoint.
- **Variants:** sessions since the last target change.
- **Strengthens / weakens:** all rate-exposure theses (MA1-MA3, MA24, MA56); value against growth; financials' signals.
- **Closest known factor / old idea:** none.
- **Priority:** A.

#### MAC9 · `stock_bond_correlation` — whether bonds hedge stocks
- **Thesis:** The sign of the stock-bond correlation tells whether rate moves are read as growth news or as discount-rate news.
- **Origin:** Campbell, Pflueger & Viceira (2020, from memory).
- **Type · horizon:** conditioner · daily
- **Inputs:** SPY, TLT bars [C].
- **Construction:** the 63-session correlation of `g_SPY` and `g_TLT`; its sign; its 252-session version.
- **Variants:** from weekly returns.
- **Strengthens / weakens:** it flips the expected sign of bond-proxy and inflation ideas (MA37, MA42, MA61) and changes what "defensive" means.
- **Closest known factor / old idea:** used inside `dx_inflation_beta_signed`.
- **Priority:** A.

#### MAC10 · `macro_calendar_flags` — where the day sits in the macro calendar
- **Thesis:** Risk premia, attention and liquidity change around scheduled announcements.
- **Origin:** Savor & Wilson (2014, checked); Hirshleifer & Sheng (2022, checked): on macro-news days the reaction to earnings is stronger and the drift after them weaker.
- **Type · horizon:** conditioner · daily
- **Inputs:** `releases.parquet`, `fomc.parquet`.
- **Construction:** dummies: A-day today, A-day tomorrow, FOMC day, minutes day; sessions to the next scheduled FOMC; week of the FOMC cycle (as `fl_calendar.fomc_cycle_week`); the number of headline releases today and in the next 5 sessions.
- **Variants:** by release type.
- **Strengthens / weakens:** earnings-day and post-earnings signals, beta and risk-premium signals (stronger on A-days), reversal (pre-event de-risking).
- **Closest known factor / old idea:** `dx_aday_beta_gate`, `dx_fomc_cycle_xs`.
- **Priority:** A.

#### MAC11 · `macro_share_of_dispersion` — how much of the day's cross-section is macro
- **Thesis:** On some days stocks are sorted by macro exposure, on others by their own news. Stock-specific signals work less well on the first kind.
- **Origin:** new.
- **Type · horizon:** conditioner · daily
- **Inputs:** exposures `Bw_i(F)` for F in {`LVL`, `CRD`, `OIL`, `USD`, `GLD`, `VOL`, `CYC`}; `e_i[d]`.
- **Construction:** the R² of the cross-sectional regression of `e_i[d]` on the seven exposures, over `U`; its 21-session mean; `zt` over 504.
- **Variants:** the R² on overnight residuals of *t* [O].
- **Strengthens / weakens:** strengthens MA1-MA20 and MA20's edge over plain reversal; weakens news, earnings-drift and analyst signals.
- **Closest known factor / old idea:** PRC3 (dispersion), PRC4 (average correlation), from bars alone.
- **Priority:** A.

#### MAC12 · `epu_level` — economic policy uncertainty
- **Thesis:** Under high uncertainty investors weight firm news less and prices adjust more slowly.
- **Origin:** Baker, Bloom & Davis (2016, from memory); Zhang (2006, from memory) on information uncertainty.
- **Type · horizon:** conditioner · daily
- **Inputs:** `USEPUINDXD` through `asof` [R].
- **Construction:** `zt(21-session mean of ln EPU; 1,260)`; its 63-session change.
- **Variants:** a 5-session mean for spikes.
- **Strengthens / weakens:** momentum and drift signals (stronger under uncertainty); MA52.
- **Closest known factor / old idea:** `dx_uncertainty_beta`.
- **Priority:** B.

#### MAC13 · `margin_debt_and_free_credit` — the speculative climate
- **Thesis:** Fast growth in margin debt marks a speculative climate in which lottery-like and retail-heavy stocks are overpriced.
- **Origin:** Baker & Wurgler (2006, from memory) on sentiment and the cross-section.
- **Type · horizon:** conditioner · monthly
- **Inputs:** `finra_margin.parquet` through `asof(..., vintages=margin.load())`; known the first session after the 21st of the next month (estimated); one vintage only, so values include later revisions.
- **Construction:** 12-month growth in margin debt; margin debt over free credit balances; `zt` over 120 months.
- **Variants:** 3-month growth; a 5-session safety lag.
- **Strengthens / weakens:** lottery, retail-flow and short-interest signals (the short legs); speculative reversal after the climate turns.
- **Closest known factor / old idea:** PRC7 (market-wide speculative trading from volume).
- **Priority:** B.

#### MAC14 · `put_call_ratio` — option-market sentiment, to 2019 only
- **Thesis:** Extreme put buying marks fear that reverses.
- **Origin:** standard.
- **Type · horizon:** conditioner · daily
- **Inputs:** `cboe_putcall.parquet` (ends 2019-10-04) [C].
- **Construction:** `zt(10-session mean of the equity put/call ratio; 504)`.
- **Variants:** the index ratio; the total ratio.
- **Strengthens / weakens:** reversal after fear. Usable in 2012-2019 only, so of little value to a model trained on the full window.
- **Closest known factor / old idea:** MAC1.
- **Priority:** C.

#### MAC15 · `sector_etf_correlation` — how much the sectors move as one
- **Thesis:** When sectors move together the market is trading one risk-on, risk-off factor, and there is less cross-sectional information to trade.
- **Origin:** new at sector level.
- **Type · horizon:** conditioner · daily
- **Inputs:** the nine original sector SPDRs [C].
- **Construction:** the mean pairwise 21-session correlation of their daily returns; the cross-sectional standard deviation of their 21-session returns.
- **Variants:** 63 sessions.
- **Strengthens / weakens:** industry-relative and pairs signals (weaker when correlation is high); MA63.
- **Closest known factor / old idea:** PRC4 (stock-level average correlation).
- **Priority:** B.

#### MAC16 · `dollar_and_oil_regime` — trend and volatility of the dollar and oil
- **Thesis:** A strong dollar trend or an oil shock changes which fundamentals matter for exporters and energy-linked firms.
- **Origin:** new as a conditioner.
- **Type · horizon:** conditioner · daily
- **Inputs:** UUP, USO bars [C]; OVX, `EVZCLS` [C].
- **Construction:** 126-session sums of `g_UUP` and `g_USO` over their standard deviations; `zt(ln OVX; 504)`; `zt(ln EVZ; 504)`.
- **Variants:** `DTWEXBGS` for the dollar (weekly).
- **Strengthens / weakens:** foreign-sales and geographic signals, energy and transport signals, MA5, MA18, MA58.
- **Closest known factor / old idea:** `dx_fx_sales_shock`.
- **Priority:** B.

#### MAC17 · `stock_macro_r2` — how much of a stock is macro
- **Thesis:** For a stock that trades as a macro proxy, firm-specific signals carry less and macro signals more.
- **Origin:** new.
- **Type · horizon:** conditioner · stock-level, slow
- **Inputs:** factor series [C]; stock returns.
- **Construction:** the R² of weekly `e_i` on the purged {`LVL`, `CRD`, `OIL`, `USD`, `GLD`, `VOL`} over 504 sessions (adjusted for six regressors); its change from the value 504 sessions earlier.
- **Variants:** 252 sessions; per factor.
- **Strengthens / weakens:** strengthens MA1-MA20; weakens news, earnings and analyst signals; the change marks a stock being drawn into macro baskets.
- **Closest known factor / old idea:** PRC10 (idiosyncratic share against the market).
- **Priority:** A.

#### MAC18 · `stock_macro_beta_vector` — the exposures themselves as features
- **Thesis:** A model can learn interactions between a stock's exposures and the market states above that no hand-built score covers.
- **Origin:** the brief's third route (macro as a conditioner).
- **Type · horizon:** conditioner · stock-level, slow
- **Inputs:** as the shared definitions.
- **Construction:** `Bw_i(F)` and `tB_i(F)` for F in {`LVL`, `SLP`, `REAL`, `CRD`, `OIL`, `USD`, `GLD`, `VOL`, `CYC`}, plus `S_i` of MA26.
- **Variants:** `[756]`; cross-sectional ranks.
- **Strengthens / weakens:** to be interacted with MAC5, MAC8, MAC9, MAC20 and MAC21.
- **Closest known factor / old idea:** the betas inside `dx_macro_shock_diffusion`.
- **Priority:** A.

#### MAC19 · `macro_beta_instability` — exposures that will not sit still
- **Thesis:** When a stock's macro exposure is unstable, exposure × shock signals and pairs built on it are less reliable.
- **Origin:** new.
- **Type · horizon:** conditioner · stock-level, slow
- **Inputs:** factor series [C]; stock returns.
- **Construction:** for each factor, the standard deviation of the `[D]` 126-session slope sampled every 21 sessions over the last 756; averaged over factors after scaling each by its cross-sectional median.
- **Variants:** the share of sign changes.
- **Strengthens / weakens:** weakens MA1-MA20 and pairs signals; a gate for MA69.
- **Closest known factor / old idea:** PR34 (uncertain market betas).
- **Priority:** B.

#### MAC20 · `activity_regime` — the state of the economy as known in real time
- **Thesis:** The pay-off to cyclical, value, quality and momentum signals differs between recoveries, expansions and slowdowns.
- **Origin:** Chordia & Shivakumar (2002, from memory).
- **Type · horizon:** conditioner · daily to monthly
- **Inputs:** `ESI` of MA31; `CFNAIMA3`, `RECPROUSM156N`, `SAHMREALTIME` through `asof` [R] (the Sahm series has vintages from 2019-09 only; use strict mode).
- **Construction:** `zESI`; the first-print `CFNAIMA3`; the recession probability as then published; the 63-session change of each.
- **Variants:** `WEI` from 2020.
- **Strengthens / weakens:** cyclical and value signals (stronger in recoveries), quality and defensive signals (stronger in slowdowns), momentum (weaker at turns).
- **Closest known factor / old idea:** `dx_nowcast_cyclical`.
- **Priority:** A.

#### MAC21 · `inflation_regime` — the level and direction of inflation as known in real time
- **Thesis:** Under high or rising inflation, pricing power, duration and commodity exposure matter more.
- **Origin:** new as a conditioner.
- **Type · horizon:** conditioner · monthly
- **Inputs:** `CPILFESL`, `CPIAUCSL` through `asof` [R]; `T10YIE`, `T5YIFR` [C]; `ISI` of MA32.
- **Construction:** the 3-month annualised change in core CPI minus its 12-month change (first prints); `zt(T10YIE; 1,260)`; `zISI`.
- **Variants:** `MEDCPIM158SFRBCLE`, sticky CPI.
- **Strengthens / weakens:** margin, pricing-power and inventory signals; MA3, MA32, MA42.
- **Closest known factor / old idea:** `dx_inflation_beta_signed`.
- **Priority:** B.

#### MAC22 · `style_and_leverage_flow_state` — crowding seen through style and leveraged ETFs
- **Thesis:** A sharp drawdown in a style ETF marks de-leveraging by investors who hold that style; heavy leveraged-fund activity marks a closing price pushed by mechanical flows.
- **Origin:** Daniel & Moskowitz (2016, from memory) on momentum crashes; MA68.
- **Type · horizon:** conditioner · daily
- **Inputs:** MTUM, USMV, QUAL, SPY bars [C]; the leveraged funds of MA68.
- **Construction:** the 21-session drawdown and 63-session return of `g_MTUM − g_SPY` and of `g_USMV − g_SPY`; the style ETFs' abnormal dollar volume; `I_S` of MA68 per stock.
- **Variants:** `IWF − IWD` before 2013.
- **Strengthens / weakens:** weakens momentum after a momentum-ETF drawdown; strengthens closing-price and next-day reversal signals where `I_S` is high; a gate for MA65.
- **Closest known factor / old idea:** PRC19 (a signal's own recent volatility).
- **Priority:** B.

---

## Cross-source ideas

*Each needs a source outside the macro card. Listed briefly for the cross-source agent.*

1. **Geographic sales × the country ETF's overnight gap** (fundamentals: segment sales). The honest 15:30 form of old `dx_geo_segment_mom` (2.01): weight each country ETF's overnight return on *t* [O] by the firm's sales share in that region, net of the stock's own overnight move. MA16 with real exposures. Also the 1-3 month form on closes to *t*−1.
2. **Foreign sales × currency moves, timed to earnings** (fundamentals, earnings dates). The quarter-average change in the dollar against a year earlier is known in real time; it forecasts the translation hit to reported revenue. Trade it in the weeks before the earnings date, where old `dx_fx_sales_shock` (0.14) held it all the time.
3. **Accounting duration × real-yield shocks** (fundamentals). MA1 and MA3 with duration from statements (FQ62) in place of a yield beta; and the difference between the two duration measures as a signal of its own.
4. **Floating-rate debt and cash holdings × the short-rate path** (fundamentals, filings text). Interest expense on floating debt and interest income on cash follow `DGS2` and the target with a known lag (Ippolito, Ozdagli & Perez-Orive 2018, from memory). MA24 with real exposures.
5. **Leverage, coverage and near-term maturities × credit shocks** (fundamentals). Old `dx_credit_to_equity` (0.65) with MA4's 15:30 credit shock and better statement inputs (the refinancing wall, interest coverage).
6. **Pension deficits × long yields** (fundamentals, filings). A firm with a large defined-benefit deficit gains when the discount rate rises. Exposure = deficit over market cap; shock = the 63-session change in `DBAA` or `DGS30`.
7. **Bank balance sheets × rate moves** (fundamentals for banks). Securities portfolio duration, the share of non-interest-bearing deposits and loan mix as the exposure in MA2 and MA56, in place of return betas.
8. **Pricing power × input-cost surprises** (fundamentals). Gross-margin stability as the exposure to the prices-paid and PPI news of MA32 and MA35: firms with weak pricing power lose after an upside surprise.
9. **Labour intensity × wage surprises** (fundamentals). Employees per dollar of revenue times the surprise in average hourly earnings and the employment cost index.
10. **Inventories × commodity changes** (fundamentals). Inventory-holding gains and losses for refiners, metals and food processors after a commodity move; LIFO against FIFO users.
11. **Hedging disclosures × commodity, rate and currency shocks** (filings text). Firms that say they hedge should have the smaller reaction; the gap between disclosed hedging and the return-based exposure of MAC18 is a signal.
12. **Customer and supplier links × macro shocks** (company links). Pass MA5, MA18 and MA57 shocks one link down: suppliers to airlines, to homebuilders, to oil producers.
13. **Earnings on macro days** (earnings). Post-earnings drift and the announcement reaction conditional on MAC10 (Hirshleifer & Sheng 2022, checked: drift is much weaker for earnings announced on macro-news days).
14. **Analyst revisions after macro moves** (analyst actions). After a slope move, banks whose estimates have not yet been revised (MA56); after an oil move, producers and airlines whose estimates are stale (MA5, MA18).
15. **Holdings: true ETF baskets and crowded positions** (institutional holdings, N-PORT from 2019). Real ETF weights for MA62 and MA68 in place of return maps; old `dx_hf_crowding_unwind` (1.22) and `dx_own_press_stress` (1.40) with the regime measures MAC2, MAC6 and MAC7.
16. **Short interest × macro reversals** (short selling). Heavily shorted stocks with large exposure to a factor that has just broken its trend (MA13's trend-break form): squeeze risk.
17. **Region and government dependence** (fundamentals, filings). Headquarters state × the Dallas, Philadelphia and Empire surveys of MA35; share of revenue from government × EPU spikes and debt-ceiling stress (the 1-month bill yield `DGS1MO` against `DGS3MO`).
18. **Speculative climate × lottery and retail-heavy stocks** (prices, intraday retail flow). MAC13 and MAC14 as the gate on the price cluster's lottery signals (PR37-PR48) and on retail order imbalance.

## For the price agents

The brief for this cluster has no table of agents (there is one agent), so nothing was handed to another macro agent. Three ideas met along the way belong to the price cluster:

1. **Residual reversal with macro factors in the factor model:** add the purged `DUR`, `CRD`, `OIL`, `USD` and `GLD` to the model behind `rev_resid_5d` or PA2, and fade only what they leave unexplained.
2. **Residual momentum net of macro:** 12-month momentum of the part of `e` that MA19's macro-explained component does not cover.
3. **Sector-ETF slow followers at 15:30:** the stock's return to 15:30 against its sector ETF's (`last_1530` exists for XLE; the others need checking). The intraday counterpart of MA70.

## Open questions and data we lack

**Would change what can be tested**
- **Consensus forecasts** for the main releases. Every surprise here is either the market's reaction or a first print against its own trend. A history of survey medians (even for payrolls, CPI and GDP alone) would sharpen MA21 and MA30-MA36.
- **Fed funds futures or OIS** around FOMC statements, for policy surprises in the usual sense. MA22-MA24 use the 2-year yield and TLT.
- **ETF shares outstanding and net asset values**, for real flows and premiums. MA62 and MA68 infer flows from volume.
- **ETF holdings before 2019**, for real basket weights.
- **15:30 prices for more ETFs.** Checked for SPY, TLT, HYG, GLD, USO and XLE; missing for UUP and EWJ; unknown for the industry, style and country ETFs. A coverage table per ETF and year would settle which blocks can run their 15:30 variant. The same question for stocks in ranks 1,001-2,000, whose tick data was still loading.
- **Credit spreads.** The ICE BofA option-adjusted spreads are unusable (three years of history). Moody's Baa and HYG minus IEF stand in; a high-yield spread history from another source would help MA4, MA43, MA54.
- **A finer industry code.** SIC2 is coarse (see the first section). The 3- or 4-digit SIC would allow direct sub-industry mapping in MA33 and MA63 in place of ETF regressions.

**Would add theses**
- VIX futures and commodity futures curves (term structure and roll); the MOVE index for rate volatility (MA55 uses TLT's realised volatility); a Treasury term-premium series.
- The ISM surveys (not on FRED); the Treasury auction calendar and results; Fed speeches.
- Put/call ratios after 2019-10; FINRA margin statistics with their release dates and vintages.
- The SPF's dispersion measures. `surveys.parquet` holds medians only, so the brief's "disagreement as an uncertainty measure" cannot be built; the Philadelphia Fed publishes the dispersion files alongside the medians.
- Release-day values of the University of Michigan survey (FRED posts them about a month late, so `UMCSENT` and `MICH` are stale on release day).

**Questions about the tables**
- `releases.parquet` has no flag for the headline report among FRED's publication rows, and `fomc.parquet` has no scheduled/unscheduled flag. The rules in "Shared definitions" work around both; flags in the tables would be safer.
- For scheduled releases the *planned* date is what was known in advance. The tables hold actual dates. They differ only after shutdowns (2013-10, 2019-01), when the new dates were announced a few days ahead; eve-of-release positions on those dates should be checked by hand.
- EIA spot prices and the daily policy-uncertainty index reach FRED with a lag of days. `asof` handles it; MA18, MA58 and MA59 depend on that being right for backfilled observations (`known_est`).

## Appendix: what happened to the first pass

The first pass had 179 ideas.

| Outcome | Count |
|---|---|
| Kept as theses (MA1-MA70) | 70 |
| Kept as conditioners (MAC1-MAC22) | 22 |
| Merged into a kept thesis as a variant | 48 |
| Moved to cross-source ideas | 18 |
| Moved to the price agents | 3 |
| Removed | 18 |
| **Total** | **179** |

**Merged (48), with the thesis that now holds each:**
- Yield-curve principal components and curvature → MA2.
- Breakeven moves not explained by oil → MA3.
- High yield against investment grade (`HYG − LQD`); the Baa-Aaa quality spread → MA4.
- The miners' own factor (GDX net of gold); gold's dislocation from real yields → MA7.
- Plain continuation after a VIX shock; the VXX-to-VIX basis → MA9.
- Exposures to principal components of the macro factor set → MA10.
- Industry-ETF lead-lag in the Hong-Torous-Valkanov style → MA11.
- Trend breaks in crowded macro trades → MA13.
- Weekend and holiday accumulation of macro news → MA15.
- EM stress (`EEM − EFA`, `EMB − IEF`); a China-only factor → MA16 and MA67.
- Jet fuel and airlines; the Brent-WTI spread → MA18.
- A 60-session error-correction against macro factors; the macro-explained and unexplained parts of momentum → MA19.
- Pairs of stocks with different macro betas → MA20.
- The reversal of the statement-day move on the day after → MA23.
- Monetary momentum in the index; short-rate winners after the floor → MA24.
- Meetings with projections and press conferences; minutes days as events → MA22, MA25, MA26.
- The VIX build-up gate → MA28.
- GDP's later estimates and retail sales revisions → MA30.
- The advance GDP print against the last GDPNow; recession probability × defensiveness; the Weekly Economic Index → MA31.
- A housing-data chain (starts, permits, new home sales) → MA33.
- Prices paid as an input-cost squeeze → MA35.
- Bond-proxy overpricing (reach for yield); crowding of low-volatility ETFs → MA42.
- VVIX beta and variance-premium beta → MA46.
- Gold and euro volatility betas → MA48.
- A funding shock to financials → MA50.
- Asymmetric uncertainty beta → MA52.
- Small-cap and Nasdaq implied volatility against VIX → MA53.
- The level of the slope and curve inversion; insurers and long yields → MA56.
- The primary-secondary mortgage spread → MA57.
- The natural-gas roll yield → MA59.
- Paying up for hedges in stress → MA61.
- Heavy volume in macro ETFs as information → MA62.

**Removed (18), with the reason:**
1. Market beta held on announcement days: an exact repeat of `dx_aday_beta_gate`.
2. Volatility long in even FOMC weeks and short in odd ones: a repeat of `dx_fomc_cycle_xs`.
3. The level of VIX beta and VVIX beta: a repeat of `dx_vix_vov_beta`.
4. The unconditional daily uncertainty beta: a repeat of `dx_uncertainty_beta`.
5. Bond beta on FOMC days as a premium: a repeat of `dx_mp_exposure_premium`.
6. Timing the market from VIX, credit or the curve: the same score for every stock.
7. Small-cap against large-cap ETF lead-lag: removed by the size neutraliser.
8. Signals on the ICE BofA spreads: the data cannot support them.
9. A put/call alpha: the data ends in 2019 (kept as conditioner MAC14).
10. Exposure to money growth: no story that differs across stocks.
11. Treasury auction and refunding effects: no data.
12. Constrained firms after a futures-based policy surprise: no futures data, and the old version earned 0.01.
13. ETF premiums, discounts and creation flows: no net asset values or share counts.
14. An s-score of the stock against its sector ETF: PA1 and PA2 cover it.
15. The raw "implied minus actual" gap: it is mostly the stock's own short-term reversal; replaced throughout by `IMP⟂`.
16. Ideas on the ISM surveys: not in the data.
17. Crypto proxies as a risk-appetite factor: no clean instrument in the window.
18. Seasonal patterns in commodities (winter gas, summer gasoline) × exposure: no defensible reason for a delayed stock reaction.

## Notes on the card and brief

- **No table of agents.** The launch prompt says the brief has one; this brief does not (one agent covers the cluster).
- **The intraday card.** The macro card points to "the intraday card" for `last_1530`; there is no such file in `docs/alpha_research/cards/`. I took the field from `src/veyra/intraday/trades_features.py`.
- **SPF disagreement.** The brief suggests SPF disagreement as an uncertainty measure; `surveys.parquet` holds median forecasts only (`surveys.py` reads `medianLevel` and `medianGrowth`).
- **ETF selection in the old code.** The card says to select ETFs by `security_id`. `fl_flow.etf_returns` filters the bars by ticker. For 2012-2023 the ten tickers it uses look stable, but betas with warm-up before 2012 could pick up the other 2004 security that carried the HYG ticker. Worth a check before the old results are compared with the new ones.
- **Series count.** The card says 187 series in one place and 186 "in use" in another.
- **The FOMC statement is before 15:30.** The card lists it among same-day releases, which is right, but the brief's pitfalls speak only of lagging closes. MA22 relies on the statement-day move to 15:30 being usable the same day; that holds only where `last_1530` exists (SPY and TLT were checked).
