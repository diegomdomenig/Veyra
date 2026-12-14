# Veyra research programme: alpha ideas, infrastructure and roadmap

*Compiled December 2026 from ten parallel literature surveys (about 230 web searches plus direct reads of papers and Massive's docs), combined with what Phase 4 taught us. This document maps where to look, not a set of results: every idea still has to pass the protocol in §4 on the dev sample before it counts.*

**How to read this**
- §1 covers what Phase 4 taught us and the principles that follow from it.
- §2 is the research infrastructure to build. Most of the value comes from here, not from any single idea.
- §3 is the idea catalogue: about 175 ideas in ten families (A–J). Each one lists the build, the horizon, the data and a priority.
- §4 is the research protocol: how we avoid fooling ourselves.
- §5 is the data acquisition plan. Data availability does not filter any idea; missing data is listed as something to acquire.
- §6 is the roadmap in waves, with a shortlist to test first.
- §7 is a cross-family map of which ideas share machinery or overlap.

**Tags used in the catalogue**
- **Priority:** **P1** = test early (strong evidence in large caps, cheap, or unlocks other ideas); P2 = worth testing once the stack exists; P3 = low prior, a feature, or a benchmark only.
- **Data:** *have* = already in `data/` (daily OHLCV, VWAP, transaction counts, point-in-time shares outstanding, SIC, CIK, dividends, splits, ticker events, financials since about 2009, and the SEC filing index); *EDGAR* = free SEC data we have not pulled yet; *Massive* = endpoints already in our plan that we have not ingested; *Benzinga* = paid Massive partner add-ons; *vendor* = outside Massive.
- **Unverified references:** the surveys ran out of search budget partway through. Citations they could not open are marked *(unverified)*. Check them before relying on them.

---

## 1. Where we stand and the principles that follow

**What Phase 4 showed (dev 2005–2021).** Textbook Avellaneda–Lee PCA residual reversal and Engle–Granger pairs have real *gross* signal: Sharpe 0.71 and 0.58 at zero cost. At 5 bps per side they are negative (−0.43 and −0.12), because they turn over about 26% of the book per day and break even near 3 bps. The two strategies are only 0.2 correlated, but blending them does not rescue them. The literature agrees with this exactly: daily, unconditional, close-to-close reversal in large caps was largely competed away after decimalization, and what survives is conditional, slower, or better executed (family A).

**Principles**
1. **Breadth of orthogonal alphas beats one strong alpha.** IR ≈ IC × √breadth × TC (the transfer coefficient). Our nominal breadth is huge, so many weak, *uncorrelated* signals (rank IC 0.01–0.03 each), combined well, are the path to a high Sharpe. The acceptance test for any new alpha is its **marginal contribution to the combined book's net Sharpe**, not its standalone Sharpe.
2. **Alpha per unit of turnover is the currency.** Every signal gets an IC-decay curve. Fast signals are mainly worth having as *timing tilts* on slow positions, netted inside one optimizer, not as separate books. Daily rebalancing stays, but the portfolio is slowed down in construction (Gârleanu–Pedersen aim portfolio, bands, cost-aware optimizer) rather than by rebalancing less often.
3. **Information diversity before model diversity.** The most orthogonal sources are the ones prices cannot see: text, events, flows, links between firms and fundamentals. Prioritise new *information* over new transforms of OHLCV.
4. **Point-in-time or it didn't happen.** Universe, identifiers, filings (acceptance time), news (first-seen time) and LLM knowledge cutoffs all have to be point-in-time. Leakage tests run automatically (§4).
5. **Count every trial.** We will run thousands of configurations, so deflated Sharpe, PBO and a trial registry are mandatory, and the 2022–2026 holdout is opened once per research programme.
6. **Execution assumption.** Signals at close t trade at close t (same-close) for headline numbers, with next-close always reported. Several surveys recommend **next-day VWAP execution** as a third, realistic variant. Bid-ask bounce in close prices flatters reversal, so VWAP-to-VWAP evaluation is a required robustness check (A1).
7. **Assume decay.** Plan on roughly half of a published in-sample premium surviving (McLean–Pontiff), less for well-known, cheap-to-compute signals and more for signals that are costly to build (text, graphs, events).
8. **Large-cap realism.** Many anomalies live in microcaps and fail under Hou–Xue–Zhang controls. Our top-1000 universe is close to that "hard" setting, so prefer evidence that holds value-weighted or in large caps.

## 2. Research infrastructure to build

Every survey reached the same conclusion: **the platform matters more than any single idea.** Build these components in order; each lists what it unlocks.

```
data/ (clean TR prices, PIT universe, SIC, shares, financials, filings index)
  │
features/   per-date panels: returns (cc, overnight, intraday, VWAP), residual returns, vol,
  │         ADV, spread estimates, betas, the G-family library; event calendar; firm graph
risk/       hybrid factor model → exposures X_t, factor cov F_t, specific var D_t; bias tests
  │
alphas/     one module per idea; contract = residualised z-score per (date, stock) + metadata
  │         (data deps, start date, horizon, IC-decay half-life)
evaluate/   tear sheet + leakage tests + trial registry + DSR/PBO (§4)
  │
combine/    horizon-integrated expected returns; equal-risk → Kakushadze–Yu → ridge stacking;
  │         regime and crowding scalers
optimize/   cvxpy single-period: α − risk − spread·|Δw| − impact·|Δw|^1.5, neutrality/caps
  │         → later multi-period (cvxportfolio-style)
backtest/   daily loop; same-close / next-close / next-VWAP fills; cost model; borrow;
            walk-forward refits only; capacity sweep
```

### 2.1 Alpha evaluation harness and trial registry (build first)
- **Standard tear sheet for every candidate:**
  - Daily rank IC: mean, std, ICIR, Newey–West t with lag ≥ horizon.
  - IC by year, by vol regime, by size tercile and by sector.
  - **IC-decay curve** for k = 0…20 days ahead.
  - Long and short legs separately; equal- vs cap-weighted.
  - Turnover, holding period, net Sharpe under the cost model at two AUM levels, implied capacity.
  - **Correlation to every alpha in the library and to risk factors.**
  - **Residual IC after regressing on the library.**
  - **Marginal Sharpe of the combined book.**
  - Seed and hyperparameter-neighbourhood stability.
  - A ridge and a single-factor baseline.
- **Experiment registry.** Every run logs a config hash, features, target, seed, CV scores and the *daily out-of-sample P&L series*. The trial count per hypothesis family feeds the deflated Sharpe and PBO calculations (§4).
- **Leakage tests, run automatically:**
  - A feature shifted to t+1 must show a huge IC; if it doesn't, labels are misaligned.
  - Shuffled labels must give an out-of-sample IC of about 0.
  - Pure-noise features must not raise the CV score.
- **Alpha contract.** Each alpha module outputs a raw score, then a winsorised, z-scored and risk-residualised score. Grinold's rule turns that into an expected return: α_i = IC × σ_i,resid × z_i. The IC(h) profile is fitted as an exponential with half-life τ_k.

### 2.2 Hybrid risk model
- **Factors:**
  - Barra-style daily cross-sectional WLS on about 50–60 SIC-based industries and styles (beta, size, momentum, residual vol, liquidity; value and profitability from 2009 on).
  - 5–10 statistical PCA factors fitted to the regression residuals.
  - IPCA as a challenger (I6).
- **Factor covariance:** EWMA with a ~90-day half-life plus Newey–West, shrunk with Ledoit–Wolf. Benchmark it against **analytical nonlinear shrinkage** of the full 1000×1000 covariance (Ledoit–Wolf 2020; closed form, about 20 lines of numpy).
- **Specific risk:** EWMA, shrunk cross-sectionally by size and industry bucket, with a floor.
- **Validation:** bias statistics (realised/predicted vol ≈ 1) for random portfolios *and for optimised portfolios*. An optimizer loads up on exactly the directions the model under-predicts, so checking only random portfolios misses the problem.
- **What it unlocks:** residualisation of every alpha, A13 residual engines, the optimizer, and the I4 neutralisation.

### 2.3 Transaction-cost model
- **Spread term:** half-spread from daily OHLC estimators (Abdi–Ranaldo, EDGE; G10), floored at 1–2 bps for mega-caps. Calibrate later against sampled NBBO quotes (§5).
- **Impact term:** square-root law, cost per $ ≈ k·σ_daily·√(Q/ADV). Calibrate k to Frazzini–Israel–Moskowitz live AQR costs: average impact just under 9 bps and median about 6 bps for within-day trades, roughly 10× below older academic estimates.
- **Borrow:** about 30–50 bps/yr general collateral, plus a penalty for low-cap, high-short-interest names. Massive short-interest data (from 2017) can feed this.
- Our flat 5 bps per side is reasonable for large caps at small size. Replace it with name- and size-dependent costs.

### 2.4 Alpha combination
- **Level 1:** equal risk weights on residualised, orthogonalised alphas. This is hard to beat out of sample.
- **Level 2:** Kakushadze–Yu "How to combine a billion alphas":
  - Normalise each alpha's return series and optionally demean across alphas.
  - Regress normalised expected returns on the normalised return matrix, which gives a factor model for alphas.
  - Set weights ∝ residual/σ, with a lookback of about 250 days.
  - Expected returns come from a shrunk, net-of-cost EWMA.
- **Level 3:** daily cross-sectional ridge stacking of all alpha z-scores against forward residual returns, with EWMA-smoothed coefficients. ML stacking with regime inputs comes after that, under strict walk-forward.
- **Overlays:** regime and crowding scalers (H3, H7, H9) adjust *alpha-stream* weights, not stock positions. HRP over alpha clusters serves as a robust prior for risk budgets.

### 2.5 Optimizer and execution policy
- **Gârleanu–Pedersen:**
  - Trade partially toward an *aim* portfolio.
  - Weight signals by persistence, because fast-decaying alphas are cheap to forecast but expensive to harvest.
  - Use the **horizon-integrated alpha** for each signal: the expected return over its effective holding period.
- **Single-period cvxpy (Clarabel/OSQP):**
  - Objective: maximise α_effᵀw − γ·wᵀΣw − Σ_i [s_i|Δw_i| + k_i σ_i |Δw_i|^1.5 / √ADV_i] − borrow.
  - The L1 term creates no-trade regions. Tune γ and a cost multiplier of 2–5× by walk-forward net Sharpe.
  - Constraints:
    - dollar-neutral and predicted-beta-neutral
    - industry bounds ±1–2% of GMV
    - style bounds
    - name caps of 1–2% of GMV
    - trades ≤ 5–10% of ADV
  - Prefer penalties to hard constraints, since each constraint lowers TC.
- **Multi-period (phase 2):** model-predictive control over 5–10 days with per-alpha decayed forecasts (Boyd et al.). cvxportfolio is the reference implementation. It is GPL-3.0: fine for internal research, but it matters if the code is ever distributed.
- **Vol targeting:** scale risk aversion, not gross exposure; cap daily leverage changes.
- **Capacity sweep:** re-*solve* the optimizer (don't just re-charge costs) at $10M, $50M, $100M, $500M and $1B, and report net Sharpe vs AUM.

### 2.6 Feature store
- Contents: the G-family library (§3 G), plus every alpha as a feature, plus regime series.
- Point-in-time panels (dates × securities) in Parquet, built incrementally, with each feature's own start date and data dependencies recorded.
- One implementation serves research, ML (family I) and eventually live trading.

### 2.7 Event calendar
- **Earnings dates:** historical dates come from 8-K Item 2.02 acceptance times confirmed by volume spikes; expected dates are projected from last year's same fiscal quarter; Benzinga earnings from 2010 confirms both.
- **Other event tables:** 8-K items, Form 4 trades, dividends (declaration and ex dates), splits, spin-offs, IPO/lockup dates, Russell rank and reconstitution dates, FOMC/CPI/NFP dates, option expiries and index changes.
- **What it unlocks:** families D (SUE), E, A7, B13 and J3.

### 2.8 Point-in-time firm graph
- **Edge types**, each dated:
  - SIC
  - text similarity (10-K Item 1 embeddings; B5)
  - news co-mention (B8)
  - customer/supplier (BEA IO tables now, 10-K extractions later; B6)
  - geography (HQ MSA; B11)
  - co-ownership (13F; B12)
  - patents (B9)
  - return correlation and learned lead-lag (B3)
- **What it unlocks:** all of family B, F10/F11, I14 (GNNs), peer-based residualisation and pair selection, and intraday propagation (J11).

### 2.9 Alpha DSL
- A small operator language (`rank`, `ts_rank`, `delta`, `ts_corr`, `decay_linear`, `ind_neutralize`, `scale`) over the panel.
- Lets us express the 101 Formulaic Alphas (G16) and our own one-liners quickly. Every expression is auto-registered as a trial (§4).

## 3. Idea catalogue

There are ten families. Each table row is one testable idea, and the references come after each table. IDs are stable (A1, B3, ...) so we can use them in code, the trial registry and reports. Where the same idea appeared in several surveys, it lives in one family and the others point to it.

| Family | Theme | Typical horizon | Orthogonality to the Phase 4 books |
|---|---|---|---|
| A | Short-horizon reversal and stat-arb (upgrades to what we have) | 1 d – 1 m | low–medium (same family, but better conditioned) |
| B | Lead-lag and information propagation | 1 d – 3 m | high |
| C | Momentum, trend and seasonality | 1 – 12 m | high (often negatively correlated) |
| D | Fundamentals and accounting | 3 – 12 m | high |
| E | Events, corporate actions, flows, calendar | days – months | high |
| F | News, text and LLMs | 1 d – 6 m | high |
| G | Volatility, liquidity, volume, price patterns, and the feature library | 1 d – 1 m | medium |
| H | Low risk, correlation, dispersion, factor timing (overlays) | overlay / 1 m | overlay |
| I | Machine-learning models | 1 – 21 d | depends on inputs |
| J | Intraday (1–5 minute bars) | minutes – 1 d | high |


### A. Short-horizon reversal and statistical arbitrage

Our Phase 4 numbers match the literature: plain daily close-to-close reversal (Avellaneda–Lee, Engle–Granger pairs) in large caps earns a gross Sharpe of about 0.6–0.8 at about 25% daily turnover and dies at 5 bps. The literature identifies four causes:

1. **Competition.** Decimalization and HFT market-making compressed the liquidity-provision premium (Khandani–Lo; Chordia–Subrahmanyam–Tong).
2. **Hidden momentum.** In large, high-turnover stocks, short-term momentum and industry/factor momentum offset reversal.
3. **Bid-ask bounce.** Close-price backtests contain bounce, which inflates gross numbers.
4. **Regime concentration.** Reversal pays in high-volatility regimes and looks dead in calm years.

The variants that survive do at least one of these: strip the momentum parts out of the signal, condition on *why* the price moved, use the intraday/overnight split, or move to 1–4 week horizons. This family is our existing book, so its upgrades have the shortest path to a live result.

| ID | Idea | Build | Horizon / turnover | Data | Pri |
|---|---|---|---|---|---|
| A1 | **Intraday-only, VWAP-based residual reversal** | Reversal comes almost entirely from the *intraday* (open→close) component; overnight returns are mostly news and do not reverse. Signal −Σ r_intraday,resid over 5/21 days. Also re-run A–L and pairs **VWAP-to-VWAP with next-day VWAP execution** to measure how much of our 0.7 gross Sharpe is bounce | 1 w–1 m | have | **P1** |
| A2 | **Reversal with industry and factor momentum hedged out** | s = −(r_i,1m − r_ind,1m) + λ₁·r_ind,1m + λ₂·Σ_k β_ik f_k,1m: buy within-industry losers *in industries that went up*. Fit λ by Fama–MacBeth on dev. Robeco runs this live | 1 w–1 m, 5–20%/day | have | **P1** |
| A3 | **Turnover-conditioned reversal / short-term momentum** | Same as C14: s = −r_1m·(1 − 2·pct(TO)). Low-turnover losers reverse; high-turnover winners *continue*. Strongest in the largest stocks. The sign flip makes it structurally orthogonal to A–L | 1 m, 5–10%/day | have | **P1** |
| A4 | Liquidity-provision reversal, two speeds | Remove announcement days, use industry-relative returns. Fast leg: −r_rel,5d × σ_i (high-vol stocks reverse faster). Slow leg: −r_rel,21d / TO_i (low-turnover stocks reverse longer) | 1 w and 1 m | have | P2 |
| A5 | Standardised residual reversal (weekly/monthly) | Sum the last 5 or 21 days of factor-model residuals (betas fixed at formation), divide by residual σ, negate. Significant net of costs in large caps after 1990. The "slow A–L" baseline | 1–4 w, 8–25%/day | have | P1 |
| A6 | **Overnight/intraday tug-of-war intensity** | Monthly TOW = share of days with r_on > 0 and r_id < 0, minus the reverse; long high TOW. Also the daily cross-period reversal (−r_on traded open→close) as an execution tilt | 1 m, low | have | P1 |
| A7 | No-news vs news reversal | Fade extreme *no-news* moves, ride *news* moves. Proxy today: news = abnormal volume z > 3, a gap > 3σ, or a filing within ±2 days. Proper version in F1. Pre-earnings variant: reversal is much larger in the ~5 days before announcements (liquidity providers demand more ahead of event risk) | 1–5 d | have → news | P1 |
| A8 | Close-vs-VWAP end-of-day pressure | s = −ln(C/VWAP), sector-residualised; late-day imbalance (MOC, ETF creation) reverts. 40%+ daily turnover, so mostly an execution/timing tilt | 1–3 d | have | P2 |
| A9 | Weekly Lehmann reversal, five staggered tranches | One tranche rebalanced per weekday: about 5× less turnover than daily for a modest alpha loss | 1 w, ~20%/day | have | P2 |
| A10 | Pairs-portfolio convergence (one-to-many) | Each stock vs its 50 most correlated peers: RetDiff = β·R_peers − R_i. Split into the own-reversal leg and the "pairs momentum" (peer) leg, which behave differently | 1 m | have | P2 |
| A11 | Distance-method pairs as a crisis sleeve | GGR (12 m formation, 6 m trading, same SIC) with zero-crossing and half-life filters. Weak standalone, but **convex**: it pays in turbulent markets, which diversifies a slow book | days–weeks | have | P3 |
| A12 | **Partial cointegration pairs** | Spread = AR(1) mean-reverting part + random walk, Kalman-filtered; select on R²_MR, trade the MR state. >12%/yr after costs on S&P 500 1990–2015. Direct upgrade of our Engle–Granger book | days–weeks | have | P1 |
| A13 | **Better residual engines** | Feed the same OU/s-score logic from (a) market + sector-ETF factors, (b) Barra-style daily cross-sectional regression on industries + styles, (c) IPCA (K = 3–6, loadings from ~10 lagged characteristics). Stable loadings mean less residual churn | — | have | **P1** |
| A14 | **Half-life gating + cross-sectional shrinkage of κ** | AR(1) on cumulative residuals; trade only half-life < ~10 d with a significant fit; shrink b toward the industry mean; size ∝ κ | overlay | have | **P1** |
| A15 | Clustered basket spreads | Cluster on PCA/IPCA loadings or the residual-correlation matrix (OPTICS, signed spectral clustering); trade each stock against its cluster mean, half-life gated. Clusters cross SIC lines | 1 w | have | P2 |
| A16 | Copula / vine-copula pairs | 43 bp/month gross, 5 bp net (US 1962–2014). Opportunity count stayed stable after 2009 while other methods fell | — | have | P3 |
| A17 | ETF-basket pressure reversal | Revert the part of a stock's move explained by abnormal sector-ETF flow/volume; proxy: the rise in rolling R² to the sector ETF vs its 3-year average | 1–5 d | have; holdings later | P2 |
| A18 | **Regime-scaled reversal (Nagel)** | Reversal is a liquidity-provision payoff and is predictable from VIX. Scale the sleeve by VIX or equity-only proxies (cross-sectional residual dispersion, market RV); add an industry-reversal sleeve that switches on only in the top VIX quartile | overlay | have (+VIX) | **P1** |
| A19 | Deep stat-arb signal extraction | Guijarro-Ordonez–Pelger–Zanotti: CNN + transformer on residual paths (vs OU) gave better out-of-sample results on daily US equities. Ties to I-family models | 1–5 d | have | P2 |

**Turnover mechanics are not optional here.** Run every A-idea through the I/O stack in §2 from day one: a Gârleanu–Pedersen aim portfolio with per-signal half-lives, hold/buy bands (enter at the top/bottom 10%, exit at 30%), netting against slow signals, and VWAP execution. Novy-Marx–Velikov find banding is the most effective single cost mitigation, and that unbanded short-term reversal is unprofitable after costs.

**References**
- A1: Barardehi, Bogousslavsky & Muravyev, "What Drives Momentum and Reversal? Evidence from Day and Night Signals" — [link](https://experts.illinois.edu/en/publications/what-drives-momentum-and-reversal-evidence-from-day-and-night-sig/), [CXO summary](https://www.cxoadvisory.com/momentum-investing/intraday-and-overnight-return-momentum-and-reversal-signals).
- A2: Da, Liu & Schaumburg (2014) "A Closer Look at the Short-Term Return Reversal," *Mgmt Sci* — [NY Fed SR 513](https://www.newyorkfed.org/research/staff_reports/sr513.html); Hameed & Mian (2015) *JFQA* — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v50y2015i1-2p89-117_00.html); Blitz, van der Grient & Honarvar (2023) "Reversing the Trend of Short-Term Reversal" — [Robeco](https://www.robeco.com/en-uk/insights/2023/10/reversing-the-trend-of-short-term-reversal).
- A3: Medhat & Schmeling (2022) *RFS* — [link](https://openaccess.city.ac.uk/id/eprint/31278/).
- A4: Dai, Medhat, Novy-Marx & Rizova (2024) "Reversals and the Returns to Liquidity Provision," *FAJ* — [CFA](https://rpc.cfainstitute.org/research/financial-analysts-journal/2024/reversals-and-the-returns-to-liquidity-provision).
- A5: Blitz, Huij, Lansdorp & Verbeek (2013) "Short-term residual reversal," *J. Financial Markets* — [RePEc](https://ideas.repec.org/a/eee/finmar/v16y2013i3p477-504.html).
- A6: Lou, Polk & Skouras (2019) *JFE* — [PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf); Akbas, Boehmer, Jiang & Koch (2022) "Overnight Returns, Daytime Reversals, and Future Stock Returns," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v145y2022i3p850-875.html).
- A7: Chan (2003) "Stock price reaction to news and no-news," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:70:y:2003:i:2:p:223-260); So & Wang (2014) *JFE* (unverified).
- A8: Baltussen, Da & Soebhag, "End-of-Day Reversal" — [PDF](https://www3.nd.edu/~zda/EOD.pdf) (not read).
- A9: Khandani & Lo (2011) "What Happened to the Quants in August 2007?" — [link](https://web.mit.edu/Alo/www/Papers/august07.html); Lehmann (1990) *QJE* and Lo & MacKinlay (1990) *RFS* — [link](https://web.mit.edu/Alo/www/Papers/lo-mackinlay-90b.html).
- A10: Chen, Chen, Chen & Li (2019) *Mgmt Sci* — [RePEc](https://ideas.repec.org/a/inm/ormnsc/v65y2019i1p370-389.html).
- A11: Gatev, Goetzmann & Rouwenhorst (2006) *RFS* — [RePEc](https://econpapers.repec.org/RePEc:oup:rfinst:v:19:y:2006:i:3:p:797-827); Do & Faff (2010) *FAJ* — [RePEc](https://ideas.repec.org/a/taf/ufajxx/v66y2010i4p83-95.html); "Gold Standard Pairs Trading Rules: Are They Valid?" — [arXiv 2010.01157](https://arxiv.org/abs/2010.01157).
- A12: Clegg & Krauss (2018) "Pairs trading with partial cointegration," *Quant. Finance* — [RePEc](https://ideas.repec.org/a/taf/quantf/v18y2018i1p121-138.html) (R package `partialCI`).
- A13/A19: Kelly, Pruitt & Su (2019) "Characteristics are covariances," *JFE* — [NBER w24540](https://www.nber.org/papers/w24540); Guijarro-Ordonez, Pelger & Zanotti, "Deep Learning Statistical Arbitrage" — [arXiv 2106.04028](https://arxiv.org/abs/2106.04028); Avellaneda & Lee (2010) *Quant. Finance* — [RePEc](https://ideas.repec.org/a/taf/quantf/v10y2010i7p761-782.html).
- A14: Krauss (2017) "Statistical arbitrage pairs trading strategies: review and outlook," *J. Econ. Surveys* — [RePEc](https://ideas.repec.org/p/zbw/iwqwdp/092015.html).
- A15: Sarmento & Horta (2020) *ESWA* — [Springer](https://link.springer.com/10.1007/978-3-030-47251-1); Cartea, Cucuringu & Jin (2023) and Han, He & Toh (2023) *EJOR* (both unverified).
- A16: Rad, Low & Faff (2016) *Quant. Finance* — [PDF](https://randlow.github.io/2016_QF_PairsTrading.pdf).
- A17: Baltussen, van Bekkum & Da (2019) "Indexing and stock market serial dependence around the world," *JFE* (unverified).
- A18: Nagel (2012) "Evaporating Liquidity," *RFS* — [NBER w17653](https://www.nber.org/papers/w17653).
- Unverified: Novy-Marx & Velikov (2016) "A Taxonomy of Anomalies and Their Trading Costs," *RFS*; Chordia, Subrahmanyam & Tong (2014) *JAE*.

### B. Lead-lag and information propagation

The "event propagation through the universe" family. Most published lead-lag profits sit in small, neglected stocks (Hou 2007; Parsons et al. 2020 say so explicitly), so in a top-1000 universe expect a fraction of the published alphas. Three sub-families should survive in liquid names:
- **Non-obvious links:** text, news, geography and statistical graphs, rather than SIC.
- **Event conditioning:** propagate *shocks*, not every daily wiggle.
- **Residual leadership:** measure leaders and followers on residual returns.

**Shared construction rule.** Most ideas have the form "linked-peer return − own return". The own-return part loads on short-term reversal; the peer part loads on industry momentum.
1. Use residual returns for both leader and follower.
2. Cross-sectionally regress the raw signal on own 1d/5d/21d reversal, 12-1 momentum and same-industry momentum, and trade only the residual.
3. Report incremental IC against the existing A–L and pairs books.

**Architecture note:** ideas B5–B13 all need the same object, a **point-in-time firm graph** with several edge types: SIC, text similarity, news co-mention, customer/supplier, geography, patents, co-ownership and return-correlation. Build it once as infrastructure (§2.8); every propagation signal is then "graph × lagged residual returns (or shocks)".

| ID | Idea | Build | Horizon | Data | Pri |
|---|---|---|---|---|---|
| B1 | Large-to-small within industry (Hou) | Leaders = top 30% by market cap in SIC3 (SIC2 if < 5 names). Follower signal = β̂ × value-weighted leader residual return over 1/5/21 d. Test the bad-news asymmetry | 1–10 d | have | P2 |
| B2 | Attention-gap catch-up | Leaders by turnover and **transaction count** (an attention proxy most academic panels lack); s = β̂·(r_leaders − r_i)·attention gap. Also the Dimson lag-beta version: s = γ̂_i·r_mkt,t for slow-adjusting stocks | 1–5 d | have | P1 |
| B3 | **Price-learned lead-lag graph** | Pairwise lead-lag S_ij = ccf(+1) − ccf(−1) (or signed area / Lévy area); Hermitian clustering of the directed graph; trade follower clusters on an EWMA of leader-cluster returns. Published: Sharpe 0.62, market correlation 0.04, on liquid NYSE names 2000–2019. Veyra upgrade: run it on PCA residuals with demeaned weights | ≤ 1 w | have | **P1** |
| B4 | Correlation-peer momentum leg | The peer leg of A10 isolated (r_P after controlling for r_i) | 1 m | have | P2 |
| B5 | **Text-based (TNIC) peer momentum** | 10-K Item 1 embeddings (or TF-IDF), top-25 cosine peers *outside own SIC3*, available from the filing date; similarity-weighted peer residual return over 1–3 m. Hoberg–Phillips find the *less visible* peers drive industry momentum | 1–3 m | EDGAR text (free), Massive 10-K sections | **P1** |
| B6 | Customer/supplier momentum | Now: BEA input-output tables mapped to SIC give upstream/downstream industry weights. Later: firm-level links from 10-K "major customer" disclosures (SFAS 131 requires >10% customers), LLM-extracted and fuzzy-matched to our security master | 1 m | BEA (free); 10-K NLP; or FactSet Revere / Compustat segments | P2 |
| B7 | Shared analyst co-coverage | 1.68%/month (t = 9.7); makes industry, geographic, customer, supplier and technology momentum insignificant, so this is the *umbrella* linked-momentum factor. Proxies: news co-mention graph (B8), EDGAR co-search logs | 1 m | I/B/E/S (buy) or proxies | P2 |
| B8 | **News co-mention momentum** | Rolling 12-month co-mention PMI from news `tickers[]`, excluding same-SIC3 pairs; s_i = Σ w_ij·resid_r_j over 5/21 d; event variant propagates only linked firms' news-day abnormal returns | 1 w–1 m | Massive news (2016+), Benzinga (2009+) | P1 |
| B9 | Technology-link momentum | Patent-class cosine similarity (USPTO/PatentsView + KPSS match); 69 bp/month value-weighted. Cheap proxy: similarity of R&D paragraphs in 10-Ks | 1 m | patents (free, heavy match) | P3 |
| B10 | Pseudo-conglomerates (complicated firms) | Returns-based style analysis on standalone SIC3 portfolios (non-negative weights); for multi-industry firms, s = Σ ŵ_ik·r_k − r_i. Exact version uses XBRL segment sales | 1 m | have; segments later | P2 |
| B11 | **Geographic lead-lag** | Same-MSA firms *outside* own SIC2 (MSAs with ≥ 5 firms), 1 w / 1 m returns. About 5–6%/yr; explicitly **not** concentrated in low-scrutiny stocks, which suits our universe. Point-in-time HQ from EDGAR filing headers | 1 m | EDGAR addresses (free) | **P1** |
| B12 | Common-ownership "connected stocks" (reversal) | 13F co-holding connectedness beyond style/sector; −connected return (flow-driven co-movement reverts), about 9%/yr. Opposite sign to B5–B9, so it diversifies them | 1 m | 13F (free structured 2013+) | P2 |
| B13 | **Earnings-announcement spillovers** | For each firm before its expected date: (A) short the *induced* response to early-announcing peers (it over-extrapolates and reverses at its own announcement); (B) long peers' announcement CAR into its own announcement (underreaction to the persistent part). Condition on low sector-ETF ownership | 3–10 d | 8-K 2.02 dates (free) | **P1** |
| B14 | **Event-conditioned propagation** | Shock = \|resid r_j\| > 3σ with dollar volume > 2× its 60-day median; propagate through graph edges with β̂ estimated on past shocks only; decay over 1–5 d. Chinco et al.: cross-stock predictors are sparse and concentrate around news | 1–5 d | have (+news) | **P1** |
| B15 | Sector-ETF catch-up | Stale constituents with a significant lagged-ETF coefficient catch up on t+1. Likely small in large caps; mainly a control and an intraday feature | 1–3 d | have (ETF bars) | P3 |
| B16 | Industry-to-industry propagation | Shrunk monthly VAR of ~40 residual industry returns (or IO-restricted); industry tilt. Disputed as partly spurious | 1 m | have | P3 |
| B17 | Intraday lead-lag (5-minute) | See family J | — | intraday | — |

**References**
- B1: Hou (2007) "Industry Information Diffusion and the Lead-lag Effect," *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v20y2007i4p1113-1138.html); Lo & MacKinlay (1990) *RFS* — [link](https://web.mit.edu/Alo/www/Papers/lo-mackinlay-90b.html).
- B2: Chordia & Swaminathan (2000) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v55y2000i2p913-935.html); Brennan, Jegadeesh & Swaminathan (1993) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v6y1993i4p799-824.html).
- B3: Bennett, Cucuringu & Reinert (2022) "Lead-lag detection and network clustering…," *Machine Learning* — [arXiv 2201.08283](https://arxiv.org/abs/2201.08283); Zhang, Cucuringu, Shestopaloff & Zohren (2023) — [arXiv 2305.06704](https://arxiv.org/abs/2305.06704); Shestopaloff & Cucuringu (DTW lead-lag) — [arXiv 2309.08800](https://arxiv.org/pdf/2309.08800v1.pdf).
- B5: Hoberg & Phillips (2018) "Text-Based Industry Momentum," *JFQA* — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v53y2018i06p2355-2388_00.html); Hoberg & Phillips (2016) "Text-based network industries," *JPE* — [RePEc](https://ideas.repec.org/a/ucp/jpolec/doi10.1086-688176.html); [data library](https://hobergphillips.tuck.dartmouth.edu/).
- B6: Cohen & Frazzini (2008) "Economic Links and Predictable Returns," *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v63y2008i4p1977-2011.html); Menzly & Ozbas (2010) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v65y2010i4p1555-1580.html); decay replication: Pinchuk (2023) — [arXiv 2301.11394](https://arxiv.org/abs/2301.11394).
- B7: Ali & Hirshleifer (2020) "Shared Analyst Coverage," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v136y2020i3p649-675.html); Lee, Ma & Wang (2015) "Search-Based Peer Firms," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v116y2015i2p410-431.html).
- B8: Scherbina & Schlusche, "Economic linkages inferred from news stories…" — [RePEc](https://ideas.repec.org/p/aei/rpaper/873600.html).
- B9: Lee, Sun, Wang & Zhang (2019) "Technological Links and Predictable Returns," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:132:y:2019:i:3:p:76-96).
- B10: Cohen & Lou (2012) "Complicated Firms," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:383-400).
- B11: Parsons, Sabbatucci & Titman (2020) "Geographic Lead-Lag Effects," *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v33y2020i10p4721-4770..html).
- B12: Antón & Polk (2014) "Connected Stocks," *JF* — [PDF](https://personal.lse.ac.uk/polk/research/ConnectedStocks.pdf).
- B13: Thomas & Zhang (2008) "Overreaction to Intra-industry Information Transfers?," *JAR* — [RePEc](https://ideas.repec.org/a/bla/joares/v46y2008i4p909-940.html); Bhojraj, Mohanram & Zhang, "ETFs and Information Transfer Across Firms" — [PDF](https://mitsloan.mit.edu/sites/default/files/inline-files/Bhojraj_Mohanram_Zhang.pdf).
- B14: Chinco, Clark-Joseph & Ye (2019) "Sparse Signals in the Cross-Section of Returns," *JF* — [NBER w23933](https://www.nber.org/papers/w23933).
- B16: Hong, Torous & Valkanov (2007) "Do Industries Lead Stock Markets?," *JFE* — [link](https://escholarship.org/uc/item/6x49x543); counterpoint "When the Tail Wags the Dog," *Mgmt Sci* — [link](https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.2013.1722).

### C. Momentum, trend and seasonality

The slow price family. These signals carry the turnover budget of the combined book: weeks-to-months horizons, 1–3% daily turnover once smoothed, and close to zero correlation with our Phase 4 residual reversal. Raw US momentum has been weak since 2005 (2009 crash, flat 2010s, Nov 2020 and 2022 reversals), so expect each one to be a Sharpe 0.3–0.5 *component*, not a standalone strategy. Everything below runs on data we already have unless noted.

| ID | Idea | Build (all cross-sectionally ranked, sector/beta-neutral unless stated) | Horizon | Data | Pri |
|---|---|---|---|---|---|
| C1 | **Risk-managed 12-1 momentum** (benchmark) | Σlog(1+r) over t−252..t−21, divided by 252d vol; factor-level vol targeting (Barroso–Santa-Clara: scale by σ_target/σ̂ of the factor over 126d); Daniel–Moskowitz panic-state cut (trailing 24m market < 0 and high market variance) | 1–3 m | have | P1 |
| C2 | **Residual momentum** | Sum PCA- (or FF-) residuals over t−252..t−21, divided by their σ (a t-stat). Reuses the Phase 4 PCA stack | 1–3 m | have | **P1** |
| C3 | **Industry momentum** | Value-weighted SIC industry return over t−12..t−2 m (also test the 1-month, no-skip version, which *continues* rather than reverses); the stock inherits its industry's score. The only deliberately non-sector-neutral signal | 1–6 m | have | P1 |
| C4 | Intra-industry momentum | 12-1 momentum minus the industry median; run as a decomposition test against C2/C3 | 1–3 m | have | P3 |
| C5 | "Echo" momentum (12-7) | Σ over t−252..t−147; contested (Goyal–Wahal) but Novy-Marx finds it strongest in large liquid names | 1 m | have | P3 |
| C6 | **52-week-high proximity** | P_t / max(P over 252d), sector-neutral *and vol-neutral* (otherwise it is a low-vol bet) | 6–12 m | have | P2 |
| C7 | **Capital-gains overhang** | Turnover-weighted reference price RP = Σ_n V_{t−n}·Π(1−V_{t−n+τ})·P_{t−n} over 750d, V = volume/PIT shares; CGO = (P − RP)/P. Use VWAP for P | 1–12 m | have | P2 |
| C8 | **Frog-in-the-pan** (information discreteness) | ID = sign(PRET)·(%neg days − %pos days) over 12-1; prefer momentum built from many small moves over a few jumps. Use as z(MOM) − λ·z(ID) or within-winner/loser sorts | 3–12 m | have | P2 |
| C9 | **Return seasonality** | Mean same-calendar-month return at lags 24, 36, …, 120 m (exclude lag 12 to avoid overlapping momentum); plus "seasonal reversal" (other months, negative sign). Daily analogue: same trading-day-of-month | 1 m | have (full lookback from 2014) | **P1** |
| C10 | Time-series momentum / market-state conditioning | In a neutral book this is a beta-timing overlay: scale C1 by breadth (share of stocks with positive 12-1) or the market's own 12-1 state | overlay | have | P3 |
| C11 | **Factor momentum** | Sign or z of each factor's trailing 1–12 m return (our PCA factors + ~20–40 characteristic long-shorts), mapped to stocks through their loadings: w_i = Σ_k s_k·β_ik. C2 + C11 decompose momentum into idiosyncratic and factor parts | 1 m | have | **P1** |
| C12 | Momentum spillovers via peers | See family B (lead-lag); leader-return and correlation-peer versions live there | 1 w–1 m | have | — |
| C13 | Volume-conditioned momentum | Low-volume winners and high-volume losers continue; high-volume extremes reverse faster (Lee–Swaminathan). Conditioner on C1 | 3–12 m | have | P3 |
| C14 | **Short-term momentum split by turnover** | Double-sort 1-month return × 1-month turnover: high-turnover winners minus high-turnover losers = *momentum* (≈16%/yr); the low-turnover decile = *reversal* (≈17%/yr). Strongest in the largest, most liquid stocks and survives costs per the authors. Replaces plain STR with two cleaner halves | 1 m | have | **P1** |
| C15 | Trend factor (multi-MA) | Features MA_L(P)/P for L ∈ {3,5,10,20,50,100,200,400,600,800,1000}; daily cross-sectional regression on next-month return, 12-month average of coefficients. Weakens a lot with a skip, so it is partly STR; expect weak in the top-1000 | 1 m | have | P2 |
| C16 | **Overnight vs intraday momentum ("tug of war")** | r_on = O_t/C_{t−1} − 1 (dividends back on ex-dates), r_id = C_t/O_t − 1; 12-month sums of each *continue*, cross terms *reverse*; momentum profits are earned entirely overnight. Rank on ON12 − ID12. Check how Massive defines the open (auction vs first print) | 1–12 m | have | **P1** |
| C17 | Fundamental momentum | See D12/E3 (SUE, announcement return); Novy-Marx finds earnings momentum subsumes price momentum | 1–3 m | have + financials | — |
| C18 | Long-horizon reversal (36-13) | −Σ over t−756..t−252, orthogonalised to book-to-market. Weak in large caps, mostly value | 1–12 m | have | P3 |
| C19 | Chart-image / price-path deep model | See I8 | — | — | — |

**Evidence and references**
- C1: Daniel & Moskowitz (2016) "Momentum Crashes," *JFE* — [NBER w20439](https://www.nber.org/papers/w20439); Barroso & Santa-Clara (2015) "Momentum Has Its Moments," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v116y2015i1p111-120.html) (vol scaling roughly doubles Sharpe); Israel & Moskowitz (2013) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v108y2013i2p275-301.html) (momentum does not depend on size, which is good news for a large-cap universe).
- C2: Blitz, Huij & Martens (2011) "Residual Momentum," *J. Empirical Finance* — [RePEc](https://econpapers.repec.org/RePEc:eee:empfin:v:18:y:2011:i:3:p:506-521), [PDF](https://core.ac.uk/download/18511704.pdf). About twice the risk-adjusted return of raw momentum, with much smaller crashes.
- C3/C4: Moskowitz & Grinblatt (1999) "Do Industries Explain Momentum?," *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v54y1999i4p1249-1290.html).
- C5: Novy-Marx (2012) "Is Momentum Really Momentum?," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:103:y:2012:i:3:p:429-453); critique: Goyal & Wahal (2015) *JFQA* (unverified; [summary](https://alphaarchitect.com/when-academics-disagree-on-momentum-investing/)).
- C6: George & Hwang (2004) "The 52-Week High and Momentum Investing," *JF* 59(5) ([summary](https://alphaarchitect.com/2014/11/the-secret-to-momentum-is-the-52-week-high)).
- C7: Grinblatt & Han (2005) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v78y2005i2p311-339.html).
- C8: Da, Gurun & Warachka (2014) "Frog in the Pan," *RFS* (volume unverified; [summary](https://alphaarchitect.com/2015/11/frog-in-the-pan-identifying-the-highest-quality-momentum-stocks/)); Grinblatt & Moskowitz (2004) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v71y2004i3p541-579.html).
- C9: Heston & Sadka (2008) *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:87:y:2008:i:2:p:418-445); Keloharju, Linnainmaa & Nyberg (2016) "Return Seasonalities," *JF* — [NBER w20815](https://www.nber.org/papers/w20815.pdf) (about 13%/yr, mostly from common factors, also at daily frequency); "Seasonal Reversals in Expected Stock Returns" — [PDF](https://www.nasdaq.com/docs/Seasonal%20Reversals%20in%20Expected%20Stock%20Returns.pdf) (journal unverified).
- C10: Goyal & Jegadeesh (2018) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v31y2018i5p1784-1824..html); Lim, Wang & Yao (2018) *JBF* — [RePEc](https://econpapers.repec.org/RePEc:eee:jbfina:v:97:y:2018:i:c:p:283-296).
- C11: Ehsani & Linnainmaa (2022) "Factor Momentum and the Momentum Factor," *JF* — [NBER w25551](https://www.nber.org/papers/w25551); Gupta & Kelly (2019) "Factor Momentum Everywhere," *JPM* — [AQR](https://www.aqr.com/Insights/Research/Working-Paper/Factor-Momentum-Everywhere) (Sharpe ≈ 0.84 across 65 factors).
- C13: Lee & Swaminathan (2000) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v55y2000i5p2017-2069.html).
- C14: Medhat & Schmeling (2022) "Short-term Momentum," *RFS* — [City repository](https://openaccess.city.ac.uk/id/eprint/31278/).
- C15: Han, Zhou & Zhu (2016) "A Trend Factor," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:122:y:2016:i:2:p:352-375); Han, Yang & Zhou (2013) *JFQA* — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v48y2013i05p1433-1461_00.html).
- C16: Lou, Polk & Skouras (2019) "A Tug of War: Overnight versus Intraday Expected Returns," *JFE* — [PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf).

**Notes for this family:** report every signal's correlation with STR, C1, C2 and C3, volatility and beta before it enters the combiner. Neutralise volatility for C6/C7. Our 2005–2026 sample is a genuine out-of-sample test for most of these papers.

### D. Fundamentals and accounting

Slow, low-turnover signals that are economically unrelated to price patterns. Value is *negatively* correlated with momentum and profitability, which makes it the most valuable diversifier for families C and H. Constraint: Massive financials start around 2009 (XBRL), so signals that use changes start around 2011. That gives about 15 years and roughly 180 monthly observations; error bars are wide, so lean on long-sample published priors and external benchmark portfolios. Microcap-driven anomalies mostly fail under Hou–Xue–Zhang controls, and our top-1000 universe is close to that setting. Assume about half of any published in-sample premium survives (McLean–Pontiff).

| ID | Idea | Build | Horizon | Data | Pri |
|---|---|---|---|---|---|
| D1 | **Composite value, industry-neutral** | Rank-average of B/M, TTM E/P, TTM CFO/P, TTM S/P and EBITDA/EV (EV = MEq + debt + preferred − cash), each z-scored within industry. EV/EBITDA is historically the strongest single large-cap value metric | 6–12 m | financials | **P1** |
| D2 | Intangible-adjusted value | Book + perpetual-inventory intangibles (K_t = 0.8·K_{t−1} + 0.3·SG&A + R&D) − goodwill. Replaces the B/M leg of D1 rather than adding to it | 6–12 m | financials (burn-in to ~2013) | P2 |
| D3 | **Gross profitability** | (Revenue − COGS)/lagged assets; treat financials separately | 6–12 m | financials | **P1** |
| D4 | **Cash-based operating profitability** | (OCF + R&D − net interest)/assets as a proxy; full version strips working-capital accruals from OP. Subsumes the accrual anomaly; average with D3 | 6–12 m | financials | **P1** |
| D5 | Quality-minus-junk composite | z-averages of profitability, growth, safety (low beta, leverage, O-score, earnings volatility) and payout. Better as a combination *target* than another alpha | 6–12 m | financials + prices | P2 |
| D6 | Accruals + net operating assets | (NI − OCF)/avg assets; NOA/lagged assets. Raw accruals have decayed since 2000; NOA holds up better. Short-side filter | 6–12 m | financials | P2 |
| D7 | **Asset growth / investment** | YoY total asset growth; HXZ I/A. A q-factor survivor; sensitive to delisting returns, which tests our clean layer | 12 m | financials | P1 |
| D8 | **Net share issuance / composite issuance** | log(split-adjusted shares_t / shares_{t−252}); Daniel–Titman composite = log(MEq_t/MEq_{t−5y}) − cumulative log return. Long shrinkers, short issuers. **Needs no statements, so it runs from 2004** | 6–12 m | have | **P1** |
| D9 | Piotroski F-score | 9 binary signals; use only as an interaction with value. Weak in large caps | 12 m | financials | P3 |
| D10 | Beneish M-score | 8-variable manipulation probit; a short-side signal, strongest among low-accrual firms | 12 m | financials | P3 |
| D11 | Distress (CHS) | Campbell–Hilscher–Szilagyi logit, mostly from price inputs (excess return, vol, size, price) plus NI, liabilities and cash. Risk overlay; reverses violently in junk rallies (2009, 2020–21) | overlay | have + financials | P2 |
| D12 | **SUE + revenue surprise + announcement return** | Seasonal-random-walk SUE = (EPS_q − EPS_{q−4})/σ over 8 quarters; the same for revenue (SURGE) and gross profit; plus CAR3 around the *announcement* (not the 10-Q). Entry t+1, hold about 60 days with decay. Shares the event-date engine with E1–E5 | 1–3 m | financials + earnings dates | **P1** |
| D13 | ROE level and expected growth (q5) | Quarterly ROE; HMXZ expected-growth forecast. Spans much of profitability/investment/PEAD | 3–12 m | financials | P2 |
| D14 | Earnings / cash-flow stability | Coefficient of variation of quarterly ROA/CFO over 8–16 quarters; check overlap with price-based low-risk | 12 m | financials | P3 |
| D15 | R&D and advertising intensity | R&D/MEq within R&D reporters only (missing ≠ 0) | 12 m | financials | P3 |
| D16 | Operating leverage, cash holdings | (COGS + SG&A)/assets; cash/assets. Weak and sign-unstable; features only | — | financials | P3 |
| D17 | DuPont changes | ΔAsset turnover (long), ΔProfit margin; change signals, low overlap with level signals | 3–12 m | financials | P2 |
| D18 | Fundamental momentum | YoY ΔROA/ΔROE/ΔGP-A and 4-quarter trend; combine with D12 into one "fundamental momentum" cluster | 3–6 m | financials | P2 |
| D19 | **Agnostic fundamental value (Bartram–Grinblatt)** | Monthly cross-sectional regression of MEq on about 28 raw statement items; mispricing = (fitted − MEq)/MEq; long underpriced; convergence over about 34 months. The most "native" use of the full statement set | 1–12 m | financials | P1 |
| D20 | Analyst-free earnings forecasts | Pooled Hou–van Dijk–Zhang regression for E_{t+1}; forecast earnings yield, implied cost of capital, and a model-based "expected surprise" baseline for D12 | 6–12 m | financials | P2 |
| D21 | Benchmark against published portfolios | Correlate our monthly long-shorts with Chen–Zimmermann (openassetpricing.com) and JKP (jkpfactors.com) series; < 0.6 correlation means a construction bug. Regress on HXZ q5 daily factors (global-q.org) and require a significant intercept | — | free downloads | **P1 (infra)** |

**Point-in-time checklist (all of family D)**
1. Availability = original SEC acceptance time (our filing index), tradable at the next session at the earliest. Use as-first-reported values where possible; run a +1-quarter-lag robustness test otherwise. Restatements make accrual and M-score signals look too good.
2. Earnings date ≠ filing date: the 8-K press release usually comes days to weeks before the 10-Q.
3. Standalone quarters: Q4 = FY − 9M; 10-Q cash flows are year-to-date and must be de-cumulated (check what Massive already does).
4. TTM from the four latest standalone quarters as of each date; detect 52/53-week years and fiscal-year changes by period length.
5. Scale flows by balance-sheet stocks from the same filing (lagged or averaged); never mix a new income statement with an old balance sheet.
6. MEq = daily price × point-in-time, split-adjusted shares; sum across share classes for dual-class companies.
7. XBRL coverage ramps 2009–2011, biased toward large filers: report from 2011 and track top-1000 coverage over time.
8. Missing ≠ zero for R&D, advertising and goodwill.
9. Financials and utilities break GP/A, accruals, NOA and EV/EBITDA: exclude them or use sector-specific definitions.
10. Join by CIK and map to our point-in-time security IDs (ticker reuse).
11. Delisting returns matter for asset-growth and distress results.
12. Short history: t > 3 for anything we discover ourselves; t > 2 is acceptable for well-replicated signals.

**References**
- Replication: Hou, Xue & Zhang (2020) "Replicating Anomalies," *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v33y2020i5p2019-2133..html); Jensen, Kelly & Pedersen (2023) "Is There a Replication Crisis in Finance?," *JF* — [NBER w28432](https://www.nber.org/papers/w28432), [data](https://jkpfactors.com/); Chen & Zimmermann (2022) "Open Source Cross-Sectional Asset Pricing," *CFR* — [Fed](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm), [data](https://www.openassetpricing.com/); McLean & Pontiff (2016) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32); Harvey, Liu & Zhu (2016) *RFS* — [SSRN](https://papers.ssrn.com/abstract=2513152); HXZ q-factors — [global-q.org](https://global-q.org/factors.html), q5 ([summary](https://alphaarchitect.com/building-a-better-q-factor-asset-pricing-model/)).
- D1: Loughran & Wellman (2011) *JFQA* — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v46y2012i06p1629-1650_00.html). D2: Eisfeldt, Kim & Papanikolaou (2022) "Intangible Value," *CFR* — [now](https://nowpublishers.com/article/Details/CFR-0113). D3: Novy-Marx (2013) "The Other Side of Value," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v108y2013i1p1-28.html). D4: Ball, Gerakos, Linnainmaa & Nikolaev (2016) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v121y2016i1p28-45.html). D5: Asness, Frazzini & Pedersen (2019) "Quality Minus Junk," *RAS* — [Springer](https://link.springer.com/10.1007/s11142-018-9470-2).
- D6: Sloan (1996) *TAR* — [PDF](https://www.cuhk.edu.hk/acy2/workshop/June2009Wasley/1996TAR).pdf); Hirshleifer, Hou, Teoh & Zhang (2004) *JAE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jaecon:v:38:y:2004:i::p:297-331); Green, Hand & Soliman (2011) "Going, Going, Gone?," *Mgmt Sci* — [RePEc](https://ideas.repec.org/a/inm/ormnsc/v57y2011i5p797-816.html). D7: Cooper, Gulen & Schill (2008) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v63y2008i4p1609-1651.html). D8: Pontiff & Woodgate (2008) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v63y2008i2p921-945.html); Daniel & Titman (2006) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:61:y:2006:i:4:p:1605-1643).
- D9: Piotroski (2000) *JAR* — [RePEc](https://econpapers.repec.org/RePEc:bla:joares:v:38:y:2000:i::p:1-41). D10: Beneish, Lee & Nichols (2013) *FAJ* — [SSRN](https://papers.ssrn.com/abstract=2241717). D11: Campbell, Hilscher & Szilagyi (2008) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:63:y:2008:i:6:p:2899-2939).
- D12: Novy-Marx (2015) "Fundamentally, Momentum is Fundamental Momentum" — [NBER w20984](https://www.nber.org/papers/w20984); Jegadeesh & Livnat (2006) "Revenue Surprises and Stock Returns," *JAE* — [RePEc](https://ideas.repec.org/a/eee/jaecon/v41y2006i1-2p147-171.html).
- D13: Hou, Mo, Xue & Zhang (2021) *Rev. Finance* ([summary](https://alphaarchitect.com/building-a-better-q-factor-asset-pricing-model/)). D15: Chan, Lakonishok & Sougiannis (2001) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v56y2001i6p2431-2456.html). D17: Soliman (2008) *TAR* — [link](https://www.sciencegate.app/document/10.2308/accr.2008.83.3.823). D19: Bartram & Grinblatt (2018) "Agnostic Fundamental Analysis Works," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v128y2018i1p125-147.html).
- Unverified (cited from memory by the survey): Bouchaud, Krueger, Landier & Thesmar (2019) "Sticky Expectations and the Profitability Anomaly," *JF*; Novy-Marx & Velikov (2016) "A Taxonomy of Anomalies and Their Trading Costs," *RFS*; Hou, van Dijk & Zhang (2012) *JAE*; So (2013) *JFE*; Ohlson (1980); Dichev (1998); Palazzo (2012).

### E. Events, corporate actions, flows and the calendar

Event signals are sparse, timed, and mostly unrelated to characteristic factors, so each one is a small but highly orthogonal sleeve. Daily rebalancing is where they pay off. **The most important infrastructure here is an earnings calendar.** Historical dates are inferred from 8-K Item 2.02 acceptance times and confirmed by volume spikes, since 10-Q filing dates lag the press release by days to weeks. Expected dates are projected from the same fiscal quarter last year. Building it unlocks E1–E5, D12, A7 and B13 together.

| ID | Idea | Build | Horizon | Data | Pri |
|---|---|---|---|---|---|
| E1 | **Earnings announcement premium** | Long *predicted* announcers over [−1, +1] against same-sector, same-size non-announcers. Use predicted dates only, never realised ones. Savor–Wilson: about 9.9%/yr, Sharpe above value and momentum. There are claims the US premium has migrated into 8-K windows, so test 2005–2025 directly | 3–5 d | 8-K 2.02 (free) / Benzinga calendar (2010+) | **P1** |
| E2 | Announcement-timing shifts | A firm that has not reported by its usual date signals bad news; early confirmation signals good news. Observable in real time. NT 10-Q/NT 10-K late-filing notices are a stronger version | 1–3 w | have + EDGAR | P1 |
| E3 | **Post-announcement drift from the announcement return (EAR)** | EAR = [t0−1, t0+1] return over a sector/beta-hedged benchmark, with t0 from the volume spike; hold t0+2..t0+60; combine with SUE (D12). Martineau (2022) finds large-cap PEAD essentially gone since about 2006 (contested in 2025), so expect what remains in the first 5–10 days | 1–3 m | have | P1 |
| E4 | Inattention conditioning (Friday, after-hours, busy days) | Friday announcements show a 15% smaller immediate response and a 70% larger delayed response. Interact E3 with Friday, pre-holiday and high-announcement-count flags | weeks | have; acceptance time from EDGAR | P2 |
| E5 | Announcement volume conditioning | Abnormal turnover on [t0, t0+1]; \|EAR\|/volume as an underreaction score | 1–4 w | have | P2 |
| E6 | 8-K item taxonomy and filing timing | Event studies per item: 1.01, 2.02, 2.05/2.06 impairments, 4.01 auditor change, **4.02 non-reliance (restatement)**, 5.02 officer departure, plus Friday after-4pm filings. Massive's 8-K disclosure taxonomy is pre-tagged; see F8 for LLM signing | 1–4 w | EDGAR; Massive 8-K disclosures | P1 |
| E7 | **Opportunistic insider buying** | Form 4 P/S codes; an insider is "routine" if they traded in the same month in each of the previous 3 years; the signal is net *opportunistic* buying over 1 m / shares outstanding. Opportunistic trades earn 82 bp/month value-weighted; routine trades about 0 | 1 m | EDGAR Form 4 (2003+); Massive Form 3/4 | **P1** |
| E8 | **Dividend month premium** | Long predicted payers (paid in m−3, −6, −9 or −12; sharper: declared ex-date) in the ~10 days before the ex-date; optionally short [0, +5] after it. As large as the value premium and less volatile | 2 w | have (dividends with declaration and ex dates) | **P1** |
| E9 | Dividend initiations, omissions and large changes | Initiation after 2+ years, omission (a predicted payment missed, observable in real time), \|Δ\| > 10%. Long initiations and increases, short omissions and cuts | 3–12 m | have | P2 |
| E10 | Stock-split drift | Long announcers from the declaration date. Largely decayed since 2000; splits are rare but reviving among mega-caps | 3–12 m | have | P3 |
| E11 | Buybacks and SEOs (events) | Execution is captured by D8. Announcements: Massive/Benzinga news or 8-K text; SEO detection from share jumps plus 424B prospectus filings | 1–12 m | news / EDGAR | P2 |
| E12 | IPO lockup expiry | List date + 180 calendar days (confirm from the S-1/424B); short [−5, +1]. Few IPOs reach the top 1000 within 180 days, so this needs a wider short universe | 1 w | have + EDGAR | P3 |
| E13 | Spin-offs | Reuse our spin-off pairing: long the spun-off company from day +20 (after index forced selling) and the parent for 6–24 m. Evidence is mixed | 6–24 m | have | P3 |
| E14 | Merger arbitrage | Detect deals from DEFM14A, S-4, SC TO-T, SC 14D9 and 8-K 1.01; long targets (short the acquirer in stock deals). Never select on realised completion. Crashes with the market | months | EDGAR; deal terms via text/vendor | P2 |
| E15 | **Russell reconstitution at the R1000/R2000 boundary** | Rank by total market cap on rank day; predict migrations with the banding rule; long R1000→R2000 movers, short the reverse, from rank day to reconstitution. **Semi-annual from 2026** (a second window in December). Our top-1000 sits on this boundary, so the research universe must include ranks ~800–1300 on rank dates | 4–8 w, 1–2×/yr | have | **P1** |
| E16 | S&P 500 addition prediction | Model the addition probability from eligibility rules (size, GAAP profitability, float, liquidity); trade anticipation. The announcement effect fell from 7.6% (1990s) to 0.8% | weeks | have + membership history | P3 |
| E17 | Fund-flow pressure / fire sales | Flow-induced trading (FIT) = Σ holdings × flow; contrarian over 1–2 years | 1–24 m | CRSP MF (paid); 13F + N-PORT (partial, free) | P3 |
| E18 | **Short interest, days-to-cover, short volume** | DTC = SI / ADV; short the top decile; rebalance on each release with the publication lag. Daily short-volume ratio as a fast variant | 2 w (SI), daily (SV) | Massive SI (2017-12+), short volume (2024-02+); FINRA files for a longer history | P1 |
| E19 | Analyst rating and price-target changes | Net upgrades − downgrades over 5–20 d; downgrades drift most | 1–3 m | Benzinga ratings (2011-12+, paid) | P2 |
| E20 | Guidance surprise | Guidance midpoint − consensus at issuance; revision vs previous guidance | 5–60 d | Benzinga guidance (2011-09+, paid) | P2 |
| E21 | Macro-day beta and pre-FOMC drift | Beta is priced only on scheduled macro days: long high-beta on FOMC/CPI/NFP days (and the day before FOMC), BAB-tilted otherwise | days | FOMC/BLS calendars (free) | P2 |
| E22 | Turn-of-month, option-expiration week | Turn of month: tilt to liquid high-beta names on days −1..+3. Option-expiration (OpEx) week: long stocks with high option activity. Small and fragile; calendar effects "rotate" | days | have (+options volume) | P3 |
| E23 | Seasonal overlays | Tax-loss selling (long YTD losers from mid-December into January), quarter-end window dressing (fade the last/first 5 days), holidays. Timing modifiers on A/C signals, not standalone alphas | days | have | P2 |

**References**
- E1: Frazzini & Lamont (2007) — [NBER w13090](https://www.nber.org/papers/w13090); Savor & Wilson (2016) "Earnings Announcements and Systematic Risk," *JF* — [PDF](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Draft20111215p_edited.pdf); Barber, De George, Lehavy & Trueman (2013) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v108y2013i1p118-138.html); "The Disappearing Earnings Announcement Premium" — [PDF](https://www.iimb.ac.in/ARC2020/Papers/The_Disappearing_Earnings_Announcement_Premium.pdf).
- E2: Johnson & So (2018) "Time Will Tell," *JFQA* (unverified).
- E3: Chordia & Shivakumar (2006) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v80y2006i3p627-656.html); Martineau (2022) "Rest in Peace Post-Earnings Announcement Drift," *CFR* — [RePEc](https://ideas.repec.org/a/now/jnlcfr/104.00000122.html); 2025 rebuttal — [UCLA Anderson Review](https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again).
- E4: DellaVigna & Pollet (2009) "Investor Inattention and Friday Earnings Announcements," *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v64y2009i2p709-749.html).
- E7: Cohen, Malloy & Pomorski (2012) "Decoding Inside Information," *JF* — [NBER w16454](https://www.nber.org/papers/w16454).
- E8: Hartzmark & Solomon (2013) "The Dividend Month Premium," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v109y2013i3p640-660.html).
- E9: Michaely, Thaler & Womack (1995) *JF* (unverified).
- E10: Ikenberry, Rankine & Stice (1996) *JFQA* — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v31y1996i03p357-375_00.html); Ikenberry & Ramnath (2002) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v15y2002i2p489-526.html); no-drift survey — [MPRA](https://mpra.ub.uni-muenchen.de/53888/1/MPRA_paper_53888.pdf).
- E11: Ikenberry, Lakonishok & Vermaelen (1995) "Market Underreaction to Open Market Share Repurchases," *JFE* — [NBER w4965](https://www.nber.org/papers/w4965); Loughran & Ritter (1995) "The New Issues Puzzle," *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v50y1995i1p23-51.html).
- E12: Field & Hanka (2001) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v56y2001i2p471-500.html). E13: Cusatis, Miles & Woolridge (1993) *JFE* — [link](https://www.academia.edu/87621500/Restructuring_through_spinoffs). E14: Mitchell & Pulvino (2001) *JF* — [PDF](https://www.johnhcochrane.com/s/mitchell-pulvino-characteristics-of-risk-and-return-JF.pdf).
- E15: Madhavan (2003) "The Russell Reconstitution Effect," *FAJ* — [RePEc](https://ideas.repec.org/a/taf/ufajxx/v59y2003i4p51-64.html); Chang, Hong & Liskovich (2015) *RFS* — [NBER w19290](https://www.nber.org/papers/w19290.pdf); FTSE Russell on semi-annual reconstitution — [LSEG](https://www.lseg.com/en/insights/ftse-russell/what-you-need-to-know-about-this-years-russell-recon1).
- E16: Greenwood & Sammon (2025) "The Disappearing Index Effect," *JF* — [NBER w30748](https://www.nber.org/system/files/working_papers/w30748/w30748.pdf); Patel & Welch (2017) *RAPS* — [RePEc](https://ideas.repec.org/a/oup/rasset/v7y2017i2p172-208..html).
- E17: Lou (2012) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v25y2012i12p3457-3489.html); Coval & Stafford (2007) *JFE* — [NBER w11357](https://www.nber.org/papers/w11357).
- E18: Boehmer, Jones & Zhang (2008) "Which Shorts Are Informed?," *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v63y2008i2p491-527.html); Hong, Li, Ni, Scheinkman & Yan, "Days to Cover and Stock Returns" — [NBER w21166](https://www.nber.org/papers/w21166.pdf).
- E19: Womack (1996) *JF* (unverified).
- E21: Lucca & Moench (2015) "The Pre-FOMC Announcement Drift," *JF* — [NY Fed](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html); Savor & Wilson (2014) "Asset Pricing: A Tale of Two Days," *JFE* — [PDF](https://faculty.wharton.upenn.edu/wp-content/uploads/2013/06/draft20130612pp-full.pdf).
- E22: Quantpedia turn-of-month summary — [link](https://quantpedia.com/Screener/Details/41); Stivers & Sun (2013) *JBF* — [RePEc](https://econpapers.repec.org/RePEc:eee:jbfina:v:37:y:2013:i:11:p:4226-4240).

### F. News, text and LLMs

This family is the most orthogonal source of information available to us, because price data cannot see it. It is also where look-ahead risk is largest (see the hygiene rules below). Each source differs in history depth and timing, and that decides what can be backtested when:

| Source | History | Content | Timing | Cost |
|---|---|---|---|---|
| Massive `/v2/reference/news` | 2016-06-22 → | title, description (summary), keywords, `tickers[]`, `insights[]` (LLM sentiment label per ticker, **backfill depth unknown**) | `published_utc` = publisher time; ingested hourly | in our plan |
| Benzinga news on Massive `/benzinga/v2/news` | 2009-04-27 → | full HTML body (optional), channels, tags, tickers, `published`, `last_updated` | real-time | ~$99/month add-on |
| Benzinga earnings / guidance / ratings | 2010 / 2011 / 2011-12 → | dates and time, estimate vs actual, surprise, guidance ranges, rating and price-target actions | real-time | add-ons |
| Massive filings: 10-K sections, risk-factor taxonomy, 8-K disclosure taxonomy, 8-K text | depth undocumented, so probe it | pre-parsed and pre-classified text | **date only, no time** | in plan |
| SEC EDGAR | full text 2001+, indexes 1994+ | everything; **acceptance datetime** in each header | exact | free |
| Loughran–McDonald (SRAF), Hoberg–Phillips data library | 1990s+ | dictionaries, parsed 10-X files, TNIC peers, fluidity | annual | free |
| Earnings-call transcripts | vendor-dependent, thin before ~2015 | Q&A text (audio from some vendors) | call time | vendor |
| GDELT, Google Trends, StockTwits/Reddit | 2013+ / sampled / patchy | broad, noisy | varies | free / restricted |

| ID | Idea | Build | Horizon | Data | Pri |
|---|---|---|---|---|---|
| F1 | **News vs no-news conditional reversal** | Split residual moves into news days and no-news days by ticker tags; run reversal only on no-news names and drift on news names (or interact A-family reversal with a news dummy) | 1–5 d | Benzinga 2009+, Massive 2016+ | **P1** |
| F2 | **LLM headline sentiment drift** | Claude (Haiku, batch API) labels each (headline+teaser, ticker) good, bad or irrelevant; aggregate news in the window from the close at t−1 to the close at t (minus a buffer); long the top decile, short the bottom. Benchmarks: Massive `insights`, Loughran–McDonald, FinBERT. Lopez-Lira–Tang find LLM-predicted drift, strongest after negative news, which **declines as LLM adoption rises** | 1–5 d | Benzinga | **P1** |
| F3 | Embedding-based news return model | Embed bodies, average per stock-day, walk-forward ridge/logistic on next-day residual return. Chen–Kelly–Xiu find embeddings beat sentiment-only | 1 d | Benzinga | P2 |
| F4 | Stale-news overreaction | Staleness = max cosine similarity to the firm's previous 10 stories; fade day-t moves on stale news over a week | 1 w | Benzinga bodies | P2 |
| F5 | Attention shocks | Abnormal news count (vs 60-day median) combined with G-family abnormal volume and trade count; short high-attention names over 1–2 w | 1–2 w | news + have | P2 |
| F6 | Media coverage premium | Low trailing coverage (residualised on size) earns a premium; weak recently, so use as a conditioner | 1 m | news | P3 |
| F7 | **Lazy Prices** | Cosine/Jaccard similarity of each 10-K/10-Q to the same filing type a year earlier, overall and per section (risk factors, legal, MD&A); long "non-changers", short "changers". Up to 188 bp/month alpha, with **no announcement reaction** | 3–6 m | EDGAR / Massive 10-K sections | **P1** |
| F8 | **Risk-factor and 8-K taxonomy changes** | New or removed risk-factor categories vs last year (Massive's three-level taxonomy) with LLM severity scores; LLM-signed 8-K disclosure categories for E6 | 1–6 m | Massive filings | P1 |
| F9 | Readability and tone | Fog/length and LM negative/uncertainty share, as changes vs the firm's own history; quality input or conditioner | quarterly | EDGAR | P3 |
| F10 | Text-peer graph | 10-K `business` embeddings give the B5 peers; also use text peers for residualisation in A13/A15 and for pair selection | — | EDGAR / Massive | **P1 (infra)** |
| F11 | News propagation to linked firms | When a node has a news-driven move (big move plus LLM sentiment), predict drift in linked stocks not mentioned in the story; daily now, 5-minute later (J-family) | 1–5 d | news + graph | P1 |
| F12 | Guidance and analyst-action drift | Structured Benzinga fields; see E19/E20 | 5–60 d | Benzinga | P2 |
| F13 | Earnings-call tone, evasiveness and deception | LLM scores each Q&A answer for responsiveness, hedging and tone; signal = change vs the prior call. CFO deception markers earn −4% to −11% annual alpha | 1–60 d | transcripts (vendor) | P2 |
| F14 | Overnight news gap trades | Interact the open gap with overnight news presence and sentiment: fade no-news gaps, ride sentiment-aligned news gaps. Needs open→close execution | 1 d | have + news | P2 |
| F15 | Intraday news reaction | 5-minute jump detection, tagged by news in the previous N minutes; continuation for news jumps, fade for no-news jumps (J-family) | 30–120 min | intraday + Benzinga | P2 |
| F16 | Social and retail chatter | Abnormal message volume and bullishness; fade extreme hype. Availability is the weakest of any idea here | days | StockTwits/Reddit | P3 |
| F17 | Our own LLM "analyst" features | Structured per-filing extraction (guidance tone, capex plans, customer concentration, litigation, buyback authorisations) into a panel of text features for I-family models | — | EDGAR + Claude | P2 |

**Look-ahead and LLM-leakage rules (mandatory)**
- **Timestamps.** Keep the *earliest* record for each item (Benzinga `last_updated` revisions can change tickers or body). Add a 1–5 minute latency buffer intraday. Massive news is batched hourly, so use it for daily signals only, and log our own first-seen times from now on. Assign items to sessions in ET with DST; anything after ~15:50 ET belongs to the next session's signal, and overnight items belong to the gap signal.
- **Filings carry dates, not times.** EDGAR assigns filings accepted after 5:30 pm ET to the next business day, and Massive filing endpoints have no time. Use the EDGAR acceptance datetime and trade at the next session after acceptance.
- **Ticker mapping.** `tickers[]` must be mapped to permanent security IDs *as of the publish date* (ticker reuse). Normalise article counts within year, because vendor coverage drifts.
- **LLM training data.** The model knows what happened during its training period. Headline results must come from news *after* the model's knowledge cutoff; record the model ID for every run. For pre-cutoff backtests, mask company names, tickers and dates (Glasserman–Lin find the "distraction" effect from general firm knowledge matters more than pure look-ahead, especially for large firms, which is our universe). Use the LLM as a *classifier* ("good, bad or irrelevant for X?") and never give it prices or dates. Always run a leak-free baseline alongside (LM dictionary / TF-IDF): **an LLM that beats the baseline only before its cutoff is leaking.**
- **Cost.** 2009-to-today Benzinga is millions of items: use Haiku with the batch API and prompt caching, and cache scores keyed by (article, ticker, model).

**References**
- Massive docs: [news](https://massive.com/docs/rest/stocks/news), [Benzinga news](https://massive.com/docs/rest/partners/benzinga/news.md), [Benzinga partner page](https://massive.com/partners/benzinga), [10-K sections](https://massive.com/docs/rest/stocks/filings/10-k-sections.md), [8-K disclosures](https://massive.com/docs/rest/stocks/filings/8-k-disclosures.md), [docs index](https://massive.com/docs/llms.txt); [EDGAR full-text search FAQ](https://www.sec.gov/edgar/search/efts-faq.html); [SRAF](https://sraf.nd.edu/); [GDELT](https://www.gdeltproject.org/data.html).
- F1: Chan (2003) *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:70:y:2003:i:2:p:223-260).
- F2: Lopez-Lira & Tang, "Can ChatGPT Forecast Stock Price Movements?" — [arXiv 2304.07619](https://arxiv.org/abs/2304.07619); Tetlock (2007) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v62y2007i3p1139-1168.html); Tetlock, Saar-Tsechansky & Macskassy (2008) "More than Words," *JF* — [PDF](https://www.columbia.edu/~pt2238/papers/TSM_More_Than_Words_08_06.pdf).
- F3: Chen, Kelly & Xiu, "Expected Returns and Large Language Models" — [slides](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2024/09/Kelly-WhartonJL.pdf); Araci (2019) FinBERT — [arXiv 1908.10063](https://arxiv.org/abs/1908.10063); Ke, Kelly & Xiu, "Predicting Returns with Text Data" (NBER w26186, unverified).
- F4: Tetlock (2011) "All the News That's Fit to Reprint," *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v24y2011i5p1481-1512.html).
- F5: Barber & Odean (2008) "All That Glitters," *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v21y2008i2p785-818.html); Da, Engelberg & Gao (2011) "In Search of Attention," *JF* — [PDF](https://rady.ucsd.edu/faculty/directory/engelberg/pub/portfolios/GOOGLE.pdf).
- F6: Fang & Peress (2009) *JF* — [PDF](https://www.insead.edu/sites/insead/files/assets/faculty-personal-site/lily-hua-fang/documents/media-coverage-and-the-cross-section-of-stock-returns.pdf).
- F7: Cohen, Malloy & Nguyen (2020) "Lazy Prices," *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v75y2020i3p1371-1415.html), [NBER w25084](https://www.nber.org/papers/w25084).
- F9: Li (2008) *JAE* — [RePEc](https://ideas.repec.org/a/eee/jaecon/v45y2008i2-3p221-247.html); Loughran & McDonald (2011) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v66y2011i1p35-65.html).
- F13: Larcker & Zakolyukina (2012) "Detecting Deceptive Discussions in Conference Calls," *JAR* — [RePEc](https://ideas.repec.org/a/bla/joares/v50y2012i2p495-540.html); Mayew & Venkatachalam (2012) *JF* (unverified).
- Leakage: Glasserman & Lin (2023) — [arXiv 2309.17322](https://arxiv.org/abs/2309.17322).
- Unverified: Jiang, Li & Wang (2021) "Pervasive Underreaction," *JFE*; Boudoukh, Feldman, Kogan & Richardson, "Which News Moves Stock Prices?" (NBER w18725); Chen, De, Hu & Hwang (2014) *RFS*; Cookson et al. *JFE*; Bradley et al. *RFS*; Lerman & Livnat (2010) *RAS*.

### G. Volatility, liquidity, volume and price-pattern signals (and the feature library)

These are microstructure signals built from daily OHLCV, VWAP and **transaction counts**. Few academic panels have transaction counts, so that column is an under-mined input for us. Hou–Xue–Zhang find 96% of "trading-friction" *level* anomalies fail with NYSE breakpoints and value weighting, so in the top-1000 universe treat IVOL, beta, turnover and illiquidity levels mainly as **features and risk exposures**, and hold them to |t| > 3. The short-horizon microstructure signals are a different population of effects.

**Data caveats to settle first:**
1. Massive daily high/low/VWAP include extended-hours trades. This inflates Parkinson, Garman–Klass and Corwin–Schultz estimates; Rogers–Satchell, Abdi–Ranaldo and EDGE are the more robust choices.
2. Confirm that the daily open is the official 9:30 open, not a pre-market print. This matters for C16, A1, A6 and G13–G15.
3. **From 2026-12-07 Massive runs an overnight session (9 PM–4 AM ET).** Daily bars are now stamped 21:00 ET of the previous evening (our validation already maps that to the session date), and daily O/H/L/V may now include overnight trades. The fix is to rebuild regular-session OHLC/VWAP from minute bars (§5).

| ID | Idea | Build | Horizon | Pri |
|---|---|---|---|---|
| G1 | Idiosyncratic volatility (−) | std of residuals vs market + sector over 21/63 d. Negative among overpriced stocks, positive among underpriced (Stambaugh–Yu–Yuan), so **interact with a mispricing proxy**. The premium is earned intraday | 1 m | P2 |
| G2 | Low beta / BAB | Frazzini–Pedersen beta (5 y of 3-day overlapping correlation × 1 y vol ratio, shrunk to 1). In a beta-neutral book this is mainly a risk exposure; see H1 | 1 m | P2 |
| G3 | MAX / lottery demand (−) | Mean of the top-5 daily returns over 21 d, scaled by 63 d vol to separate it from IVOL (corr. 0.7–0.8) | 1 m | P2 |
| G4 | Realised skewness, co-skewness (−) | 63 d skew of idiosyncratic residuals; co-skew E[ε_i ε_m²] over 252 d. ACJV: 19 bp/week (t = 3.7) with intraday data, so the daily version is noisier | 1 w–1 m | P3 |
| G5 | Volatility-of-volatility (−) | CV of 5-day Parkinson-vol blocks over 126 d (a daily adaptation of the implied-vol version: high vol-of-vol underperforms by about 8%/yr) | 1 m | P2 |
| G6 | High-volume return premium (+) | Abnormal volume V/mean(V₋₅₀..₋₁), strongest when the volume spike comes *without* an abnormal return | ~20 d | P1 |
| G7 | Turnover level and variability (−) | TO_63, CV(TO)_126. Use the ratio form TO_21/TO_252 to cancel noisy shares outstanding | 1 m | P3 |
| G8 | **Volume-conditioned reversal** | s = −r_{1..5d} × rank(abnormal volume) (Campbell–Grossman–Wang: liquidity moves on high volume reverse); flip to continuation in high information-asymmetry names (Llorente et al.) | 1–5 d | **P1** |
| G9 | Illiquidity change and liquidity beta | ΔILLIQ = log(ILLIQ_21/ILLIQ_252); β on market ΔILLIQ innovations (Pástor–Stambaugh about 7.5%/yr, older sample). The level is a feature and a cost-model input | 1 m | P2 |
| G10 | Spread estimators | Roll, Corwin–Schultz, Abdi–Ranaldo, EDGE (Ardia–Guidotti–Kroencke 2024; R pkg `bidask`). **Primary use: the cost model**, plus liquidity features | — | **P1 (infra)** |
| G11 | **Trade-size and trade-count attention** | ATS = V/N; rATS = ATS_5/ATS_252; abnormal N = N_t/mean(N_252). Retail-attention shocks show up as more, smaller trades, then overpricing. Only ranks and time-series ratios are valid, because average trade size fell ~7× over 1993–2014. **Novel, untested and specific to our data** | 1–20 d | **P1** |
| G12 | Overnight/intraday decomposition | See C16 and A6. The strongest t-stats in this family: value-weighted overnight-decile alpha of 3.47%/month (t = 16.8). Momentum and reversal premia accrue overnight; size, IVOL, beta and turnover premia accrue intraday | 1–12 m | **P1** |
| G13 | Overnight sentiment (Aboody et al.) | −rank(21 d overnight return), held for months: short-run persistence, then long-run reversal; strongest in hard-to-value, low-institutional-ownership names | 1–12 m | P2 |
| G14 | Opening overpricing / gap fill | Gap z = o_t/σ_63; fill ratio −d_t/o_t; −(o_t × abnormal volume). Attention pushes the open too high (+10 bp overnight, −7 bp intraday) | 1 d | P2 (open→close execution) |
| G15 | Close-vs-VWAP, CLV, candle body | (C − VWAP)/(VWAP·σ); CLV = ((C−L) − (H−C))/(H−L); (C−O)/(H−L). Use as features. Discrete candlestick patterns add no value (Marshall–Young–Rose) | 1–3 d | P2 |
| G16 | **WorldQuant "101 Formulaic Alphas" batch** | Build a small operator DSL (`rank`, `ts_rank`, `delta`, `correlation`, `decay_linear`, `IndNeutralize` on SIC) and evaluate all 101 net of costs. Average holding 0.6–6.4 d; mean pairwise correlation 15.9%. Many will have decayed, but the DSL becomes permanent research tooling | 1–6 d | **P1** |
| G17 | Vol-scaled trend / MA signals | C/MA_n − 1 (n = 10, 50, 200), breakout C ≥ max_252, interacted with IVOL rank (MA rules work best in high-vol stocks and are uncorrelated with momentum) | 1 m | P2 |
| G18 | Nominal price / lottery composite | rank(−log P) + rank(IVOL) + rank(iskew) + rank(abnormal N). Few sub-$5 names in our universe, so use within-sector as a feature | 1 m | P3 |
| G19 | Vol-term-structure and jump proxies | RV_5/RV_63, RV_21/RV_252; overnight variance share; jump proxy = close-to-close RV − Rogers–Satchell RV. Regime features; a true variance risk premium needs implied vol (§5, options) | — | P2 |

**Feature library v1 (daily, about 70 features).** Computed at close t. Every feature is stored in three forms: (a) a cross-sectional rank in [−0.5, 0.5]; (b) a sector-neutral rank (SIC2, falling back to a coarser grouping below 10 names); (c) for vol, volume and spread features, a time-series z-score against the stock's own 252-day history. Winsorise at the 1st and 99th percentiles. Never feed raw levels that drift over time (trade size, dollar volume). Windows are 5/21/63/252 unless stated.

| Family | Features |
|---|---|
| Volatility | rv_cc (21/63/252); Parkinson, Garman–Klass, Rogers–Satchell, Yang–Zhang (21/63); vol term structure (5/63, 21/252); overnight variance share; jump proxy; vol-of-vol (126); IVOL vs market + sector (21/63); systematic R² (63/252) |
| Beta | OLS β (252); Frazzini–Pedersen β; downside β |
| Higher moments | skew, idiosyncratic skew, kurtosis (63/252); co-skew (252); MAX5, MAX5/σ, MIN5 (21); lottery score |
| Price | log price (unadjusted) |
| Volume | log dollar volume; turnover (21/63/252); turnover ratios (5/252, 21/252); abnormal volume (1/5); turnover CV; volume trend; corr(r, ΔlnV); corr(\|r\|, lnV); WQ#3 −corr(rank O, rank V, 10) |
| Trades (**ours**) | relative trade size ATS_5/ATS_252; abnormal trade count (1/5); cross-sectional ATS rank; Δ ln(DV/N) |
| Liquidity | Amihud (21/252, log); Amihud change; intraday Amihud (\|d\|/DV); Roll; Corwin–Schultz; Abdi–Ranaldo; EDGE; liquidity β; zero-volume days (filter) |
| Overnight/intraday | Σ overnight and Σ intraday (5/21); long EWMAs of each (skip 21 d); tug = EWMA_on − EWMA_id; gap z; gap fill |
| Intraday shape | CLV (1/5); body (C−O)/(H−L) (1/5); close-vs-VWAP (1/5); √(HL) − VWAP (WQ#41); range relative to its 21 d mean |
| Reversal | sector-residual rev_1, rev_5; rev × abnormal volume; WQ#12 sign(ΔV)·(−Δc) |
| Trend | C/MA (10/50/200); 52-week-high proximity; 12-1 momentum; momentum × turnover; MA × IVOL |
| Regime (time series, not ranked) | market RV_21; market vs its 200 d MA; cross-sectional dispersion; average pairwise correlation; VIX² − RV (if VIX acquired) |
| Categorical | sector id |

Families C, D, E, F and H contribute their own signals as further features (§3 I1). Explicit interaction features (rev × volume, momentum × turnover, MA × IVOL) are worth adding because shallow trees find them slowly.

**References**
- G1: Ang, Hodrick, Xing & Zhang (2006) *JF* — [NBER w10852](https://www.nber.org/papers/w10852); Stambaugh, Yu & Yuan (2015) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:70:y:2015:i:5:p:1903-1948).
- G2: see H1. G3: Bali, Cakici & Whitelaw (2011) "Maxing Out," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446).
- G4: Amaya, Christoffersen, Jacobs & Vasquez (2015) *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:118:y:2015:i:1:p:135-167); Harvey & Siddique (2000) *JF* — [PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P56_Conditional_skewness_in.pdf).
- G5: Baltussen, van Bekkum & van der Grient (2018) "Unknown Unknowns," *JFQA* — [PDF](https://personal.eur.nl/vanbekkum/2018JFQA_unknown_unknowns.pdf).
- Range estimators: Parkinson (1980) — [RePEc](https://econpapers.repec.org/RePEc:ucp:jnlbus:v:53:y:1980:i:1:p:61-65); Garman & Klass (1980) — [RePEc](https://econpapers.repec.org/RePEc:ucp:jnlbus:v:53:y:1980:i:1:p:67-78); Yang & Zhang (2000) — [RePEc](https://econpapers.repec.org/RePEc:ucp:jnlbus:v:73:y:2000:i:3:p:477-91).
- G6: Gervais, Kaniel & Mingelgrin (2001) "The High-Volume Return Premium," *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:56:y:2001:i:3:p:877-919).
- G7: Lee & Swaminathan (2000) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:55:y:2000:i:5:p:2017-2069); Chordia, Subrahmanyam & Anshuman (2001) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v59y2001i1p3-32.html).
- G8: Campbell, Grossman & Wang (1993) *QJE* — [NBER w4193](https://www.nber.org/papers/w4193); Llorente, Michaely, Saar & Wang (2002) *RFS* — [NBER w8312](https://www.nber.org/papers/w8312).
- G9: Amihud (2002) — [PDF](https://www.cis.upenn.edu/~mkearns/finread/amihud.pdf); Pástor & Stambaugh (2003) *JPE* — [RePEc](https://econpapers.repec.org/RePEc:ucp:jpolec:v:111:y:2003:i:3:p:642-685); Acharya & Pedersen (2005) *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:77:y:2005:i:2:p:375-410).
- G10: Roll (1984) — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:39:y:1984:i:4:p:1127-39); Corwin & Schultz (2012) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:67:y:2012:i:2:p:719-760); Abdi & Ranaldo (2017) *RFS* — [RePEc](https://econpapers.repec.org/RePEc:oup:rfinst:v:30:y:2017:i:12:p:4437-4480.); Ardia, Guidotti & Kroencke (2024) EDGE, *JFE* — [`bidask`](https://cran.r-project.org/web/packages/bidask/bidask.pdf).
- G11: Kyle, Obizhaeva & Tuzun (trade-size decline) — [PDF](https://pages.nes.ru/aobizhaeva/Kyle_Obizhaeva_Tuzun.pdf); Barber & Odean (2008) — [RePEc](https://econpapers.repec.org/RePEc:oup:rfinst:v:21:y:2008:i:2:p:785-818).
- G12: Lou, Polk & Skouras (2019) — [PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf); Bogousslavsky (2021) "The Cross-Section of Intraday and Overnight Returns," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:141:y:2021:i:1:p:172-194).
- G13: Aboody, Even-Tov, Lehavy & Trueman (2018) *JFQA* — [PDF](https://anderson-review.ucla.edu/wp-content/uploads/2021/03/Aboody-et-al_overnight_returns_and_firmspecific_investor_sentiment_JFQA2018.pdf).
- G14: Berkman, Koch, Tuttle & Zhang (2012) "Paying Attention," *JFQA* — [PDF](https://kuscholarworks.ku.edu/bitstream/1808/10965/1/Koch_Paying%20Attention.pdf).
- G15/G16: Kakushadze (2016) "101 Formulaic Alphas" — [arXiv 1601.00991](https://arxiv.org/abs/1601.00991); Marshall, Young & Rose (2006) *JBF* — [RePEc](https://econpapers.repec.org/RePEc:eee:jbfina:v:30:y:2006:i:8:p:2303-2323).
- G17: Han, Yang & Zhou (2013) *JFQA* — [RePEc](https://econpapers.repec.org/RePEc:cup:jfinqa:v:48:y:2013:i:05:p:1433-1461_00); Brock, Lakonishok & LeBaron (1992) *JF* — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:47:y:1992:i:5:p:1731-64); Neely, Rapach, Tu & Zhou (2014) *Mgmt Sci* — [RePEc](https://econpapers.repec.org/RePEc:inm:ormnsc:v:60:y:2014:i:7:p:1772-1791).
- G18: Birru & Wang (2016) "Nominal Price Illusion," *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:119:y:2016:i:3:p:578-598); Kumar (2009) "Who Gambles in the Stock Market?," *JF*.
- G19: Bollerslev, Tauchen & Zhou (2009) *RFS* — [RePEc](https://econpapers.repec.org/RePEc:oup:rfinst:v:22:y:2009:i:11:p:4463-4492).

### H. Low risk, correlation, dispersion and factor timing

These operate at the factor or regime level. Several of them are not new cross-sections but **overlays** that decide *when* and *how much* of the other families to hold. For a book whose main alpha (reversal) is regime-dependent, that may be worth more than another signal.

| ID | Idea | Build | Horizon | Data | Pri |
|---|---|---|---|---|---|
| H1 | Betting against beta | Low-beta long, high-beta short, each leg scaled to beta 1; in our stack the optimizer enforces beta neutrality and BAB enters as a score. Novy-Marx–Velikov show much of BAB comes from effective equal weighting; Liu–Stambaugh–Yuan find it disappears once IVOL is controlled. It still earns after costs, largely through profitability/investment tilts | 1 m | have | P2 |
| H2 | **Betting against correlation (BAC) and SMAX** | Within vol quintiles, long low / short high 5-year correlation with the market (or the first PC), vol-matched: isolates the leverage-constraint channel. SMAX = MAX5 / 1-year vol isolates lottery demand | 1 m | have | P1 |
| H3 | **Dispersion/VIX-conditioned reversal** | Same as A18, the single most important overlay: reversal is liquidity provision, and its Sharpe rises with VIX. Equity-only proxies: cross-sectional residual dispersion (5/21 d EWMA), market RV, mean \|PCA residual\|. Trade reversal hard only when it pays; this directly attacks our turnover problem | overlay | have (+VIX) | **P1** |
| H4 | Dispersion predicts factor premia | High cross-sectional dispersion predicts a higher value premium and a lower momentum premium. Tilt style weights in the combiner by z-scored monthly dispersion; keep it to 1–2 parameters (about 200 independent months) | 1 m | have | P2 |
| H5 | **Factor momentum** | See C11 | 1 m | have | P1 |
| H6 | Factor timing via anomaly PCs | Haddad–Kozak–Santosh: forecast the top 5 PCs of our characteristic-factor returns from their own value spread (long-leg B/M − short-leg B/M) with shrunk univariate regressions; a pure timing Sharpe of about 0.71. Exploratory because the financials history is short | 1 m | financials | P3 |
| H7 | **Crowding gauges per alpha** | Lou–Polk "comomentum" generalised: average pairwise residual correlation within each alpha's long leg and short leg over 52 weeks. High crowding predicts reversal of the alpha's returns, so down-weight it (Aug 2007 is the canonical warning) | overlay | have | P1 |
| H8 | Industry momentum vs within-industry reversal | See A2 and C3 | — | — | — |
| H9 | Volatility management per alpha stream | Weight ∝ forecast Sharpe / forecast vol (EWMA) at the stream level. Disputed (Cederburg et al. find no consistent out-of-sample gain; DeMiguel et al. find gains in a multifactor, cost-aware setting). **Never inverse-vol-scale reversal**, whose Sharpe rises with vol | overlay | have | P2 |
| H10 | ETF non-fundamental demand | Stocks with high ETF ownership are more volatile and earn up to 56 bp/month; flow-induced moves revert (see A17) | 1–5 d / 1 m | ETF holdings (acquire) | P2 |
| H11 | Correlation risk premium / implied correlation | Implied correlation exceeds realised (Driessen–Maenhout–Vilkov). Equity-only: realised average pairwise correlation as a gross-exposure regime input (stat-arb suffers when correlation spikes and dispersion collapses). With options: implied − realised correlation as a timing variable, single-stock variance risk premium and IV skew as cross-sectional alphas, and the dispersion trade itself | overlay → options | have → options | P2 |
| H12 | Market-level regime features | Breadth, market vs its 200 d MA, average correlation, dispersion, RV term structure, credit and rates when added. **Fed as features to the combiner, not as separate per-regime models** (those halve the sample and multiply the number of trials) | — | have (+macro) | P2 |

**References**
- H1: Frazzini & Pedersen (2014) "Betting Against Beta," *JFE* — [NBER w16601](https://www.nber.org/papers/w16601); Novy-Marx & Velikov (2022) "Betting Against Betting Against Beta," *JFE* — [PDF](https://mysimon.rochester.edu/novy-marx/research/BABAB.pdf); Liu, Stambaugh & Yuan (2018) *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:128:y:2018:i:1:p:1-15); Baker, Bradley & Wurgler (2011) *FAJ* — [SSRN](https://papers.ssrn.com/abstract=1745108).
- H2: Asness, Frazzini, Gormsen & Pedersen (2020) "Betting Against Correlation," *JFE* — [AQR](https://www.aqr.com/Insights/Perspectives/Betting-Against-Correlation).
- H3: Nagel (2012) "Evaporating Liquidity," *RFS* — [NBER w17653](https://www.nber.org/papers/w17653).
- H4: Stivers & Sun (2010) *JFQA* — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v45y2010i04p987-1014_00.html); Angelidis et al. (G7 evidence) — [PDF](https://eprints.soton.ac.uk/381012/1/Stock_20Market_20Dispersion.pdf).
- H5: Ehsani & Linnainmaa (2022) — [NBER w25551](https://www.nber.org/papers/w25551); Gupta & Kelly (2019) — [PDF](https://www.Aqr.Com/-/media/AQR/Documents/Insights/Journal-Article/Factor-Momentum-Everywhere-JPM-Quant-19.pdf?sc_lang=en); Daniel & Moskowitz (2016) — [NBER w20439](https://www.nber.org/papers/w20439).
- H6: Haddad, Kozak & Santosh (2020) "Factor Timing," *RFS* — [NBER w26708](https://nber.org/papers/w26708).
- H7: Lou & Polk (2022) "Comomentum," *RFS* — [LSE](https://eprints.lse.ac.uk/109318/).
- H9: Moreira & Muir (2017) *JF* — [NBER w22208](https://www.nber.org/papers/w22208); Cederburg, O'Doherty, Wang & Yan (2020) *JFE* — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:138:y:2020:i:1:p:95-117); DeMiguel et al. (2024) *JF* — [PDF](https://lbsresearch.london.edu/id/eprint/3716/1/The%20Journal%20of%20Finance%20-%202024%20-%20DeMIGUEL%20-%20A%20Multifactor%20Perspective%20on%20Volatility%E2%80%90Managed%20Portfolios.pdf).
- H10: Ben-David, Franzoni & Moussawi (2018) "Do ETFs Increase Volatility?," *JF* — [NBER w20071](https://www.nber.org/papers/w20071).
- H11: Driessen, Maenhout & Vilkov (2009) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v64y2009i3p1377-1406.html).

### I. Machine-learning models

Gu–Kelly–Xiu and the rest of this literature agree on two points. First, nonlinear models (trees, neural nets) beat linear ones because of interactions between predictors. Second, every method ranks **momentum, liquidity and volatility** variants as the dominant signals. The headline numbers mostly come from monthly CRSP studies that include microcaps. Avramov–Cheng–Metzker show that ML profits shrink sharply under value weighting, without distressed and microcap stocks, and after realistic costs. **In the top-1000 universe at daily frequency, expect daily rank ICs of roughly 0.01–0.03.** Those are far smaller than published figures, but far more implementable. The ML stack is also where overfitting is most dangerous, so it runs only inside the protocol in §4.

| ID | Project | Build | Pri |
|---|---|---|---|
| I1 | **Baseline panel GBDT (the yardstick)** | LightGBM, shallow trees (31–63 leaves), strong row and feature subsampling, early stopping on a *purged inner* fold. Features: the G-family library plus signals from families A–H. Target: forward 5-day residual return, rank-gaussianised per date. Yearly walk-forward retrain on an expanding window. Always compared against ridge regression on the same features | **P1** |
| I2 | **Target-design study (meta-project)** | One fixed feature set and model, run across a grid: return definition {raw, market-excess, sector-neutral, PCA/IPCA residual} × transform {rank, z, sign} × horizon {1, 5, 10, 21 d} × sample weights {equal per date, √dollar volume}. Every cell gets the same downstream evaluation. Target choice usually matters more than model choice | **P1** |
| I3 | Multi-horizon ensemble | Separate 1/5/21-day models plus a sign model, blended along the IC-decay curve so the combined signal decays more slowly and trades less (connects to §2.6) | P1 |
| I4 | **Prediction neutralisation** | Each day, regress predictions on exposures (beta, size, momentum, vol, sector, optionally the riskiest features) and subtract a fraction p of the fit, as in Numerai's feature-neutral correlation. Tune p on dev using *combined-book* Sharpe, not single-model IC | **P1** |
| I5 | Neural nets with correlation/ranking losses | 3-layer MLP; minibatches made of whole dates; loss = −Pearson or ListNet per date; GBDT + NN rank average over several seeds. Jane Street 1st place combined XGBoost with a supervised autoencoder + MLP; G-Research used a weighted-Pearson loss | P2 |
| I6 | **IPCA / conditional autoencoder** | Daily-refit IPCA whose instruments are our feature library. Three uses: (a) residuals for A-family reversal; (b) risk factors for I4 neutralisation; (c) the managed-portfolio alpha Γ_α as a direct signal. Gu–Kelly–Xiu autoencoder for nonlinear betas | **P1** |
| I7 | Nonparametric characteristic screen | Adaptive group LASSO on splines (Freyberger–Neuhierl–Weber) as a feature-selection screen *inside* CV folds; monotone constraints in LightGBM where the shape is clearly monotone | P2 |
| I8 | Price/volume "images" and sequence models | CNN on 5/20-day OHLC+volume images (Jiang–Kelly–Xiu) or a cheaper 1-D CNN/TCN on normalised OHLCV+VWAP sequences. The key test is **residual IC after the I1 features**, since images largely relearn reversal and trend | P2 |
| I9 | Random-feature ridge ("virtue of complexity") | 10k–100k random Fourier features on ranked characteristics, daily cross-sectional ridge, small grid over shrinkage. Cheap, and gives ensemble diversity (the market-timing evidence is disputed; Nagel's critique is unverified here) | P3 |
| I10 | **Cost-aware learning** | (i) Pragmatic: EMA smoothing of predictions tuned to net Sharpe, plus an optimizer with spread + √-impact costs (§2.6). (ii) Research: a network that outputs weights trained on net-of-cost utility (Jensen–Kelly–Malamud–Pedersen). Usable predictability lives in large, cheap stocks. Often the single biggest net-Sharpe gain | **P1** |
| I11 | **Meta-labelling the existing books** | Primary model = A–L/pairs entries. Secondary GBDT predicts whether each trade pays off, using residual vol, sector dispersion, earnings proximity, liquidity, market-vol regime and cointegration-fit age; its probability sizes the trade. Purged CV on trades | **P1** |
| I12 | Fundamental + event GBDT (2010+) | D-family and E-family features (available from filing date + 1) interacting with price features. Short history (~12 dev years), so regularise hard | P2 |
| I13 | Transformers / time-series foundation models | Off-the-shelf TSFMs do poorly on daily excess returns (Rahimikia–Ni–Wang). Use only as a matched-budget benchmark after I1–I5, or for 5-minute data where samples are far larger. Includes a cross-sectional attention model (attention across stocks within a date) | P3 |
| I14 | Graph neural nets on the firm graph | Message passing over the §2.8 multi-relational graph (SIC, text, co-mention, supply chain, geography, correlation): a learned generalisation of the hand-built B-family propagation signals | P2 |
| I15 | Regime-aware gating | Regime state (dispersion, average correlation, vol, breadth) as model *inputs* or as mixture-of-experts gates, not as separately trained per-regime models | P3 |

**References**
- I1: Gu, Kelly & Xiu (2020) "Empirical Asset Pricing via Machine Learning," *RFS* — [NBER w25398](https://nber.org/papers/w25398), [PDF](https://www.aqr.com/-/media/AQR/Documents/Journal-Articles/Empirical-Asset-Pricing-in-Machine-Learning.pdf); Avramov, Cheng & Metzker (2023) "Machine Learning vs. Economic Restrictions," *Mgmt Sci* — [SSRN 3450322](https://papers.ssrn.com/abstract=3450322); Leippold, Wang & Zhou (2022) *JFE* (China) — [RePEc](https://ideas.repec.org/a/eee/jfinec/v145y2022i2p64-82.html).
- I2/I4: Numerai feature-neutral correlation — [docs](https://docs.numer.ai/numerai-tournament/scoring/feature-neutral-correlation), [forum: neutralisation](https://forum.numer.ai/t/an-introduction-to-feature-neutralization-exposure/4955), [bias/variance thread](https://forum.numer.ai/t/feature-neutralization-increases-bias-and-reduces-variance/7486); Jane Street competition summary — [link](https://besthub.dev/articles/kaggle-jane-street-market-prediction-competition-summary-and-model-insights-accb0dc2927c).
- I5: G-Research — [link](https://www.gresearch.com/?p=1557); Ubiquant-dataset embedding NN vs GBDTs — [arXiv 2210.00876](https://arxiv.org/pdf/2210.00876).
- I6: Kelly, Pruitt & Su (2019) — [NBER w24540](https://www.nber.org/papers/w24540); Gu, Kelly & Xiu (2021) "Autoencoder Asset Pricing Models," *J. Econometrics* — [SSRN 3335536](https://papers.ssrn.com/abstract=3335536); Chen, Pelger & Zhu (2024) "Deep Learning in Asset Pricing," *Mgmt Sci* — [arXiv 1904.00745](https://arxiv.org/abs/1904.00745v6); Fieberg et al. critique — [CESifo](https://www.cesifo.org/DocDL/cesifo1_wp8377_1.pdf).
- I7: Freyberger, Neuhierl & Weber (2020) "Dissecting Characteristics Nonparametrically," *RFS* — [RePEc](https://econpapers.repec.org/RePEc:nbr:nberwo:23227).
- I8: Jiang, Kelly & Xiu (2023) "(Re-)Imag(in)ing Price Trends," *JF* — [SSRN 3756587](https://papers.ssrn.com/abstract=3756587).
- I9: Kelly, Malamud & Zhou (2024) "The Virtue of Complexity in Return Prediction," *JF* — [NBER w30217](https://nber.org/system/files/working_papers/w30217/w30217.pdf).
- I10: Jensen, Kelly, Malamud & Pedersen, "Machine Learning and the Implementable Efficient Frontier" — [SSRN 4187217](https://papers.ssrn.com/abstract=4187217).
- I11: Joubert (2022) "Meta-Labeling: Theory and Framework," *JFDS* ([overview](https://en.wikipedia.org/wiki/Meta-Labeling)); López de Prado (2018) *Advances in Financial Machine Learning*.
- I13: Rahimikia, Ni & Wang, "Re(Visiting) Time Series Foundation Models in Finance" — [arXiv 2511.18578](https://arxiv.org/abs/2511.18578); Kronos — [arXiv 2508.02739](https://arxiv.org/pdf/2508.02739); Chronos for stat-arb — [arXiv 2412.09394](https://arxiv.org/html/2412.09394v2).
- Unverified (follow-up reading): Poh, Lim, Zohren & Roberts (2021) learning-to-rank for cross-sectional momentum, *JFDS*; Nagel, "Seemingly Virtuous Complexity"; Kelly & Xiu, "Financial Machine Learning" survey; López de Prado, "The 10 Reasons Most Machine Learning Funds Fail."

### J. Intraday (1- and 5-minute bars)

Our Advanced plan already includes minute bars back to 2003-09, plus trades and NBBO quotes for full history (§5). At 5 minutes, most stock-to-stock lead-lag among large caps has already been arbitraged away. The realistic edges are of three kinds:
- **Events:** news jumps and earnings.
- **ETF/futures → stock catch-up**, around the open and macro releases.
- **Auction, overnight and end-of-day flows**, which can be traded with MOO/MOC orders without crossing the spread.

Several intraday ideas are worth more as **execution overlays** for the daily book than as standalone alphas. Costs decide everything: a round trip costs at least 2 × half-spread plus impact (roughly 1–5 bp half-spread in top-1000 names), so a 5-minute signal needs about 5–10+ bp gross per trade. Bar closes contain bid-ask bounce, so fill at the next bar's VWAP or open, never at the signal bar's close.

| ID | Idea | Build | Horizon | Data | Pri |
|---|---|---|---|---|---|
| J0 | **Intraday infrastructure** | Time-of-day volatility and volume profiles (robust 60-day per stock per slot × a daily level); volume surprise V/E[V \| slot, stock]; Lee–Mykland jump statistics. Without this, every intraday signal mostly measures the time of day | — | bars | **P1 (infra)** |
| J1 | **Overnight/intraday split, traded at the auctions** | Use official auction prints (trades condition codes) or 9:30/16:00 bars. Trailing overnight return predicts overnight, trailing intraday predicts intraday, and beta legs are priced with opposite signs overnight vs intraday. Execute with MOO/MOC orders, so no spread is paid. Daily cadence; likely orthogonal to close-to-close signals. The **2026 overnight session redefines "overnight"** | ½ day | bars, trades | **P1** |
| J2 | **News-classified jumps** | Jump = \|r\| / local bipower vol after time-of-day normalisation; tag it "news" if a Benzinga item lands within ±5 min. Ride news jumps (30 min to days), fade no-news jumps (30–120 min). Jiang–Li–Wang find the news-jump drift survives costs | 30 min–5 d | bars + Benzinga news | **P1** |
| J3 | **Earnings intraday reaction** | Benzinga `time` separates before-open from after-close reports; opening gap vs EPS/revenue surprise, then the first 30–60 min; continuation vs reversal conditioned on surprise agreement, volume surprise and guidance | intraday–5 d | bars + Benzinga earnings | P1 |
| J4 | **ETF/futures → stock catch-up** | gap_i = β_i,ETF·r_ETF(t−k, t) − r_i(t−k, t), k = 1–5 min, SPY + sector ETFs (ES/NQ if acquired); Hayashi–Yoshida or refresh-time betas; require trades > 0 or use mids to avoid stale-print artefacts. Huth–Abergel find about 60% directional accuracy but no profit when crossing the spread, so start as an execution overlay | 1–15 min | bars (+futures) | P1 |
| J5 | Intraday same-slot seasonality | Average same half-hour (or 5-minute) slot residual return over the past 5–40 days predicts that slot; persists 40 days and is not explained by volume, imbalance or spread (periodic institutional rebalancing). Worth about one effective spread as **execution timing** | 30 min | bars | P1 |
| J6 | Market intraday momentum (+ gamma/leveraged-ETF conditioning) | First half-hour (from the previous close) and 15:00–15:30 returns predict the last half-hour, more so on volatile, high-volume and macro days. Baltussen et al. tie it to dealer gamma hedging and leveraged-ETF rebalancing (size ≈ Σ AUM·L(L−1)·r_day); Ivanov–Lenkey find the leveraged-ETF part negligible. Reported weaker recently | 30 min | bars (+options gamma) | P2 |
| J7 | Closing auction / MOC imbalance | Historical: auction print vs the 15:59 mid/VWAP and auction volume share → reversal by the next open. Live: NYSE imbalance (NOI) qty/ADV and indicative-price deviation from 15:50. **Massive keeps no NOI history, so recording must start now** | 10 min–overnight | trades + NOI add-on | P1 (start recording) |
| J8 | Opening-gap dynamics | Gap z-scored by overnight vol, split by news/no-news and retail intensity; fade no-news gaps 9:35–10:30, ride news gaps. Avoid the first 5 minutes, when spreads are widest | 30–90 min | bars + news | P2 |
| J9 | Short-horizon residual reversal | 5–30 min return minus β × sector ETF, z-scored by the time-of-day vol profile; fade on low volume with no news. Evaluate at mid/VWAP; this is where most published reversal edge vanishes | 5–60 min | bars (quotes preferred) | P2 |
| J10 | Order-flow imbalance (OFI) | True OFI from NBBO changes (Cont–Kukanov–Stoikov) and multi-level/cross-asset versions; bar proxies: tick-rule signed volume, bulk volume classification V·(2Φ(Δp/σ)−1), CLV. The contemporaneous R² is large, the predictive part small, so use it as a feature and for execution | 1–5 min | quotes / trades | P2 |
| J11 | Intra-industry leader → follower diffusion | Leader basket 15–60 min residual return − follower residual; trigger on a leader's earnings release and trade followers over 30–120 min | 15 min–1 d | bars + Benzinga | P1 |
| J12 | Sparse LASSO on the lagged cross-section | Rolling 30-minute LASSO of each stock's next-minute return on all stocks' 1–3 minute lagged returns (Chinco et al.); predictors are sparse, short-lived and often news-linked. Use as a feature generator | 1–5 min | bars | P3 |
| J13 | **Retail order-flow imbalance (sub-penny TRF prints)** | TRF trades with fractional cents in (0, 0.4) count as retail sells, in (0.6, 1) as retail buys (Boehmer–Jones–Zhang–Zhang); daily and 30-minute imbalance. Predicts returns for days to weeks, so **it is a daily alpha built from tick data**. Known misclassification issues post-2020 | 1 d–weeks | trades | **P1** |
| J14 | VPIN / toxicity regime filter | Volume-bucket \|buy − sell\| via bulk volume classification; use it only to switch off liquidity-providing signals. Andersen–Bondarenko show its predictive power is mostly mechanical | — | bars | P3 |
| J15 | Pooled deep model on stationary bar features | GBDT or a small transformer on 1–5 min residual returns predicting 5/15/30 min, pooled across stocks (Sirignano–Cont: a universal model beats per-stock models), with vol-normalised stationary inputs (J0, J10). Limit-order-book (LOB) edges (DeepLOB, Kolm–Turiel–Westray) last seconds and will not survive aggregation to 5 minutes | 5–30 min | bars (+quotes) | P2 |
| J16 | Intraday features for the daily book | Daily aggregates from minute and tick data: realised variance/skew/jumps (proper ACJV realised skewness), last-30-minute return, auction volume share, VWAP slippage, retail imbalance (J13), intraday OFI. These are probably the **highest-value use of intraday data early on**, because they plug straight into the I-family models | 1–20 d | bars, trades | **P1** |

**References**
- J1: Lou, Polk & Skouras (2019) — [RePEc](https://ideas.repec.org/a/eee/jfinec/v134y2019i1p192-213.html); Hendershott, Livdan & Rösch (2020) "Asset pricing: A tale of night and day," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v138y2020i3p635-662.html); Bogousslavsky (2021) — [RePEc](https://ideas.repec.org/a/eee/jfinec/v141y2021i1p172-194.html); Berkman et al. (2012) — [RePEc](https://ideas.repec.org/a/cup/jfinqa/v47y2012i04p715-741_00.html).
- J2: Jiang, Li & Wang (2021) "Pervasive underreaction: Evidence from high-frequency data," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v141y2021i2p573-599.html); Lee & Mykland (2008) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v21y2008i6p2535-2563.html); Boudoukh, Feldman, Kogan & Richardson (2019) "Information, Trading, and Volatility: Evidence from Firm-Specific News," *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v32y2019i3p992-1033..html).
- J4: Hasbrouck (2003) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v58y2003i6p2375-2400.html); Huth & Abergel — [arXiv 1111.7103](https://arxiv.org/abs/1111.7103); Hoffmann, Rosenbaum & Yoshida (2013) — [arXiv 1303.4871](https://arxiv.org/abs/1303.4871); Curme et al. (lead-lag networks vs sampling frequency) — arXiv 1401.0462.
- J5: Heston, Korajczyk & Sadka (2010) "Intraday Patterns in the Cross-section of Stock Returns," *JF* — [arXiv 1005.3535](https://arxiv.org/abs/1005.3535); Bogousslavsky (2016) *JF* — [RePEc](https://ideas.repec.org/a/bla/jfinan/v71y2016i6p2967-3006.html).
- J6: Gao, Han, Li & Zhou (2018) "Market intraday momentum," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v129y2018i2p394-414.html); Baltussen, Da, Lammers & Martens (2021) "Hedging demand and market intraday momentum," *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html); Ivanov & Lenkey (2018) *JFM* — [RePEc](https://ideas.repec.org/a/eee/finmar/v41y2018icp36-56.html).
- J7: Massive NOI WebSocket — [docs](https://massive.com/docs/websocket/stocks/imbalances.md); Bogousslavsky & Muravyev, "Who Trades at the Close?" (unverified).
- J9: Chordia, Roll & Subrahmanyam (2005) *JFE* — [RePEc](https://ideas.repec.org/a/eee/jfinec/v76y2005i2p271-292.html).
- J10: Cont, Kukanov & Stoikov — [arXiv 1011.6402](https://arxiv.org/abs/1011.6402); Xu, Gould & Howison — [arXiv 1907.06230](https://arxiv.org/abs/1907.06230); Cont, Cucuringu & Zhang (cross-impact OFI) — [arXiv 2112.13213](https://arxiv.org/abs/2112.13213); Easley, López de Prado & O'Hara (2016) BVC — [RePEc](https://ideas.repec.org/a/eee/jfinec/v120y2016i2p269-285.html).
- J12: Chinco, Clark-Joseph & Ye (2019) — [RePEc](https://ideas.repec.org/a/bla/jfinan/v74y2019i1p449-492.html).
- J13: Boehmer, Jones, Zhang & Zhang (2021) "Tracking Retail Investor Activity," *JF* (unverified URL).
- J14: Easley, López de Prado & O'Hara (2012) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v25y2012i5p1457-1493.html); Andersen & Bondarenko (2014) *JFM* — [RePEc](https://ideas.repec.org/a/eee/finmar/v17y2014icp1-46.html).
- J15: DeepLOB — [arXiv 1808.03668](https://arxiv.org/abs/1808.03668); Kolm, Turiel & Westray (2023) *Math. Finance* — [RePEc](https://ideas.repec.org/a/bla/mathfi/v33y2023i4p1044-1081.html); Sirignano & Cont — [arXiv 1803.06917](https://arxiv.org/abs/1803.06917); Briola et al. — [arXiv 2403.09267](https://arxiv.org/abs/2403.09267); Aït-Sahalia et al. — [NBER w30366](https://ideas.repec.org/p/nbr/nberwo/30366.html).
- Intraday seasonality of vol/volume: Andersen & Bollerslev (1997) *JEF* — [RePEc](https://ideas.repec.org/a/eee/empfin/v4y1997i2-3p115-158.html). Costs: Novy-Marx & Velikov (2016) *RFS* — [RePEc](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p104-147..html).

## 4. Research protocol: how we avoid fooling ourselves

We will run thousands of experiments. Bailey–Borwein–López de Prado–Zhu show that about 45 variations can already overfit a short sample, and Harvey–Liu–Zhu argue that a new factor should clear t ≈ 3. The protocol below is a commitment we make before looking at results.

**4.1 Data splits**
- **Holdout 2022–2026 stays sealed.**
  - Access goes through one script that logs who ran it, when, and the frozen config hash. This extends the existing `reports/holdout_log.md`.
  - One holdout evaluation per *research programme* (e.g. "daily GBDT v1", "event sleeve v1"), never per model.
  - Results are reported as they come out; nothing is fixed after looking at the holdout.
- **Dev is split in two:**
  - **2012–2019 (in-sample)** for exploration and hyperparameter search. Earlier years serve only as warm-up history for rolling signals, since the pre-2012 market (crisis, pre-decimalisation aftermath) is less like today's.
  - **2020–2021 as a pseudo-holdout**, opened only for a shortlist of 3–5 finalists (`veyra alpha eval --pseudo-holdout`, logged in `reports/pseudo_holdout_log.md`). It includes the 2020 COVID shock, which makes it a useful stress regime.
- **Fundamental and text models** use the same split where their data allows.
- **News models** have shorter windows (Benzinga 2009+, Massive news 2016+), so these splits are adjusted per data source and documented.

**4.2 Leakage controls**
- Every feature at date t uses only data available at the t close:
  - filings from their acceptance time;
  - news from its first-seen time with a buffer;
  - the universe from the point-in-time top-1000;
  - identifiers from our security IDs, never tickers.
- Cross-sectional normalisation (ranks, z-scores, neutralisation) is done **within a date only**. Scalers are fit on training folds only.
- Run the automatic leakage tests from §2.1 on every new pipeline.
- LLM-specific rules are in §3 F.

**4.3 Cross-validation**
- **Purged and embargoed K-fold, with dates as the groups:**
  - drop training samples whose label window overlaps a test date;
  - embargo at least max(h, 5) days after each test block.
- **Combinatorial purged CV (CPCV)** for model and config selection. It produces a *distribution* of out-of-sample Sharpe over many backtest paths, and has shown lower probability of backtest overfitting than walk-forward in controlled studies.
- **Walk-forward** is the "deployment" estimate:
  - retraining cadence ablated (monthly / quarterly / yearly);
  - expanding vs rolling windows compared.
- A model is promoted only if CPCV and walk-forward agree.

**4.4 Trial accounting**
- **Deflated Sharpe Ratio** corrects the best Sharpe for:
  - the number of trials N;
  - the variance of Sharpe across trials;
  - skew and kurtosis;
  - sample length.
  It must exceed 0.95 before the pseudo-holdout is opened.
- **PBO via CSCV**, computed on the matrix of daily out-of-sample returns across all configs in a family. Reject the family if PBO > 0.25.
- **Significance bar:**
  - A new alpha needs a Newey–West t > 3 on its daily IC, plus the same sign in at least 70% of dev years.
  - t > 2 is acceptable only for re-implementing well-replicated published signals.

**4.5 Promotion gates for opening the holdout**
All of the following must hold:
1. DSR > 0.95;
2. PBO < 0.25;
3. CPCV median net Sharpe > 0 with at least 75% of paths positive;
4. the pseudo-holdout lands inside the CPCV distribution;
5. the orthogonality and marginal-Sharpe tests pass.

Then freeze the config, run the holdout once and log it. If the holdout lands in the bottom 10% of the CPCV distribution, the programme was overfit, and that lesson is recorded.

**4.6 Model hygiene**
- **Feature importance:**
  - Never use impurity importance (MDI) for decisions.
  - Use out-of-sample permutation importance (MDA) and SHAP on test folds.
  - Permute *clusters* of correlated features together, because near-duplicates hide each other's importance.
  - Prefer **economic importance**: the drop in net Sharpe when a cluster is removed.
- **Feature selection** happens inside each fold; selecting on all of dev and then cross-validating is leakage.
- **GBDT on cross-sections:**
  - rank or gauss-rank features per date;
  - equal weight per date, not per row;
  - low learning rate, large `min_data_in_leaf`, subsampling, bagging by date blocks;
  - early stopping only on a purged inner fold.
- **Regimes** enter as *features*, not as separate models.
- **Economic over statistical significance:** a significant daily IC can still be worthless after costs.
  - The promotion criterion is net marginal Sharpe.
  - Anything that only works in the bottom size decile or on the short leg is flagged for capacity and borrow review.

**4.7 External sanity checks**
- For every replicated published signal, correlate our monthly long-short with:
  - Chen–Zimmermann (openassetpricing.com);
  - JKP (jkpfactors.com);
  - HXZ q5 factors (global-q.org).
- A correlation below about 0.6 points to a construction bug. Since our universe and weighting differ, also check whether a lower correlation is explainable before concluding.
- Regress new alphas on q5 (and later on our own risk model) and require a significant intercept.

## 5. Data acquisition plan

No idea in §3 was dropped because of data. This section lists what to acquire, roughly in order of value per unit of effort.

**5.1 Already paid for in Massive Stocks Advanced, not yet ingested**

| Dataset | History | Unlocks | Notes |
|---|---|---|---|
| **Minute aggregates** (S3 flat files `us_stocks_sip/minute_aggs_v1`) | 2003-09-10 → | J-family, J16 daily features, regular-session OHLC/VWAP rebuild, realised moments | Filter to point-in-time top-1000 (later top-3000) plus about 30 ETFs (SPY, QQQ, IWM, 11 SPDR sectors, industry ETFs). Store as Parquet partitioned by month: roughly 25–30 GB for 1000 names over regular sessions (estimate; check with `aws s3 ls --summarize`). The flat file has **no VWAP column**, and its adjustment status is undocumented, so assume raw and adjust with our own split factors. Includes pre-market, post-market and overnight bars |
| **Trades** (S3 `trades_v1`) | 2003-09-10 → | J1 auction prints, J13 retail sub-penny flow, tick-rule signed volume, odd-lot share, true bar VWAP | Too large to store. Stream each day, emit per-security 1-minute features, discard the raw file |
| **NBBO quotes** (S3 `quotes_v1`) | 2003-09-10 → | J10 true OFI, cost-model calibration | About 15 TB compressed for full history (5.6 TB for 2012-2021; 1-4 GB a day, verified 2026-12-12). Sample instead: 1-minute spread/mid/imbalance/OFI features for the top 500 over the last 3–5 years, plus raw ticks for about 50 names for 1 year |
| **News** `/v2/reference/news` | 2016-06-22 → | F1, F2 (benchmark), B8 co-mention graph, A7 | Hourly ingest. Check the coverage of `insights` by year before backtesting on it |
| **Short interest / short volume** | 2017-12-29 / 2024-02-06 → | E18, borrow-cost model | FINRA files for longer history |
| **Filings endpoints**: 10-K sections, risk-factor taxonomy, 8-K disclosures and text, Form 3/4, 13F | probe depth | F7, F8, E6, E7, B12 | Dates only, no times: join to EDGAR acceptance times |
| **ETF and index bars** | 2003 → | A13 ETF residual engine, A17, B15, J4 | ETFs come in grouped daily; SPX/RUT/VIX indices need the Indices add-on ($49–99/mo) |

**5.2 Free external data**
- **SEC EDGAR**:
  - acceptance datetimes for every filing (critical for timing);
  - 8-K items;
  - Form 4 XML (2003+);
  - 10-K/10-Q full text (2001+);
  - business addresses (geography);
  - 13F structured data (2013+);
  - NT 10-K/10-Q notices;
  - 424B/S-4/DEFM14A filings (SEOs, M&A).
- **Loughran–McDonald** dictionaries and parsed 10-X files (SRAF).
- **Hoberg–Phillips** TNIC peers and product-market fluidity data. Mapping to our IDs needs a bridge from Compustat's gvkey to CIK.
- **BEA input-output tables** (B6).
- **USPTO/PatentsView** with the KPSS patent match (B9).
- **Benchmark factor returns:**
  - Chen–Zimmermann open-source portfolios;
  - JKP factors;
  - HXZ q5 daily factors;
  - Ken French library.
- **Calendars:** FOMC, CPI, NFP, option expiries.
- **CBOE VIX history**, also available through the Massive Indices add-on.
- **FRED** macro series (credit spreads, rates) for regime features.
- **Russell reconstitution rules and dates; S&P index-change press releases.**

**5.3 Paid, ranked by expected value**
1. **Benzinga Earnings + Benzinga News** (Massive add-ons, about $99/mo each). Exact announcement timestamps (2010+), surprises, and full-body news since 2009. Unlocks the E1–E5 event engine, F1–F4, F11, J2 and J3. **The best value of anything listed here.**
2. **NYSE Order Imbalances (NOI) WebSocket** ($49/mo). Real-time only, with **no history**. Start recording as soon as we want J7, because every month we delay is a month of history we can never recover.
3. **Benzinga ratings and guidance** (E19, E20, F12).
4. **Options data** (Massive Options Advanced, 5+ years of history, so about 2021+). Implied vol, skew, variance risk premium, implied correlation and dealer-gamma exposure for H11, J6 and G19. Older history needs OptionMetrics (vendor).
5. **Futures minute bars** (ES/NQ, about 2019+) for J4 if ETF-led catch-up turns out not to be enough.
6. **Earnings-call transcripts** (F13).
7. **Analyst data** (I/B/E/S): co-coverage (B7) and consensus revisions.
8. **ETF holdings and flows**: ETF ownership (H10), connected stocks (B12) and leveraged-ETF AUM (J6).
9. **Securities-lending / borrow-fee data** (borrow model, short-side alphas).
10. **Mutual-fund flows** (CRSP MF; E17).

**5.4 Data issues to fix or monitor**
- **Massive overnight session from 2026-12-07.**
  - Daily bars are now stamped 21:00 ET of the previous evening. Our validation already maps this to the session date, and grouped-daily files are keyed by requested date, so nothing is mis-dated.
  - But daily O/H/L/V may now include overnight trades. Before going live, rebuild regular-session OHLC and VWAP from minute bars.
  - This affects 2026-12-07 onward only, all of which is inside the holdout.
- **Daily open definition.** Confirm whether the daily open is the official 9:30 open or a pre-market print, for 2005–2026. Overnight/intraday signals depend on it (C16, A1, A6, G12–G14).
- **Extended-hours trades.** Daily high/low/VWAP include them, which biases range and spread estimators.
- **Licence.** Massive Advanced is labelled "individual use / non-professional". Check the licence before any commercial or fund use.
- **Massive Ratios and Float endpoints** return current values only, not point-in-time. Do not use them in backtests.

**5.5 Acquired (data wave 1, 2026-12-10)**

Every table has a `known` date (the first session a 15:30 decision can use the row) and a `security_id`. Details are in the README.

| Dataset | Module | History | Unlocks | Caveats for research |
|---|---|---|---|---|
| Insider transactions (Forms 3/4/5) | `veyra.sec.insider` | 2006 → | E6, E7: opportunistic and cluster buying, discretionary selling outside 10b5-1 plans, late filings | No data for 2004–2005. Acceptance times only from 2008. Filter out amendments before summing |
| 13F holdings | `veyra.sec.holdings13f` | 2013-Q2 → | B12 common ownership, E17-style flow pressure, breadth, crowding, best ideas | 45-day lag. The CUSIP map uses hindsight (holdings and dates do not). Exclude `suspect` and option rows. Pre-2013 text filings not parsed yet |
| Benzinga earnings | `veyra.benzinga.earnings` | 2012 → (dense) | E1–E5: surprise against consensus, drift conditioned on the reaction, earnings-date effects | Use `known_best`. Use `*_eps_raw` (split basis at release). Values edited later. From 2024 the consensus differs from the release-time headlines |
| Benzinga news | `veyra.benzinga.news` | 2009-04 → (reliable from 2012) | F1–F4, F11, B8, A7: attention, news vs no-news reversal, text | Many articles are headline-only before 2019 |
| Massive news | `veyra.news.massive_news` | 2021-04 → | Sentiment benchmark (`insights`, 2024-07 → only, inside the holdout) | Hourly batches: the effective cutoff is 15:00. The publisher mix shifts |
| FINRA short volume | `veyra.finra.short_volume` | 2009-08 → | E18: changes in the off-exchange short ratio | Off-exchange volume only. Use changes and ranks |
| FINRA short interest | `veyra.finra.short_interest` | 2017-12 → | E18: short interest over shares, days to cover, change between reports | Known 8 business days after settlement |
| ATS weekly volume | `veyra.finra.ats` | 2021-12 → | Dark-pool share | Published 3–5 weeks late |
| Fails-to-deliver | `veyra.sec.ftd` | 2004 → (usable late 2008 →) | Borrow stress, squeezes | Publication dates are estimated before 2020-12 |
| Macro vintages, calendars, Cboe, SPF/SCE/GDPNow | `veyra.macro` | 1994 → (ALFRED depth varies) | H-family regime gating, event-day effects (CPI, NFP, FOMC), macro betas | Use `asof`. `backfill` rows are revised. No ISM, LEI or fed funds futures |
| Minute bars (S3 flat files plus REST VWAP for 2012–2021) | `veyra.intraday` | 2004 → | J-family, J16 daily features, the 15:30–16:00 execution simulation | The closing auction is not in the bars. VWAP is h/l/c-based outside 2012–2021 |

**5.6 Acquired (data wave 2, 2026-12-11)**

Some downloads were still running when this was written; the History column shows what was on disk then. The README gives the resume commands.

| Dataset | Module | History | Unlocks | Caveats for research |
|---|---|---|---|---|
| Firm graph: SIC, TNIC, FIC, news co-mentions, 13F common ownership, customers | `veyra.links` | 2004 → (TNIC 1996–2023) | B-family lead-lag and peer momentum, B12 connected stocks, B6 customer–supplier momentum | Hoberg–Phillips name matching has errors (Loews matched to Lowe's). No BEA input–output yet. Rebuild customers once more 10-K text is in |
| FDA actions, ClinicalTrials.gov, patents | `veyra.alt.{fda,trials,patents}` | FDA approvals and trials 2004 →, patents → 2024 | Biotech event drift, trial readouts, patent intensity and citations | Sponsor-name matching. The trial history endpoint is blocked (403). MRK and SGP share a CIK |
| EDGAR event calendar, IPOs and lock-ups, S&P 500 changes, Russell dates | `veyra.sec.events`, `veyra.sec.index_changes` | 2004 → | Event drift (8-K items), 13D/13G and tender-offer events, lock-up expiry, index-inclusion effects | IPO rows are known on the first trade. Lock-ups are estimated at 180 days where the prospectus gives no term. About 36k events have unresolved roles |
| Filing text: 10-K, 10-Q and 8-K earnings releases | `veyra.sec.text` | 2004 → 2026 complete (10-K, 10-Q, 8-K EX-99) | F7/F8 Lazy Prices, LM tone and uncertainty, risk-factor changes, 10% customers | Similarity signal sits in the low tail. LM dictionary is a single later version (mild look-ahead). Customer names not normalised |
| 13F text filings | `veyra.sec.holdings13f_text` | 2004 → 2013-Q2 | 13F signals back to 2004, covering 2008: breadth, crowding, fire sales | Fetch complete (121,622 filings). Exclude `suspect` rows (3.7%) and `partial` and `excess` parse quality |
| Share classes, segments (SEC notes data sets) | `veyra.sec.fsds` | 2009 → | Geographic and segment exposures, customer concentration, multi-class market cap (now in `fundamentals.market_cap`) | Period ends rounded to month ends. Unlisted classes valued one-for-one. DISCA/DISCK have the wrong CIK |
| 13D/13G 5% stakes | `veyra.sec.stakes` | 2004 → 2026 complete (13D and 13G) | Activist drift, 13G→13D switches, intent flags, activist exits | Exclude `flag_deal`. Covers leave out swaps. `KNOWN_ACTIVISTS` uses hindsight |
| Form N-PORT fund holdings, flows, flow-induced trading | `veyra.sec.nport` | 2019-Q4 → | E17 flow pressure (Lou 2012), fund breadth, crowding | Pseudo-holdout and holdout years only. Known about 56 days after the report date |
| DoD contract awards, USAspending, lobbying, congressional trades | `veyra.alt.{contracts,lobbying,congress}` | DoD 2010–2021, USAspending 2010–2021, lobbying 1999 →, congress about 2014 → | Award surprises, obligation growth, lobbying intensity, congressional cluster buys | Congressional data is for private research only (5 U.S.C. app. 105(c)). DoD read from the Internet Archive. USAspending values are current, not first-published, and DoD actions are known 90 days late |
| Wikipedia page views | `veyra.alt.wikipedia` | 2012 → | Abnormal attention (Da–Engelberg–Gao), attention-conditioned reversal, B2 neglect | Definition break at 2015-05. Bot bursts and level shifts in legacy data: normalise cross-sectionally. Map uses hindsight |
| Tick trades: auctions, order flow, 15:30 snapshot | `veyra.intraday.trades` | 2004 → 2026-12-08 complete (universe from 2005) | J1 at true auction prices, J7 auction effects, J10/J16 order-flow imbalance, J13 retail flow, the exact 15:30–16:00 VWAP execution test | No odd lots before 2013-12-09. NYSE auction codes are missing in 2005 and on 2019-08-12. BJZZ retail flow: mean 5-day rank IC 0.000–0.014 a year in 2007–2019 (`retail_oib_1530` stronger to 2016), near zero from 2017 |

Resolved from §5.4: the daily open is **not** the opening cross. It is the first consolidated
regular-session trade, which is also the first minute bar's open (99.8–100% of sessions). The
tick trades (data wave 2) show that on 13% of 2019 sessions it differs from the listing
exchange's opening auction print, by a median of 13 bp (23% of NYSE names). For market-on-open
logic (J1 and similar), use `open_auction_price` from `veyra.intraday.trades`.

## 6. Roadmap

The waves overlap. Each wave's infrastructure is used by the waves after it.

### Wave 0: research platform (do first)
1. Evaluation harness, trial registry and leakage tests (§2.1, §4).
2. Cost model with OHLC spread estimators and √-impact (§2.3, G10).
3. Hybrid risk model with bias tests (§2.2).
4. Feature store v1 with the G-family library (§2.6) and the alpha DSL (§2.9).
5. cvxpy single-period optimizer with no-trade regions, plus same-close / next-close / next-VWAP backtest fills (§2.5).
6. **Acceptance test for the platform:** put Phase 4's PCA and pairs signals through it, with A1 (VWAP and intraday-only inputs), A14 (half-life gating) and A18 (regime scaling). Does the 0.7 gross Sharpe survive 5 bps once the optimizer and signal smoothing are applied? This turns Phase 4 into the platform's first real test.

### Wave 1: data we already have (price, volume, trade counts, shares, SIC)
- **Reversal upgrades:**
  - A1, A2 (industry/factor-momentum-hedged reversal);
  - A3/C14 (turnover split);
  - A5, A6 (tug-of-war intensity);
  - A12 (partial cointegration);
  - A13 (better residual engines);
  - A18/H3 (regime scaling).
- **Slow price signals:** C2 (residual momentum), C9 (seasonality), C11 (factor momentum), C16 (overnight momentum), C3, C6–C8, H2 (BAC), D8 (net issuance).
- **Microstructure:** G8 (volume-conditioned reversal), G11 (trade-count attention), G6, G16 (the 101 alphas).
- **Events from data on disk:** E8 (dividend month), E15 (Russell boundary; widen the research universe to rank ~1300 on rank dates), E9.
- **Propagation:** B2 (attention gap), B3 (learned lead-lag graph), B14 (shock propagation).
- **ML:**
  - I1 baseline GBDT;
  - I2 target study;
  - I4 neutralisation;
  - I11 meta-labelling of the existing books;
  - I3 horizon blend.
- **Combination:** levels 1→2 (§2.4), plus crowding gauges (H7).

### Wave 2: free data and Massive endpoints we already pay for
- **EDGAR acceptance times and 8-K items** feed the **event calendar** (§2.7), which unlocks:
  - E1 (announcement premium);
  - E2 (timing shifts);
  - E3–E5 (drift and conditioning);
  - D12 (SUE + revenue surprise);
  - B13 (announcement spillovers);
  - A7 (pre-earnings reversal);
  - E6 (8-K taxonomy).
- **Form 4:** E7, opportunistic insider buying.
- **Filing text:**
  - F7/F8 (Lazy Prices, risk-factor changes);
  - B5/F10 (text peers and the first layer of the firm graph);
  - F9 (readability and tone).
- **Geography:** B11 (HQ MSA lead-lag).
- **Fundamentals** (2010+), each checked against the external benchmarks:
  - D1/D2 (value);
  - D3/D4 (profitability);
  - D7 (investment);
  - D19 (Bartram–Grinblatt);
  - D18 (fundamental momentum).
- **Short interest:** E18.
- **Massive news (2016+):**
  - F1 news/no-news reversal;
  - B8 co-mention graph;
  - Massive `insights` sentiment as a benchmark.
- **Models:** I6 (IPCA as risk model and alpha); I12 (fundamental GBDT); combiner level 3 (ridge stacking with regime inputs).

### Wave 3: paid add-ons and the LLM stack
- **Benzinga news and earnings:**
  - F2 (LLM headline sentiment, with post-cutoff validation and masking);
  - F3 (embeddings), F4 (stale news), F11 (linked-firm propagation);
  - exact-timestamp versions of the E family;
  - E19/E20 (ratings, guidance).
- **LLM extraction pipeline:**
  - F17 (structured filing features);
  - B6 firm-level customer links;
  - F8 severity scoring.
- **Start recording NOI imbalances** (J7) and our own first-seen news timestamps. These are proprietary datasets that only grow in value.
- **Models:** I5 (NN ensemble), I8 (sequence/image models), I14 (GNN on the firm graph), I10 (cost-aware learning, research version).
- **Optimizer:** multi-period (MPC).

### Wave 4: intraday
- **Infrastructure:**
  - minute-bar ingest;
  - regular-session OHLC/VWAP rebuild, which also fixes the 2026 overnight-session issue;
  - a streaming trades processor;
  - a sampled-quotes cost calibration.
- **First, intraday-derived daily features (J16)** go into the I-family models, plus J13 (retail sub-penny flow) as a daily alpha.
- **Execution overlays for the daily book:** J5 (same-slot seasonality), J4 (ETF catch-up), J1 (auction timing).
- **Standalone intraday book:** J2/J3 (news and earnings jumps), J1 (overnight/intraday at the auctions), J11 (leader→follower), J6/J7 (end-of-day flows), J15 (pooled model).

### Wave 5: cross-asset expansion
- Options: implied vol, skew, VRP, implied correlation, dealer gamma (H11, J6, G19).
- Futures-led lead-lag.
- I/B/E/S co-coverage (B7).
- ETF holdings (H10, B12, A17).
- Widen the universe to the top 3000 for propagation and short-side signals.

### Moonshots
1. **An LLM research analyst.** Claude reads every filing, call and news item. It emits structured, point-in-time features (guidance tone, capex intent, customer and supplier names, litigation, buyback authorisations) and keeps the firm graph up to date. Every output is versioned by model and checked against leak-free baselines.
2. **A graph neural net over the multi-relational firm graph.** It learns how shocks propagate, daily first and then at 5 minutes. This is the learned generalisation of the whole of family B.
3. **End-to-end cost-aware portfolio learning.** A network maps all alpha signals and regime state directly to trades, trained on net-of-cost utility, and is benchmarked against the explicit optimizer.
4. **A Veyra foundation model.** Pretrain on our own 20-year minute-bar panel, residualised and normalised, and fine-tune for daily and intraday targets. This makes sense only after I1–I5 set the bar.
5. **Proprietary datasets.** Recorded order imbalances, first-seen news timestamps, LLM-extracted links and our own spread and impact measurements from live trading. Competitors cannot backfill these.

### First 15 experiments
| # | Experiment | Why first |
|---|---|---|
| 1 | Phase 4 books through the Wave 0 platform with VWAP-based residuals, half-life gating, regime scaling and the optimizer | Tests the platform and answers whether the existing gross alpha can be harvested at all |
| 2 | A3/C14 turnover-split reversal and short-term momentum | Strongest evidence *in the largest, most liquid stocks*; monthly turnover; structurally orthogonal to A–L |
| 3 | A2 reversal with industry and factor momentum hedged out | Most recent evidence that reversal can be revived; used live by Robeco |
| 4 | C16/G12 overnight vs intraday momentum, plus A6 tug-of-war intensity | Largest t-stats in the surveys; new relative to classic factors; data on disk (after verifying the open definition) |
| 5 | C2 residual momentum + C11 factor momentum | Reuses the PCA stack; splits momentum into idiosyncratic and factor parts; low turnover |
| 6 | C9 return seasonality (lags ≥ 24 m) | One of the most orthogonal price signals; stable after publication |
| 7 | D8 net share issuance | No statements needed; runs from 2005; robust in large caps |
| 8 | E8 dividend month premium | Exact ex-date schedule from data we hold; low vol; no look-ahead |
| 9 | G11 trade-count attention + G8 volume-conditioned reversal | Uses our under-mined transaction-count column |
| 10 | B3 learned lead-lag graph on PCA residuals | Data on disk; demonstrated on liquid US names; cross-industry |
| 11 | G16 the 101 alphas through the DSL | Dozens of low-correlation candidates, plus permanent tooling |
| 12 | I1 + I2 baseline GBDT with the target study | Sets the ML yardstick and the importance map |
| 13 | E15 Russell boundary reconstitution | Our universe sits on the boundary; once or twice a year; uncorrelated with everything else |
| 14 | Event calendar from 8-K 2.02 → E1 + D12/E3 + B13 | One build unlocks four event signals |
| 15 | F7 Lazy Prices + B5 text peers from 10-K text | Very orthogonal, low turnover, free data, and starts the firm graph |

## 7. Cross-family map: shared machinery and overlaps

Several ideas reappear across families under different names. Each pair or group should be tested together and **residualised against each other** before any of them counts as a separate alpha.

| Cluster | Members | Note |
|---|---|---|
| Overnight vs intraday | A1, A6, C16, G12, G13, G14, F14, J1 | One decomposition, many signals. Verify the open definition first |
| Turnover-conditioned short horizon | A3 = C14, G8, C13, A4 | The sign flips by turnover, which is the key to large-cap reversal |
| Industry/factor momentum vs reversal | A2, C3, C4, C11 = H5, B1, B16 | Industry momentum is the *offset* that killed naive reversal |
| Earnings engine | D12, D18, E1–E5, A7, B13, J3, E20, F12 | Shares the event calendar (§2.7) |
| Linked-firm propagation | B1–B16, F10, F11, I14, J11 | Shares the firm graph (§2.8). B12 (connected-stocks reversal) has the *opposite* sign |
| Filing text | F7, F8, F9, F17, B5 | Shares the EDGAR/Massive text pipeline |
| Low risk and lottery | G1, G2 = H1, G3, G4, G18, H2, D11, D14 | Highly inter-correlated; keep one composite and residualise |
| Quality and value | D1–D7, D19, D20 | Value is *negatively* correlated with momentum and profitability, which makes it a key diversifier |
| Issuance and payout | D8, E9, E11 | D8 captures execution; E11 captures announcements |
| Regime and timing overlays | A18 = H3, H4, H7, H9, H11, H12, C10, E21–E23 | Adjust alpha *weights*, not stock positions |
| Price-path ML | I8 (= C19), C15, G15–G17 | Largely re-learns reversal and trend, so judge them on residual IC only |

**Expected correlation structure of the eventual book.** Fast price signals (A, G8, G15) are anti-correlated with slow momentum (C) at overlapping horizons, which is why netting in one optimizer pays. Value and quality (D) hedge momentum crashes. Event (E), text (F) and propagation (B) sleeves should be close to orthogonal to everything else. Regime overlays (H) mainly change *when* the reversal sleeve is large.

## References for §2 and §4
- Fundamental law and transfer coefficient: Clarke, de Silva & Thorley (2002) *FAJ* — [RePEc](https://ideas.repec.org/a/taf/ufajxx/v58y2002i5p48-66.html).
- Alpha combination: Kakushadze & Yu (2017) "How to Combine a Billion Alphas" — [arXiv 1603.05937](https://arxiv.org/abs/1603.05937); López de Prado (2016) Hierarchical Risk Parity — [SSRN 2708678](https://papers.ssrn.com/abstract=2708678).
- Risk model: Ledoit & Wolf (2020) "Analytical nonlinear shrinkage of large-dimensional covariance matrices," *Ann. Stat.* — [Project Euclid](https://projecteuclid.org/journals/annals-of-statistics/volume-48/issue-5/Analytical-nonlinear-shrinkage-of-large-dimensional-covariance-matrices/10.1214/19-AOS1921.full); Avellaneda & Lee (2010) — [RePEc](https://ideas.repec.org/a/taf/quantf/v10y2010i7p761-782.html).
- Costs and execution: Tóth et al. (2011) square-root impact — [arXiv 1105.1694](https://www.arxiv.org/abs/1105.1694v3); Frazzini, Israel & Moskowitz, "Trading Costs" — [SSRN 3229719](https://papers.ssrn.com/abstract=3229719); Almgren & Chriss (2001) — [J. Risk](https://www.doi.org/10.21314/JOR.2001.041).
- Optimizer: Gârleanu & Pedersen (2013) "Dynamic Trading with Predictable Returns and Transaction Costs," *JF* — [NBER w15205](https://www.nber.org/papers/w15205); Boyd et al. (2017) "Multi-Period Trading via Convex Optimization" — [arXiv 1705.00109](https://arxiv.org/abs/1705.00109v1); [cvxportfolio](https://github.com/cvxgrp/cvxportfolio).
- Multiple testing: Harvey, Liu & Zhu (2016) *RFS* — [NBER w20592](https://nber.org/papers/w20592); Jensen, Kelly & Pedersen (2023) — [NBER w28432](https://www.nber.org/papers/w28432); Arnott, Harvey & Markowitz (2019) "A Backtesting Protocol in the Era of Machine Learning," *JFDS* — [SSRN 3275654](https://papers.ssrn.com/abstract=3275654); McLean & Pontiff (2016) — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:71:y:2016:i:1:p:5-32).
- Deflated Sharpe: Bailey & López de Prado (2014) *JPM* — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551). PBO/CSCV: Bailey, Borwein, López de Prado & Zhu (2017) *J. Comp. Finance* — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253), [open PDF](https://escholarship.org/uc/item/4w1110bb); backtest overfitting with few trials — [SSRN 2507040](https://papers.ssrn.com/abstract=2507040).
- CV: López de Prado (2018) *Advances in Financial Machine Learning*, ch. 7–8 (purged/embargoed CV, clustered MDA); CPCV vs walk-forward: Arian, Norouzi Mobarekeh & Seco (2024) *Knowledge-Based Systems* (cited via [secondary](https://www.mql5.com/en/articles/21603)); clustered feature importance — [E. Chan](https://epchan.blogspot.com/2021/01/the-amazing-efficacy-of-cluster-based.html).
- Large-cap realism: Hou, Xue & Zhang (2020) — [RePEc](https://ideas.repec.org/a/oup/rfinst/v33y2020i5p2019-2133..html); Avramov, Cheng & Metzker (2023) — [SSRN 3450322](https://papers.ssrn.com/abstract=3450322).

