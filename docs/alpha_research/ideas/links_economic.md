# Alpha ideas: company links, economic links (LK-E)

*Ideation agent LK-E, prefix `LE`. Written 2026-12-16, before any data was seen, as if at the end of 2023. Inputs: the shared instructions, the company-links data card and brief, and the research code for exact fields and for what the old link alphas did (`src/veyra/research/relations.py`, `src/veyra/links/customers.py`, and `alphas/rx/` `_comp_build.py`, `_supply_build.py`, `_sim_build.py`, `_fund_build.py`, `comp.py`, `supply.py`, `sim.py`, `fund.py`). No returns were analysed, no data file was opened and no results were read other than the old results in the brief.*

**First pass:** 134 theses. **Second pass:** 93 survive (80 alphas and 13 conditioners); 41 were merged or removed, listed with reasons in the last section.

**Paper references.** *Checked* means I found the paper's record or abstract by web search on 2026-12-16 (I did not read full texts). *From memory* means I did not look it up.

## Counts of surviving theses

80 alphas by type and horizon (conditioners are counted separately):

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum | 0 | 1 | 17 | 2 | 20 |
| Lead-lag | 7 | 13 | 0 | 0 | 20 |
| Event-driven | 1 | 4 | 5 | 10 | 20 |
| Risk premium and quality | 0 | 0 | 0 | 8 | 8 |
| Relative value | 2 | 3 | 1 | 1 | 7 |
| Reversal | 1 | 1 | 0 | 2 | 4 |
| Seasonality | 0 | 0 | 1 | 0 | 1 |
| **Total** | **11** | **22** | **24** | **23** | **80** |

| | Count |
|---|---|
| Conditioners (LE81-LE93) | 13 |
| Priority A / B / C among the 80 alphas | 17 / 45 / 18 |
| By link family: vertical (LE1-LE32) / competitors (LE33-LE44) / text and industry (LE45-LE70) / fundamental twins (LE71-LE76) / across graphs (LE77-LE80) | 32 / 12 / 26 / 6 / 4 |

## Shared definitions

Every block below uses these, so that an implementer needs nothing else.

**Timing.**
- `d` is the last completed session when the score is computed. For a score computed at 15:30 on day *t* and traded into the close of *t*, `d = t−1`. All return windows end at `d` unless a block says otherwise.
- A graph is used on day *t* through the latest snapshot or filing whose `known` is on or before *t*. `period` is never used for timing.
- **One-day lead-lag depends on this timing more than anything else.** The old one-day results (`rx_*_leadlag_1d`, `rx_supply_*_1d`) used the same close for signal and trade. On bars to `d` they skip a day. Fast blocks therefore give a plain version (bars to `d`) and a `[1530]` version, which adds the peers' return from the close of `d` to the 15:30 snapshot on *t* as the most recent leg. The card says the 15:30 price is tested separately; if it is not available, run the plain version only.
- A regression that produces a forecast is always fitted with the lag structure it is used with ("matched lags"): the score at 15:30 on *t* predicts the return from close *t* to close *t*+1, so in the plain version the newest regressor is two sessions behind the predicted return.
- **Graph-change events** (a newly named rival, a dropped customer) are dated at the `known` of the filing or month-end snapshot that changed the graph, read from the mention tables directly, not from the weekly snapshots.

**Returns and sizes.**
- `x = ln(1 + ret)`; NaN where the bar is missing or `ret_suspect`. Never forward-filled.
- `mkt`: equal-weighted mean of `x` over `U`. `β_i`: 252-session OLS slope of `x_i` on `mkt` (at least 126 observations), shrunk as 0.7·β + 0.3.
- `e = x − β·mkt`: the market-residual return. All peer signals use `e` unless stated.
- `σ_i`: 63-session standard deviation of `e_i` (at least 40 observations), measured to the session before the one it scales.
- `C_w(z)`: the sum of `z` over the last `w` sessions, `d−w+1 … d`. `C_{a:b}(z)`: the sum over sessions `d−b+1 … d−a`, i.e. the last `b` sessions without the latest `a`. So `C_{21:252}(e)` is the "12-1" residual return.
- `adv`: median dollar volume over the 63 sessions before the session in question. `av = dv / adv`: abnormal volume.
- `mcap`: point-in-time market cap (used only to size and to compare firms).
- `p`: a price index built from `ret_price` (split-adjusted). `nh = p_d / max(p over 252 sessions)`: nearness to the 52-week high.

**Sets.**
- `U`: `primary & member` on `d` (one line per company). Cross-sectional operations run over `U`.
- Tier `L`: universe dollar-volume rank 1-1,000 at the last formation date. Tier `S`: rank 1,001-2,000. Every block should be reported by tier.

**Graphs** (the card section is in brackets; all are point in time through `known`).
- `SIC` [1]: stored `sic`. `SIC3` / `SIC4`: edges with `level` ≥ 3 / = 4. Only `pit` = true edges unless stated.
- `TNIC` [1]: stored `tnic3` without `shared_text` edges, top 20 by weight. Usable from 1 July of the following year.
- `C10` [1]: stored `customer`, read per supplier: each supplier's latest 10-K's edges, live for 456 days from that 10-K's `known` (`relations.from_edges(per_source=True)`). Supplier → customer.
- `SC` [2b]: supplier → customers from filing text, monthly snapshots, weight = number of distinct filings in 15 months. `CS` is its transpose. `PART`, `PART39`, `TP`, `SIB`, `COCUST` as on the card. `KCOMP`: the competitor by-product of the same scan.
- **`VC`, the combined customer graph** (supplier → customer), with a dependence weight `dep_ij`:
  - pair in `C10`: `percent / 100` (0.10 where the percent is imputed);
  - pair only in `SC`: `0.04 + 0.02 · min(n_filings − 1, 3)`, so 0.04 to 0.10;
  - `D_i = min(Σ_j dep_ij, 1)`: the supplier's total disclosed dependence.

  `VC^T` (customer → suppliers) keeps the same `dep` (how much the supplier depends on the customer).
- `COMP` [2a]: *i* → the firms *i*'s latest 10-K names in a competition context (`ctx` ≤ 2), weight = competition sentences. `COMP^T`: *i* → the firms that name *i*. `COMP_SYM`: either direction. `COMP_MUT`: both. `ANY`: named anywhere in Items 1 and 1A.
- `TXT_bus`, `TXT_busbin`, `TXT_risk`, `TXT_rd` [2c]: our monthly 10-K text graphs. 60 peers are stored per company; a block says how many it uses (default 10), weight = cosine similarity. These start in December 2009.
- `FUND_all`, `FUND_ops`, `FUND_debt`, `FUND_np` (all features except size and book-to-market) and `MACRO` [2g]: nearest-neighbour graphs rebuilt every 21 sessions, default `k` = 25. Scope `all`, `in` (same SIC2) or `out` (other SIC2).
- **Filters, not signals:** `ρ_ij`, the 252-session correlation of `e_i` and `e_j` (at least 200 common observations), rebuilt every 21 sessions [2f]; and `NEWS`, the stored `news_bz` graph [1], used only to ask whether a pair is publicly co-mentioned.
- **Mention tables** behind the text graphs are used directly where a block needs more than the snapshots:
  - `rx_comp/mentions.parquet`: one row per (10-K `accn`, filer `src_id`, named `dst_id`) with `known`, `period`, `ctx` (0-2 competition context, 3 other), `n_comp`, `n_all`, `n_lines`, `sections`;
  - `rx_supply/resolved.parquet`: one row per mention with `accn`, `form_type` (10-K or 10-Q), `section` (`1`, `1A`, `7`, `I-2`, `II-1A`), `known`, `rel` (cust / supp / part / comp), `single` (the sentence has one keyword class), `pct` (the sentence contains a percentage) and `snippet` (120 characters either side of the name).

**Graph operators.**
- `PM_G(z)_i`: the weighted mean of `z_j` over *i*'s peers *j* in graph `G` that are in `U` and have a finite `z` (`relations.peer_mean`); weights re-normalised over those peers. NaN with no such peer. A block may ask for a minimum number of peers.
- `SUM_G(z)_i = Σ_j w_ij · z_j`: the weighted sum, used where the size of the exposure matters (dependence).
- Suffixes: `[x]` keeps only edges across 2-digit SICs; `[in]` only edges inside one; `[out2]`, `[out3]` on a text graph keep peers outside the source's 2- or 3-digit SIC.
- `[hub]`, hub damping: each edge weight is divided by the square root of the peer's in-degree in that snapshot, and peers in the top 0.5% of in-degree are dropped. **Default on** for `COMP`, `COMP_SYM`, `ANY`, `TP` and `PART`, where mega-caps are named by everyone. Default off for `VC` (a hub customer is still the customer) and the top-*k* text and fundamental graphs.
- Two lines of one company are never peers (the graphs already ensure this).
- A peer flagged `PIN` (below) is left out of every peer mean.

**Events read from prices.**
- `JUMP_j[s]` = 1 when `|e_j[s]| ≥ 3.5·σ_j` and `av_j[s] ≥ 2`. `J_j[s] = e_j[s]·JUMP_j[s]`: the signed jump return, zero on other days. Many jumps are earnings days; without the earnings calendar (another card) we cannot tell, and don't try.
- `DIST_j[d]` = 1 (a distress proxy) when the 126-session sum of `x_j` is at most ln(0.5), or the 252-session sum is at most ln(0.33). `DISTnew_j[d]` = 1 when `DIST` first switched on within the last 63 sessions.
- `PIN_j` (looks like a pending deal): within the last 250 sessions the stock had a day with `x ≥ 0.10` and `av ≥ 3`; its volatility over sessions 3-12 after that day was below 0.35 times its 126-session volatility before it. The flag stays until 10-session volatility exceeds 0.7 times the pre-jump level. A link to a pending target carries deal news, not business news. A proper deal list is cross-source.
- Event sums use a linear kernel: `κ_H(τ) = 1 − τ/H` for an event `τ` sessions ago, `τ = 0 … H−1`.

**Controls.** `⊥(…)` is the residual of a daily cross-sectional OLS of the raw signal on the listed controls, over the `U` names where everything is finite (`relations.cs_resid`).
- `OWN_w = C_w(e_i)`: the stock's own return over the same window.
- `IND_w`: the leave-one-out equal-weighted mean of `C_w(e)` over the stock's SIC2 in `U` (at least 5 others).
- `MOM = C_{21:252}(e_i)`: own momentum.
- **`[ctl]`** = `⊥(OWN_w, IND_w)`, plus `MOM` for windows of 21 sessions or more. The brief's two pitfalls are that a peer spread is mostly own reversal and that peer momentum is mostly industry momentum. So **every lead-lag and momentum block is run raw and `[ctl]`, and the predictions below are about the `[ctl]` version.**

**Missing values.** Sparse graphs leave most stocks without a value. The default is NaN, which means no position. Two alternatives are named by tag: `[0]` sets missing to zero after z-scoring the covered names; `[fb:X]` fills missing names with the z-scored thesis X.

**Previous 10-K.** For graph changes, "the previous 10-K" of a filer is its latest earlier 10-K whose `known` is 270 to 460 days before the current one's. If there is none, there is no event.

**Output.** High score = expected to outperform. Unless stated, the final score is z-scored across the `U` names that have a value and winsorised at ± 3. The evaluation applies the neutralisation.

**Other standard tags.** `[exJ]`: NaN for 5 sessions after the stock's own `JUMP` day (the old library's best reversal results were the ones that masked material events). `[S/L]`: the prediction differs by tier.

**Fixed vocabulary** for the "Type · horizon" line. Types: *momentum*, *lead-lag*, *reversal*, *relative value*, *event-driven*, *risk premium*, *seasonality*, *conditioner*. Horizons: *days* (1-5 sessions), *weeks* (1-4 weeks), *1-3 months*, *3-12 months*.

---

## A. Vertical links: customers, suppliers and partners

The old library tested vertical links at one day (`rx_supply_*_1d`, 0.91-1.42, much of it own reversal in the spread versions), at 10 days (0.51-0.53) and partners at 63 days (0.75-0.76), each as a single variant. Nothing used how much a supplier depends on a customer, the direction of the news, which filing section named the link, or changes in the graph. The stored 10%-customer graph was thought too thin to trade; read per supplier and joined with the text graph it is not.

#### LE1 · `cust_mom_dependence` — customer momentum scaled by dependence
- **Thesis:** Suppliers lag their customers' returns because few investors track the link. The lag should scale with how much revenue hangs on the customer. Joining the 10% disclosures (which give the share) with customers named in filing text raises coverage from about 80 suppliers to several hundred.
- **Origin:** Cohen & Frazzini (2008), checked. The dependence weights and the union graph are new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `C10` (`percent`; known at the 10-K's acceptance), `SC` (known at each month end), `e` to `d`.
- **Construction:**
  1. Peers: the supplier's customers in `VC`, weights `dep_ij`.
  2. `raw_i = SUM_VC(C_21(e)) = Σ_j dep_ij · C_21(e_j)`: the dependence-weighted sum, so a supplier with 40% of revenue in one customer gets four times the signal of one with 10%.
  3. Score = `raw_i [ctl]`. NaN without a customer; `[fb:LE13]` as a variant.
- **Variants:** (a) as above; (b) `PM_VC` instead of the sum (ignores the level of dependence); (c) windows 5, 63, 126; (d) `C10` only against `SC` only; (e) `[x]`; (f) only `SC` pairs whose sentences are `pct`-flagged. Expect (a) at 21 sessions strongest and (b) weaker.
- **Predictions:** positive, fading within two months. Stronger in tier `S`, for `[x]` links, for high `D_i` and where the customer is at least 10 times the supplier's size. Doubt it if the `[ctl]` version is zero while the raw one is positive (industry momentum), or if (b) matches (a) (dependence doesn't matter).
- **Closest known factor / old idea:** industry momentum; `rx_supply_cust_1d` (0.94), `rx_supply_supp_ewm10` (0.53). The one-month horizon of the original paper was never run on customers here, and the weights are new.
- **Priority:** A. The canonical economic-link effect, untested here at its own horizon.

#### LE2 · `cust_catchup_lags` — the customer move still to be absorbed
- **Thesis:** A supplier's response to a customer's move is spread over several days. A pass-through profile fitted with matched lags says how much of the last three weeks of customer returns is still due.
- **Origin:** new (a distributed-lag reading of Cohen & Frazzini links).
- **Type · horizon:** lead-lag · days
- **Inputs:** `VC`, `e` to `d`.
- **Construction:**
  1. `c_i[s] = PM_VC(e)[s]`: the daily return of the supplier's customer basket, `dep` weights.
  2. Regressors at `d`: `L1 = c_i[d]`; `L2` = mean of `c_i` over `d−4 … d−1`; `L3` = mean over `d−9 … d−5`; `L4` = mean over `d−20 … d−10`.
  3. Every 63 sessions, pooled OLS over all covered suppliers and the trailing 756 sessions of `e_i[t+1]` on `L1 … L4` with the same offsets (the newest regressor is two sessions behind the predicted return). Fit separately in tiers `L` and `S` and use `0.5·b_tier + 0.5·b_pooled`.
  4. Score = `Σ_k b_k·L_k`.
- **Variants:** (a) as above; (b) fixed weights 1, ½, ¼, ⅛, no fitting; (c) `[1530]`: add `L0`, the basket's return from the close of `d` to 15:30; (d) weight each customer-day by `min(av_j, 3)` (heavy-volume moves carry the news); (e) scale `c_i` by `D_i`. Expect (c), then (a).
- **Predictions:** all `b_k ≥ 0`, declining with lag; larger and slower in tier `S`. Doubt it if only `L0` matters (same-day co-movement, no tradable lag) or if the signs alternate.
- **Closest known factor / old idea:** `rx_supply_cust_1d` (0.94), `rx_supply_prop1d_combo` (1.39). Adds the lag profile, honest timing and volume weighting.
- **Priority:** A.

#### LE3 · `cust_news_vs_comomentum` — the customer's news, not its momentum
- **Thesis:** A linked firm's past return predicts for two reasons: its news spreads slowly, and the two firms share momentum (Burt & Hrdlicka). Splitting the customer's last-month return into the part its own momentum predicted and the rest isolates slow diffusion: the news part should work for a month and survive the supplier's own momentum; the momentum part should not survive it.
- **Origin:** adapted from Burt & Hrdlicka (2021), checked.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `VC`, `e` to `d`.
- **Construction:**
  1. Each day, a cross-sectional regression over `U` of `C_21(e_j)` on `C_{21:252}(e_j)` (the 12-1 return ending 21 sessions ago) and SIC2 dummies. The residual is the customer's news `n_j`; the fitted value is its predictable part `f_j`.
  2. `NEWS_i = SUM_VC(n)`, `COMOM_i = PM_VC(C_{21:252}(e))`.
  3. Scores: (a) `⊥(OWN_21, IND_21)` of `NEWS_i`; (b) `⊥(MOM)` of `COMOM_i`.
- **Variants:** news windows 5, 21, 63; a stricter news `n_j` minus the mean `n` of *j*'s own top-10 `TXT_bus` peers (customer-specific news).
- **Predictions:** (a) positive, gone within two months; (b) positive raw, near zero after the control. Doubt the slow-diffusion story if (a) is zero and (b) carries the effect.
- **Closest known factor / old idea:** momentum, customer momentum. This is the decomposition that tells them apart.
- **Priority:** A.

#### LE4 · `passthrough_gap` — shortfall or overshoot against the customers' move
- **Thesis:** Given what its customers did this week, a supplier has an expected response: its usual pass-through times the customers' move. A shortfall is under-reaction still to come; an excess is a sympathy overshoot that reverts. One signed gap captures both.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `VC`, `e` to `d`.
- **Construction:**
  1. `c_i[s]` as in LE2.
  2. `βp_i`: slope of the 5-session own residual return on the 5-session customer-basket return over 252 sessions (overlapping windows, at least 126), estimated to `d−5`. Shrink half-way to the pooled slope across suppliers; floor 0, cap 1.5.
  3. `gap_i = βp_i·C_5(c_i) − C_5(e_i)`.
  4. Score = `gap_i / (σ_i·√5)`, only when `|C_5(c_i)|` exceeds its own 252-session standard deviation (the customers actually moved); otherwise NaN.
- **Variants:** windows 3, 5, 10; no move filter; `[exJ]` on the supplier; `[0]`.
- **Predictions:** positive. Report it also as `⊥(OWN_5)`, because it must beat plain 5-day reversal. Stronger when the supplier's own volume was normal, and in tier `S`. Doubt it if nothing remains after the control.
- **Closest known factor / old idea:** short-term reversal; `rx_supply_cust_sprev1` (1.42, a raw one-day spread). Adds the pass-through beta, the condition that customers moved, and a 5-day window.
- **Priority:** A.

#### LE5 · `cust_jump_spill` — drift in suppliers after a customer's jump
- **Thesis:** A customer's large move on heavy volume (results, guidance, a contract: we only see the price) is news about its suppliers' demand. Suppliers react partly on the day and the rest over the next two weeks.
- **Origin:** new construction; information transfers along the supply chain are documented by Pandit, Wasley & Zach (2011), from memory.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `VC`; `J` from prices to `d`.
- **Construction:**
  1. `S_i[d] = Σ_{τ<H} κ_H(τ) · Σ_j dep_ij · J_j[d−τ]`, `H` = 10.
  2. Score = `⊥(OWN_10)` of `S_i`. Suppliers with customers but no jump in the window get 0; others NaN.
- **Variants:** `H` = 5, 21; negative jumps only, positive only; drop events on days the supplier itself had a `JUMP` (its own news); threshold 3 or 4 σ; `[x]`.
- **Predictions:** positive; larger after negative jumps, in tier `S`, for `[x]` and for high `dep`. Doubt it if the effect is confined to `τ = 0` in a `[1530]` run.
- **Closest known factor / old idea:** post-earnings drift carried along a link. Old shock spillovers were on other graphs: `rx_event_shock_tnic3_gap1` (0.28), `rx_event_shock_newsbz_1` (0.54), `rx_event_shock_own13f_5` (0.74).
- **Priority:** A.

#### LE6 · `cust_bad_news_slow` — customers' bad news travels slower
- **Thesis:** Bad news spreads slowly, and Hou finds lead-lag is driven by negative news. A supplier's managers have no reason to flag a customer's trouble. The links where downside matters most are the customers named in the supplier's own risk factors ("the loss of X would harm us").
- **Origin:** adapted from Hou (2007), checked; the section-based link is new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `VC`; `section` of the mention rows; `e` to `d`.
- **Construction:**
  1. `neg_i = Σ_j dep_ij · min(C_10(e_j), 0)`; `pos_i = Σ_j dep_ij · max(C_10(e_j), 0)`.
  2. Scores: (a) `neg_i [ctl]`; (b) `pos_i [ctl]`; (c) as (a) using only customers named in section `1A` or `II-1A` in a filing known in the last 15 months.
- **Variants:** windows 5, 21; `J`-based version (negative jumps only).
- **Predictions:** the information coefficient of (a) above that of (b); (c) above (a) per covered name. Doubt it if the two signs are symmetric.
- **Closest known factor / old idea:** LE1. Adds the sign asymmetry and the risk-factor links.
- **Priority:** B.

#### LE7 · `cust_frog_in_pan` — customers' slow, steady news is the part suppliers miss
- **Thesis:** Information that arrives in many small steps draws less attention than the same total arriving in a jump. Suppliers should under-react most to customers whose returns built up gradually.
- **Origin:** adapted from Da, Gurun & Warachka (2014), checked.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `VC`, `e` to `d`.
- **Construction:**
  1. For each customer: `PRET_j = C_{5:131}(e_j)`; `ID_j = sign(PRET_j) × (share of the 126 sessions with e_j < 0 − share with e_j > 0)`. Low `ID` means continuous information.
  2. `q_j` = 1 if `ID_j` is below the median over `U`, else 0.
  3. Score (a) = `Σ_j dep_ij·q_j·PRET_j / Σ_j dep_ij`, `⊥(C_{5:131}(e_i), IND)`. Contrast (b): the same with `1 − q_j`.
- **Variants:** windows of 63 and 252 sessions; a rank weight instead of the median split.
- **Predictions:** (a) positive and above (b). Doubt it if they are equal.
- **Closest known factor / old idea:** customer momentum; own-stock information discreteness. New on links.
- **Priority:** B.

#### LE8 · `supplier_breadth_nowcast` — many small suppliers nowcast their customer
- **Thesis:** Each small supplier sees a slice of a big customer's orders. Their combined idiosyncratic move is a diffuse demand signal that no one covering the customer watches. Predictability runs upstream to downstream too.
- **Origin:** adapted from Menzly & Ozbas (2010), checked (industry level, both directions); the breadth construction is new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `VC^T`, `e` to `d`.
- **Construction:**
  1. For customer *i* with at least 3 suppliers: each supplier's idiosyncratic return `u_j = C_21(e_j) − IND_21(j)`.
  2. Weights `dep_ji`: suppliers that depend more on *i* say more about *i*.
  3. `breadth_i = Σ_j dep_ji·sign(u_j) / Σ_j dep_ji`; `level_i = Σ_j dep_ji·u_j/(σ_j·√21) / Σ_j dep_ji`.
  4. Score = `(z(breadth_i) + z(level_i)) [ctl]`.
- **Variants:** windows 5, 63; at least 5 suppliers; suppliers in other SIC2 only; equal weights.
- **Predictions:** positive and modest; grows with the number of suppliers; gone within two months. Doubt it if only the raw version works.
- **Closest known factor / old idea:** `rx_supply_supp_ewm10` (0.53). Adds breadth, the idiosyncratic part and the dependence weights.
- **Priority:** B.

#### LE9 · `sole_source_shock` — trouble at a sole-source supplier
- **Thesis:** Shocks to suppliers of specific inputs spread to their customers. A sole-source supplier's crash is a production risk for the customer, which the customer's price takes days to reflect.
- **Origin:** adapted from Barrot & Sauvagnat (2016), from memory.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `rx_supply/resolved.parquet` (`rel`, `snippet`, `known`); `J`, `DISTnew`.
- **Construction:**
  1. Specific-input links: rows with `rel = supp` whose `snippet` matches `(?i)sole[\s-]+source|single[\s-]+source|sole supplier|only supplier|limited number of suppliers`. Filer = customer *i*, named firm = supplier *j*. A link lives 456 days from the latest such filing's `known`.
  2. `S_i[d] = Σ_{τ<10} κ_10(τ) · Σ_j min(J_j[d−τ], 0)`.
  3. Score = `S_i` (zero or negative). Customers with such links and no event get 0; others NaN.
- **Variants:** all jumps, signed; `H` = 5, 21; `DISTnew_j` instead of jumps, held 63 sessions; all `rel = supp` links as the contrast.
- **Predictions:** negative drift in the customer after the supplier's negative jump; specific links above generic ones; small in very large customers. Doubt it if generic and specific links behave the same.
- **Closest known factor / old idea:** none in the old library. Coverage is perhaps 100-200 customers; the 240-character snippet may cut the keyword off.
- **Priority:** B.

#### LE10 · `cosupplier_triangulation` — the supplier that hasn't moved
- **Thesis:** When a customer and most of its other suppliers have moved the same way and one supplier has not, that one is unpriced. The agreement between the customer and the co-suppliers says the move is demand news, not noise.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `VC`, `SIB`, `e` to `d`.
- **Construction:**
  1. `c_i = PM_VC(C_10(e))`, `s_i = PM_SIB(C_10(e))`, `o_i = C_10(e_i)`; each divided by its cross-sectional standard deviation that day.
  2. `a_i` = 1 when `c_i` and `s_i` have the same sign and both exceed their cross-sectional median in absolute value; else 0.
  3. Score = `a_i × (0.5·(c_i + s_i) − o_i)`. No agreement gives 0.
- **Variants:** windows 5, 21; without the gate; NaN instead of 0 when the gate is off.
- **Predictions:** positive; a higher information coefficient per active name with the gate than without; must beat `−o_i`. Doubt it if the gate adds nothing.
- **Closest known factor / old idea:** `rx_supply_sib_sprev1` (1.40, one day), `rx_supply_sib_1d` (0.93).
- **Priority:** B.

#### LE11 · `cocustomer_propagation` — customers of one supplier share an input shock
- **Thesis:** Firms buying from the same supplier share shortages and input-price moves. A move in the co-customers hints at the shock before the firm's own price shows it.
- **Origin:** new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `COCUST`, `e` to `d`.
- **Construction:** Score = `PM_COCUST[x](C_10(e)) [ctl]`: co-customers in another SIC2 only, since same-industry co-customers are just the industry. Stored weights (sum of 1/(degree − 1)).
- **Variants:** windows 5, 21; all co-customers; negative moves only.
- **Predictions:** positive and weak. Doubt it if zero after the controls.
- **Closest known factor / old idea:** `rx_supply_cocust_sprev1` (1.40) was a one-day own-minus-peer spread; this is the peer leg at 1-4 weeks.
- **Priority:** C.

#### LE12 · `two_hop_end_demand` — the customers' customers
- **Thesis:** End-demand shocks travel up a supply chain with a delay. The firms two steps downstream move first.
- **Origin:** new. The old `dx_two_hop_peers` (−0.13) used undirected peers of peers.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `SC`, `e` to `d`.
- **Construction:**
  1. Row-normalise `SC` to `Ŵ`, skipping middle nodes with more than 40 links. `W2 = Ŵ·Ŵ`; drop the firm itself and its direct customers; keep the 10 heaviest two-hop customers.
  2. Score = `PM_W2(C_63(e))`, `⊥(OWN_63, IND_63, MOM, PM_SC(C_63(e)))`, so only what the second hop adds is tested.
- **Variants:** windows 21, 126; without the direct-customer control.
- **Predictions:** positive at 63 sessions or more, after the direct control. Doubt it if negative, like the old two-hop idea.
- **Closest known factor / old idea:** `dx_two_hop_peers`. Directed, vertical only, incremental to one hop.
- **Priority:** C.

#### LE13 · `sc_industry_flow_mom` — customer and supplier industries, from filing text
- **Thesis:** Returns of customer and supplier industries predict an industry's returns. We have no input-output tables, but the text supply-chain graph summed to industry pairs gives a point-in-time flow matrix, and it covers every stock, including the three quarters with no firm-level link.
- **Origin:** adapted from Menzly & Ozbas (2010), checked; the matrix from filings is new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `SC` snapshots; SIC codes; `e` to `d`.
- **Construction:**
  1. At each month end *M*: `F[a,b]` = number of distinct `SC` pairs (supplier in industry *a*, customer in *b*, *a* ≠ *b*) over the snapshots of the trailing 36 months. Industries are 3-digit SIC where the row has at least 10 pairs, else 2-digit.
  2. `Wc[a,·] = F[a,·] / Σ_b F[a,b]` (the customer industries of *a*); `Ws[b,·] = F[·,b] / Σ_a F[a,b]` (the supplier industries of *b*).
  3. `R_b` = equal-weighted mean of `C_21(e)` over `U` names in *b* (at least 5).
  4. `CUSTIND_i = Σ_b Wc[ind(i), b]·R_b`; `SUPPIND_i = Σ_a Ws[ind(i), a]·R_a`.
  5. Score = `z(CUSTIND) + z(SUPPIND)`, `⊥(IND_21)`.
- **Variants:** each leg alone; window 63; 2-digit rows only.
- **Predictions:** positive at one month; the customer leg stronger. **With 2-digit rows the score is constant within an industry and the SIC2 neutralisation removes it**, so the 3-digit rows carry the test; it should also be looked at with sector-level neutralisation. Doubt it if zero in both readings.
- **Closest known factor / old idea:** industry momentum (own industry). This uses related industries.
- **Priority:** B.

#### LE14 · `twin_inferred_customers` — customers borrowed from text twins
- **Thesis:** A firm that names no customers most likely sells to the same customers as the firms whose business descriptions match its own. Customer momentum on these inferred links reaches firms whose links are invisible even in their own filings, where attention should be lowest.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_bus`, `VC`, `e` to `d`.
- **Construction:**
  1. Twins `T(i)`: the top-10 `TXT_bus` peers of *i* that have at least one customer in `VC`.
  2. Inferred weight `ŵ_ij = Σ_{k∈T(i)} sim_ik·dep_kj / Σ_{k∈T(i)} sim_ik`, for customers *j* named by at least 2 twins, *j* not *i* and not a twin. Keep the 10 heaviest.
  3. Score = `Σ_j ŵ_ij·C_21(e_j) / Σ_j ŵ_ij`, `⊥(OWN_21, IND_21, MOM, PM_TXT_bus(C_21(e)))`.
  4. Main version: only firms with no direct `VC` customer.
- **Variants:** window 63; all firms; twins from the top 5 or 20; customers named by one twin.
- **Predictions:** positive; smaller per name than LE1 but on far more names. Doubt it if it vanishes once text-peer momentum is controlled.
- **Closest known factor / old idea:** text-peer momentum (`rx_sim_txt_mom_combo`, 1.26). The control separates them.
- **Priority:** B.

#### LE15 · `mdna_live_links` — partners named in MD&A against boilerplate links
- **Thesis:** A customer or supplier named in MD&A is one that moved this period's results. A name that appears only in the business description may be boilerplate carried from year to year. MD&A links also refresh every quarter through 10-Qs. Live links should carry news more strongly.
- **Origin:** new; uses the `section` and `form_type` of the mention rows.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `rx_supply/resolved.parquet`; `e` to `d`.
- **Construction:**
  1. `LIVE`: supplier → customer pairs with a mention in section `7` or `I-2` in a filing known in the last 190 days. `BOILER`: pairs in the 15-month `SC` snapshot named only in sections `1` or `1A`.
  2. Scores: (a) `PM_LIVE(C_10(e)) [ctl]`; (b) `PM_BOILER(C_10(e)) [ctl]`.
- **Variants:** windows 5, 21; the transposes (the customer's side); `LIVE` from 10-Qs only.
- **Predictions:** (a) above (b) per covered name. Doubt it if (b) is at least as strong.
- **Closest known factor / old idea:** `rx_supply_cust_1d`. Splits the same graph by where the link was written.
- **Priority:** B.

#### LE16 · `unreciprocated_link_mom` — links only one side discloses
- **Thesis:** When a small supplier names a big customer and the customer never names the supplier, the link can't be seen from the customer's side. Investors following the customer don't think of the supplier. Momentum should sit in these one-way links.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `VC`; `rx_supply/resolved.parquet` and `rx_comp/mentions.parquet` for the reverse check; `e` to `d`.
- **Construction:**
  1. `ONEWAY`: `VC` pairs (*i* → *j*) where no filing of *j* known in the last 15 months names *i* in any class or context. `TWOWAY`: the rest.
  2. Scores: (a) `SUM_ONEWAY(C_21(e)) [ctl]`; (b) `SUM_TWOWAY(C_21(e)) [ctl]`.
- **Variants:** window 63; require `mcap_j ≥ 10·mcap_i`.
- **Predictions:** (a) above (b) per unit of dependence. Doubt it if the reverse.
- **Closest known factor / old idea:** LE1. A visibility split.
- **Priority:** B.

#### LE17 · `new_link_slow_diffusion` — young links are not yet learned
- **Thesis:** Investors and data vendors learn who is linked to whom over time. News should travel more slowly along a link first disclosed in the past year than along one that has been in filings for years.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** the full mention history of both tables from 2004; `e` to `d`.
- **Construction:**
  1. `age_ij`: sessions since the pair was first named by either side, in any class. Pairs first seen before 2007 count as old.
  2. On `TP ∪ COMP_SYM`: `YOUNG` = edges with `age ≤ 252`; `OLD` = `age ≥ 756`.
  3. Scores: (a) `PM_YOUNG(C_21(e)) [ctl]`; (b) `PM_OLD(C_21(e)) [ctl]`.
- **Variants:** window 63; vertical edges only; competitor edges only; "deepening" links (more filings naming the pair than a year ago) in place of young ones.
- **Predictions:** (a) above (b). Young links may hold more false matches, which works against (a). Doubt it if (b) is clearly stronger.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE18 · `partner_mom_pure` — alliance partners that are nothing else
- **Thesis:** Alliance partners' returns predict each other's: joint projects tie cash flows, yet partners sit in different industries and analyst books. The old partner graph mixed in customers and competitors that happened to be called partners.
- **Origin:** adapted from Cao, Chordia & Lin (2016), checked.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `PART`, `SC`, `KCOMP`, `COMP_SYM`; `single`; `e` to `d`.
- **Construction:**
  1. `PURE`: `PART` pairs from `single` sentences, in different SIC2, not in `SC`, `CS`, `KCOMP` or `COMP_SYM`.
  2. Score = `PM_PURE(C_21(e)) [ctl]`.
- **Variants:** windows 63, 126; `PART39`; only partners at least as large as the firm (a small firm depends on its large partner, not the reverse); the impure remainder as a contrast.
- **Predictions:** positive; stronger in tier `S` and for larger partners; concentrated in biotech and technology. The paper found it weak in the largest firms. Doubt it if the impure pairs are stronger.
- **Closest known factor / old idea:** `rx_supply_part_mom63` (0.76), `rx_supply_part39_mom63` (0.75).
- **Priority:** B.

#### LE19 · `new_customer_or_partner_named` — a large name appears for the first time
- **Thesis:** The first time a filer names a much larger company as a customer or partner, the relationship has become material. The contract may have been announced earlier, but materiality is new, and small companies' filings are thinly read.
- **Origin:** new; alliance announcements raise value (Chan, Kensinger, Keown & Martin 1997, from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `rx_supply/resolved.parquet`; `C10`; `mcap`.
- **Construction:**
  1. Event for filer *i* at the filing's `known`: it names *j* with `rel = cust`; no filing of *i* in the previous 39 months named *j* in any class; *i* has at least 2 earlier 10-Ks in the table; `mcap_j ≥ 5·mcap_i`.
  2. `E_i[d] = Σ events in the last 63 sessions of min(ln(mcap_j / mcap_i), ln 100) × κ_63(τ)`.
  3. Score = `E_i`; 0 for filers with text and no event; NaN without text.
- **Variants:** `rel = part`; only `pct`-flagged sentences; `C10` version (a matched customer crossing 10% for the first time); horizons 21, 126.
- **Predictions:** positive; stronger in tier `S`. Doubt it if negative (the market reads concentration risk, LE23).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE20 · `customer_lost` — a major customer vanishes from the 10-K
- **Thesis:** A 10%-customer missing from this year's 10-K has been lost or has shrunk below the threshold. No press release announces a lost customer; the filing confirms it quietly.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `C10` rows by `accn` (`percent`, `rule`, `known`); `e`.
- **Construction:**
  1. At the `known` of supplier *i*'s new 10-K: `DROP` = customers in the previous 10-K's list (`rule = exact`) that are absent now, while the customer is still listed and the new 10-K has at least one parsed customer row or `SC` mention (so the parser saw the filing).
  2. `L_i = Σ_{j∈DROP} percent_prev / 100`.
  3. A customer can drop below 10% because the supplier grew. Prices are the only guide here: `g_i = C_252(e_i)` on the session before `known`.
  4. Score (a) = `−L_i` if `g_i < 0`, else 0; held 63 sessions with `κ_63`. Score (b) = `−L_i` for all.
- **Variants:** text version (a customer named in at least 2 of the last 3 10-Ks and absent from the new one, 10-K against 10-K only); horizons 21, 126.
- **Predictions:** (a) negative drift; (b) weak. Doubt it if (a) is positive (the loss was already over-discounted).
- **Closest known factor / old idea:** none. A failed name match looks like a drop, hence `rule = exact`.
- **Priority:** B.

#### LE21 · `dependence_shift_on_winner` — a growing share from a winning customer
- **Thesis:** A rising revenue share from a customer that is itself doing well means the supplier is riding a growing account. A rising share from a struggling customer means the rest of the business is shrinking.
- **Origin:** new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `C10` `percent` in consecutive 10-Ks; `e`.
- **Construction:** at the new 10-K's `known`, for each customer in both years' lists with stated percents: `Δp_ij = percent_now − percent_prev`. Score = `Σ_j (Δp_ij / 100) × rk(C_252(e_j))`, where `rk` is the cross-sectional rank in [−0.5, 0.5]. Held 126 sessions.
- **Variants:** `Δp` alone; holding 63 or 252 sessions.
- **Predictions:** positive. About 50 names at a time, so noisy. Doubt it if `Δp` alone does as well.
- **Closest known factor / old idea:** none.
- **Priority:** C. Thin.

#### LE22 · `customer_distress_contagion` — a customer in collapse
- **Thesis:** Customer distress hurts suppliers through lost sales and unpaid receivables. Markets react at the bankruptcy headline, but the customer's price collapse comes months earlier.
- **Origin:** adapted from Hertzel, Li, Officer & Rodgers (2008), checked.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `VC`; `DISTnew` from prices.
- **Construction:** Score = `⊥(OWN_126, IND_126)` of `−Σ_j dep_ij · DISTnew_j[d]`. Suppliers with customers and none in distress get 0.
- **Variants:** thresholds of −50% and −65% over 126 sessions; a customer that left the bars within 63 sessions with a final 21-session return below −50%.
- **Predictions:** negative drift for the supplier, increasing in `dep`. Doubt it if suppliers rebound (the day-one reaction was too large); the sign would then flip, which is still a result.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B.

#### LE23 · `customer_concentration_premium` — the price of depending on few customers
- **Thesis:** Depending on a few customers is a risk investors want paying for (a higher cost of equity), and concentrated suppliers also run leaner. Both point to higher returns.
- **Origin:** Dhaliwal, Judd, Serfling & Shaikh (2016), checked; Patatoukas (2012), from memory.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** the supplier's latest 10-K customer rows. The stored edges hold only customers matched to our securities; the table behind them (`clean/sec/text/major_customers.parquet`, same `known`) also holds unmatched and government customers with their percents, and is the better input.
- **Construction:** `CC_i = Σ_j (percent_ij / 100)²` over all disclosed customers of the latest 10-K (within 456 days). A filer with a 10-K and no disclosed customer gets 0. Score = `CC_i`, `⊥(ln mcap, SIC2 dummies)`.
- **Variants:** number of 10% customers; the largest percent; matched edges only; weight by `ln(mcap_j / mcap_i)` (a dominant customer has bargaining power).
- **Predictions:** positive and slow; stronger in small firms; loads on size and volatility, so it must survive the neutralisation. Doubt it if negative in both sub-periods.
- **Closest known factor / old idea:** size, volatility. Also a conditioner (LE84).
- **Priority:** B.

#### LE24 · `upstreamness_premium` — distance from the final consumer
- **Thesis:** Firms further from final consumers carry more productivity risk and earn higher returns.
- **Origin:** adapted from Gofman, Segal & Wu (2020), checked; they used a vendor's supply-chain data.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `SC` snapshots.
- **Construction:**
  1. Monthly, on the union of `SC` snapshots of the trailing 36 months.
  2. Bottom layer: firms named as a customer by at least 2 suppliers that name no customer themselves: `up = 0`.
  3. Iterate 20 times: `up_i = 1 + mean of up_j over i's customers with a value`; cap at 6. Firms never reached stay NaN.
  4. Score = `up_i`.
- **Variants:** `up` averaged within 3-digit SIC and applied to every member; a simple version, (suppliers named − customers named) / (their sum).
- **Predictions:** positive (upstream minus downstream), cyclical, related to beta and investment. Doubt it if negative or gone after the beta and size neutralisation.
- **Closest known factor / old idea:** market beta. A network characteristic the old library never had.
- **Priority:** B.

#### LE25 · `trade_network_centrality` — hubs of the trade network
- **Thesis:** Central firms are exposed to shocks from everywhere in the network, which is undiversifiable for them; they should earn a premium. The opposite view is that hubs are diversified. The sign is an empirical question.
- **Origin:** Ahern (2013), from memory (working paper, industry level); central industries' returns predict linked industries in Aobdia, Caskey & Ozel (2014), checked.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `TP` snapshots; `mcap`.
- **Construction:** monthly, eigenvector centrality on the symmetric `TP` graph with weights `ln(1 + filings)` (50 power iterations). Score = centrality, `⊥(ln mcap, SIC2 dummies)`, since raw centrality is mostly size. Firms with no link get the lowest value.
- **Variants:** degree; in-degree as a customer only; NaN for unlinked firms.
- **Predictions:** positive and weak. Doubt it if the sign changes between sub-periods.
- **Closest known factor / old idea:** size. Also useful as a weight: jumps at central firms should spread further (LE5).
- **Priority:** C.

#### LE26 · `footprint_growth` — more companies name this firm as a trading partner
- **Thesis:** The number of other public companies that name a firm as customer, supplier or partner counts its commercial relationships. Growth in that count is widening adoption, written down in other firms' filings, where the firm's own investors don't look.
- **Origin:** new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `rx_supply/resolved.parquet` (10-K rows), `known`; `mcap`.
- **Construction:**
  1. `N_i[M]` = distinct filers naming *i* with `rel` in (cust, supp, part) in 10-Ks known in the 12 months to month end *M*. Count only filers with 10-Ks in the table in each of the last 3 years, so that the growth of our text coverage doesn't look like growth of the firm.
  2. `G_i = (N_i[M] − N_i[M−12]) / √(N_i[M] + N_i[M−12] + 1)`.
  3. Score = `G_i` minus its mean within the firm's market-cap quintile. Known at *M*.
- **Variants:** named as a supplier only (a customer names a supplier only when it matters); named as a customer only; a 24-month change; filers in other SIC2 only.
- **Predictions:** positive over 3-12 months; the named-as-supplier version strongest. Doubt it if it is all own momentum (check `⊥(MOM)`).
- **Closest known factor / old idea:** momentum, growth; a cousin of the competitor-mention count (`dx_competition_centrality`, 0.61), but for trading partners and in changes.
- **Priority:** B.

#### LE27 · `feedback_loop_echo` — momentum echo where trade loops back
- **Thesis:** Where trade links form loops, a shock comes back round, which gives the "echo" (returns of 7-12 months ago predicting better than recent ones). At firm level, firms on short supply-chain cycles should show the echo and the others should not.
- **Origin:** adapted from Sharifkhani & Simutin (2021), checked (industry level).
- **Type · horizon:** momentum · 3-12 months
- **Inputs:** `SC` snapshots (36-month union); `e`.
- **Construction:**
  1. `LOOP_i` = 1 if *i* lies on a directed cycle of length 2 or 3 in `SC` (from the adjacency matrix `A`: a positive diagonal entry of `A²` or `A³`).
  2. Score = `LOOP_i × z(C_{126:252}(e_i))`; 0 for linked firms off any loop; NaN for unlinked firms.
- **Variants:** partners' echo, `PM_TP(C_{126:252}(e))`, for loop firms; loops of length 2 only.
- **Predictions:** 12-7 momentum stronger in loop firms than in the others. Doubt it if there is no difference.
- **Closest known factor / old idea:** intermediate-horizon momentum.
- **Priority:** C.

#### LE28 · `supply_chain_seasonal_lead` — suppliers' seasons lead their customers'
- **Thesis:** Return seasonality reflects when cash-flow news recurs. Suppliers book orders ahead of their customers' selling seasons, so a supplier's strong calendar month should come one month before its customers'.
- **Origin:** new; return seasonality is from Heston & Sadka (2008), from memory.
- **Type · horizon:** seasonality · 1-3 months
- **Inputs:** `VC`; monthly sums of `e` over the previous 5 years.
- **Construction:** on the last session of month *m*−1: `seas_j(k)` = the mean of customer *j*'s monthly `e` in calendar month *k* over the previous 5 years (at least 3). Score for month *m* = `PM_VC(seas_j(m+1))`, `⊥(seas_i(m))`. Constant through month *m*.
- **Variants:** leads of 0 and 2 months; 10 years of history.
- **Predictions:** positive and weak at a lead of 1. Doubt it if leads 0, 1 and 2 look the same (no timing structure).
- **Closest known factor / old idea:** own-stock seasonality.
- **Priority:** C.

#### LE29 · `sole_source_hub_quality` — the supplier others can't replace
- **Thesis:** A firm that several customers call their sole or single source has pricing power and sticky demand. The moat is recorded in other companies' risk factors, not in its own accounts.
- **Origin:** new.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `rx_supply/resolved.parquet` (`snippet`, `rel`, `known`); `mcap`.
- **Construction:** `K_i` = distinct filers whose filings known in the trailing 15 months name *i* with `rel = supp` and a `snippet` matching the LE9 pattern. Score = `ln(1 + K_i)`, `⊥(ln mcap, SIC2 dummies)`. Firms with text coverage and `K = 0` are included.
- **Variants:** a 39-month window; the raw count.
- **Predictions:** positive, slow, low turnover; should load on profitability. Doubt it if zero once size is controlled.
- **Closest known factor / old idea:** quality; `dx_moat_persistence` (0.36) measured moats from the firm's own profitability.
- **Priority:** C.

#### LE30 · `customer_rival_threat` — my customer's rival is winning
- **Thesis:** If my customer's direct rival gains for its own reasons, my customer is losing share and will order less, unless I also sell to the rival.
- **Origin:** new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `VC`, `COMP_MUT`, `TXT_bus`; `e` to `d`.
- **Construction:**
  1. For each customer *j* of *i*: rivals `R(j)` = `COMP_MUT` neighbours of *j* plus *j*'s top-3 `TXT_bus` peers in its SIC3, without any firm that is itself a customer of *i*.
  2. `rv_i = Σ_j dep_ij · mean_{r∈R(j)} C_21(e_r)`.
  3. Score = `−⊥(SUM_VC(C_21(e)), OWN_21, IND_21)` of `rv_i`: the rivals' move beyond what my customers themselves did, with a negative sign.
- **Variants:** windows 10, 63; rivals' jumps only.
- **Predictions:** positive score, i.e. a rival-specific gain is bad for me. Doubt it if the coefficient on `rv_i` is positive even after the control: then it is customer-industry momentum (LE13).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### LE31 · `rival_encroaches_customer` — a rival starts naming my customer
- **Thesis:** When a direct rival names one of my customers as its customer for the first time, my account is contested: share and price pressure ahead. It can only be seen by reading two companies' filings together.
- **Origin:** new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `rx_supply/resolved.parquet`; `VC`, `COMP_SYM`, `TXT_bus`.
- **Construction:**
  1. Event for *i* at the `known` of rival *r*'s filing: *r* is in `COMP_SYM(i)` or *i*'s top-10 `TXT_bus` peers; *r* names *j* with `rel = cust` for the first time in 39 months; *j* is a current `VC` customer of *i*.
  2. `E_i[d] = Σ events in the last 126 sessions of dep_ij · κ_126(τ)`.
  3. Score = `−E_i`; 0 for other firms with `VC` customers.
- **Variants:** horizons 63, 252; the mirror (the encroacher itself, positive).
- **Predictions:** negative for the incumbent supplier; sparse. Doubt it if positive (two suppliers naming one customer validates the product category).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE32 · `customer_turns_competitor` — backward integration seen in the text
- **Thesis:** A customer that begins to describe a business like its supplier's, or to name the supplier as a competitor, is integrating backward. The supplier stands to lose an account and gain a rival.
- **Origin:** new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `VC`, `rx_comp/mentions.parquet`, `TXT_bus` (60 stored peers).
- **Construction:**
  1. Event for supplier *i* with customer *j*, either (a) at a 10-K's `known`: *i* and *j* name each other in a competition context for the first time in 39 months, in either direction; or (b) at a month end: *j* is among *i*'s top-20 `TXT_bus` peers and was outside the stored 60 twelve months earlier.
  2. `E_i[d] = Σ events in the last 126 sessions of dep_ij · κ_126(τ)`. Score = `−E_i`.
- **Variants:** (a) only; (b) only; horizon 252.
- **Predictions:** negative; a few tens of events a year. Doubt it if there is no effect at all.
- **Closest known factor / old idea:** none.
- **Priority:** C.

---

## B. Competitors named in filings

The old library tested named competitors at one day (`rx_comp_leadlag_1d` 1.44, `rx_comp_any_leadlag_1d` 1.73, `rx_comp_spread_1d` 1.97) and as 6- to 12-month momentum (0.88-1.13), plus the level of being named (`dx_competition_centrality`, 0.61). Open ground: the 1-4 week catch-up, the sign of rival news (shared shock or lost share), changes in who names whom, and a hedged relative-value spread.

#### LE33 · `comp_catchup_weeks` — catching up with named rivals over 1-4 weeks
- **Thesis:** News about a named rival is news about a shared market. The old tests found it at one day and at 12 months. Slow diffusion should live mostly in between, at one to four weeks, and that was never run.
- **Origin:** new construction on the old graph; the lead-lag literature (Hou 2007, checked).
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `COMP_SYM` (known at each 10-K's acceptance, weekly snapshots); `e` to `d`.
- **Construction:**
  1. `G = COMP_SYM[hub]`.
  2. `P_w = PM_G(C_w(e))`; skip-day version `PM_G(C_{1:w+1}(e))`, which leaves out the day the old one-day alphas already use.
  3. Score = `P_w [ctl]`, `w` = 10.
- **Variants:** `w` = 5, 21; `COMP` (firms I name), `COMP^T` (firms naming me), `COMP_MUT`, `COMP[x]`; the skip-day version; the matched-lag regression of LE2 on this basket. Expect `COMP_SYM[x]` at 10 sessions.
- **Predictions:** positive; stronger for `[x]`, in tier `S`, and on `COMP^T` for firms that are named but name nobody. Doubt it if the skip-day version is zero (everything happens in a day).
- **Closest known factor / old idea:** industry momentum; `rx_comp_leadlag_1d` (1.44), `rx_comp_sym_mom_12_1` (1.12). Fills the horizon gap and damps hubs.
- **Priority:** A.

#### LE34 · `rival_idio_share_shift` — a rival's own gain is my loss
- **Thesis:** A rival's return has a part common to the product market, which is good for me, and a part specific to the rival: it won the contract and I didn't. Among close, mutual competitors the specific part is zero-sum. Investors treat all rival news as sympathy and under-price the negative part.
- **Origin:** new; contagion against competitive effects goes back to Lang & Stulz (1992), from memory.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `COMP_MUT`; `e` to `d`.
- **Construction:**
  1. Group `g(i)`: *i* and its `COMP_MUT` neighbours; at least 3 members.
  2. For each rival *r* of *i*: `u_r = C_10(e_r) − mean of C_10(e_k) over k in g(i), k ≠ r, k ≠ i` (with fewer than 2 such *k*, subtract `IND_10(r)`).
  3. Score = `−⊥(OWN_10, PM_COMP_MUT(C_10(e)))` of `PM_COMP_MUT(u)`.
- **Variants:** windows 5, 21; `Σ J_r` over 10 sessions in place of `C_10(e_r)`; groups of at most 5; the same construct on `TXT_bus` (a loose graph) as the contrast.
- **Predictions:** positive score in tight groups (a rival-specific gain predicts my under-performance); on the loose graph the same construct should have the opposite sign. Doubt it if the sign matches LE33 everywhere: no zero-sum part can then be seen.
- **Closest known factor / old idea:** `rx_comp_mut_mom_6m` (0.88) assumed a positive sign throughout.
- **Priority:** B.

#### LE35 · `rival_jump_sign_by_concentration` — follow in fragmented markets, oppose in concentrated ones
- **Thesis:** After a rival's jump, whether peers should follow depends on market structure. In a fragmented market the jump is mostly industry news. In a concentrated one it is mostly share moving between a few firms. Investors apply one rule: follow.
- **Origin:** new, from the Lang & Stulz logic (from memory).
- **Type · horizon:** event-driven · days
- **Inputs:** `TXT_bus`; `mcap`; `J` to `d`.
- **Construction:**
  1. `conc_i`: the Herfindahl index of `mcap` shares among *i* and its top-10 `TXT_bus` peers, monthly. `q_i`: its rank across `U`, 0 to 1.
  2. `S_i = Σ_{τ<5} κ_5(τ) · PM_TXT_bus(J[d−τ])`.
  3. Score = `(1 − 2·q_i) × S_i`. Report the two legs: `S_i` in the lowest `q` tercile and `−S_i` in the highest.
- **Variants:** groups from `COMP_MUT`; `conc` from `TNIC`; horizon 10.
- **Predictions:** the follow leg positive; the oppose leg positive but weaker. Doubt it if `S_i` is equally positive in both terciles.
- **Closest known factor / old idea:** `rx_event_shock_tnic3_gap1` (0.28), unconditional. The conditioning may be why it was weak.
- **Priority:** B.

#### LE36 · `sympathy_overreaction` — fading the sympathy move of loosely linked names
- **Thesis:** On a peer's jump day, traders mark the whole "group" by rule of thumb. Names only loosely linked to the jumper are moved too far and revert. Names tightly linked are moved too little and continue. So what follows depends on the sympathy move relative to the strength of the link.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** `TXT_bus` (60 stored peers) and `ANY`; `e`, `av`, `J` to `d`.
- **Construction:**
  1. Sympathy day for *i*: a session *s* on which at least one firm that lists *i* among its 60 `TXT_bus` peers, or names *i* (`ANY`), has a `JUMP`, and *i* has none.
  2. `link_i[s]` in (0, 1]: for the jumper most closely tied to *i*, `1 − (i's rank among the jumper's 60 text peers − 1)/60`; 0.1 for an `ANY`-only tie. `Jbar_i[s]` = that jumper's `J`.
  3. Every 63 sessions, pooled OLS over the trailing 756 sessions of `e_i[s]` on `link_i[s]·Jbar_i[s]`, giving `b`. Expected move `ŷ = b·link·Jbar`.
  4. Excess `xs_i[s] = e_i[s] − ŷ_i[s]` on sympathy days, 0 on others.
  5. Score = `−Σ_{τ<3} κ_3(τ)·xs_i[d−τ] / σ_i`.
- **Variants:** horizons 1, 5; weak links only (`link < 0.67`), a pure fade; strong links only (`link ≥ 0.9`), where a shortfall should continue; leave out days with own `av ≥ 3`.
- **Predictions:** positive. It must beat `−e_i` on ordinary days: compare the reversal coefficient on sympathy days with that on other days. Strongest for weak links and in tier `S`. Doubt it if reversal is no stronger on sympathy days.
- **Closest known factor / old idea:** short-term reversal; `rx_comp_spread_1d` (1.97), `rx_sim_txt_rev1_vs` (2.21). Event-conditional, with an expectation scaled by link strength.
- **Priority:** A.

#### LE37 · `rival_distress_gain` — survivors of a rival's collapse
- **Thesis:** When a rival collapses, survivors in a concentrated market pick up its customers; in a fragmented market the collapse signals shared trouble. Distress unfolds over months, so survivors' prices adjust slowly.
- **Origin:** adapted from Lang & Stulz (1992), from memory.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `COMP_SYM`, `TXT_bus`; `DISTnew`; `q_i` from LE35.
- **Construction:** `D_i = PM_G(DISTnew[d])` with `G = COMP_SYM ∪ top-5 TXT_bus`. Score = `⊥(IND_126)` of `(2·q_i − 1) × D_i`. Firms with peers and no distress get 0.
- **Variants:** rivals weighted by `mcap` share within the group; `−D_i` alone (pure contagion); the −65% threshold.
- **Predictions:** positive with the conditioning. Doubt it if contagion wins everywhere (`−D_i` positive in the top `q` tercile too).
- **Closest known factor / old idea:** none; `dx_rival_deal_spillover` (0.14) was about acquisitions.
- **Priority:** B.

#### LE38 · `newly_named_rival` — incumbents start naming this firm
- **Thesis:** A firm is first named as a competitor in another company's 10-K when that company's management has begun to feel it. Being newly named is evidence of share gains seen from the opponent's side, in a document the firm's own investors don't read. The level of such mentions predicts returns; the change should be sharper.
- **Origin:** adapted from Eisdorfer, Froot, Ozik & Sadka (2022), checked: they use the level. The change as an event is new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `rx_comp/mentions.parquet` (`ctx`, `n_comp`, `n_all`, `known`); `mcap`; SIC2.
- **Construction:**
  1. Event "*f* newly names *i*" at the `known` of *f*'s 10-K: *i* is named in a competition context (`ctx ≤ 2`); *f*'s previous 10-K exists and did not name *i* in any context; nor did the one before, if it exists; *i* has at least 504 sessions of bars (a new listing is new to everyone).
  2. Weight `ω = √min(n_comp, 5) × (2 if sic2_f ≠ sic2_i else 1) / √(1 + number of new names in f's filing)`. A filer that rewrote its whole list says less about each name.
  3. `E_i[d] = Σ ω·κ_126(τ)` over events in the last 126 sessions.
  4. Score = `⊥(MOM)` of `E_i`; 0 for firms with no event.
- **Variants:** horizons 63, 252; only filers larger than *i*; only filers in another SIC2; an intensity version for continuing namers, `Σ_f (n_comp_now − n_comp_prev) / (n_comp_now + n_comp_prev)`.
- **Predictions:** positive, drifting over 3-6 months; stronger for larger and cross-sector namers and in tier `S`. Doubt it if nothing is left after `MOM` (the firm had already run).
- **Closest known factor / old idea:** `dx_competition_centrality` (0.61), the level.
- **Priority:** A.

#### LE39 · `comp_list_expansion` — a lengthening list of rivals
- **Thesis:** Management naming more new rivals this year faces rising entry. More competition means profits revert faster. Bad for the filer.
- **Origin:** adapted from Li, Lundholm & Minnis (2013), from memory (competition words in 10-Ks); Hoberg, Phillips & Prabhala (2014), checked, on product-market threats.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `rx_comp/mentions.parquet`.
- **Construction:** at the `known` of *f*'s 10-K, with `A` = names in a competition context now and `B` = the same in the previous 10-K (both non-empty): `X_f = (|A \ B| − |B \ A|) / √(|A| + |B| + 1)`. Score = `−X_f`, held 252 sessions with a 126-session half-life.
- **Variants:** additions only; additions weighted by `ln mcap` (large new rivals); the level `|A|`, `⊥(ln mcap, SIC2)`.
- **Predictions:** negative for expansion, slowly. Doubt it if positive: firms in growing markets add rivals, and then it is a growth proxy. Eisdorfer, Ozik & Sadka (2023, seen in search results only) argue firms inflate these lists strategically, which adds noise.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE40 · `rival_dropped` — no longer worth naming
- **Thesis:** A firm that several filers stop naming as a competitor has ceased to be a threat. Its fading shows in others' filings before its own results.
- **Origin:** new (the mirror of LE38).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `rx_comp/mentions.parquet`; `PIN`.
- **Construction:** event at the `known` of *f*'s 10-K: *f* named *i* in a competition context in each of its two previous 10-Ks and doesn't name it in any context now, while *i* is still a member and not `PIN`. `E_i[d]` = number of events in the last 126 sessions with `κ_126`. Score = `−E_i`.
- **Variants:** at least 2 droppers; horizon 252.
- **Predictions:** negative, weaker than LE38 because lists are also trimmed for no reason. Doubt it if positive.
- **Closest known factor / old idea:** `dx_competition_centrality`.
- **Priority:** C.

#### LE41 · `upward_named_disruptor` — named by firms many times its size
- **Thesis:** When much larger companies name a small firm as a competitor, incumbents take it seriously before investors do. A firm that names giants who don't name it back is flattering itself.
- **Origin:** new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `COMP`, `COMP^T`; `mcap`.
- **Construction:** monthly: `UP_i = Σ over filers f naming i with mcap_f ≥ 5·mcap_i of min(ln(mcap_f / mcap_i), ln 100)`. `VAIN_i` = number of firms that *i* names, with `mcap ≥ 5·mcap_i`, that don't name *i*. Score = `⊥(ln mcap, SIC2)` of `z(UP_i) − 0.5·z(VAIN_i)`, over firms with any competition mention.
- **Variants:** `UP` alone; size ratios of 3 and 10; the 12-month change in `UP` (an event version).
- **Predictions:** `UP` positive; `VAIN` zero or negative. Doubt it if `UP` is a growth-stock tilt that later reverses: check its value exposure.
- **Closest known factor / old idea:** `dx_competition_centrality` (0.61). Adds the direction and size of who names whom.
- **Priority:** B.

#### LE42 · `crank_cross_sector` — named by many filers outside one's own sector
- **Thesis:** Firms mentioned as competitors by many filers earn higher returns, and the effect comes from cross-sector mentions and thinly followed firms. The old test used the raw count, which is mostly size.
- **Origin:** Eisdorfer, Froot, Ozik & Sadka (2022), checked.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `COMP^T`; `mcap`; SIC2.
- **Construction:** monthly: `INx_i` = distinct filers in another SIC2 naming *i* in a competition context; `INs_i` = the same within the SIC2. Score = the residual of `ln(1 + INx_i)` on `ln mcap`, `ln(number of U members in the SIC2)` and SIC2 dummies. Firms never named enter with 0.
- **Variants:** `INs`; the total; sentence-weighted; PageRank on `COMP` (named by the much-named).
- **Predictions:** `INx` positive and above `INs`; stronger in tier `S`. Doubt it if nothing is left after the size adjustment.
- **Closest known factor / old idea:** `dx_competition_centrality` (0.61). Cross-sector and size-adjusted.
- **Priority:** B.

#### LE43 · `comp_hedged_spread_ou` — a hedged spread against mutual competitors
- **Thesis:** A firm and the companies that agree with it that they compete share their cash-flow drivers. A divergence without firm news is liquidity and closes within weeks. The old one-day raw spread is mostly the stock's own reversal; a beta-hedged, multi-week residual against the mutual-competitor basket is the relative-value form.
- **Origin:** new construction (s-scores as in Avellaneda & Lee 2010, from memory).
- **Type · horizon:** relative value · weeks
- **Inputs:** `COMP_MUT`, `TXT_bus`; `e` to `d`.
- **Construction:**
  1. Basket `b_i[s] = PM_G(e)[s]`, `G = COMP_MUT ∪ top-3 TXT_bus[in]`, at least 2 peers.
  2. `r_i = relations.hedged_residual(e_i, b_i, window = 126)`, with the beta lagged one session.
  3. `s_i = relations.ou_sscore(r_i, window = 60, max_halflife = 20)`.
  4. Score = `−s_i`. NaN if the fit is invalid; dropped while `|s| > 4`.
- **Variants:** (a) as above; (b) `[exJ]`, extended to 5 sessions after any basket member's `JUMP`; (c) `−C_10(r_i) / (σ·√10)`; (d) `COMP_SYM` basket; (e) only where the 252-session correlation of `e_i` and `b_i` is at least 0.3. Expect (b).
- **Predictions:** positive, half-life 5-10 sessions; stronger with (e) and in tier `L`. It must add to the price cluster's residual reversal (PA `pca_s`). Doubt it if its correlation with that is above 0.8 with no gain.
- **Closest known factor / old idea:** `rx_comp_spread_1d` (1.97), `rx_sim_txt_rev10_o3` (1.52), `rx_stat_pcpeer_ou` (0.94).
- **Priority:** A.

#### LE44 · `who_closes_the_gap` — the stock reverts, or its peers follow
- **Thesis:** A gap between a stock and its economic peers closes in one of two ways: the stock reverts, because it moved on noise, or the peers follow, because it moved on news that concerns them. Volume tells which. A divergence on heavy volume is news; on ordinary volume it is noise.
- **Origin:** new. The literature disagrees on volume and reversal (Campbell, Grossman & Wang 1993 against Llorente, Michaely, Saar & Wang 2002, both from memory), so the contrast is the test.
- **Type · horizon:** relative value · days
- **Inputs:** `TXT_bus`, `COMP_SYM`; `e`, `av` to `d`.
- **Construction:**
  1. `G = top-10 TXT_bus ∪ COMP_SYM`, made symmetric. `gap_i = (C_3(e_i) − PM_G(C_3(e))) / (σ_i·√3)`.
  2. `v_i` = mean `av_i` over the 3 sessions. `lv_i = 1{v_i ≤ 1.2}`; `hv_i = 1{v_i ≥ 2}`.
  3. Fade: `F_i = −gap_i·lv_i`.
  4. Follow: `L_k = PM_G(gap·hv)_k`: the mean news-gap of the firms linked to *k*.
  5. Score = `z(F) + z(L)`; also each alone.
- **Variants:** windows 1, 5; thresholds 1.0 and 3; the gap against the hedged basket of LE43.
- **Predictions:** `F` positive and stronger per name than the unconditional `−gap`; `L` positive; `−gap·hv` near zero or negative. Doubt it if `−gap·hv` is as positive as `−gap·lv`.
- **Closest known factor / old idea:** short-term reversal; `rx_comp_spread_1d`. Splits the gap by who is likely to close it.
- **Priority:** A.

---

## C. Text similarity and industry

The old library has the strongest single results here: one-day propagation and reversal on text peers (`rx_sim_txt_leadlag_xown` 2.29, `rx_sim_txt_rev1_vs` 2.21), a 10-day reversal (1.52), 6- and 12-month momentum composites (1.26-1.29), technology-paragraph momentum (1.01) and return-based pseudo-conglomerates (0.81). Open ground: who counts as a hidden peer, the weekly profile, risk-factor and technology peers that are not product peers, firms the SIC code puts in the wrong industry, and changes in the peer set.

#### LE45 · `hidden_peer_mom` — momentum from peers nobody can see
- **Thesis:** Industry momentum comes from peers investors don't notice. We can define visibility with three observable screens: the same SIC code, co-mention in the news, and co-movement in returns. Momentum should come from text peers that pass none of them.
- **Origin:** adapted from Hoberg & Phillips (2018), checked: they screen on SIC only. The three screens are new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_bus` (known at month ends); `NEWS`; `ρ`; SIC3; `e` to `d`.
- **Construction:**
  1. Candidates: the top-30 `TXT_bus` peers.
  2. A peer is visible if it shares the SIC3, or the pair is in the latest usable `NEWS` snapshot, or `ρ_ij` is among *i*'s 30 highest correlations. `HIDDEN` = candidates passing none; `VISIBLE` = the rest.
  3. `H_i = PM_HIDDEN(C_63(e))`, at least 3 peers; `V_i` likewise.
  4. Score = `H_i [ctl]`. Report `V_i [ctl]` beside it.
- **Variants:** windows 21, 126; `TNIC` in place of `TXT_bus`; each screen alone; 60 candidates. Expect 63-126 sessions.
- **Predictions:** `H` above `V` per name at 1-6 months; `V` gone within weeks; stronger in tier `S`. Note `NEWS` coverage dips in 2018-2021, which makes more peers look hidden then. Doubt it if `V ≥ H`.
- **Closest known factor / old idea:** industry momentum; `rx_sim_txt_mom_combo` (1.26). Visibility defined beyond the SIC code.
- **Priority:** A.

#### LE46 · `txt_catchup_weeks` — the weekly profile of text-peer catch-up
- **Thesis:** Text-peer news is absorbed over days to weeks. The old tests sit at one day and at six months; the profile in between, with honest timing, is missing.
- **Origin:** new construction on the old graph.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TXT_bus`; `e`, `σ` to `d`.
- **Construction:** as LE2, with `c_i[s] = PM_TXT_bus(e/σ)[s]` (top 10, volatility-scaled as in `rx_sim_txt_leadlag_xown`): regressors `L1 … L4`, pooled matched-lag regression by tier, score = the fitted value.
- **Variants:** (a) as above; (b) fixed weights 1, ½, ¼, ⅛; (c) `[1530]`; (d) `[out2]` peers only; (e) top 5 or 20; (f) each peer's return averaged over two sessions before use, so that a peer's own next-day reversal isn't followed.
- **Predictions:** `b_1` largest; positive out to 10 sessions; slower in tier `S`; a longer tail for `[out2]`. Doubt it if everything beyond `L1` is zero or negative.
- **Closest known factor / old idea:** `rx_sim_txt_leadlag_xown` (2.29, one day, same close). Adds lags 2-21 and the skip-day timing.
- **Priority:** A.

#### LE47 · `fresh_text_not_in_tnic` — peers the standard library doesn't know yet
- **Thesis:** Most quantitative users take text peers from the Hoberg-Phillips library, which is 6 to 18 months old when used. Peers our monthly graph shows now and the usable TNIC vintage doesn't are links that capital hasn't loaded.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_busbin` (the Hoberg-Phillips-style graph), `TNIC`; `e` to `d`.
- **Construction:**
  1. `FRESH`: top-20 `TXT_busbin` peers of *i* that aren't in *i*'s usable `TNIC` list (the full stored top 100), where both firms have at least one `TNIC` edge (so absence isn't a coverage gap). `STALE`: `TNIC` peers that aren't in *i*'s current 60 `TXT_busbin` peers.
  2. Scores: (a) `PM_FRESH(C_63(e)) [ctl]`; (b) `PM_STALE(C_63(e)) [ctl]`.
- **Variants:** windows 21, 126; `TXT_bus` in place of `TXT_busbin`.
- **Predictions:** (a) above plain `TNIC` momentum, which is above (b); (b) near zero (the link has died). The stored TNIC is today's vintage, not as first posted, so "what users had" is approximate. Doubt it if (b) ≥ (a).
- **Closest known factor / old idea:** text-industry momentum.
- **Priority:** B.

#### LE48 · `risk_peer_propagation` — shared risk factors, different products
- **Thesis:** Firms with similar risk-factor sections share an exposure (a regulation, a commodity, a kind of lawsuit, a country) without selling similar products. A shock that reveals the exposure in one is news for the others, and nobody groups stocks this way.
- **Origin:** new. The old library used risk-factor peers only inside a momentum composite.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TXT_risk`, `TXT_bus`; `e`, `J` to `d`.
- **Construction:**
  1. `RISKONLY`: the top-20 `TXT_risk` peers that are outside the stored 60 `TXT_bus` peers and in another SIC2.
  2. Score (a) = `PM_RISKONLY(C_10(e)) [ctl]`. Score (b) = `Σ_{τ<10} κ_10(τ)·PM_RISKONLY(min(J[d−τ], 0))`.
- **Variants:** windows 5, 21, 63; all jumps; a placebo on `TXT_risk` ranks 41-60.
- **Predictions:** positive; (b) strongest, since a risk materialising is bad news. Doubt it if the placebo does as well.
- **Closest known factor / old idea:** `rx_sim_txt_mom_combo` (a component).
- **Priority:** B.

#### LE49 · `tech_peer_outside_market` — technology peers that aren't product peers
- **Thesis:** Returns of technologically linked firms predict a firm's own, because technology spills across product markets. The old proxy (similar technology paragraphs) worked at 12-1 months as a single variant. Isolating technology peers that are not product peers tests the technology channel itself.
- **Origin:** adapted from Lee, Sun, Wang & Zhang (2019), checked; they link by patent classes.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_rd`, `TXT_bus`; SIC3; `e` to `d`.
- **Construction:** `TECHONLY`: the top-20 `TXT_rd` peers outside the stored 60 `TXT_bus` peers and in another SIC3. Score = `PM_TECHONLY(C_21(e)) [ctl]`.
- **Variants:** `C_63`, `C_{21:252}`, `C_{126:252}`; all `TXT_rd` peers; weights of similarity squared.
- **Predictions:** positive at one month (the paper's horizon); stronger where the firm's `TXT_rd` similarities are high (a specific technology focus). Doubt it if text-peer momentum on `TXT_bus` absorbs it.
- **Closest known factor / old idea:** `rx_sim_rd_mom12_1` (1.01).
- **Priority:** B.

#### LE50 · `horiz_news_vs_comomentum` — peers' news against shared momentum
- **Thesis:** As LE3, for horizontal peers. Text and competitor peers share momentum with the firm far more than customers do, so the split matters more here: the peers' news should spread for a month, while the peers' momentum is largely the firm's own momentum seen twice.
- **Origin:** adapted from Burt & Hrdlicka (2021), checked.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_bus`, `COMP_SYM`; `e` to `d`.
- **Construction:** `n_j` and the 12-1 return as in LE3. Scores: (a) `⊥(OWN_21, IND_21)` of `PM_G(n)`; (b) `⊥(MOM)` of `PM_G(C_{21:252}(e))`; `G` = top-10 `TXT_bus`.
- **Variants:** `G = COMP_SYM[hub]`; `G = HIDDEN` of LE45; news windows 5, 63.
- **Predictions:** (a) positive, short-lived; (b) near zero after the control, except perhaps on `HIDDEN` peers. Doubt slow diffusion on horizontal links if (a) is zero.
- **Closest known factor / old idea:** momentum, industry momentum; `rx_sim_txt_mom_combo_xown` (1.29), which removed own momentum but did not split the peers' return.
- **Priority:** A.

#### LE51 · `text_conglomerate_lag` — complicated firms, with industry weights from the 10-K
- **Thesis:** Firms that span several industries take in industry news with a delay, because they are harder to analyse. The old test took industry weights from returns, which is circular: weights and signal both come from prices. The business description gives weights from the business: the industry mix of the firm's closest text peers.
- **Origin:** adapted from Cohen & Lou (2012), checked; they use reported segments. The text weights are new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TXT_bus` (60 stored peers); SIC2; `e` to `d`.
- **Construction:**
  1. Monthly: `π_i[a]` = share of *i*'s summed similarity to its 60 peers that falls on peers in SIC2 *a*. `a0` = *i*'s own SIC2. Complexity `cx_i = 1 − π_i[a0]`.
  2. `R_a` = equal-weighted mean of `C_21(e)` over `U` names in *a*, without *i*.
  3. `PCret_i = Σ_{a≠a0} π_i[a]·R_a / Σ_{a≠a0} π_i[a]`.
  4. Score = `cx_i × z(PCret_i)`, `[ctl]`; 0 where `cx_i < 0.2`.
- **Variants:** windows 5, 63; own industry included; weights from `TNIC`; the old return-based weights as a benchmark.
- **Predictions:** positive over one to four weeks; increasing in `cx`; stronger in tier `S`. Doubt it if the return-based version dominates or nothing survives the controls.
- **Closest known factor / old idea:** `rx_sim_pc_other126` (0.81).
- **Priority:** A.

#### LE52 · `sic_misclassified` — firms whose code names the wrong industry
- **Thesis:** For some firms the SIC code says one industry and the 10-K describes another. Sector funds, baskets and screens trade them with the official industry. So they move too much with the label (flow, which reverts) and too little with their true industry (information, which arrives late).
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `π_i` from LE51; SIC2; `e` to `d`.
- **Construction:**
  1. Monthly: `a*` = the SIC2 with the largest `π_i[a]`. `MISCL_i` = 1 when `a* ≠ a0`, `π_i[a*] ≥ 0.4` and `π_i[a0] ≤ 0.2`.
  2. Follow the truth: `A_i` = equal-weighted mean of `C_3(e)` over `U` names in `a*`.
  3. Fade the label: `B_i = −βoff_i × (leave-one-out mean of C_3(e) in a0)`, `βoff_i` = the 126-session slope of `e_i` on its official industry's leave-one-out return, to `d−3`.
  4. Score = `z(A_i) + z(B_i)` over `MISCL` names; NaN elsewhere.
- **Variants:** windows 1, 5, 10; each leg alone; SIC3 definitions; thresholds 0.3 and 0.3.
- **Predictions:** `A` positive over 1-10 sessions; `B` positive over 1-5 only. Doubt `B` if the same leg works as well on correctly classified firms (a placebo on `MISCL = 0`): then it is plain industry reversal.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind` (1.45) uses the official industry for everyone.
- **Priority:** A.

#### LE53 · `industry_leader_follower` — big firms lead small ones inside an industry
- **Thesis:** Within an industry, large firms' returns lead small firms', mostly on bad news. The stored SIC graph gives the fineness (shared digits) and the peers' dollar volume needed to pick leaders by rule, not by fitting.
- **Origin:** Hou (2007), checked.
- **Type · horizon:** lead-lag · days
- **Inputs:** `SIC` edges (`level`, `tie`, `pit`; known at the first session of each month); `e`, `adv` to `d`.
- **Construction:**
  1. Leaders of *i*: `SIC` peers with `level ≥ 3`, `pit` true and `tie ≥ 4·adv_i`. Weight = `level weight × ln(tie / adv_i)`.
  2. Score = `⊥(OWN_5)` of `PM_leaders(e)[d] + 0.5·PM_leaders(C_{1:5}(e))`.
- **Variants:** `[1530]`; negative leader returns only; leaders = the 3 largest by `mcap` among the top-20 `TNIC` or `TXT_bus` peers; windows 5, 10.
- **Predictions:** positive; stronger for bad news and in tier `S`. Doubt it if absent in the plain (skip-day) version.
- **Closest known factor / old idea:** `rx_stat_ll_sic` (1.02), `rx_stat_lagbeta_ind` (1.45), both learned from prices. Here the leaders are set by rule.
- **Priority:** B.

#### LE54 · `text_twin_pairs_ou` — pairs chosen by the business, not by the price
- **Thesis:** Pairs chosen on price history break when the businesses diverge. Pairs whose 10-Ks describe nearly the same business have a structural reason to reconverge, and the monthly text graph removes a pair when one business changes.
- **Origin:** new; pairs trading as in Gatev, Goetzmann & Rouwenhorst (2006) and Chen, Chen, Chen & Li (2019), both from memory.
- **Type · horizon:** relative value · weeks
- **Inputs:** `TXT_bus`; `ρ`; `e` to `d`.
- **Construction:**
  1. Twins of *i*: up to 3 `TXT_bus` peers *j* whose similarity is above the 95th percentile of all top-10 edge weights that month, with *i* also in *j*'s top 10, neither `PIN`.
  2. Per pair: `δ = e_i − h·e_j`, `h` = the 126-session slope (lagged one session). `s_ij = relations.ou_sscore(δ, window = 60, max_halflife = 15)`.
  3. Score = `−mean_j s_ij`. A pair is dropped while `|s| > 4`. `[exJ]` on either leg.
- **Variants:** (a) as above; (b) only pairs with `ρ_ij ≥ 0.5` (linked and co-moving); (c) only `ρ_ij < 0.3` (linked, not co-moving); (d) `−(C_10(e_i) − C_10(e_j))` without the fit; (e) `COMP_MUT` pairs.
- **Predictions:** (b) above (a) above (c); (c) should drift, not revert (LE55). Doubt it if price-only pairs of the same number (PA23) do as well: then the text adds nothing.
- **Closest known factor / old idea:** `rx_stat_coint` (1.28), `rx_sim_txt_rev10_o3` (1.52).
- **Priority:** A.

#### LE55 · `link_without_corr_drift` — linked on paper, unlinked in the tape
- **Thesis:** If two firms are economically linked and their returns barely co-move, the market isn't pricing the link in real time, so the news has to arrive late. Momentum along economic links should sit in the low-correlation pairs. (The mirror, correlation without a link, is the other agent's.)
- **Origin:** new; the brief's question.
- **Type · horizon:** momentum · weeks
- **Inputs:** `TXT_bus`, `COMP_SYM`, `VC`, `VC^T`, `PART`; `ρ`; `e` to `d`.
- **Construction:**
  1. Pool for *i*: the union of top-20 `TXT_bus`, `COMP_SYM`, `VC`, `VC^T` and `PART` edges. Within each kind, weights are normalised per source; then summed across kinds.
  2. At each rebuild: `QUIET` = pool edges with `ρ_ij` below the 33rd percentile of all pool edges; `LOUD` = above the 67th.
  3. Scores: (a) `PM_QUIET(C_10(e)) [ctl]`; (b) `PM_LOUD(C_10(e)) [ctl]`.
- **Variants:** windows 5, 21, 63; per kind; `ρ` from weekly returns (pairs that agree weekly and not daily are the slow ones).
- **Predictions:** (a) above (b) for windows of 10 or more; (b) concentrated in the first day. Doubt it if (a) is zero at every horizon: quiet links would then just be false links.
- **Closest known factor / old idea:** `rx_stat_peer_mom` (0.79) used the most correlated peers; this uses the least correlated linked ones.
- **Priority:** A.

#### LE56 · `peer_52w_high_breadth` — the peers are at highs and the stock is not
- **Thesis:** Nearness to the 52-week high predicts returns because investors anchor on it. When most of a firm's economic peers stand at highs and it doesn't, the group's good news hasn't been applied to it.
- **Origin:** adapted from George & Hwang (2004), from memory.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_bus`; `nh` to `d`.
- **Construction:** `N_i = PM_G(nh)`, `G` = top-20 `TXT_bus`. Score = `⊥(nh_i, SIC2 mean of nh)` of `N_i`.
- **Variants:** breadth `PM_G(1{nh ≥ 0.97})`; `G = COMP_SYM[hub]` or `VC`; the low side (share of peers within 5% of the 252-session low, negative sign).
- **Predictions:** positive over 1-3 months. Doubt it if industry momentum absorbs it.
- **Closest known factor / old idea:** 52-week-high momentum. The price cluster's PA70 uses statistical clusters; this uses economic peers.
- **Priority:** B.

#### LE57 · `anchor_barrier_link_news` — good peer news stalls at the stock's own high
- **Thesis:** Under-reaction to linked firms' good news is strongest when the stock itself is near its 52-week high, because investors balk at paying through it; and to bad news when it is far below.
- **Origin:** Huang, Lin & Xiang (2021), checked.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `VC`, `TXT_bus`, `COMP_SYM`; `nh`, `e` to `d`.
- **Construction:**
  1. `news_i` = the mean, over the graphs where *i* has peers, of the cross-sectional z-score of `PM_G(C_21(e)) [ctl]`, `G` in (`VC`, top-10 `TXT_bus`, `COMP_SYM[hub]`).
  2. `h_i` = rank of `nh_i` across `U`, 0 to 1.
  3. Score = `max(news_i, 0)·h_i + min(news_i, 0)·(1 − h_i)`. Contrast = `max(news_i, 0)·(1 − h_i) + min(news_i, 0)·h_i`.
- **Variants:** window 63; each graph alone.
- **Predictions:** the score above the contrast. Doubt it if they are equal.
- **Closest known factor / old idea:** 52-week-high momentum; LE1, LE33, LE45.
- **Priority:** B.

#### LE58 · `inattentive_follower` — peers traded heavily, the stock didn't
- **Thesis:** Catching up with peers' news needs someone to look at the stock. When the peers moved on heavy volume and the stock traded quietly, attention hasn't arrived.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `TXT_bus`, `COMP_SYM`; `e`, `av` to `d`.
- **Construction:**
  1. `G = top-10 TXT_bus ∪ COMP_SYM[hub]`. `P_i = PM_G(C_3(e) / (σ·√3))`.
  2. `PA_i = PM_G(mean av over 3 sessions)`; `OA_i` = the stock's own. `ia_i = rank(PA_i) − rank(OA_i)`, ranks in 0 to 1.
  3. Score = `⊥(OWN_3)` of `P_i × max(ia_i, 0)`. Contrast: `P_i × max(−ia_i, 0)`.
- **Variants:** windows 1, 5; `trades` in place of dollar volume.
- **Predictions:** the score above the contrast; stronger in tier `S`. Doubt it if the contrast is stronger.
- **Closest known factor / old idea:** `rx_stat_attn_rev1` (0.95).
- **Priority:** B.

#### LE59 · `econ_lag_beta` — each stock's own habit of lagging its economic peers
- **Thesis:** Some stocks are habitually slow: their returns load on yesterday's return of their economic peers. The habit persists (neglect, illiquidity), so a stock's own lag beta times the latest peer move forecasts better than one pooled coefficient.
- **Origin:** adapted from the old `rx_stat_lagbeta_ind` and Dimson (1979) betas, from memory; on economic baskets.
- **Type · horizon:** lead-lag · days
- **Inputs:** `TXT_bus`; `e` to `d`.
- **Construction:**
  1. `c_i[s] = PM_TXT_bus(e)[s]`, top 10.
  2. Per stock, over 252 sessions to `d` (at least 150): `e_i[s] = a + β0·c_i[s] + βA·c_i[s−2] + βB·c_i[s−3] + u` (lags 2 and 3 match the skip-day timing).
  3. Shrink `βA`, `βB` half-way to their cross-sectional means.
  4. Score = `βA·c_i[d] + βB·c_i[d−1]`.
- **Variants:** `[1530]` with lags 1 and 2; baskets from `VC` or `COMP_SYM[hub]`; no shrinkage; full shrinkage (the pooled benchmark).
- **Predictions:** positive; above the pooled benchmark in tier `S`. Doubt it if full shrinkage is best (no stock-specific habit).
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind` (1.45), `rx_stat_lagbeta_peer` (0.99).
- **Priority:** B.

#### LE60 · `peer_clock_split` — peers' overnight moves lead, their intraday moves don't
- **Thesis:** Company news arrives outside trading hours; intraday moves are more often flow. So the overnight part of economic peers' returns should carry over to the firm, and the intraday part should not.
- **Origin:** new for economic graphs; the price cluster's PA67 does it for statistical clusters.
- **Type · horizon:** lead-lag · days
- **Inputs:** `TXT_bus`; `r_on`, `r_id` to `d`; the open of day *t* for the same-day version.
- **Construction:** `on_j = ln(1 + r_on_j) − β_j × (equal-weighted mean overnight return)`; `id_j` likewise. Scores: (a) `PM_G(on)[d]`; (b) `PM_G(id)[d]`; (c) `PM_G(on)[t]`, the peers' overnight move into today's open (known from 09:30), `⊥(own on[t])`. `G` = top-10 `TXT_bus`.
- **Variants:** `G = COMP_SYM[hub]` or `VC`; the sum of the last 3 overnights.
- **Predictions:** (a) above (b); (c) strongest. Doubt it if (b) ≥ (a).
- **Closest known factor / old idea:** `rx_sim_txt_leadlag_xown`, which used close-to-close.
- **Priority:** B.

#### LE61 · `econ_delay_premium` — the premium for lagging one's economic peers
- **Thesis:** Stocks whose prices respond with a delay are neglected and earn a premium. Delay measured against a firm's own economic peers is a sharper sign of neglect than delay against the market.
- **Origin:** adapted from Hou & Moskowitz (2005), from memory.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `TXT_bus`; `e`, `mcap`, `adv`.
- **Construction:** every 21 sessions, over 252 sessions: `R2full` from regressing `e_i[s]` on `c_i[s], …, c_i[s−4]` (`c_i` as in LE59) and `R2zero` on `c_i[s]` alone. `delay_i = 1 − R2zero / R2full`; NaN if `R2full < 0.02`. Score = `⊥(ln mcap, ln adv)` of `delay_i`.
- **Variants:** weekly returns with 4 weekly lags (the paper's form); `SIC3` baskets.
- **Predictions:** positive and small, in tier `S`. Doubt it if zero after the liquidity control.
- **Closest known factor / old idea:** illiquidity; the price cluster's PA61 (delay against the market).
- **Priority:** C.

#### LE62 · `peer_set_turnover_pivot` — a new 10-K changes who the firm resembles
- **Thesis:** When a new 10-K changes a firm's closest text peers, the business it describes has moved. Markets under-react to changes in filings, and this measures the change in the dimension that matters: who the firm now competes with.
- **Origin:** adapted from Cohen, Malloy & Nguyen (2020), from memory (changed filings under-perform); the peer-set measure is new.
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `TXT_bus` monthly snapshots; the `known` of each firm's 10-Ks.
- **Construction:**
  1. *M* = the first month end at which the firm's new 10-K is in the text graph; *M*−1 the month end before.
  2. `Jac_i = |P_M ∩ P_{M−1}| / |P_M ∪ P_{M−1}|`, `P` = the top-10 `TXT_bus` peers.
  3. `chg_i = (1 − Jac_i)` minus the median of `1 − Jac` among firms with no new 10-K that month (peers' own new filings move everyone's sets a little).
  4. Score = `−chg_i`, held 126 sessions with `κ_126`; 0 otherwise.
- **Variants:** top 20; similarity-weighted overlap; `TNIC` year on year (known each July).
- **Predictions:** negative for large changes. Doubt it if positive (successful pivots); LE63 then says which way.
- **Closest known factor / old idea:** none here; the filing-text agent may measure 10-K change directly.
- **Priority:** B.

#### LE63 · `pivot_toward_hot_market` — rewriting the business toward last year's winners
- **Thesis:** The direction of a pivot matters. A firm that rewrites its business toward a product market that has just had great returns is chasing a boom, usually late. One moving toward an out-of-favour market is not.
- **Origin:** new; motivated by Hoberg & Phillips (2010), from memory (booms in competitive industries end in busts).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** as LE62; `e`.
- **Construction:** at *M* of LE62: `ADD = P_M \ P_{M−1}`, `GONE = P_{M−1} \ P_M`; at least 3 in `ADD`. `heat_i = mean_{ADD} C_252(e_j) − mean_{GONE} C_252(e_j)`, at *M* (with `GONE` empty, subtract `IND_252`). Score = `−heat_i × chg_i`, held 252 sessions with a 126-session half-life.
- **Variants:** heat over 126 or 504 sessions; `ADD` alone; `TNIC` year on year.
- **Predictions:** negative for firms that moved toward hot markets. Doubt it if positive for the whole year (pivoters ride the trend).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE64 · `entrants_into_my_space` — other firms start to resemble this one
- **Thesis:** When other firms' new 10-Ks come to resemble a firm's, competitors are entering its product space, and its margins will be competed down.
- **Origin:** adapted from Hoberg, Phillips & Prabhala (2014), checked (product-market fluidity).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `TXT_bus` monthly snapshots.
- **Construction:** `IN_i[M]` = the set of firms that have *i* among their top-10 `TXT_bus` peers at month end *M*, counting only firms with a document at both *M* and *M*−12. `ent_i = (|IN[M] \ IN[M−12]| − |IN[M−12] \ IN[M]|) / √(|IN[M]| + |IN[M−12]| + 1)`. Score = `−ent_i`, known at *M*.
- **Variants:** newly listed entrants only (firms whose first 10-K appeared in the last 12 months and that have *i* in their top 10); weighted by `√mcap`; top 20.
- **Predictions:** negative; stronger in concentrated markets (high `q_i`, LE35). Doubt it if positive throughout: entrants follow success, and the sign may be positive for six months before turning.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE65 · `fluidity_threat` — rivals' descriptions converging on the firm's
- **Thesis:** When rivals' products move toward a firm's, the firm faces a threat (it responds by hoarding cash and cutting payouts). Whether the threat is priced is open.
- **Origin:** adapted from Hoberg, Phillips & Prabhala (2014), checked; a proxy from similarity scores, since we keep no word vectors.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `TXT_bus` weights at *M* and *M*−12.
- **Construction:** `fl_i` = the mean, over *i*'s top-10 peers at *M*, of `sim_ij(M) − sim_ij(M−12)`; where *j* was outside the stored 60 at *M*−12, use that month's 60th weight (an upper bound). Subtract the cross-sectional median. Score = `−fl_i`.
- **Variants:** top 5; `TNIC` score changes year on year.
- **Predictions:** negative and weak. Doubt it if the sign differs between sub-periods.
- **Closest known factor / old idea:** none. Also a conditioner (LE88).
- **Priority:** C.

#### LE66 · `crowded_market_premium` — many close substitutes
- **Thesis:** Firms with many close substitutes earn lower profits and bear more competitive risk; concentrated industries have earned lower returns, so crowded ones earn a premium. Against that, firms with unique products command higher valuations and may be the quality winners.
- **Origin:** Hou & Robinson (2006), from memory; Hoberg & Phillips on product uniqueness (checked; working paper).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `TXT_bus` (60 stored weights); `mcap`.
- **Construction:** `ts_i` = the sum of *i*'s 60 stored `TXT_bus` similarities. Score = `⊥(ln mcap, SIC2)` of `z(ts_i)`.
- **Variants:** `conc_i` of LE35 with a negative sign; the count of `TNIC` peers.
- **Predictions:** crowded firms positive over the long run, with a weak prior. Doubt it if the sign is negative in both sub-periods; it then stays as a conditioner.
- **Closest known factor / old idea:** profitability; `dx_moat_persistence` (0.36).
- **Priority:** C.

#### LE67 · `text_industry_long_reversal` — long-run reversal at product-market level
- **Thesis:** After three years of high returns in a product market, capital has flowed in and capacity has been built. Long-run reversal should be sharper on text industries than on SIC industries.
- **Origin:** adapted from De Bondt & Thaler (1985) and Hoberg & Phillips (2010), both from memory.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `TXT_bus`; `e` to `d`.
- **Construction:** Score = `−⊥(C_{252:1008}(e_i), IND over the same window)` of `PM_G(C_{252:1008}(e))`, `G` = top-20 `TXT_bus`.
- **Variants:** `C_{252:756}`; `TNIC`; an SIC3 benchmark.
- **Predictions:** positive, slow and weak. Doubt it if the stock's own long-run reversal absorbs it.
- **Closest known factor / old idea:** long-term reversal, value.
- **Priority:** B.

#### LE68 · `product_market_boom_bust` — high returns and many entrants
- **Thesis:** High valuations with heavy entry in a competitive product market are followed by a bust. Without financing data, the boom is the peers' two-year return and the entry is the growth in the number of firms that resemble this one.
- **Origin:** adapted from Hoberg & Phillips (2010), from memory.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `TXT_bus` snapshots; `e`.
- **Construction:** `boom_i = PM_G(C_504(e))`, `G` = top-20 `TXT_bus`. `entry_i = (|IN_i[M]| − |IN_i[M−24]|) / (|IN_i[M−24]| + 5)` (`IN` as in LE64). Score = `−rank(boom_i) × rank(entry_i)`, ranks in 0 to 1.
- **Variants:** a 252-session boom; newly listed entrants only; fragmented markets only (low `q_i`).
- **Predictions:** negative where both are high. Doubt it if momentum dominates for the full 12 months.
- **Closest known factor / old idea:** long-term reversal, issuance (which needs other data).
- **Priority:** B.

#### LE69 · `young_firm_inherits_peer_mom` — a new listing borrows its peers' momentum
- **Thesis:** A recently listed stock has no 12-month return, so momentum models ignore it. Its text peers' momentum is the best available measure of the trend in its business.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TXT_bus`; `e`; the number of valid sessions since the first bar.
- **Construction:** `YOUNGF_i` = 1 with fewer than 252 valid sessions and a 10-K in the text graph. Score = `PM_TXT_bus(C_{21:252}(e))`, top 10, for `YOUNGF` names; NaN for others.
- **Variants:** all names, as the contrast; `C_126`.
- **Predictions:** positive and stronger than for seasoned names. Perhaps 50-100 names. Doubt it if new-listing effects swamp it.
- **Closest known factor / old idea:** industry momentum; the price cluster's PA43 (young stocks against seasoned peers, a reversal).
- **Priority:** C.

#### LE70 · `text_industry_reversal_1m` — monthly reversal inside the text industry
- **Thesis:** Monthly reversal is stronger within industries: an industry-adjusted loser is more likely a liquidity loser. A finer product-market adjustment should isolate it better, and news days shouldn't be faded.
- **Origin:** adapted from Hameed & Mian (2015) and Da, Liu & Schaumburg (2014), both from memory.
- **Type · horizon:** reversal · weeks
- **Inputs:** `TXT_bus`; `e`, `JUMP` to `d`.
- **Construction:** `e*` = `e` with the stock's own `JUMP` days set to 0. Score = `−(C_21(e*_i) − PM_TXT_bus(C_21(e))) / (σ_i·√21)`, top 10.
- **Variants:** 10 sessions; without the jump mask; adjusted by `SIC3` or by the `COMP_MUT` basket.
- **Predictions:** positive; better with the mask; above the SIC2-adjusted version. Doubt it if SIC2 does as well.
- **Closest known factor / old idea:** short-term reversal; `rx_sim_txt_rev10_o3` (1.52).
- **Priority:** B.

---

## D. Fundamental-similarity peers

The old library ran fundamental twins as one-to-five-day spread reversals (`rx_fund_rev1_*`, 1.21-1.66), reversal-plus-momentum mixes (`rx_fund_revmom_*`, 1.58-1.73) and 12-1 peer momentum (0.49-0.87). About 73% of fundamental neighbours sit in another SIC2, so these links are invisible by construction. Open ground: events travelling along them, which feature set carries which news, and the long-run gap between twins.

#### LE71 · `debt_twin_contagion` — a crash in a firm with the same debt structure
- **Thesis:** Firms with the same leverage, debt maturity and liquidity face the same refinancing conditions. When one crashes on heavy volume, lenders and investors reprice its twins; because the twins are in other industries, the repricing is slow.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `FUND_debt` (rebuilt every 21 sessions from fundamentals known then); `J` to `d`.
- **Construction:**
  1. `G = FUND_debt`, scope `out`, `k` = 25, restricted to pairs where both firms are in the top third of the `lev` feature.
  2. `S_i = Σ_{τ<10} κ_10(τ)·PM_G(min(J[d−τ], 0))`.
  3. Score = `⊥(OWN_10)` of `S_i` (zero or negative).
- **Variants:** all jumps; all leverage levels; scope `all`; horizons 5, 21; the same on `FUND_ops` as a placebo for the financing channel.
- **Predictions:** negative jumps spread to twins; stronger for levered names and when market volatility is high. Doubt it if the `FUND_ops` placebo does as well.
- **Closest known factor / old idea:** leverage and distress factors; `rx_fund_rev1_style` (1.66) faded twin spreads, where this follows a twin's crash.
- **Priority:** B.

#### LE72 · `ops_twin_jump_spill` — news about a business model
- **Thesis:** News about firms that share characteristics, not an industry, predicts returns. With prices only: a jump in an operating twin (the same margins, growth and capital intensity in another industry) is news about the economics of that kind of business.
- **Origin:** adapted from Müller (2019), checked; he uses earnings surprises of similar-style firms.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `FUND_ops`; `J` to `d`.
- **Construction:** `G = FUND_ops`, scope `out`, `k` = 25. `S_i = Σ_{τ<10} κ_10(τ)·PM_G(J[d−τ])`. Score = `⊥(OWN_10)` of `S_i`.
- **Variants:** horizons 5, 21; `k` = 10 or 50; `FUND_all`.
- **Predictions:** positive and modest; stronger in tier `S`. Doubt it if zero.
- **Closest known factor / old idea:** `rx_fund_revmom_k25` (1.59), `rx_fund_pmom12_1_k50` (0.57). Event-based and out of industry.
- **Priority:** B.

#### LE73 · `fund_twin_catchup_out` — catching up with out-of-industry twins
- **Thesis:** A firm's fundamental twins in other industries react to the same shifts in what investors will pay for a profile (growth, leverage, margins). Liquid twins move first; nobody watches the cross-industry link.
- **Origin:** new construction on the old graph.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `FUND_all`; `e` to `d`.
- **Construction:** as LE2 with `c_i[s] = PM_G(e)[s]`, `G = FUND_all`, scope `out`, `k` = 25: regressors `L1 … L4`, pooled matched-lag regression by tier, score = the fitted value.
- **Variants:** fixed weights; only twins with `adv ≥ 4·adv_i`; `FUND_np`; `[1530]`.
- **Predictions:** positive, weaker than text peers. Much of a twin basket's return is style-factor return, which the style neutralisation removes; what is left is the test. Doubt it if nothing is left.
- **Closest known factor / old idea:** `rx_fund_revmom_fm` (1.58), `rx_fund_rev2_k50` (1.28).
- **Priority:** B.

#### LE74 · `fund_twin_long_gap` — the same fundamentals, a very different three years
- **Thesis:** Two firms with the same non-price fundamentals should be worth similar multiples. A large multi-year return gap between a firm and its fundamental twins is a valuation gap, measured without choosing a valuation ratio.
- **Origin:** new, in the spirit of Bhojraj & Lee (2002) and Bartram & Grinblatt (2018), both from memory.
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `FUND_np` (no size, no book-to-market); `e` to `d`.
- **Construction:** `G = FUND_np`, scope `all`, `k` = 25, as of `d` (similar now, priced differently). `gap_i = C_{21:756}(e_i) − PM_G(C_{21:756}(e))`. Score = `−⊥(MOM)` of `gap_i / (σ_i·√735)`.
- **Variants:** `C_{21:504}`, `C_{21:1260}`; scope `in`; `k` = 10.
- **Predictions:** positive (firms behind their twins out-perform), slowly; a high value exposure. It must add to plain long-term reversal. Doubt it if that absorbs it.
- **Closest known factor / old idea:** value, long-term reversal. A full version with valuation ratios needs the fundamentals card (cross-source).
- **Priority:** B.

#### LE75 · `macro_twin_delayed_response` — the same macro sensitivities, a slower stock
- **Thesis:** Firms with the same sensitivities to rates, credit spreads, oil and the dollar respond to the same macro news. The most liquid respond first.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `MACRO` (betas over the 252 sessions before each rebuild); `e`, `adv` to `d`.
- **Construction:** leaders = `MACRO` peers (`k` = 25) with `adv ≥ 4·adv_i`. Score = `⊥(OWN_5)` of `PM_leaders(e)[d] + 0.5·PM_leaders(C_{1:5}(e))`.
- **Variants:** `[1530]`; scope `out`; all peers.
- **Predictions:** positive in tier `S`. Doubt it if nothing is left beyond market and industry lag betas.
- **Closest known factor / old idea:** `rx_stat_lagbeta_mkt` (0.61), `rx_fund_pmom12_1_fm` (0.85).
- **Priority:** C.

#### LE76 · `fund_twin_mom_intermediate` — twin momentum, recent against intermediate
- **Thesis:** Momentum of characteristic peers was weak in the old tests, each run at one lookback. Own-stock momentum is carried more by returns of 7-12 months ago than by recent ones; if twin momentum is the same phenomenon, it should share that shape.
- **Origin:** adapted from Novy-Marx (2012), from memory.
- **Type · horizon:** momentum · 3-12 months
- **Inputs:** `FUND_all`; `e` to `d`.
- **Construction:** `G = FUND_all`, scope `out`, `k` = 25. Scores: (a) `PM_G(C_{126:252}(e))`, `⊥(own C_{126:252}, IND)`; (b) `PM_G(C_{21:126}(e))`, `⊥(own C_{21:126}, IND)`.
- **Variants:** scope `all`; `k` = 50.
- **Predictions:** (a) at least as strong as (b). Doubt it if neither survives the own-momentum control.
- **Closest known factor / old idea:** `rx_fund_pmom12_1_k50` (0.57), `rx_fund_pmom126_k25` (0.67).
- **Priority:** C.

---

## E. Across economic graphs

#### LE77 · `econ_consensus` — every kind of economic peer says the same thing
- **Thesis:** When a firm's customers, competitors, text peers and partners have all moved the same way, the news is about its business and not about one graph's noise. The graphs overlap little, so agreement is informative.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `VC`, `COMP_SYM`, `TXT_bus`, `TXT_rd`, `PART`; `e` to `d`.
- **Construction:**
  1. For each `G_k` in (`VC`, `COMP_SYM[hub]`, top-10 `TXT_bus[out2]`, `TECHONLY` of LE49, `PURE` of LE18): `z_k` = the cross-sectional z-score of `PM_Gk(C_21(e)) [ctl]`.
  2. `n_i` = the number of graphs with a value; at least 2.
  3. Score = `(Σ_k z_k / √n_i) × |Σ_k sign(z_k)| / n_i`.
- **Variants:** without the agreement factor; window 63; at least 3 graphs.
- **Predictions:** positive, with a higher information coefficient than any single graph. Doubt it if the agreement factor adds nothing.
- **Closest known factor / old idea:** `rx_supply_prop1d_combo` (1.39), a one-day rank mean.
- **Priority:** B.

#### LE78 · `vertical_minus_horizontal` — customers strong, rivals weak
- **Thesis:** If a firm's customers are doing well while its direct rivals do poorly, demand is fine and the rivals' trouble is their own: share is moving to the firm. Customers weak and rivals strong is the worst case.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `VC`, `COMP_SYM`; `e` to `d`.
- **Construction:** `V_i = z(PM_VC(C_63(e)))`, `H_i = z(PM_COMP_SYM[hub](C_63(e)))`, firms with both. Score = `⊥(OWN_63, IND_63, MOM)` of `V_i − H_i·1{V_i > 0}`.
- **Variants:** plain `V_i − H_i`; window 21.
- **Predictions:** `V` positive; `−H` positive only when `V > 0`. This conflicts with LE33 (rivals' returns positive), and the conflict is the test. Doubt it if `H` is positive whatever `V` is.
- **Closest known factor / old idea:** LE1, LE33.
- **Priority:** C.

#### LE79 · `econ_graph_diffusion` — news two and three links away
- **Thesis:** News spreads over the whole economic network, not along one link. A short random walk over the combined graph gives each stock the return its neighbourhood implies.
- **Origin:** new. The old two-hop idea was negative (−0.13); the price cluster's PA73 does this on a statistical graph.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `VC`, `VC^T`, `COMP_SYM`, `TXT_bus`, `PURE`; `e` to `d`.
- **Construction:**
  1. `W` = the row-normalised union of the five graphs (top-10 `TXT_bus`; weights normalised per source within each kind; kinds equally weighted), no self-links.
  2. `D = 0.5·W + 0.25·W² + 0.125·W³`.
  3. Score = `⊥(OWN_10, IND_10, W·C_10(e))` of `D·C_10(e)`: only what hops two and three add.
- **Variants:** windows 5, 21; without the one-hop control.
- **Predictions:** a small positive increment. Doubt it if negative, as the old two-hop result was.
- **Closest known factor / old idea:** `dx_two_hop_peers` (−0.13).
- **Priority:** C.

#### LE80 · `link_type_horizon_ladder` — each link read at its own speed
- **Thesis:** Different links carry different news at different speeds. Named rivals and close text peers are watched: days. Customers and partners in other industries: weeks to a month. Risk-factor and technology peers: months. A composite that reads each graph at its own horizon should beat one that reads all at the same horizon, and the measured ordering of decay tests the slow-diffusion story.
- **Origin:** new; the brief's question.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** the graphs below; `e` to `d`.
- **Construction:** components, each `PM_G(C_w(e)) [ctl]`, z-scored: top-10 `TXT_bus` at `w` = 3; `COMP_SYM[hub]` at 5; `VC` at 21; `PURE` at 21; `RISKONLY` (LE48) at 42; `TECHONLY` (LE49) at 126. Score = the mean over the available components. Contrast: every component at `w` = 21.
- **Variants:** horizons halved; horizons doubled.
- **Predictions:** decay half-lives ordered as listed; the ladder above the flat composite. Doubt it if the ordering is flat or reversed.
- **Closest known factor / old idea:** `rx_sim_txt_mom_combo` (1.26).
- **Priority:** B.

---

## Conditioners

These are not expected to predict returns alone. Each block says which signals it should strengthen or weaken. They are inputs to the later machine-learning model.

#### LE81 · `link_visibility` — how hidden a stock's economic peers are
- **Thesis:** Slow diffusion needs links investors don't see. A stock whose economic peers are mostly in other industries, never co-mentioned and uncorrelated should show stronger peer lead-lag and momentum.
- **Origin:** new, from Hoberg & Phillips (2018), checked.
- **Type · horizon:** conditioner
- **Inputs:** the edge pool of LE55; `NEWS`; `ρ`; SIC3.
- **Construction:** over *i*'s pooled economic edges, the weight share of peers that are `HIDDEN` by the three screens of LE45. Value in 0 to 1; NaN with no edges.
- **Variants:** each screen alone; per graph kind.
- **Conditions:** strengthens peer momentum and catch-up (LE1, LE33, LE45, LE46); weakens peer-spread reversal (LE43, LE54), since hidden peers are poor hedges.
- **Closest known factor / old idea:** none.
- **Priority:** A.

#### LE82 · `econ_degree_isolation` — how many economic links a stock has, and of what kinds
- **Thesis:** A well-connected stock gets information first and is priced against many comparables. An isolated one has no peer signal and may be mispriced for longer on its own news.
- **Origin:** new.
- **Type · horizon:** conditioner
- **Inputs:** every economic graph.
- **Construction:** (a) a flag per kind (`C10`, `SC`, `VC^T`, `PART`, `COMP`, `COMP^T`, `TNIC`, `TXT_bus`); (b) `ln(1 + number of distinct peers across kinds)`; (c) `ISOLATED` = 1 with no `TNIC` peer and a top `TXT_bus` similarity below the 10th percentile.
- **Variants:** in-degree and out-degree separately.
- **Conditions:** high degree: faster adjustment, so weaker lead-lag onto the stock and a stronger role as leader. `ISOLATED`: stronger own-news drift and weaker relative value (signals from other clusters).
- **Closest known factor / old idea:** size, analyst coverage.
- **Priority:** B.

#### LE83 · `complexity_span` — how many industries a firm's business touches
- **Thesis:** A firm spread over several industries is harder to analyse, and all its news is absorbed more slowly.
- **Origin:** Cohen & Lou (2012), checked.
- **Type · horizon:** conditioner
- **Inputs:** `π_i` from LE51; the return-based own-industry weight `own_w` of the card's pseudo-conglomerates.
- **Construction:** (a) `cx_i = 1 − π_i[a0]`; (b) the entropy `−Σ_a π_i[a]·ln π_i[a]`; (c) `1 − own_w`.
- **Variants:** SIC3 in place of SIC2.
- **Conditions:** strengthens every slow-diffusion signal (peer momentum, drift after own events in other clusters); weakens fast reversal, since complicated firms have poor hedges.
- **Closest known factor / old idea:** `rx_sim_pc_other126`.
- **Priority:** A.

#### LE84 · `customer_dependence` — concentration of the customer base
- **Thesis:** The more revenue rests on a few named customers, the more those customers' news matters, and the more event risk the stock carries.
- **Origin:** Patatoukas (2012), from memory.
- **Type · horizon:** conditioner
- **Inputs:** `C10` `percent`; `VC`.
- **Construction:** `D_i` (total disclosed dependence), `CC_i` of LE23, and the largest `dep_ij`.
- **Variants:** matched customers only.
- **Conditions:** strengthens LE1-LE10; raises tail risk in own-reversal signals (a customer's news looks like an unexplained move in the supplier).
- **Closest known factor / old idea:** LE23.
- **Priority:** B.

#### LE85 · `link_freshness` — how old the document behind the links is
- **Thesis:** Links come from annual filings. A graph read from a 14-month-old 10-K describes last year's business.
- **Origin:** new.
- **Type · horizon:** conditioner
- **Inputs:** `known` of the firm's latest 10-K; the TNIC vintage in use.
- **Construction:** (a) calendar days since the `known` of *i*'s latest 10-K; (b) the weight-averaged age of the filings behind *i*'s `VC` and `COMP` edges; (c) months since the usable TNIC year ended (6 to 18).
- **Variants:** a flag for the 21 sessions after a new 10-K.
- **Conditions:** fresh: stronger link signals of every kind; the first weeks after a new 10-K are when graph-change events (LE19, LE20, LE38, LE62) are live. Stale: weaker.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE86 · `peer_dispersion` — do the peers agree with each other?
- **Thesis:** A peer mean built from peers that moved in opposite directions is a weak statement about the group.
- **Origin:** new.
- **Type · horizon:** conditioner
- **Inputs:** top-10 `TXT_bus` (or any graph); `e`.
- **Construction:** the weighted cross-sectional standard deviation of `C_w(e_j)/(σ_j·√w)` over *i*'s peers, `w` = 5 and 21; and the share of peers with the same sign as the peer mean.
- **Variants:** per graph.
- **Conditions:** low dispersion strengthens peer momentum and catch-up; high dispersion weakens them, and weakens relative value (no common driver).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE87 · `peer_r2` — how tightly the stock trades with its economic peers
- **Thesis:** A stock that co-moves closely with its economic basket is arbitraged against it; one that doesn't is priced alone.
- **Origin:** new.
- **Type · horizon:** conditioner
- **Inputs:** the basket of LE43 or LE59; `e`.
- **Construction:** the R² of the 126-session regression of `e_i` on its basket return, to `d`. Also its change over 126 sessions.
- **Variants:** baskets from `VC`, `COMP_SYM`, `TXT_bus`.
- **Conditions:** high R² strengthens reversal against peers (LE43, LE54, LE70) and weakens multi-week drift; low R² does the reverse (LE55). A falling R² warns that a pair is breaking.
- **Closest known factor / old idea:** the price cluster's correlation-stability measures.
- **Priority:** A.

#### LE88 · `peer_set_instability` — a moving product market
- **Thesis:** Where peer sets change quickly, last year's comparables are the wrong ones, and spreads against them need not close.
- **Origin:** Hoberg, Phillips & Prabhala (2014), checked.
- **Type · horizon:** conditioner
- **Inputs:** `TXT_bus` snapshots 12 months apart.
- **Construction:** `1 − Jaccard` of *i*'s top-10 peers at *M* and *M*−12; `fl_i` of LE65; the 12-month change in the similarity of each of *i*'s pairs, averaged.
- **Variants:** top 20; `TNIC` year on year.
- **Conditions:** high: weakens relative value and pairs; strengthens momentum from newly acquired peers; raises the weight on LE62-LE64.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### LE89 · `named_centrality` — much-named firms as the leaders others follow
- **Thesis:** Firms that many filers name anywhere in their 10-Ks are the reference points of their markets. Their news is seen at once, and other firms' prices follow theirs.
- **Origin:** Eisdorfer, Froot, Ozik & Sadka (2022), checked; Scherbina & Schlusche (2020), checked (any firm can lead when it is at the centre of news).
- **Type · horizon:** conditioner
- **Inputs:** `ANY` in-degree; `mcap`.
- **Construction:** the residual of `ln(1 + in-degree in ANY)` on `ln mcap`.
- **Variants:** competition contexts only; cross-SIC2 namers only.
- **Conditions:** as a property of the peer, raises the weight its return should get in peer means; as a property of the stock, weakens lead-lag onto it.
- **Closest known factor / old idea:** `dx_competition_centrality` (0.61) as an alpha.
- **Priority:** B.

#### LE90 · `peer_event_density` — how much is happening around the stock
- **Thesis:** Investors have limited attention. When many linked firms jump at once, or the whole market is busy, each piece of news is processed more slowly.
- **Origin:** Hirshleifer, Lim & Teoh (2009), from memory.
- **Type · horizon:** conditioner
- **Inputs:** `JUMP`, `av` over *i*'s pooled economic peers and over `U`.
- **Construction:** (a) the weight share of *i*'s peers with a `JUMP` in the last 5 sessions; (b) the share of `U` with a `JUMP` on `d` (market-wide distraction); (c) the peer mean of `av` over 5 sessions without a price move (unsigned attention).
- **Variants:** per graph.
- **Conditions:** (b) high: slower diffusion, so stronger lead-lag and jump spillovers (LE5, LE35, LE71, LE72). (a) high: more peer information, but each item gets less attention; the sign is for the model to find.
- **Closest known factor / old idea:** earnings-season effects (cross-source).
- **Priority:** B.

#### LE91 · `relative_size_gap` — is the stock the follower in its group?
- **Thesis:** Small, illiquid firms follow large, liquid ones. The gap between a stock and its peers in size and liquidity says which way information flows.
- **Origin:** Lo & MacKinlay (1990) and Hou (2007, checked), the first from memory.
- **Type · horizon:** conditioner
- **Inputs:** `mcap`, `adv` of the stock and its peers.
- **Construction:** `ln(weighted median peer mcap / own mcap)` and the same for `adv`, per graph.
- **Variants:** the share of peers at least 5 times larger.
- **Conditions:** positive (peers bigger): strengthens lead-lag and momentum onto the stock. Negative: the stock is the leader; use its news for its peers.
- **Closest known factor / old idea:** size.
- **Priority:** B.

#### LE92 · `link_polarity` — reciprocal links and frenemies
- **Thesis:** Some pairs are both partners or customers and competitors. For them the sign of spillover is unclear. One-way links are less visible than mutual ones.
- **Origin:** new.
- **Type · horizon:** conditioner
- **Inputs:** `VC`, `PART`, `COMP_SYM`, `COMP_MUT`.
- **Construction:** (a) the share of *i*'s vertical and partner links that are also in `COMP_SYM` (frenemies); (b) the share of *i*'s `COMP` and `VC` links that are reciprocated.
- **Variants:** weighted by `dep` or sentence counts.
- **Conditions:** high (a): weakens propagation signals with an assumed positive sign. Low (b): hidden links, stronger momentum (LE16).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### LE93 · `link_match_quality` — how sure we are that the link is real
- **Thesis:** Text-matched links carry false positives (a common word read as a company). A signal built on uncertain links should count for less.
- **Origin:** new; specific to how this data is made.
- **Type · horizon:** conditioner
- **Inputs:** `C10` `rule` and `score`; the alias kind behind text mentions (full name, short form or ticker); mention counts (`n_comp`, number of filings); `single`; `pit` for SIC edges.
- **Construction:** per stock, the weight share of its edges that are high-confidence: `rule = exact`; a full-name alias; named in at least 2 filings or 2 sentences; `single` sentences.
- **Variants:** per graph.
- **Conditions:** scales every text-graph signal. Where quality is low, expect smaller effects, not opposite ones.
- **Closest known factor / old idea:** none.
- **Priority:** B.

---

## Cross-source ideas

These need a source outside this card. Each is one line for the cross-source agent.

1. **Customer earnings surprise to supplier** (earnings): the surprise and guidance of a major customer as a signal for its suppliers before they report; and whether the market over-weights an imprecise customer signal (Cheng & Eshleman 2014, from memory). The old `rx_event_eps_tnic3k25_42` (0.23) used text peers, not customers.
2. **Reporting order along the chain** (earnings calendar): suppliers that report after their customers should show less surprise drift than those that report before (Madsen 2017, from memory). The scheduled date makes the diffusion anticipated.
3. **Is a jump an earnings day?** (earnings calendar): split every `JUMP`-based thesis (LE5, LE9, LE35, LE36, LE71, LE72) into earnings-day and other jumps.
4. **Style-peer earnings surprises** (earnings, fundamentals): Müller's measure proper, on `FUND` graphs.
5. **Valuation gap against fundamental twins** (fundamentals): a peer-implied fair value from the `FUND_np` neighbours' multiples (Bartram & Grinblatt 2018), the complete form of LE74.
6. **Customer fundamentals as a supplier nowcast** (fundamentals): customers' capex growth, inventory build and cost-of-goods growth predicting the supplier's revenue; the supplier's receivables against a customer in distress (LE22).
7. **Rivals' margins** (fundamentals): a named rival's margin compression as a warning for the firm; conditioning LE20 on the supplier's own revenue growth to tell a lost customer from an outgrown one.
8. **Attention conditioners** (analyst actions, institutional holdings, news): analyst coverage, institutional ownership and news counts as the measure of who is slow (Menzly & Ozbas 2010). Every block here predicts "stronger in thinly followed names" and uses tier `S` as the only proxy.
9. **Shared-analyst links as the benchmark** (analyst actions): Ali & Hirshleifer (2020, checked) claim shared coverage subsumes the customer, industry, technology and conglomerate spillovers. Test whether LE1, LE45 and LE49 survive on pairs with no shared analyst.
10. **A proper deal mask** (8-K, news): replace `PIN` with announced deals; and rivals of targets by link type (old `dx_rival_deal_spillover`, 0.14).
11. **Fresh links from 8-Ks and news** (filings, news): material contracts (Item 1.01) and press releases name a customer or partner months before the 10-K does; LE19 dated at the first public mention.
12. **Reading the sentence** (filing text, LLM scores): classify each mention sentence (sole source, loss of customer, new contract, share of revenue, litigation between the two) for the sign and size of the link. A snippet is already stored.
13. **True segment conglomerates** (XBRL segments): Cohen-Lou weights from reported segment revenue, against the text weights of LE51.
14. **Patent technology links** (alternative data): Lee et al.'s patent-class proximity, against the `TXT_rd` proxy in LE49.
15. **Government as the customer** (government contracts): agencies are dropped from the customer graph; contract awards make the government a customer with dated orders.
16. **Insiders and short sellers at linked firms** (insider trades, short selling): insider buying at a major customer, or rising short interest in a firm's sole-source supplier, as early news along the link. The old `dx_peer_short_flow` was negative (−0.11) on unspecific peers.
17. **Macro regime for debt twins** (macro): LE71 conditioned on credit-spread widening.

## For the other links agent (LK-C)

Ideas that came up here and belong to the co-attention and co-movement focus:

- **Correlation without an economic link reverts** (the mirror of LE55): pairs in the top correlation ranks with no edge in any economic graph are flow co-movement; fade their divergences faster and trust them less as momentum peers.
- **News co-mention as the visibility screen**: LE45 uses `news_bz` only as a filter. The mirror, co-mentioned pairs with no economic link (list articles, "stocks to watch"), should show attention spillover that reverts.
- **Sympathy moves with common holders**: LE36 fades sympathy moves in loosely linked names; the same day's move in names that share only holders with the jumper is the ownership version.
- **Style-twin flow reversal**: fundamental and style twins co-move through style flows (`rx_fund_rev1_style`, 1.66). I treated fundamental twins as an information link; the flow reading belongs with ownership.
- **Lead-lag direction learned from prices, restricted to economic links**: does a link make the price-learned leader-follower relation stronger than the same pair found on returns alone? (The brief's question.)
- **Agreement between economic and holder peers**: LE77 combines economic graphs only. Economic peers saying up while holder peers say down is the brief's "disagreement as information".

## Open questions and data we lack

**Unclear or missing on the card**
- **15:30 prices.** The card and the price card don't say whether the close-to-15:30 return is available to this cluster. Every one-day thesis depends on it (`[1530]`).
- **Fields in the mention tables.** The card describes the snapshots, not the mention rows. `rx_supply/resolved.parquet` holds `section`, `form_type`, `single`, `pct` and `snippet`; `rx_comp/mentions.parquet` holds `ctx`, `n_comp`, `n_all`. LE6, LE9, LE15, LE29 and all the graph-change events depend on them. The keyword that triggered a mention isn't stored; LE9 and LE29 recover "sole source" from the snippet, which may cut it off.
- **The percent in `pct` sentences** is a flag, not a number. Parsing it would give dependence weights for text links, not only for the 10% list.
- **Unmatched customers.** LE23 needs every disclosed customer, including governments and unmatched names, from `major_customers.parquet`; the card lists only the matched edges.
- **The text graphs start in December 2009** (`_sim_build.FIRST_MONTH`), which the card doesn't say. LE62-LE68 lose their first one to two years.
- **Hindsight in cleaning.** The alias blacklists were written by reading the most frequent matches over the whole history, and the common-word filter counts capitalisation over all scanned years. This is hindsight in identities, as the card says, but it also shapes which links exist early on.
- **Which documents changed.** LE62 needs the month in which each firm's document in the text graph changed; `docs.parquet` in the `rx_sim` cache has it, the card doesn't mention it.
- **The brief's table** labels `rx_supply_comptext_sprev1` as "text-based (TNIC) peer momentum"; by its name and the code it is a one-day spread reversal against competitors named in the supply-chain scan. `dx_two_hop_peers` has no graph listed.

**Data that would make this cluster more useful**
- **Revenue shares for all links**: a vendor supply-chain file, or the parse above. Without it most vertical edges have a guessed weight.
- **Private and foreign counterparties.** Many major customers and suppliers aren't US-listed; their news can't travel in our graphs.
- **Input-output tables** (BEA) as a check on the text-built industry flows of LE13 and for upstreamness (LE24).
- **Reported segments**, for true conglomerate weights.
- **Analyst coverage and shared-analyst pairs, point in time**, to measure attention directly and to benchmark every spillover here.
- **A deal list**, so that links to pending targets can be dropped properly.
- **First-vintage TNIC files**, to know what users of that library held on each date (LE47).
- **Text coverage for ranks 1,001-2,000.** Until the filing-text table is extended, the small half, where every prediction here is strongest, has almost no text links, and its firms appear only as names in larger firms' filings.

## Second-pass record: what was merged or removed

First pass: 134 theses. The 41 below don't appear as their own blocks.

**Merged into another thesis as a variant (28)**
1. Partner momentum by size asymmetry → LE18.
2. Supplier-to-customer momentum at 1-3 months → LE8.
3. Cross-industry-only customer momentum → `[x]` in LE1.
4. Customer links from sentences that state a percentage → LE1.
5. Only customers' heavy-volume moves lead → LE2.
6. Supplier over-reaction to a customer's jump → LE4 (the gap is two-sided).
7. Deepening links (more filings naming the pair) → LE17.
8. A newly named alliance partner → LE19.
9. Bargaining power of a dominant customer → LE23.
10. Cross-industry rival momentum at 1-3 months → LE33.
11. Momentum from firms named outside a competition context → LE33 (`ANY`), LE36.
12. Rising number of sentences about one rival → LE38.
13. Count of competition references as a level → LE39.
14. Reversal on mutual against one-way competitor pairs → LE43.
15. Text-peer return minus SIC-peer return → LE45 with `[ctl]`.
16. Fixed-industry (FIC) peers → dropped as a block: the data ends in 2017; `TNIC` variants cover it.
17. The largest text peers lead → LE53.
18. Pairs both linked and correlated → LE54.
19. Returns of this year's new TNIC peers → LE63.
20. A pair's similarity score converging → LE88.
21. Operating against debt twins, as one thesis → LE71 and LE72.
22. Style-twin spread reversal → for LK-C; the old `rx_fund_rev1_style` covers it.
23. One generic "peer jump spillover" over every graph → split by mechanism into LE5, LE35, LE71, LE72.
24. Peers' move net of their own reversal → LE46.
25. A customer's volume shock without a price move → LE90.
26. Dispersion among a supplier's customers → LE86.
27. Rising volatility at linked firms → LE90, and the price-risk agent.
28. Price-learned lead-lag inside economic links → for LK-C.

**Removed (13)**
29. Own momentum split into a peer-common and an idiosyncratic part: industry momentum and residual momentum, both known factors.
30. One-day own-minus-peer spread reversal on customer, competitor and text graphs: exact repeats of `rx_supply_*_sprev1`, `rx_comp_spread_1d`, `rx_sim_txt_rev1_vs`.
31. 12-1 peer momentum on `COMP`, `COMP_SYM` and `ANY`, unchanged: exact repeats of `rx_comp_*_mom_12_1`.
32. Customer earnings surprises → cross-source (1).
33. Valuation gap against fundamental twins → cross-source (5).
34. Style-based earnings-surprise spillover → cross-source (4).
35. Geographic neighbours (Parsons, Sabbatucci & Titman 2020, from memory): no headquarters data on the card.
36. Conglomerates from reported segments: no segment data on the card → cross-source (13).
37. Shared-analyst links: another card → cross-source (9).
38. Rivals of acquisition targets: needs deal data; the old result was 0.14.
39. Peers' return skewness as a lottery signal: no story that involves the link.
40. A broken link followed by falling correlation: no prediction distinct from LE20 and LE87.
41. The same-close peer return as a contemporaneous signal: it uses the close it trades at; replaced by the plain and `[1530]` timing throughout.
