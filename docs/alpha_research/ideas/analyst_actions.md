# Alpha ideas: analyst actions (AN)

*Ideation agent AN, 2026-12-16. Written before any data was seen, with no knowledge from 2024 on. First pass: 173 ideas. Second pass: 91 theses and 17 conditioners survive; the 65 removed or merged are listed at the end. Only the structured fields of the data card are used; no headline or article text is quoted anywhere.*

*Naming note: the IDs AN1-AN91 below are new. The old library also used the labels AN1-AN4 for its four direct analyst ideas; those are referred to here only by their `dx_` names.*

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 0 | 6 | 12 | 3 | 21 |
| Reversal and overreaction | 1 | 5 | 0 | 0 | 6 |
| Event-driven | 4 | 16 | 27 | 2 | 49 |
| Relative value and pairs | 0 | 0 | 9 | 0 | 9 |
| Risk premia and quality | 0 | 0 | 3 | 3 | 6 |
| **Total** | **5** | **27** | **51** | **8** | **91** |

Conditioners (17) are listed separately after the theses. Priorities: 11 A, 49 B, 31 C.

Sections: A rating changes (AN1-23) · B rating levels, needs a parser extension (AN24-31) · C price targets (AN32-56) · D brokers (AN57-67) · E coverage and attention (AN68-77) · F analyst response to price shocks (AN78-82) · G spillovers (AN83-88) · H timing within the day (AN89-90) · I combined flow (AN91).

## Shared definitions

Every thesis refers to these. An implementer should build them once. Items marked **[build]** need work beyond the existing parser.

**G0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use daily bars through *t*−1 and any item whose known session is ≤ *t*. `r_on[t]` (previous close to the open of *t*) is known by 15:30 and may be used in row *t* only where a thesis says "uses today's open". The 15:30 price is not in the daily panel; variants that need it are marked "15:30 price". A quantity containing the full return of session *k* is first usable in row *k*+1.

**G1. Item table `IT`.** Rebuild `analyst_articles(2010-01-01, 2023-12-31)` (the cache stops at 2019). 2010-2011 serve only as history. Add:
- `k`: the known session (15:30 rule on `ny`; equals `news_tickers.known` for the same `id`).
- `slot`: `PRE` if published after 16:00 of the previous session and before 09:30 of `k` (weekend and holiday items included); `INTRA` if 09:30 ≤ time < 15:30 on `k`; `LATE` if 15:30 ≤ time < 16:00 on the session before `k`.
- **Company mapping:** an item applies to every panel security with the same `cik` as the tagged security (both share classes).
- **Deduplication:** among rows with the same (company, `broker` ≠ "", `k`) keep the latest `ny`; fill its null `action`, zero `pt_dir` and NaN `pt_new`/`pt_old` from the earlier rows of the group. Rows with `broker` = "" are deduplicated on (company, `k`, `action`, `pt_dir`, `pt_new`) and count as anonymous brokers, at most one per company-session.
- **Event flags:** `UP` (action +1), `DN` (−1), `INIT` (2), `MAINT` (0), `NOACT` (null). `RC` = `UP` or `DN`, with sign `a` ∈ {+1, −1}. `PTU` (pt_dir +1), `PTD` (−1). Note that `NOACT` rows with a broker and `pt_dir` ≠ 0 are target-only changes (the parser finds the broker from verbs such as raise or lower but sets no action); they are a large, usable class.
- **Signed item:** `e` = `a` for an `RC` row, otherwise `pt_dir` (0 if neither).
- Broker-based theses use rows with `broker` ≠ "" only, and report 2012-2020 and 2021-2023 separately, because the share of rows with a broker drops at the 2021-Q2 format change. Theses that don't need the broker use all rows.
- Events are built for all securities; scores are kept for universe members only.

**G2. Prices.** `cum[t]` = cumulative product of `split` through *t*, exactly as the old code (`_ev_news.target_panels`). `P[t] = close[t] / cum[t]` is the split-adjusted close. The implementer should confirm the direction on one known split before use. *(Implementation note, AN1 2026-12-19: the direction above is backwards. `close / cum` drops by the split factor squared at a split; the split-adjusted close is `P = close × cum`, checked on AAPL 2014-06-09 and 2020-08-31. The helpers in `r2/analyst_actions.py` use `close × cum`.)* Across days use `logp` for returns and `P` only against targets.

**G3. Returns and volume.**
- `ar[t]` = `ret[t]` minus the equal-weighted mean `ret[t]` of universe members in the same `sic2` (at least 8 names; else all members). `ar_on[t]` is the same on `r_on`.
- `σ[t]` = std of `ar` over *t*−63 … *t*−1; `σ_on[t]` the same on `ar_on`. `z[t] = ar[t] / σ[t]`.
- `CAR(a, b)` = sum of `ar` over rows *a* … *b*.
- `dv63[t]` = mean dollar volume over *t*−63 … *t*−1. `mcap` = point-in-time market cap.
- `rk(x)` = cross-sectional percentile rank among members on the date.
- For an item with known session `k`: the **gap** `G0 = ar_on[k]` (usable in row `k`; meaningful for `PRE` and `LATE` items) and the **day-0 reaction** `R0 = ar[k]`, `zR = R0 / σ[k]` (usable from row `k`+1).

**G4. From an event to a daily score.** A value *x* is placed at a start row *s* (default *s* = `k`, i.e. trade at the close of the known session).
- `HOLD(x, s, H)`: the score is *x* in rows *s* … *s*+*H*−1.
- `DECAY(x, s, H)`: the score is *x*·(1 − (*t*−*s*)/*H*) in the same rows.
- `EW(x, hl)`: exponentially weighted sum of a daily series with half-life `hl` sessions.
- Overlapping events on one company are summed, unless a thesis says the latest replaces.
- Names with no live event have score 0. Scores with both signs are standardised across the names with a non-zero score that day (winsorised at ±3); on days with fewer than 20 such names the score is 0 for all. Scores with one sign only (e.g. initiations) are left as they are, 0 elsewhere.
- "Carried daily" means a level recomputed every row, ranked across the names that have it; names without it get no position.

**G5. Coverage.** `NB[t]` = number of distinct brokers (`broker` ≠ "") with any item on the company with `k` in *t*−251 … *t*. `NI_w[t]` = number of deduplicated items (all rows) with `k` in *t*−*w*+1 … *t*. Raw counts are never compared across years: they are ranked within the date, or divided by the company's own trailing level.

**G6. Targets.**
- **Valid target:** `pt_new` finite and > 0, with `pt_new / close[k−1]` (both as stated; split-adjust both if a split falls on `k`) inside [0.2, 5]. Anything else is treated as a parse error and set missing.
- `T = pt_new / cum[k]`. **Upside at issue** `U = T / P[k−1] − 1`.
- **Old target `T0`**, in this order: (a) the headline `pt_old`, same basis as `pt_new`; (b) **[build]** a fixed text rule: the existing `_FROM_TO` / `_TO_FROM` patterns applied to the teaser, then to the first 600 characters of the body, accepted only if the "to" amount equals the headline `pt_new` within $0.01; (c) the same broker's previous valid target on the company, known at least one session and at most 400 calendar days earlier, split-adjusted. If `pt_dir` ≠ 0 and sign(`T − T0`) ≠ `pt_dir`, drop `T0` (an intermediate item was missed). The **base chain is (a) then (c)**; "+text" means (a), (b), (c). Each target thesis says which.
- `dT = ln(T / T0)`, clipped to ±0.7; |`dT`| < 0.01 counts as unchanged.
- `gapP = ln(P[k−1] / P[k0−1])`, the stock's move since the broker's previous item with a target, where `k0` is that item's known session (missing if the broker has none within 400 days).
- **Live target book** at *t*: for each company and broker, the latest valid `T` with `k` ≤ *t* and age ≤ *A* sessions (*A* = 126 unless stated). `TPn`, `TPmean`, `TPmed`, `TPhi`, `TPlo`, `TPsd` are taken over the book. **Consensus upside** `IU[t] = TPmed[t] / P[t−1] − 1`, clipped to [−0.9, 3], needs `TPn` ≥ 2.

**G7. Prompt flags** for an item with known session `k`. These are proxies built inside this cluster; the exact earnings-calendar version is a cross-source idea.
- `MOVE`: max(|`z[k−1]`|, |`z[k−2]`|) ≥ 2.
- `NEWS`: at least one Benzinga article on the security with `n_tickers` ≤ 2, in none of the six analyst channels nor `analyst color`, with `known` in {`k`−2, `k`−1, `k`} and `published` earlier than the item.
- `ERN`: the same, restricted to articles in channel `earnings` or `guidance` (a proxy for a results day).
- `QUIET` = none of the three. `PROMPTED` = `MOVE` or `ERN`.

**G8. Broker statistics** as of row *t*, using only events fully realised by *t*−1.
- **Eligible broker:** at least 30 deduplicated items in the trailing 504 sessions (this removes parse-noise keys).
- `SK_rc(b, t)` (rating-change skill): over the broker's `RC` events with `k`+*h* ≤ *t*−1 and `k` ≥ *t*−756, the mean of `a × CAR(k+1, k+h)`, *h* = 21, multiplied by *n*/(*n*+30). The return starts at `k`+1, after our trade at the close of `k`, so it measures the drift we could have earned.
- `IM_rc(b, t)` (impact): the mean of `a × ar[k]` over the same events.
- `SK_pt(b, t)`: as `SK_rc`, on target changes with |`dT`| ≥ 0.03, signed by `dT`.
- `OPT(b, t)`: the broker's median `U` over its valid targets in the trailing 252 sessions (at least 20): its house optimism.
- `UPSHARE(b, t)`: the share of `UP` among the broker's `RC` events in the trailing 504 sessions (at least 10).
- Percentile ranks of these across eligible brokers are written `pct(·)`.

**G9. Rating level [build, open field].** A fixed extraction rule, to be written and frozen before any return is looked at. Map the rating phrase in the headline to a 5-point level, longest phrase first, case-insensitive:
- +2: strong buy, conviction buy, top pick;
- +1: buy, outperform, overweight, positive, accumulate, add, market outperform, sector outperform, speculative buy;
- 0: neutral, hold, equal-weight, market perform, sector perform, in-line, peer perform, sector weight, market weight, perform, mixed, fair value;
- −1: underperform, underweight, sell, reduce, negative, market underperform, sector underperform;
- −2: strong sell.

For upgrades and downgrades that state both ratings, `L_old` and `L_new`; with one rating, `L_new` only (and `L_old = L_new − a` on the 3-point scale). For maintains and initiations, `L_new`. `L3 = sign(L)`. **Live rating book** at *t*: each broker's latest `L3` on the company, age ≤ 504 sessions (a later item without a level keeps the previous level). `RLn`, `RLmean`, `%buy`, `%sell` are taken over it. Report the share of items with a level found, by year.

**G10. Peer sets.**
- `CORR10(i)`: the 10 universe members in the same `sic2` with the highest correlation of `ar` with *i* over the 252 sessions to the last month end; used the following month.
- `COCOV` graph (shared brokers): at each month end, weight `w_ij` = Σ over brokers *b* with an item on both *i* and *j* in the trailing 504 sessions of `idf_b = ln(N / n_b)`, where `n_b` is the number of companies broker *b* had items on and *N* the number of companies with any item. Keep each company's top 20 peers and normalise their weights to sum to 1. Used from the next session.

---

## A. Rating changes

#### AN1 · `rc_quiet_signed` — Quiet upgrades and downgrades, both sides
- **Thesis:** A rating change that follows no news and no price move is the analyst's own information rather than an echo, and the market absorbs it over weeks. The old library tested only the downgrade side with an earnings-calendar filter; this uses both sides and a news-and-price definition of "quiet".
- **Origin:** adapted from Altınkılıç & Hansen 2009 (checked) and Li, Ramesh, Shen & Wu 2015 (checked, abstract only); Womack 1996 (from memory).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `IT` `RC` rows (known at `k`); G7 flags (article `known` and `published`; bars to `k`−1).
- **Construction:** for each `RC` event with `QUIET`: *x* = `a`. If several brokers act on one company in session `k`, *x* = sign of the sum of `a`. Score = `DECAY(x, k, 21)`; G4.
- **Variants:** *H* ∈ {10, 21, 42}; up leg and down leg separately; quiet by price only (not `MOVE`), without the news filter; weight *x* by 1/√(1 + `NB`). Expect *H* = 21 with the full `QUIET` filter strongest, and the down leg stronger than the up leg.
- **Predictions:** positive. Stronger in ranks 1,001-2,000, where `NB` ≤ 5, and for downgrades; most of the drift in the first 10 sessions. Doubt it if the `PROMPTED` complement drifts just as much (the filter adds nothing) or the up leg has the wrong sign in both sub-periods.
- **Closest known factor / old idea:** `dx_analyst_down_drift` (0.87). Adds the upgrade side, a quiet filter built from news inside this cluster, the smaller half and 2020-2023.
- **Priority:** A — the strongest old direct result, extended on three sides.

#### AN2 · `rc_capitulation_fade` — Rating changes that chase a large move
- **Thesis:** A downgrade issued after the stock has already fallen hard tells the market nothing new. It marks the point where the last holders give up, and part of the fall reverses. The mirror holds for upgrades after a jump.
- **Origin:** adapted from Altınkılıç & Hansen 2009 (checked) and Conrad, Cornell, Landsman & Rountree 2006 (checked); the reversal reading is new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `RC` rows; bars to `k`−1.
- **Construction:** `pre = CAR(k−3, k−1) / (σ[k−1]·√3)`. For `DN` with `pre` ≤ −2: *x* = +min(|`pre`|, 5)/2. For `UP` with `pre` ≥ +2: *x* = −min(`pre`, 5)/2. Score = `DECAY(x, k, 10)`.
- **Variants:** start at `k`+1; *H* ∈ {5, 10, 21}; "late" chasers, with `pre` measured over `k`−10 … `k`−4; require at least 2 brokers acting together. Expect the multi-broker version strongest.
- **Predictions:** positive (long the stock downgraded after the fall). Stronger in ranks 1-1,000 and when several brokers downgrade together; weaker or negative in the smaller half, where bad news drifts. Doubt it if the sign is negative in both halves: then chasing downgrades confirm news, and the idea should be recorded as drift.
- **Closest known factor / old idea:** short-term reversal, conditioned on an analyst event. The old idea excluded these events; this trades them.
- **Priority:** B — clear story, direct opposite of AN1 on the complementary sample.

#### AN3 · `rc_contra_return` — Rating changes against the stock's own trend
- **Thesis:** Analysts usually upgrade winners and downgrade losers. Upgrading a six-month loser or downgrading a winner is costly if wrong, so it carries more information.
- **Origin:** adapted from Jegadeesh, Kim, Krische & Lee 2004 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows; `logp` to `k`−1.
- **Construction:** `m = rk(logp[k−1] − logp[k−127]) − 0.5`. *x* = `a` × max(0, −2·`a`·`m`): an upgrade of a loser gets +2|`m`|, a downgrade of a winner −2|`m`|, with-trend actions 0. Score = `DECAY(x, k, 42)`.
- **Variants:** trend over 63, 126, 252 sessions; binary (bottom or top third); the with-trend complement as a separate score, expected weaker. Expect 126 strongest.
- **Predictions:** positive. Stronger for `QUIET` events and for downgrades of winners. Doubt it if with-trend actions drift more than contrarian ones.
- **Closest known factor / old idea:** momentum, with the opposite exposure on the event; none in the old library.
- **Priority:** B — uses the analyst's reputational cost as a conviction filter.

#### AN4 · `rc_against_crowd` — Rating changes against other brokers' recent actions
- **Thesis:** An upgrade while other brokers have been downgrading is a move away from the consensus drift. Herding theory says such moves reveal private information; moves with the crowd may only be herding.
- **Origin:** adapted from Jegadeesh & Kim 2010 (checked); they use the consensus level, this uses the flow of other brokers' actions.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows with a broker.
- **Construction:** `crowd` = mean of `a` over the other brokers' `RC` events on the company in `k`−126 … `k`−1 (0 if none). *x* = `a` × (1 − `a`·`crowd`), i.e. weight 2 when the crowd was fully opposite, 1 with no prior actions, 0 when fully the same way. Score = `DECAY(x, k, 42)`.
- **Variants:** window 63, 126, 252; crowd from other brokers' `pt_dir` (more data); require at least 2 prior actions. Expect the `pt_dir` crowd strongest because it is better populated.
- **Predictions:** positive, with the against-crowd events also showing the larger day-0 reaction. Doubt it if the with-crowd weighting does better.
- **Closest known factor / old idea:** none old. Overlaps AN11 (path-dependent version).
- **Priority:** B — herding had not been tested at all.

#### AN5 · `rc_reaction_confirmed` — Rating changes that visibly move the price
- **Thesis:** Only a minority of rating changes move the price noticeably. Those are the ones investors judged to be news, and news of that size is absorbed over several days rather than one.
- **Origin:** adapted from Loh & Stulz 2011 (checked).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `RC` rows; `ar[k]`, `σ[k]` (usable from `k`+1).
- **Construction:** if sign(`zR`) = `a` and |`zR`| ≥ 2: *x* = `a` × min(|`zR`|, 6); otherwise 0. For `LATE` items use `ar[k−1] + ar[k]`. Score = `DECAY(x, k+1, 21)`.
- **Variants:** threshold 1.5, 2, 3; *H* ∈ {5, 21, 42}; gap-only version for `PRE` items, with `ar_on[k]/σ_on[k]` in place of `zR` and start row `k` (uses today's open). Expect threshold 2, *H* = 21.
- **Predictions:** positive. Stronger in the smaller half. Doubt it if a placebo of ≥2σ days without any analyst item, matched on |`z`|, continues as much: then it is generic jump continuation.
- **Closest known factor / old idea:** continuation after large one-day moves. Adds the analyst event as the cause and a matched placebo.
- **Priority:** B — AN5 and AN6 are opposite readings of the same events; the data decide.

#### AN6 · `rc_muted_reaction` — Rating changes the market barely noticed
- **Thesis:** When investors aren't paying attention, a rating change gets a small first-day reaction and little extra volume, and the rest of the adjustment arrives later.
- **Origin:** adapted from Loh 2010 (checked).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `RC` rows; `ar[k]`, `dv[k]` (usable from `k`+1); `dv63`, `mcap`.
- **Construction:** `av = dv[k] / dv63[k]`. Muted if `av` < 1.5 and −1 < `a`·`zR` < 1. *x* = `a` for muted events. Score = `DECAY(x, k+1, 21)`.
- **Variants:** attention by prior turnover instead (bottom third of `dv63·252/mcap`), which is known before the event, so start at `k`; both conditions together; *H* ∈ {10, 21, 42}. Expect the prior-turnover version to be the cleaner test.
- **Predictions:** positive, and larger per event than the non-muted complement. Stronger in the smaller half and on Fridays. Doubt it if muted events drift less than loud ones: then information content, not attention, drives the drift and AN5 wins.
- **Closest known factor / old idea:** none old. Overlaps low-turnover effects.
- **Priority:** B — a published mechanism never tried here.

#### AN7 · `rc_market_disagrees` — Stock moves against the rating change
- **Thesis:** When a stock falls at least 1σ on an upgrade day, or rises on a downgrade day, the market and the analyst disagree. Either other news dominated and the analyst is stale, or the market is slow. The test says which.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** `RC` rows; `zR` (from `k`+1); G7 flags.
- **Construction:** *x* = `a` if `a`·`zR` ≤ −1, else 0 (sign convention: the analyst is right). Score = `DECAY(x, k+1, 10)`.
- **Variants:** *H* ∈ {5, 10, 21}; threshold −1, −2; `QUIET` events only (the purest disagreement); `PROMPTED` only.
- **Predictions:** sign undecided. Prior: negative for `PROMPTED` events (the market is trading the news) and mildly positive for `QUIET` events. Doubt it if both are indistinguishable from zero.
- **Closest known factor / old idea:** short-term reversal on the event day (the positive reading is a reversal bet).
- **Priority:** C — sign uncertain, but cheap and it informs AN5 and AN6.

#### AN8 · `rc_gap_overshoot` — Large opening gaps on pre-open rating changes
- **Thesis:** A pre-open rating change in a less liquid name opens with a gap pushed by the broker's clients and by attention-driven buying. Part of that is price pressure, and early-informed traders sell into it; it reverses within days.
- **Origin:** adapted from Kadan, Michaely & Moulton 2018 (checked); attention buying from Barber & Odean 2008 (from memory).
- **Type · horizon:** reversal · days
- **Inputs:** `PRE`-slot `RC` rows; `ar_on[k]` (uses today's open), `σ_on`.
- **Construction:** `g = a × ar_on[k] / σ_on[k]`. If `g` ≥ 3: *x* = −`a` × min(`g`, 8)/4; otherwise 0. Score = `HOLD(x, k, 3)`.
- **Variants:** threshold 2, 3, 4; *H* ∈ {2, 3, 5}; ranks 1,001-2,000 only; upgrades only (attention buying is one-sided). Expect small-half upgrades strongest.
- **Predictions:** positive (the gap fades) in the smaller half and for upgrades; zero or continuation in the larger half. Doubt it if large gaps continue in the smaller half too: then they belong to AN5.
- **Closest known factor / old idea:** overnight-gap reversal; none old on analyst events.
- **Priority:** B — uses the exact timestamps, which is this data's edge over I/B/E/S.

#### AN9 · `rc_cluster` — Several brokers changing rating the same way within days
- **Thesis:** Two or more brokers moving the same way within a week signals a real shift in the company, not one analyst's view, and consensus shifts are absorbed slowly.
- **Origin:** new (related: Barber, Lehavy, McNichols & Trueman 2001 on consensus changes, from memory).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `RC` rows with a broker.
- **Construction:** `c5[t]` = (distinct brokers with `UP`) − (distinct brokers with `DN`) on the company over *t*−4 … *t*. The event row *s* is the first row where |`c5`| ≥ 2; *x* = `c5[s]` clipped to ±4, updated (replaced) if |`c5`| grows in the next 5 rows. Score = `DECAY(x, s, 42)`.
- **Variants:** cluster window 3, 5, 10; clusters where every member is `QUIET` (rare; strongest by the story) versus `PROMPTED` clusters; *H* ∈ {21, 42, 63}.
- **Predictions:** positive. Stronger for downgrade clusters and for clusters without a results day. Doubt it if lone leaders (AN10) drift more per event, or if nothing is left after controlling for the prior month's return.
- **Closest known factor / old idea:** momentum (clusters follow price moves); none old.
- **Priority:** B — tests "consensus shift" against "herd" directly with AN10.

#### AN10 · `rc_leader_follower` — First movers against followers
- **Thesis:** The first broker to change its rating after a quiet spell brings information. Brokers that follow within days mostly herd. Leaders should drift; followers shouldn't.
- **Origin:** adapted from Cooper, Day & Lewis 2001 (from memory) and Jegadeesh & Kim 2010 (checked).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `RC` rows with a broker.
- **Construction:** `lead` = no same-direction `RC` by another broker on the company in `k`−21 … `k`−1. `follow` = at least one in `k`−5 … `k`−1. Base score = `DECAY(a·1(lead), k, 21)`. The follower score `DECAY(a·1(follow), k, 21)` is reported separately.
- **Variants:** quiet window 10, 21, 63; add +0.5·`a` to a leader's score from the row a follower appears (the leader was validated); weight all of a broker's actions by its leader share over the trailing 504 sessions. Expect the 21-session leader definition strongest.
- **Predictions:** leaders positive, followers near zero. Stronger in the smaller half. Doubt it if followers drift more (then consensus-building, AN9, is the right story).
- **Closest known factor / old idea:** none old.
- **Priority:** B — the brief flags herding as untested.

#### AN11 · `rc_turning_point` — First upgrade after a run of downgrades
- **Thesis:** After a run of downgrades a stock is under-owned and expectations are low. The first upgrade marks the analysts' turning point and tends to be followed by more upgrades and target raises. The mirror is the first downgrade after a run of upgrades.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows (any broker).
- **Construction:** if the company's last three `RC` events before `k`, all within 252 sessions, were `DN` and the event at `k` is `UP`: *x* = +1. All `UP` then `DN`: *x* = −1. Score = `DECAY(x, k, 63)`.
- **Variants:** run length 2, 3, 4; run measured on targets (at least 70% of the last 6 target changes were cuts, then a raise with |`dT`| ≥ 0.05, base chain); *H* ∈ {42, 63, 126}. Expect the target-based run to have far more events.
- **Predictions:** positive, stronger on the upgrade side. Doubt it if turning-point upgrades do no better than other upgrades (AN1 without the filter).
- **Closest known factor / old idea:** long-term reversal; AN4 is the flow version without the regime.
- **Priority:** B — a path-dependent event the literature doesn't cover.

#### AN12 · `rc_net_change_slow` — Net rating changes over one to two quarters
- **Thesis:** The change in the consensus recommendation predicts returns better than its level. With only Benzinga's reported changes we can still build the net flow of upgrades over downgrades, scaled by coverage.
- **Origin:** Jegadeesh, Kim, Krische & Lee 2004 (from memory); Engelberg, McLean & Pontiff 2020 (checked, summary only: changes predict, levels don't).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `RC` rows with a broker; `NB`.
- **Construction:** over *t*−*w*+1 … *t*, *w* = 126: each broker contributes the sign of its net `a`. `x = (N_up − N_dn) / (NB + 2)`. Carried daily; names with `NB` = 0 get no position.
- **Variants:** *w* ∈ {63, 126, 252}; `EW` of daily net counts with half-life 42 instead of a box; exclude `PROMPTED` events; residualise on the 126-session return. Expect *w* = 126.
- **Predictions:** positive. Stronger in the smaller half. Doubt it if nothing survives the control for six-month momentum.
- **Closest known factor / old idea:** momentum; `dx_pt_rev_mom` is the target version at one month.
- **Priority:** B — the standard slow analyst signal, missing from the old library.

#### AN13 · `rc_downgrade_load_12m` — A year of accumulated downgrades
- **Thesis:** Analysts downgrade reluctantly and in steps. A company that has collected many downgrades over a year is in a slow deterioration that brokers recognise in instalments, and it keeps under-performing.
- **Origin:** adapted from Womack 1996 (from memory: about six months of drift after sell calls) and Bernhardt, Wan & Xiao 2016 (from memory: sticky recommendations).
- **Type · horizon:** momentum and drift · 3-12 months
- **Inputs:** `DN` rows with a broker; `NB`.
- **Construction:** `load` = (number of distinct broker-sessions with `DN` in *t*−251 … *t*) / (`NB` + 2). Score = −`rk(load)`, names with `NB` ≥ 2 only, carried daily.
- **Variants:** 252 or 504 sessions; skip the latest 21 sessions (separates it from AN1); residualise on 12-1 momentum.
- **Predictions:** the score predicts positively (heavily downgraded names under-perform). Stronger in the smaller half. Doubt it if the sign flips after the momentum control (long-term reversal dominates).
- **Closest known factor / old idea:** momentum and distress; AN12 at 252 sessions is the netted version.
- **Priority:** C — likely overlaps momentum heavily.

#### AN14 · `rc_valuation_vs_fundamental` — Rating change read together with the target
- **Thesis:** A downgrade with a raised or unchanged target is a valuation call: the price caught up and nothing got worse, so there is little to drift on. A downgrade with a cut target reports worse fundamentals and should drift. Upgrades split the same way: with a raised target they are fundamental, with a cut target they are "cheap after the fall" calls.
- **Origin:** new (related: Brav & Lehavy 2003 on targets adding information to recommendations, from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows with `pt_dir` on the same deduplicated row.
- **Construction:** `F` (fundamental) if `a`·`pt_dir` > 0; `V` (valuation) if `a`·`pt_dir` < 0; `N` if `pt_dir` = 0. Base: *x* = `a`·(1(`F`) − 1(`V`)). Score = `DECAY(x, k, 42)`. Also report the three cells as separate event scores with sign `a`.
- **Variants:** *H* ∈ {21, 42, 63}; `F` only; magnitude where `dT` exists (base chain): *x* = `a`·(1 + min(|`dT`|, 0.5)/0.25) for `F`; downgrades whose new target is still above the price (`U` > 0.1) as "soft" against `U` ≤ 0 as "hard".
- **Predictions:** `F` positive and largest, `N` in the middle, `V` near zero or negative. Stronger for downgrades. Doubt it if `V` drifts as much as `F`.
- **Closest known factor / old idea:** `dx_analyst_down_drift` treats all downgrades alike. This splits them with a field already parsed.
- **Priority:** A — two existing fields, a sharp and falsifiable contrast.

#### AN15 · `rc_conviction_upside` — Rating change scaled by the upside stated with it
- **Thesis:** An upgrade whose new target implies large upside states more conviction than one with 5% upside. A downgrade that puts the target below the price is a real sell call.
- **Origin:** adapted from Brav & Lehavy 2003 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows with a valid target; `U`; `OPT`.
- **Construction:** `Uadj = U − OPT(b, k−1)`; if the broker isn't eligible, subtract the median `U` of all valid targets in the trailing 63 sessions. *x* = `a` + clip(`Uadj`, −0.5, 0.5)/0.25. Events without a target are left out. Score = `DECAY(x, k, 42)`.
- **Variants:** the weight on the upside term 0.5, 1, 2 times the base; raw `U` in place of `Uadj`; `DN` with `U` < 0 as a separate binary event.
- **Predictions:** positive, with a positive coefficient on `Uadj` among events of the same sign. Doubt it if that coefficient is zero or negative, which is possible because extreme upside targets tend to be over-optimistic (AN44).
- **Closest known factor / old idea:** none old.
- **Priority:** B — tests whether the stated magnitude means anything.

#### AN16 · `rc_pre_leak` — Was the rating change anticipated?
- **Thesis:** Some rating changes are anticipated: clients are tipped, or the direction is obvious, and the stock moves in the days before. Where the pre-move went the same way, less is left. Where the stock was flat or went the other way, the change is a surprise.
- **Origin:** adapted from Irvine, Lipson & Puckett 2007 and Christophe, Ferri & Hsieh 2010 (both from memory).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `RC` rows; bars to `k`−1.
- **Construction:** `pre = a × CAR(k−5, k−1) / (σ[k−1]·√5)`. Weight `w` = 1.5 if `pre` ≤ −0.5; 1 if −0.5 < `pre` < 1; 0.25 if `pre` ≥ 1. *x* = `a`·`w`. Score = `DECAY(x, k, 21)`.
- **Variants:** pre-window 3, 5, 10; continuous `w = clip(1 − pre/2, 0, 2)`; leaked events alone with sign `a` (expected near zero).
- **Predictions:** surprises drift more than leaked events. Doubt it if leaked events drift more, in which case this is only a reversal exposure laid over the event.
- **Closest known factor / old idea:** short-term reversal interacted with the event; AN2 is the extreme case.
- **Priority:** C — hard to separate from reversal.

#### AN17 · `rc_inattention_day` — Rating changes on distracted days
- **Thesis:** Rating changes published when investors are distracted, on Fridays or on days crowded with other analyst items, get a weaker first reaction and more drift.
- **Origin:** adapted from DellaVigna & Pollet 2009 and Hirshleifer, Lim & Teoh 2009 (both from memory; both study earnings).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `RC` rows; the daily count of `RC` events across all securities.
- **Construction:** `load[k]` = the count of `RC` events known in session `k`, as a percentile of its own trailing 252 values (this absorbs the drift in Benzinga's mix). `fri` = `k` is a Friday or the session before a market holiday. `w = 1 + 0.5·1(fri) + 0.5·1(load ≥ 0.8)`. *x* = `a`·`w`. Score = `DECAY(x, k, 21)`. Report the high-`w` minus low-`w` contrast.
- **Variants:** load from all Benzinga articles that day; Friday only; load only; the first 10 sessions of January at `w` = 0.5 (scheduled annual reviews, expected to be less informative).
- **Predictions:** more drift and a smaller day-0 reaction at high `w`. Doubt it if the day-0 reactions don't differ either.
- **Closest known factor / old idea:** none old.
- **Priority:** C — small expected effect.

#### AN18 · `rc_intraday_published` — Rating changes published during the session
- **Thesis:** 61% of items arrive before the open, in the routine morning call. A rating change published during the session is off-schedule: the broker thought it couldn't wait, and investors have only hours to act, so more of the adjustment is left for the following days.
- **Origin:** new; the timing motive is from Bradley, Clarke, Lee & Ornthanalai 2014 (checked).
- **Type · horizon:** event-driven · days
- **Inputs:** `RC` rows with `slot` = `INTRA`.
- **Construction:** *x* = `a`. Score = `DECAY(x, k, 5)`. Build the same score on `PRE` items for comparison.
- **Variants:** *H* ∈ {3, 5, 10}; items published 12:00-15:30 only; `QUIET` only; 15:30-price version: keep only events whose industry-adjusted move from the open to 15:30 is under 1σ in the action's direction.
- **Predictions:** positive, and larger per event over days 1-5 than `PRE` items. Stronger in the smaller half. Doubt it if most intraday items carry the `NEWS` flag (reactions to company news in the session) and show no drift.
- **Closest known factor / old idea:** none old at daily frequency.
- **Priority:** B — timestamps are this data's main advantage.

#### AN19 · `rc_broker_uturn` — A broker reversing its own recent call
- **Thesis:** A broker that reverses its own rating change within six months is admitting an error or reacting to a real break. Reversals cost reputation, so they are made only on strong evidence.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows with a broker.
- **Construction:** an `RC` event by broker *b* whose previous `RC` event on the same company, within 126 sessions, had the opposite sign: *x* = `a`. Score = `DECAY(x, k, 42)`.
- **Variants:** gap ≤ 63, 126, 252 sessions; *H* ∈ {21, 42}. The target version is AN47.
- **Predictions:** positive, and larger per event than other rating changes. Few events, so noisy. Doubt it if the sign is negative.
- **Closest known factor / old idea:** none old.
- **Priority:** C — rare.

#### AN20 · `rc_stale_refresh` — A rating change after a long silence
- **Thesis:** A broker that has said nothing on a stock for nine months and then changes its rating has a larger accumulated update than one that tweaks every quarter.
- **Origin:** new. Jegadeesh & Kim 2010 (checked) find that infrequent revisers herd more, which is an opposing prior.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows with a broker; the broker's previous item on the company.
- **Construction:** `gap` = sessions since the same broker's previous item of any kind on the company (first-ever items excluded). *x* = `a` × min(`gap`, 378)/189. Score = `DECAY(x, k, 42)`.
- **Variants:** binary, `gap` ≥ 189; silence of all brokers on the company instead; *H* ∈ {21, 42}.
- **Predictions:** drift rises with `gap`. Doubt it if the slope is negative (infrequent revisers are low-effort followers).
- **Closest known factor / old idea:** none old.
- **Priority:** C — two opposing priors.

#### AN21 · `rc_industry_relative` — Rating change net of the industry's wave
- **Thesis:** When brokers downgrade a whole industry, each downgrade says little about the stock itself, and the portfolio is industry-neutral anyway. The stock-specific part is the action net of the industry's tone.
- **Origin:** adapted from Boni & Womack 2006 (from memory).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `RC` rows; `sic2`.
- **Construction:** industry tone `I = (n_up − n_dn) / (n_up + n_dn + 3)` over `RC` events on other companies of the same `sic2` in `k`−9 … `k`. *x* = `a − I`. Score = `DECAY(x, k, 21)`.
- **Variants:** window 5, 10, 21; the tone of the same broker only, over its actions that session on at least 3 other names (its own sector call); tone from `pt_dir`, which is better populated.
- **Predictions:** positive, and *x* explains drift better than `a` alone. Doubt it if raw `a` does as well.
- **Closest known factor / old idea:** none old.
- **Priority:** B — fits the industry-neutral setting.

#### AN22 · `rc_switch_pair` — One broker upgrades one stock and downgrades its peer
- **Thesis:** When one broker, on one day, upgrades a stock and downgrades another in the same industry, it is a relative call with the sector view taken out: the bet a market-neutral book wants.
- **Origin:** new
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** `RC` rows with a broker; `sic2`.
- **Construction:** same broker, same `k`, same `sic2`, at least one `UP` and one `DN` on different companies. With *m* upgrades and *n* downgrades: each upgraded name gets +1/*m*, each downgraded −1/*n*. Score = `DECAY(x, k, 42)`.
- **Variants:** within 2 sessions instead of the same session; different `sic2` but `CORR10` peers; *H* ∈ {21, 42, 63}.
- **Predictions:** positive, and larger per event than unpaired rating changes. Rare. Doubt it if it is zero.
- **Closest known factor / old idea:** none old. AN52 is the target-change version with far more events.
- **Priority:** B — rare but clean.

#### AN23 · `rc_thin_coverage` — Rating changes where few brokers cover
- **Thesis:** Where few brokers follow a stock, each one carries a larger share of the public analysis and fewer investors watch. A rating change there is priced more slowly.
- **Origin:** adapted from Loh & Stulz 2011 (checked) and Hong, Lim & Stein 2000 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows; `NB[k−1]`.
- **Construction:** `RC` events on companies with `NB[k−1]` ≤ 3: *x* = `a`. Score = `DECAY(x, k, 42)`.
- **Variants:** `NB` ≤ 1 (sole coverage), ≤ 3, ≤ 5; coverage low relative to size (bottom third of the AN71 residual) so it isn't only a size effect; *H* ∈ {21, 42, 63}.
- **Predictions:** positive, larger and slower to decay than the same score for `NB` ≥ 8. Doubt it if a size-matched comparison shows no difference.
- **Closest known factor / old idea:** size; none old.
- **Priority:** B — the brief asks this directly.

## B. Rating levels (all need the G9 extraction)

#### AN24 · `rl_change_grid` — Which rating the change lands on
- **Thesis:** Not all upgrades are equal. A move to Buy invites purchases; a move from Sell to Hold only removes a negative. A downgrade to Sell is rare and costly for the broker; a downgrade to Hold is the polite sell. Skipping a level is the strongest statement.
- **Origin:** Barber, Lehavy & Trueman 2010 (checked); Womack 1996 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows with `L_new` (and `L_old`) from G9 [build]; known at `k`.
- **Construction:** on the 3-point scale: `UP` to +1: *x* = +1; `UP` to 0: +0.5; `DN` to 0: −1; `DN` to −1: −1.5; a two-level move: ×1.5. Score = `DECAY(x, k, 42)`. The weights are priors; also report each cell as its own event score with sign `a`.
- **Variants:** equal weights as the baseline; each cell alone; the 5-point scale; *H* ∈ {21, 42}.
- **Predictions:** drift is larger to Sell than to Hold on the down side, and larger to Buy than to Hold on the up side. Doubt it if the cells don't differ.
- **Closest known factor / old idea:** `dx_analyst_down_drift` without levels. Adds the level, which the old library never extracted.
- **Priority:** B — depends on a build, but the build is simple.

#### AN25 · `rl_saturation` — Nothing left but downgrades
- **Thesis:** When every broker already says Buy, the only possible rating news is a downgrade; when all say Hold or Sell, the only news is an upgrade. Unanimous-Buy names therefore carry negative expected rating news, and analysts' favourites tend to be glamour stocks.
- **Origin:** adapted from Barber, Lehavy, McNichols & Trueman 2001 and Jegadeesh, Kim, Krische & Lee 2004 (both from memory); Engelberg, McLean & Pontiff 2020 (checked, summary only).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** the live rating book (G9), each rating known at its `k`.
- **Construction:** for names with `RLn` ≥ 3: score = −`RLmean`, ranked within the date and within coverage bucket (`RLn` 3-5, 6-10, over 10). Carried daily.
- **Variants:** binary, `%buy` = 100% (short) against `%buy` ≤ 34% (long); rating age 252 or 504; residualised on `IU` and 12-1 momentum.
- **Predictions:** the score predicts positively (the most-loved names under-perform), weakly. Stronger in ranks 1-1,000. Doubt it if the raw level predicts positively, as early studies found; then use it only through AN31.
- **Closest known factor / old idea:** value and glamour; none old.
- **Priority:** B — the level has never been available here.

#### AN26 · `rl_sell_presence` — A new Sell rating
- **Thesis:** Sell ratings are rare because they cost the broker access and banking business. A broker that moves to Sell, or starts coverage at Sell, more likely has a real reason, and the stock keeps under-performing.
- **Origin:** adapted from Womack 1996 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** items with `L3` (G9) [build].
- **Construction:** event = a broker's `L3` on the company becomes −1 (downgrade to Sell, or initiation at Sell). *x* = −1. Score = `DECAY(x, k, 63)`.
- **Variants:** *H* ∈ {42, 63, 126}; the level version, −(number of live Sell ratings)/`RLn`, carried daily; initiations at Sell only.
- **Predictions:** the stock under-performs (the score is negative for event names, as built). Stronger in the smaller half. Doubt it if Sells cluster in stocks that have already collapsed and then rebound.
- **Closest known factor / old idea:** `dx_analyst_down_drift`, restricted to the costliest kind.
- **Priority:** B — a small set of high-conviction events.

#### AN27 · `rl_broker_relative_consensus` — Ratings measured against each broker's own scale
- **Thesis:** Rating scales differ. A Hold from a broker with 70% Buys is negative; a Buy from a broker with 30% Buys is strong. A consensus built on each broker's rating relative to its own distribution should say more than the raw consensus.
- **Origin:** new (related: Kadan, Madureira, Wang & Zach 2009 on rating distributions, from memory).
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** the live rating book (G9).
- **Construction:** for each eligible broker at *t*, the mean and std of its live `L3` over all companies. `Rel = (L3 − mean_b) / std_b`. Company value = mean of `Rel` over its brokers (`RLn` ≥ 2). Base score = its change over 63 sessions, ranked.
- **Variants:** the level instead of the change; brokers weighted by `pct(SK_rc)`; change over 126 sessions. Expect the change to beat the level.
- **Predictions:** the change positive, the level weakly positive. Doubt it if the raw consensus does equally well.
- **Closest known factor / old idea:** AN12 (which needs no levels).
- **Priority:** C — an incremental refinement.

#### AN28 · `rl_reluctant_cut` — Buy kept, target cut
- **Thesis:** Analysts avoid downgrades. The usual way to deliver bad news and keep the relationship is to keep the Buy and cut the target. That item is a downgrade in disguise and gets less attention than a real one. The mirror, a Hold kept with a raised target, is a disguised upgrade.
- **Origin:** new; the mechanism is the stickiness in Conrad, Cornell, Landsman & Rountree 2006 (checked) and Bernhardt, Wan & Xiao 2016 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `MAINT` and `NOACT` rows with `pt_dir`; the broker's `L3`, from the item or from the live rating book [build]; `dT` (base chain) where available.
- **Construction:** `L3` = +1 and `pt_dir` = −1: *x* = −(1 + min(|`dT`|, 0.4)/0.2), or −1 if `dT` is missing. `L3` ≤ 0 and `pt_dir` = +1: *x* = +(the same). Score = `DECAY(x, k, 42)`.
- **Variants:** only cuts that leave the target below the price (`U` < 0) with the Buy kept; `QUIET` only; *H* ∈ {21, 42, 63}; brokers with high `UPSHARE` only (the most reluctant).
- **Predictions:** positive. The cut-with-Buy leg is stronger than the raise-with-Hold leg. Doubt it if these items drift no more than target cuts in general (AN35).
- **Closest known factor / old idea:** `dx_pt_rev_mom`. Adds the rating context that turns a target change into an implied rating change.
- **Priority:** A — a mechanism specific to how analysts communicate.

#### AN29 · `rl_buy_no_upside` — Rating and target that contradict each other
- **Thesis:** A Buy whose target is at or below the price is inconsistent: the broker must soon raise the target or downgrade on valuation. A Hold with 30% upside is an upgrade waiting to happen.
- **Origin:** new
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** live rating book and live target book; `P[t−1]`.
- **Construction:** for each broker in both books: `u_b = T_b / P[t−1] − 1`. `tension_b` = +1 if `L3` ≤ 0 and `u_b` ≥ 0.30; −1 if `L3` = +1 and `u_b` ≤ 0; 0 otherwise. Score = mean of `tension_b` over brokers (at least 2). Carried daily.
- **Variants:** thresholds 0.25 and −0.05; targets at most 126 sessions old; the count instead of the mean.
- **Predictions:** weakly positive. AN41 and AN42 predict the opposite for the same names (price above target means the raises are coming). Doubt it if the sign is negative, which would support those.
- **Closest known factor / old idea:** `dx_pt_implied_ret`, conditioned on the rating.
- **Priority:** C — two mechanisms pull in opposite directions.

#### AN30 · `rl_init_level` — The rating a broker starts with
- **Thesis:** A broker chooses which stocks to start covering and usually starts with a Buy. Starting at Hold or Sell is a choice to speak negatively without being forced to; starting at Buy is the default and says less.
- **Origin:** Irvine 2003 and McNichols & O'Brien 1997 (both from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `INIT` rows with `L3` [build].
- **Construction:** *x* = +1 (Buy), −1 (Hold), −2 (Sell), minus the mean of *x* over all initiations in the trailing 63 sessions. Score = `DECAY(x, k, 42)`.
- **Variants:** true initiations only (AN68's definition) or resumptions only; *H* ∈ {21, 42, 63}; add the upside term of AN55.
- **Predictions:** positive (Buy initiations beat Hold initiations). Doubt it if Hold initiations do better.
- **Closest known factor / old idea:** `dx_coverage_change` counted initiations without their rating.
- **Priority:** B — the brief asks at what rating brokers initiate.

#### AN31 · `rl_level_x_momentum` — Consensus rating only where the tape agrees
- **Thesis:** Favourable ratings help only when the stock also has favourable price behaviour. Analysts like glamour names; where they fight the tape, they are usually wrong.
- **Origin:** Jegadeesh, Kim, Krische & Lee 2004 (from memory).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `RLmean` (G9); `logp` to *t*−1.
- **Construction:** `c = rk(RLmean) − 0.5`; `m = rk(logp[t−22] − logp[t−253]) − 0.5`. Value = `c`·|`m`| if sign(`c`) = sign(`m`), else 0. Score = its cross-sectional residual on `m`.
- **Variants:** the plain interaction `c`·`m`; the opposite-sign cell alone, as a short on Buys that fight the tape; 126-session momentum.
- **Predictions:** positive after residualising. Doubt it if nothing is left beyond momentum.
- **Closest known factor / old idea:** momentum.
- **Priority:** C — likely a small increment.

## C. Price targets

#### AN32 · `pt_rev_own_prev` — Target revision momentum, rebuilt on each broker's previous target
- **Thesis:** Target revisions carry news that the market absorbs over weeks. The old test read the old target from the headline, which stops after 2012. Taking the change from each broker's own previous target gives the whole of 2012-2023.
- **Origin:** Brav & Lehavy 2003 (from memory); a rebuild of `dx_pt_rev_mom`.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** items with a valid target; `T0` by the **base chain (a) then (c)**; `split`.
- **Construction:** `rev_w[t]` = mean of `dT` over the company's items with `k` in *t*−*w*+1 … *t* (the latest per broker), *w* = 42. Names with no revision get 0. G4.
- **Variants:** *w* ∈ {21, 42, 63}; minus the stock's own *w*-session log return, as the old idea did; `dT` divided by `σ`·√(sessions since `T0`); the "+text" chain; a consensus version, `ln(TPmean[t] / TPmean[t−63])` over brokers live at both dates; drop |`dT`| < 0.03. Expect *w* = 42.
- **Predictions:** positive. Stronger in the smaller half. Doubt it if 2012 (mostly route (a)) and later years (route (c)) disagree in sign.
- **Closest known factor / old idea:** `dx_pt_rev_mom` (0.81, mostly 2012). Adds eleven more years.
- **Priority:** A — fixes the known flaw of a strong old idea.

#### AN33 · `pt_rev_net_of_price` — Target change beyond what the price move explains
- **Thesis:** Most target changes only follow the price: the stock rose 20%, the target is lifted 20%. That part is stale. The news is the change in the target beyond what the price move since the last target would mechanically produce.
- **Origin:** new (related: Dechow & You 2020 on predictable errors in targets, checked).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** items with `dT` and `gapP` (route (c) of the chain, since the date of the old target is needed).
- **Construction:** base, fully ex ante: `e = dT − gapP`, the change in the broker's stated upside. Score = mean of `e` over the company's items in *t*−41 … *t* (latest per broker), 0 if none. G4.
- **Variants:** estimated slope: each month end, a pooled regression of `dT` on `gapP` over items of the trailing 504 sessions, and `e` = the residual with those coefficients; *w* ∈ {21, 42, 63}; `e` divided by `σ`·√(sessions between the two targets).
- **Predictions:** positive, and stronger per unit than AN32. Doubt it if raw `dT` predicts and `e` doesn't: then target changes matter only as momentum proxies.
- **Closest known factor / old idea:** `dx_pt_rev_mom` subtracted the *w*-session return, not the return since that broker's last target. This aligns the price move with each revision.
- **Priority:** A — isolates the part of a revision that isn't price-chasing.

#### AN34 · `pt_against_price` — Target moved against the price
- **Thesis:** A target raised after the stock has fallen, or cut after it has risen, can't be price-chasing. It is the analyst's cleanest statement.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** items with `dT` (base chain) and `gapP`.
- **Construction:** event if |`dT`| ≥ 0.03, |`gapP`| ≥ 0.05 and sign(`dT`) ≠ sign(`gapP`). *x* = sign(`dT`) × (1 + min(|`gapP`|, 0.5)/0.25). Score = `DECAY(x, k, 42)`.
- **Variants:** a version needing no old target: `pt_dir` × (`logp[k−1] − logp[k−64]`) < 0 with a 63-session move of at least 10%; *H* ∈ {21, 42, 63}; the two legs separately.
- **Predictions:** positive, with the cut-after-rise leg the stronger (rarer and costlier). Doubt it if the two legs have opposite signs, which would make it momentum or reversal in disguise; check with the 63-session return as a control.
- **Closest known factor / old idea:** none old.
- **Priority:** A — a simple, rare event with a strong story.

#### AN35 · `pt_breadth` — How many brokers raise against how many cut
- **Thesis:** The share of brokers raising versus cutting reads analyst news without needing an old target, and is immune to errors in parsed dollar amounts. For earnings estimates, the breadth of revisions predicts better than their size; the same should hold for targets.
- **Origin:** adapted from the estimate-revision breadth literature (from memory); new on Benzinga targets.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `pt_dir` on all rows (anonymous rows included).
- **Construction:** over *t*−*w*+1 … *t*, *w* = 42: `R` = brokers whose latest item has `pt_dir` = +1, `C` = those with −1. `breadth = (R − C) / (R + C + 2)`. Carried daily, 0 if none.
- **Variants:** *w* ∈ {21, 42, 63, 126}; denominator `NB` + 2; `EW` with half-life 21; residualised on the stock's own *w*-session return (removing the chase).
- **Predictions:** positive, and the residualised version keeps at least half. Stronger in the smaller half. Doubt it if the residual is zero.
- **Closest known factor / old idea:** `dx_pt_rev_mom`. Uses direction only, so the sample is several times larger and covers every year.
- **Priority:** A — the best-populated signal in this data.

#### AN36 · `pt_bold_vs_herd` — New street-high and street-low targets
- **Thesis:** A target that moves away from the other brokers, above the street high or below the street low, puts the analyst's reputation at risk and reveals private information. A revision toward the consensus is herding.
- **Origin:** adapted from Clement & Tse 2005 (from memory) and Jegadeesh & Kim 2010 (checked).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** items with a valid target; the other brokers' live book at `k`−1.
- **Construction:** with at least 2 other brokers in the book: *x* = +1 if `T` > their highest and `pt_dir` ≥ 0; −1 if `T` < their lowest and `pt_dir` ≤ 0. Score = `DECAY(x, k, 42)`.
- **Variants:** away or toward: sign(`dT`) for revisions with |ln `T` − ln med| > |ln `T0` − ln med| (away), and separately for the rest (toward), base chain; magnitude ln(`T`/highest); *H* ∈ {21, 42}.
- **Predictions:** bold targets positive in their own direction; away beats toward. Doubt it if street-high targets predict negatively (over-optimism, AN44).
- **Closest known factor / old idea:** none old.
- **Priority:** B — a direct test of herding on targets.

#### AN37 · `pt_upside_vs_broker_norm` — A new target against the broker's usual optimism
- **Thesis:** Brokers differ in house optimism: some always publish 30% upside. A new target is informative relative to what that broker usually says.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** items with a valid target from eligible brokers; `OPT`.
- **Construction:** `Uadj = U − OPT(b, k−1)`, clipped to ±0.5. Score = mean of `Uadj` over the brokers' latest items in *t*−41 … *t*; 0 if none.
- **Variants:** also subtract the company's own mean `Uadj` over its items of the previous 504 sessions (some stocks always show high upside); *w* ∈ {21, 42, 63}; fresh opinions only (`pt_dir` ≠ 0 or `INIT`). Expect the version with the company mean removed.
- **Predictions:** positive, modest. Doubt it if negative, like the raw implied return.
- **Closest known factor / old idea:** `dx_pt_implied_ret` (median −0.06). Adds the event timing and the broker adjustment.
- **Priority:** B — tests whether the old failure was a bias problem.

#### AN38 · `pt_iu_debiased` — Consensus upside with broker, risk and staleness removed
- **Thesis:** Analysts are useful for ranking stocks within a sector, not for the level of upside. Raw implied return is contaminated by broker optimism, by volatility (riskier stocks get higher targets) and by stale targets. With those removed, the relative-value signal may appear.
- **Origin:** adapted from Da & Schaumburg 2011 (checked, summary only) and Dechow & You 2020 (checked).
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** live target book, age ≤ 126; `OPT`; `σ`, `mcap`, `logp`.
- **Construction:** `u_b = T_b / P[t−1] − 1 − OPT(b, t)`. `IUd` = median of `u_b` (at least 2 brokers). Each day regress `IUd` across members on `sic2` dummies, `σ[t]`, ln `mcap` and the 126-session return; the residual is the score.
- **Variants:** age 63, 126, 252; without the return control; at least 3 brokers; rank regression.
- **Predictions:** positive but modest. Stronger in ranks 1-1,000 (more brokers). Doubt it if still at or below zero after the controls.
- **Closest known factor / old idea:** `dx_pt_implied_ret` (0.28, median −0.06). Removes the three biases the literature blames.
- **Priority:** B — the published within-sector result deserves one careful attempt.

#### AN39 · `pt_iu_own_z` — Consensus upside against the stock's own history
- **Thesis:** Each stock has its own normal gap between targets and price. When the gap is unusually wide for that stock, analysts see more value than usual.
- **Origin:** new
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** `IU` daily (book age ≤ 126, at least 2 brokers).
- **Construction:** `zIU = (IU[t] − mean of IU over t−504 … t−22) / max(std over the same rows, 0.03)`, with at least 250 valid days. Score = `zIU`, winsorised at ±3.
- **Variants:** history 252, 504, 756; median and MAD; multiplied by freshness, the share of live targets issued in the last 42 sessions; residualised on the 21-session return.
- **Predictions:** the sign depends on the horizon: `zIU` rises mechanically when the price falls. Prior: positive at one month after the return control, negative at 3-6 months. Doubt it if it is only a reversal exposure.
- **Closest known factor / old idea:** short-term reversal; `dx_pt_implied_ret` was cross-sectional only.
- **Priority:** B — time-series normalisation was never tried.

#### AN40 · `pt_fresh_upside` — Upside from targets set in the last month only
- **Thesis:** Implied upside means something only when the target was set knowing today's price. A broker that still sees 30% upside after the fall is saying something; a nine-month-old target is not.
- **Origin:** adapted from Da & Schaumburg 2011 (checked, summary only: they use recently issued targets).
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** live target book restricted to age ≤ 21; `OPT`.
- **Construction:** `FU` = median over those targets of `T_b / P[t−1] − 1 − OPT(b, t)` (at least 1 broker), demeaned within `sic2`. Names with no fresh target get 0.
- **Variants:** age 10, 21, 42; at least 2 brokers; no `OPT` adjustment; the upside frozen at issue (`U`) instead of marked to the current price.
- **Predictions:** positive, stronger than AN38, concentrated in the first month. Doubt it if at or below zero.
- **Closest known factor / old idea:** `dx_pt_implied_ret` used targets up to 252 sessions old.
- **Priority:** B — staleness is the likeliest reason the old version failed.

#### AN41 · `pt_pending_revision` — Target changes that are already overdue
- **Thesis:** Targets follow prices with a lag. If the stock has risen 30% since a broker last set its target, a raise is coming; after a 30% fall, a cut. If target changes move prices at all, the predictable ones should be partly anticipated. The question is whether fully.
- **Origin:** new (related: Dechow & You 2020, checked).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** live target book, age 10 to 252 sessions; `P`.
- **Construction:** `drift_b = ln(P[t−1] / P[k_b−1])`, clipped to ±0.7. `pend` = mean over brokers (at least 2). Score = the cross-sectional residual of `pend` on the 126-session return.
- **Variants:** no residualisation (a momentum-like baseline); only brokers that haven't published since the last |`z`| ≥ 2 day; the two tails separately.
- **Predictions:** residual positive (pending raises lift the stock). Stronger where `NB` is small. Doubt it if the residual is zero (predictable revisions are priced), or negative on the pending-cut side in large caps (the cut marks the bottom, AN43).
- **Closest known factor / old idea:** momentum.
- **Priority:** B — a test of whether the market anticipates analysts.

#### AN42 · `pt_blown_through` — Price above every live target
- **Thesis:** When the price stands above every live target, either the stock is overpriced on all its analysts' numbers or the analysts are behind and will raise. A direct test of who is right.
- **Origin:** new
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** live target book (age ≤ 126, at least 3 brokers); `P[t−1]`.
- **Construction:** if `P[t−1]` > `TPhi`: *x* = min(ln(`P[t−1]`/`TPhi`), 0.5); else 0. Carried while the condition holds. Sign convention: follow the price.
- **Variants:** `P` above `TPmed` instead; the far-below side (`P` < 0.6 × `TPlo`, sign −); residualised on the 126-session return.
- **Predictions:** positive raw (these are momentum winners), near zero or negative after the momentum control in ranks 1-1,000. Doubt the convention if it is clearly negative raw: then "overpriced on every analyst's number" is a short.
- **Closest known factor / old idea:** momentum, 52-week high.
- **Priority:** C — probably momentum.

#### AN43 · `pt_bull_capitulation` — The last optimist gives up
- **Thesis:** After a long decline the last optimists give up: the broker with the highest target finally cuts hard or downgrades. With no bulls left to disappoint, the selling tied to analyst news is exhausted and the stock stabilises or rebounds.
- **Origin:** new
- **Type · horizon:** reversal · weeks
- **Inputs:** the live book at `k`−1 (at least 3 brokers); items with `dT` (base chain) or `DN`; `logp`.
- **Construction:** event at `k`: the acting broker held the highest live target at `k`−1, it issues `dT` ≤ −0.15 or a `DN`, and `logp[k−1] − logp[k−127]` ≤ −0.20. *x* = +1. Score = `DECAY(x, k+1, 21)`. Mirror: the broker with the lowest target issues `dT` ≥ 0.15 or an `UP` after a rise of at least 0.20: *x* = −1.
- **Variants:** thresholds; decline over 63, 126, 252; *H* ∈ {10, 21, 42}; require the dispersion `TPsd/TPmean` to fall after the event.
- **Predictions:** positive on the bull-capitulation leg, weaker on the mirror. Stronger in ranks 1-1,000. Doubt it if the stock keeps falling: then these are ordinary fundamental downgrades (AN14, cell `F`).
- **Closest known factor / old idea:** reversal. It opposes AN14 on a subset on purpose.
- **Priority:** B — tests whether "the last bull" differs from any other downgrade.

#### AN44 · `pt_extreme_upside_short` — Very high implied upside as a warning
- **Thesis:** Very high target-implied returns reflect optimism about risky, lottery-like stocks; targets overshoot most where uncertainty is greatest. The top tail of implied upside should under-perform even if the middle says nothing.
- **Origin:** Dechow & You 2020 (checked); Engelberg, McLean & Pontiff 2020 (checked, summary only).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `IU` (book age ≤ 252, at least 2 brokers).
- **Construction:** `q = rk(IU)`. Score = −max(0, `q` − 0.8)/0.2; 0 for the rest.
- **Variants:** top decile; both tails (bottom tail positive); within `sic2`; residualised on `σ`.
- **Predictions:** the top tail under-performs (the score, as built, predicts positively). Stronger in the smaller half and in volatile names. Doubt it if it vanishes once volatility is neutralised, which the portfolio does anyway.
- **Closest known factor / old idea:** low volatility and lottery effects; `dx_pt_implied_ret` was linear.
- **Priority:** C — likely absorbed by the volatility neutralisation.

#### AN45 · `pt_range_position` — Where the price sits in the range of targets
- **Thesis:** The spread from the lowest to the highest target is the street's range of fair value. A price at or below the bottom is cheap on every analyst's numbers; near the top it is priced for the bull case.
- **Origin:** new
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** live target book (age ≤ 126, at least 3 brokers, `TPhi` > `TPlo`).
- **Construction:** `pos = (ln P[t−1] − ln TPlo) / (ln TPhi − ln TPlo)`, clipped to [−1, 2]. Score = −`pos`, demeaned within `sic2`.
- **Variants:** age 63, 126, 252; fresh range only (age ≤ 42); residualised on the 63-session return.
- **Predictions:** weakly positive after the return control. Doubt it if negative both raw and residual: then analysts lag and AN41 and AN42 are right.
- **Closest known factor / old idea:** `dx_pt_implied_ret`; this uses the extremes, not the mean.
- **Priority:** C — close to the old weak idea.

#### AN46 · `pt_streak` — A broker raising again and again
- **Thesis:** Analysts under-react to their own information and revise in instalments, so a broker's target changes are serially correlated. The third consecutive raise predicts a fourth, and the stock follows.
- **Origin:** new (related: serial correlation in forecast revisions, from memory).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `pt_dir` per (company, broker).
- **Construction:** `s_b` = signed count of the broker's consecutive same-direction target changes on the company, each within 252 sessions of the previous, capped at ±4; it expires 126 sessions after the latest. Score = Σ `s_b` / (`NB` + 2), carried daily.
- **Variants:** share of brokers with |`s_b`| ≥ 2; cap 3 or 4; expiry 63 or 126; residualised on AN35.
- **Predictions:** positive. Doubt it if nothing is left after AN35.
- **Closest known factor / old idea:** momentum; AN35.
- **Priority:** C — probably subsumed by breadth.

#### AN47 · `pt_flip` — A broker changes direction
- **Thesis:** Because revisions come in runs, a change of direction is news. A broker that has raised three times and now cuts has seen something break.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `s_b` of AN46 just before `k`; the new item's `pt_dir` and `dT` (base chain).
- **Construction:** event if |`s_b`| ≥ 2 and the new change has the opposite direction, with |`dT`| ≥ 0.03 where `dT` exists. *x* = −sign(`s_b`) × min(|`s_b`|, 4)/2. Score = `DECAY(x, k, 42)`.
- **Variants:** any flip (|`s_b`| ≥ 1), ≥ 2, ≥ 3; `QUIET` only; only the first flip among the company's brokers.
- **Predictions:** positive in the new direction, with the cut-after-raises leg stronger. Doubt it if flips revert.
- **Closest known factor / old idea:** none old.
- **Priority:** B — the event form of AN46 and likelier to add something.

#### AN48 · `pt_dispersion_change` — Brokers' targets drawing together or apart
- **Thesis:** Growing disagreement among brokers means growing uncertainty and, where shorting is hard, prices set by the optimists. Rising dispersion should precede low returns, and converging targets normal or high ones.
- **Origin:** adapted from Diether, Malloy & Scherbina 2002 (from memory; forecast dispersion).
- **Type · horizon:** risk premia and quality · 1-3 months
- **Inputs:** live target book (age ≤ 126, at least 3 brokers).
- **Construction:** `disp = TPsd / TPmean`. `Δ = disp[t] − disp[t−63]`, over brokers present in both books when there are at least 3, else all. Score = −`Δ`, ranked.
- **Variants:** 42, 63, 126 sessions; ln(`TPhi`/`TPlo`); the level −`disp` as a baseline.
- **Predictions:** positive for converging targets, weak. Doubt it if zero.
- **Closest known factor / old idea:** the dispersion variant of `dx_pt_implied_ret` tested the level; this tests the change.
- **Priority:** C — the level was weak.

#### AN49 · `pt_lone_bear` — One broker far below the rest
- **Thesis:** Being the low outlier is costly for an analyst. A broker whose target sits far below all the others likely has specific negative information the consensus hasn't accepted. A lone bull is cheap to be, so says less.
- **Origin:** new
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** live target book (age ≤ 126, at least 4 brokers).
- **Construction:** `bear = ln(TPmed / TPlo) − ln(TPhi / TPmed)`. Score = −`bear`, ranked.
- **Variants:** require the lowest target to be at most 63 sessions old; the second-lowest in place of the lowest; the lone-bull side alone (expected near zero).
- **Predictions:** lone-bear names under-perform. Doubt it if they out-perform (the bear is merely stale).
- **Closest known factor / old idea:** target dispersion; this uses its asymmetry.
- **Priority:** C — noisy with few brokers.

#### AN50 · `pt_vs_52w_high` — Targets that break the 52-week-high anchor
- **Thesis:** Analysts anchor targets on the 52-week high. A target placed clearly above it breaks the anchor and takes conviction; a target at or just under it is the default and says less.
- **Origin:** adapted from Clarkson, Nekrasov, Simon & Tutticci 2020 (checked, abstract only).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** items with `pt_dir` = +1, `INIT` or `UP` and a valid target; `P` over `k`−252 … `k`−1.
- **Construction:** `H52` = max of `P` over the window. `br = ln(T / H52)`. *x* = clip(`br`, −0.3, 0.5) minus the median `br` of such items over the trailing 63 sessions. Score = `DECAY(x, k, 42)`.
- **Variants:** only names within 10% of `H52`, where the anchor binds; binary at `br` ≥ 0.10; the mirror with cuts and the 52-week low.
- **Predictions:** positive after controlling for nearness to the high (`P/H52`). Doubt it if there is no increment over that control.
- **Closest known factor / old idea:** 52-week-high momentum.
- **Priority:** C — hard to separate from the price anchor itself.

#### AN51 · `pt_target_hit` — The price reaches the consensus target
- **Thesis:** When the price reaches the consensus target, brokers must raise or downgrade on valuation, and holders who used the target as an exit sell. A short-term headwind; after that the analysts' response decides.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** live target book (age ≤ 126, at least 3 brokers); `P`.
- **Construction:** event row *s* = the first row where `P[s−1]` ≥ `TPmed[s−1]` after at least 63 sessions below. *x* = −1. Score = `DECAY(x, s, 21)`.
- **Variants:** `TPmean` or `TPhi`; *H* ∈ {10, 21}; response version: from *s*+10, *x* = the AN35 breadth over *s* … *s*+9 minus the number of `DN` in that window.
- **Predictions:** mildly negative for the stock. Doubt it if positive (momentum), which would support AN42.
- **Closest known factor / old idea:** momentum, with the opposite sign.
- **Priority:** C — fights momentum.

#### AN52 · `pt_batch_relative` — Who got raised more than batch-mates
- **Thesis:** Brokers often refresh a whole sector at once. In such a batch the common part is the sector view, which we neutralise anyway. The relative change, who was raised more than its batch-mates, is the analyst's stock selection.
- **Origin:** new
- **Type · horizon:** relative value and pairs · 1-3 months
- **Inputs:** items with `dT` (base chain) from one broker in one session; `sic2`.
- **Construction:** a batch = same broker, same `k`, same `sic2`, at least 4 companies with `dT`. *x* = (`dT` − batch mean) / max(batch std, 0.02), clipped to ±3. Score = `DECAY(x, k, 42)`.
- **Variants:** batches across all industries for the broker-session (at least 6 names); `dT − gapP` in place of `dT`; direction only, in a mixed batch (raised +1/*m*, cut −1/*n*); a sector launch, at least 4 `INIT` by one broker in one `sic2` and session, ranked by `U`; *H* ∈ {21, 42, 63}.
- **Predictions:** positive, and stronger per unit than unbatched `dT`. Doubt it if zero.
- **Closest known factor / old idea:** `dx_pt_rev_mom`; `dx_analyst_coaction_graph` used the same co-action days to define peers, not to rank within them.
- **Priority:** A — removes the sector view exactly as the portfolio does.

#### AN53 · `pt_maintain_big_move` — A large target change with the rating unchanged
- **Thesis:** With the rating unchanged, a large target change is the only way the analyst can signal. It gets less attention than an upgrade or downgrade, so it may be priced more slowly per unit of news.
- **Origin:** new (a question in the brief; Brav & Lehavy 2003, from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `MAINT` and `NOACT` rows with `dT` (base chain).
- **Construction:** if |`dT`| ≥ 0.15: *x* = sign(`dT`) × min(|`dT`|, 0.5)/0.25. Score = `DECAY(x, k, 21)`.
- **Variants:** threshold 0.10, 0.15, 0.25; `QUIET` only; `dT − gapP` in place of `dT`; *H* ∈ {10, 21, 42}.
- **Predictions:** positive, `QUIET` ones strongest. Doubt it if the whole effect sits in `ERN` events: then it is post-earnings drift.
- **Closest known factor / old idea:** `dx_pt_rev_mom`, as an event with a size threshold and no rating change.
- **Priority:** B — answers the brief's question on reiterations.

#### AN54 · `pt_raise_count_12m` — A year of repeated raises
- **Thesis:** Companies whose targets are raised again and again over a year are in a slow run of improving fundamentals that analysts recognise step by step. This is fundamental momentum, distinct from price momentum.
- **Origin:** new (related: fundamental momentum, Novy-Marx 2015, from memory).
- **Type · horizon:** momentum and drift · 3-12 months
- **Inputs:** `pt_dir` on all rows; `logp`; `mcap`.
- **Construction:** split *t*−251 … *t* into 12 blocks of 21 sessions; in each, `b_m` = sign(`R_m` − `C_m`), the raises minus the cuts in the block. `persist` = Σ `b_m` / 12. Score = the cross-sectional residual of `persist` on 12-1 momentum and ln `mcap`.
- **Variants:** skip the latest block; no residualisation; 504 sessions.
- **Predictions:** positive, slow to decay. Doubt it if the residual is zero or negative (pure momentum).
- **Closest known factor / old idea:** momentum.
- **Priority:** B — the only slow target signal, and it uses the best-populated field.

#### AN55 · `pt_init_upside` — Upside stated at initiation
- **Thesis:** At initiation the analyst sets the first target freely, with no previous number to anchor on. The relative upside across a broker's initiations ranks its new ideas.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `INIT` rows with a valid target; `OPT`.
- **Construction:** *x* = `U − OPT(b, k−1)`, or `U` minus the median `U` of all initiations in the trailing 126 sessions if the broker isn't eligible; clipped to ±0.5. Score = `DECAY(x, k, 63)`.
- **Variants:** true initiations only; *H* ∈ {42, 63, 126}; binary, `U` < 0.05 ("initiated with no upside") as a short.
- **Predictions:** mildly positive. Doubt it if negative (high initiation upside is hype on recent listings).
- **Closest known factor / old idea:** `dx_pt_implied_ret`, at the one moment the target is unanchored.
- **Priority:** C — few initiations carry a target in 2014-2017.

#### AN56 · `pt_sweep_laggard` — The broker raised its other names but not yet this one
- **Thesis:** When a broker has just raised targets on most of the industry names it covers but not on this one, the note on this one is probably queued. The raise is predictable days ahead.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** live target book by broker and `sic2`; `pt_dir` items.
- **Construction:** for each eligible broker *b* and `sic2`, `S` = companies with a live target from *b* (age ≤ 252), |`S`| ≥ 4. Over *t*−4 … *t*: `r⁺`, `r⁻` = shares of `S` with a raise or a cut from *b*. If `r⁺ − r⁻` ≥ 0.5, each company in `S` with no item from *b* in *t*−9 … *t* gets +1 (−1 if `r⁻ − r⁺` ≥ 0.5). Score = the sum over brokers, held 10 sessions or until *b* publishes on the company.
- **Variants:** threshold 0.4, 0.5, 0.7; window 3, 5, 10; the opposite reading: names on which *b* did publish in the sweep, with a maintain and no raise, get −1 (a deliberate omission).
- **Predictions:** positive for silence, negative for an explicit non-raise. Inside the industry this is long the unraised names against the raised ones, the opposite of AN32. Doubt it if both are zero.
- **Closest known factor / old idea:** `rx_event_pt_sic_21` (peers' raises, any broker). This is broker-specific and predicts the broker's own next item.
- **Priority:** B — a broker-network mechanism not tested before.

## D. Brokers

#### AN57 · `bk_skill_rc` — Follow the brokers whose past rating changes drifted
- **Thesis:** Brokers differ persistently in stock-picking skill. The market reacts more to the good ones, but not enough. Follow the rating changes of brokers whose past changes were followed by drift.
- **Origin:** Mikhail, Walther & Willis 2004 (checked); they work at analyst level, we have brokers only.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows from eligible brokers; `SK_rc(b, k−1)` (G8), built only from events realised by `k`−1.
- **Construction:** `p = pct(SK_rc)` among eligible brokers at `k`−1. *x* = `a` × max(0, 2`p` − 1). Score = `DECAY(x, k, 42)`.
- **Variants:** skill horizon *h* ∈ {5, 21, 63}; a long-short version that fades the bottom half, *x* = `a`·(2`p` − 1); skill for upgrades and downgrades separately; an expanding window from 2010. Expect *h* = 21.
- **Predictions:** positive; events from the top third of brokers drift more than those from the bottom third. Report the rank autocorrelation of broker skill between non-overlapping three-year windows. Doubt it if that autocorrelation is zero: then there is no persistent skill at broker level.
- **Closest known factor / old idea:** none old; the brief lists track records as untested.
- **Priority:** A — a classic result this data can test for the first time here.

#### AN58 · `bk_skill_pt` — The same for target changes
- **Thesis:** Target changes are far more numerous than rating changes, so broker skill can be estimated more precisely on them, if it exists there.
- **Origin:** adapted from Mikhail, Walther & Willis 2004 (checked); Bradshaw, Brown & Huang 2013 (from memory: persistence in target accuracy is weak).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** items with `dT` (base chain) from eligible brokers; `SK_pt(b, k−1)`.
- **Construction:** `p = pct(SK_pt)`. *x* = sign(`dT`) × min(|`dT`|, 0.5)/0.25 × max(0, 2`p` − 1). Score = mean of *x* over the company's items in *t*−41 … *t*, 0 if none.
- **Variants:** skill measured on `pt_dir` alone (no old target needed, most events); skill horizon 21 or 63; skill as target accuracy, −|ln(`P[k+252]`/`T`)|, which needs 252 sessions to realise.
- **Predictions:** positive, weaker than AN57 per event but with more events. Doubt it if skill doesn't persist.
- **Closest known factor / old idea:** `dx_pt_rev_mom`, weighted by broker.
- **Priority:** B — more data than AN57, a weaker prior.

#### AN59 · `bk_skill_local` — Track records by industry and by company
- **Thesis:** Skill is local. A broker may be good in semiconductors and useless in banks, or good on the one company it knows well.
- **Origin:** new (related: Loh & Stulz 2011 find previously influential analysts stay influential, checked).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** signed items (`RC`, or |`dT`| ≥ 0.05) from eligible brokers; `sic2`.
- **Construction:** `SK_ind(b, g, t)`: as `SK_rc` but pooling signed items of broker *b* in `sic2` *g* over three years, shrunk toward the broker's overall skill with weight *n*/(*n*+20). `SK_stk(b, i, t)`: the same on company *i*, shrunk toward `SK_ind` with weight *n*/(*n*+5). For a new signed item `e`: *x* = `e` × (2·`pct(SK_stk)` − 1). Score = `DECAY(x, k, 42)`.
- **Variants:** industry level only; company level only; top quarter only.
- **Predictions:** positive; the company level adds over the industry level only in ranks 1-1,000, where there are enough events. Doubt it if neither persists out of sample.
- **Closest known factor / old idea:** AN57, finer.
- **Priority:** B — a natural refinement, with a risk of fitting noise.

#### AN60 · `bk_skilled_ignored` — Good record, small impact
- **Thesis:** The market knows the famous brokers: their calls move the price at once and leave little drift. A broker with a good record and a small day-0 impact is under-weighted by investors, and its calls should drift most.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** `RC` rows; `SK_rc`, `IM_rc` (G8).
- **Construction:** `ign = pct(SK_rc) − pct(IM_rc)`. *x* = `a` × clip(`ign`, 0, 1). Score = `DECAY(x, k, 21)`.
- **Variants:** impact measured on the opening gap of `PRE` items; target changes in place of rating changes; *x* = `a` × `pct(SK_rc)` × (1 − `pct(IM_rc)`).
- **Predictions:** positive, and larger per event than AN57. Doubt it if high-impact brokers drift more (the information-quantity story of AN5).
- **Closest known factor / old idea:** none old.
- **Priority:** B — combines two broker statistics in a way the literature hasn't.

#### AN61 · `bk_rare_action` — A downgrade from a broker that rarely downgrades
- **Thesis:** A downgrade from a broker that almost never downgrades is a bigger surprise than one from a broker that downgrades routinely. The same holds for upgrades from habitual downgraders.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `RC` rows; `UPSHARE(b, k−1)`.
- **Construction:** surprise = 1 − `UPSHARE` for an `UP`, `UPSHARE` for a `DN`. *x* = 2·`a`·surprise. Score = `DECAY(x, k, 42)`.
- **Variants:** the share of the broker's items that are rating changes at all (a broker that rarely changes ratings): *x* = `a` × (1 − `pct` of that share); with levels, the broker's share of Sell ratings.
- **Predictions:** drift rises with surprise. Doubt it if the slope is zero or negative.
- **Closest known factor / old idea:** none old.
- **Priority:** B — cheap to build from fields that exist.

#### AN62 · `bk_relative_tone` — Singled out by the broker
- **Thesis:** A broker that upgrades one stock in a week when it is cutting everything else is singling it out. An upgrade in a week when the broker raises everything is a market call.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** signed items by broker.
- **Construction:** `tone_b[k]` = mean of `e` over broker *b*'s signed items on all other companies in `k`−9 … `k` (at least 8 items). For a signed item: *x* = `w` × (`e` − `tone_b`), `w` = 2 for an `RC` row, 1 for a target change. Score = `DECAY(x, k, 21)`.
- **Variants:** window 5, 10, 21; rating changes only; tone within the same `sic2` only (then close to AN21's same-broker variant).
- **Predictions:** positive, and better than the raw signed item. Doubt it if there is no gain.
- **Closest known factor / old idea:** none old.
- **Priority:** B — the broker-level analogue of industry-relative.

#### AN63 · `bk_predicted_follow` — Brokers that habitually follow others
- **Thesis:** Some brokers habitually follow others. If broker B has historically acted within ten days of broker A on the same stocks, then after A acts, B's follow-up and its price impact are predictable.
- **Origin:** new (related: Cooper, Day & Lewis 2001, from memory).
- **Type · horizon:** event-driven · weeks
- **Inputs:** signed items (`RC`, or `pt_dir` ≠ 0) by broker; the live target book.
- **Construction:** monthly, for each ordered pair (A, B) of eligible brokers: `f_AB` = the share of A's signed items in the trailing 756 sessions, on companies where B had a live target, that B followed with a same-direction signed item within 10 sessions (at least 30 such items). `f0_B` = B's unconditional 10-session rate of signed items per covered company. `lift = max(0, f_AB − f0_B)`. When A issues `e` on company *i* at `k`: `F` = Σ of `lift_AB` over brokers B with a live target on *i* and no item in `k`−5 … `k`. *x* = `e`·`F`. Score = `HOLD(x, k, 10)`.
- **Variants:** a simple version, `F` = the number of other brokers with a live target and no item in the last 21 sessions ("room to follow"); `lift` weighted by B's `IM_rc`.
- **Predictions:** positive; the simple version captures most of it. Doubt it if zero.
- **Closest known factor / old idea:** AN10 from the other side.
- **Priority:** C — complex; the simple variant is the one to run first.

#### AN64 · `bk_off_schedule` — An item at an unusual time for that broker
- **Thesis:** Each broker has a publication routine. An item at an unusual time for it, say a morning-only house publishing at 13:00, signals urgency.
- **Origin:** new
- **Type · horizon:** event-driven · days
- **Inputs:** signed items with `slot` from eligible brokers.
- **Construction:** `share(b, slot)` over the broker's items in the trailing 504 sessions. `rarity = 1 − share(b, slot of the item)`. *x* = `e`·`rarity` if `rarity` ≥ 0.8, else 0. Score = `DECAY(x, k, 5)`.
- **Variants:** four time bins (before 07:00, 07:00-09:30, 09:30-12:00, 12:00-15:30); rating changes only; *H* ∈ {3, 5, 10}.
- **Predictions:** positive. Doubt it if zero. The time is Benzinga's publication time, not the broker's release time, so rarity may reflect Benzinga's desk.
- **Closest known factor / old idea:** AN18, made relative to the broker.
- **Priority:** C — the timestamp may not be the broker's.

#### AN65 · `bk_pounding` — A broker reiterating the same name again and again
- **Thesis:** A broker that reiterates one name several times within weeks is marketing it to clients. Marketing brings buying and attention now and leaves less to come.
- **Origin:** new
- **Type · horizon:** reversal · weeks
- **Inputs:** `MAINT` rows by (company, broker).
- **Construction:** `c_b` = the broker's `MAINT` items with `pt_dir` ≥ 0 on the company in *t*−41 … *t*. `pound` = Σ_b max(0, `c_b` − 1) / (mean of `c_b` over that broker's covered names + 0.5). Score = −`rk(pound)` among names with `pound` > 0; 0 elsewhere.
- **Variants:** sign flipped (follow the pounding); split by the stock's 42-session return (after a fall it is a defence, see AN78; after a rise it is marketing); window 21, 42, 63.
- **Predictions:** uncertain; prior: fade after a rise, follow after a fall. Doubt it if both are zero.
- **Closest known factor / old idea:** none old.
- **Priority:** C — Benzinga's choice of what to report may dominate the count.

#### AN66 · `bk_solo_vs_bulk` — The broker's only item that day
- **Thesis:** An item published as part of a 20-stock sweep is routine maintenance. A broker that publishes on a single stock that day has a reason specific to it.
- **Origin:** adapted from Loh & Stulz 2011 (checked).
- **Type · horizon:** event-driven · weeks
- **Inputs:** signed items by broker and session.
- **Construction:** `m` = the number of distinct companies broker *b* has signed items on in session `k`. For `RC` rows and target changes with |`dT`| ≥ 0.05 (base chain; or any `pt_dir` ≠ 0 where `dT` is missing): *x* = `e` / √`m`. Score = `DECAY(x, k, 21)`. Report solo (`m` = 1) against bulk (`m` ≥ 5).
- **Variants:** `m` counted within `sic2`; binary; target changes only.
- **Predictions:** solo beats bulk. Doubt it if bulk days, which follow sector news, drift as much.
- **Closest known factor / old idea:** none old.
- **Priority:** B — one line of code on top of any event idea.

#### AN67 · `bk_reinitiation` — Resumed coverage against first-time coverage
- **Thesis:** An "initiation" by a broker that covered the company before is a resumption, after a deal's quiet period or a change of analyst. The broker may have just banked the company and be conflicted, or the new analyst may start with a clean sheet. A first-time initiation is a choice to add the stock.
- **Origin:** new (the conflict mechanism is Michaely & Womack 1999, from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `INIT` rows with a broker; the broker's earlier items on the company since 2010.
- **Construction:** `re` = the broker has an earlier item on the company; `gap` = sessions since it. Two scores, each `DECAY(+1, k, 42)`: first-time initiations, and resumptions. For resumptions with a valid target and a previous target: *x* = sign(`dT`) across the gap instead of +1.
- **Variants:** `gap` < 126 (quiet period) against `gap` ≥ 252 (analyst change); with levels, *x* as in AN30 inside each group.
- **Predictions:** first-time initiations drift more than resumptions; resumptions drift with the sign of `dT`. Doubt it if the two groups don't differ.
- **Closest known factor / old idea:** `dx_coverage_change` pooled both.
- **Priority:** C — the verb (resume, assume, reinstate) isn't kept by the parser, so the split is inferred.

## E. Coverage and attention

#### AN68 · `cv_true_initiation` — A broker's first-ever coverage of a stock
- **Thesis:** A broker commits resources when it starts covering a stock and does so mostly for stocks it likes. New coverage also widens the investor base. Positive drift should follow, most where coverage was thin.
- **Origin:** Irvine 2003; McNichols & O'Brien 1997; Merton 1987 (all from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `INIT` rows with a broker; the broker's item history since 2010; `NB[k−1]`.
- **Construction:** a true initiation = `INIT` with no earlier item by that broker on the company since 2010. *x* = 1/√(1 + `NB[k−1]`). Score = `DECAY(x, k, 42)`, one-signed (not standardised), 0 elsewhere.
- **Variants:** *H* ∈ {21, 42, 63}; `NB[k−1]` ≤ 3 only; excluding securities with fewer than 126 sessions of bars (those belong to AN69); resumptions as a placebo.
- **Predictions:** positive. Stronger at low `NB` and in the smaller half. Doubt it if zero or negative in 2020-2023, when many initiations were on new listings.
- **Closest known factor / old idea:** `dx_coverage_change` (0.29, the net change in broker count). Adds the event date, the first-time filter and the thin-coverage weight.
- **Priority:** B — the old version was a slow count; the event may be sharper.

#### AN69 · `cv_initiation_wave` — Several brokers initiating at once
- **Thesis:** When several brokers initiate within days, typically the underwriters when an IPO quiet period ends, the notes are uniformly positive and expected. The stock runs up into the date; afterwards the supportive news is spent.
- **Origin:** Bradley, Jordan & Ritter 2003 (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `INIT` rows with a broker; the security's first bar date.
- **Construction:** event row *s* = the first row where at least 3 distinct brokers have an `INIT` on the company in *s*−2 … *s*. `age` = sessions since the security's first bar. *x* = −1 if `age` ≤ 60, else −0.5. Score = `DECAY(x, s+1, 21)`.
- **Variants:** at least 2, 3, 4 brokers; start at *s*; new listings only; fade only if `CAR(s−5, s)` > 0.
- **Predictions:** the stock under-performs after the wave, more so after a run-up. Recent listings may not be universe members yet, so the sample is small. Doubt it if the drift is positive; then merge into AN68.
- **Closest known factor / old idea:** `dx_coverage_change` counted these as positive.
- **Priority:** B — a known event with the opposite sign to the old idea.

#### AN70 · `cv_first_coverage` — The first broker on a neglected stock
- **Thesis:** The first broker to pick up a neglected stock brings it to institutional attention: less information asymmetry, broader ownership, a higher price.
- **Origin:** Demiroglu & Ryngaert 2010 (from memory); Merton 1987 (from memory).
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** true initiations (AN68); `NB[k−1]`; bars; non-analyst article counts.
- **Construction:** event = a true initiation at `k` with `NB[k−1]` = 0, on a security with at least 252 sessions of bars and at least one non-analyst Benzinga article in the trailing 252 sessions (so that zero analyst items isn't just Benzinga ignoring the name). *x* = +1. Score = `DECAY(x, k, 63)`.
- **Variants:** `NB[k−1]` ≤ 1; *H* ∈ {42, 63, 126}; without the article condition.
- **Predictions:** positive, almost all in ranks 1,001-2,000. Doubt it if there is no day-0 reaction either: then `NB` = 0 is a hole in Benzinga's reporting, not neglect.
- **Closest known factor / old idea:** `dx_coverage_change`; this isolates the step from zero.
- **Priority:** B — the smaller half is new to the universe and is where this lives.

#### AN71 · `cv_abnormal_coverage` — More coverage than size and turnover explain
- **Thesis:** Analysts choose to cover stocks with good prospects and drop those without. Coverage beyond what size, turnover and past returns explain is a vote with resources.
- **Origin:** Lee & So 2017 (checked).
- **Type · horizon:** risk premia and quality · 3-12 months
- **Inputs:** `NB` at month end; `mcap`, `dv63`, `logp`; non-analyst article counts.
- **Construction:** at each month end, regress ln(1 + `NB`) across members on ln `mcap`, ln(`dv63`·252/`mcap`), the 252-session return and ln(1 + non-analyst Benzinga articles in the trailing 252 sessions). The residual is the score, held for the next month.
- **Variants:** without the article control; `NI_252` in place of `NB`; the 12-month change in the residual; estimated within each size half.
- **Predictions:** positive, as in the paper. Stronger in the smaller half. Doubt it if negative (a neglect premium wins) or unstable across the 2021 format change.
- **Closest known factor / old idea:** `dx_coverage_change` (weak). This is a level residual, and it controls for Benzinga's own attention to the name.
- **Priority:** B — a published result with a clear implementation.

#### AN72 · `cv_silent_drop` — Brokers that have gone quiet on a stock
- **Thesis:** Brokers rarely publish a Sell; they stop writing. A broker that used to publish regularly on a stock and has gone quiet, while still active elsewhere, has probably dropped it or has nothing good to say.
- **Origin:** Scherbina 2008 (checked); McNichols & O'Brien 1997 (from memory).
- **Type · horizon:** momentum and drift · 3-12 months
- **Inputs:** items by (company, broker) over the trailing three years.
- **Construction:** base pairs = (company, broker) with at least 3 items in *t*−755 … *t*−253. `g` = the pair's median gap between items in that period. The pair is silent if the broker has no item on the company in the last max(252, 3`g`) sessions while the broker's own total item count in the last 252 sessions is at least half its count in the 252 before. `share_silent` = silent pairs / base pairs (at least 3). Score = the cross-sectional residual of −`share_silent` on `NB` and ln `mcap`.
- **Variants:** 2`g` or 3`g`; 189 or 252 sessions; silent brokers whose last item was positive (`UP` or `PTU`) count double (quiet instead of reversing); orphaned initiations (an `INIT` and nothing after it for 252 sessions).
- **Predictions:** names with many silent brokers under-perform, slowly. More reliable from 2018, when Benzinga's coverage is steadier. Doubt it if the sign flips between 2012-2019 and 2020-2023, which would point to Benzinga's reporting, not brokers.
- **Closest known factor / old idea:** `dx_coverage_change` (net count). This separates a broker's choice to stop from a change in what Benzinga reports.
- **Priority:** B — the brief's "losing coverage" question, built at broker level.

#### AN73 · `cv_abnormal_silence` — No analyst item for unusually long
- **Thesis:** A stock that normally gets an analyst item every two weeks and has had none for two months: either nothing is happening, or analysts are avoiding it.
- **Origin:** new
- **Type · horizon:** risk premia and quality · 1-3 months
- **Inputs:** item sessions per company (all rows, so the 2021 format change doesn't matter); `z`.
- **Construction:** `d` = sessions since the company's last item; `g` = its median gap between item-sessions over *t*−504 … *t*−1 (at least 6 items). `sil = ln((d + 1)/(g + 1))`, clipped to [−2, 3]. Score = −`sil`.
- **Variants:** sign flipped (a neglect premium); silence after a |`z`| ≥ 2 fall against silence in calm; `sil` residualised on `σ`.
- **Predictions:** silence after a sharp fall predicts under-performance; silence in calm predicts nothing. Doubt it if there is no pattern in either.
- **Closest known factor / old idea:** AN72 at company level, faster.
- **Priority:** C — the unconditional sign is unclear.

#### AN74 · `cv_burst_unsigned` — A burst of analyst items, whatever their direction
- **Thesis:** A burst of analyst items pulls retail and momentum attention to a stock. Attention-driven buying lifts the price for a while; those who don't own the stock can't sell it, so attention pushes one way.
- **Origin:** adapted from Barber & Odean 2008 (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** item counts per company (all rows).
- **Construction:** `n5` = items in *t*−4 … *t*; `base` = the company's mean 5-session count over *t*−257 … *t*−5. `abn = (n5 − base) / √(base + 0.5)`. Score = −min(max(0, `abn`), 6), ranked among names with `abn` > 0; 0 elsewhere.
- **Variants:** residualised on |`CAR(t−4, t)`| so that it is attention beyond the move itself; bursts with net positive tone only; windows 3, 5, 10.
- **Predictions:** mild under-performance over the next 2-4 weeks, concentrated in the smaller half and in positive bursts. Doubt it if the sign is positive.
- **Closest known factor / old idea:** attention and volume-spike reversal; none old with analyst items.
- **Priority:** C — likely better as a conditioner.

#### AN75 · `cv_analyst_news_share` — Analyst attention against news attention
- **Thesis:** Stocks that analysts are busy with but the general news ignores are professionally followed and dull. Stocks with a lot of news and few analyst items are story stocks followed by retail, and those are more prone to overpricing.
- **Origin:** new (a question in the brief).
- **Type · horizon:** risk premia and quality · 1-3 months
- **Inputs:** analyst item counts; counts of non-analyst Benzinga articles (`n_tickers` ≤ 3, in none of the six analyst channels) by their `known`; `mcap`.
- **Construction:** over the trailing 126 sessions: `A` = analyst items, `W` = other articles. `share = (A + 1)/(A + W + 2)`. Score = the cross-sectional residual of logit(`share`) on ln `mcap`.
- **Variants:** 63, 126, 252 sessions; `W` restricted to the channels `movers`, `trading ideas` and `options` (retail-type news); the 63-session change in the share.
- **Predictions:** weakly positive (analyst-heavy names do better). Stronger in 2020-2023. Doubt it if zero.
- **Closest known factor / old idea:** none old.
- **Priority:** C — an indirect story.

#### AN76 · `cv_post_drop_abandon` — Who keeps covering after a collapse
- **Thesis:** After a collapse some brokers keep covering and cut their targets; others disappear. A stock that loses its analysts after a fall drops out of institutional view.
- **Origin:** new (a question in the brief).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** `logp`; items by broker around the trigger.
- **Construction:** trigger row *s* = the first row where `logp[s−1] − logp[s−127]` ≤ ln(0.6). `pre` = brokers with an item on the company in *s*−252 … *s*−1 (at least 3). At *s*+63: `retained` = the share of `pre` with at least one item in *s* … *s*+63. *x* = `retained` − 0.5. Score = `HOLD(x, s+64, 126)`.
- **Variants:** trigger at −30%, −40%, −50%; evaluation after 42, 63, 126 sessions; sign flipped.
- **Predictions:** retained coverage positive, abandonment negative. Doubt it if abandoned names rebound more (neglect and reversal).
- **Closest known factor / old idea:** `dx_coverage_change`, conditioned on a collapse.
- **Priority:** C — few events and a slow signal.

#### AN77 · `cv_broker_exit` — A covering broker disappears altogether
- **Thesis:** When a broker closes or is merged away, the stocks it covered lose an information producer for reasons unrelated to their prospects. Less information means a higher required return, so prices fall.
- **Origin:** Kelly & Ljungqvist 2012; Hong & Kacperczyk 2010 (both from memory).
- **Type · horizon:** event-driven · 3-12 months
- **Inputs:** broker item counts by month; `NB`.
- **Construction:** a broker exits at month end *m* if it had at least 100 items in each of the two previous years and none anywhere in the 126 sessions to *m*. Exits detected between 2021-04 and 2021-12 are ignored (the format change). Affected companies: those where the broker had an item in the 252 sessions before its last item and `NB` at that time was ≤ 5. *x* = −1/`NB`. Score = `HOLD(x, first session after m, 126)`.
- **Variants:** detection after 63 or 126 sessions; `NB` ≤ 3; sign flipped.
- **Predictions:** under-performance. The exit is detected 126 sessions late by construction, so most of the effect may be gone. Doubt it if zero.
- **Closest known factor / old idea:** `dx_coverage_change`; this uses only losses that the stock didn't cause.
- **Priority:** C — late detection and noisy broker keys.

## F. Analyst response to price shocks

#### AN78 · `sr_defended_drop` — Analysts defend a stock after a sharp fall
- **Thesis:** After a sharp fall, brokers must choose: defend (reiterate, hold or raise the target) or capitulate (downgrade, cut hard). A defence says that those who know the company best think the market overreacted.
- **Origin:** new; the asymmetry of analyst responses is in Conrad, Cornell, Landsman & Rountree 2006 (checked).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `z[d]`; items with `k` in *d* … *d*+2; `dT` (base chain) where available.
- **Construction:** shock day *d*: `z[d]` ≤ −3. Among distinct brokers with an item with `k` in *d* … *d*+2: `D` = those with a `DN`, or `dT` ≤ −0.15, or `pt_dir` = −1 with `dT` missing; `F` = those with an `UP`, or a `MAINT`/`NOACT` item with `pt_dir` ≥ 0. `def = (F − D)/(F + D + 1)`, needs `F + D` ≥ 1. Score = `DECAY(def, d+3, 21)`.
- **Variants:** threshold −2.5, −3, −4; response window 1, 2, 5 sessions; a cut counts as a defence if it is smaller than half the fall (`dT` > 0.5·`ar[d]`); covered names (`NB` ≥ 3) with no response as a third state.
- **Predictions:** positive: defended falls recover relative to capitulated ones. Stronger in ranks 1-1,000. Doubt it if capitulated falls rebound more, which is AN2's story; the two are read together.
- **Closest known factor / old idea:** short-term reversal after large falls, split by the analysts' verdict.
- **Priority:** A — uses analysts where they are most useful, judging a move that has already happened.

#### AN79 · `sr_confirmed_move` — Large moves that analysts confirm, and those they ignore
- **Thesis:** A large move that analysts confirm, with several target changes the same way within two days, is about fundamentals and continues. A large move that no analyst reacts to, in a stock they cover, is more likely liquidity or sentiment, and reverts.
- **Origin:** new (related: Chan 2003 on returns with and without news, from memory).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `z[d]`; signed items with `k` in *d* … *d*+2; `NB[d−1]`.
- **Construction:** shock day *d*: |`z[d]`| ≥ 2.5, `s` = sign. `conf` = (brokers with `e` = `s`) − (brokers with `e` = −`s`) over `k` in *d* … *d*+2. If `conf` ≥ 2: *x* = `s` × min(`conf`, 5)/2. If `NB[d−1]` ≥ 4 and the company has no item at all in the window: *x* = −0.5·`s`. Otherwise 0. Score = `DECAY(x, d+3, 21)`.
- **Variants:** the confirmed leg only; the unconfirmed leg only; threshold 2, 2.5, 3; `conf` divided by `NB`.
- **Predictions:** positive. The confirmed leg overlaps post-earnings drift, so report days with and without the `ERN` flag separately. Doubt it if unconfirmed moves continue.
- **Closest known factor / old idea:** post-earnings drift and short-term reversal, sorted by analyst response.
- **Priority:** A — gives one rule for when a large move continues and when it reverts.

#### AN80 · `sr_jump_chase_or_fade` — After a jump: target raises or valuation downgrades
- **Thesis:** After a sharp rise analysts either chase (raise targets) or take the other side (downgrade on valuation, or leave the target alone). A valuation downgrade after a jump means the informed party thinks the move went too far.
- **Origin:** adapted from Conrad, Cornell, Landsman & Rountree 2006 (checked: after large rises analysts are as likely to downgrade as to upgrade).
- **Type · horizon:** event-driven · weeks
- **Inputs:** `z[d]`; items with `k` in *d* … *d*+2.
- **Construction:** shock day *d*: `z[d]` ≥ 3. `C` = brokers with `pt_dir` = +1 or an `UP`; `Fd` = brokers with a `DN`, or a `MAINT`/`NOACT` item with `pt_dir` ≤ 0. *x* = (`C − Fd`)/(`C + Fd` + 1). Score = `DECAY(x, d+3, 21)`.
- **Variants:** threshold 2.5, 3, 4; days without the `ERN` flag only; the upside left: the mean of new targets in the window over `P[d]`, minus 1, ranked among shocked names.
- **Predictions:** positive: chased jumps continue, faded jumps revert. Doubt it if the two don't differ.
- **Closest known factor / old idea:** AN78's mirror on the up side.
- **Priority:** B — the up side is less clear than the down side.

#### AN81 · `sr_analyst_day_momentum` — Returns on analyst days against returns on other days
- **Thesis:** Returns on days when analysts publish are responses to information and tend to continue. Returns on other days hold more noise and tend to revert. Split the past month's return into the two parts.
- **Origin:** adapted from Chan 2003 (from memory).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `ar` to *t*−1; the item sessions of each company.
- **Construction:** `A[u]` = 1 if the company has an item with known session *u*. Over *u* in *t*−21 … *t*−1: `ra` = Σ `ar[u]`·`A[u]`; `rn` = Σ `ar[u]`·(1 − `A[u]`). Score = `rk(ra) − rk(rn)` among names with at least one analyst day in the window; 0 elsewhere.
- **Variants:** window 21, 42, 63; `ra` alone; analyst days limited to signed items, or to `QUIET` items; for `PRE` items, add the session before.
- **Predictions:** positive: `ra` continues, `rn` reverts. Stronger in the smaller half. Doubt it if `ra` reverts too.
- **Closest known factor / old idea:** short-term reversal split by news; the News cluster may build the all-news version.
- **Priority:** B — needs only item dates, so it is robust to every parsing problem.

#### AN82 · `sr_downgrade_hazard` — Stocks due a downgrade
- **Thesis:** Downgrades are partly predictable: they follow price falls, targets left far above the price, and downgrades of industry peers. If the market doesn't fully anticipate them, a high downgrade hazard is a short before the event.
- **Origin:** new
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** features below, all known at *t*; `DN` events as the training target.
- **Construction:** a logistic model refitted each month end on all member-months from 2010 up to two months before, target = any `DN` on the company in the next 21 sessions. Features, fixed here: the 21- and 126-session returns, `IU`, `pend` (AN41), the share of live targets older than 126 sessions, the industry's `DN` rate over 21 sessions, `NB`, the company's own `DN` and `PTD` counts over 63 sessions, sessions since the last item. Score = the cross-sectional residual of −(predicted probability) on the two return features.
- **Variants:** the upgrade hazard (positive sign); the difference of the two; without residualisation.
- **Predictions:** names with a high residual hazard under-perform. Doubt it if zero, which is likely in ranks 1-1,000.
- **Closest known factor / old idea:** momentum and reversal, which is why the score is a residual.
- **Priority:** C — a model-based idea; worth one run.

## G. Spillovers

#### AN83 · `sp_corr_peer_rc` — Analyst news on the closest co-movers
- **Thesis:** The news in a rating change often applies to close competitors, and investors and analysts update the peers with a delay. Because portfolios are industry-neutral, the peer set must be narrower than the industry: each stock's closest co-movers.
- **Origin:** adapted from Hameed, Morck, Shen & Yeung 2015 (checked). The old `rx_event_pt_sic_21` used the whole industry.
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `CORR10` (G10); signed items of the peers; own items and returns.
- **Construction:** for each company, `S[t]` = `EW` (half-life 5) of the daily sum over distinct brokers of 2·`a` for `RC` rows plus `pt_dir` for target changes. `peer[t]` = mean of `S_j[t]` over `CORR10`. Score = the cross-sectional residual of `peer` on the company's own `S` and its own 5-session return.
- **Variants:** half-life 3, 5, 10; `QUIET` peer items only; rating changes only; peers' true initiations counted as +1; peers = the 5 nearest in ln `mcap` within `sic2`.
- **Predictions:** positive. Stronger for thinly covered receivers and well-covered senders. Doubt it if zero after the own-return control: then it is return lead-lag, not analyst news.
- **Closest known factor / old idea:** `rx_event_pt_sic_21` (0.55). Narrower peers that survive industry neutralisation, ratings as well as targets.
- **Priority:** B — fixes the peer definition of an old idea that worked.

#### AN84 · `sp_bellwether` — From heavily covered leaders to thinly covered peers
- **Thesis:** Information flows one way: revisions on heavily followed industry leaders move thinly followed peers with a lag, not the reverse.
- **Origin:** Hameed, Morck, Shen & Yeung 2015 (checked).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** `NB`, `mcap`, `sic2` at month end; `S` of AN83; `ar` correlations.
- **Construction:** bellwethers of a `sic2` = its 3 members with the highest `NB` (ties by `mcap`), `NB` ≥ 8. Receivers = members with `NB` ≤ 3. `ρ_ij` = correlation of `ar` over the 252 sessions to the month end, floored at 0. Receiver score = Σ over bellwethers *j* of `ρ_ij`·`S_j[t]`; other names 0.
- **Variants:** receivers with `NB` ≤ 5; half-life 3, 5, 10; bellwethers by `mcap`; the reverse direction as a placebo.
- **Predictions:** positive, and the reverse placebo zero. Doubt it if the placebo is as strong.
- **Closest known factor / old idea:** industry lead-lag from large to small firms; here the sender is defined by coverage and the signal is analyst news.
- **Priority:** B — a published one-way effect that suits the wider universe.

#### AN85 · `sp_cocov_momentum` — Return momentum across stocks that share brokers
- **Thesis:** Stocks covered by the same brokers are linked in ways industry codes miss. Their returns lead each other's because the shared analysts and their readers update slowly.
- **Origin:** Ali & Hirshleifer 2020 (checked). They link stocks by individual analysts; we have only brokers, so links are weighted by how specialised the broker is.
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `COCOV` graph (G10); `logp`.
- **Construction:** `cf[t]` = Σ_j `w_ij` × (`logp_j[t−1] − logp_j[t−22]`). Score = the cross-sectional residual of `cf` on the company's own 21-session return and the `sic2` mean 21-session return.
- **Variants:** return windows 5, 21, 63; graph on 252 or 504 sessions; peers outside the company's `sic2` only (links the neutralisation can't see); the old same-session co-action edges for comparison.
- **Predictions:** positive at one month, weaker than in the paper because broker links are coarse. Stronger for cross-industry links. Doubt it if there is no increment over `dx_analyst_coaction_graph`.
- **Closest known factor / old idea:** `dx_analyst_coaction_graph` (0.57). A different graph: coverage overlap weighted by broker specificity, not same-day co-action.
- **Priority:** B — the strongest published spillover result, in the form this data allows.

#### AN86 · `sp_cocov_signal` — Analyst news across stocks that share brokers
- **Thesis:** Not the peers' returns but the peers' analyst news: when the brokers that cover you are raising targets on the other stocks they cover, your raise is likely next and your fundamentals likely share the cause.
- **Origin:** new (the graph follows Ali & Hirshleifer 2020, checked).
- **Type · horizon:** momentum and drift · 1-3 months
- **Inputs:** `COCOV` graph; the AN35 breadth with *w* = 21 for every company.
- **Construction:** `peer_rev[t]` = Σ_j `w_ij` × `breadth_j[t]`. Score = the cross-sectional residual of `peer_rev` on the company's own breadth, its own 21-session return and the `sic2` mean breadth.
- **Variants:** peers' net rating changes (AN12 with *w* = 63); broker-specific: for each broker covering *i*, that broker's mean `pt_dir` on its other names over 21 sessions, weighted by `idf_b`; an alternative graph with an edge when one broker changed both targets the same way in one session (trailing 504 sessions).
- **Predictions:** positive. Doubt it if zero after the own-breadth control.
- **Closest known factor / old idea:** `dx_analyst_coaction_graph` propagated returns; this propagates analyst news.
- **Priority:** B — combines the best-populated signal with the graph.

#### AN87 · `sp_next_in_line` — Not yet downgraded in an industry-wide wave
- **Thesis:** In a wave of downgrades across an industry, the stocks already downgraded have had their adjustment. Those not yet downgraded share the industry's problem but haven't been marked. Within the industry, the unmarked names are relatively overpriced.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** `DN` and `PTD` items by `sic2`; `NB`.
- **Construction:** a `sic2` is in a down-wave at *t* if, among its members with `NB` ≥ 2 (at least 5), at least 25% have a `DN` or at least 2 brokers with `PTD` in *t*−9 … *t*. In a down-wave: unmarked covered members get −1, marked members 0. Held while the wave lasts and 10 sessions after. Up-waves the same with +1.
- **Variants:** 15%, 25%, 40%; target cuts only; unmarked names weighted by their correlation with the basket of marked names.
- **Predictions:** unmarked names under-perform marked ones over 2-4 weeks. The competing force is that marked names keep drifting (AN1), which flips the sign. Doubt it if marked names keep under-performing.
- **Closest known factor / old idea:** none old; AN21 uses the same wave as a control.
- **Priority:** C — opposes the main drift idea inside the industry.

#### AN88 · `sp_cotag_readthrough` — Companies named together in an analyst article
- **Thesis:** 8% of analyst-channel articles tag two or more tickers, and the parser drops them. The tickers are companies an analyst item put side by side: peers, or the two sides of a comparison. They should move together, and the one that moved less catches up.
- **Origin:** new
- **Type · horizon:** event-driven · weeks
- **Inputs:** analyst-channel articles with `n_tickers` 2 to 4 from `news_tickers` (`known` = `k`); `z[k]` (usable from `k`+1). No text is read.
- **Construction:** for an article with tagged set `S` and each *i* in `S`: *x* = clip(mean of `z_j[k]` over *j* in `S`, *j* ≠ *i*, ±4) − clip(`z_i[k]`, ±4). Score = `DECAY(x, k+1, 10)`.
- **Variants:** without subtracting the company's own move; 2-ticker articles only; *H* ∈ {5, 10, 21}.
- **Predictions:** positive. Doubt it if it is no stronger than the same pair-reversal rule applied to `CORR10` pairs on days without such an article.
- **Closest known factor / old idea:** pair reversal; news co-mention links (Company links cluster) use the same tags as a 12-month graph, not as an event.
- **Priority:** C — the direction of the item is unknown without parsing it.

## H. Timing within the day

#### AN89 · `tm_gap_shortfall` — Opening gap smaller than this kind of item usually gets
- **Thesis:** For a pre-open item we can see at the open how much the market has reacted. Given the broker's usual impact and the type of action, some gaps fall short: the news isn't priced yet, and the rest follows over the next days.
- **Origin:** new
- **Type · horizon:** event-driven · days
- **Inputs:** `PRE`-slot signed items (`RC`, or |`dT`| ≥ 0.10, base chain); `ar_on[k]` (uses today's open); past events realised by `k`−1.
- **Construction:** expected gap `E` = mean of `e × ar_on` over events of the trailing 756 sessions in the same cell: {upgrade, downgrade, target raise, target cut} × {size half} × {third of `pct(IM_rc)`}, at least 50 events. `short = (E − e·ar_on[k]) / σ_on[k]`, clipped to ±3. *x* = `e`·`short`. Score = `DECAY(x, k, 5)`.
- **Variants:** positive shortfalls only (a negative one is an overshoot, which is AN8); cells without the broker third; 15:30-price version, with the shortfall measured from the previous close to 15:30 (expected to be the best).
- **Predictions:** positive. Doubt it if the under-gapped items are simply those the market is right to ignore.
- **Closest known factor / old idea:** none old at daily frequency; the intraday round studied the first minutes after items, not the gap against expectation.
- **Priority:** B — tradable only because the timestamps are exact.

#### AN90 · `tm_late_items` — Items published after 15:30 or outside market hours
- **Thesis:** Items published after 15:30, after the close or at weekends (about 4%) reach few investors until the next morning. The open adjusts, but in thin pre-market trading the adjustment may be incomplete.
- **Origin:** new (a question in the brief).
- **Type · horizon:** event-driven · days
- **Inputs:** signed items (`RC`, or |`dT`| ≥ 0.10) published at or after 15:30 on a session day, or on a non-session day; `ar_on[k]` (uses today's open).
- **Construction:** `g = e × ar_on[k] / σ_on[k]`. *x* = `e` if `g` < 1 (not yet priced), else 0. Score = `DECAY(x, k, 5)`.
- **Variants:** weekend items only; 16:00-20:00 only; unconditional *x* = `e`; fade if `g` ≥ 3.
- **Predictions:** positive. Few events, so noisy. Many after-close items answer after-close results; report with and without the `ERN` flag. Doubt it if zero.
- **Closest known factor / old idea:** none old.
- **Priority:** C — about 4% of items.

## I. Combined flow

#### AN91 · `fl_analyst_tone_flow` — Decayed sum of all signed analyst items
- **Thesis:** Each item is a small signed piece of news. Individually weak, their decayed sum (upgrades, downgrades, raises, cuts, initiations) measures the current direction of analyst opinion on a stock with the widest coverage possible.
- **Origin:** new (the same form as the old Jev news-flow alpha, applied to analyst items).
- **Type · horizon:** momentum and drift · weeks
- **Inputs:** all `IT` rows.
- **Construction:** daily `f[t]` = Σ over distinct brokers with an item known at *t* of: 2·`a` for an `RC` row; `pt_dir` for a target change; +0.5 for an `INIT`. Score = `EW(f, 10)` / √(1 + the company's mean daily item count over the trailing 252 sessions), ranked.
- **Variants:** half-life 5, 10, 21; weights (1, 1, 0); `QUIET` items weighted 1.5; items with the `ERN` flag excluded, to cut the overlap with post-earnings drift.
- **Predictions:** positive, with the widest coverage of any thesis here. It overlaps post-earnings drift and momentum, so report the residual on the 21-session return. Doubt it if nothing is left.
- **Closest known factor / old idea:** `dx_pt_rev_mom` and `dx_analyst_down_drift` are two of its components.
- **Priority:** B — a baseline that every narrower idea should beat per event.

---

## Conditioners

Variables that may not predict returns alone but should change how strongly other signals work. Each is a daily value per stock (or per date), built point in time from the definitions above.

#### ANC1 · `c_coverage_resid` — Coverage relative to size
- **What:** the AN71 residual of ln(1 + `NB`) on size and turnover, month end, used the next month.
- **Inputs:** `NB`, `mcap`, `dv63`.
- **Should strengthen:** drift and slow-information signals of every cluster where coverage is low (post-earnings drift, news drift, analyst drift AN1, AN23). **Should weaken:** the same where coverage is high.

#### ANC2 · `c_item_intensity` — Abnormal analyst activity
- **What:** `abn` of AN74 (items in the last 5 sessions against the company's own trailing year).
- **Inputs:** item counts, all rows.
- **Should strengthen:** reversal after attention-driven moves; continuation of moves that analysts confirmed. **Should weaken:** slow-diffusion signals, because the name is being watched.

#### ANC3 · `c_target_dispersion` — Disagreement between brokers' targets
- **What:** `TPsd / TPmean` over the live book (age ≤ 126, at least 3 brokers), ranked within the date.
- **Inputs:** live target book.
- **Should strengthen:** reversal and overpricing signals, short-interest signals, earnings-surprise drift (uncertain names react more slowly). **Should weaken:** value and relative-value signals built on consensus targets.

#### ANC4 · `c_direction_disagreement` — Brokers moving in opposite directions
- **What:** over 42 sessions, 1 − |`R − C`|/(`R + C`), where `R` and `C` are brokers raising and cutting (0 when all agree, 1 when evenly split); needs `R + C` ≥ 2.
- **Inputs:** `pt_dir`, `a`.
- **Should strengthen:** volatility and reversal signals. **Should weaken:** analyst drift signals (AN12, AN35), which rest on agreement.

#### ANC5 · `c_days_since_item` — How stale the analyst information is
- **What:** sessions since the company's last item of any kind, as `sil` of AN73 (relative to its own usual gap).
- **Inputs:** item sessions, all rows.
- **Should strengthen:** the next analyst event on the name (more accumulated news), and price-based signals that stand in for information. **Should weaken:** target-level signals (AN38-AN45), which are stale by then.

#### ANC6 · `c_target_age` — Mean age of the live targets
- **What:** the mean age in sessions of the targets in the live book (age ≤ 252).
- **Inputs:** live target book.
- **Should strengthen:** `pt_pending_revision` (AN41). **Should weaken:** every signal that reads the level of targets.

#### ANC7 · `c_market_tone` — Market-wide balance of upgrades and downgrades
- **What:** per date, (upgrades − downgrades)/(upgrades + downgrades) over all securities in the trailing 21 sessions, minus its own trailing 252-session mean. A second version uses `PTU` and `PTD`.
- **Inputs:** `RC` rows and `pt_dir`, all securities.
- **Should strengthen:** downgrade and negative-news drift when the tone is low (analysts are more valuable in bad times); momentum when the tone is high. One value per date, so it is a regime input.

#### ANC8 · `c_item_day_load` — How crowded the day is
- **What:** `load[k]` of AN17: the day's count of analyst items across all securities as a percentile of its trailing 252 values; also the same for the company's `sic2`.
- **Inputs:** item counts by date.
- **Should strengthen:** drift after any event known that day (distraction). **Should weaken:** same-day reaction measures.

#### ANC9 · `c_benzinga_elaboration` — How much Benzinga wrote about the item
- **What:** for the company's items of the trailing 21 sessions, the share with `body_len` > 0, and the share also tagged `analyst color`. Each is measured against the same share over all items of the same month, since the no-body share changes by year.
- **Inputs:** `news.parquet` `body_len` and `channels` for the item ids.
- **Should strengthen:** attention and overreaction signals (the item was publicised). **Should weaken:** under-reaction signals.

#### ANC10 · `c_round_target` — Round-number targets
- **What:** per item, whether `pt_new` is a multiple of 5 (of 10 above $100, of 1 below $20); per company, the share of round targets in its live book.
- **Inputs:** `pt_new`.
- **Should weaken:** target-change signals from round targets, which suggest a coarse estimate. **Should strengthen:** nothing expected. Mainly a weight inside AN32-AN36.

#### ANC11 · `c_broker_size_mix` — Large or small brokers covering the stock
- **What:** the mean, over the company's brokers of the trailing 252 sessions, of the broker's percentile by number of companies covered.
- **Inputs:** items by broker.
- **Should strengthen:** drift after analyst events where the mix is small brokers (less distribution). **Should weaken:** it where the mix is large brokers (faster pricing, more day-0 impact).

#### ANC12 · `c_slot_mix` — When the stock's analyst items arrive
- **What:** the share of the company's items of the trailing 252 sessions with `slot` = `INTRA`; per item, the slot itself.
- **Inputs:** `ny`, `slot`.
- **Should strengthen:** next-day continuation for intraday items; opening-gap reversal for pre-open items.

#### ANC13 · `c_stock_drift_history` — How this stock has responded to analyst items before
- **What:** for the company, the mean of `e × CAR(k+1, k+21)` over its signed items of the trailing 756 sessions that are realised by *t*−1 (at least 8), shrunk by *n*/(*n*+10).
- **Inputs:** signed items; `ar`.
- **Should strengthen:** all analyst event signals on names with a history of drift. **Should weaken:** them on names with a history of reversal.

#### ANC14 · `c_rating_dispersion` — Disagreement between brokers' ratings [build]
- **What:** the std of `L3` over the live rating book (`RLn` ≥ 3); also the share of the minority view.
- **Inputs:** G9 levels.
- **Should strengthen:** the reaction to a rating change away from the consensus (AN4), and reversal signals. **Should weaken:** consensus-level signals.

#### ANC15 · `c_upside_level` — How much upside analysts already see
- **What:** `rk(IU)` within the date (book age ≤ 126, at least 2 brokers).
- **Inputs:** live target book; `P[t−1]`.
- **Should strengthen:** negative-surprise signals where upside is high (expectations are high and can be disappointed); positive-surprise signals where upside is low. **Should weaken:** momentum on names whose price is already above the targets.

#### ANC16 · `c_prompted_share` — Reactive or proactive coverage
- **What:** the share of the company's signed items of the trailing 504 sessions that were `PROMPTED` (G7).
- **Inputs:** signed items; G7 flags.
- **Should weaken:** analyst event signals where the share is high (the stock's analysts only echo news). **Should strengthen:** them where it is low.

#### ANC17 · `c_industry_wave` — Analyst activity across the industry
- **What:** for the company's `sic2`, the share of covered members with a signed item in the trailing 10 sessions, and its signed version `I` of AN21.
- **Inputs:** signed items by `sic2`.
- **Should weaken:** stock-level analyst signals during a wave (the news is industry-wide and neutralised). **Should strengthen:** within-industry relative signals (AN22, AN52) and industry lead-lag signals of other clusters.

---

## Cross-source ideas

Ideas that need a source outside this card. A later agent works across sources.

1. **Exact unprompted filter (Earnings calendar).** Rebuild AN1, AN14 and AN53 with "no earnings release within two sessions" taken from the earnings calendar instead of the `ERN` news proxy. This is the old `dx_analyst_down_drift` design, extended to upgrades and target changes.
2. **Rating changes just before results (Earnings calendar).** Ivković & Jegadeesh 2004 (from memory) find revisions in the weeks before an earnings date more informative than those just after. Signed items in the 10 sessions before the expected release date, held through the release.
3. **Target change against the earnings surprise (Earnings).** After a release, the mean `dT` of responding brokers regressed on the EPS and revenue surprise; the residual is what analysts learned beyond the headline numbers (guidance, the call). Expect it to add to post-earnings drift.
4. **Breadth of the analyst response to results (Earnings).** The share of covering brokers that publish within two sessions of a release, and their direction, as a confirmation of the surprise (AN79 on earnings days only).
5. **Downgrades of hard-to-short stocks (Short selling).** Downgrade drift should be larger where short interest or borrow cost is high, because negative news is slower to be priced. Also: target dispersion (ANC3) times short interest, the Miller overpricing test.
6. **Analysts against short sellers (Short selling).** An upgrade into rising short interest, or a downgrade into falling short interest: who is right over the next quarter?
7. **Analysts against insiders (Insider trades).** A downgrade or target cut within 30 days of open-market insider buying, and the reverse. Prior: insiders win.
8. **Analyst actions and institutional ownership (13F).** Drift after rating changes should be larger for stocks with low institutional ownership or few holders; rating changes on names that many funds have just bought (crowded) should reverse more.
9. **Analyst news along supply chains (Company links).** Target breadth (AN35) of a company's customers and suppliers as a predictor for the company; analysts covering the customer aren't the ones covering the supplier.
10. **Underwriter conflicts (Filings and events).** Initiations and resumptions by a broker within 60 sessions of an offering it underwrote (named in the prospectus) should be less informative; initiations by non-underwriters after an IPO more so (Michaely & Womack 1999, from memory).
11. **Quiet-period and lock-up dates (Filings and events).** AN69 with the exact IPO date and the 25-day quiet-period expiry, and the lock-up expiry as a second event.
12. **Consensus upside against fundamental value (Fundamentals).** `IU` compared with a valuation signal (earnings yield, book-to-price). Where both agree the stock is cheap, the value signal should be stronger; where analysts see upside in an expensive stock, the upside is optimism (Engelberg, McLean & Pontiff 2020).
13. **Rating changes and 8-K events (Filings and events).** A cleaner prompt flag from 8-K filings; and analyst responses in the two sessions after an 8-K as a read of its importance (AN79 on filing days).
14. **Downgrades on high off-exchange short volume (Short selling, daily short volume).** Whether informed short selling precedes downgrades, and whether a downgrade without prior short volume drifts more.

## Open questions and data we lack

- **Parser coverage after 2021-Q2.** The broker is found for 72-80% of items and a quarter have no action. A second set of fixed patterns for the newer headline format, written without reference to returns, would restore the broker-based theses (sections D, G) for 2021-2023.
- **Rating level and old target.** G9 and route (b) of G6 are specified above but not built. Sections B and several target theses depend on them. The share of items for which each rule fires should be reported by year before any test.
- **The verb is collapsed.** Initiates, resumes, assumes and reinstates all map to action 2. Keeping the verb would make AN67 exact instead of inferred.
- **`pt_dir` = 0 is ambiguous.** It means both "no target in the headline" and "target unchanged". A separate flag for "target stated and unchanged" would sharpen AN28, AN78 and AN80.
- **Multi-ticker analyst articles (8%) are dropped.** Some are a single action with a second ticker mentioned. A rule to assign the action to the first-named company would add items and give AN88 a direction.
- **`analyst color` (109k articles) is not parsed.** It is the channel most likely to hold longer commentary. Only counts are usable today; reading it needs the language-model pass that is deferred.
- **No analyst names.** Track records at broker level mix many analysts. Bodies from 2018 may name the analyst; an extraction rule would allow analyst-level skill, which is what the literature measures.
- **Broker keys.** The first 8 letters merge some brokers and split others across spellings. A hand-checked map of the 150 most active keys (by item count, not by reputation) would help sections D and G.
- **Benzinga's selection.** An item exists because Benzinga wrote it. Coverage counts, silences and exits (AN68-AN77) measure Benzinga's reporting as much as brokers' behaviour. A structured ratings feed with a full history of every broker's rating and target would remove this, and would give the consensus level directly.
- **Timestamps are Benzinga's.** The broker's note may have reached clients hours earlier. The timing theses (AN18, AN64, AN89, AN90) measure public availability, which is what matters for us, but "urgency" readings are weaker for it.
- **Latest version only.** Titles, channels and tickers can be edited after publication (1-2% of articles a year). Text-rule extraction from teasers and bodies inherits that small risk.
- **Target horizon.** Targets are assumed to be 12-month. Some brokers use other horizons, which adds noise to `U` and `IU`.
- **No estimates.** There are no EPS or revenue forecasts by broker, so the well-known result that rating changes backed by estimate changes are more informative can't be tested here.
- **15:30 price.** Several variants (AN18, AN89) need the price at 15:30 on the event day. They are marked and should be run once that panel exists for the full universe.
- **Split basis of targets.** On a split day it is unclear whether a target published that morning is on the old or the new share basis. G6 drops targets whose ratio to the price is implausible, which should catch most errors; a check on a sample of split days would confirm it.
- **Using news to define "quiet".** The card allows Benzinga news counts as attention conditioners. G7 uses them (and two channel flags) to mark an item as prompted. If that is outside the intended scope, the `MOVE`-only variant of each thesis is the fallback.

## Removed or merged in the second pass (65)

Removed as exact repeats of old ideas, plain known factors, neutralised by construction, or unsupported by the data; or merged into a surviving thesis as a variant.

1. Plain signed upgrade/downgrade drift, no filter → the baseline variant of AN1 and AN24.
2. Unprompted downgrades with the earnings-calendar filter → exact repeat of `dx_analyst_down_drift`; cross-source 1.
3. Six-month downgrade drift in small caps → variant of AN1 and AN13.
4. Cascading downgrades by different brokers → merged into AN9.
5. Rating-change asymmetry in bad markets → conditioner ANC7.
6. Two-level rating moves → variant of AN24.
7. Downgrade with the target still above the price → variant of AN14.
8. Upgrade where prior upside was already high → merged into AN15.
9. Consensus rating level alone → plain known factor with a weak record; kept only inside AN25 and AN31.
10. Target revision momentum on the headline old target → exact repeat of `dx_pt_rev_mom`; replaced by AN32.
11. Target change scaled by volatility → variant of AN32.
12. Small against large target changes → threshold variants of AN32 and AN53.
13. Change in the carried-forward consensus target → variant of AN32.
14. Target-implied return within industry → exact repeat of `dx_pt_implied_ret`; replaced by AN38-AN40.
15. Level of target dispersion as an alpha → tested as an old variant; conditioner ANC3.
16. Industry-level implied upside for sector rotation → removed by industry neutralisation.
17. Market-wide analyst tone as a timing signal → not market-neutral; conditioner ANC7.
18. Round-number targets as an alpha → conditioner ANC10.
19. Speed at which the price reaches a target → no distinct mechanism; duplicate of AN51.
20. New target below the price as an implicit sell → variant of AN15 and AN28.
21. Large against small brokers as an alpha → conditioner ANC11.
22. A broker's share of first moves → variant of AN10.
23. Post-earnings days when every broker publishes → cross-source 4.
24. Track records of individual analysts → no analyst identity in the data; open question.
25. Star analysts by external rankings → no data, and hindsight risk.
26. Underwriter conflict in initiations → cross-source 10.
27. Change in the number of brokers → exact repeat of `dx_coverage_change`; replaced by AN68-AN72.
28. Low coverage as a neglect premium → the sign test inside AN71.
29. Analyst activity ahead of earnings → cross-source 2.
30. Industry-mean target raises of peers → exact repeat of `rx_event_pt_sic_21`, and neutralised; replaced by AN83.
31. Industry downgrade waves as an industry signal → neutralised; survives as AN21, AN87 and ANC17.
32. Analyst news along supply chains → cross-source 9.
33. Analyst actions propagated through common owners → old `rx_event_rating_own13f_63`, weak; cross-source.
34. Return spillover over the same-session co-action graph → exact repeat of `dx_analyst_coaction_graph`; a comparison variant of AN85.
35. Same-session co-revision graph → variant of AN86.
36. Peers' initiations → variant of AN83.
37. After-close items alone → variant of AN90.
38. Hour of publication → variant of AN18 and AN64.
39. Friday against crowded days as two ideas → merged into AN17.
40. Holiday-eve items → merged into AN17.
41. January annual reviews → variant of AN17.
42. Top-pick lists → not parsed; open question.
43. Split-related target errors → data hygiene (G6), not an idea.
44. Rating changes with short interest → cross-source 5.
45. Analysts against insiders → cross-source 7.
46. Rating changes with 13F ownership → cross-source 8.
47. Rating changes with options activity → no options data.
48. Rating changes backed by estimate changes → no estimates.
49. Timing of revisions around results → cross-source 2.
50. Late target cuts after a fall → variant of AN2.
51. Large moves with no analyst response → the second leg of AN79.
52. Ratio of the target change to the price change → merged into AN33.
53. Upgrade on a stock with positive target breadth → interaction left to the model; components are AN1 and AN35.
54. Lock-up expiry → cross-source 11.
55. The lowest-target broker raising to the pack → the mirror leg of AN43.
56. Target raised only up to the price against beyond it → merged into AN33.
57. Language-model reading of analyst commentary → not available this round; open question.
58. A stock's own history of analyst drift as an alpha → conditioner ANC13.
59. Centrality in the broker lead-lag network → merged into AN63.
60. Target dispersion with short constraints → cross-source 5.
61. Consensus upside as a time-series signal for the market or sectors → not market-neutral, neutralised.
62. Upgrade and downgrade on one stock within days → conditioner ANC4.
63. Count of `analyst color` articles as an alpha → conditioner ANC9.
64. Initiations never followed up → variant of AN72.
65. Action by the only covering broker → variant of AN23.

