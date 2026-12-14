# Daily ideas: overnight build, 2026-12-13/14

This build covers the shortlist of 48 plus every other catalogue idea that is buildable with data on disk and no LLM calls. Five groups ran it. Everything is in-sample (2012-2019): no pseudo-holdout, no combiner and no LLM calls.

**Testing protocol.** Each idea was evaluated on a 6-cell grid: about 0.5×, 1× and 2× of its key parameter, crossed with the rank and z transforms. Verdicts:

- **promising**: median gross Sharpe ≥ 0.5, min > 0 and base IC t ≥ 2;
- **spiky**: max ≥ 0.5, but median < 0.5 or min ≤ 0;
- **weak**: median between 0 and 0.5;
- **dead**: median ≤ 0;
- **redundant**: flagged when R² against the existing library is ≥ 0.5.

Gross Sharpe is taken at the headline half-life.

| group | report | ideas (grids) | promising | spiky | weak | dead |
|---|---|---|---|---|---|---|
| EV: insiders, filings, earnings, news | [ev_events.md](ev_events.md) | 52 + 2 rebuilds | 4 | 23 | 13 | 14 |
| EV2: leftovers and conditioned variants | [ev2_events.md](ev2_events.md) | 18 | 1 (diagnostic) | 4 | 6 | 2 + 5 rejected |
| FN: fundamentals, text, capital, alt data | [fn_fundamentals.md](fn_fundamentals.md) | 57 | 4 | 8 | 19 | 20 |
| FL: short selling, ownership, flows | [fl_flows.md](fl_flows.md) | 59 | 10 (8 redundant) | 8 | 18 | 17 |
| PX: price, microstructure, seasonality | [px_price.md](px_price.md) | 42 + 2 post-hoc | 13 (7 redundant) | 6 | 14 | 9 |

In all, that is about 230 grids and about 1,400 evaluated alphas. Each group report has per-cell statistics, a note per idea, point-in-time caveats and a not-built list.

## Tier A: promising and new

These pass the rule and overlap little with the existing library.

| idea | alpha | group | gross SR, med / min / max | base IC t | net | R² vs library |
|---|---|---|---|---|---|---|
| Risk-factor text change (TX1) | `dx_rf_change` | FN | 0.77 / 0.42 / 1.05 | 2.2 | 0.09 | 0.03 |
| Geographic-segment momentum (SG1/L2) | `dx_geo_segment_mom` | FN | 0.76 / 0.60 / 1.04 | 4.6 | 0.17 | 0.04 |
| Intraday slot momentum (M1) | `dx_slot_momentum` | PX | 0.73 / 0.59 / 0.87 | 3.0 | 0.53 | 0.46 |
| Industry-level return seasonality (C7) | `dx_factor_seasonality` | PX | 0.72 / 0.64 / 0.80 | 2.8 | 0.09 | 0.19 |
| 13F filing-day copycat (O5) | `dx_filing_day_copycat` | FL | rank cells 0.69-0.71 | 3.2 | 0.23 | low |
| Retail herding split (M5) | `dx_retail_herding_split` | PX | 0.66 / 0.46 / 0.73 | 2.6 | −0.65 | 0.19 |
| Tax surprise (FN4) | `dx_tax_surprise` | FN | 0.53 / 0.41 / 0.88 | 3.7 | 0.03 | 0.09 |
| Basket footprint reversal (M4) | `dx_basket_footprint_rev` | PX | 0.51 / 0.22 / 0.77 | 3.4 | −1.85 | 0.12 |
| Hedge-fund crowding unwind (O12) | `dx_hf_crowding_unwind` | FL | 5 of 6 cells 0.83-0.96 | 2.4 | n/a | low |
| Cash-flow surprise in the 10-Q (EA15) | `dx_cfo_surprise_10q` | EV | 0.91 / 0.59 / 1.04 | ≥ 2 | 0.33 | 0.51 |
| Insider sell clusters, fixed build (IN6b) | `dx_insider_sell_cluster_ev` | EV | 0.62 / 0.42 / 0.75 | 3.8 | −0.22 | 0.24 |

Notes on Tier A:

- **Hedge-fund crowding unwind (O12):** positive in every year.
- **Cash-flow surprise (EA15):** R² sits on the redundancy line, but the library-residual Sharpe is still 0.46. The edge comes from 10-Qs filed together with the earnings release; late 10-Qs show none (EV2, 0.18).
- **Insider sell clusters (IN6b):** rebuilt after the v1 construction flaw (see "Lessons"), so it is not a blind test. Library-residual Sharpe 0.91.
- **Correlations:** the new PX and FL books have daily P&L correlations of at most 0.3 with each other.

## Tier B: robust in every cell, but base IC t below 2

These are mostly sparse event books. For them, rank IC on the neutralised score understates the effect, so the IC part of the rule is conservative here.

| idea | alpha | group | gross SR, med / min / max | net | notes |
|---|---|---|---|---|---|
| Rumour fade (NW6) | `dx_rumor_fade` | EV | 1.33 / 0.13 / 1.45 | 1.02 | Event study: 2,166 events, −0.88% over 10 days (t −4.1). The fade is intraday and survives next-open entry. Weaker in 2017-19. |
| Short-volume ratio excluding retail (S2) | `dx_svr_ex_retail` | FL | 1.16 / 1.07 / 1.23 | 0.71 | IC t 1.99; turnover 2-4%. S1 is the same signal. 2018 was a losing year. |
| Acquirer pays in stock (EV10) | `dx_acquirer_stock_deal` | EV | 0.96 / 0.80 / 1.18 | 0.51 | |
| Patent grants with low attention (PT2) | `dx_patent_grant_low_attn` | FN | 0.83-1.14 | 0.74 | IC t 0.8 |
| 13G→13D switches and 5% exits (O14) | `dx_stake_switch_exit` | FL | 0.65-1.08 | 0.80 | Positive every year |
| Insider silence (IN3) | `dx_insider_silence` | EV | 0.76 / 0.45 / 0.90 | 0.49 | |
| Government-contractor distress (EV1) | `dx_gov_distress_score` | EV | 0.72 / 0.27 / 0.99 | 0.55 | |
| 52-week-high cross event (P4) | `dx_hi52_cross_event` | PX | 0.69 / 0.65 / 0.75 | 0.08 | IC t 0.2 |
| Recall clusters (HC8) | `dx_recall_cluster` | FN | 0.53-0.82 | 0.66 | |
| Price-target reversal with momentum (AN2) | `dx_pt_rev_mom` | EV | 0.57 / 0.37 / 0.85 | 0.56 | |

**Post-hoc variants.** These were designed after seeing a first result, so they need the pseudo-holdout before anyone relies on them:

- `dx_slot_momentum_open`: the 09:30-10:00 slot only; 1.13 / 0.97 / 1.22, net 0.90.
- `dx_vwap_twap_rev`: M11 with the sign flipped; 0.52 / 0.49 / 0.58.

## Strong but redundant: use as combiner inputs, not new alphas

- **Reversal gates (PX K4, K5, K16, K19).** Every gate worked in its stated direction and adds about 0.2 Sharpe over its ungated reversal. But R² against `rev_1d` / `rev_5d` is 0.75-0.96, so these are interaction features for the combiner.
- **Close duplicates of existing alphas:**
  - `dx_sbc_adjusted_quality` duplicates `cash_prof` (correlation 0.95);
  - `dx_auction_dislocation_lag`, `dx_dark_inst_shock` and `dx_factor_daily_continuation` each duplicate an existing ix/rx alpha;
  - `dx_news_price_divergence` (NW5) is reversal.
- **O2 ownership-pressure cuts.** `own_press_stress` makes 1.23 gross while trading only 41% of days. That makes it an overlay on `rx_own_press`, not a new alpha.

## Wrong sign: not flipped, candidates for fresh pre-registered tests

- **AT1, abnormal Wikipedia attention:** −0.97 to −1.19 in every cell and negative every year. Attention predicts *higher* returns.
- **S13, heavily shorted names into the weekend:** IC t −5. They do worse from Thursday to Friday.
- **F9 / F10, convertible and secondary offerings:** prices keep falling after issuance instead of recovering.
- **Other reversed results:**
  - S6, the Rule 201 trigger;
  - R9, inflation beta;
  - S14, ex-dividend short covering;
  - M11, VWAP/TWAP accumulation;
  - M7, jump drift (intraday jumps reverse);
  - FN5 and TX12.

## Lessons for the toolkit

1. **The z transform empties sparse signals.** Winsorising at 1/99% across mostly-zero scores clips every event to zero, so several sparse ideas had empty z cells. Those ideas were judged on rank cells under a rule set before evaluation. Suggested fix: winsorise only the non-zero values, or skip winsorising when more than 90% of values are zero.
2. **Smoothing can manufacture an edge.** For F7 and S13, the unsmoothed (h0) gross Sharpe is −0.07 and −1.49, yet the 20-day half-life headline is positive. The reverse also happens: C1, weekday seasonality, is 1.40 unsmoothed but smoothing turns it into momentum. Suggested fix: print h0 next to the headline in the verdict and require them to agree in sign.
3. **Never residualise a sparse score across the whole cross-section.** It gives every non-event name a small dense exposure, and the rank transform then sorts the book by it. IN6 v1 became momentum (R² 0.93); NW4 had the same flaw but stayed dead after the fix. The `resid_events` helper in `dx/_ev_common.py` residualises event names only.
4. **The candidate pool can leak.** F1 (S&P 500 inclusion) picked its "eligible non-members" from the names the changes table knows about, which are mostly future additions (1.23 gross). The point-in-time rebuild (`fl_events.sp500_members_pit`) leaves −0.07. `r2_flows.sp500_members` itself is fine for its intraday uses, since membership is public on each date.
5. **Small library R² is noise.** The regression runs on about 250 alphas over about 2,000 days, so R² around 0.1 means nothing.
6. **Overnight eval deadlock, now fixed.** Several pooled runs could tie up all 3 evaluation slots with idle workers. In `library.run`, each worker now takes one batch and exits (`max_tasks_per_child=1`).

## Not built, and what would unlock it

- **Needs LLM calls** (after the OpenRouter top-up): TX6, TX7, TX9, TX11, GV4, EV3, EV8.
- **Data not point-in-time on disk:**
  - HC3, HC4: the trials snapshot is from 2026;
  - FN3: ASC 606 only from 2018;
  - FB7: comment-letter release dates;
  - EV7: the Form 10 parent mapping;
  - F4: point-in-time market caps for all US stocks;
  - L4: director data;
  - EA12: a scheduled earnings calendar.
- **Can't be tested in the current evaluator:**
  - K1/K2/K10, whole-book scaling over time (the evaluator rescales gross exposure daily);
  - P6, share-class spread (only primary classes are traded).
- **Not built for other reasons:** CA4, CA5, CA8, PT3, PT4, HC7, L8, P7, M10, V5 (low conviction, heavy builds or missing inputs; see the group reports).
