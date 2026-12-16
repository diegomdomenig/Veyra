# Alpha ideas: company links, co-attention and co-movement (LK-C)

*Ideation agent LK-C, prefix `LC`. Written 2026-12-16, before any data was seen, as if at the end of 2023. Inputs: the shared instructions, the company-links data card and brief, and the research code for exact fields and for what the old link alphas did (`src/veyra/research/relations.py`, `src/veyra/links/news.py`, `alphas/rx/_news_build.py`, `_own_build.py`, `_stat_build.py`, and the old `rx/news.py`, `rx/own.py`, `rx/stat.py`). No returns were analysed and no results were read other than the old results in the brief.*

**Focus.** News co-mentions, common 13F ownership and shared 5% blockholders, price-learned graphs used as a benchmark or filter, and combinations of graphs. The economic graphs (customers, competitors, text similarity) belong to LK-E; they appear here only as the reference against which attention and flow links are measured.

**First pass:** 130 theses. **Second pass:** 95 survive (77 alphas and 18 conditioners); 35 were removed, merged or handed to another agent, listed with reasons in the last section.

**Paper references.** *Checked* means I found the paper's record or abstract by web search on 2026-12-16 (I did not read full texts). *From memory* means I did not look it up.

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Lead-lag (propagation) | 17 | 11 | 0 | 0 | 28 |
| Relative value | 3 | 7 | 1 | 1 | 12 |
| Reversal | 3 | 4 | 2 | 2 | 11 |
| Event-driven | 3 | 8 | 3 | 0 | 14 |
| Momentum | 0 | 0 | 8 | 1 | 9 |
| Risk premium | 0 | 0 | 0 | 3 | 3 |
| **Alphas** | **26** | **30** | **14** | **7** | **77** |
| Conditioners | | | | | 18 |

Alphas by priority: 15 A, 37 B, 25 C. Conditioners: 8 A, 9 B, 1 C. By graph family: news co-mentions LC1-LC25, holder-portfolio pressure LC26-LC42, ownership structure LC43-LC50, blockholders LC51-LC57, price-learned graphs as benchmark and filter LC58-LC65, combined graphs LC66-LC77.

The data supports short horizons best: links carry other stocks' returns, and returns are fast. The few 3-12-month theses rest on slow features of the graphs themselves (theme saturation, flow persistence, ownership structure).

## Shared definitions

Every block below uses these. They are written so that an implementer needs nothing else.

**Timing.**
- `d` is the last completed session when the score is computed. For a score computed at 15:30 on day *t* and traded into the close of *t*, `d = t−1`. All windows end at `d` unless a block says otherwise.
- **The old one-day link results used the same close for signal and trade** (`rx_news_*`, `rx_own_press_peer1*`, `rx_stat_lagbeta_*`). On bars to `d` they skip a session. Every fast block therefore has three timings:
  - `[D]`: inputs end at `d`. The default.
  - `[ON]`: adds the overnight return of day *t* (previous close to open, known from 09:30).
  - `[1530]`: adds the return from the close of `d` to the 15:30 snapshot on *t*, for peers and for the stock itself.
- A regression that produces a forecast is fitted with the lag it is used with ("matched lags"): under `[D]`, regressors end two sessions before the return they predict.
- A graph is used on session *t* only if its `known` is on or before *t*. Never `period`.

**Returns and volume.**
- `x = ln(1 + ret)`; NaN where the bar is missing or `ret_suspect`. `x_on`, `x_id`: the same from `r_on`, `r_id`.
- `mkt`: equal-weighted mean of `x` over `U`. `β_i`: 252-session slope of `x_i` on `mkt` (at least 126 observations), shrunk as 0.7·β + 0.3.
- `e = x − β·mkt`: the market-residual return. `e_on`, `e_id`: the same for the overnight and intraday parts, with `mkt_on` and `mkt_id`.
- `a = e − ind`, where `ind_i` is the equal-weighted mean of `e` over the other `U` members of *i*'s `sic2` (0 if fewer than 5). The industry-relative return.
- `e^pca`: the 15-factor statistical residual of `rx/_stat_build.pca_resid`.
- `σ_i`: 63-session standard deviation of `e_i` (at least 40 observations). `σ_on`: the same for `e_on`.
- `u = clip(e / σ, −5, 5)`: the standardised residual return. Peer averages use `u` so that volatile peers don't dominate.
- `S_w(v)`: the sum of *v* over the *w* sessions ending at `d`. "12-1" means `S_252(e) − S_21(e)`.
- `dv`: dollar volume. `adv`: 63-session median of `dv`. `av = ln(dv / adv)`: abnormal volume.
- `mc`: point-in-time market cap.

**Sets.**
- `U`: `primary & member` on `d`. All cross-sectional operations run over `U`.
- Tier `L`: universe rank 1-1,000 at the last formation. Tier `S`: rank 1,001-2,000. Every block should be reported by tier.

**Peer operators.**
- `PM[G](v)_i = Σ_j w_ij·v_j / Σ_j w_ij`, over *i*'s peers *j* in graph `G` that are in `U`, have a finite `v_j`, have a different `cik` and are not `DEAL`-flagged (`relations.peer_mean`). After normalising, no peer's weight may exceed 0.35 (cap and renormalise once). NaN if fewer than 3 such peers, unless a block gives another minimum.
- `orth(v | c1, c2, …)`: the per-session cross-sectional OLS residual of *v* on the listed controls over `U` (`relations.cs_resid`).
- **Catch-up form.** Most propagation scores are `orth(PM[G](v_j) | v_i)`: the peers' move with the stock's own move over the same window taken out. This is what separates propagation from own reversal.
- **Missing peers.** A stock with no usable peers gets score 0 after the cross-section is standardised (it sits mid-book). Each block is also reported on covered names only, with the number of names covered per day.

**Controls every result must beat** (`relations.controls`): own reversal over 1, 5 and 21 sessions, own 12-1 momentum, and SIC2 momentum over 1 and 12 months. Report each score raw and after `orth` on these.

**Graphs.** All are frozen between rebuilds.
- `NEWS`: the old default research graph. `_news_build.edges(months=24, measure="w", max_tickers=3, keep=25)`, top 10 per stock. Built at each month end from Benzinga articles by their `known` session, usable from the next session, dropped after 45 days.
  - `NEWS12`: 12 months. `NEWShl`: 24 months with a 6-month half-life. `NEWSpmi`: 12 months, up to 5 tickers, at least 2 articles, weight = PMI. `NEWSx`: all co-mention peers, same-SIC2 pairs dropped, then top 10.
  - The stored `news_bz` table (12 months, up to 5 tickers, top 100, with `n_articles`, `pmi` and `share`) is used where a block needs `share` or a wide candidate set.
  - Benzinga coverage dips in 2018-2021. Report news blocks for 2012-2017, 2018-2021 and 2022-2023 separately. `news_massive` may be unioned in from 2022 as a variant only.
- `CM`: the article × ticker table behind the graph (`clean/benzinga/news_tickers.parquet`: `id`, `security_id`, `known`, `n_tickers`). `cm_ij(d)` = Σ of 1/(n−1) over articles known on session `d` that name both *i* and *j* with 2 ≤ n ≤ 5. `nc_i(d)`: articles naming *i* known on `d` (`_news_build.news_counts`). `nc1_i(d)`: the same for single-ticker articles. A Benzinga article published before 15:30 ET is known that session, otherwise the next. Blocks that use `CM` day by day overlap with the news agent's territory and say so.
- `PRESS[c]`: the holder-portfolio matrix `A_ij = Σ_f (V_fi / MC_i)(V_fj / AUM_f)` over filers of class `c` (`_own_build.Quarter.mat("press", c)`; classes `active`, `all`, `passive`, `hiturn`, `loturn`, `conc`, `diffuse`). Default class `active`. A quarter's matrix applies from its snapshot (the 2nd session after the 45-day deadline) until the next, at most 130 sessions. `PM[PRESS]` uses every positive entry unless a top-*k* is given. Suffix `x` zeroes same-SIC2 pairs.
- **Holder-level quantities** (same cache: `positions.parquet`, `filers.parquet`). For filer *f* in the usable quarter:
  - `V_fi`: reported value; `AUM_f`: the filer's reported total; `w_fj = V_fj / AUM_f`; `o_fi = V_fi / MC_i`; `npos`, `hhi`, `turnover`.
  - `R_f(d) = Σ_j w_fj·x_j(d) / Σ_j w_fj − mkt(d)`, over the filer's positions that are `U` members with data: the holder's market-relative return at frozen quarter-end weights. `R_f^{−i}` leaves stock *i* out. Only filers with at least 10 member positions.
  - `HP_i(v) = Σ_f o_fi·v_f^{−i} / Σ_f o_fi`: the ownership-weighted mean of a holder-level variable over *i*'s holders, each computed without *i*.
- `FCAP[c]`, `COS[c]`, `NCOM[c]`: Antón-Polk connectedness, ownership-vector cosine and common-holder count, same classes and timing. These graphs are nearly complete, so always cut to the top 20 per stock unless stated. The stored `own13f` is `FCAP[active]`, top 100; drop edges with `mcap_proxy` true as a variant.
- `BLOCK`: shared 5% blockholders, `_own_build.stake_edges` (month end, known the next session, holders with 2-100 live blocks, a block live if its latest filing is at least 5% and at most 400 days old). `BLOCK_D` and `BLOCK_G` restrict to schedule 13D or 13G. Minimum peers for `PM[BLOCK]` is 1; report coverage.
- `CORR`: each stock's 10 most correlated members on `e` over 252 sessions, rebuilt every 21 sessions (`relations.corr_graph`). `ρ_ij` is that correlation for any pair.
- `LL`: follower → leader edges from `corr(e^pca_i(s), e^pca_j(s−1))` over 252 sessions (`_stat_build.leadlag_graph`).
- **Reference graphs from LK-E's territory**, used here as benchmarks:
  - `SIC3`: stored `sic` edges with `level ≥ 3`; where a top-10 is needed, the 10 with the highest `tie`.
  - `TNIC`: stored `tnic3`, top 10 unless stated, `shared_text` edges dropped. `SIM`: the monthly 10-K similarity graph `bus` (no July lag); a variant wherever `TNIC` appears.
  - `COMP`: competitors named in 10-Ks, `sym`. `TP`: all trading partners from filing text.
  - `ECON(i)`: the set of *j* that share *i*'s SIC2, or are in *i*'s `TNIC` top 20, `SIM` top 60, `COMP` or `TP`.
- `K_ij`: the number of kinds that link the pair, among {`SIC3`, `TNIC` top 20, stored `news_bz` top 100, `COMP`, `TP`, `own13f` top 20, `BLOCK`}. The multiplex count.

**Price-derived events.**
- `SHOCK_j(d)`: `|e_j(d)| > 3·σ_j` and `dv_j(d) > 2·adv_j`. Signed by `e`.
- `VSHOCK_j(d)`: `dv_j(d) > 3·adv_j` and `|e_j(d)| < σ_j`. Heavy volume without a price move.
- `near_j(d) = logp_j(d) − max(logp_j over the last 252 sessions)`: at most 0; 0 at a 52-week high.
- `DEAL` (looks like a pending takeover): in the last 250 sessions the stock had a day with `x ≥ 0.15` and `dv ≥ 3·adv`, and its 10-session volatility has since stayed below 0.35 times its 126-session volatility before that day. The flag lifts when 10-session volatility exceeds 0.7 times the earlier level. A flagged stock is dropped as a peer and scores NaN as a target. Without a deal calendar this is the best available guard; the noise that remains is accepted.
- `[exJ]`: a variant for every reversal and relative-value block. The stock's score is NaN for 5 sessions after its own `SHOCK`.

**Hindsight.** The 13F CUSIP map and the name and gvkey dictionaries behind the reference graphs identify firms with full-history hindsight; no value or date does. Benzinga ticker lists are each article's latest version.

**Output.** High score = expected to outperform. The final score is winsorised across `U` at ± 3 robust standard deviations. The evaluation applies the neutralisation.

**Fixed vocabulary** for "Type · horizon": types are *lead-lag*, *relative value*, *reversal*, *event-driven*, *momentum*, *risk premium*, *conditioner*; horizons are *days* (1-5 sessions), *weeks* (1-4 weeks), *1-3 months*, *3-12 months*.

---

## A. News co-mention links

The old library found a one-day effect on this graph (fading the own-minus-peer spread 1.55-1.91; following the peers' one-day move about 1.0-1.1) and no one-month momentum (peers' 21-day moves revert weakly, 0.53-0.73). The theses here ask what part of that is news and what part attention, whether it survives a session's delay, which edges carry it, and what the graph says at longer horizons.

#### LC1 · `news_catchup_news_split` — follow peers that had news, not peers that merely moved
- **Thesis:** A co-mentioned peer's move on a day it had an article is information that may concern the stock. A peer's move with no article is mostly flow or noise. The stock should catch up with the first and not with the second.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `NEWS` (known the session after each month end); `nc_j(d)` by article `known` session; `e`, `σ` to `d`.
- **Construction:**
  1. `N_j(d) = 1` if `nc_j(d) ≥ 1`, else 0.
  2. `P_news = PM[NEWS](u_j(d)·N_j(d))` and `P_quiet = PM[NEWS](u_j(d)·(1 − N_j(d)))`. Peers on the other side contribute 0; the denominator is all peers with data.
  3. Score = `orth(P_news | u_i(d), P_quiet)`.
  4. Report `orth(P_quiet | u_i(d))` beside it as the placebo.
- **Variants:** (a) as above; (b) count only articles with at most 3 tickers; (c) only on days the stock has no article itself (`nc_i(d) = 0`); (d) `[1530]`: peers' articles known on *t* and their return from the close of `d` to 15:30, against the stock's own; (e) windows of 1, 3 and 5 sessions. Expect (c) with (d) strongest.
- **Predictions:** positive, over 1-3 sessions. The news part should carry at least twice the placebo's effect per unit. Stronger in tier `S` and for stocks with few articles of their own. Doubt it if the placebo predicts as well: then the link carries co-movement, not news.
- **Closest known factor / old idea:** `rx_news_peer1` (1.01), `rx_news_peer1_big` (1.08). `rx_news_rev1_nonews` conditions on the stock's own news; this conditions on the peer's.
- **Priority:** A. It answers the brief's first question directly and costs one extra mask.

#### LC2 · `news_peer_lag_profile` — the catch-up measured lag by lag
- **Thesis:** The old one-day catch-up was traded at the close it was measured on. Whether it is diffusion that lasts several sessions, or same-day co-movement that is gone by the next close, decides if the family is tradable at 15:30.
- **Origin:** new construction of `rx_news_peer1`; lag structure as in Hou (2007) (from memory).
- **Type · horizon:** lead-lag · days
- **Inputs:** `NEWS`; `e`, `σ` to `d`.
- **Construction:**
  1. `P_k(d) = PM[NEWS](u_j(d−k+1))` for *k* = 1…5; `O_k(d) = u_i(d−k+1)`.
  2. Fixed-weight score = `orth(Σ_k 0.5^(k−1)·P_k | Σ_k 0.5^(k−1)·O_k)`.
  3. Fitted score: each session, average over the trailing 252 sessions the cross-sectional regressions of `u_i(s)` on `P_1…P_5` and `O_1…O_5` measured at `s−2` (matched lags), with a small ridge penalty. Score = `Σ_k b_k·P_k(d)`.
- **Variants:** (a) fixed weights with half-life 1, 2 or 4 sessions; (b) fitted; (c) on `NEWShl`, so recent co-mentions weigh more; (d) `[1530]`, adding a *k* = 0 term: the peers' return from the close of `d` to 15:30 less the stock's own; (e) union with `news_massive` from 2022. Expect (d) strongest by a wide margin and (b) the most informative.
- **Predictions:** positive. Coefficients positive and falling for *k* ≤ 3 in tier `S`; only *k* = 0 and 1 in tier `L`. Doubt the whole one-day family if every `[D]` version is flat and only (d) works: then the effect is intraday co-movement and belongs to the intraday track.
- **Closest known factor / old idea:** `rx_news_peer1`, `rx_news_rev1_ewm2` (1.55). New: the skipped session, a fitted lag profile, a recency-weighted graph.
- **Priority:** A. The result tells us how to read every other one-day link signal.

#### LC3 · `news_peer_overnight_lead` — peers gapped overnight, the stock has not followed by 15:30
- **Thesis:** News breaks overnight. The firm named in the story gaps at the open; firms usually written about with it adjust through the day as investors work out the read-across. In small names part of that is still to come at 15:30.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `x_on` of day *t* (known 09:30); the 15:30 snapshot return; `NEWS`; `σ_on`, `σ` to `d`.
- **Construction:**
  1. `g_j = clip(e_on_j(t) / σ_on_j, −5, 5)`.
  2. `P = PM[NEWS](g_j)`.
  3. `h_i` = the stock's residual return from the close of `d` to 15:30 on *t*, over `σ_i`.
  4. Score = `orth(P | h_i)`. The `[ON]`-only version uses `orth(P | g_i)`.
- **Variants:** (a) as above; (b) only peers with `|g_j| > 2`; (c) only peers with an article known on *t*; (d) `NEWSx`; (e) weights = `share` from the stored table.
- **Predictions:** positive for 15:30 to the close and the next session. Stronger in `S` and when the stock has no article on *t*. Doubt it if the sign is negative: then stocks over-follow their peers' gaps in the morning.
- **Closest known factor / old idea:** `rx_news_peer1`. New: same-day overnight information from peers, set against the stock's own progress by 15:30.
- **Priority:** B. Depends on the 15:30 snapshot; the cleanest use of the timing we actually trade.

#### LC4 · `news_new_edge_catchup` — moves cross a newly formed link more slowly
- **Thesis:** A pair first written about together in the last few months is a link the market has only begun to see. Peer lists and pair books don't contain it yet, so returns cross it later than they cross a pair co-mentioned for years.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** monthly pair counts (`_news_build.monthly_pairs(5)`), by article `known` month, usable the session after a month end; `e`, `σ`.
- **Construction:**
  1. At month end *m*, for each pair: `n_recent` = co-mention articles in the last 6 months; `n_old` = articles in months 7-36 before *m*.
  2. New edge: `n_recent ≥ 2` and `n_old = 0`. Old edge: `n_old ≥ 3` and `n_recent ≥ 1`.
  3. `G_new`: each stock's new edges, weight `n_recent`, at most 10. `G_old` likewise. Minimum peers 1.
  4. Score = `orth(PM[G_new](S_5(u_j)) | S_5(u_i))`. The same on `G_old` is the contrast.
- **Variants:** (a) windows of 1, 5 and 10 sessions; (b) new edges across SIC2 only; (c) new edges from articles with at most 3 tickers; (d) without the `DEAL` guard, to see how much is deal noise. Expect (b) at 5 sessions.
- **Predictions:** positive, and larger per unit of peer return than on `G_old`. Coverage will be thin, perhaps 100-300 names a day. Doubt it if `G_old` is at least as strong, or if the effect goes with the `DEAL` guard on.
- **Closest known factor / old idea:** `rx_news_peer1`. New: the age of the link.
- **Priority:** B. New co-mentions are often deals, so the guard matters; otherwise a clean test of "hard-to-see links are slow".

#### LC5 · `news_stable_pair_sscore` — weekly reversion against long-standing media partners
- **Thesis:** Pairs the press has put together for years are pairs investors trade against each other. A stock's deviation from such partners is a relative-value gap that closes over one to three weeks, beyond its own one-day reversal.
- **Origin:** new; s-score from Avellaneda & Lee (2010) (from memory).
- **Type · horizon:** relative value · weeks
- **Inputs:** stored `news_bz` snapshots (`known`); `e` to `d`.
- **Construction:**
  1. Stable edge: the pair is in the source's stored top 100 in at least 30 of the last 36 monthly snapshots, with `n_articles ≥ 6` in the latest. Keep each stock's 5 heaviest stable edges. Minimum peers 2.
  2. `b_i = PM[stable](e_j)`, daily.
  3. `h = relations.hedged_residual(e_i, b_i, window=126)`.
  4. `s = relations.ou_sscore(h, window=60, max_halflife=15)`. Score = `−s`; NaN without a valid fit.
- **Variants:** (a) as above; (b) `−S_10(h) / (σ_h·√10)`, no OU fit; (c) stable edges across SIC2 only; (d) `[exJ]`; (e) 20 of the last 24 snapshots. Expect (a) with (d).
- **Predictions:** positive over 5-15 sessions. Stronger in `L`, where pairs traders work. It should keep at least half its information coefficient after the 5- and 21-session reversal controls. Doubt it if it is more than 0.8 correlated with `pca_s` and adds nothing.
- **Closest known factor / old idea:** `rx_news_rev1` (one day), `rx_stat_pcpeer_ou` (0.94). New: pairs defined by persistent co-coverage, at a weekly horizon.
- **Priority:** B. Extends the cluster's strongest one-day idea to a slower, cheaper horizon.

#### LC6 · `news_duo_substitutes_rv` — head-to-head pairs: the quarter's laggard catches up
- **Thesis:** Articles naming exactly two tickers are mostly comparisons. Readers treat the two as substitutes and rotate towards the one that has lagged, so relative performance over a quarter partly reverses.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `links.news.article_pairs(max_tickers=2)` aggregated over the trailing 24 months at month ends, usable the next session; `e`.
- **Construction:**
  1. Duo graph: pairs with at least 3 two-ticker articles in 24 months; each stock's top 3 partners by count. Minimum peers 1.
  2. `gap = Σ e_i − PM[duo](Σ e_j)`, both summed over sessions `d−67…d−5`.
  3. Score = `orth(−gap / (σ_i·√63) | own 12-1 momentum)`.
- **Variants:** (a) formation of 21, 63 or 126 sessions; (b) same-SIC2 duos only; (c) without the 5-session skip. Expect 63.
- **Predictions:** weakly positive over 1-3 months, more in `L` and in same-industry duos. If the sign is reliably negative, winners keep winning among substitutes; report it then as momentum. Doubt it if the sign flips across formation windows.
- **Closest known factor / old idea:** industry-relative reversal. Nothing old on duo pairs.
- **Priority:** C. A guess about how readers use comparison pieces.

#### LC7 · `news_specific_vs_hub` — specific partners carry news, hubs carry the market
- **Thesis:** A mega-cap is co-mentioned with everyone, so the link says little. A high-PMI partner is specific to the stock. Specific partners' moves should hold stock-relevant news; hub partners' moves are sector news already in the price.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** stored `news_bz` with `pmi`, `n_articles`, `rank` (`known`); `e`, `σ`.
- **Construction:**
  1. Hub: a firm whose in-degree (number of sources that rank it in their top 10) is above the 95th percentile in that period.
  2. `G_spec`: the source's non-hub peers with `n_articles ≥ 2` and `pmi` at or above the source's median edge `pmi`; top 10 by `pmi`. `G_hub`: its hub peers.
  3. Score = `orth(PM[G_spec](u_j(d)) | u_i(d))`. The same on `G_hub` is the contrast (minimum peers 1).
- **Variants:** (a) windows of 1, 3 and 5 sessions; (b) weights `pmi` or `share`; (c) hub cut at the 90th or 99th percentile.
- **Predictions:** positive, and larger per unit on `G_spec` than on `G_hub`. Doubt it if the hub part is stronger: that would be a sector lag beta, which is LC65's subject.
- **Closest known factor / old idea:** `rx_news_rev1_pmi` (1.82, a spread on a PMI graph). New: propagation, and the hub split.
- **Priority:** B. Hubs are the brief's named pitfall; this measures whether they hurt or help.

#### LC8 · `news_asym_share_lead` — the firm a stock is framed by leads it
- **Thesis:** If *j* takes a large share of *i*'s co-mentions while *i* takes a small share of *j*'s, the press explains *i* by reference to *j*. Information runs from the reference firm to the dependent one.
- **Origin:** new; direction tests in the spirit of Scherbina & Schlusche (2015/2016), "Economic linkages inferred from news stories" (checked).
- **Type · horizon:** lead-lag · days
- **Inputs:** stored `news_bz` `share` (`known`); `e`, `σ`; for variants `nc`, `mc`, `adv`.
- **Construction:**
  1. `asym_ij = share_ij − share_ji`, with `share_ji = 0` when the reverse edge is not in the stored top 100.
  2. Leaders of *i*: edges with `asym_ij > 0.05`, weight `asym_ij`, at most 5. Minimum peers 1.
  3. Score = `orth(PM[leaders](S_w(u_j)) | S_w(u_i))`, *w* = 1.
  4. Placebo: the same from each stock's dependants (edges with `asym_ij < −0.05`).
- **Variants:** (a) *w* = 1, 3, 5; (b) direction by article count instead: 12-month `nc_j > 3·nc_i`; (c) by size: `mc_j > 5·mc_i`; (d) by `adv`; (e) leaders in another SIC2 only. Expect (a) at *w* = 3 with (e).
- **Predictions:** positive; stronger for followers in tier `S`; placebo near zero. Scherbina and Schlusche report that information also flows from small to large, so a non-zero placebo is not fatal, but leader and placebo should differ. Doubt it if they are equal.
- **Closest known factor / old idea:** `rx_news_peer1`; big-leads-small within industries. New: a direction read from the co-mention shares.
- **Priority:** A. A directed version of the graph has not been tried and the data for it is already stored.

#### LC9 · `news_consensus_catchup` — peers that all moved the same way
- **Thesis:** One peer moving is that peer's news. All of a stock's peers moving together is a shared shock the stock will not escape.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `NEWS`; `e`, `σ`.
- **Construction:**
  1. Over the stock's `NEWS` peers with data: `m = PM[NEWS](u_j(d))`; `agree = |Σ_j w_ij·u_j| / Σ_j w_ij·|u_j|`, between 0 and 1.
  2. Score = `orth(m·agree | u_i(d))`.
- **Variants:** (a) windows of 1, 3 and 5 sessions; (b) threshold form: *m* when at least 80% of peers share its sign, else 0; (c) `NEWSx`.
- **Predictions:** positive, with a higher information coefficient per unit than plain `PM`. Doubt it if `agree` adds nothing over the plain peer mean.
- **Closest known factor / old idea:** `rx_news_peer1`. Adds the peers' agreement.
- **Priority:** B. Cheap and robust to one noisy peer.

#### LC10 · `news_peer_gap_hold` — a peer's gap that held is news; one that faded was not
- **Thesis:** A peer that gaps at the open and holds the gap through the day has had real news. One whose gap faded had an overreaction. Only the first should pull co-mentioned stocks along.
- **Origin:** new.
- **Type · horizon:** event-driven · days
- **Inputs:** `x_on`, `x_id` of session `d`; `NEWS`; `σ_on`, `σ`.
- **Construction:**
  1. Peer gap on `d`: `|e_on_j(d)| > 2·σ_on_j`.
  2. Hold: `e_id_j(d)` has the gap's sign, or `|e_id_j(d)| < 0.5·|e_on_j(d)|`. Fade: the intraday residual reversed more than half the gap.
  3. `H_j(d) = clip(e_on_j / σ_on_j, −5, 5)` on hold days, else 0. `F_j(d)` likewise on fade days.
  4. `EV_i = Σ_{k=0..2} PM[NEWS](H_j(d−k))`, non-events counting as 0.
  5. Score = `orth(EV_i | S_3(u_i))`.
- **Variants:** (a) accumulation over 1, 3 or 5 sessions; (b) `[1530]`: day-*t* gaps that have held to 15:30; (c) the fade events as a separate leg; (d) `NEWSx`. Expect (b).
- **Predictions:** positive for hold events; zero or negative for fade events. Most names score 0 on most days. Doubt it if both kinds of gap have the same effect.
- **Closest known factor / old idea:** `rx_event_shock_newsbz_1` (0.54), `rx_news_peer1_big` (1.08). New: gap-and-hold as the test of whether the peer's move was information.
- **Priority:** B. The old shock spillover was weak; this is the most plausible reason why.

#### LC11 · `news_passenger_rev` — a sympathy move borrowed from a named peer reverts
- **Thesis:** When an article about a peer's big move also names the stock, readers trade the stock on the peer's story. With no article of its own, the passenger's sympathetic move is attention, and it reverts.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** `CM` rows by `known` session with `n_tickers`; `nc1`; `e`, `σ` to `d`. Overlaps with the news agent.
- **Construction:**
  1. Stock *i* is a passenger on `d` if an article known on `d` with 2-5 tickers names *i* and some *j* with `|u_j(d)| > 2` and `|u_j(d)| > |u_i(d)|`, and *i* has no single-ticker article known on `d` or `d−1`.
  2. `symp_i = u_i(d)` if it has the sign of `u_j(d)` (the largest such *j*), else 0.
  3. Score = `−symp_i` on passenger days, 0 otherwise.
- **Variants:** (a) held 1, 3 or 5 sessions with weights 1, 0.6, 0.4, 0.3, 0.2; (b) only when `av_i(d) > ln 1.5`; (c) positive sympathy only; (d) passengers in another SIC2 than *j*; (e) `[1530]` with articles known on *t*. Expect (d).
- **Predictions:** positive over 1-5 sessions. Stronger for positive sympathy, in `S`, and across industries. It must beat plain reversal on the same days: compare with `−u_i(d)` for non-passengers with equal `|u_i|`. Doubt it if it doesn't.
- **Closest known factor / old idea:** `rx_news_rev1_nonews` (1.91), `dx_rev_material_mask` (2.41). New: the day's move is identified as borrowed from a named peer, with no language model.
- **Priority:** A. The old library's best results were reversal on days without material own news; this is a structural way to find such days.

#### LC12 · `news_peer_shock_attn_fade` — attention spilling from extreme movers
- **Thesis:** Extreme movers top the screens, and investors looking at them also look at the names usually mentioned alongside. Attention brings net retail buying whatever the sign of the peer's move (Barber & Odean 2008), leaving a small overpricing that decays over weeks.
- **Origin:** adapted from Kumar, Ruenzi & Ungeheuer, "Daily winners and losers" (checked), moved from the mover itself to its media neighbours.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `NEWS`; `SHOCK` flags, `e`, `σ`, `av` to `d`.
- **Construction:**
  1. `A_i(d) = PM[NEWS](1[SHOCK_j(d), either sign])`.
  2. `att_i = Σ_{k=0..4} A_i(d−k)`.
  3. Score = `−orth(att_i | S_5(|u_i|), S_5(av_i), S_5(u_i))`.
- **Variants:** (a) as above; (b) rank-list form: a peer counts if it is among the day's 40 highest or 40 lowest `x` in `U`; (c) accumulation over 5, 10 or 21 sessions; (d) up-shocks and down-shocks separately; (e) only when the stock's own `S_5(av) > 0`. Expect (b) over 10 sessions.
- **Predictions:** the stock underperforms after its peers' shocks of either sign, over 1-4 weeks. Stronger in `S`, at low prices and where the average trade is small (`dv / trades`). Doubt it if the effect takes the sign of the peer's shock: then it is information, and LC10 covers it.
- **Closest known factor / old idea:** the idiosyncratic-volatility and attention effects on the stock itself; `rx_event_shock_newsbz_1`. New: a sign-free spillover of attention.
- **Priority:** B. The sign-free prediction separates attention from information cleanly.

#### LC13 · `news_peer_volume_spill` — visibility borrowed from heavily traded neighbours
- **Thesis:** A stock becomes more visible when its media neighbours trade heavily. Visibility widens the investor base and lifts the price over the following weeks, as with the stock's own volume shocks (Gervais, Kaniel & Mingelgrin 2001, from memory).
- **Origin:** adapted from the high-volume return premium.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `NEWS`; `av`, `e`, `σ` to `d`.
- **Construction:**
  1. `V5_j` = mean of `av_j` over 5 sessions, clipped to [−2, 3].
  2. Score = `orth(PM[NEWS](V5_j) | V5_i, S_5(u_i), PM[NEWS](S_5(u_j)))`.
- **Variants:** (a) as above; (b) the share of peers with a `VSHOCK` in the last 5 sessions; (c) 21-session volume; (d) `NEWSx`; (e) on `PRESS[active]` top 20.
- **Predictions:** positive over 1-4 weeks, stronger in `S`. This is volume without a price move, where LC12 is about extreme price moves, so the two can both hold. Doubt it if the sign is negative; then fold it into LC12.
- **Closest known factor / old idea:** the stock's own high-volume premium. The old note that "peer attention adds nothing beyond the name's own news count" used article counts, not volume.
- **Priority:** C. The old attention result argues against it.

#### LC14 · `peer_distraction_drift` — a move made while the neighbours were busy continues
- **Thesis:** Investors who follow a group have limited attention. When several of a stock's media neighbours are having extreme days, a move in the stock gets less scrutiny and is under-reacted to, so it continues.
- **Origin:** adapted from Hirshleifer, Lim & Teoh (2009), "Driven to distraction" (from memory), from earnings days to a stock's own neighbourhood.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `NEWS`; `SHOCK`, `VSHOCK`, `e`, `σ` to `d`.
- **Construction:**
  1. `D_i(d)` = number of the stock's `NEWS` peers with a `SHOCK` of the opposite sign to `u_i(d)`, or a `VSHOCK`, on `d`. Same-sign shocks are shared news, not distraction, and are left out.
  2. `D̃_i(d) = D_i(d) −` its cross-sectional mean over `U` that day.
  3. `m_i(d) = u_i(d)` if `|u_i(d)| > 1.5`, else 0.
  4. Score = `Σ_{k=0..4} 0.7^k·m_i(d−k)·D̃_i(d−k)`.
- **Variants:** (a) as above; (b) the number of shocks in all of `U` as an added control; (c) decay over 5, 10 or 21 sessions; (d) all peer shocks, same sign included.
- **Predictions:** positive: continuation of moves made on busy-neighbour days, relative to reversal of moves made on quiet-neighbour days. Stronger in `S`. Doubt it if continuation appears only in (d): then it is shared-news drift.
- **Closest known factor / old idea:** distraction and post-earnings drift. Nothing old.
- **Priority:** B. Uses the graph to say whose attention is taken, which market-wide distraction measures can't.

#### LC15 · `news_hot_group_fade` — joint moves made during a burst of co-coverage revert
- **Thesis:** When co-mentions inside a group surge and the group moves together, part of the common move is the narrative. After the burst the shared move comes back. This may be what the old weak 21-day peer reversal was picking up.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `CM` daily pair weights; `NEWS`; `a` to `d`.
- **Construction:**
  1. `heat_i(d) = Σ_j cm_ij` over the last 21 sessions and *j* in `NEWS(i)`, divided by (its average per 21 sessions over the previous 252 sessions + 0.5).
  2. `O = S_21(a_i)`, `G = PM[NEWS](S_21(a_j))`. `common_i = 0.5·(O + G)` if they share a sign, else 0.
  3. Score = `−common_i·min(heat_i, 4) / 4`, set to 0 where `heat_i < 1.5`.
- **Variants:** (a) heat cut at 1.5, 2 or 3; (b) windows of 10, 21 or 42 sessions; (c) the last session skipped; (d) `NEWSx`; (e) the group taken as the theme cluster of LC19. Expect 21 sessions with (c).
- **Predictions:** positive over 2-6 weeks; joint moves in cold groups don't revert. Stronger for joint up-moves. Doubt it if hot and cold groups behave alike.
- **Closest known factor / old idea:** `rx_news_peerrev21` (0.53), `rx_news_peerrev21_skip1` (0.73). New: conditions on a coverage burst and on the stock having moved with its group.
- **Priority:** B. Turns a weak old result into a conditional one with a stated mechanism.

#### LC16 · `news_group_volume_share` — a jump in the stock's share of its media group's trading
- **Thesis:** Within a group investors watch together, a sudden rise in one member's share of the trading is attention shifting to it. Without a catalyst of its own, the day's move is an overshoot.
- **Origin:** adapted from PX-A's PA47 (statistical clusters) to an attention-defined group.
- **Type · horizon:** reversal · days
- **Inputs:** `NEWS`; `dv`, `e`, `σ`, `nc` to `d`.
- **Construction:**
  1. Group = the stock and its `NEWS` peers. `vs_i(d) = dv_i / Σ_group dv`.
  2. `z` = today's `ln vs_i` less its 63-session mean, over its 63-session standard deviation.
  3. Score = `−u_i(d)·max(z − 1.5, 0)`, held 3 sessions with weights 1, 0.6, 0.3.
- **Variants:** (a) as above; (b) only when `nc_i(d) = 0`; (c) the 5-session share; (d) sign-free: `−max(z − 1.5, 0)`.
- **Predictions:** positive over 1-5 sessions, stronger in (b). Doubt it if it is no more than one-day reversal scaled by own volume.
- **Closest known factor / old idea:** PA47 `volume_share_shock_rel`; report the correlation with it.
- **Priority:** C. Likely close to PA47.

#### LC17 · `news_xind_peer_mom` — momentum of co-mentioned firms in other industries
- **Thesis:** A co-mentioned firm in another industry is tied to the stock by something SIC doesn't show: a customer, a technology, a theme. Few investors follow both, so its 6-12-month return leads the stock's, as it does for firms sharing analysts.
- **Origin:** adapted from Ali & Hirshleifer (2020), "Shared analyst coverage" (checked), and Scherbina & Schlusche (checked).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `NEWSx` (`known`); `e` to `d`.
- **Construction:**
  1. `M = PM[NEWSx](S_252(e_j) − S_21(e_j))`.
  2. Score = `orth(M | own 12-1, SIC2 12-1, PM[TNIC](12-1))`.
- **Variants:** (a) 12-1; (b) 6-1; (c) `S_21` alone, where the old result predicts a negative sign; (d) PMI weights; (e) all `NEWS` peers.
- **Predictions:** positive for 12-1 over 1-3 months, stronger in `S`. Burt & Hrdlicka (2021, checked) warn that linked-firm momentum can be shared momentum; if it goes once own momentum is controlled, that is what it was. Doubt it if 12-1 is negative.
- **Closest known factor / old idea:** industry momentum; `rx_news_peerrev21` (one month, the other sign); `rx_comp_*_mom_12_1` (1.03-1.13) on competitor graphs.
- **Priority:** B. Long-window momentum was never tried on this graph.

#### LC18 · `news_peer_52wh` — the co-attention group near its 52-week highs
- **Thesis:** Investors anchor on the 52-week high and under-react to good news near it. When the firms a stock is watched with all sit near their highs, the group's good news is under-priced group-wide, and the stock shares the drift.
- **Origin:** adapted from George & Hwang (2004) and the industry version of Hong, Jordan & Liu (2015) (both from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `NEWS`; `near` to `d`.
- **Construction:** Score = `orth(PM[NEWS](near_j) | near_i, SIC2 mean of near, own 12-1)`.
- **Variants:** (a) `NEWS`; (b) `NEWSx`; (c) `PRESS[active]` top 20; (d) the share of peers that set a 52-week high in the last 21 sessions.
- **Predictions:** positive over 1-3 months. Doubt it if LC17 subsumes it.
- **Closest known factor / old idea:** the 52-week-high effect and its industry version. Adds co-attention and co-holding peers.
- **Priority:** C. Probably a relative of peer momentum.

#### LC19 · `news_theme_mom` — momentum of media-defined themes
- **Thesis:** Communities of the co-mention graph are the market's working themes, and they cross SIC industries. Capital rotates between themes slowly, so theme returns continue for one to three months, most of all while the theme's coverage is still growing.
- **Origin:** new; industry momentum (Moskowitz & Grinblatt 1999, from memory) on a different grouping.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `NEWS12`-style edges before the top-10 cut (`keep=25`, pairs with at least 2 articles), known the session after a month end; monthly pair weights; `e`.
- **Construction:**
  1. Each month end: an undirected weighted graph of the pairs. Remove hubs (top 1% by degree) before clustering; they get no theme.
  2. Louvain communities, resolution 1.0, fixed seed. Split any community above 60 names once more; drop communities below 5.
  3. `th_i(w)` = the leave-one-out equal-weighted mean of `S_w(e_j)` over the stock's community.
  4. `growth_c` = the community's internal co-mention weight in the last 3 months, over one third of its weight in the 9 months before.
  5. Score = `orth(th_i(63) | S_63(e_i), SIC2 mean of S_63(e))`.
- **Variants:** (a) *w* = 21, 63, 126; (b) only communities with `growth_c > 1`; (c) only communities spanning at least 3 SIC2 codes; (d) no clustering: `PM` of `S_63(e_j)` over edges whose `share` rose against a year ago; (e) communities whose mean internal 60-session correlation also rose. Expect 63 with (b).
- **Predictions:** positive over 1-3 months, and additive to industry momentum where a community spans several industries. Doubt it if all the effect sits in single-industry communities.
- **Closest known factor / old idea:** industry momentum; PX-A's PA21 `emerging_theme_mom` (themes learned from prices). New: themes defined by co-coverage, and coverage growth as the stage of the theme.
- **Priority:** A. A grouping nobody else in the library has, at a horizon the cluster lacks.

#### LC20 · `news_theme_exhaustion` — a theme that has run far and filled the news
- **Thesis:** A theme that has both risen a lot and reached saturation coverage has little new attention left to draw. Narrative-driven valuations then fade over the following year.
- **Origin:** new.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** LC19 communities and monthly pair weights (`known`); `e`.
- **Construction:**
  1. `run_c` = equal-weighted `S_252(e)` over the community.
  2. `sat_c` = the community's share of all co-mention weight in the last 6 months, over its share in months 13-24 before.
  3. Rank both across communities to [0, 1]. Score = `−rank(run_c)·rank(sat_c)` if both ranks exceed 0.5, else 0. Every member gets its community's score.
- **Variants:** (a) run over 126 or 252 sessions; (b) weight members by their share of the theme's co-mentions; (c) communities spanning at least 2 SIC2 codes only.
- **Predictions:** hot, saturated themes underperform over 3-12 months. The sign is opposite to LC19 at short horizons, by design. Doubt it if it is no different from long-run industry reversal.
- **Closest known factor / old idea:** long-term reversal. Nothing old.
- **Priority:** C. Few independent themes in 12 years; a slow signal that is hard to prove.

#### LC21 · `news_bridge_lag` — firms the press places in two themes lag both
- **Thesis:** A firm that belongs to two or more themes is harder to analyse, like a conglomerate. Its price trails the blend of its themes' moves.
- **Origin:** adapted from Cohen & Lou (2012), "Complicated firms" (from memory), with media themes in place of segments.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** LC19 communities and pair weights (`known`); `e`, `σ`.
- **Construction:**
  1. `s_ic` = the share of the stock's co-mention weight that goes to members of community *c*.
  2. Bridge firm: `max_c s_ic < 0.7` and at least two communities with `s_ic ≥ 0.2`.
  3. `blend_i(w) = Σ_c s_ic·thret_c(w)`, with `thret_c(w)` the equal-weighted `S_w(u)` of community *c* without *i*.
  4. Score = `orth(blend_i(10) | S_10(u_i))` for bridge firms; 0 for others.
- **Variants:** (a) *w* = 5, 10, 21; (b) all firms, scaled by `1 − max_c s_ic`; (c) cap-weighted theme returns.
- **Predictions:** positive over 1-4 weeks, larger for bridge firms than for single-theme firms, and in `S`. Doubt it if single-theme firms show the same catch-up.
- **Closest known factor / old idea:** `rx_sim_pc_other126` (0.81), pseudo-conglomerates from price regressions. New: complexity defined by media categories.
- **Priority:** B. A second, independent way to find complicated firms.

#### LC22 · `news_first_megacap_comention` — a small firm's first appearance beside a giant
- **Thesis:** The first time a small firm appears in a focused article with a very large one, retail attention arrives at once. The first-day pop overshoots and fades over the next weeks.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `CM` by `known` session; `mc`; `e`, `σ`, `av`. Overlaps with the news agent.
- **Construction:**
  1. Event for *i* on `d`: an article known on `d` with at most 3 tickers names *i* and *j*, where *j* is in the top 100 of `U` by `mc`, `mc_j ≥ 20·mc_i`, and the pair has no co-mention in the previous 36 months.
  2. Require `u_i(d) > 1` and `av_i(d) > ln 2`. Drop the event if `x_i(d) ≥ 0.15` (it looks like a bid).
  3. Score = `−u_i(d)·(1 − k/10)` for *k* = 0…9 sessions after the event; 0 otherwise.
- **Variants:** (a) as above; (b) holds of 5, 10 or 21 sessions; (c) sign-free: −1 after any such event; (d) first-day falls, separately, where continuation is likelier.
- **Predictions:** the pop fades, mainly in `S`. A handful of events a day at most. Doubt it if pops continue: then it is news drift, which the news agent covers.
- **Closest known factor / old idea:** attention-driven overreaction. Nothing old.
- **Priority:** C. Sparse, and some pops are real contract wins.

#### LC23 · `news_degree_growth` — a widening circle of co-mentions lowers later returns
- **Thesis:** A stock with a growing number of distinct co-mention partners is entering more investors' consideration sets. Wider recognition lowers the required return (Merton 1987, from memory): the price rises while it happens and expected returns are lower afterwards.
- **Origin:** adapted from investor-recognition and media-coverage work (Fang & Peress 2009, from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** monthly pair counts and firm article counts by `known` month, usable the session after a month end; `mc`; `e`.
- **Construction:**
  1. `deg_i(m)` = number of distinct firms co-mentioned with *i* (articles with at most 5 tickers) in the 12 months to *m*.
  2. `g = ln(1 + deg_i(m)) − ln(1 + deg_i(m−12))`.
  3. Score = `−orth(g | change in ln(1 + own 12-month article count), ln mc, own 12-1)`.
- **Variants:** (a) growth over 6, 12 or 24 months; (b) the level: `−orth(ln(1 + deg) | ln(1 + article count), ln mc)`; (c) weighted degree.
- **Predictions:** growers underperform over 3-12 months; low-degree firms earn more given their article count. All comparisons are cross-sectional within a month, because Benzinga's coverage level shifts. Doubt it if the sign differs between 2012-2017 and 2022-2023.
- **Closest known factor / old idea:** the media-coverage premium, size. Different: breadth of co-attention with the article count held fixed.
- **Priority:** C. Slow, and close to what the news agent measures.

#### LC24 · `news_orphaned` — dropped from a theme that carries on without it
- **Thesis:** A stock that stops being mentioned with a group that is still written about together loses that group's investors. The lost attention shows as underperformance over the next months.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** LC19 communities at *m* and *m*−12, monthly pair weights (`known`).
- **Construction:**
  1. For the stock's community *c* of 12 months ago: `sh_then` = `s_ic` then; `sh_now` = the share of the stock's co-mention weight in the last 6 months that goes to those same members.
  2. The theme is alive if its members' mutual co-mention weight in the last 6 months is at least 0.75 times half its weight in the 12 months before.
  3. `orphan_i = max(sh_then − sh_now, 0)` if the theme is alive and `sh_then ≥ 0.4`, else 0.
  4. Score = `−orphan_i`.
- **Variants:** (a) only themes with positive `S_126` return; (b) a 6-month comparison.
- **Predictions:** orphans underperform over 1-3 months. Doubt it if they outperform: the selling may precede the loss of coverage.
- **Closest known factor / old idea:** none.
- **Priority:** C. Speculative; the timing of price against coverage is unknown.

#### LC25 · `news_recategorisation_convergence` — newly grouped with a different set of firms
- **Thesis:** When the press starts grouping a stock with a new set of firms, investors begin to value it like them. Its return gap to the new group over the past year partly closes over the next.
- **Origin:** new; style and category investing (Barberis & Shleifer 2003, from memory).
- **Type · horizon:** relative value · 3-12 months
- **Inputs:** `NEWS12` and stored `news_bz` snapshots (`known`); `e`.
- **Construction:**
  1. New peers `N_i(m)`: members of the stock's `NEWS12` top 10 at *m* that were in none of its stored top-100 lists from *m*−36 to *m*−12. Require at least 3 of them, holding at least 0.4 of the top-10 weight.
  2. `gap = PM[N](S_252(e_j)) − S_252(e_i)`.
  3. Score = `gap`, refreshed monthly and kept for at most 12 months from first detection; 0 for stocks without a new group.
- **Variants:** (a) 126 or 252 sessions; (b) new peers in another SIC2 only; (c) positive and negative gaps separately.
- **Predictions:** positive over 3-12 months, stronger for positive gaps. Doubt it if it is LC17 under another name: control for it.
- **Closest known factor / old idea:** peer momentum. New: restricted to a changed peer set.
- **Priority:** C. Few cases and a long horizon.

---

## B. Holder-portfolio pressure along 13F links

The old library's finding here: the co-holding graphs (`fcap`, `cos`, `ncom`) gave no reversal beyond the stock's own, but the holder-portfolio graph `press` carried propagation. A stock whose holders' other positions rose tends to rise next (`rx_own_press_peer21_orth` 1.70, `rx_own_press_rel_peer1` 1.45). Each was a single variant. The theses here rebuild the idea at the level of the holder, ask which holders and which states matter, and look for the reversal that flow pressure should leave behind.

All 13F inputs are known at the quarter's snapshot, 47-50 days after the quarter end, and are then 47 to about 140 days old while in use.

#### LC26 · `press_liq_scaled` — pressure measured in days of volume, not share of market cap
- **Thesis:** What a holder's trading does to a price depends on how many days of volume the holder owns, not on what fraction of the company. Re-weighting the holder-portfolio graph by days of volume should sharpen the strongest old ownership signal, most of all in small names.
- **Origin:** new construction of `rx_own_press_peer21_orth`.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** 13F positions and filer totals (snapshot); `adv` at the snapshot session; `e` to `d`.
- **Construction:**
  1. `L_ij = Σ_{f∈active} min(V_fi / ADV_i, 20)·(V_fj / AUM_f)`, with `ADV_i` the stock's `adv` on the snapshot session. Same-`cik` pairs zero.
  2. `P(w) = Σ_j L_ij·S_w(e_j) / Σ_j L_ij` over members with data.
  3. Score = `orth(P(21) | S_21(e_i), S_5(e_i), SIC2 mean of S_21(e))`.
- **Variants:** (a) *w* = 1, 5, 21; (b) each holder scaled by its expected remaining overlap, `(1 − turnover_f)^q`, with *q* the number of quarters since the period end (1 or 2); (c) `a` in place of `e`; (d) top 50 peers only; (e) `x` suffix, other industries only. Expect *w* = 21 with (b).
- **Predictions:** positive over 1-4 weeks. A higher information coefficient than the market-cap version in tier `S`, about the same in `L`. Doubt it if it is more than 0.95 correlated with the old signal and no better.
- **Closest known factor / old idea:** `rx_own_press_peer21_orth` (1.70), `rx_own_press_peer21` (1.02).
- **Priority:** A. A small, well-motivated change to the best old ownership idea, aimed at the half of the universe that is new.

#### LC27 · `holder_pnl_zscore` — each holder's return measured against its own volatility
- **Thesis:** Holders act on their own profit and loss. A 2% loss is routine for a volatile fund and an alarm for a quiet one. Standardising each holder's portfolio return by that holder's own history, then passing it to stocks by ownership, measures who is under pressure to trade.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** holder-level quantities (snapshot); `x`, `mkt` to `d`.
- **Construction:**
  1. For each active holder: `R_f(d)` as defined; `sd_f` = its 63-session standard deviation, with the current weights applied to past returns.
  2. `Z_f(w) = clip(S_w(R_f) / (sd_f·√w), −5, 5)`. For stock *i* use `Z_f^{−i}`: the same from `R_f^{−i}`.
  3. `HPZ_i(w) = Σ_f o_fi·Z_f^{−i}(w) / Σ_f o_fi`.
  4. Score = `orth(HPZ_i(5) | S_5(u_i), u_i(d))`.
- **Variants:** (a) *w* = 1, 5, 21; (b) `V_fi / ADV_i` in place of `o_fi`; (c) tails only: `Z_f` counted where `|Z_f| > 1.5`; (d) breadth instead of return: the share of the holder's AUM in names with a negative 5-session residual; (e) weights drifted with prices since the quarter end. Expect *w* = 5 with (c).
- **Predictions:** positive over days to two weeks. The tails matter more than the centre. Stronger for `hiturn` and `conc` holders. Doubt it if it is no better than the plain `PRESS` peer mean.
- **Closest known factor / old idea:** `rx_own_press_peer1_orth` (1.28). New: the holder is the unit, and its move is judged against its own norm.
- **Priority:** A. The mechanism behind the old result is holders trading; this measures the holder directly.

#### LC28 · `holder_drawdown_overhang` — stocks owned by funds deep under water
- **Thesis:** Funds well below their high-water mark face redemptions and tighter risk limits for months. Stocks held mainly by such funds carry a selling overhang that depresses returns for weeks and is repaid later.
- **Origin:** adapted from Coval & Stafford (2007), "Asset fire sales (and purchases)" (checked), with a drawdown proxy from frozen 13F weights in place of fund flows.
- **Type · horizon:** event-driven · weeks
- **Inputs:** holder-level quantities, chained across quarters at each snapshot; `x`, `mkt` to `d`.
- **Construction:**
  1. `I_f(d)` = the cumulative sum of `R_f`, using on each session the weights usable that session.
  2. `DD_f(d) = (I_f(d) − max of I_f over the last 126 sessions) / (sd_f·√63)`. At most 0.
  3. `OH_i = Σ_f o_fi·DD_f^{−i} / Σ_f o_fi` over active holders, each drawdown computed without *i*.
  4. Score = `orth(OH_i | S_126(e_i), S_21(e_i))`. A more negative overhang means a lower score.
- **Variants:** (a) look-back of 63, 126 or 252 sessions; (b) only drawdowns below −1.5 count; (c) `V_fi / ADV_i` weights; (d) redemption calendar: the score at full weight in the last 15 sessions of a calendar quarter and the first 5 of the next, half weight otherwise; (e) the rebound leg: `−OH_i` as it stood 63 sessions ago. Expect (b) with (c).
- **Predictions:** stocks with a heavy overhang underperform over 2-8 weeks and recover over the following 3-6 months. Stronger in `S` and for `conc` and `hiturn` holders. Doubt it if nothing is left after the stock's own 6-month return is controlled.
- **Closest known factor / old idea:** `dx_hf_crowding_unwind` (1.22, the holdings agent's, triggered by macro stress). Here the trigger is each holder's own state.
- **Priority:** A. A state variable for the holder, slow enough to survive the 13F lag.

#### LC29 · `holder_blowup_exposure` — a crash in a holder's top position hits its other positions
- **Thesis:** A crash in one of a concentrated holder's large positions forces de-risking across the book within days. The other positions get sold, most of all those where the holder owns many days of volume.
- **Origin:** new; the fire-sale channel of Coval & Stafford (checked) and Greenwood & Thesmar (2011) (checked), at event level.
- **Type · horizon:** event-driven · days
- **Inputs:** `w_fk`, `V_fi` (snapshot); `adv`; `e`, `σ` to `d`.
- **Construction:**
  1. Holder *f* is hit on `d` if it holds a name *k* with `w_fk ≥ 0.05` and `S_3(e_k) ≤ −max(0.15, 4·σ_k)`. `hit_f = Σ w_fk·|S_3(e_k)|` over such names.
  2. `E_i(d) = Σ_f hit_f·min(V_fi / ADV_i, 20)` over the stock's active holders, counting only hit names *k* ≠ *i*.
  3. `X_i = Σ_{m=0..9} 0.8^m·E_i(d−m)`.
  4. Score = `−ln(1 + X_i)`.
- **Variants:** (a) weight threshold 0.03, 0.05 or 0.10; (b) `conc` holders only; (c) accumulation over 5, 10 or 21 sessions; (d) hit names in another SIC2 than *i* only; (e) the rebound leg: `+ln(1 + X_i)` as it stood 21 sessions ago. Expect (d): it removes shared industry news.
- **Predictions:** exposed names fall over 1-10 sessions and recover after. Stronger in `S`. Doubt it if the effect is there only when the hit name shares the stock's industry: then it is information.
- **Closest known factor / old idea:** `rx_event_shock_own13f_5` (0.74), shocks passed along the stored co-holding graph. New: holder by holder, with the position's weight in the holder's book and days of volume.
- **Priority:** A. The brief asks for fire-sale propagation; this is the sharpest event version.

#### LC30 · `press_downside_follow` — holders' losses travel further than their gains
- **Thesis:** Losses force trades; gains only permit them. The negative part of the holders' other positions' returns should propagate more than the positive part.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `PRESS[active]` (snapshot); `e`, `σ` to `d`.
- **Construction:**
  1. `DN = PM[PRESS](S_5(min(u_j, 0)))`, `UP = PM[PRESS](S_5(max(u_j, 0)))`, the min and max taken daily before summing.
  2. Score = `orth(DN + 0.3·UP | S_5(u_i))`. Report `DN` and `UP` separately as well.
- **Variants:** (a) windows of 1, 5 and 21 sessions; (b) tails only, `|u_j| > 2`; (c) the LC26 weights.
- **Predictions:** both positive, with `DN` at least twice `UP` per unit. Larger when the market's 21-session return is below −5%. Doubt it if the two sides are symmetric.
- **Closest known factor / old idea:** `rx_own_press_peer1` (0.89). New: the asymmetry.
- **Priority:** B. One line of code more than the old idea, and a direct test of the forced-selling story.

#### LC31 · `press_firesale_rebound` — fell with the holders' book for no industry reason
- **Thesis:** A stock that fell together with its holders' positions in other industries fell on forced selling, not on its own news. Liquidity providers are paid as the price recovers over one to three months.
- **Origin:** adapted from Coval & Stafford (checked).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `PRESSx[active]` (snapshot); `a`, `σ`.
- **Construction:**
  1. `H = PM[PRESSx](Σ a_j)` and `O = Σ a_i`, both over sessions `d−25…d−5`.
  2. Ranks `rH`, `rO` across `U`, in [0, 1].
  3. Sale candidate: `rH ≤ 0.10` and `rO ≤ 0.30`. Purchase candidate: `rH ≥ 0.90` and `rO ≥ 0.70`.
  4. Score = `−O / (σ_i·√21)` for candidates, 0 otherwise.
- **Variants:** (a) formation over 21, 42 or 63 sessions; (b) without the skip; (c) continuous: `−(rO − 0.5)·2·|rH − 0.5|` where the two are on the same side of 0.5; (d) the LC26 weights.
- **Predictions:** positive over 1-3 months, and more for sales than for purchases. It must beat 21-session reversal on stocks with the same own return but no holder move. Doubt it if it doesn't.
- **Closest known factor / old idea:** `rx_own_press_hiturn_spread21` (1.14, an own-minus-peer spread that was 0.96 correlated with 21-session reversal). This conditions on the stock and the book having moved together.
- **Priority:** B. The reversal that the pressure story predicts, which the old spread could not isolate.

#### LC32 · `press_flow_mom_63` — the holders' other winners over a quarter or two
- **Thesis:** Holders whose books have done well for a quarter or two receive capital and scale up what they already own. A stock benefits from its holders' other winners for months.
- **Origin:** adapted from Lou (2012), "A flow-based explanation for return predictability" (checked).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `PRESS[active]` (snapshot); `e`.
- **Construction:**
  1. `P = PM[PRESS](S_126(e_j) − S_5(e_j))`.
  2. Score = `orth(P | S_126(e_i) − S_5(e_i), own 12-1, SIC2 mean of S_126(e))`.
- **Variants:** (a) windows of 63, 126 or 252 sessions; (b) holder level: `HP_i` of each holder's cross-holder rank on `S_126(R_f)`; (c) class `all`; (d) other industries only.
- **Predictions:** positive over 1-3 months. Doubt it if it is negative (the pressure is already unwinding) or goes once own momentum is controlled.
- **Closest known factor / old idea:** `rx_own_press_peer21` (21 sessions). New: the quarterly flow channel.
- **Priority:** B. The old signal was only tried at 1 and 21 sessions.

#### LC33 · `press_longrun_rev` — years of flow-driven gains unwind
- **Thesis:** Price pressure from flows is temporary. Stocks whose holders' books have outperformed for two to three years have been bid up by cumulative inflows, and that unwinds.
- **Origin:** adapted from Lou (2012) (checked) and Vayanos & Woolley (2013) (from memory).
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `PRESSx[all]` (snapshot); `e`; `mc`.
- **Construction:**
  1. `P = PM[PRESSx[all]](S_756(e_j) − S_252(e_j))`.
  2. Score = `−orth(P | S_756(e_i) − S_252(e_i), ln mc)`.
- **Variants:** (a) 504 or 756 sessions; (b) class `active`.
- **Predictions:** weakly positive over 3-12 months. Doubt it readily: it overlaps the stock's own long-term reversal, and the holder set of three years ago is not today's.
- **Closest known factor / old idea:** long-term reversal.
- **Priority:** C. Included for the horizon; low prior.

#### LC34 · `press_hf_like_class` — fast, concentrated holders against passive ones
- **Thesis:** Propagation should come from holders who trade quickly and run concentrated books, and be absent for passive ones. The contrast is also a test: if passive holders' "pressure" predicts as well, the signal is sector co-movement, not trading.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `filers.parquet` (`npos`, `turnover`, `hhi`), positions (snapshot); `e`.
- **Construction:**
  1. Class `HF`: active filers with both turnover and HHI above that quarter's active medians (the intersection of `hiturn` and `conc`).
  2. `P_HF(w) = PM[PRESS[HF]](S_w(e_j))`; `P_PAS(w) = PM[PRESS[passive]](S_w(e_j))`.
  3. Score = `orth(P_HF(5) | P_PAS(5), S_5(e_i))`.
- **Variants:** (a) *w* = 1, 5, 21; (b) fast-then-fade: `P_HF` over the last 5 sessions less half of `P_HF` over the 21 before them; (c) patient concentrated holders (`loturn` and `conc`) as a second contrast; (d) the LC26 weights.
- **Predictions:** positive; a 1-5-session effect that partly reverses by 21-42 sessions; the passive version near zero after controls. Doubt the whole pressure family if passive is at least as strong.
- **Closest known factor / old idea:** `rx_own_press_hiturn_spread21` (1.14, a spread). New: propagation by a double class, with a placebo.
- **Priority:** A. Tells us whether the old result is about trading at all.

#### LC35 · `press_xind_flow_path` — pressure from unrelated industries is given back
- **Thesis:** Pressure arriving from holders' positions in unrelated industries can't be about the stock's fundamentals. It should push the price for some weeks and then be returned.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `PRESSx[active]` (snapshot); `a`.
- **Construction:**
  1. `Px = PM[PRESSx](Σ a_j)` over sessions `d−83…d−21`.
  2. Score = `−orth(Px | Σ a_i over the same sessions)`.
  3. Contrast: the same on same-SIC2 pairs only.
- **Variants:** (a) formation over 42, 63 or 126 sessions; (b) a skip of 10 or 21 sessions.
- **Predictions:** positive: old cross-industry pressure reverses over 1-3 months, while the same-industry part does not. Doubt it if cross-industry pressure keeps a positive sign at three months: then it carries information, for instance about themes.
- **Closest known factor / old idea:** `rx_own_press_peer21` (positive at 1-4 weeks). This looks one step later.
- **Priority:** B. Separates the information and flow readings of the old result.

#### LC36 · `press_intraday_component` — holders trade in the day
- **Thesis:** Institutions trade during the session; overnight moves are news and retail. The intraday part of the holders' other positions' returns should be the part that propagates.
- **Origin:** adapted from Lou, Polk & Skouras (2019), "A tug of war" (from memory).
- **Type · horizon:** lead-lag · days
- **Inputs:** `PRESS[active]` (snapshot); `e_id`, `e_on`, `σ` to `d`.
- **Construction:**
  1. `P_id = PM[PRESS](S_5(e_id_j) / σ_j)`; `P_on` the same with `e_on`.
  2. Score = `orth(P_id | P_on, S_5(u_i))`.
- **Variants:** (a) windows of 1, 5 and 21 sessions; (b) the stock's response split into its own overnight and intraday returns, reported separately.
- **Predictions:** `P_id` positive; `P_on` smaller. Doubt it if `P_on` dominates.
- **Closest known factor / old idea:** `rx_own_press_peer1`. New: which part of the day carries it.
- **Priority:** B. Simple, and it guides the 15:30 version.

#### LC37 · `press_signed_volume` — the footprint of a book being cut
- **Thesis:** A holder reducing its book leaves a trace: its positions trade heavily and fall together. Signed abnormal volume across a stock's holders' other positions is a cleaner trace of their trading than returns alone.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `PRESS[active]` (snapshot); `av`, `e`, `σ`.
- **Construction:**
  1. `sv_j(d) = sign(e_j(d))·max(av_j(d), 0)`.
  2. Score = `orth(PM[PRESS](S_5(sv_j)) | S_5(sv_i), S_5(u_i), PM[PRESS](S_5(u_j)))`.
- **Variants:** (a) windows of 1, 5 and 10 sessions; (b) the LC26 weights; (c) class `HF` of LC34.
- **Predictions:** positive over days to two weeks, beyond the return-only signal. Doubt it if nothing is left after the return control.
- **Closest known factor / old idea:** `rx_own_press_peer1`.
- **Priority:** C. May add little to LC27.

#### LC38 · `press_liquid_first` — pressured funds sell their liquid names first
- **Thesis:** Under stress funds sell what they can. Within a pressured holder's book the most liquid positions take the early selling, and the illiquid ones the later.
- **Origin:** adapted from Ben-David, Franzoni & Moussawi (2012), "Hedge fund stock trading in the financial crisis" (from memory).
- **Type · horizon:** event-driven · days
- **Inputs:** holder-level quantities, `Z_f` of LC27; `adv`.
- **Construction:**
  1. `stress_f(d) = max(−Z_f(5) − 1, 0)`.
  2. `ℓ_fi` = the percentile of `ADV_i / V_fi` among holder *f*'s positions; 1 is the position it can exit fastest.
  3. `Early_i = Σ_f o_fi·stress_f^{−i}·ℓ_fi / Σ_f o_fi`; `Late_i` the same with `1 − ℓ_fi`.
  4. Score = `−Early_i`. Second leg: `−Late_i` as it stood 5 sessions ago.
- **Variants:** (a) stress threshold 1 or 1.5; (b) class `HF`; (c) absolute liquidity `adv_i` in place of the within-book rank.
- **Predictions:** `Early` names fall over the next 1-5 sessions; `Late` names over sessions 5-20. Doubt it if the order within the book doesn't matter.
- **Closest known factor / old idea:** LC27 and LC29. New: the order of selling inside a book.
- **Priority:** B. A specific, falsifiable refinement.

#### LC39 · `position_limit_trim` — a position that has outgrown its holder's usual top weight
- **Thesis:** Concentrated holders run position limits. A stock that has grown past a holder's usual largest weight since the last filing is trimmed. This is rebalancing tied to a holder's book, not plain reversal.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `w_fj`, `V_fi` of the usable quarter and of the three before it (each known at its snapshot); `ret` from the quarter end to `d`; `adv`.
- **Construction:**
  1. Drifted weight: `wd_fi = w_fi·(1 + r_i) / Σ_j w_fj·(1 + r_j)`, with `r` the total return from the quarter end to `d`.
  2. `cap_f` = the 90th percentile of the holder's position weights, pooled over its last 4 filings.
  3. `excess_fi = max(wd_fi − cap_f, 0) / cap_f`.
  4. `T_i = Σ_f min(V_fi / ADV_i, 20)·excess_fi` over `conc` holders.
  5. Score = `orth(−ln(1 + T_i) | S_63(e_i), S_21(e_i))`.
- **Variants:** (a) the pooled 90th percentile; (b) the holder's largest single weight in the last 4 filings; (c) fixed caps of 5% or 10%; (d) `loturn` holders only, whose books are stable enough to have real targets; (e) the under-weight side, for top-ups.
- **Predictions:** stocks over their holders' caps underperform over 1-4 weeks, after the own-return controls. Strongest with two or more holders in excess. Doubt it if nothing is left after controlling the 3-month return.
- **Closest known factor / old idea:** reversal; `rx_own_press_hiturn_spread21`. New: holder-specific weight caps.
- **Priority:** B. The old spread failed as own reversal; this asks for a holder-specific reason to sell.

#### LC40 · `holder_vol_spike_delever` — a book that has become much more volatile is cut
- **Thesis:** Many funds target risk. When a holder's book becomes much more volatile, gross exposure is cut across positions whatever the direction of the moves, so its holdings see net selling.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** holder-level quantities; `x` to `d`; `β`.
- **Construction:**
  1. `Rraw_f(d)` = the holder's frozen-weight return, not market-relative. `vr_f = sd_10(Rraw_f) / sd_126(Rraw_f)`.
  2. `exc_f = max(ln vr_f − median over holders of ln vr, 0)`, so that a market-wide rise in volatility doesn't load every stock.
  3. `VS_i = Σ_f o_fi·exc_f^{−i} / Σ_f o_fi`.
  4. Score = `−orth(VS_i | ln(sd_10(x_i) / sd_126(x_i)), β_i)`.
- **Variants:** (a) short window of 5, 10 or 21 sessions; (b) `V_fi / ADV_i` weights; (c) class `HF`.
- **Predictions:** stocks whose holders' books turned volatile underperform over 1-3 weeks and recover after. Doubt it if only the stock's own volatility change matters.
- **Closest known factor / old idea:** volatility-managed selling at fund level. Nothing old.
- **Priority:** B. Sign-free, so it can't be a disguised return signal.

#### LC41 · `fund_neighbour_contagion` — losses at funds that look like the stock's holders
- **Thesis:** Funds with similar books de-lever together, as in August 2007. A stock is exposed to losses at funds that resemble its holders, even in names its holders don't own.
- **Origin:** adapted from Khandani & Lo (2007), "What happened to the quants" (from memory).
- **Type · horizon:** lead-lag · weeks
- **Inputs:** holder weight vectors (snapshot); `Z_f` of LC27.
- **Construction:**
  1. Per quarter: the cosine of weight vectors `w_f` over `U` members, for every pair of active holders. Each holder's 20 nearest funds `N(f)`.
  2. `NZ_f(w) = Σ_{g∈N(f)} cos_fg·Z_g(w) / Σ_g cos_fg`.
  3. `SP_i = Σ_f o_fi·NZ_f(5) / Σ_f o_fi`.
  4. Score = `orth(SP_i | HPZ_i(5) of LC27, S_5(u_i))`.
- **Variants:** (a) *w* = 5, 21; (b) only negative `NZ_f`; (c) 10 or 50 nearest funds.
- **Predictions:** positive beyond the first-order signal, mostly in stressed periods. Doubt it if nothing is left after the first-order control.
- **Closest known factor / old idea:** LC27. New: the second-order link through similar funds.
- **Priority:** C. Likely collinear with LC27 outside crises.

#### LC42 · `holder_outflow_persistence` — stocks owned by filers that keep shrinking
- **Thesis:** The part of a 13F filer's change in reported value that returns don't explain is its flow, and flows persist. Holders that shrank last year keep shrinking and keep selling pro rata; stocks owned by them underperform until the flow stops.
- **Origin:** adapted from Lou (2012) (checked): expected flow-induced trading, here from 13F totals for every filer type.
- **Type · horizon:** momentum · 3-12 months
- **Inputs:** `filers.parquet` `aum`, positions (each quarter known at its snapshot); quarterly total returns of held securities. The positions cache holds only securities that were ever universe members; a filer needs at least 60% of its AUM covered.
- **Construction:**
  1. `Ret_f(q) = Σ_j w_fj(q−1)·r_j(q)` over covered positions, with `r_j(q)` the return over quarter *q*.
  2. `flow_f(q) = AUM_f(q) / AUM_f(q−1) − (1 + Ret_f(q))`, winsorised at ± 0.5.
  3. `flow4_f` = mean of `flow_f` over the last 4 quarters.
  4. `EFIT_i = Σ_f o_fi(q)·flow4_f`, known at quarter *q*'s snapshot.
  5. Score = `orth(EFIT_i | own 12-1)`.
- **Variants:** (a) 4-quarter mean flow; (b) last quarter only; (c) active filers only; (d) `V_fi / ADV_i` in place of `o_fi`; (e) the reversal leg: minus the realised `Σ_f o_fi(q−1)·flow_f(q)` summed over quarters *q*−12 to *q*−4.
- **Predictions:** positive over 3-12 months. Doubt it if it is own momentum. A change in reported value also reflects positions outside 13F, so `flow_f` is noisy.
- **Closest known factor / old idea:** momentum. The holdings agent has flow-induced trading from N-PORT (2019 on); this uses 13F only and covers the whole window. Say so when comparing.
- **Priority:** B. The best-documented slow flow effect, buildable from this cluster's cache.

---

## C. The structure of common ownership

These use the symmetric co-holding graphs (`FCAP`, `COS`, `NCOM`) and how they change. The old screens found that own-minus-peer spreads on these graphs were the stock's own reversal. So none of the theses below is a plain spread.

#### LC43 · `fcap_joint_move_rev` — moved together with its connected stocks
- **Thesis:** When a stock and the stocks it shares active owners with move the same way, part of the move is their owners' trading. Antón and Polk's strategy conditions on exactly that: the stock and its connected portfolio falling, or rising, together. The old library tested only the spread between them, which is plain reversal.
- **Origin:** Antón & Polk (2014), "Connected stocks" (checked; the exact sort is from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `FCAP[active]` with same-SIC2 pairs dropped, top 20 (snapshot); `a`.
- **Construction:**
  1. `C = PM[FCAP](S_21(a_j))`, `O = S_21(a_i)`. Cross-sectional ranks `rC`, `rO`, each in [−0.5, 0.5].
  2. Score = `−(rO + rC)` where the two share a sign, else 0.
- **Variants:** (a) formation over 5, 21 or 63 sessions; (b) `PRESS[active]` top 20 or `COS[active]` in place of `FCAP`; (c) only pairs that are also in the stored `news_bz` top 100 (co-held and co-covered: "hot pairs"); (d) the last session skipped; (e) continuous: `−rO·(1 + 2·rC·sign(rO))`.
- **Predictions:** positive over 2-6 weeks: given the stock's own move, a same-sign move in its connected stocks adds to the reversal. The old propagation result on `press` points the other way at 1-4 weeks (a same-sign joint move would continue). This thesis is the direct test between the two. Doubt it if `rC` adds with the wrong sign at every formation window.
- **Closest known factor / old idea:** 21-session reversal; `rx_own_press_peer21_orth`, which predicts the opposite.
- **Priority:** B. Settles a conflict between the published result and the old library.

#### LC44 · `own_xind_peer_lead` — weekly lead-lag between unrelated stocks that share owners
- **Thesis:** Gao, Moulton and Ng find weekly lead-lag between stocks in different industries with no trading relationship, only when they share institutional owners. Owners reallocating across their books carry returns from one stock to another.
- **Origin:** Gao, Moulton & Ng (2017), "Institutional ownership and return predictability across economically unrelated stocks" (checked).
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `FCAP[active]` (snapshot); the `ECON` sets; `e`.
- **Construction:**
  1. `G`: the stock's `FCAP[active]` peers outside `ECON(i)`, top 20.
  2. Score = `orth(PM[G](S_5(e_j)) | S_5(e_i))`.
  3. Placebo: for each stock, 20 members outside `ECON(i)` drawn at random from its own size decile each quarter (fixed seed), equally weighted.
- **Variants:** (a) windows of 5, 10 and 21 sessions; (b) weights from `COS` or `NCOM`; (c) class `hiturn`; (d) stored `own13f` without `mcap_proxy` edges.
- **Predictions:** positive over 1-2 weeks; the placebo near zero. Doubt it if the co-owned peers are no better than the placebo.
- **Closest known factor / old idea:** `rx_own_press_*`. New: symmetric co-holding weights, strictly unrelated pairs, a weekly window and a placebo.
- **Priority:** B. A published result the old screens did not test in this form.

#### LC45 · `own_new_neighbours_mom` — the holder base shifts towards funds with winning books
- **Thesis:** When a stock's holders shift towards funds whose other positions are recent winners, it has joined books that are receiving capital. The change in its ownership neighbourhood, with returns held fixed, is the information.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `PRESS[active]` matrices of quarters *q* and *q*−1 (snapshots); `e`.
- **Construction:**
  1. At quarter *q*'s snapshot, `m_j = S_126(e_j)` as of that session.
  2. `M_new = Σ_j A^q_ij·m_j / Σ_j A^q_ij`; `M_old` the same with `A^{q−1}` and the same `m_j`.
  3. Score = `orth(M_new − M_old | S_126(e_i))`, held until the next snapshot.
- **Variants:** (a) `m` = 12-1; (b) a two-quarter change; (c) class `HF` of LC34.
- **Predictions:** positive over 1-3 months, stronger in `S`. Doubt it readily: the change is 47 days old when first known.
- **Closest known factor / old idea:** ownership-change signals (the holdings agent). This is a change in the composition of the links.
- **Priority:** C. Stale by construction.

#### LC46 · `conc_cos_twins_rv` — two stocks held as one position
- **Thesis:** Two stocks held in the same proportions by the same concentrated owners are one position in those owners' minds. A gap between them is closed by those owners rebalancing.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `COS[conc]` (snapshot); `e`.
- **Construction:**
  1. Twins: the stock's top 3 peers in `COS[conc]` with cosine at least 0.4. Minimum peers 1.
  2. `h = relations.hedged_residual(e_i, PM[twins](e_j), window=126)`.
  3. Score = `−relations.ou_sscore(h, window=60, max_halflife=15)`.
- **Variants:** (a) cosine cut at 0.3, 0.4 or 0.5; (b) twins in different SIC2 only; (c) `[exJ]`.
- **Predictions:** positive over 1-3 weeks, on few names. The old screens say co-holding spreads are own reversal, so it must add to the 5- and 21-session reversal controls. Doubt it if it doesn't.
- **Closest known factor / old idea:** reversal; the old `cos` spread screens.
- **Priority:** C. The old evidence is against it; the restriction to concentrated twins is the only new element.

#### LC47 · `passive_basket_shock_rev` — a flow day in the stock's passive basket
- **Thesis:** Index and ETF flows hit all of a passive basket at once. On a day when the stocks passively co-held with a stock move on heavy volume for no industry reason, the stock's part of that move is price pressure and reverts.
- **Origin:** adapted from Greenwood (2008) and Barberis, Shleifer & Wurgler (2005) (both from memory).
- **Type · horizon:** reversal · days
- **Inputs:** `PRESS[passive]` top 50 (snapshot); `a`, `av` to `d`.
- **Construction:**
  1. `B_i(d) = PM[PRESS[passive]](a_j(d))`; `bv_i(d) = PM[PRESS[passive]](av_j(d))`.
  2. `γ_i` = the 126-session slope of `a_i` on `B_i`.
  3. Flow day: `bv_i(d) > 0.3` and `|B_i(d)|` above 1.5 times its 63-session standard deviation.
  4. Score = `−γ_i·B_i(d)` on flow days, held 3 sessions with weights 1, 0.6, 0.3; 0 otherwise.
- **Variants:** (a) thresholds 0.2-0.5 and 1-2; (b) only the last 2 and first 2 sessions of a month; (c) `[1530]`.
- **Predictions:** positive over 1-5 sessions in both tiers. Doubt it if it duplicates PX-A's PA11.
- **Closest known factor / old idea:** PA11 `excess_comove_rev`. New: the basket comes from passive co-holding, not from statistics.
- **Priority:** C. The passive basket is close to an index return, which the neutralisation already removes.

#### LC48 · `holder_beta_premium` — sensitivity to the holders' unrelated positions
- **Thesis:** A stock whose return loads on its holders' positions in other industries, beyond market and industry, is exposed to those holders' flow shocks. That risk can't be diversified by the funds bearing it and should earn a premium (Dou, Kogan & Wu, "Common fund flows", from memory). The rival reading is that such stocks are crowded and earn less.
- **Origin:** adapted from the flow-risk literature.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `PRESSx[active]` as usable on each past session; `a`; `β`, `σ`, `mc`.
- **Construction:**
  1. `B_i(s) = PM[PRESSx](a_j(s))` on each of the last 252 sessions, with the graph usable on *s*.
  2. `γ_i` = slope of `a_i(s)` on `B_i(s)`, shrunk half-way to its cross-sectional mean.
  3. Score = `orth(γ_i | β_i, σ_i, ln mc)`.
- **Variants:** (a) the regression R² in place of the slope; (b) 126, 252 or 504 sessions; (c) class `HF`.
- **Predictions:** stated as positive over 3-12 months, with low confidence in the sign. Doubt it if the sign differs between 2012-2019 and 2020-2023.
- **Closest known factor / old idea:** beta and idiosyncratic volatility. New: a beta to the holders' book.
- **Priority:** C. Worth more as a conditioner (see LCc17) than as an alpha.

#### LC49 · `common_owner_rival_softness` — rivals that come to share owners
- **Thesis:** Rivals with the same large owners may compete less hard (Azar, Schmalz & Tecu; the finding is contested). If margins improve slowly and the market doesn't price the ownership link, firms whose product-market rivals are increasingly co-owned outperform.
- **Origin:** adapted from Azar, Schmalz & Tecu (2018), "Anticompetitive effects of common ownership" (checked).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `COS[all]` of quarters *q* and *q*−4 (snapshots); `TNIC` and `COMP` (`known`); `mc`.
- **Construction:**
  1. Rivals `R(i)` = `TNIC` top 10 ∪ `COMP`.
  2. `CO_i(q)` = mean over `R(i)` of the cosine from `COS[all]`, uncut.
  3. `ΔCO = CO_i(q) − CO_i(q−4)`, with today's rival set in both.
  4. Score = `orth(ΔCO | SIC2 mean of ΔCO, ln mc)`, held for the quarter.
- **Variants:** (a) the level `CO_i(q)`; (b) `COS[active]` as a placebo, since the theory concerns large universal owners; (c) an 8-quarter change; (d) only stocks with at most 5 `TNIC` peers.
- **Predictions:** positive over 3-12 months, in concentrated product markets. Low conviction. Doubt it if the sign is unstable across sub-periods.
- **Closest known factor / old idea:** `dx_moat_persistence` (0.36). A different source of pricing power.
- **Priority:** C. A slow structural idea with a disputed premise.

#### LC50 · `rival_spill_sign_by_common_own` — a rival's big move, read by whether owners are shared
- **Thesis:** A rival's good news can mean a stronger industry or lost share. Where the two firms share active owners, those owners read across and trade both at once, so there is nothing left to predict. Rivals with no common owner are left to slow recognition, or to the business-stealing effect.
- **Origin:** new; the common-ownership split of Cohen & Frazzini (2008) applied to rivals (their split is from memory; the search did not confirm it).
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `COMP` ∪ `TNIC` top 10 (`known`); `NCOM[active]` uncut (snapshot); `e`, `σ`; `mc`.
- **Construction:**
  1. For each rival pair, `c_ij` = the residual of `ln(1 + ncom_ij)` on `ln mc_i + ln mc_j`, fitted across all rival pairs that quarter.
  2. `lo` pairs: `c_ij` in the bottom third. `hi` pairs: the top third.
  3. `T_j = S_5(u_j)` where `|S_5(u_j)| > 2.2` (a 5-session move of about one standard deviation of 5-session returns), else 0.
  4. Score = `orth(PM[lo](T_j) | S_5(u_i), SIC2 mean of S_5(u))`. Report `PM[hi](T_j)` as the contrast. Minimum peers 1.
- **Variants:** (a) windows of 5 and 21 sessions; (b) all moves, not only large ones; (c) `FCAP` in place of `NCOM`.
- **Predictions:** the `lo` leg is non-zero and the `hi` leg near zero. A positive `lo` leg is slow diffusion; a negative one is business stealing. Either is informative, so fix the sign from 2012-2015 and test on the rest. Doubt it if `hi` is as large as `lo`.
- **Closest known factor / old idea:** `rx_comp_any_leadlag_1d` (1.73), `rx_comp_bad_leadlag_1d` (1.40). New: the ownership split.
- **Priority:** B. Uses ownership to explain when a rival link is slow.

---

## D. Shared 5% blockholders

The old idea (`dx_common_blockholder`, 0.32 best and 0.13 median over six variants) passed siblings' returns along the block graph over 1-4 weeks. The theses here use what is special about blocks: they are large against volume, their holders are few and identifiable, and their filings are days old rather than seven weeks.

Block filings are known from their acceptance (`known`). 13G amendments cluster in mid-February, so block graphs change most then.

#### LC51 · `block_sibling_blowup_overhang` — a blockholder's heavy loss elsewhere
- **Thesis:** A 5% holder that takes a heavy loss on one block is likely to raise cash from its others. Blocks are large against daily volume, so the overhang is heavier and lasts longer than for ordinary 13F positions.
- **Origin:** new; fire-sale logic (Coval & Stafford, checked).
- **Type · horizon:** event-driven · weeks
- **Inputs:** live blocks (filer, security, `percent`) as in `stake_edges`, at month ends, known the next session; `mc`; `e`, `σ`; `adv`.
- **Construction:**
  1. For holder *f*, block value `B_fk = percent_fk·mc_k`; book share `bs_fk = B_fk / Σ_k B_fk`.
  2. Block *k* is hit on `d` if `S_5(e_k) ≤ −max(0.15, 3·σ_k·√5)`.
  3. `E_i(d) = Σ_f percent_fi·Σ_{k≠i, hit} bs_fk`, over the stock's blockholders with 2-100 live blocks.
  4. `X_i = Σ_{m=0..20} 0.9^m·E_i(d−m)`. Score = `−X_i`.
- **Variants:** (a) as above; (b) 13D holders only, or 13G only; (c) `percent_fi·mc_i / adv_i` (days of volume in the block) in place of `percent_fi`; (d) accumulation over 10, 21 or 42 sessions; (e) hit blocks in another SIC2 only; (f) the rebound leg, lagged 42 sessions.
- **Predictions:** exposed names underperform over 1-4 weeks, more in `S` and for holders with at most 20 blocks. Sparse. Doubt it if the effect is only within an industry (specialist funds hold one sector, so a sibling's crash is sector news): run (e).
- **Closest known factor / old idea:** `dx_common_blockholder` (0.32); LC29 for 13F holders.
- **Priority:** B. The old block idea used all returns; forced selling should show in the tails.

#### LC52 · `block_13d_sibling_jump` — an activist's other targets after one pays off
- **Thesis:** When one of an activist's targets jumps on a bid or a settlement, the market upgrades that activist's other campaigns only slowly, and the activist has fresh capital and credibility.
- **Origin:** new.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `BLOCK_D` edges with holders of at most 30 live blocks (`known`); `x`, `dv`, `adv`.
- **Construction:**
  1. Sibling event on `d`: `x_k(d) ≥ 0.15` and `dv_k(d) ≥ 3·adv_k`.
  2. `E_i(d)` = the sum of the stock's normalised `BLOCK_D` weights on siblings with an event on `d`. The `DEAL` guard does not apply to the event day itself.
  3. Score = `Σ_{m=0..20} E_i(d−m)`.
- **Variants:** (a) holds of 10, 21 or 63 sessions; (b) a jump threshold of 0.10; (c) falls of 15% mirrored with a negative sign; (d) `BLOCK_G` as the placebo.
- **Predictions:** positive over 1-4 weeks; the 13G placebo near zero. Very sparse: report event counts. Doubt it if the placebo matches.
- **Closest known factor / old idea:** `dx_activism_threat` (0.28), which used peers of targets. Here it is siblings under the same activist, triggered by price.
- **Priority:** C. Few events.

#### LC53 · `block_sibling_mom` — the blockholder's other blocks over six months
- **Thesis:** Specialist blockholders hold a thesis. How their other blocks have done over months shows whether the thesis is working and whether they are gaining or losing capital.
- **Origin:** new construction of `dx_common_blockholder` at a longer horizon.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `BLOCK`, holders of at most 30 live blocks (`known`); `e`.
- **Construction:** Score = `orth(PM[BLOCK](S_126(e_j) − S_21(e_j)) | S_126(e_i) − S_21(e_i), SIC2 mean of the same)`. Minimum peers 2.
- **Variants:** (a) windows of 63, 126 or 252 sessions; (b) siblings in another SIC2; (c) weights `√(percent_i·percent_j)` without the division by the holder's block count.
- **Predictions:** positive over 1-3 months, weak. Doubt it if negative.
- **Closest known factor / old idea:** `dx_common_blockholder` (1-4 weeks, weak).
- **Priority:** C. The short-horizon version did little.

#### LC54 · `block_specialist_rv` — lagging the siblings in a specialist's book
- **Thesis:** The stocks in a specialist holder's book are a peer group chosen by an informed investor. A stock that lags its siblings without news of its own is cheap against them.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `BLOCK` restricted to holders with 3-20 live blocks (`known`); `a`, `σ`.
- **Construction:** Score = `−(S_10(a_i) − PM[BLOCK](S_10(a_j))) / (σ_i·√10)`, with `[exJ]`. Minimum peers 2.
- **Variants:** (a) windows of 5, 10 or 21 sessions; (b) `BLOCK_G` only.
- **Predictions:** positive over 1-3 weeks; it must add to the reversal controls. Doubt it if it doesn't.
- **Closest known factor / old idea:** reversal against industry peers.
- **Priority:** C. A small peer group and probably plain reversal.

#### LC55 · `block_holder_exit_spill` — a holder that has been leaving its other blocks
- **Thesis:** A blockholder reporting that it has dropped below 5% in one name is raising cash or winding down. Its remaining blocks are next.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `clean/sec/stakes_filings.parquet` (`filer_cik`, `security_id`, `percent`, `below5`, `schedule`, `known`); live blocks.
- **Construction:**
  1. Exit of (*f*, *k*) at its `known`: a filing with `below5` true or `percent < 5`, after a live block.
  2. `exitrate_f(d)` = the holder's exits known in the last 63 sessions, over its live blocks 63 sessions ago (at least 3).
  3. Score = `−Σ_f percent_fi·exitrate_f / Σ_f percent_fi` over the stock's live blockholders.
- **Variants:** (a) windows of 21, 63 or 126 sessions; (b) holders with at most 30 blocks; (c) 13G holders only, since a 13D exit is often the end of a campaign; (d) outside the 30 sessions after 14 February, when routine annual amendments pile up.
- **Predictions:** siblings of exiting holders underperform over 1-3 months. Doubt it if the effect is zero outside February.
- **Closest known factor / old idea:** `dx_stake_switch_exit` (0.88, the holdings agent's, on the exited stock itself). This is the spillover to the holder's other blocks.
- **Priority:** C. Plausible but the exit is already late news.

#### LC56 · `block_holder_expansion_spill` — a holder that is opening new blocks
- **Thesis:** A holder opening new 5% blocks is deploying fresh capital, and funds with inflows also add to what they already own.
- **Origin:** new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** as LC55.
- **Construction:**
  1. `growth_f(d)` = the holder's first-time blocks known in the last 63 sessions, over its live blocks 63 sessions ago (at least 3), capped at 1.
  2. Score = `Σ_f percent_fi·growth_f / Σ_f percent_fi`, over blocks that are not themselves new.
- **Variants:** (a) windows of 63 or 126 sessions; (b) the net of growth and the LC55 exit rate.
- **Predictions:** positive over 1-3 months, weak. Doubt it readily.
- **Closest known factor / old idea:** LC42 at block level.
- **Priority:** C. The mirror of LC55, with less reason to expect an effect.

#### LC57 · `block_press_incremental` — holder-portfolio pressure from blocks only
- **Thesis:** A 5% holder's fate matters more to a stock than a diffuse 13F holder's, and block data is fresher. Holder-portfolio pressure built from blocks alone should carry over and above the 13F version.
- **Origin:** new; the brief's question whether blocks link firms more tightly.
- **Type · horizon:** lead-lag · days
- **Inputs:** live blocks at month ends, known the next session; `mc`; `e`, `σ`; `PRESS[active]`.
- **Construction:**
  1. `AB_ij = Σ_f percent_fi·bs_fj`, with `bs_fj` the share of block *j* in holder *f*'s block book (LC51), over holders with 2-100 live blocks.
  2. `P = Σ_j AB_ij·S_5(u_j) / Σ_j AB_ij`. Minimum peers 1.
  3. Score = `orth(P | PM[PRESS[active]](S_5(u_j)), S_5(u_i))`.
- **Variants:** (a) windows of 1, 5 and 21 sessions; (b) 13D or 13G; (c) holders with at most 20 blocks; (d) other industries only.
- **Predictions:** positive beyond the 13F signal over days to weeks. Doubt it if nothing is left after the 13F control, as the weak old block result suggests.
- **Closest known factor / old idea:** `dx_common_blockholder` (weights `√(pct_i·pct_j)`). New: the directed holder-book weights that worked on 13F.
- **Priority:** B. The construction that worked on 13F has not been tried on blocks.

---

## E. Price-learned graphs as benchmark and filter

Pure price graphs are PX-A's territory. Here the correlation and lead-lag graphs are set against the other kinds: a link without co-movement, co-movement without a link, and statistical relations that a link makes believable.

#### LC58 · `link_without_corr_drift` — linked firms that the market doesn't trade together
- **Thesis:** A pair with a business or media link whose returns barely co-move is a pair the market doesn't trade together. News that crosses such a link is priced late.
- **Origin:** new; the "less visible peers" idea of Hoberg & Phillips (from memory), with return correlation as the measure of visibility.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TNIC` top 20, `SIM` top 20, `NEWS`, `TP` (each by its `known`); `ρ_ij` at the last 21-session rebuild; `e`, `σ`.
- **Construction:**
  1. Linked peers of *i*: the union of the four lists.
  2. At each rebuild, the median of `ρ_ij` over all linked pairs. Quiet links: `ρ_ij` below it. Loud links: above.
  3. Score = `orth(PM[quiet](S_10(u_j)) | S_10(u_i), PM[loud](S_10(u_j)))`. Equal weights within each set.
- **Variants:** (a) windows of 5, 10 and 21 sessions; (b) terciles in place of the median; (c) one link kind at a time; (d) correlation of `e^pca`; (e) 12-1 momentum in place of `S_10`.
- **Predictions:** positive over 1-4 weeks, larger per unit on quiet links than on loud ones, and in `S`. Doubt it if quiet links carry nothing: they may be false links from name matching.
- **Closest known factor / old idea:** `rx_sim_txt_leadlag_xown` (2.29, one day, all text peers). New: the split by whether the link shows in prices.
- **Priority:** A. The brief's first question for this section, in its simplest form.

#### LC59 · `corr_without_link_revert` — co-movement with no link behind it
- **Thesis:** Two stocks that co-move strongly with no business, text, media or supply link are tied by flows: the same baskets, the same owners. A gap between them is noise and closes fast.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `CORR` candidates (top 20 by `ρ`); the `ECON` sets and stored `news_bz` top 100 (`known`); `e`, `σ`.
- **Construction:**
  1. Pure-flow twins of *i*: its 20 most correlated members, less any in `ECON(i)` or in its stored `news_bz` top 100; keep the 10 most correlated that remain.
  2. Score = `−(S_3(u_i) − PM[twins](S_3(u_j)))`, with `[exJ]`.
  3. Contrast: the same on its correlated peers with `K_ij ≥ 2`.
- **Variants:** (a) windows of 1, 3, 5 and 10 sessions; (b) flow days only: sessions on which the stock and the twin mean both have `av > 0`; (c) model form: at each rebuild, regress `ρ_ij` on the link dummies and weights across pairs, using the previous rebuild's fit, and take the pairs with the largest positive residual as twins; (d) `[1530]`.
- **Predictions:** positive over 1-5 sessions, and larger than on linked correlated peers once own reversal is controlled. Stronger in `L`, where basket trading is heaviest. Doubt it if linked peers revert at least as much.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1` (1.27); PA35 (statistical peers in other industries). New: the absence of every link kind as the filter.
- **Priority:** A. The other half of the brief's question, and a filter that needs all the cluster's graphs.

#### LC60 · `corr_peer_mom_linked_split` — correlation-peer momentum, with and without a link
- **Thesis:** Correlation-peer momentum (old 0.63-0.79) mixes two things. Where the correlated peer is also a business or media link, its 12-month return is information. Where it is not, a shared-flow history should not lead.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `CORR` top 20; `K_ij`; `e`.
- **Construction:**
  1. Split the stock's 20 correlation peers into linked (`K_ij ≥ 1`) and unlinked.
  2. `M_L`, `M_U` = `PM` of 12-1 over each set (minimum peers 2).
  3. Score = `orth(M_L | own 12-1, SIC2 12-1)`. `M_U` is the placebo.
- **Variants:** (a) 12-1; (b) 6-1; (c) `K_ij ≥ 2`.
- **Predictions:** `M_L` positive over 1-3 months; `M_U` zero or negative. Doubt it if the unlinked set does as well.
- **Closest known factor / old idea:** `rx_stat_peer_mom` (0.79), `rx_stat_peer_mom_xown` (0.63).
- **Priority:** B. Explains a mediocre old result and may rescue half of it.

#### LC61 · `linked_leadlag_filter` — lagged correlations kept only where a link explains them
- **Thesis:** A lagged correlation from one year of returns is mostly noise among two million pairs. Requiring the leader to be a linked firm keeps the lead-lags that have a reason to exist.
- **Origin:** new; lead-lag networks as in Bennett, Cucuringu & Reinert (2022) (checked), restricted by links.
- **Type · horizon:** lead-lag · days
- **Inputs:** `e^pca` over 252 sessions; link sets (`known`); `e`, `σ`.
- **Construction:**
  1. Candidate leaders of *i*: any *j* linked to it in stored `news_bz` top 100, `TNIC` top 20, `SIM` top 60, `TP`, `COMP` or `own13f` top 20.
  2. Every 21 sessions: `L_ij = corr(e^pca_i(s), e^pca_j(s−1))` over 252 sessions, for candidates only. Keep the 5 largest positive.
  3. Score = `Σ_j L_ij·EW_j / Σ_j L_ij`, with `EW_j` the half-life-2 exponential average of `u_j` to `d`.
- **Variants:** (a) as above; (b) the asymmetry `L_ij − L_ji` in place of `L_ij`; (c) a leader must be in the top 5 at 3 of the last 6 rebuilds; (d) `[D]` matched: `L` estimated at lag 2; (e) the unrestricted graph over all of `U`, as the contrast; (f) restricted to the stock's SIC2, as the old idea. Expect (c).
- **Predictions:** positive, with a higher information coefficient than the unrestricted graph at the same number of leaders. Stronger in `S`. Doubt it if the unrestricted graph is as good.
- **Closest known factor / old idea:** `rx_stat_ll_sic` (1.02), restricted to SIC2.
- **Priority:** A. Uses the cluster's graphs for what they are best at: cutting the search space.

#### LC62 · `linked_big_leads_small` — the large linked firm is priced first
- **Thesis:** Within a linked group the large, liquid, widely followed firm is priced first, and smaller members follow. The link should make the lag stronger than size alone does.
- **Origin:** Lo & MacKinlay (1990), Hou (2007), Chordia & Swaminathan (2000) (all from memory), applied within linked groups.
- **Type · horizon:** lead-lag · days
- **Inputs:** `NEWS`, `TNIC` (`known`); `mc`, `adv`; `e`, `σ`.
- **Construction:**
  1. Leaders of *i*: members of `NEWS(i) ∪ TNIC(i)` with `mc_j ≥ 3·mc_i`. Minimum peers 1.
  2. Score = `orth(PM[leaders](S_3(u_j)) | S_3(u_i))`.
  3. Benchmarks: the same with the 10 largest names in the stock's SIC2 that are at least three times its size, and with its `CORR` peers that are.
- **Variants:** (a) windows of 1, 3, 5 and 10 sessions; (b) leaders by `adv`; (c) leaders by 12-month article count; (d) leaders by centrality in the combined graph (LCc15); (e) the reverse direction as a placebo.
- **Predictions:** positive over 1-5 sessions for followers in `S`; larger than both benchmarks. Doubt it if the SIC-and-size benchmark does as well.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind` (1.45).
- **Priority:** B. A classic effect; the question is only whether links add to it.

#### LC63 · `decoupled_linked_pair_reconverge` — a broken correlation between linked firms mends
- **Thesis:** When two linked firms that usually move together stop doing so for some weeks, the link says the relation still holds, and the gap closes. The same break between unlinked statistical peers more often means the relation has ended.
- **Origin:** new; a link test added to PX-A's PA44.
- **Type · horizon:** relative value · weeks
- **Inputs:** the `CORR` graph as rebuilt 63 sessions ago, with its `ρ`; `K_ij`; `e`, `σ`.
- **Construction:**
  1. Pairs: the stock's correlation peers of 63 sessions ago with `ρ_old ≥ 0.4`.
  2. `ρ_new` = the correlation of `e` over the last 21 sessions. Decoupled: `ρ_new ≤ ρ_old − 0.4`.
  3. `gap_ij = (S_21(e_i) − S_21(e_j)) / (σ_i·√21)`.
  4. Score = minus the mean of `gap_ij` over decoupled partners with `K_ij ≥ 2`. Minimum peers 1. `[exJ]`.
  5. Contrast: decoupled partners with `K_ij = 0`.
- **Variants:** (a) windows of 10, 21 or 42 sessions; (b) `K_ij ≥ 1`; (c) without `[exJ]`.
- **Predictions:** positive over 1-4 weeks for linked partners, near zero for unlinked ones. Doubt it if the two are alike.
- **Closest known factor / old idea:** PA44 `quiet_decoupling_reconverge`, PA45.
- **Priority:** B. Tells a pairs book which broken pairs to keep.

#### LC64 · `multiplex_coint_pairs` — cointegration tested only on multiply linked pairs
- **Thesis:** Cointegration tests on every within-industry pair find many false pairs. Candidates linked in two or more independent ways are likelier to share a real common trend, and they can cross SIC lines.
- **Origin:** new construction of `rx_stat_coint`.
- **Type · horizon:** relative value · weeks
- **Inputs:** `K_ij` (each kind by its `known`); `logp` over 252 sessions.
- **Construction:**
  1. Candidates: pairs with `K_ij ≥ 2`, in any industry.
  2. The machinery of `_stat_build.coint_signal` on those candidates: Engle-Granger on the 252-session log total-return index, ADF t ≤ −2.86, half-life 1-40 sessions, at most 5 pairs per stock, re-formed every 21 sessions.
  3. Score = minus the stock's mean spread z-score over its pairs. A pair with `|z| > 4` is dropped until the next rebuild.
- **Variants:** (a) `K_ij ≥ 2`; (b) `K_ij ≥ 3`; (c) pairs across SIC2 only; (d) the old settings (ADF t ≤ −3.34, half-life 2-20, 3 pairs).
- **Predictions:** positive over about two weeks. A larger share of pairs still passing the test at the next rebuild than among within-SIC2 candidates. Doubt it if it is no better than `rx_stat_coint`.
- **Closest known factor / old idea:** `rx_stat_coint` (1.28).
- **Priority:** B. Better candidates for an idea that already works.

#### LC65 · `lagbeta_link_baskets` — a day late to its media or ownership neighbourhood
- **Thesis:** Some stocks reliably react a day late to their group. The old lag beta on the industry worked (1.45), the one on correlation peers less so (0.99). The group that matters may be the media or the ownership neighbourhood.
- **Origin:** new construction of `rx_stat_lagbeta_*`; Dimson (1979) lags (from memory).
- **Type · horizon:** lead-lag · days
- **Inputs:** `NEWS`, `PRESS[active]` top 50, `BLOCK` (each by its `known`); `e` over 252 sessions.
- **Construction:**
  1. `basket_i(s) = PM[G](e_j(s))` with the graph usable on *s*.
  2. `γ_i` from `_stat_build.lag_beta_signal(own=e_i, agg=basket_i, window=252)`: the slope of `e_i(s)` on `basket_i(s−1)` with the same-day basket partialled out.
  3. Score = `γ_i·basket_i(d)`, then `orth` on the industry version (`rx_stat_lagbeta_ind`).
- **Variants:** (a) `G` = `NEWS`; (b) `NEWSx`; (c) `PRESS[active]`; (d) `BLOCK`; (e) a half-life-2 average of the basket; (f) `[D]` matched: `γ` estimated on `basket_i(s−2)`; (g) `γ` shrunk half-way to its cross-sectional mean.
- **Predictions:** positive over 1-2 sessions, adding to the industry version where the basket is cross-industry. Doubt it if nothing is left after that `orth`.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind` (1.45), `rx_stat_lagbeta_peer` (0.99).
- **Priority:** B. A stock-specific measure of how late it is, on graphs where it has not been measured.

---

## F. Combining graphs

Top-10 peer sets from different kinds overlap by only 2-24%. So agreement between kinds is rare and informative, and disagreement is the usual state.

#### LC66 · `multiplex_obvious_pair_rv` — pairs linked every way are the cleanest relative value
- **Thesis:** A pair linked every way (same industry, similar text, co-mentioned, co-held) is an obvious substitute. Such gaps are watched and close quickly, so reversal against these peers should be the cleanest.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `K_ij`; stored `news_bz` weights; `e`, `σ`.
- **Construction:**
  1. Peers with `K_ij ≥ 3`; keep the 5 with the highest `K`, ties broken by `news_bz` weight. Minimum peers 2.
  2. Score = `−(S_3(u_i) − PM(S_3(u_j)))`, equal weights, `[exJ]`.
- **Variants:** (a) `K_ij ≥ 3`; (b) `K_ij ≥ 4`; (c) windows of 1, 3, 5 and 10 sessions; (d) the s-score of LC5 on this peer set; (e) peers with `K_ij = 1`, as the contrast.
- **Predictions:** positive over 1-5 sessions; the highest information coefficient per name among peer-spread signals; mostly in `L`. Perhaps 500-900 names covered. Doubt it if `K = 1` peers do as well.
- **Closest known factor / old idea:** `rx_news_rev1_tnic` (1.62, co-mentioned and text peers). New: the count of kinds as the dial.
- **Priority:** B. The brief's agreement question in its relative-value form.

#### LC67 · `single_kind_obscure_catchup` — a link only one source knows about
- **Thesis:** A link that shows in exactly one source is a link few investors know. Returns cross it slowly, so the right trade is propagation, not reversal.
- **Origin:** new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `K_ij` and the kind of each link; `ρ_ij`; `e`, `σ`.
- **Construction:**
  1. Obscure peers: `K_ij = 1`, where the one kind is `TNIC`, stored `news_bz`, `TP`, `COMP` or `BLOCK` (not `SIC3`, not `own13f`).
  2. Score = `orth(PM[obscure](S_10(u_j)) | S_10(u_i))`, equal weights. Minimum peers 2.
- **Variants:** (a) windows of 5, 10 and 21 sessions; (b) one kind at a time; (c) only pairs with `ρ_ij` below the LC58 median.
- **Predictions:** positive over 1-4 weeks, larger per unit than on `K ≥ 3` peers. Doubt it if obscure links carry nothing. Report its correlation with LC58: the two select by different rules and should overlap only partly.
- **Closest known factor / old idea:** the one-day propagation ideas on single graphs.
- **Priority:** B. The agreement question in its propagation form.

#### LC68 · `ind_vs_holder_disagreement` — industry peers say up, the holders' book says down
- **Thesis:** Industry peers speak for fundamentals; the holders' other positions speak for flows. When they disagree the stock is pulled both ways at first. Later the fundamental side wins and the flow side is given back.
- **Origin:** new; the brief's disagreement question.
- **Type · horizon:** relative value · weeks
- **Inputs:** `SIC3`, `PRESSx[active]` (each by its `known`); `e`.
- **Construction:**
  1. `I = PM[SIC3](S_21(e_j))`, `H = PM[PRESSx](S_21(e_j))`, each standardised across `U`.
  2. Score = `orth((I − H)·1[sign I ≠ sign H] | S_21(e_i))`.
- **Variants:** (a) windows of 10, 21 and 63 sessions; (b) `TNIC` for the industry side; (c) continuous `I − H` without the sign condition; (d) evaluated at 1-5 sessions, where the old result predicts the opposite sign.
- **Predictions:** positive over 2-8 weeks if fundamentals win. The old `press` propagation at 1-4 weeks predicts negative. The sign and where it flips are the result. Doubt it only if the signal carries no information at any horizon.
- **Closest known factor / old idea:** industry momentum against `rx_own_press_peer21_orth`.
- **Priority:** B. One signal that says which of two old results dominates when they conflict.

#### LC69 · `invisible_text_peers` — text peers the press never mentions together
- **Thesis:** Text-similar firms that are never co-mentioned are real peers that investors don't look at together. Their returns lead. Text peers that are also co-mentioned are already arbitraged.
- **Origin:** new; visibility as in Hoberg & Phillips and Cohen & Frazzini (from memory), measured by co-mention.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TNIC` top 20 (`known` 1 July); stored `news_bz` snapshots; 12-month article counts; `e`, `σ`.
- **Construction:**
  1. Invisible peer: a `TNIC` peer with no row in the stock's stored `news_bz` list in any of the last 36 monthly snapshots, where both firms have at least 12 articles in the trailing 12 months (so the gap is not a lack of coverage).
  2. Visible peer: a `TNIC` peer with `n_articles ≥ 3` in the latest snapshot.
  3. Score = `orth(PM[invisible](S_10(u_j)) | S_10(u_i), PM[visible](S_10(u_j)))`, `TNIC` weights. Minimum peers 2.
- **Variants:** (a) windows of 5, 10 and 21 sessions; (b) 12-1 momentum; (c) `SIM` in place of `TNIC`; (d) peers in another SIC2 only; (e) one session.
- **Predictions:** positive over weeks, and larger on invisible than on visible peers; stronger in `S`. Doubt it if visible peers carry more.
- **Closest known factor / old idea:** `rx_sim_txt_leadlag_xown` (2.29), `rx_news_rev1_tnic` (1.62). New: the split by co-mention. LK-E may propose text-peer ideas; this one rests on attention.
- **Priority:** A. Joins the cluster's two strongest graphs by the mechanism the brief proposes.

#### LC70 · `econ_minus_corr_peer_gap` — business peers have outrun trading peers
- **Thesis:** Correlation peers show where the stock's price has been taken; business peers show where the business is going. When business peers have outrun correlation peers, the stock's trading neighbourhood has not caught up.
- **Origin:** new.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TNIC`, `TP`, `CORR`, the `ECON` sets; `e`, `σ`.
- **Construction:**
  1. `E = PM[TNIC ∪ TP](S_10(u_j))`, equal weights; `C = PM[CORR ∖ ECON](S_10(u_j))`, the stock's correlation peers outside `ECON(i)`.
  2. Score = `orth(E − C | S_10(u_i))`.
- **Variants:** (a) windows of 5, 10 and 21 sessions; (b) `NEWS` for the business side.
- **Predictions:** positive over 1-4 weeks. Doubt it if `E` alone does as well.
- **Closest known factor / old idea:** LC58 and LC59 combined in one number.
- **Priority:** C. Probably spanned by LC58.

#### LC71 · `econ_link_low_common_own` — business links nobody holds both ends of
- **Thesis:** A business link with no common active owner has nobody whose job is to read across it. Peer momentum along it lasts longer than along a link whose two ends sit in the same portfolios.
- **Origin:** adapted from Cohen & Frazzini (2008), "Economic links and predictable returns" (paper checked; their common-ownership split is from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `TNIC` top 20, `TP`, `COMP` (`known`); `NCOM[active]` uncut (snapshot); `mc`; `e`.
- **Construction:**
  1. For each business-linked pair, `c_ij` as in LC50: the residual of `ln(1 + ncom_ij)` on `ln mc_i + ln mc_j`.
  2. Unowned: `c_ij` in the bottom quarter of linked pairs that quarter. Co-owned: the top quarter.
  3. Score = `orth(PM[unowned](S_63(e_j)) | S_63(e_i), SIC2 mean of S_63(e), PM[co-owned](S_63(e_j)))`. Minimum peers 2.
- **Variants:** (a) windows of 21 and 63 sessions and 12-1; (b) 5 sessions; (c) `NEWS` peers in place of business peers; (d) thirds.
- **Predictions:** positive over 1-3 months, and larger on unowned than co-owned links. Doubt it if the order is reversed.
- **Closest known factor / old idea:** `rx_sim_txt_mom_combo` (1.26), `rx_comp_sym_mom_12_1` (1.12).
- **Priority:** B. Ownership as the measure of who is watching a link.

#### LC72 · `multigraph_vote_rv` — rich against every kind of peer at once
- **Thesis:** A stock that is rich against its industry, its text peers, its media peers, its holders' book and its statistical peers all at once is rich. Agreement across unrelated peer definitions filters out the cases where one peer group moved for its own reasons.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `SIC3`, `TNIC`, `NEWS`, `PRESS[active]` top 20, `CORR`; `e`, `σ`.
- **Construction:**
  1. For each graph *g*: `s_g = S_5(u_i) − PM[g](S_5(u_j))`, standardised across `U`. Missing graphs are skipped; at least 3 are needed.
  2. `votes = Σ_g sign(s_g)·1[|s_g| > 0.5]`, over the number of graphs available.
  3. Score = `−votes·mean_g |s_g|`, `[exJ]`.
- **Variants:** (a) as above; (b) unanimous only; (c) the plain mean of `s_g`; (d) windows of 1, 3, 5 and 10 sessions; (e) the roughness form: `s` against one peer mean on the equal-weight union of the five graphs.
- **Predictions:** positive over 1-5 sessions; the unanimous subset has the highest information coefficient. Compare with `−S_5(u_i)`. Doubt it if it equals plain reversal.
- **Closest known factor / old idea:** 5-session reversal; PA33 (rich against many pair partners).
- **Priority:** B. A robust form of the cluster's strongest old family.

#### LC73 · `multigraph_fm_catchup` — a fitted mix of every graph's catch-up
- **Thesis:** Each graph carries some lead-lag and their overlap is small, so a fitted combination should beat any one of them. Letting the weights move slowly also shows which channel is working.
- **Origin:** new; rolling Fama-MacBeth combination.
- **Type · horizon:** lead-lag · days
- **Inputs:** every graph in the definitions, each by its `known`; `e`, `σ`.
- **Construction:**
  1. Features `F_g(d) = orth(PM[g](u_j(d)) | u_i(d))` for *g* in {`SIC3`, `TNIC`, `SIM`, `COMP`, `TP`, `NEWS`, `NEWSx`, `PRESS[active]`, `PRESS[HF]`, `BLOCK`, `CORR`, `LL`}. A missing feature is 0, with a 0/1 dummy for missing.
  2. Each session *s*: the cross-sectional ridge regression of `u_i(s)` on the features at `s−2` (matched lags). The penalty is fixed so that the effective degrees of freedom are about 6.
  3. `b̄` = the mean of the coefficients over the 252 sessions ending at `d`.
  4. Score = `Σ_g b̄_g·F_g(d)`.
- **Variants:** (a) estimation over 126, 252 or 504 sessions; (b) 5-session features added; (c) separate fits per tier; (d) weights proportional to each feature's trailing 63-session information coefficient, floored at 0; (e) `[1530]`, with features and fit at lag 1.
- **Predictions:** positive; stronger in `S`; the mix beats the best single graph by more than a fifth in information coefficient. Coefficients on `NEWS`, `TNIC` and `PRESS` positive. Doubt it if the mix is no better than the best single feature.
- **Closest known factor / old idea:** `rx_supply_prop1d_combo` (1.39); PA22 (principal portfolios).
- **Priority:** A. The natural summary of the one-day family, and it reports each graph's marginal worth.

#### LC74 · `explained_move_by_graph_type` — a week's move split by which neighbourhood shared it
- **Thesis:** A week's move can be split by which neighbourhood moved with the stock. The part shared with business peers is news and stays. The part shared only with the holders' unrelated positions, or with unlinked co-movers, is flow and comes back. The unexplained part reverts as usual.
- **Origin:** new; a link version of PX-A's PA5.
- **Type · horizon:** reversal · weeks
- **Inputs:** `SIC3`, `TNIC`, `PRESSx[active]`, `CORR`, `ECON`; `e`, `σ` over 126 sessions.
- **Construction:**
  1. Baskets, daily: `B1 = PM[SIC3 ∪ TNIC](e_j)`; `B2 = PM[PRESSx](e_j)`; `B3 = PM[CORR ∖ ECON](e_j)`.
  2. Over 126 sessions, for each stock: residualise `B2` on `B1`, and `B3` on `B1` and `B2`. Regress `e_i` on the three (ridge, penalty 10% of the mean diagonal). Betas `b1`, `b2`, `b3`.
  3. `c_k = b_k·S_5(B_k) / (σ_i·√5)` for the three; `idio = S_5(e_i) / (σ_i·√5) − Σ_k c_k`.
  4. Score = `0.5·c_1 − c_2 − c_3 − idio`.
- **Variants:** (a) as above; (b) windows of 5, 10 and 21 sessions; (c) weights fitted as in LC73; (d) each component as its own signal.
- **Predictions:** positive over 1-4 weeks. By component: `c_1` non-negative, `c_2` and `c_3` negative, `idio` negative. The old `press` result suggests `c_2` may be positive at 1-4 weeks; (d) shows which. Doubt it if every component has the same sign: then it is reversal.
- **Closest known factor / old idea:** PA5 `two_level_resid`; `dx_flow_explained_return` (0.72, the holdings agent's, from 13F changes).
- **Priority:** B. One decomposition tests the cluster's three mechanisms side by side.

#### LC75 · `structural_twins_rv` — two stocks with the same neighbours
- **Thesis:** Two firms with the same neighbours in every graph hold the same position in the market's map, even if no source links them directly. They are substitutes, and a gap between them should close.
- **Origin:** new; structural equivalence from network analysis.
- **Type · horizon:** relative value · weeks
- **Inputs:** top-10 peer lists from `SIC3`, `TNIC`, `NEWS`, `own13f`, `CORR`, `COMP`; `e`, `σ`.
- **Construction:**
  1. `Nb(i)` = the union of the stock's six top-10 lists.
  2. `J_ij = |Nb(i) ∩ Nb(j)| / |Nb(i) ∪ Nb(j)|`, for *j* in `Nb(i)` or sharing a neighbour with *i*.
  3. Twins: the 5 highest `J_ij` at or above 0.25, different `cik`. Weights `J`. Minimum peers 2.
  4. Score = `−(S_5(u_i) − PM[twins](S_5(u_j)))`, `[exJ]`.
- **Variants:** (a) as above; (b) twins not directly linked in any kind; (c) windows of 3, 5 and 10 sessions.
- **Predictions:** positive over 1-2 weeks. Doubt it if it is more than 0.9 correlated with LC66.
- **Closest known factor / old idea:** LC66.
- **Priority:** C. Likely to pick the same pairs as LC66.

#### LC76 · `category_ambiguity_lag` — firms whose peer sets disagree trail all of them
- **Thesis:** A firm whose peer sets differ from source to source has no clear category. It is priced by rough analogy and updated late, so it trails the average of its several neighbourhoods.
- **Origin:** adapted from Cohen & Lou (2012) (from memory), with disagreement between graphs as the measure of complexity.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** top-10 lists from `SIC3`, `TNIC`, `NEWS`, `CORR`; `e`, `σ`.
- **Construction:**
  1. `amb_i` = 1 minus the mean pairwise Jaccard overlap of the four lists (lists that exist; at least 3).
  2. `blend_i` = the mean over those graphs of `PM[g](S_10(u_j))`.
  3. Score = `orth(blend_i | S_10(u_i))·rank(amb_i)`, the rank across `U` in [0, 1].
- **Variants:** (a) windows of 5, 10 and 21 sessions; (b) the top third by `amb` only; (c) without the rank, as the contrast.
- **Predictions:** positive over 1-4 weeks, rising with `amb`. Doubt it if the catch-up is flat in `amb`.
- **Closest known factor / old idea:** `rx_sim_pc_other126` (0.81); LC21.
- **Priority:** B. Uses the low overlap between graphs, which the card reports, as a signal in itself.

#### LC77 · `ppr_shock_diffusion` — shocks followed several steps along strong edges
- **Thesis:** Averaging peers of peers failed in the old library (−0.13). A shock may still travel several steps if followed along strong edges with decay, and what matters is the part the direct neighbours have not yet passed on.
- **Origin:** new; personalised-PageRank diffusion.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `TNIC`, `NEWS`, `TP`, `PRESS[active]` top 20; `SHOCK`; `e`, `σ`.
- **Construction:**
  1. `W` = the mean of the row-normalised adjacency matrices of the four graphs over `U` (a missing kind is skipped for that row).
  2. `q(d) = u(d)` where `SHOCK(d)`, else 0.
  3. `p2(d) = Σ_{h=2..3} 0.5^h·W^h·q(d)`: the part that arrives in two or three steps. `p1(d) = 0.5·W·q(d)`.
  4. `P2 = Σ_{m=0..9} 0.8^m·p2(d−m)`; `P1` likewise.
  5. Score = `orth(P2 | P1, S_10(u_i))`.
- **Variants:** (a) decay 0.3, 0.5 or 0.7; (b) all returns, not only shocks; (c) two steps only.
- **Predictions:** weakly positive over 1-4 weeks, in `S`. A low prior given the old result. Doubt it if zero.
- **Closest known factor / old idea:** `dx_two_hop_peers` (−0.13). New: shocks only, decay, and the first step taken out.
- **Priority:** C. A second look at a failed idea, with the failure's likely cause removed.

---

## Conditioners

These are not expected to predict returns alone. Each block says which signals it should strengthen or weaken. All are per stock per day unless marked as a market-wide series.

#### LCc1 · `news_comention_breadth` — how many firms the stock is written about with
- **Thesis:** A stock with many distinct co-mention partners sits in many investors' view. News about it and about its peers is priced faster.
- **Origin:** new; investor recognition (Merton 1987, from memory).
- **Type · horizon:** conditioner · slow (monthly)
- **Inputs:** monthly pair counts by `known` month, usable the session after a month end; `mc`.
- **Construction:** `ln(1 + deg_i)`, with `deg_i` the number of distinct partners in the trailing 12 months (articles with at most 5 tickers), then `orth` on `ln mc` and ranked within the month.
- **Variants:** raw; weighted degree; in-degree in other stocks' top-10 lists.
- **Should strengthen / weaken:** weakens propagation and drift signals (LC1-LC4, LC58, LC69, post-event drift from other clusters); strengthens short reversal and pairs signals (LC5, LC66), which need attention on both legs.
- **Closest known factor / old idea:** analyst coverage, size; LC23 is the alpha form.
- **Priority:** A. Attention is the stated mechanism of half this file.

#### LCc2 · `news_solo_share` — covered alone or only in lists
- **Thesis:** A firm whose articles mostly name it alone gets dedicated coverage. One that appears mainly in multi-ticker pieces is covered by association, and its own news is processed less.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** `CM` with `n_tickers`, trailing 12 months, by `known`.
- **Construction:** the number of single-ticker articles over all articles naming the stock; NaN below 6 articles; ranked within the month.
- **Variants:** articles with at most 3 tickers as "focused"; a 6-month window.
- **Should strengthen / weaken:** a low solo share strengthens propagation from peers (LC1, LC7, LC8) and the passenger reversal (LC11); a high solo share strengthens own-news drift signals from the news cluster.
- **Closest known factor / old idea:** media coverage. Overlaps with the news agent.
- **Priority:** B.

#### LCc3 · `peer_attention_load` — how busy the stock's media neighbourhood is today
- **Thesis:** Attention to a group is limited. When the neighbours are having extreme days, less of it is left for the stock.
- **Origin:** adapted from Hirshleifer, Lim & Teoh (2009) (from memory).
- **Type · horizon:** conditioner · fast (daily)
- **Inputs:** `NEWS`; `SHOCK`, `VSHOCK`, `nc` to `d`.
- **Construction:** `PM[NEWS](1[SHOCK_j(d) or VSHOCK_j(d)])`, less its mean over `U` that day; also its 5-session sum.
- **Variants:** article-count form: `PM[NEWS]` of `nc_j(d)` over its 63-session mean; on `PRESS[active]` top 20.
- **Should strengthen / weaken:** strengthens drift after the stock's own events (earnings, news, analyst actions) and weakens one-day reversal on the same day. LC14 is the alpha form with price events.
- **Closest known factor / old idea:** market-wide distraction measures (number of same-day announcements).
- **Priority:** A. Local where the published measures are market-wide.

#### LCc4 · `peer_vol_spill` — uncertainty arriving from linked firms
- **Thesis:** A jump in the volatility of the firms a stock is watched or held with raises uncertainty about the stock before its own volatility moves.
- **Origin:** new.
- **Type · horizon:** conditioner · fast
- **Inputs:** `NEWS`, `PRESS[active]` top 20; `x` to `d`.
- **Construction:** `PM[G](ln(sd_5(x_j) / sd_63(x_j)))` less the stock's own `ln(sd_5 / sd_63)`.
- **Variants:** `G` = `NEWS` or `PRESS`; 10-session short window.
- **Should strengthen / weaken:** weakens relative-value and pairs signals against those peers for some days (relations are unstable); strengthens low-volatility and quality tilts; a likely predictor of the stock's own volatility for sizing.
- **Closest known factor / old idea:** volatility spillover models.
- **Priority:** B.

#### LCc5 · `own13f_snapshot_age` — how stale the ownership graph is
- **Thesis:** 13F links are 47 days old when first known and about 140 when replaced. High-turnover holders' books go stale faster.
- **Origin:** new.
- **Type · horizon:** conditioner · slow, with a quarterly saw-tooth
- **Inputs:** snapshot dates; `turnover` per filer.
- **Construction:** (a) sessions since the usable quarter's snapshot (market-wide); (b) per stock, `1 − HP_i((1 − turnover_f)^k)`, with *k* the quarters elapsed since the period end as a fraction: the expected share of the holders' books that has changed.
- **Variants:** (a) alone; (b) alone.
- **Should strengthen / weaken:** weakens every signal in sections B, C and D as it grows. If those signals are not stronger just after a snapshot, they are not about current holdings.
- **Closest known factor / old idea:** none.
- **Priority:** A. A built-in check on the whole ownership family.

#### LCc6 · `ownership_fragility` — concentrated owners with volatile books
- **Thesis:** A stock is fragile when its owners are concentrated or their trading needs are volatile and correlated. Fragility forecasts volatility.
- **Origin:** Greenwood & Thesmar (2011), "Stock price fragility" (checked), with holder-book volatility in place of fund flows.
- **Type · horizon:** conditioner · slow
- **Inputs:** `o_fi` (snapshot); `R_f` over 126 sessions.
- **Construction:** `o_i' Ω o_i`, with `o_i` the vector of `o_fi` over the stock's active holders and `Ω` the 126-session covariance matrix of their `R_f` (shrunk 50% to its diagonal); square root, ranked.
- **Variants:** diagonal `Ω`; `V_fi / ADV_i` in place of `o_fi`; implied flows of LC42 in place of `R_f`.
- **Should strengthen / weaken:** strengthens the pressure signals (LC26-LC31) and short reversal; weakens slow fundamental signals during stress. Predicts volatility for sizing.
- **Closest known factor / old idea:** idiosyncratic volatility, institutional ownership. Overlaps with the holdings agent.
- **Priority:** A.

#### LCc7 · `holder_crowding` — how alike the stock's holders are
- **Thesis:** When a stock's holders hold much the same books as one another, they will want to leave together.
- **Origin:** new; crowded-trade work (from memory).
- **Type · horizon:** conditioner · slow
- **Inputs:** holder weight vectors (snapshot); `o_fi`.
- **Construction:** the `o_fi`-weighted mean, over pairs of the stock's active holders, of the cosine of their weight vectors over `U`; plus the share of `Σ_f o_fi` held by class `HF` of LC34.
- **Variants:** top 10 holders only; active against `HF`.
- **Should strengthen / weaken:** strengthens LC28, LC29, LC40 and LC41, and momentum-crash risk; weakens long-horizon momentum in stressed markets.
- **Closest known factor / old idea:** `dx_hf_crowding_unwind` (the holdings agent's).
- **Priority:** B.

#### LCc8 · `press_holder_concentration` — one holder dominates the stock's ownership links
- **Thesis:** If one filer supplies most of a stock's holder-portfolio weight, the stock's "peers" are that filer's book and its fate is tied to one decision-maker.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** `o_fi` (snapshot).
- **Construction:** the Herfindahl index of `o_fi / Σ_f o_fi` over the stock's active holders.
- **Variants:** the top holder's share; `V_fi / ADV_i` weights.
- **Should strengthen / weaken:** strengthens the holder-level signals (LC27-LC29, LC39), which are sharp when one holder matters; weakens the smooth peer-mean versions (LC26), which then average one book.
- **Closest known factor / old idea:** ownership concentration.
- **Priority:** B.

#### LCc9 · `connectedness_change` — gaining or losing common owners
- **Thesis:** A stock that gains common active owners with other stocks starts to co-move with them more (Antón & Polk). Its beta and its correlations are about to change.
- **Origin:** Antón & Polk (2014) (checked).
- **Type · horizon:** conditioner · slow
- **Inputs:** `FCAP[active]` of quarters *q* and *q*−4 (snapshots).
- **Construction:** the sum of the stock's 20 largest `FCAP` weights, and its change over four quarters; both ranked.
- **Variants:** `COS`; other industries only.
- **Should strengthen / weaken:** a rise weakens price-learned pairs and residual models fitted on the old regime (the stock's factor loadings are moving) and strengthens flow-reversal signals (LC43, LC47). Also an input to covariance forecasts.
- **Closest known factor / old idea:** institutional ownership change.
- **Priority:** B.

#### LCc10 · `peer_liquidity_commonality` — liquidity drying up in the holders' other positions
- **Thesis:** Stocks with common owners share liquidity shocks. Thin trading in the holders' other names warns of thin trading here.
- **Origin:** Koch, Ruenzi & Starks (2016), "Commonality in liquidity: a demand-side explanation" (from memory).
- **Type · horizon:** conditioner · fast
- **Inputs:** `PRESS[active]` top 50; `x`, `dv` to `d`.
- **Construction:** `PM[PRESS](amh_j)`, with `amh_j` = ln of the 5-session mean of `|x_j| / dv_j` less ln of its 63-session mean.
- **Variants:** `av` in place of the Amihud ratio; `NEWS`.
- **Should strengthen / weaken:** strengthens short reversal (liquidity provision pays more) and raises expected cost; weakens fast propagation signals that need to trade into thin markets.
- **Closest known factor / old idea:** the stock's own Amihud illiquidity.
- **Priority:** B.

#### LCc11 · `block_profile` — how many blockholders, and of what kind
- **Thesis:** A stock with several 5% holders that each hold few blocks is in specialists' hands; one whose only blocks belong to holders with hundreds is not.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** live blocks (`known`), including holders with more than 100 blocks.
- **Construction:** three numbers: the count of live blocks; the share of blocked percent held by filers with at most 20 blocks; the share on schedule 13D.
- **Variants:** total blocked percent.
- **Should strengthen / weaken:** strengthens every signal in section D and LC39; the 13D share strengthens event signals from the filings and holdings clusters.
- **Closest known factor / old idea:** institutional and insider ownership.
- **Priority:** C.

#### LCc12 · `corr_peer_turnover` — how fast the stock's statistical peers change
- **Thesis:** A stock whose most correlated peers change at every rebuild has no stable price neighbourhood.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** `CORR` at the last 6 rebuilds.
- **Construction:** 1 minus the mean Jaccard overlap of the stock's top-10 list between consecutive rebuilds.
- **Variants:** top 20; rank-weighted overlap.
- **Should strengthen / weaken:** weakens all price-learned relative value (PX-A's pairs and cluster signals, LC59, LC63, LC64); leaves link-based signals alone, which is their advantage in such names.
- **Closest known factor / old idea:** idiosyncratic volatility; low R² against factors.
- **Priority:** B.

#### LCc13 · `excess_comovement_share` — co-movement that no link explains
- **Thesis:** If most of a stock's strongest correlations are with firms it has no link to, flows drive its price more than fundamentals do.
- **Origin:** new; excess comovement (Barberis, Shleifer & Wurgler 2005, from memory).
- **Type · horizon:** conditioner · slow
- **Inputs:** `CORR` top 20; `K_ij`.
- **Construction:** the `ρ`-weighted share of the stock's 20 correlation peers with `K_ij = 0`.
- **Variants:** model form: the mean residual of `ρ_ij` from a pooled regression on link dummies and weights, fitted at the previous rebuild.
- **Should strengthen / weaken:** strengthens short reversal and LC59; weakens propagation along business links and slow fundamental signals.
- **Closest known factor / old idea:** index and ETF membership effects.
- **Priority:** B.

#### LCc14 · `cross_graph_agreement` — do the sources agree on who the peers are
- **Thesis:** Where every source names the same peers, the stock's category is clear and it is priced against them quickly. Where they differ, it is priced by analogy and late.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** top-10 lists from `SIC3`, `TNIC`, `NEWS`, `CORR`, `own13f`.
- **Construction:** the mean pairwise Jaccard overlap of the lists that exist (at least 3); and the stock's mean `K_ij` over its union of peers.
- **Variants:** without `own13f`, which overlaps with nothing.
- **Should strengthen / weaken:** high agreement strengthens relative-value signals (LC5, LC66, LC72, PX-A pairs); low agreement strengthens propagation and drift (LC58, LC67, LC76).
- **Closest known factor / old idea:** conglomerate and complexity measures.
- **Priority:** A.

#### LCc15 · `combined_centrality` — central or isolated in the combined graph
- **Thesis:** Well-connected stocks get information first; isolated ones lag their industry and the market.
- **Origin:** new; the brief's question on degree and centrality.
- **Type · horizon:** conditioner · slow
- **Inputs:** `SIC3`, `TNIC`, `NEWS`, `TP`, `COMP`, `CORR`, each by its `known`.
- **Construction:** PageRank (damping 0.85) on the mean of the row-normalised adjacency matrices of the graphs, monthly; and an isolation flag: no `NEWS` peers, fewer than 3 `TNIC` peers and a top correlation below 0.3.
- **Variants:** in-degree per graph; without `SIC3`.
- **Should strengthen / weaken:** low centrality strengthens lag-beta and catch-up signals (LC62, LC65, `rx_stat_lagbeta_ind`) and post-event drift; high centrality marks leaders, used in LC62 variant (d).
- **Closest known factor / old idea:** size, analyst coverage; `dx_competition_centrality` (0.61) as an alpha.
- **Priority:** A.

#### LCc16 · `follower_score` — how reliably the stock has followed its leaders
- **Thesis:** A stock that has followed the same leaders for several quarters will go on doing so; one whose leaders change with every estimate has no real leader.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** `LL` at the last 6 rebuilds; the lag betas of LC65.
- **Construction:** the share of the stock's current 5 leaders that were among its leaders at 3 or more of the last 6 rebuilds; and the absolute lag beta on its industry and on its `NEWS` basket, each over its standard error.
- **Variants:** leaders restricted to linked firms (LC61).
- **Should strengthen / weaken:** strengthens every one-day and one-week propagation signal in this file and in LK-E's; weakens one-day reversal, since a follower's move today is partly yesterday's news.
- **Closest known factor / old idea:** price delay (Hou & Moskowitz 2005, from memory).
- **Priority:** A.

#### LCc17 · `graph_basket_r2` — which neighbourhood explains the stock
- **Thesis:** For some stocks the industry explains most of the return; for others the holders' book or the media group does. The graph that explains a stock's past returns is the one whose signals to trust for it.
- **Origin:** new.
- **Type · horizon:** conditioner · slow
- **Inputs:** `SIC3`, `TNIC`, `NEWS`, `PRESSx[active]`, `CORR`; `e` over 252 sessions.
- **Construction:** for each graph, the R² of the 252-session regression of `e_i` on `PM[g](e_j)` (graph as usable on each session); one feature per graph, plus the name of the best.
- **Variants:** incremental R² over the `SIC3` basket.
- **Should strengthen / weaken:** each graph's R² strengthens that graph's signals for the stock, both propagation and relative value. LC48 is the alpha form for the holders' basket.
- **Closest known factor / old idea:** industry R², synchronicity.
- **Priority:** A. Stock-specific weights for LC73.

#### LCc18 · `holder_stress_regime` — the share of active holders in drawdown (market-wide)
- **Thesis:** Pressure signals matter when many funds are under water at once, and are noise in calm periods.
- **Origin:** new.
- **Type · horizon:** conditioner · market-wide daily series
- **Inputs:** `DD_f` of LC28.
- **Construction:** the AUM-weighted share of active holders with `DD_f < −1.5`; and the cross-holder dispersion of `Z_f(21)`.
- **Variants:** class `HF` only.
- **Should strengthen / weaken:** strengthens sections B and D and short reversal; weakens momentum and crowded-long signals.
- **Closest known factor / old idea:** funding-stress indicators from the macro cluster.
- **Priority:** B.

---

## Cross-source ideas

Each needs a source outside this card. One line each, for the cross-source agent.

1. **Earnings along holder links (earnings).** A holder whose other positions reported bad surprises this season is under pressure: `HP_i` of each holder's position-weighted surprise over the last 20 sessions. The old `rx_event_ea_own13f_pre` (0.67) was the simple version.
2. **Distraction at earnings, measured locally (earnings).** Post-earnings drift scaled by `peer_attention_load` (LCc3) on the announcement day, in place of the market-wide count of announcements.
3. **Invisible links and earnings (earnings).** Surprise spillover along text peers split by co-mention (the LC69 split). The old TNIC surprise spillover was weak (0.23); the invisible half may hold what there is.
4. **Co-mention sentiment (news).** Massive's per-ticker `sentiment` on multi-ticker articles from 2021: a pair mentioned with opposite sentiment is a rival pair, with the same sentiment a partner pair. A signed co-mention graph.
5. **Co-mention by channel (news).** Graphs built from one Benzinga channel each (M&A, analyst ratings, earnings, movers). Deal co-mentions should be dropped; analyst-channel co-mentions approximate shared coverage.
6. **A real deal mask (filings and events).** Replace the price-based `DEAL` guard with merger filings, for every block here.
7. **Shared analysts against co-mentions (analyst actions).** Ali and Hirshleifer's shared-coverage graph, recovered from broker actions (`dx_analyst_coaction_graph`, 0.57), intersected with and subtracted from `NEWS`.
8. **Short interest along holder links (short selling).** A rise in short interest across a holder's other positions marks the holder as a target; expect the pressure of LC28 to be stronger.
9. **Insider buying after a fire sale (insider trades).** Insiders buying in names flagged by LC29 or LC31 confirm that the fall was not fundamental.
10. **ETF co-holding (macro and ETFs).** A co-holding graph from ETF baskets, daily and fresh where 13F is quarterly and stale; ETF flow days as the trigger for LC47.
11. **N-PORT monthly holdings (holdings).** The `PRESS` graph from monthly fund holdings with a 60-day lag from 2019-10: tests whether fresher holdings sharpen section B.
12. **13F changes as the realised trade (holdings).** After a pressure event (LC29), the next 13F shows whether the holder sold: a check on the mechanism, and a filter for the rebound leg.
13. **Fundamental similarity against co-holding (fundamentals).** Pairs co-held by concentrated holders that are far apart in fundamentals are held for a theme; pairs that are close are held as substitutes. The LC46 twins split this way.
14. **Macro-beta neighbours against holders (macro).** Holders' books with a common macro exposure (rates, oil) transmit macro shocks to unrelated holdings: `HP_i` of the holder's book beta to a macro factor, times the factor's move.
15. **Material news mask on link reversals (news with language-model scores).** Every relative-value block here, masked where the stock's own news is material: the old library's strongest result (`dx_rev_material_mask_newsgraph`, 1.87).
16. **Analyst revisions of leaders (analyst actions).** Revisions and target changes for the LC8 leaders, passed to their dependants.

## For other agents

**For the other links agent (LK-E):**
- The learned lead-lag direction against the economic direction (customer → supplier): does the statistical leader agree with the filing-based one, and is propagation stronger where they agree?
- LC58, LC67, LC69 and LC71 use LK-E's graphs with an attention or ownership filter. If LK-E proposes the unfiltered versions, test them side by side.
- Rival spillover with the sign learned from past co-movement of the pair (positive for industry-shock pairs, negative for share-stealing pairs).
- Network position from this file's graphs (LCc15) as a filter on customer momentum: isolated suppliers should lag most.

**For PX-A (prices, statistical arbitrage):**
- Partial-correlation (graphical-lasso) peers and co-jump (tail-dependence) peers as price-learned graphs; LC59 to LC64 can be re-run on them.
- The `K_ij` link count as a candidate filter for every pairs idea in `px_stat_arb.md`.

**For the news agent (NW):**
- Passengers in movers lists (articles with 6 or more tickers), which form no edges here.
- LC11, LC22 and LCc2 use the article table day by day; avoid testing them twice.

**For the holdings agent (OW):**
- Window dressing and quarter-end trading in the stock itself; crowding as a level signal.
- LC42 (13F-implied flows) and LCc6 and LCc7 sit on the border with that cluster.

## Open questions and data we lack

**About the card and brief**
- **15:30 timing of one-day link signals.** The card and brief don't say whether the old one-day results (same close) carry over. LC2 is written to measure it. A 15:30 snapshot return for every stock is assumed available for the `[1530]` variants.
- **News article counts.** The card lists the per-session article count under this cluster (2e) but calls news events cross-source (section 4). I treated the article × ticker table as in scope, because the graph is built from it, and flagged the blocks that use it day by day (LC1, LC11, LC15, LC22).
- **Graph caches for the top 2,000** are not built yet, so coverage figures for `PRESS`, `BLOCK` and the research news graph are from the top-1,000 build. Small stocks have fewer articles and fewer 13F holders with at most 500 positions; coverage in tier `S` may be much lower than the card's totals suggest.
- **`own13f` stored edges** use only filers with at most 500 positions, while `_own_build` has seven classes. Blocks here use the research builder; the stored kind is a variant.
- **`mcap_proxy`** affects 18-26% of 2012-2023 `own13f` edges. The research builder drops the flag (`with_mcap`); it would help to keep it there too.
- **The positions cache keeps only ever-member securities.** Holder-level returns and implied flows (LC27, LC28, LC42) therefore miss part of each book. A filer-level "share of AUM covered" column would let us filter.
- **Benzinga's 2018-2021 coverage dip** changes the news graph's density. Any level feature of the graph (degree, heat, theme size) must be compared within a month only.

**Data that would help**
- **Fund type per 13F filer** (hedge fund, mutual fund, pension, index): the classes here are guessed from position count, turnover and concentration. Form ADV, on the holdings card, could supply it.
- **A deal calendar**, to replace the price-based `DEAL` guard.
- **Article ticker order or a primary-ticker flag**, to tell an article's subject from its passengers without the price test of LC11.
- **Shared analyst coverage** as a stored graph: the published benchmark for every momentum-spillover idea (Ali & Hirshleifer).
- **Co-search data** (EDGAR log co-views; ended 2017) and **retail co-holding or watch-list data**: direct measures of co-attention, for which co-mention is a proxy.
- **ETF and index constituents** with weights and dates: passive co-holding is inferred here from large 13F filers.
- **Daily fund flows or monthly holdings before 2019**: the 13F lag is the main weakness of sections B and C.
- **Intraday peer returns** (bars to 15:30 for every stock): needed for the `[1530]` variants, which are where one-day link effects are most likely to live.

## Removed, merged or handed over in the second pass

35 of the 130 first-pass theses. Six more first-pass alphas were kept as conditioners and are counted among the 18.

**Exact repeats of old ideas (3)**
1. One-day news peer spread on days without own news: `rx_news_rev1_nonews`.
2. One-day news peer spread on PMI, cross-SIC or TNIC-intersected graphs: `rx_news_rev1_pmi`, `_xsic`, `_tnic`.
3. Shocks passed along the stored `own13f` graph: `rx_event_shock_own13f_5`; replaced by LC29.

**Plain known factors, on the old screens' evidence (2)**
4. Own return minus the holders'-book return, as a spread or s-score: 0.96 correlated with 21-session reversal in the old work.
5. Plain spread reversal on `FCAP`, `COS` or `NCOM` peers: the old screens found only own reversal. LC43 and LC46 keep the two forms with something new.

**Data can't support (1)**
6. Alphas on the Massive co-mention graph alone: usable only from 2022. Kept as a variant in LC2.

**Removed on the old result (2)**
7. Averages over peers of peers and triadic closure (*i*-*k* and *j*-*k* linked, *i*-*j* not): `dx_two_hop_peers` was negative. LC77 keeps one diffusion form.
8. Mixed two-hop peers (news peers of holders' positions): the same.

**Merged into a surviving thesis (19)**
9. Big-to-small lead on the news graph → LC8 (c).
10. More-covered leads less-covered → LC8 (b).
11. Catch-up on a recency-weighted graph → LC2 (c).
12. Peers' sustained turnover → LC13.
13. Peers in daily winner and loser lists → LC12 (b).
14. Momentum along edges with a rising share → LC19 (d).
15. Themes confirmed by rising correlation → LC19 (e).
16. Holders' hot hands over 63 sessions → LC32 (b).
17. Holders' books near their 52-week highs → LC18 (c).
18. Breadth of a holder's losses → LC27 (d).
19. High-turnover holders: propagate, then fade → LC34 (b).
20. Redemption calendar for drawdown overhang → LC28 (d).
21. Channel rotation by trailing performance → LC73 (d).
22. Roughness against the combined graph → LC72 (e).
23. Hot pairs (co-held and co-covered) joint reversal → LC43 (c).
24. News links without common owners → LC71 (c).
25. Bellwethers by lead-lag out-degree within a group, and edge persistence → LC61 (c).
26. Liquid leads illiquid; central leads peripheral → LC62 (b), (d).
27. Flow-day co-moves between unlinked pairs → LC59 (b).

**Handed to another agent (6)**
28. Passengers in movers lists → NW.
29. Window dressing in the stock itself → OW.
30. Crowded-ownership premium as a level alpha → OW (kept here as conditioner LCc7).
31. Partial-correlation peers → PX-A.
32. Co-jump network → PX-A.
33. Learned lead-lag direction against customer → supplier → LK-E.

**Infrastructure, not a thesis (2)**
34. A universal fallback peer set to fix coverage: the fill rule in the definitions does this.
35. Own-minus-news-peer spread after hedging the correlation basket: a control, used in LC72.

**Kept as conditioners rather than alphas:** snapshot refresh (LCc5), solo-coverage share (LCc2), liquidity commonality (LCc10), the excess-comovement model (LCc13), isolated-stock lag (LCc15), lead-lag edge persistence (LCc16).

