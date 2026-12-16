# Alpha ideas: cross-source combinations (XS)

*Ideation only, written before any data was seen. No returns were analysed and no data file was opened. Designed as if at the end of 2023. Every thesis needs at least two data sources and says why the pair tells more than either alone. Single-source alphas are cited by their catalogue ID (e.g. NW1, EA1, SH13) and are not redefined; their constructions are in `docs/alpha_research/ideas/<catalogue>.md`.*

## Counts of surviving theses

154 theses survive the second pass (first pass: 192; 13 merged, 25 removed; see the second-pass record at the end). 16 conditioners are listed separately and not counted.

| Type | days | weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| drift | 2 | 23 | 33 | 14 | 72 |
| event | 5 | 20 | 9 | 7 | 41 |
| reversal | 8 | 10 | 3 | 0 | 21 |
| risk/quality | 0 | 1 | 5 | 11 | 17 |
| relative value | 2 | 1 | 0 | 0 | 3 |
| **Total** | 17 | 55 | 50 | 32 | 154 |

Priority A: 24. B: 74. C: 56. By section: A 16, B 33, C 29, D 23, E 15, F 38.

## How to read this file

- **Sections.** A: informed against uninformed moves (reversal and continuation gated by information, without a language model). B: drift after real information, mostly earnings crossed with other sources. C: agreement and disagreement between informed groups. D: information travelling along company links. E: forced flows against information. F: capital, distress, macro and text crossed with statements and alternative data.
- **Gate convention.** A gated thesis is delivered as the gated series. The implementer also computes the *complement* (the same signal where the gate is off) and the *base* (no gate), because every prediction here is about gated against complement, per unit of signal. Variants are kept few on purpose: interactions are easy to overfit.
- **Timing rule.** A combined signal is usable on the latest `known` of its inputs. Each block states the slowest input.
- **Double counting.** Each block says which source carries the information and which only times or classifies it.

## Shared definitions

**X0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use daily bars through *t*−1 and any record whose `known` session is ≤ *t*. A quantity that contains the return of session *k* is first usable in row *k*+1. `[ON-t]` marks a thesis that uses the open of session *t* (the overnight return `r_on[t]`, known by 15:30). `[1530]` marks one that needs a 15:30 price; only SPY, TLT, HYG, GLD, USO and XLE have confirmed 15:30 prices, so every other same-day ETF close is lagged one session.

**X1. Returns.** As in the news and earnings catalogues (N5, S3):
- `ar[k]` = `ret[k]` minus the equal-weighted mean `ret[k]` of universe members in the same `sic2` (at least 8 names; else all members). `ar_on`, `ar_id` likewise.
- `σ63[k]` = std of `ar` over *k*−63 … *k*−1. `z[k]` = `ar[k]`/`σ63[k]`, clipped to ±6. `g[k]` = `ar_on[k]`/`σon[k]`, clipped to ±6.
- `CAR(a, b)` = Σ `ar` over *a* … *b*; `ZC(a, b)` = `CAR(a, b)` / (`σ63[a]`·√(number of sessions)).
- `av[k]` = `dv[k]` / median `dv` over *k*−63 … *k*−1. `dv63`, `mcap` as on the price card. Half **L** = universe ranks 1-1,000; half **S** = ranks 1,001-2,000. Drop `ret_suspect` days.
- `rk(x)` = cross-sectional rank among members that day in [−0.5, 0.5]; `zs(x)` = cross-sectional z-score winsorised at ±3; `resid(y | x…)` = cross-sectional OLS residual that day.

**X2. Source flags for a return day.** For security *i* and session *k*, the **R-window** is New York time (16:00 of session *k*−1, 16:00 of session *k*], which matches `ret[k]`. R-window flags are usable from row *k*+1. Each uses the event's own timestamp, not `known`, to align with the return (a 15:45 item belongs to day *k*'s return and is read only in row *k*+1, so nothing leaks).
- **News** (Benzinga `published`; flags of NW N4): `nHARD` (a non-list article in a hard corporate channel), `nNEWS` (any non-list article), `nSOFT` = `nNEWS` and not `nHARD` and not analyst-only, `nLIST` (list articles only), `nNONE` (no article).
- **Filings** (`filings.parquet` `accepted`, CIK mapped through `security_ciks`; amendments excluded):
  - `f8H`: an 8-K with any item in {1.01, 1.02, 1.03, 2.01, 2.03, 2.04, 2.05, 2.06, 3.01, 3.02, 3.03, 4.01, 4.02, 5.01, 5.02};
  - `f8S`: an 8-K whose items all lie in {5.03, 5.07, 7.01, 8.01, 9.01};
  - `fER`: an 8-K with item 2.02;
  - `fPER`: 10-K, 10-Q, their amendments, NT 10-K, NT 10-Q;
  - `fCAP`: 424B2/B3/B4/B5/B7, S-1, S-3, S-3ASR, S-4, SC TO-T, SC TO-I, SC 14D9, 425, PREM14A, DEFM14A, DFAN14A, PREC14A, DEFC14A, SC 13E3, and SC 13D or 13D/A naming the company as subject (`stakes_filings.accepted`).
- **Earnings:** `eREL[k]` = *k* is the first reaction session `a` of a release (earnings catalogue S1; for names without a Benzinga row, the 8-K 2.02 `known`). `eREL2[k]` = *k* ∈ {`a`, `a`+1}.
- **Analysts** (`ny` of the parsed item, deduplicated on security × broker × session): `aRC` (an upgrade or downgrade), `aPT` (any other item), `aANY`.
- **Insiders:** `iF4` = a Form 4 with an open-market P or S line by a person (insider catalogue I4) `accepted` in the window.
- **Alternative:** `xALT[k]` = a material FDA approval (`material`), an original PMA decision, a Class I recall report or a DoD award of at least 1% of `mcap` (to 2021) whose event date is the calendar day of *k* or of *k*−1. These sources carry no time of day, so two sessions are flagged.
- **Unions.** `INFO_H[k]` = `nHARD` ∨ `f8H` ∨ `fER` ∨ `eREL2` ∨ `fCAP` ∨ `aRC` ∨ `xALT`. `INFO_S[k]` = not `INFO_H` and (`nNEWS` ∨ `nLIST` ∨ `f8S` ∨ `fPER` ∨ `aPT` ∨ `iF4`). `QUIET[k]` = neither. `NSRC[k]` = how many of the six hard families fired (news, 8-K, earnings, capital or deal filing, rating change, alternative): 0-6.
- **Same-day flags (K-window).** For row *t*: the same flags over (16:00 of *t*−1, 15:30 of *t*), written with a `K` prefix (`K_INFO_H[t]`, `K_QUIET[t]`). `K_OVN` restricts to items before 09:30 of *t*. These are known when the score is computed.
- **Coverage.** All flags exist for every member, 2012-2023. In half S an article is absent in 20-36% of member-*months*, so `nNONE` discriminates little there; the filing, earnings and insider flags are equally dense in both halves and carry the mask. Analyst flags are thin in half S (10-15% of member-months with a rating change).

**X3. Expected move of an information set: a materiality score without a language model.** Take about 40 atomic flag types *j*: each 8-K item, each news channel group of NW N3, `eREL`, upgrade, downgrade, other analyst item, insider purchase, insider sale, each periodic form, each `fCAP` form group, each `xALT` type.
- `m_j(t)` = (mean of |`z[k]`| over member-sessions *k* carrying flag *j*) − (the same mean over `QUIET` sessions), both on an expanding window from 2010-01 to *t*−21, shrunk by `n_j`/(`n_j` + 200) and floored at 0. Refit monthly.
- `MAT[k]` = min(Σ_j `m_j`·flag_j[*k*], 3): the abnormal move, in own-σ units, that this kind of day has usually brought. `MAT` = 0 on `QUIET` days.
- `XPL[k]` = sign(`z[k]`)·min(|`z[k]`|, `MAT[k]`) (the explained part). `UNX[k]` = `z[k]` − `XPL[k]` (the unexplained part).
- The weights use only past returns of *other* days and are the same for all stocks, so they add no stock-level look-ahead.

**X4. Pending events known at *t*.** `pEA` = *t* in the pre-release window `W(5)` (earnings catalogue S6); `pDEAL` = an open target or acquirer spell (FLC1, FLC2); `pLOCK` = within ±10 sessions of a lock-up expiry (FLC8); `pIDX` = FLC11's S&P window; `pDIV` = a declared dividend going ex within 5 sessions; `pFOMC` = a scheduled FOMC statement today or next session. `PEND` = any.

**X5. Earnings.** `a`, `SZ`, `RZ`, `SRW`, `SUE`, `EAR1`, `EAR2`, `X`, `W(k)`, `REG` as in the earnings catalogue (S1-S7). `SURP` = mean of the available {`SZ`, `RZ`}; `SRW` where there is no consensus. Consensus values may have been edited after the release (S8): results for 2013-2014 are read apart, and any thesis that can use the SEC side (`SUE`, 8-K timing) says so.

**X6. Short selling.** As in the short-selling catalogue: `a` = abnormal off-exchange short ratio; `asto` = abnormal short turnover; `PSI` (SH2), all 2012-2023; `sir`, `dsi`, `u` (short-interest level, change, surprise), `dtc`: 2018-2023 only; fails statistics and the constraint index `CI` (SH77). `SHT` = `rk(sir)` from 2018, `rk(PSI)` before. `M_w(x)` = mean of *x* over the *w* sessions to *t*−1 (the off-exchange short file of session *d* is known before the open of *d*+1).

**X7. Insiders.** Owner-day events `EV_BUY`, `EV_SELL` and the seasonal baseline `SEAS` as in the insider catalogue (I3-I5, I13). `IB_w[t]` = distinct persons with an `EV_BUY`, `K` in (*t*−*w*, *t*]; `IS_w` likewise for `EV_SELL`; `IABS_w` = max(`IS_w` − `SEAS(IS_w)`, 0). `INET_w` = `IB_w` − `IABS_w`.

**X8. Holdings.** As in the holdings catalogue (S1-S11): filer groups `ACT`, `GIANT`, `HF`, `MF`, `TRANSIENT`, `PATIENT`; `IO[G]`, net buying `NB[G]`, skill `sk`, holder pressure `HP_i[G, g, w]`, cost-basis gain `CGO` (OW38); clocks `SNAP` and `ROLL`. `PASS` = `IO[GIANT]` (OWC1). `IOr` = residual institutional ownership (OW42). 13F inputs are usable about 47 days after the quarter end; N-PORT inputs about 56 days after each fund's fiscal quarter end and only from 2020.

**X9. Analysts.** Deduplicated items. `RC` ∈ {+1, −1} for up- and downgrades. `dT` = ln(`pt_new` / the same broker's previous `pt_new` on the stock within 400 days, split-adjusted), clipped to ±0.7 (the headline `pt_old` is not used: it exists in 2012 only). `NCOV` = distinct broker keys with an item in the trailing 252 sessions; `COVr` = `resid(ln(1 + NCOV) | ln mcap, ln dv63)`. `ANET_w` = Σ over items in (*t*−*w*, *t*] of (`RC` or 0) + 0.5·`pt_dir`, divided by √(1 + `NCOV`). The table must be rebuilt through 2023.

**X10. Graphs.** `SIC`, `NEWS` (`news_bz`), `OWN` (`own13f`), `TNIC` (`tnic3`), `TXT` (monthly 10-K similarity, `rx_sim` `bus`), `CUST` (supplier → customers: `sc`), `SUPP` (`cs`), `COMP` (`comp` `sym`), `PART`, `FUND` (fundamental neighbours), `CORR` (price-learned). `PM(x; G)[t]` = weighted mean of *x* over *i*'s peers in graph *G* as usable at *t*, weights normalised per source, at least 2 peers with data. Text-built graphs cover about 91% of half L and 42% of half S until the filing text is extended; every block on them says so.

**X11. Macro.** Daily factor returns from ETF closes to *t*−1: `DUR` (TLT), `CRD` (HYG − IEF), `OIL` (USO), `USD` (UUP), `GLD`; FRED closes (`DGS2`, `DGS10`, `DFII10`, `BAA10Y`, VIX) known the session after; releases from first vintages through `asof`. `β_i^F` = slope of `ar_i` on factor *F* over 252 sessions.

**X12. Painting.** `HOLD(x, s, H)`: *x* in rows *s* … *s*+*H*−1. `DECAY(x, s, H)`: *x*·(1 − (*t*−*s*)/*H*). `BOX(x, H)`: sum of event values over the last *H* rows. Names with no live event score 0. Event scores are standardised across names with a live event that day; fewer than 30 live names → 0 for all.

**X13. What limits each combination.**

| Input | Usable years | Stocks | Delay to `known` |
|---|---|---|---|
| Daily bars, Benzinga news, 8-K index, Form 4, daily short volume | 2012-2023 | all members | 0-1 session |
| Analyst items | 2012-2023 after rebuild | 59-74% of L, 30-47% of S per month | 0-1 session |
| Earnings consensus | 2013-2023 (2012 partial) | 94-98% L, 82-94% S | 0-1 session |
| Fails to deliver | 2012-2023 | all | 2-6 weeks |
| 13F holdings and graphs | 2012-2023 | all | about 47 days after quarter end |
| Short interest | 2018-2023 | all | 10-14 days |
| N-PORT | 2020-2023 | all | about 56 days |
| ATS weekly | 2022-2023 | all | 3-5 weeks |
| Filing text and text graphs | 2012-2023 | 91% L, 42% S | filing acceptance |
| Segments | 2012-2023 | old top-1,000 companies | filing acceptance |
| Wikipedia views | 2012-2023, break 2015-05 | old top-1,000 names | 1-2 days |
| DoD and USAspending | 2012-2021 | 140-850 firms | 1 session / 5-90 days |
| Massive news | 2021-04 to 2023 | 98% L, 85% S | about 1 hour |
| TNIC | year *y* from July *y*+1 | 79-86% | 6-18 months |

---

## A. Informed against uninformed moves

*The old library's best family (1.8-2.4) reverted one-day moves that news, filings or events did not explain, with a language model judging materiality. This section rebuilds the judgement from the union of structured sources.*

#### XS1 · `rev_quiet_union` — revert the move only when no source saw anything
- **Thesis:** A move on a day with no article, filing, release, analyst item or insider filing is mostly liquidity demand and reverts; a move on an information day does not. Each source alone misses most events: Benzinga misses filings in the smaller half, the filing index misses analyst and press news. The union is the mask.
- **Origin:** adapted from Tetlock (2010) and Chan (2003) (from memory); the union mask is new.
- **Type · horizon:** reversal · days
- **Inputs:** `z` (bars to *t*−1); the X2 flags of sessions *t*−*j* (each from its own timestamp, all known by row *t*); `K_INFO_H[t]`. Slowest input: none slower than one session. Coverage: all members, 2012-2023.
- **Construction:** score[*t*] = −Σ_{j=1..L} 0.5^((j−1)/h)·`z[t−j]`·`QUIET[t−j]`, set to 0 if `K_INFO_H[t]` (hard information arrived since the last close: the reversion trade would be run over).
- **Variants:** (a) *L* = 1; (b) *L* = 5, *h* = 2; (c) mask = `QUIET` ∨ `INFO_S`; (d) single-source masks for comparison (news only = NW1, filings only = FL29). Expect (b).
- **Predictions:** positive. Gated beats complement per unit of |`z`|; the union mask beats each single-source mask, most in half S (few articles, so only filings and Form 4s can tell the days apart) and on |`z`| > 2. Doubt it if the union is no better than the news-only mask.
- **Closest known factor / old idea:** short-term reversal; `dx_rev_material_mask` (2.41, needed LLM scores), `rx_news_rev1_nonews` (1.91). NW1 and FL29 are the one-source legs.
- **Priority:** A. The strongest old family, rebuilt without the missing scores.

#### XS2 · `rev_unexplained_move` — revert what the day's information does not usually justify
- **Thesis:** A binary mask wastes information days. A 5σ move on a day whose only event is a routine Regulation FD 8-K is mostly unexplained; a 1σ move on a restatement day is fully explained. The typical move of each event type, learned from past days, splits any move into an explained and an unexplained part.
- **Origin:** new (a non-LLM stand-in for materiality).
- **Type · horizon:** reversal · days
- **Inputs:** `z`; `MAT`, `XPL`, `UNX` (X3), fitted on data to *t*−21. All members, 2012-2023 (weights warm up on 2010-2011).
- **Construction:** score[*t*] = −Σ_{j=1..L} 0.5^((j−1)/h)·`UNX[t−j]` + λ·Σ_{j=1..L} 0.5^((j−1)/h)·`XPL[t−j]`.
- **Variants:** (a) *L* = 1, λ = 0; (b) *L* = 5, *h* = 2, λ = 0; (c) as (b) with λ = 0.5 (follow the explained part); (d) `MAT` from the largest single flag instead of the sum. Expect (b); (c) tests the continuation leg.
- **Predictions:** positive; above XS1 at equal turnover because overshoots on information days are faded too. The `XPL` leg alone should be weakly positive (drift), never negative. Doubt it if −`UNX` is no better than −`z`.
- **Closest known factor / old idea:** `dx_rev_material_mask` family; `dx_jev_mat_reversal` (0.84). The difference: materiality is an expected move by event type, not a text score.
- **Priority:** A.

#### XS3 · `multi_source_day_continuation` — follow moves that several sources date
- **Thesis:** When two or more independent source families report something on the same day (an 8-K and a rating change, a filing and a hard-news article), the event is real and broad; such moves under-react. One family alone is often a routine item.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `z`, `NSRC`, `eREL2` (X2). All members; `NSRC` ≥ 2 outside earnings should occur on roughly 1-3% of member-sessions in half L and fewer in half S.
- **Construction:** event at *k* if `NSRC[k]` ≥ 2, `eREL2[k]` = 0 and |`z[k]`| ≥ 1. Score = `DECAY(z[k]·min(NSRC[k], 4)/2, k+1, 10)`.
- **Variants:** (a) as above; (b) including earnings days; (c) `HOLD` 5; (d) `NSRC` = 1 as the comparison. Expect (a).
- **Predictions:** positive, rising in `NSRC`; near zero for `NSRC` = 1. Stronger in half S and for negative moves. Doubt it if `NSRC` ≥ 2 moves revert like quiet ones.
- **Closest known factor / old idea:** `dx_jev_news_drift` (1.30, LLM direction × materiality); NW15 (several news types in one day). Agreement across *sources* replaces the materiality read.
- **Priority:** B.

#### XS4 · `rev_pending_event_state` — reversal by what is about to happen
- **Thesis:** Liquidity providers charge more just before a scheduled release, so quiet moves in the pre-release window revert more. Inside a deal or lock-up window the price is tied to something else and the reversal is absent.
- **Origin:** adapted from So & Wang (2014) (from memory) and the old `dx_rev_pending_mask`.
- **Type · horizon:** reversal · days
- **Inputs:** `z`, `QUIET` (X2); `pEA`, `pDEAL`, `pLOCK`, `pIDX` (X4; expected dates from past releases only). All members from 2013 (the expected date needs a year of releases).
- **Construction:** base = −`z[t−1]`·`QUIET[t−1]`. Series: (i) base·`pEA[t]`; (ii) base·(1 − `PEND[t]`); (iii) base·(`pDEAL[t]` ∨ `pLOCK[t]` ∨ `pIDX[t]`).
- **Variants:** the three series; (i) with `W(10)`; (i) for regular reporters only (`REG` ≤ 4). Expect (i) strongest per unit.
- **Predictions:** (i) > (ii) > (iii) ≈ 0 per unit of signal. Doubt it if (i) ≤ (ii). Note that the old mask *removed* pending-event days; the prediction here is that the pre-earnings state raises the payoff.
- **Closest known factor / old idea:** `dx_rev_pending_mask` (1.64); PS49 uses inferred dates, here they are real.
- **Priority:** A.

#### XS5 · `selloff_seller_identity` — who sold on a day with no news
- **Thesis:** On a quiet down day the off-exchange short ratio says who was selling. Little shorting means long holders liquidating: a liquidity event that rebounds. Heavy shorting on an information day means informed sellers: follow it.
- **Origin:** adapted from Boehmer, Jones & Zhang (2008) and Diether, Lee & Werner (2009) (from memory); the news gate is new.
- **Type · horizon:** reversal · days
- **Inputs:** `a[d]`, *d* = *t*−1 (FINRA file known on *t*); `z[d]`; `QUIET[d]`, `INFO_H[d]`. All members, 2012-2023.
- **Construction:** `w` = 0.5 − `rk(a[d])` ∈ [0, 1] (high = shorts absent). Score = −`z[d]`·`QUIET[d]`·(`w` if `z[d]` < 0 else 1 − `w`) + 0.5·`z[d]`·`INFO_H[d]`·(1 − `w`)·1[`z[d]` < 0].
- **Variants:** (a) quiet leg only; (b) both legs; (c) the de-retailed flow of SH26 in place of `a`; (d) 3-session sums. Expect (a).
- **Predictions:** positive. Quiet selloffs with absent shorts rebound most; quiet rallies that shorts sold into fade. Stronger in half S. Doubt it if the seller split adds nothing within `QUIET` (then SH13 and XS1 are independent).
- **Closest known factor / old idea:** SH12, SH13 (flow and price only); `dx_svr_ex_retail` (1.40).
- **Priority:** A.

#### XS6 · `drop_not_fundamental_vote` — several sources agree the fall was not news
- **Thesis:** A multi-day fall is likelier to be a liquidity event when (1) no source dated hard information in it, (2) insiders bought or at least stopped selling, (3) short sellers did not join, (4) the stock's holders were losing elsewhere, (5) no analyst cut. Each vote is noisy; the count is not.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `ZC(t−5, t−1)`; `INFO_H` on *t*−5 … *t*−1; `IB_63`, `IABS_63` (Form 4 `known`); mean `a` over the 5 sessions; `HP_i[ACT, Own, 5]` on the `SNAP` clock (13F, up to 130 sessions old); `aRC`. Slowest input: the 13F snapshot. All members, 2012-2023.
- **Construction:** for names with `ZC(t−5, t−1)` ≤ −1: `V` = 1[no `INFO_H`] + 1[`IB_63` ≥ 1 or `IABS_63` = 0] + 1[mean `a` < 0] + 1[`rk(HP)` < −0.25] + 1[no downgrade]. Score = −`ZC`·(`V` − 2)/3; others 0.
- **Variants:** (a) as above; (b) the mirror for rises (`ZC` ≥ 1: no information, no insider buying, shorts absent, holders gaining elsewhere); (c) window 10; (d) vote 1 only (reduces to XS1). Expect (a).
- **Predictions:** rebound rising in `V`; falls with `V` ≤ 1 continue. Stronger in half S and in stress. Doubt it if the payoff is flat in `V` beyond vote 1.
- **Closest known factor / old idea:** IN91 (drop with insider state), OW54 (pressure-explained reversal), NW7 (large move without news). This is their conjunction.
- **Priority:** B.

#### XS7 · `flow_move_vs_info_move` — the part of a move that holders' losses explain
- **Thesis:** When a stock's holders lose on their other positions they sell it; that part of its move is forced and reverts, unless the stock had news of its own in the window.
- **Origin:** adapted from Coval & Stafford (2007) and Antón & Polk (2014) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `HP_i[ACT, Own, w]`, *w* ∈ {5, 21} (13F, `SNAP`); own `CAR`; `INFO_H` over the window; pooled slope `b` of own *w*-session `ar` on `HP`, estimated on the trailing 252 sessions ending *t*−*w*−1. All members, 2012-2023.
- **Construction:** `F` = `b`·`HP`; `own` = share of |`ar`| in the window on `INFO_H` days. Score = −`F`·(1 − `own`) + 0.5·(`CAR` on `INFO_H` days).
- **Variants:** (a) flow leg only; (b) both; (c) `HF` holders weighted by OWC13; (d) confirmation: once the next 13F is known, keep the rebound leg only where the pressured holders did cut the stock. Expect (a) at *w* = 21.
- **Predictions:** flow leg positive and larger where `own` is low. Doubt it if masking by own news does not improve OW54.
- **Closest known factor / old idea:** `rx_own_press_peer21_orth` (1.70), OW54, LC31. The news and filing mask is what is added.
- **Priority:** A.

#### XS8 · `gap_today_info_split` — this morning's gap, with and without overnight information [ON-t]
- **Thesis:** By 15:30 we know the overnight gap and everything published before it. A gap with no article, filing, release or analyst item behind it is an order-imbalance gap and fades; a gap on hard information continues.
- **Origin:** adapted from Tetlock (2010) and Berkman et al. (2012) (from memory).
- **Type · horizon:** reversal · days
- **Inputs:** `g[t]` (open of *t*); `K_OVN` flags (items stamped between 16:00 of *t*−1 and 09:30 of *t*; 59% of 8-Ks and 61% of analyst items fall there). All members, 2012-2023.
- **Construction:** score = −`g[t]`·1[no `K_OVN` flag of any kind] + λ·`g[t]`·1[`K_OVN` hard flag, not earnings].
- **Variants:** (a) λ = 0; (b) λ = 0.5; (c) earnings gaps included in the second leg; (d) |`g`| ≥ 1.5 only. Expect (a) in half S and (b) in half L.
- **Predictions:** quiet gaps fade over the next 1-3 sessions; information gaps continue. Much of the fade happens by 15:30, so the effect is smaller than open-based studies report. Doubt it if the union mask is no better than NW5's news-only mask.
- **Closest known factor / old idea:** NW4, NW5, PS43. Filings and analyst items are what the news table misses overnight.
- **Priority:** B.

#### XS9 · `wiki_attention_without_information` — readers arrive and nothing happened
- **Thesis:** A burst of page views with no dated information is retail attention. Attention-driven buying lifts the price and the lift fades; with hard information the attention is justified and carries no penalty.
- **Origin:** adapted from Da, Engelberg & Gao (2011) and Barber & Odean (2008) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** abnormal views `ATTZ_3` (alternative catalogue D12; `known_lag2`, so day *d* is usable at *d*+2); `INFO_H`, `QUIET`; `CAR`. **Old top-1,000 names only**; 2012-2023 with a restart at the 2015-05 break.
- **Construction:** `A` = max(`ATTZ_3`, 0)·1[no `INFO_H` in the 5 sessions to *t*−1]. Score = −`A` − 0.5·`A`·`ZC(t−5, t−1)`.
- **Variants:** (a) unsigned term only; (b) both; (c) `views_desktop` only; (d) with `INFO_H` present (comparison). Expect (b).
- **Predictions:** negative returns after attention without information, none with it. Stronger for low-priced, retail-heavy names. Doubt it if (d) is as negative as (a).
- **Closest known factor / old idea:** `dx_attention_no_materiality` (1.22, LLM), `dx_wiki_abn_attention` (−1.03 as a long signal, which agrees with the sign here); AL104.
- **Priority:** B. Limited to the old universe.

#### XS10 · `soft_attention_without_hard_event` — a wave of soft coverage that no filing backs
- **Thesis:** The all-universe version of XS9. A jump in soft articles (trading ideas, movers lists, explainers) with no 8-K, release or deal filing is coverage chasing price; off-exchange volume and small trade size confirm retail interest.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** abnormal attention `AN_5` (NW N8) from non-`CORP` articles; `f8H`, `fER`, `fCAP`, `eREL2` over the 5 sessions; off-exchange share surprise (SH31) and trade size `tsz` to *t*−1. All members, 2012-2023.
- **Construction:** `S` = max(`AN_5`, 0)·1[no hard filing or release in the window]. Score = −`S`·(1 + `rk`(off-exchange surprise) − `rk(tsz)`) − 0.5·`S`·`ZC(t−5, t−1)`.
- **Variants:** (a) without the retail terms; (b) as above; (c) window 10. Expect (b).
- **Predictions:** negative; stronger in half S and from 2020 (more retail trading). Doubt it if the filing check adds nothing to NW26.
- **Closest known factor / old idea:** NW26, NW34, PS25.
- **Priority:** B.

#### XS11 · `filing_without_news_and_news_without_filing` — attention and materiality checked against each other
- **Thesis:** (i) A hard 8-K that no article covered is unattended: its reaction is incomplete and drifts. (ii) A hard-channel article with a large move that is not followed by any 8-K within the four-business-day deadline was, by the firm's own judgement, not material: the move fades.
- **Origin:** new; (i) follows DellaVigna & Pollet (2009) in spirit.
- **Type · horizon:** event · weeks
- **Inputs:** `events.parquet` non-earnings 8-Ks with an item in the `f8H` set (`known` = `t0`); Benzinga non-list articles in the R-windows of `t0`−1 … `t0`+1; `z0` (FL convention, usable `t0`+1); for (ii) `nHARD[k]`, `z[k]`, and any 8-K accepted by the fourth business day after *k*. All members; (ii) mostly half L.
- **Construction:** (i) `U` = 1 if no article; score = `DECAY(z0·U, t0+2, 15)`. (ii) for `nHARD[k]`, |`z[k]`| ≥ 1.5, not `eREL2`, and no 8-K by *k*+4: score = `HOLD(−z[k], k+5, 10)`.
- **Variants:** (i) and (ii) apart; (i) with `U` = no article *and* no analyst item; (ii) placed at *k*+1 as a robustness check (not yet knowable that no 8-K follows: comparison only, never traded). Expect (i).
- **Predictions:** (i) drift larger than for covered filings with the same `z0`, most in half S. (ii) reversal. Doubt (ii) if the move has fully reverted before *k*+5.
- **Closest known factor / old idea:** FL22 (low-attention filing time), NW8 (soft-news reversal), NW92. The other source is the check each lacks.
- **Priority:** A for (i), B for (ii).

#### XS12 · `pair_gap_info_split` — fade a divergence only if nobody had news
- **Thesis:** A gap between a stock and its close peers closes when it opened on no information. If the stock had its own news the gap is permanent; if the *peers* had news and the stock did not move, the stock follows.
- **Origin:** Engelberg, Gao & Jagannathan (2009) (from memory); the three-way split is new.
- **Type · horizon:** relative value · days
- **Inputs:** `ar`; peers from `CORR` (10 names, PA24) or from two-ticker news pairs (NW N9 `G2`); X2 flags of the stock and of each peer. All members; `G2` covers 62-94% by year.
- **Construction:** daily difference `d[k]` = `ar_i[k]` − `PM(ar[k]; G)`. `p[k]` = weight share of peers with `INFO_H[k]`. Over *k* = *t*−5 … *t*−1: `Dq` = Σ `d`·1[`QUIET_i`, `p` < 0.2]; `Dp` = Σ `d`·1[not `INFO_H_i`, `p` ≥ 0.3]; `Do` = Σ `d`·1[`INFO_H_i`]. Score = −`Dq` − `Dp` + κ·`Do`.
- **Variants:** κ ∈ {0, 0.5}; window 10; `TXT` peers. Expect κ = 0.
- **Predictions:** −`Dq` and −`Dp` positive; `Do` not negative. Doubt it if fading `Do` also pays (then the mask is useless).
- **Closest known factor / old idea:** `rx_news_rev1_nonews` (1.91), PA32, LC1. Filings and earnings dates widen the mask beyond news.
- **Priority:** A.

#### XS13 · `jump_info_classified` — which past jumps continue
- **Thesis:** Jumps dated by hard information reflect a change in value and drift; jumps with nothing behind them are attention or flow and partly revert.
- **Origin:** adapted from Jiang & Zhu (2017) and Savor (2012) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `z`; `INFO_H`, `QUIET` (X2). All members, 2012-2023.
- **Construction:** over *k* = *t*−126 … *t*−6 with |`z[k]`| ≥ 3: `Ji` = Σ `z[k]`·`INFO_H[k]`; `Jq` = Σ `z[k]`·(1 − `INFO_H[k]`). Score = `zs(Ji)` − 0.5·`zs(Jq)`.
- **Variants:** (a) `Ji` only; (b) as above; (c) earnings jumps removed from `Ji`; (d) window 63. Expect (b).
- **Predictions:** `Ji` positive; `Jq` zero or negative. Doubt it if both continue equally (then PM10 is enough).
- **Closest known factor / old idea:** PM10, PM11; `dx_jev_mat_reversal`.
- **Priority:** B.

#### XS14 · `mom_info_vs_quiet_days` — momentum earned on information days
- **Thesis:** The part of a twelve-month return that arrived on days with dated information is under-reaction and continues. The part that arrived on quiet days is flow and reverses later.
- **Origin:** Chan (2003); Gutierrez & Kelley (2008) (from memory); built on a multi-source calendar.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `ar`; `INFO_H` on each day and the day after. All members, 2013-2023 (a year of flags).
- **Construction:** `Mi` = Σ `ar[k]` over *k* in *t*−252 … *t*−22 with `INFO_H[k]` or `INFO_H[k−1]`; `Mq` = the rest. Score = `zs(Mi)` − 0.3·`zs(Mq)`.
- **Variants:** (a) `Mi`; (b) `Mq`; (c) as above; (d) `Mi` from earnings days only against other information days. Expect (c).
- **Predictions:** `Mi` positive with a longer life than raw momentum; `Mq` flat to negative beyond three months. Stronger in half S. Doubt it if `Mq` predicts as well as `Mi`.
- **Closest known factor / old idea:** momentum; PM12 (pseudo-earnings momentum from price alone), NW18, NW19.
- **Priority:** B.

#### XS15 · `vol_spike_confirmed_or_not` — a volatility spike that analysts and news did or did not confirm
- **Thesis:** A rise in idiosyncratic volatility with matching information (hard events, a rise in target dispersion) is uncertainty about value, which resolves upward on average once priced. A rise with nothing behind it is speculative trading and precedes low returns.
- **Origin:** new; rests on Ang et al. (2006) and Diether, Malloy & Scherbina (2002) (from memory).
- **Type · horizon:** risk/quality · 1-3 months
- **Inputs:** `VS` = ln(σ10/σ126) of `ar` (to *t*−1); share `q` of the last 10 sessions' squared `z` on `INFO_H` days; change in target dispersion (ANC3) over 21 sessions. Dispersion needs at least 3 brokers with targets: mostly half L, thin in 2014-2017.
- **Construction:** for `VS` in the top quintile: score = `VS`·(`q` − 0.5) + 0.5·`VS`·1[dispersion rose]; others 0.
- **Variants:** (a) news term only; (b) both; (c) the 5-session insider vote added: + `VS`·1[`IB_21` ≥ 1]. Expect (a).
- **Predictions:** unconfirmed spikes negative, confirmed spikes neutral to positive. Doubt it if both are equally negative.
- **Closest known factor / old idea:** idiosyncratic volatility; PR3, PR4.
- **Priority:** C. The sign of the confirmed leg is uncertain.

#### XS16 · `explained_by_linked_info` — the stock moved because a linked firm had news
- **Thesis:** A stock with no news of its own may move because a customer, rival or text peer reported something. That move is information and should not be faded; if it was too small, the stock catches up. A quiet move with no informed neighbour reverts.
- **Origin:** new; combines the two strongest old families (link lead-lag and masked reversal).
- **Type · horizon:** reversal · days
- **Inputs:** `z`; `INFO_H` of each peer; graphs `CUST`, `SUPP`, `COMP`, `TXT` (X10). Text-built graphs: 91% of L, 42% of S.
- **Construction:** `PI[k]` = `PM(z·INFO_H; G)[k]` (peers' moves on their own information days; 0 where none), `b` = pooled trailing-252-session slope of `z_i` on `PI`. For `QUIET_i[k]`, *k* = *t*−1: if |`PI`| ≥ 0.5, score = `b`·`PI` − `z_i` (catch-up gap); else score = −`z_i`.
- **Variants:** (a) as above; (b) union of the four graphs; (c) `CUST` only; (d) peers' moves on any day (the price-only benchmark). Expect (b).
- **Predictions:** positive in both regimes, and above XS1 because justified sympathy moves are no longer faded. Doubt it if (d) does as well: then the event calendar adds nothing to price lead-lag.
- **Closest known factor / old idea:** `rx_comp_spread_1d` (1.97), `rx_supply_cust_sprev1` (1.42), LE36. The peer's event is dated by filings and news, not by the size of its move.
- **Priority:** A.

---

## B. Drift after real information

*Earnings, analyst and filing events crossed with a second source that says who noticed, who responded and whether the number is believable. In every earnings block the release carries the information; the second source only conditions it. Blocks that use the consensus cover 2013-2023 and are read apart for 2013-2014; `SUE` (SEC side) is the fallback and is named where used.*

#### XS17 · `ea_drift_analyst_silence` — nobody told investors what to think
- **Thesis:** After a release, analysts' notes do the interpreting. When the usual brokers stay silent the surprise is absorbed slowly; when they respond against the surprise, they have read something in the call that the number hides.
- **Origin:** new; rests on Zhang (2008) on analyst responsiveness and drift (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP` (known at `a`); analyst items with `ny` in the R-windows of `a` … `a`+2 (usable at `a`+3); each broker's response habit from the previous 8 releases. Names with `NCOV` ≥ 3: most of half L, about a third of half S; 2013-2023.
- **Construction:** `EXPR` = brokers that published within 3 sessions of at least half of the last 8 releases; `RESP` = how many of them did so now; `SIL` = 1 − `RESP`/max(`EXPR`, 1). `ADIR` = mean of (`RC` or 0) + 0.5·`pt_dir` over responders. Score = `DECAY(SURP·(0.5 + SIL), a+3, 40)`; where sign(`ADIR`) ≠ sign(`SURP`) and `RESP` ≥ 2, replace by `DECAY(ADIR, a+3, 40)`.
- **Variants:** (a) silence term only; (b) with the contradiction rule; (c) `SUE` in place of `SURP`. Expect (b).
- **Predictions:** drift rises with `SIL` at fixed coverage; contradicted surprises follow the analysts. Doubt it if `SIL` only proxies low coverage (test within `NCOV` terciles).
- **Closest known factor / old idea:** post-earnings drift; EA1, EA31, AN79. The response is measured, not inferred from price.
- **Priority:** A.

#### XS18 · `ea_drift_news_silence` — a release nobody wrote about
- **Thesis:** In the smaller half many releases get no article and have no consensus. The 8-K still dates them and XBRL still gives the surprise. These silent releases should drift most.
- **Origin:** adapted from Peress (2008) on media coverage and drift (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** 8-K 2.02 `known` (SEC side, both halves); `SUE`, `revenue_sue` (release-dated); Benzinga non-list articles in the R-windows of `a` and `a`+1 (usable `a`+2); consensus present or not (EAC8). All members, 2012-2023.
- **Construction:** `SIL` = 1 if no article; `NOC` = 1 if no consensus. `S` = mean of the available `zs(SUE)`, `zs(revenue_sue)`. Score = `DECAY(S·(1 + SIL + 0.5·NOC), a+2, 40)`.
- **Variants:** (a) as above; (b) article count scaled by NW N8 in place of the 0/1; (c) half S only. Expect (c) strongest.
- **Predictions:** positive, larger for silent releases; lives in half S. Doubt it if silent releases show no drift (then they are simply illiquid and ignored for good).
- **Closest known factor / old idea:** EA60 (silent filer SUE), EA78, NW68; `ea_return` (0.70).
- **Priority:** A.

#### XS19 · `ea_drift_short_response` — what short sellers did with the release
- **Thesis:** Short sellers are good at reading public news. Their off-exchange flow in the three sessions from the release sorts surprises into those that will drift and those that will fade.
- **Origin:** Engelberg, Reed & Ringgenberg (2012) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `SURP`; `AS` = mean of `a` over sessions `a` … `a`+2 (the last is known at `a`+3). All members, 2013-2023 (2012 with `SUE`).
- **Construction:** `conf` = −sign(`SURP`)·`rk(AS)` (positive when shorts act with the surprise). Score = `DECAY(SURP·(1 + 2·conf), a+3, 30)`.
- **Variants:** (a) as above; (b) the de-retailed flow of SH26; (c) pre-release flow over `a`−5 … `a`−1 (comparison: old `dx_short_pre_ea`, 0.19). Expect (a).
- **Predictions:** drift concentrated where `conf` > 0; a beat that shorts sell heavily fades. Doubt it if (c) does as well as (a): then the flow is anticipation, not reading.
- **Closest known factor / old idea:** post-earnings drift; `dx_short_pre_ea`; SH17.
- **Priority:** A.

#### XS20 · `ea_beat_crowded_short` — good news in a heavily shorted stock overshoots [2018-2023]
- **Thesis:** A positive surprise forces levered short sellers to cover; the buying pushes the price past fair value and the excess is given back.
- **Origin:** Hong, Kubik & Fishman (2012) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `SURP`, `EAR2` (usable `a`+2); `sir`, `dtc` from the latest report `known` before `a`. Short interest: 2018-2023; `PSI` variant 2012-2023.
- **Construction:** for `SURP` in its top tercile of the trailing year and `rk(sir)` ≥ 0.3: score = `HOLD(−EAR2/σ63·(0.5 + rk(dtc)), a+3, 20)`; others 0.
- **Variants:** (a) as above; (b) `PSI` in place of `sir`; (c) only where `CI` is high; (d) negative surprises in lightly shorted names as a placebo. Expect (a).
- **Predictions:** the reaction per unit of surprise is larger for crowded shorts, and reverses over the next month. Doubt it if high-`sir` beats drift like the rest.
- **Closest known factor / old idea:** EA38; SH74 (squeeze aftermath).
- **Priority:** B. Six years of data.

#### XS21 · `ea_insider_contra_response` — insiders trade against the reaction when the window opens
- **Thesis:** The trading window opens about two sessions after the release. A purchase after a miss, or unusual selling after a beat, is an insider's view that the market read the quarter wrongly.
- **Origin:** Kolasinski & Li (2010) (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `SURP`, `EAR2`; `EV_BUY`, `EV_SELL` with `K` in (`a`+1, `a`+15] (Form 4 `known`). All members; about 6,700 purchase filings a year in all, so the contra-buy set is a few hundred a year.
- **Construction:** `R` = sign(`EAR2`) if |`EAR2`|/`σ63` ≥ 1, else sign(`SURP`). At each event `K`: buy with `R` < 0 → +`LB(dpV)`·(1 + |`EAR2`|/`σ63`/3); abnormal sale (owner-day counted in `IABS_15`) with `R` > 0 → −`LB(dsV)`/2. Score = `DEC`(value, 40) (insider catalogue I7).
- **Variants:** (a) buys only; (b) both; (c) trades in the first two sessions of the window only; (d) confirming trades as the comparison. Expect (a).
- **Predictions:** contra trades predict the reversal of the earnings move; confirming trades add little. Doubt it if contra buys after misses keep falling.
- **Closest known factor / old idea:** IN10, IN35; `dx_insider_silence_thru_ea` (0.82). The true release date replaces the inferred window I11.
- **Priority:** A.

#### XS22 · `ea_drift_holder_horizon` — who holds the stock decides how fast news is priced
- **Thesis:** Short-horizon institutions trade on the release at once and can overshoot; passive and retail holders do not trade, so the price drifts.
- **Origin:** Ke & Ramalingegowda (2005); Bartov, Radhakrishnan & Krinsky (2000) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP`, `EAR2`; `TR` = `IO[TRANSIENT]`/`IO[ACT]` (OWC2), `TotIO`, `PASS` from the `SNAP` known before `a` (13F: 47-180 days old). All members, 2013-2023.
- **Construction:** `slow` = `rk`(1 − `TotIO`) + `rk(PASS)` − `rk(TR)`. Score = `DECAY(SURP·(1 + slow), a+1, 40)` − `HOLD`(0.3·`EAR2`/`σ63`·max(`rk(TR)`, 0)·1[|`EAR2`|/`σ63` ≥ 2], `a`+2, 5).
- **Variants:** (a) drift leg; (b) both legs; (c) the same weighting on non-earnings news drift (NW2, NW3 with `slow`). Expect (a).
- **Predictions:** drift rises with `slow`; extreme reactions bounce where transient holders dominate. Doubt it if the sort is only size.
- **Closest known factor / old idea:** EA1, EA38, OW39.
- **Priority:** B.

#### XS23 · `ea_surprise_x_cgo` — holders' paper gains slow the response to matching news
- **Thesis:** Holders with gains sell into good news and holders with losses refuse to sell on bad news. Drift is largest when the sign of the news matches the sign of the holders' unrealised gain.
- **Origin:** Frazzini (2006) (checked by the holdings agent).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP` at `a`; `CGO` (OW38: cost basis from 13F share changes, `ROLL` clock, price to `a`−1). All members, 2013-2023.
- **Construction:** `m` = 1[sign(`CGO`) = sign(`SURP`)]. Score = `DECAY(SURP·(0.5 + m·(1 + 2·|rk(CGO)|)), a+1, 60)`.
- **Variants:** (a) as above; (b) `MF` filers' cost basis only; (c) the same on `z0` of hard non-earnings 8-Ks; (d) additive `zs(SURP)` + `zs(CGO)` as the comparison. Expect (a).
- **Predictions:** matched cases drift about twice as much as unmatched. Doubt it if (d) does as well: then there is no interaction.
- **Closest known factor / old idea:** post-earnings drift, momentum; OW38 variant (e) uses the past return as "news"; here it is the surprise.
- **Priority:** A.

#### XS24 · `ea_number_text_agreement` — the number and the wording of the release agree
- **Thesis:** A beat with an upbeat, forward-looking release is believed slowly; a beat with a downbeat release fades. The text adds what the headline number lacks.
- **Origin:** adapted from Demers & Vega (2011) and Davis, Piger & Sedor (2012) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP`; tone surprise of the EX-99 release `TS` (FT28) and guidance words (FT71), known at the 2.02 8-K's `known`. Text exists for 91% of L and 42% of S.
- **Construction:** `s` = max(`a`, 8-K `known`). Score = `DECAY(zs(SURP) + zs(TS) + 0.5·zs(SURP)·zs(TS), s+1, 40)`.
- **Variants:** (a) as above; (b) interaction term only; (c) FT71 in place of FT28; (d) with `EAR2` partialled out. Expect (a).
- **Predictions:** positive; the interaction term adds beyond both mains. Doubt it if nothing survives (d): then the tone is already in the reaction.
- **Closest known factor / old idea:** `dx_abtone_pr` (−0.28: fading upbeat releases failed); FT28, FT29. Agreement, not contrarian tone.
- **Priority:** B.

#### XS25 · `info_on_macro_days` — firm news released on a macro day
- **Thesis:** Macro announcements bring investors to their screens. Firm news released on those days is priced faster and drifts less. The opposite reading, distraction, predicts more drift; the test settles it.
- **Origin:** Hirshleifer & Sheng (2022) (checked by the macro agent); Hirshleifer, Lim & Teoh (2009) for the opposite reading.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP`, `EAR1`; `M[a]` = a headline macro release (Employment Situation, CPI, FOMC statement, advance GDP) with `known` = `a` in `releases.parquet` / `fomc.parquet`. All members, 2013-2023; about 15% of sessions.
- **Construction:** score = `DECAY(SURP·(1 − 0.5·M[a]), a+1, 40)`.
- **Variants:** (a) as above; (b) hard non-earnings 8-Ks: `z0`·(1 − 0.5·`M`); (c) FOMC days only; (d) crossed with the count of same-day releases (EAC10). Expect (a).
- **Predictions:** drift on macro days below the complement; reaction per unit of surprise above it. Doubt the attention reading if drift is *larger* on macro days.
- **Closest known factor / old idea:** EA42 (attention share), NW71; `dx_ea_return_busy` (0.72).
- **Priority:** B.

#### XS26 · `ea_surprise_quality_backed` — a beat made of cash against a beat made of accruals
- **Thesis:** A consensus beat is better news when the firm's earnings are backed by cash and tax. The statements say so twice: before the release (the firm's record) and at the 10-Q (this quarter's accruals).
- **Origin:** adapted from Collins & Hribar (2000) and Sloan (1996) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP` at `a`; believable-earnings composite `Q` (FQ89) from statements `avail` before `a`; the quarter's accruals `ACC` (FC33) at the 10-Q's `avail` (median 2-3 days after the release, up to weeks for fiscal Q4). All members, 2013-2023.
- **Construction:** stage 1: `DECAY(SURP⁺·(1 + 2·rk(Q)) + SURP⁻, a+1, 40)`. Stage 2 from the 10-Q `avail`: add `DECAY(−zs(ACC)·1[SURP > 0], avail, 40)`.
- **Variants:** (a) stage 1; (b) both; (c) *segment form* (old top-1,000 only): at the 10-Q, a revenue beat whose growth came from the smallest or lowest-margin segment is discounted by half. Expect (b).
- **Predictions:** high-`Q` beats drift more; accrual-made beats fade from the 10-Q date. Doubt it if `Q` does not sort the drift.
- **Closest known factor / old idea:** `dx_penny_beat_quality` (−0.02, small beats only, 6 months); EA47, FC41. Continuous, shorter and staged at two dates.
- **Priority:** B.

#### XS27 · `ea_target_response_residual` — what analysts learned beyond the headline
- **Thesis:** Target changes after a release reflect the surprise, the price move, and what the call and guidance added. The part the first two do not explain is the third.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** mean `dT` of brokers responding in the R-windows of `a` … `a`+2 (at least 2); `SZ`, `RZ`, `EAR2`. Usable `a`+3. Mostly half L; thin in 2014-2017 (targets on 31-46% of items).
- **Construction:** each month, regress mean `dT` on `SZ`, `RZ`, `EAR2` over releases of the trailing 252 sessions; `TRr` = residual for the new release. Score = `DECAY(zs(TRr), a+3, 40)`.
- **Variants:** (a) as above; (b) without `EAR2` in the regression; (c) breadth of raises minus cuts in place of mean `dT`. Expect (a).
- **Predictions:** positive. Doubt it if (a) is zero and (b) is not: then targets only chase price.
- **Closest known factor / old idea:** `dx_pt_rev_mom` (0.81, 2012 only); AN33.
- **Priority:** B.

#### XS28 · `ea_walkdown_dated` — a beat after the bar was lowered
- **Thesis:** We have no history of estimate revisions, but target and rating changes in the month before the release date the walk-down. A beat of a lowered bar is weaker news than a beat of a raised one.
- **Origin:** adapted from Richardson, Teoh & Wysocki (2004) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `ANET_30` measured over items with `ny` before `a`−1; `SURP`. Names with at least 2 items in the window: mostly half L.
- **Construction:** `WD` = `ANET_30`. Score = `DECAY(SURP + 0.5·|SURP|·sign(WD)·1[SURP > 0], a+1, 40)`.
- **Variants:** (a) as above; (b) both signs of surprise; (c) `WD` alone carried through the release from `X`−5 (does the walk-down predict the surprise?). Expect (a).
- **Predictions:** beats after a walk-up drift more than beats after a walk-down. Doubt it if `WD` adds nothing to `SURP`.
- **Closest known factor / old idea:** EA8 (lowered bar, from the consensus alone), AN12.
- **Priority:** B.

#### XS29 · `ea_bundle_with_surprise` — what else came with the release
- **Thesis:** A dividend raise declared with a beat is management confirming it with cash. A departure, impairment or restructuring item filed with the release undercuts the headline.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP`; item set of 8-Ks with `known` within ±1 session of `a` (FL45's bad-capable set); regular-dividend change declared within ±1 session (FL89; declaration dates from 2013). All members.
- **Construction:** `Bp` = 1[regular dividend raised]; `Bn` = 1[item 2.05, 2.06, 4.01, 4.02 or a standalone-type 5.02 present]. Score = `DECAY(SURP·(1 + 0.5·Bp) + 0.5·Bp − 0.75·Bn, a+1, 40)`.
- **Variants:** (a) as above; (b) `Bp` only; (c) `Bn` only. Expect (a).
- **Predictions:** beat + raise > beat alone; any surprise + bad item < alone. Doubt it if `Bn` is fully priced on day one.
- **Closest known factor / old idea:** FL45, FLC16, EA62, EA63; `dx_ea_concurrent_filing` (0.61).
- **Priority:** B.

#### XS30 · `tenq_news_unread` — news in the 10-Q that nobody read
- **Thesis:** The cash-flow statement and balance sheet often arrive days after the release. Their news drifts most when the release did not already contain them and when no article or analyst reacted on the filing day.
- **Origin:** new; extends the old `dx_cfo_surprise_late10q` (0.92).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** 10-Q news composite `N10` (FC34) at the 10-Q's `avail`; `FULL` = the EX-99 release text contains a cash-flow statement (the fixed phrase "net cash provided by" or "used in operating activities"; text for 91% L, 42% S; 0.5 where text is missing); articles and analyst items in the two sessions from the filing; `COVr`.
- **Construction:** `U` = mean of 1[no article], 1[no analyst item], `rk(−COVr)` + 0.5. Score = `DECAY(zs(N10)·(1 − FULL)·(0.5 + U), avail+2, 40)`.
- **Variants:** (a) as above; (b) `FULL` split only; (c) `U` only. Expect (a).
- **Predictions:** positive; near zero when `FULL` = 1. Doubt it if the `FULL` split does not matter: then FC34 is not 10-Q news.
- **Closest known factor / old idea:** FC31-FC36, FT95, EA44.
- **Priority:** A.

#### XS31 · `ea_local_distraction` — the stock's own audience was busy
- **Thesis:** Attention is limited locally: what matters is whether *this* stock's followers (its news neighbours, its holders) were busy on the release day, not how many firms reported market-wide.
- **Origin:** Hirshleifer, Lim & Teoh (2009); the local measures are new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SURP`; `LOAD[a]` = LCc3 on the `NEWS` graph; `HD[a]` = OWC3 (holders' other positions with releases or extreme days), 13F `SNAP`. All members; `NEWS` graph covers 62-94%.
- **Construction:** score = `DECAY(SURP·(1 + rk(LOAD) + rk(HD)), a+1, 40)`.
- **Variants:** (a) as above; (b) each measure alone; (c) the market-wide count (EAC10) as the comparison. Expect (a).
- **Predictions:** drift rises with both; the local measures beat (c). Doubt it otherwise.
- **Closest known factor / old idea:** `dx_ea_return_busy` (0.72); EA42.
- **Priority:** B.

#### XS32 · `pre_ea_informed_composite` — where the informed stand before the release
- **Thesis:** Each informed group's position before earnings predicted the release weakly in the old tests (0.2-0.8). They are independent groups with different information, so their average should predict the surprise and the reaction better than any one.
- **Origin:** new combination.
- **Type · horizon:** event · days
- **Inputs (each as `rk`, all known in the row):** (1) −`u` of the latest short-interest report in the prior 20 sessions [2018 on]; (2) −mean `a` over the last 10 sessions; (3) `INET_63`; (4) `ANET_30`; (5) net buying by top holders disclosed in the last 30 sessions (OW32, `ROLL` clock); (6) `PM(SURP; CUST ∪ TXT ∪ SIC)` over peers that have already reported this season; (7) −1[a routine seller stopped] (IN32, IN36); (8) −overdue z (EA54). Slowest: the 13F report (5). All members from 2013; components 1 and 5 thin.
- **Construction:** in rows of `W(5)`: score = mean of the available components (at least 3); 0 elsewhere.
- **Variants:** (a) equal weights; (b) weights from a ridge regression of `EAR2`/`σ63` on the components over all past releases, refit each quarter on an expanding window; (c) hold 3 more sessions after `a`; (d) leave-one-out versions to see which group matters. Expect (a).
- **Predictions:** positive; predicts `SZ` and `EAR2`. Stronger for low `COVr`. Doubt it if the composite is no better than its best component.
- **Closest known factor / old idea:** `dx_short_pre_ea` (0.19), `dx_ea_nowcast_links` (0.55), `rx_event_ea_own13f_pre` (0.67), `dx_insider_silence_thru_ea` (0.82), `dx_insider_trait` (0.41).
- **Priority:** A.

#### XS33 · `pre_ea_runup_short_constraint` — optimists set the price before the release
- **Thesis:** Where opinions differ and shorting is constrained, uncertainty before a release pushes the price up; the release resolves it and the price falls back.
- **Origin:** Berkman, Dimitrov, Jain, Koch & Tice (2009) (from memory); Miller (1977).
- **Type · horizon:** event · days
- **Inputs:** `CI` (fails-based, known with a 2-6 week lag), `SHT`; target dispersion (ANC3) or `σ63` as disagreement; `W(5)`, `a`. All members; the `sir` leg from 2018.
- **Construction:** `O` = `rk(CI)` + `rk`(disagreement). Score = +`O` in rows `W(5)` before the release is known; −`O` in rows `a` … `a`+4.
- **Variants:** (a) both legs; (b) post leg only; (c) `SHT` in place of `CI`. Expect (b).
- **Predictions:** run-up then give-back, both rising in `O`. Doubt it if the post leg is flat.
- **Closest known factor / old idea:** EA65-EA67, EA70, EA72; SH76.
- **Priority:** B.

#### XS34 · `pre_ea_fx_translation` — the currency hit to revenue is known before the release
- **Thesis:** The quarter-average dollar against a year earlier is public the day the quarter ends. For a firm with large foreign sales it sets a known translation effect on reported revenue, which analysts and investors adjust for slowly.
- **Origin:** new timing of the old `dx_fx_sales_shock` (0.14, held all the time).
- **Type · horizon:** event · weeks
- **Inputs:** foreign revenue share `FSH` (FS17: `Geographical` axis of the latest 10-K, by its `known`; **old top-1,000 companies**, 590-930 a year); `DUSD` = ln(mean UUP `tr_index` over the fiscal quarter just ended / the same a year earlier), known one session after the quarter end; `W(10)`, `a`.
- **Construction:** `T` = −`FSH`·`DUSD`, demeaned within `sic2`. Score = `zs(T)` in rows from `X`−10 to `a`+5; 0 elsewhere.
- **Variants:** (a) as above; (b) currency-specific: Europe members × FXE, Japan members × FXY, the rest × UUP; (c) `resid(T | 63-session return)`; (d) always on (the old form). Expect (b).
- **Predictions:** positive; `T` predicts `RZ`. Stronger after dollar moves above 5% a year and for low `COVr`. Doubt it if `T` does not predict the revenue surprise.
- **Closest known factor / old idea:** `dx_fx_sales_shock`; MA8 (return betas).
- **Priority:** B.

#### XS35 · `pre_ea_gov_obligations` — contract obligations as a revenue nowcast [2012-2021]
- **Thesis:** For firms that sell to the government, obligations recorded during the quarter are a public count of orders. Civilian actions are visible within days; they should predict the revenue surprise.
- **Origin:** new timing of the old `dx_gov_obligation_growth` (−0.11, always on).
- **Type · horizon:** event · weeks
- **Inputs:** USAspending obligations by action `known` (civilian + 5 days, DoD + 90 days: a quarter late); `revenue_ttm`; `W(10)`. Firms with trailing obligations ≥ 5% of revenue: about 100-200. **Contract data end 2021; values are current, not first-published.**
- **Construction:** `G` = ln(obligations known in the last 63 sessions / the same a year earlier) − ln(`revenue_q`/`revenue_q` four quarters earlier, latest known), times the government share (capped at 1). Score = `zs(G)` in rows `X`−10 … `a`.
- **Variants:** (a) civilian only; (b) all agencies; (c) new awards only. Expect (a).
- **Predictions:** positive; predicts `revenue_sue`. Doubt it if obligations lag revenue.
- **Closest known factor / old idea:** AL76, AL77.
- **Priority:** C. Thin, noisy values, and the old test failed.

#### XS36 · `ea_wiki_pre_attention` — a watched release is priced at once [old top-1,000]
- **Thesis:** When page views are abnormal before the release, the news is priced on the day, sometimes too much: less drift and more give-back.
- **Origin:** Da, Engelberg & Gao (2011); Drake, Roulstone & Thornock (2012) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `ATTZ_7` at `a`−1 (`known_lag2`); `SURP`, `EAR2`. Old top-1,000 names.
- **Construction:** `P` = `rk(ATTZ_7)`. Score = `DECAY(SURP·(1 − 2·P) − 0.3·EAR2/σ63·max(P, 0), a+2, 30)`.
- **Variants:** (a) as above; (b) drift leg only; (c) desktop views only. Expect (a).
- **Predictions:** drift falls with `P`; reactions in watched names partly reverse. Doubt it if drift is unrelated to `P`.
- **Closest known factor / old idea:** `dx_wiki_pre_earnings` (0.47).
- **Priority:** C.

#### XS37 · `ea_guidance_not_followed` — an outlook change the analysts did not take up
- **Thesis:** When the release raises or cuts the outlook in words and brokers' targets do not move in the following week, the change is not yet in expectations.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** signed guidance-revision words `GW` (FT71, EX-99 text, at the 8-K `known`); `dT` and `RC` of items in `a` … `a`+5. Guiders with text and at least 2 brokers: mostly half L.
- **Construction:** `F` = share of responding brokers whose `dT` or `RC` has the sign of `GW`; 0 if none responded. Score = `DECAY(GW·(1 − F), a+6, 40)`.
- **Variants:** (a) as above; (b) raises only; (c) `F` from `EAR2` instead (price followed or not). Expect (a).
- **Predictions:** positive. Doubt it if non-response means the wording was boilerplate (then zero) or false (then negative).
- **Closest known factor / old idea:** `dx_guide_own_drift` (0.62, LLM); FT71, EA61.
- **Priority:** B.

#### XS38 · `nongaap_gap_size` — how much the street number leaves out
- **Thesis:** Recurring exclusions are real costs. A large, persistent gap between street EPS and GAAP EPS, in a firm whose releases lean on adjusted measures, overstates earning power.
- **Origin:** Doyle, Lundholm & Soliman (2003) (from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** `actual_eps_raw` (Benzinga; adjusted basis confirmed by `eps_method` only from 2020) and GAAP `eps_q` of the linked quarter (release-dated); non-GAAP wording intensity (FT75). 2013-2023; cleaner from 2020.
- **Construction:** `GAP_q` = (`actual_eps_raw` − `eps_q`)/`close[a−1]`, clipped to ±0.05, set to 0 if |difference| < $0.01. Score (carried daily) = −`zs`(mean `GAP` over 8 quarters) − 0.5·`zs`(`GAP_q` − mean) − 0.3·`zs`(FT75).
- **Variants:** (a) level; (b) level and change; (c) with FT75; (d) 2020 on only. Expect (b).
- **Predictions:** negative for large positive gaps; stronger where `sbc` is small (the gap is not just stock pay). Doubt it if the gap only proxies growth.
- **Closest known factor / old idea:** `dx_nongaap_gap` (0.40); EA50, EA51.
- **Priority:** B.

#### XS39 · `rc_unprompted_exact` — a rating change with nothing to prompt it
- **Thesis:** A rating change that follows no release, no filing, no hard news and no price move is the analyst's own information and drifts; a prompted one repeats what is public.
- **Origin:** adapted from Loh & Stulz (2011) and Altınkılıç & Hansen (2009) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `RC` at session *k* (items before 15:30 are known the same session); `eREL2` in *k*−2 … *k*; `f8H`, `fCAP`, non-analyst `nHARD` in *k*−3 … *k*; `ZC(k−3, k−1)`. Rating changes: 22-31% of L and 10-15% of S member-months.
- **Construction:** `Un` = 1 if none of the flags fired and |`ZC`| < 1. Score = `DECAY(RC·(0.5 + Un), k, 20)`.
- **Variants:** (a) as above; (b) downgrades only (the old design); (c) target changes: `dT`·`Un` for |`dT`| ≥ 0.1. Expect (a).
- **Predictions:** unprompted beats prompted; downgrades beat upgrades. Doubt it if prompted changes drift as much.
- **Closest known factor / old idea:** `dx_analyst_down_drift` (0.87); AN1 uses a news proxy for earnings.
- **Priority:** A.

#### XS40 · `rc_pre_earnings` — analyst actions just before the release
- **Thesis:** Revisions in the two weeks before a release are more informative than those after it: the analyst is acting on something, not summarising.
- **Origin:** Ivković & Jegadeesh (2004) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** items with session in [`X`−10, release); `W(10)`. Thin: a few per cent of releases have such an item.
- **Construction:** `v` = Σ (`RC` or 0) + 0.5·`pt_dir` over those items. Score = `v` from the item's session through `a`+3.
- **Variants:** (a) rating changes only; (b) all items; (c) exit at `a`−1. Expect (a).
- **Predictions:** positive, and predicts `SURP`. Doubt it if the whole return comes before the release (c).
- **Closest known factor / old idea:** AN1; component 4 of XS32.
- **Priority:** C.

#### XS41 · `event_followthrough_vote` — how the informed responded to a filing
- **Thesis:** After a hard 8-K the first-day reaction is one opinion. In the next week analysts, short sellers and insiders (who may trade once the news is out) give theirs. When they agree with the reaction it continues; when two of them disagree, they are usually right.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** non-earnings hard 8-Ks (`t0`, `z0`); over `t0` … `t0`+5: `ANET`, mean `a`, `INET`. Usable `t0`+6. All members.
- **Construction:** `C` = sign(`z0`)·[sign(`ANET`) − sign(mean `a`) + sign(`INET`)] ∈ [−3, 3] (zeros where a group did nothing). Score = `DECAY(sign(z0)·(min(|z0|, 3) + C), t0+6, 30)` for |`z0`| ≥ 0.5.
- **Variants:** (a) as above; (b) breadth of analyst response alone as an importance weight; (c) rule: follow the groups when `C` ≤ −2. Expect (a).
- **Predictions:** continuation rises with `C`; reverses for `C` ≤ −2. Doubt it if `C` has no slope.
- **Closest known factor / old idea:** FL28, AN79, SH17.
- **Priority:** B.

#### XS42 · `mom_x_coverage_and_media` — momentum where information travels slowly
- **Thesis:** Momentum is under-reaction, so it should be stronger where few analysts and few articles carry news, especially for losers. The competing claim is that heavy media coverage feeds momentum by overreaction.
- **Origin:** Hong, Lim & Stein (2000); Hillert, Jacobs & Müller (2014) (both from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** residual momentum (PM1); `COVr` (analyst items, trailing year); news coverage residual `COVR` (NW N8); `IOr`. All members.
- **Construction:** `slow` = −`rk(COVr)` − `rk(IOr)`. Score = PM1·(1 + `slow`).
- **Variants:** (a) as above; (b) PM1·(1 + `rk(COVR)`) (the media claim); (c) loser side only. Expect (a) on losers.
- **Predictions:** (a) positive interaction, mostly from losers; (b) positive at 1-6 months and negative beyond a year. Doubt both if the interaction is size.
- **Closest known factor / old idea:** momentum; PM44 (quiet trends from volume).
- **Priority:** B.

#### XS43 · `hi52_x_good_news` — good news near the high is doubted
- **Thesis:** Investors anchor on the 52-week high and resist bidding through it, so good news near the high is under-priced; bad news far below the high is likewise resisted.
- **Origin:** George, Hwang & Li (2015) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** nearness to the 52-week high `NH` at `a`−1 (bars); `SURP`; variants with `RC`, `dT`. All members.
- **Construction:** score = `DECAY(SURP⁺·(1 + 2·rk(NH)) + SURP⁻·(1 − 2·rk(NH)), a+1, 40)`.
- **Variants:** (a) as above; (b) upgrades and target raises (`ANET_5`) in place of `SURP`; (c) insider sales near the high as non-news (expected zero). Expect (a).
- **Predictions:** positive; the interaction survives a momentum control. Doubt it otherwise.
- **Closest known factor / old idea:** `dx_ea_surprise_high` (0.63); PM33, AN50.
- **Priority:** B.

#### XS44 · `price_ignored_structured_news` — signed events the price has not followed
- **Thesis:** Without a language model, the sign of news can still be read from structured events: surprises, rating and target changes, insider purchases, dividend raises, approvals, awards, and the bad 8-K items. When their sum is clearly positive and the price has not moved, it catches up.
- **Origin:** new construction of the old `dx_news_price_divergence` (1.13).
- **Type · horizon:** drift · weeks
- **Inputs (10 sessions to *t*−1, each by its own `known`):** `SURP`; `ANET_10`; `IB_21` − `IABS_21`; regular dividend raise (+1) or cut (−1); material FDA approval (+1); DoD award/`mcap` (to 2021); 8-K items 2.05, 2.06, 3.01, 4.02 (−1 each); `offering` (−1); NT filing (−1). All members.
- **Construction:** `GN` = Σ of the components, each scaled to unit variance over its own non-zero values in the trailing 3 years. For `GN` ≠ 0: score = `zs(GN)` − `zs(ZC(t−10, t−1))`.
- **Variants:** (a) as above; (b) positive `GN` only; (c) without earnings; (d) window 21. Expect (a).
- **Predictions:** positive. The competing reading (EA31) is that the price is right and the "good" event was bad; then the sign flips, most for earnings. Doubt it if (c) is negative.
- **Closest known factor / old idea:** `dx_news_price_divergence`; EA31, NW23.
- **Priority:** B.

#### XS45 · `alt_event_unattended` — regulatory and government events nobody reported
- **Thesis:** Clearances, generic approvals, recalls, awards and valuable patent grants are posted on public registers whether or not anyone writes about them. Without an article or analysts, they are priced late.
- **Origin:** new; extends `dx_patent_grant_low_attn` (1.10).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** 510(k) and PMA decisions, ANDA and other non-material approvals (`known` = decision or document date + up to 7 days), recalls (report date + 1), DoD awards (next session; to 2021), patent grants with top-decile `xi_real`/`mcap` (`xi_known`); Benzinga articles tagging the stock in the R-windows from the event date to `known` + 2; `COVr`. About 300-500 firm-events a year in all. **Trial stops and completions are excluded (their dates use today's records).**
- **Construction:** sign `s_e` = +1 (approval, clearance, award, grant), −1 (recall, weighted 2 for Class I). `ATT` = 1[any article]. Score = `DECAY(s_e·(1 − ATT)·(1 − rk(COVr)), known+3, 40)`, summed over a stock's events.
- **Variants:** (a) as above; (b) article flag only; (c) by event family. Expect (a).
- **Predictions:** positive; zero for attended events. Stronger in half S. Doubt it if unattended events are simply immaterial (no drift either way).
- **Closest known factor / old idea:** AL14, AL22, AL47, AL71 (attention from the price reaction).
- **Priority:** B.

#### XS46 · `insider_buy_covered_vs_uncovered` — a purchase the press did not pick up
- **Thesis:** Insider purchases that get an article are priced within days. Those that do not are found slowly by people who read filings.
- **Origin:** adapted from Rogers, Skinner & Zechman (2016) on media dissemination of Form 4s (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `EV_BUY` at `K` (Form 4 `known`); Benzinga articles tagging the stock with the `insider trades` channel, or any non-list article, in the R-windows `K` … `K`+3. About 6,700 purchase filings a year.
- **Construction:** `CV` = 1[article]. Score = `DEC(LB(dpV), 60)` from `K` plus `DEC(LB(dpV)·(1 − CV), 60)` from `K`+4.
- **Variants:** (a) as above; (b) covered buys: fade the article-day pop (−`z`[article day] for 5 sessions); (c) the filing-to-article lag as a continuous weight. Expect (a).
- **Predictions:** uncovered buys drift more in weeks 2-12; covered buys front-load. Stronger in half S. Doubt it if coverage does not change the path.
- **Closest known factor / old idea:** IN13 (ignored buys, from the price reaction), NW61.
- **Priority:** B.

#### XS47 · `reveal_13f_attention` — a disclosed position that was or was not noticed
- **Thesis:** When a skilled or concentrated manager's new position becomes public, copycats buy if they notice. A noticed reveal pops and fades; an unnoticed one drifts.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** reveal events and their value `RV` (OW57, OW58: `known` of the 13F); articles tagging the stock (any non-list, or the `hedge funds` channel) in the R-windows of the reveal session and the next; `av` on the reveal session. All members.
- **Construction:** `N` = 1[article] or `av` ≥ 2. Score = `DECAY(RV·(1 − N), k+2, 40)` − `HOLD(z[k]·N, k+1, 5)`.
- **Variants:** (a) both legs; (b) drift leg only; (c) page views as the notice flag (old top-1,000). Expect (b).
- **Predictions:** unnoticed reveals drift; noticed pops fade. Doubt it if the reveal has no effect either way.
- **Closest known factor / old idea:** OW57, OW63.
- **Priority:** C.

#### XS48 · `short_timing_around_news` — shorting before bad news against shorting into it
- **Thesis:** Heavy shorting after a bad-news day means short sellers judge it under-priced: the fall continues. Shorts covering into the fall means it has gone far enough.
- **Origin:** Engelberg, Reed & Ringgenberg (2012) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** hard-news days *k* with `INFO_H[k]`, `z[k]` ≤ −1.5, not `eREL2`; `a[k]`, `a[k+1]` (known *k*+2); mean `a` over *k*−5 … *k*−1. All members.
- **Construction:** `post` = `rk`(mean of `a[k]`, `a[k+1]`); `pre` = `rk`(pre mean). Score = `DECAY(z[k]·(0.5 + post − 0.5·pre), k+2, 20)`.
- **Variants:** (a) as above; (b) post term only; (c) positive-news days with the sign of `a` reversed. Expect (b).
- **Predictions:** falls continue where shorts press after the news; they stall where shorts were early (the news was anticipated) or cover. Doubt it if `post` has no slope.
- **Closest known factor / old idea:** `dx_short_news_day` (0.36); SH17, SH18.
- **Priority:** B.

#### XS49 · `mom_net_of_fundamental_mom` — the part of momentum that earnings news explains
- **Thesis:** Price momentum is largely a noisy record of earnings news. The part explained by surprises and analyst changes is the lasting one; the rest is flow and is where crashes come from.
- **Origin:** Novy-Marx (2015) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** 12-1 residual momentum (PM1); sum of the last four `SUE` and `revenue_sue` (release-dated); `ANET_252`. All members, 2013-2023.
- **Construction:** each day regress `zs`(PM1) on `zs`(Σ`SUE`), `zs`(Σ`revenue_sue`), `zs(ANET_252)`. Series: fitted part `Mf`; residual `Mr`. Score = `Mf`.
- **Variants:** (a) `Mf`; (b) `Mr`; (c) `Mf` − 0.3·`Mr`. Expect (a).
- **Predictions:** `Mf` positive with small drawdowns; `Mr` weak and negative after market rebounds. Doubt it if `Mr` does as well.
- **Closest known factor / old idea:** momentum; FC18, FC20, EA18.
- **Priority:** C.

---

## C. Agreement and disagreement between informed groups

*Insiders, short sellers, skilled managers, analysts and the firm itself each see part of the picture. These blocks ask what their agreement adds and who is right when they differ. Windows are in sessions and follow each source's reporting pace; the slowest input is named.*

#### XS50 · `insider_vs_analyst` — insiders buy what analysts cut
- **Thesis:** Analysts cut after bad news and price falls; insiders buy when they think the cut is overdone. Insiders know the firm, analysts follow the tape: insiders win.
- **Origin:** Hsieh, Ng & Wang (2005) (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `IB_30`, `IABS_30` (Form 4 `known`); `ANET_30` (analyst items). Names with analyst items: 59-74% of L, 30-47% of S per month.
- **Construction:** state at *t*: `D⁺` = 1[`IB_30` ≥ 1 and `ANET_30` < 0]; `D⁻` = 1[`IABS_30` ≥ 2 and `ANET_30` > 0]. Score = `D⁺`·(1 + ln(1 + `IB_30`))·(1 + |`ANET_30`|) − 0.5·`D⁻`.
- **Variants:** (a) `D⁺` only; (b) both; (c) order matters: insider purchase *after* the downgrade only; (d) agreement states as the comparison. Expect (c).
- **Predictions:** `D⁺` positive and above insider buying without a cut; `D⁻` weakly negative. Doubt it if downgraded names with insider buying keep falling.
- **Closest known factor / old idea:** IN10 (buy the dip), AN2 (capitulation fade).
- **Priority:** A.

#### XS51 · `insider_vs_short` — insiders and short sellers on the same or opposite sides
- **Thesis:** When insiders sell abnormally while shorts build, two informed groups agree and the stock falls. When insiders buy a heavily shorted stock, the shorts face both an informed buyer and a squeeze.
- **Origin:** Massa, Qian, Xu & Zhang (2015) (from memory); the squeeze leg is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `INET_63`, `IB_63`, `IABS_63`; `SHT` and its change (`u` from 2018; `M_21(a)` before). All members; the position leg 2018-2023.
- **Construction:** score = `rk(INET_63)`·(1 + 2·max(`SHT`, 0)·1[`IB_63` ≥ 1]) − 1[`IABS_63` ≥ 2 and short build > 0]·(1 + max(`SHT`, 0)).
- **Variants:** (a) both legs; (b) squeeze leg only; (c) flow (`M_21(a)`) throughout, for a 12-year test. Expect (b) strongest per name, (a) overall.
- **Predictions:** buy-into-shorts strongly positive over 1-3 months; agree-bearish negative. Doubt it if insider buys in heavily shorted names do no better than other insider buys.
- **Closest known factor / old idea:** `dx_insider_sell_cluster` (0.94); SH75.
- **Priority:** A.

#### XS52 · `insider_with_institutions` — insiders and skilled managers buy together
- **Thesis:** A purchase by insiders in a quarter when proven managers also enter is two independent informed views. When insiders sell while only unskilled breadth rises, stock is moving to less informed hands.
- **Origin:** Sias & Whidbee (2010) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `INET_126`; skilled trade flow `SKF` (OW1) and skilled new entries (OW2) on the `ROLL` clock; breadth change of unskilled filers. Slowest: 13F (47+ days). All members.
- **Construction:** score = `zs(INET_126)` + `zs(SKF)` + 0.5·`zs(INET_126)`·`zs(SKF)`·1[same sign].
- **Variants:** (a) as above; (b) disagreement: `zs(INET_126)`·1[sign ≠ sign(`NB[ACT]`)] (insiders against institutions: follow insiders); (c) transfer: −1[`IABS_126` ≥ 2 and unskilled breadth rose]. Expect (a).
- **Predictions:** agreement beats the sum of the two; in disagreement insiders win. Doubt it if the product term adds nothing.
- **Closest known factor / old idea:** OW1, OW19, IN5.
- **Priority:** B.

#### XS53 · `analyst_vs_short` — an upgrade into rising short interest
- **Thesis:** Short sellers trade on firm-level fundamentals that analysts' ratings ignore. When they disagree with a rating change, the shorts are usually right; when a downgrade comes after shorts were already there, it is old news.
- **Origin:** Drake, Rees & Swanson (2011); Christophe, Ferri & Hsieh (2010) (both from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `RC` at *k*; short build `B` = `u` of the latest report (2018 on) or `M_10(a)` to *k*−1; `CI`. Rating changes are 5-35% of items by year.
- **Construction:** `b` = sign of `B` beyond ±0.5 of its cross-sectional std, else 0 (+1 = shorts building). Value `v`: upgrade with `b` = +1 → −0.5; upgrade otherwise → +1; downgrade with `b` = +1 → −1.5; downgrade with `b` = −1 → −0.5; downgrade with `b` = 0 → −1. Score = `DECAY(v, k, 40)`.
- **Variants:** (a) as above; (b) downgrades where `CI` is high (hard to short: slower pricing, more drift); (c) downgrades preceded by 3 sessions of abnormal shorting drift *less* (anticipated): `RC`·(1 − `rk(a)` pre). Expect (a).
- **Predictions:** upgrades into building shorts under-perform other upgrades by a wide margin. Doubt it if they do not.
- **Closest known factor / old idea:** AN1; SH45.
- **Priority:** B.

#### XS54 · `skilled_holders_vs_shorts` — long-side skill against short-side positions [2018-2023]
- **Thesis:** Skilled managers' buying is 47 or more days old when seen; short interest is two weeks old. Agreement (skilled buying, shorts leaving) is a clean long. In disagreement the fresher, costlier position is likelier right.
- **Origin:** new; the old `dx_arb_net_position` (−0.12) netted levels on a thin sample.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SKF` (OW1, `ROLL`); Δ`sir` over the same quarter and since (short-interest reports `known`). 2018-2023.
- **Construction:** `A` = `rk(SKF)`, `S` = `rk`(Δ`sir` over the 6 reports to *t*). Score = (`A` − `S`)·1[`A`·`S` < 0] − `S`·1[`A`·`S` ≥ 0].
- **Variants:** (a) as above; (b) agreement cases only; (c) hedge-fund holders only. Expect (b).
- **Predictions:** agreement cases strongest; in disagreement shorts win. Doubt it if skilled buying wins against rising shorts (then shorts there are hedges).
- **Closest known factor / old idea:** OW1, SH46.
- **Priority:** C. Six years, and the sign in disagreement is uncertain.

#### XS55 · `informed_consensus_index` — how many informed groups are on one side
- **Thesis:** Six parties trade or act on private views: insiders, short sellers, skilled managers, analysts, activists and the firm itself (buying back or issuing). Each alone is a known signal. Unanimity among several, with none opposed, should be worth more than the sum.
- **Origin:** new combination.
- **Type · horizon:** drift · 1-3 months
- **Inputs (votes ∈ {−1, 0, +1}):** insiders: sign(`INET_126`) if |·| ≥ 1; shorts: −sign of `rk(M_63(a))` beyond ±0.25 (and of 6-report Δ`sir` from 2018); managers: sign of `rk(SKF)` beyond ±0.25; analysts: sign of `ANET_126` beyond ±1; activists: +1 if a first 13D with `ACTFLAG` in the last 252 sessions; firm: +1 if split-adjusted shares fell more than 1% over 4 quarters, −1 if they rose more than 3% (cover-page counts at `avail`). Slowest: 13F and the 10-Q. All members.
- **Construction:** `P` = positive votes, `N` = negative votes. Score = (`P` − `N`)·(1 + 0.5·1[min(`P`, `N`) = 0 and max(`P`, `N`) ≥ 3]).
- **Variants:** (a) as above; (b) plain `P` − `N`; (c) without analysts (the least informed vote); (d) leave-one-out. Expect (a).
- **Predictions:** monotone in `P` − `N`, with a jump at unanimity. Doubt it if the index is no better than its best member.
- **Closest known factor / old idea:** the single-source legs IN84, SH4, OW1, AN12, OW67, FS31.
- **Priority:** A.

#### XS56 · `value_confirmed_or_trap` — cheap stocks that insiders buy and shorts leave alone
- **Thesis:** A low price is either a bargain or a warning. Insiders and short sellers know which: value works where insiders buy and shorts are few, and fails where insiders sell and shorts crowd in.
- **Origin:** Rozeff & Zaman (1998); Piotroski & Roulstone (2005) (from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** value composite `VAL` (FQ66, statements at `avail`, price to *t*−1); `INET_126`; `SHT`. All members.
- **Construction:** `c` = 0.5·sign(`INET_126`) − `SHT`. Score = `zs(VAL)`·(1 + `c`) for `VAL` above the median; `zs(VAL)`·(1 − `c`) below it.
- **Variants:** (a) as above; (b) insider term only; (c) short term only (2018 on with `sir`). Expect (a).
- **Predictions:** confirmed value > value > trap; the mirror on the expensive side. Doubt it if the interaction is zero.
- **Closest known factor / old idea:** value; `value_composite` (−0.10 alone); FQ52.
- **Priority:** B.

#### XS57 · `buyback_with_insiders` — the firm buys; what do its insiders do
- **Thesis:** A repurchase is a signal only if insiders are not selling into it. A firm buying while insiders also buy, with the price below what the firm paid, is a strong long; a firm buying while insiders sell abnormally is supporting the price for them.
- **Origin:** Bonaimé & Ryngaert (2013) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `buyback_q`, `buyback_shares_q` (10-Q `avail`); `IB_126`, `IABS_126`; price to *t*−1. Buyback dollars tagged by 52-65% of members; shares by 23-32%.
- **Construction:** `BY` = `buyback_q`/`mcap`; anchor = `buyback_q`/`buyback_shares_q` (FS42), `below` = 1[price < anchor]. Score = `zs(BY)`·(1 + 1[`IB_126` ≥ 1] + 0.5·`below` − 1.5·1[`IABS_126` ≥ 2]) for `BY` > 0.
- **Variants:** (a) as above; (b) without the anchor; (c) raw selling instead of abnormal (the old design). Expect (a).
- **Predictions:** positive; the selling leg negative. Doubt it if (c) and (a) are equally flat.
- **Closest known factor / old idea:** `dx_buyback_with_insider_selling` (−0.00, raw selling); FS42.
- **Priority:** B.

#### XS58 · `offering_with_insiders` — who sold before the offering and who bought in it
- **Thesis:** An equity offering after abnormal insider selling is issuance at a price insiders think high. Insiders taking part in the offering say the opposite.
- **Origin:** adapted from Karpoff & Lee (1991) (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `offering` events (`t0`; note-programme rows excluded); `IABS_63` at `t0`; insider participation `PART` (IN16: P lines within 5 sessions of `t0` at a price within 3% of the offer-day low-high range). About 1,200 offerings a year.
- **Construction:** score = `HOLD(−(0.5 + IABS_63), t0+1, 126)`; on a participation Form 4 at `K`, add `HOLD(+2·LB, K, 126)`.
- **Variants:** (a) as above; (b) selling leg; (c) participation leg. Expect (c) per event, (a) overall.
- **Predictions:** offerings after selling under-perform other offerings; participation removes the under-performance. Doubt it if neither splits FL52.
- **Closest known factor / old idea:** `dx_insider_sell_cluster_offer` (0.87); FL52, FL53.
- **Priority:** B.

#### XS59 · `strong_fundamentals_forced_selling` — good numbers, heavy selling: forced or chosen
- **Thesis:** When funds sell a sound company because they are shrinking, the fundamentals are right and the price recovers. When skilled funds choose to leave, the sellers are right: statements look backwards.
- **Origin:** Coval & Stafford (2007) (from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** quality `QF` (FQ88) and fundamental breadth (FC3) at `avail`; forced selling `FS_i` (OW23: selling by filers whose whole book shrank) and skilled exits `SE_i` (OW3), `ROLL` clock; from 2020, N-PORT flow-induced trading `fit` (`known`, about 56 days). Slowest: 13F or N-PORT.
- **Construction:** score = `zs(QF)`·`rk(FS_i)`·1[`QF` above median] − `zs(SE_i)`.
- **Variants:** (a) as above; (b) forced leg only; (c) `fit` in place of `FS_i` (2020 on). Expect (b).
- **Predictions:** forced selling of high-quality names rebounds; skilled exits continue down whatever the quality. Doubt it if quality does not sort the rebound.
- **Closest known factor / old idea:** OW23, OW86; `dx_own_press_stress` (1.40).
- **Priority:** B.

#### XS60 · `accruals_insiders_shorts` — accruals that insiders sell and shorts have not found
- **Thesis:** High accruals are worst when managers are selling their own stock, and the mispricing is largest where short sellers are not yet positioned.
- **Origin:** Beneish & Vargus (2002) (from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** accruals `ACC` (FC52, at the 10-Q `avail`); `IABS_126`, `IB_126`; `SHT`. All non-financial members.
- **Construction:** score = −`zs(ACC)`·(1 + 0.5·1[`IABS_126` ≥ 2] − 0.5·1[`IB_126` ≥ 1] − `SHT`).
- **Variants:** (a) as above; (b) insider term only; (c) short term only. Expect (b).
- **Predictions:** the accrual effect roughly doubles with abnormal selling and vanishes with insider buying; it is weaker where shorts are already heavy. Doubt it if insiders do not sort it.
- **Closest known factor / old idea:** accruals; FC33, FC52, IN19.
- **Priority:** B.

#### XS61 · `text_rewrite_who_noticed` — a rewritten 10-K, officers who sold first, shorts who did or did not react
- **Thesis:** A heavily changed annual report is bad news read slowly. It is worse when officers sold in the weeks before, and the drift lasts longer when short interest has not risen afterwards.
- **Origin:** Cohen, Malloy & Nguyen (2020) for the base effect; the conditioning is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** 10-K change `CH` (FT1, at the filing's `known`); `IABS_63` at the filing; Δ`sir` over the two reports after the filing (usable about 30 sessions later; 2018 on) or `M_21(a)`. Text: 91% of L, 42% of S.
- **Construction:** `HOLD(−zs(CH)·(1 + 0.5·1[IABS_63 ≥ 2]), known+1, 30)`, then from `known`+31: `HOLD(−zs(CH)·(1 + 0.5·1[IABS_63 ≥ 2])·(1 − rk(Δsir)), ·, 96)`.
- **Variants:** (a) as above; (b) insider term only; (c) the mirror: unchanged text with `IB_63` ≥ 1 as a long. Expect (b).
- **Predictions:** negative; stronger with prior selling; longer-lived where shorts did not respond. Doubt it if conditioning adds nothing to FT1.
- **Closest known factor / old idea:** FT1-FT3; `dx_insider_sell_cluster_redact` (0.90).
- **Priority:** B.

#### XS62 · `congress_with_insiders` — members of Congress and insiders buy the same stock [2014-2023]
- **Thesis:** A purchase disclosed by a member of Congress means little alone; together with an insider purchase in the same quarter it marks a stock where two unrelated sets of people with private access are buying.
- **Origin:** new. *Congressional data: private research only.*
- **Type · horizon:** drift · 1-3 months
- **Inputs:** congressional net buyers `CB_63` (AL95, by filing `known`, median 27 days after the trade); `IB_63`. Thin: perhaps a few dozen names in the joint state at a time.
- **Construction:** score = 1[`CB_63` ≥ 1 and `IB_63` ≥ 1]·(1 + ln(1 + `CB_63` + `IB_63`)).
- **Variants:** (a) as above; (b) committee-linked members only (AL96); (c) window 126. Expect (a).
- **Predictions:** positive and above insider buying alone. Doubt it if not.
- **Closest known factor / old idea:** AL95, IN5.
- **Priority:** C. Very thin.

#### XS63 · `activist_13d_followthrough` — an activist stake that keeps moving
- **Thesis:** After a 13D the campaign either advances or stalls. Advancing shows as the holder's further Form 4 purchases above 10%, a board change, or a contest filing; stalling shows as Form 4 sales or silence.
- **Origin:** adapted from Brav, Jiang, Partnoy & Thomas (2008) (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** first 13Ds with `ACTFLAG` by non-index holders (`known` = `s`); the filer's Form 4 lines as a 10% owner (`BLOCK`, matched by name or CIK); `8k_5.02` and `proxy_fight` events of the target; `percent`. About 100-200 campaigns a year.
- **Construction:** base `HOLD(1, s, 126)`. Add `HOLD(+1, K, 126)` at each `BLOCK` purchase; `HOLD(+0.5, t0, 63)` at a 5.02 or `proxy_fight` filing within 252 sessions; `HOLD(−2, K, 126)` at a `BLOCK` sale or a `below5` amendment. Weight the whole by 1 + `rk(percent)`.
- **Variants:** (a) as above; (b) follow-through terms only; (c) contests weighted by time since the 13D (FL71). Expect (a).
- **Predictions:** campaigns with follow-through keep rising; exits mark the end. Doubt it if follow-through events are already in the price.
- **Closest known factor / old idea:** OW67, OW70, FL71, IN24, IN87.
- **Priority:** B.

#### XS64 · `holder_moves_and_analysts` — exits with downgrades, discovery with initiations
- **Thesis:** A large holder's exit followed by a downgrade is two parties leaving. New institutional holders followed by a first initiation is a stock being discovered: coverage brings further buyers.
- **Origin:** new; rests on Irvine (2003) on initiations (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** large-holder exits (OW33) and discovery (OW31) at their 13F `known`; downgrades and true initiations (AN68) within ±21 sessions. Slowest: 13F.
- **Construction:** score = −1[exit and downgrade in the pair window] + 1[discovery and initiation in the pair window], each `HOLD` 63 from the later of the two events.
- **Variants:** (a) both; (b) discovery leg; (c) order: initiation after discovery only. Expect (b).
- **Predictions:** both legs beyond either event alone. Doubt it if the pair is no better than the analyst event.
- **Closest known factor / old idea:** OW31, OW33, AN68.
- **Priority:** C.

#### XS65 · `upside_vs_value` — analysts' upside and fundamental cheapness
- **Thesis:** Analysts' targets are most optimistic for stocks that anomalies say are overvalued. Target upside in a cheap stock is confirmation; upside in an expensive stock is optimism.
- **Origin:** Engelberg, McLean & Pontiff (2020) (from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** de-biased implied upside `IU` (AN38; targets to *t*); `VAL` (FQ66). Names with at least 2 live targets: mostly half L, thin 2014-2017.
- **Construction:** score = `zs(VAL)`·(1 + 0.5·`zs(IU)`) − 0.5·`zs(IU)`·1[`VAL` in bottom tercile].
- **Variants:** (a) as above; (b) second term only; (c) quality (FQ88) in place of value. Expect (a).
- **Predictions:** positive; upside in expensive names predicts low returns. Doubt it if `IU` adds nothing to value.
- **Closest known factor / old idea:** `dx_pt_implied_ret` (0.28); AN29, AN44.
- **Priority:** B.

#### XS66 · `rc_drift_by_ownership` — rating changes where few institutions watch
- **Thesis:** A rating change spreads slowly where institutional ownership is low. An upgrade of a stock the crowd has just bought comes late and gives back.
- **Origin:** new; rests on Gleason & Lee (2003) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `RC` at *k*; `TotIO`, last quarter's `NB[ACT]` (13F `SNAP`).
- **Construction:** score = `DECAY(RC·(1 − 2·rk(TotIO)) − 0.5·1[RC = +1]·max(rk(NB[ACT]), 0), k, 20)`.
- **Variants:** (a) both terms; (b) ownership term; (c) crowd term. Expect (b).
- **Predictions:** drift falls with ownership; late upgrades fade. Doubt it if the sort is only size.
- **Closest known factor / old idea:** AN23 (thin coverage).
- **Priority:** C.

#### XS67 · `short_interest_unexplained_by_fundamentals` — what shorts know beyond the anomalies [2018-2023]
- **Thesis:** Much short interest simply follows public signals: accruals, issuance, low profitability, high valuation. The part those do not explain is the short sellers' own view.
- **Origin:** Dechow, Hutton, Meulbroek & Sloan (2001) (from memory); the residual form is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `sir` (2018 on) or `PSI` (2012 on); controls at their `avail`: accruals (FC52), gross profit to assets (FQ8), share growth over 4 quarters, enterprise book-to-price (FQ47), 12-1 momentum, `σ63`, and the structural controls of SH8.
- **Construction:** `R` = `resid`(`rk(sir)` | controls), within the day. Score = −`R`.
- **Variants:** (a) `sir`; (b) `PSI` for 2012-2023; (c) the fitted part −(`rk(sir)` − `R`) as the comparison. Expect (a).
- **Predictions:** both parts negative for high values; the residual has little style exposure. Doubt it if the residual is flat (then shorts only trade anomalies).
- **Closest known factor / old idea:** SH8, SH44.
- **Priority:** B.

#### XS68 · `shorts_ahead_of_bad_disclosure` — did short sellers see the bad filing coming
- **Thesis:** Short sellers build positions before restatements and other bad disclosures. If they were positioned, the news is partly priced and they cover into it; if not, the drift is still to come.
- **Origin:** Karpoff & Lou (2010) (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** bad events at `t0`: 8-K items 2.04, 2.06, 3.01, 4.01, 4.02 and `late_filing` (about 350 a year on members); `M_21(a)` to `t0`−1 and `PSI`; `sir` change from 2018.
- **Construction:** `pre` = `rk`(mean of `rk(M_21(a))`, `rk`(Δ`PSI` over 63)). Score = `DECAY(−(1 − 2·pre), t0+1, 40)`.
- **Variants:** (a) as above; (b) hazard form, no event needed: among names in the top quintile of FL73's warning score, −`pre`; (c) `sir` build in place of flow. Expect (a).
- **Predictions:** bad events without prior shorting drift down; with it, flat or a bounce. Doubt it if prior shorting does not sort the drift.
- **Closest known factor / old idea:** FL73, FL74, SH9; `dx_gov_distress_score` (0.95).
- **Priority:** B.

#### XS69 · `lottery_short_retail` — lottery stocks with a retail clientele and no shorts
- **Thesis:** Lottery-like stocks are overpriced only where the buyers are retail and nobody is correcting the price.
- **Origin:** Kumar (2009); Stambaugh, Yu & Yuan (2015) (from memory).
- **Type · horizon:** risk/quality · 1-3 months
- **Inputs:** lottery composite `LOT` (PRC15, bars); `IOr` (13F); `SHT`, `CI`. All members.
- **Construction:** score = −`zs(LOT)`·(1 − `rk(IOr)` − `SHT` + `rk(CI)`).
- **Variants:** (a) as above; (b) ownership term only; (c) with the retail-share proxy SHC4 in place of `IOr`. Expect (a).
- **Predictions:** the lottery discount is concentrated in low-`IOr`, lightly shorted or hard-to-short names. Doubt it if it is uniform.
- **Closest known factor / old idea:** MAX, idiosyncratic volatility; PR37-PR46.
- **Priority:** B.

#### XS70 · `real_decisions_with_insiders` — corporate decisions backed by insiders' own money
- **Thesis:** A capex restart, sustained R&D in a downturn or a completed acquisition is a bet by management. Insider buying after it is disclosed says they believe it; abnormal selling beside expense cuts or overproduction says the numbers are being dressed.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** decision signals at their `avail`: `G⁺` = FC66, FC68 (and `8k_2.01` completions); `G⁻` = FC75, FC56. `IB` and `IABS` in the 63 sessions after `avail`.
- **Construction:** score = `zs(G⁺)`·(1 + 1[`IB` ≥ 1] − 1[`IABS` ≥ 2]) − `zs(G⁻)`·(1 + 1[`IABS` ≥ 2]).
- **Variants:** (a) as above; (b) positive leg; (c) negative leg. Expect (c).
- **Predictions:** the insider vote sharpens both legs. Doubt it if it sorts neither.
- **Closest known factor / old idea:** investment factor; FC66, FC75.
- **Priority:** C.

#### XS71 · `departure_with_prior_sales` — an officer leaves after the officers sold
- **Thesis:** An unexplained departure is worse news when top officers sold more than usual in the three months before it.
- **Origin:** new; replaces the old LLM-based `dx_cfo_exit_abrupt` (0.42).
- **Type · horizon:** event · 1-3 months
- **Inputs:** standalone `8k_5.02` filings (FL1) at `t0`; `EV_SELL` by `TOP`-tier persons and `IABS_63` at `t0`; titles of the sellers. About 4,800 item 5.02 rows a year; the standalone, non-annual-meeting subset is perhaps a third.
- **Construction:** score = `HOLD(−(0.5 + IABS_63 + 1[a CFO- or CEO-titled seller]), t0+1, 60)` for events with `IABS_63` ≥ 1; standalone departures with no selling score −0.25.
- **Variants:** (a) as above; (b) CFO-titled sellers only; (c) with FL1's reaction `z0` as a second weight. Expect (a).
- **Predictions:** negative; larger with selling. Doubt it if the selling split is flat.
- **Closest known factor / old idea:** FL1, IN49.
- **Priority:** B.

#### XS72 · `trades_in_the_8k_gap` — insider trades between an event and its 8-K
- **Thesis:** Firms have four business days to file an 8-K. Insider trades dated inside that gap were made knowing the event; their direction signs it.
- **Origin:** Cohen, Jackson & Mitts (2015) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** 8-Ks with `filed` − `report` ≥ 2 days; non-plan P or S lines with `trans_date` in [`report`, acceptance date]; both `known` dates. Rare: perhaps a few hundred a year.
- **Construction:** `v` = sign(net value)·`LB`. Score = `HOLD(v, max(K, t0), 20)`.
- **Variants:** (a) as above; (b) purchases only; (c) hard items only. Expect (b).
- **Predictions:** positive, mostly from purchases. Doubt it if the direction does not predict the 8-K's drift.
- **Closest known factor / old idea:** FL24 (late 8-K event), FL30.
- **Priority:** C.

#### XS73 · `quality_under_owned` — quality the funds have not bought yet
- **Thesis:** High-quality firms that active managers under-own have buyers still to come; crowded quality is priced and exposed to de-risking.
- **Origin:** new.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** `QF` (FQ88); residual active ownership `IOa` = `resid(IO[ACT] | ln mcap, ln dv63, sic2)`; hedge-fund crowding (OWC5). 13F `SNAP`.
- **Construction:** score = `zs(QF)`·(1 − `rk(IOa)` − 0.5·`rk`(OWC5)).
- **Variants:** (a) as above; (b) ownership term; (c) crowding term. Expect (a).
- **Predictions:** quality pays more where under-owned. Doubt it if ownership does not sort it.
- **Closest known factor / old idea:** quality; FQ88, FQ92.
- **Priority:** C.

#### XS74 · `momentum_crowd_by_holders` — winners held by momentum traders
- **Thesis:** A winner whose holders are trend-chasing funds has already been bought by those who buy winners; it has less drift left and more crash risk.
- **Origin:** adapted from Lou & Polk (2022), comomentum (from memory); the holder-level form is new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** per filer, `MT_f` = mean over the last 8 quarters of the cross-sectional correlation between its trades `τ_fi` and the stocks' prior 12-1 returns (13F, both known at `k(f, q)`); stock-level `MC_i` = Σ `Own_fi`·`MT_f` / `IO[ACT]`; PM1. 13F `SNAP`.
- **Construction:** score = PM1·(1 − 2·`rk(MC_i)`).
- **Variants:** (a) as above; (b) winners only; (c) `MC_i` level as a short signal. Expect (a).
- **Predictions:** momentum weaker and more crash-prone at high `MC_i`. Doubt it if not.
- **Closest known factor / old idea:** momentum; C4 (market-wide comomentum).
- **Priority:** C.

#### XS75 · `short_utilisation_proxy` — short interest against the shares that can be lent [2018-2023]
- **Thesis:** We have no lending data, but index and mutual funds supply most lendable shares. Short interest close to that supply means the constraint binds and the price is too high.
- **Origin:** Asquith, Pathak & Ritter (2005) (from memory).
- **Type · horizon:** risk/quality · 1-3 months
- **Inputs:** `sir` (2018 on); `IO[GIANT]` + `IO[MF]` (13F, ADV class). Slowest: 13F.
- **Construction:** `UT` = `sir`/(`IO[GIANT]` + `IO[MF]` + 0.02). Score = −`rk(UT)`·1[`rk(sir)` > 0.17].
- **Variants:** (a) as above; (b) `TotIO` as supply; (c) with N-PORT fund holdings as supply (2020 on). Expect (a).
- **Predictions:** negative, beyond `sir` itself. Doubt it if `UT` adds nothing to `sir`.
- **Closest known factor / old idea:** `dx_short_utilisation` (0.08, thin sample); OWC9, SH77.
- **Priority:** C.

#### XS76 · `institutions_sell_to_retail` — stock passing from funds to individuals
- **Thesis:** When institutional ownership falls while the retail share of trading rises, the buyers are individuals. Such transfers precede low returns.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** Δ`TotIO` over the latest quarter (13F `SNAP`); change in the retail-share proxy (SHC4: off-exchange share and small trade size, 63 sessions against the prior 63).
- **Construction:** score = `zs`(Δ`TotIO`)·(1 + `rk`(Δretail)) for Δ`TotIO` < 0; 0 otherwise.
- **Variants:** (a) as above; (b) ATS/OTC split (SH88) for 2022-2023; (c) breadth change in place of Δ`TotIO`. Expect (a).
- **Predictions:** negative. Doubt it if the retail term adds nothing.
- **Closest known factor / old idea:** OW19, OW30.
- **Priority:** C.

#### XS77 · `insider_trait_pre_earnings` — insiders with a record of trading well before releases
- **Thesis:** A few insiders have repeatedly traded in the right direction in the month before a release. Their next pre-release trade deserves weight.
- **Origin:** adapted from Cohen, Malloy & Pomorski (2012) (from memory); rebuild of `dx_insider_trait` (0.41).
- **Type · horizon:** event · weeks
- **Inputs:** owner-day events with `trans_date` in the 30 sessions before a past release `a` (true dates); outcome = sign × `EAR2`/`σ63`; `PES_o` = Σ outcomes/(*n* + 5) over the owner's past such trades at any firm (usable after each `a`+2). New events in `W(30)`.
- **Construction:** score = `HOLD(sign·LB·max(PES_o, 0), K, until a+2)`.
- **Variants:** (a) as above; (b) officers only; (c) firm-level trait (IN77) in place of the owner's. Expect (a).
- **Predictions:** positive. Doubt it if skill does not persist out of sample.
- **Closest known factor / old idea:** IN76, IN78.
- **Priority:** C.

#### XS78 · `dispersion_short_constraint` — disagreement where pessimists cannot short
- **Thesis:** When brokers' targets are far apart and shorting is constrained, the price reflects the optimists.
- **Origin:** Miller (1977); Diether, Malloy & Scherbina (2002) (from memory).
- **Type · horizon:** risk/quality · 1-3 months
- **Inputs:** target dispersion `DISP` (ANC3; at least 3 live targets); `CI` (fails with a 2-6 week lag; `sir` from 2018). Mostly half L.
- **Construction:** score = −max(`rk(DISP)`, 0)·max(`rk(CI)`, 0)·4.
- **Variants:** (a) as above; (b) `SHT` in place of `CI`; (c) rating-direction disagreement (ANC4). Expect (a).
- **Predictions:** negative in the joint tail only. Doubt it if dispersion alone does as well.
- **Closest known factor / old idea:** SH76 (disagreement from price); AN48.
- **Priority:** B.

---

## D. Information travelling along company links

*The link clusters pass returns along graphs. Here what travels is an event from another source: a surprise, a filing, an analyst change, an insider trade, a macro shock. Text-built graphs (`CUST`, `SUPP`, `COMP`, `TXT`) cover about 91% of half L and 42% of half S until the filing text is extended; the stored `customer` file alone covers only 57-89 suppliers a day. Industry neutralisation removes any signal that is common to a 2-digit SIC, so every block here uses links that cut across or within industries unevenly.*

#### XS79 · `customer_surprise_to_supplier` — a customer's surprise before the supplier reports
- **Thesis:** A major customer's earnings surprise is news about its suppliers' sales. Suppliers that have not yet reported drift toward it; the market reads it late because different analysts cover the two firms.
- **Origin:** Cohen & Frazzini (2008) for the link; Cheng & Eshleman (2014) and Madsen (2017) for surprises and reporting order (all from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `CUST` graph (weights = % of revenue where stated; filing `known`); customers' `SURP` at their `a`; the supplier's own `X` and `a`. About 450 suppliers with a text-based customer in half L; fewer in S.
- **Construction:** `CS_i[t]` = `PM(SURP_j·1[a_j ∈ (t−20, t]]; CUST)`. `U_i` = 1 if the supplier's release for the same calendar quarter is not yet known. Score = `CS_i`·(0.5 + `U_i`), held until the supplier's `a` or 20 sessions.
- **Variants:** (a) as above; (b) customers' `EAR2`/`σ63` in place of `SURP`; (c) fade at the supplier's own release the run-up that `CS` explains (over-weighting of an imprecise signal); (d) co-suppliers (`sib`) as a second-order source. Expect (a).
- **Predictions:** positive; about twice as strong for `U` = 1; stronger where the pair shares no broker. Doubt it if suppliers that already reported respond as much.
- **Closest known factor / old idea:** `rx_supply_cust_sprev1` (1.42), `rx_event_eps_tnic3k25_42` (0.23, text peers); LE1, EA74.
- **Priority:** A.

#### XS80 · `peer_surprise_invisible_links` — surprises of peers the press never pairs with the stock
- **Thesis:** Surprise spillover along product-market peers was weak in the old tests because obvious peers are priced at once. The spillover that remains should sit in peers that share a product market but are never mentioned together.
- **Origin:** new split of Ramnath (2002) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `TXT` or `TNIC` peers; `NEWS` co-mention edges (to drop visible pairs); peers' `SURP` with `a` in the last 10 sessions; own reporting state. `TNIC` is usable for year *y* from July *y*+1.
- **Construction:** `G_inv` = `TXT` edges not in `NEWS` and not in the same 3-digit SIC. Score = `PM(SURP; G_inv)`·(0.5 + `U_i`), held 10 sessions.
- **Variants:** (a) as above; (b) visible pairs (comparison); (c) technology peers from patent classes (alternative catalogue D8); (d) fundamental-similarity peers (`FUND`, style-peer surprise). Expect (a).
- **Predictions:** positive on invisible pairs, near zero on visible ones. Doubt it if both are flat.
- **Closest known factor / old idea:** `rx_event_comp_news` (1.17); LC69, EA74-EA76.
- **Priority:** B.

#### XS81 · `holder_linked_earnings` — the season as seen from the holders' books
- **Thesis:** A holder whose other positions have just reported badly is under pressure, and its positions often share an exposure the market has not yet named. Both point the same way for a stock that has yet to report.
- **Origin:** extends the old `rx_event_ea_own13f_pre` (0.67).
- **Type · horizon:** event · weeks
- **Inputs:** 13F books (`SNAP`); `SURP_j` of each holder's other positions with `a_j` in the last 20 sessions; own `W(10)`. All members.
- **Construction:** `HE_i` = the holder-pressure form (holdings catalogue S11) with `x_j` = `SURP_j`·1[reported in the last 20 sessions], holders in `ACT`. Score = `zs(HE_i)` in rows `W(10)`; 0 elsewhere.
- **Variants:** (a) as above; (b) concentrated holders only; (c) all days, not only before own release; (d) reversal form: −`zs(HE_i)` in rows 21-40 after the season peak. Expect (a).
- **Predictions:** positive into the release, and predicts own `SURP`. Doubt it if `HE` only repeats the industry's surprises (test with `sic2` peers removed from each book).
- **Closest known factor / old idea:** LC27, OW48.
- **Priority:** B.

#### XS82 · `linked_analyst_revisions` — analysts revise the customer; the supplier's analysts have not
- **Thesis:** Target and rating changes at a firm's customers, suppliers and news leaders carry information for the firm, and the analysts covering the two ends are different people.
- **Origin:** new; rests on Guan, Wong & Zhang (2015) on analysts following supply chains (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `ANET_10` of linked firms (`CUST`, `SUPP`, and the leaders of LC8); own `ANET_10`. Linked firms with analyst items: mostly large names.
- **Construction:** score = `zs(PM(ANET_10; CUST ∪ SUPP))` − 0.5·`zs`(own `ANET_10`).
- **Variants:** (a) as above; (b) `CUST` only; (c) leaders from the `NEWS` graph. Expect (b).
- **Predictions:** positive. Stronger where the two ends share no broker. Doubt it if own analyst flow already captures it.
- **Closest known factor / old idea:** `rx_event_pt_sic_21` (0.55); AN83-AN88.
- **Priority:** B.

#### XS83 · `bad_event_contagion_links` — impairments, restatements and failures at linked firms
- **Thesis:** A peer's impairment or restructuring signals weak demand in a shared market and spreads to product-market peers. A rival's own trouble (restatement, delisting notice, bankruptcy) is a competitive gain. Any bad event at a customer hurts its suppliers.
- **Origin:** adapted from Lang & Stulz (1992) and Gleason, Jenkins & Johnson (2008) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** 8-K items at linked firms by their `known`: demand-type `E_d` = {2.05, 2.06}; firm-type `E_f` = {1.03, 3.01, 4.02} and `late_filing`; graphs `TXT`, `COMP`, `CUST`. About 600 source events a year.
- **Construction:** for each source event, weight `ω` = |`z0`| of the source (capped at 3). Score = −`BOX(PM(ω·1[E_d]; TXT), 20)` + 0.5·`BOX(PM(ω·1[E_f]; COMP), 20)` − `BOX(PM(ω·1[E_d ∪ E_f]; CUST), 20)`.
- **Variants:** the three terms apart; out-of-industry `TXT` peers only; hold 40. Expect the customer term.
- **Predictions:** signs as written. Doubt the contagion reading if `TXT` peers rise after `E_d`.
- **Closest known factor / old idea:** LE22, LE37, FS71; `rx_comp_bad_leadlag_1d` (1.40, from returns).
- **Priority:** B.

#### XS84 · `insider_sentiment_along_links` — insiders buying at a firm's customers and partners
- **Thesis:** Insiders at a customer or partner see demand along the chain before it is reported. Their net buying is early news for the linked firm.
- **Origin:** adapted from Alldredge & Cicero (2015) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `INET_63` of linked firms (Form 4 `known`); `CUST`, `SUPP`, `PART`, `TXT`; own `INET_63`; the `sic2` insider sentiment (INC7) as the benchmark.
- **Construction:** score = `zs(PM(INET_63; CUST ∪ SUPP ∪ PART))` − `zs`(INC7).
- **Variants:** (a) as above; (b) `TXT` out-of-industry peers; (c) purchases only. Expect (c).
- **Predictions:** positive beyond the industry measure. Doubt it if the industry measure subsumes it.
- **Closest known factor / old idea:** IN89, IN90 (same idea on `sic2`).
- **Priority:** B.

#### XS85 · `customer_short_flow_lead` — abnormal shorting of a customer
- **Thesis:** Short sellers attack the firm where the problem is visible. If the problem is demand, the customer's suppliers share it and are shorted later.
- **Origin:** new; the old `dx_peer_short_flow` (−0.11) used unspecific text peers at 1-3 months.
- **Type · horizon:** drift · weeks
- **Inputs:** idiosyncratic short flow of customers (SH35) averaged over 5 sessions; `CUST`.
- **Construction:** score = −`zs(PM(M_5(idio flow); CUST))`.
- **Variants:** (a) as above; (b) sole-source suppliers of the firm instead (LE9 direction); (c) 21 sessions. Expect (a).
- **Predictions:** negative for suppliers of heavily shorted customers, over 1-2 weeks. Doubt it given the old result; a flat result closes the idea.
- **Closest known factor / old idea:** SH37, LE6.
- **Priority:** C.

#### XS86 · `hard_news_propagation_by_graph` — which links carry dated news, and how fast
- **Thesis:** News spreads at different speeds along different links: at once between co-mentioned firms, over days along supply chains, over weeks between text peers nobody pairs. Passing only *dated* events (not all returns) shows where the slow part is.
- **Origin:** new; rests on Menzly & Ozbas (2010) and Scherbina & Schlusche (2015) (from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** source moves `s_j[k]` = `z_j[k]`·`INFO_H_j[k]`; graphs `NEWS`, `CUST`, `SUPP`, `TXT`, `OWN`; own `z`.
- **Construction:** `P_G[t]` = Σ_{l=1..5} 0.7^(l−1)·`PM(s[t−l]; G)`. Score = Σ_G `c_G`·`zs(P_G)` − 0.3·`zs`(own 5-session `ZC`), with `c` = (0.5, 1, 1, 1, 0.5) for (`NEWS`, `CUST`, `SUPP`, `TXT`, `OWN`).
- **Variants:** (a) as above; (b) each graph alone; (c) source events split into earnings days and other hard-information days (scheduled news should propagate faster); (d) all source returns (the price-only benchmark). Expect (a); in (c), non-earnings events.
- **Predictions:** positive; slower graphs carry more per unit. Doubt it if (d) equals (a).
- **Closest known factor / old idea:** `rx_event_shock_newsbz_1` (0.54); NW77, LE5, LE79.
- **Priority:** B.

#### XS87 · `takeover_hazard_composite` — who is likely to be bid for
- **Thesis:** No single source predicts bids well. Together they do better: recent bids for close peers, a live activist or corporate toehold, strategic-alternatives wording, takeover chatter, and a balance sheet a buyer would want.
- **Origin:** adapted from Palepu (1986) and Cremers, Nair & John (2009) (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs (each as `rk`):** (1) share of `TXT`/`TNIC` peers with a new target spell in the last 126 sessions; (2) a live 13D with `flag_sale` or `flag_strategic`, or an activist below 5% in 13F (OW80); (3) strategic-alternatives phrase in the latest filing (FT57); (4) takeover chatter (NW44); (5) a corporate 13D/G filer linked to the firm in `CUST`, `SUPP`, `COMP` or `TXT` (XS95); (6) −ln `mcap`, cash/assets, −enterprise value/sales within `sic2`. Slowest: annual text and 13F.
- **Construction:** score = mean of available `rk`s for non-`pDEAL` names. Fitted form: logistic regression of "new target spell in the next 126 sessions" on the components, expanding window from 2008, refit yearly.
- **Variants:** (a) equal weights; (b) fitted; (c) without fundamentals. Expect (a).
- **Predictions:** positive, mostly through bid premia (a skewed payoff). Doubt it if the score predicts bids but not returns.
- **Closest known factor / old idea:** `dx_rival_deal_spillover` (0.14), `dx_activism_threat` (0.28); NW47.
- **Priority:** B.

#### XS88 · `fresh_link_from_8k_and_news` — a counterparty named months before the 10-K
- **Thesis:** A material-agreement 8-K and its news article name the other party at once; the 10-K-based link graphs learn of it up to a year later. The named counterparty reacts little on the day and catches up.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `8k_1.01` by firm A at *k*; a Benzinga article in the R-windows *k* … *k*+1 tagging A and exactly one other member B that is not already a link of A; `z0_A`; market caps. Perhaps a few hundred pairs a year.
- **Construction:** for B: score = `HOLD(z0_A·mcap_A/(mcap_A + mcap_B), k+2, 10)`. The pair also enters the `PART` graph from *k*+2 for 15 months (an input to the link catalogues).
- **Variants:** (a) as above; (b) articles in the `contracts` channel only; (c) for A: the same with B's reaction. Expect (a).
- **Predictions:** positive for the non-filing party when the filer is the larger one. Doubt it if B has fully reacted on the day.
- **Closest known factor / old idea:** LE17, LE19, NW81.
- **Priority:** C.

#### XS89 · `dod_award_to_suppliers` — a prime contractor's award and its suppliers [2012-2021]
- **Thesis:** A large award to a prime is future orders for its suppliers, who are not named in the announcement.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** award surprise of the awardee (AL70; announced 17:00, `known` next session); suppliers = firms naming the awardee as a customer (`CUST`). A few dozen supplier names.
- **Construction:** score = `BOX(PM(award surprise; CUST), 40)`.
- **Variants:** (a) as above; (b) new awards only, no modifications; (c) hold 20. Expect (b).
- **Predictions:** positive. Doubt it if suppliers already move with the prime on the day.
- **Closest known factor / old idea:** AL70, AL79.
- **Priority:** C. Thin and ends in 2021.

#### XS90 · `macro_shock_one_link_down` — the customers' macro exposure, not yet the supplier's
- **Thesis:** A supplier to oil producers, homebuilders or airlines carries their macro exposure in its order book before it shows in its own return beta. After a factor move it reacts late.
- **Origin:** new; extends Menzly & Ozbas (2010).
- **Type · horizon:** drift · weeks
- **Inputs:** `β_j^F` of each customer (bars and ETF closes to *t*−1); `CUST`; factor returns over the last 5 and 21 sessions (closes to *t*−1); own `β_i^F`.
- **Construction:** `Bc_i^F` = `PM(β^F; CUST)` − `β_i^F`. Score = Σ_F `Bc_i^F`·(return of *F* over the last 10 sessions)/(std of that return), *F* ∈ {`OIL`, `DUR`, `CRD`, `USD`}.
- **Variants:** (a) as above; (b) `OIL` and `DUR` only; (c) 21-session factor return. Expect (b).
- **Predictions:** positive. Stronger after large factor moves and for small suppliers. Doubt it if own beta already absorbs the customers' exposure.
- **Closest known factor / old idea:** MA5, MA57, LE75.
- **Priority:** B.

#### XS91 · `holder_book_macro_loss` — macro losses in the holders' books reach unrelated stocks
- **Thesis:** When rates or oil move, funds whose books are exposed lose and trim everything, including holdings with no exposure of their own. Those holdings fall late and recover.
- **Origin:** new; a holder-pressure idea with a macro trigger.
- **Type · horizon:** reversal · weeks
- **Inputs:** 13F books (`SNAP`); `β_j^F` of every position; factor returns to *t*−1; own `β_i^F`.
- **Construction:** book beta `Bf^F` = Σ_j `W_fj`·`β_j^F` (leave *i* out); `L_i` = Σ_F [Σ_f `Own_fi`·`Bf^F` / Σ_f `Own_fi`]·(5-session return of *F*) − Σ_F `β_i^F`·(the same return). Score = +`zs(L_i)` in rows 1-3 after the window, then −`zs(L_i)` in rows 6-20.
- **Variants:** (a) both phases; (b) rebound phase only; (c) hedge-fund holders, in stress states (MAC5, MAC6) only. Expect (c).
- **Predictions:** late fall then recovery; larger in stress. Doubt it if `L_i` has no lagged effect once own beta is removed.
- **Closest known factor / old idea:** `dx_own_press_stress` (1.40); LC40, OW46.
- **Priority:** B.

#### XS92 · `geo_segment_overnight_gap` — where the firm sells, and what those markets did overnight [ON-t] [old top-1,000]
- **Thesis:** Country ETFs open in New York having absorbed the Asian and European sessions. A firm's sales-weighted foreign gap is news for it, and its own opening move absorbs only part.
- **Origin:** the 15:30-honest form of the old `dx_geo_segment_mom` (2.01), proposed by the macro agent (MA16 with real exposures).
- **Type · horizon:** drift · days
- **Inputs:** revenue shares `w_ic` from the `Geographical` axis of the latest 10-K (`known`; members mapped by a fixed table: Japan → EWJ, China → FXI, Brazil → EWZ, Germany → EWG, Europe/EMEA/other developed → EFA, emerging/Asia-Pacific/other → EEM; US and unmapped members → 0); ETF and SPY opens of *t* and closes of *t*−1; own `r_on[t]`. 590-930 companies a year.
- **Construction:** `GG_i[t]` = Σ_c `w_ic`·(`r_on^c[t]` − `r_on^SPY[t]`). `b` = pooled trailing slope of `ar_on_i` on `GG_i`. Score = `b`·`GG_i[t]` − `ar_on_i[t]`·1[|`GG`| above its 80th percentile], standardised.
- **Variants:** (a) `zs(GG_i[t])` alone; (b) as above (the unfilled part); (c) with the previous session's ETF close-to-close return (lagged one session). Expect (a).
- **Predictions:** positive over the next 1-3 sessions, for firms with foreign share above 30%. Doubt it if the stock's own open has absorbed it all.
- **Closest known factor / old idea:** `dx_geo_segment_mom`; MA16, MA67.
- **Priority:** A.

#### XS93 · `geo_segment_slow_and_reported` — regional markets against reported regional sales [old top-1,000]
- **Thesis:** Over months, the markets where a firm sells lead its reported regional growth. Where regional equity markets have risen and the firm's last reported growth there was weak, improvement is coming and is not yet in the price.
- **Origin:** `dx_geo_segment_mom` (2.01 best, 1.28 median) crossed with reported segment growth (FS19).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `w_ic` (as XS92); country ETF returns over 63 sessions to *t*−1, net of SPY; year-on-year regional revenue growth from the latest 10-K or 10-Q (`known`).
- **Construction:** `GM_i` = Σ_c `w_ic`·(63-session ETF return − SPY's). `RG_i` = Σ_c `w_ic`·(regional growth − total growth). Score = `zs(GM_i)` − 0.5·`zs(RG_i)`·1[sign(`GM`) ≠ sign(`RG`)].
- **Variants:** (a) `zs(GM)`; (b) as above; (c) 126 sessions. Expect (a).
- **Predictions:** positive; markets lead reported sales. Doubt it if `GM` only repeats the stock's own momentum.
- **Closest known factor / old idea:** `dx_geo_segment_mom`; FS18-FS20.
- **Priority:** A.

#### XS94 · `links_without_shared_analyst` — does shared coverage carry all link momentum
- **Thesis:** One paper claims that momentum along customer, industry and technology links is all momentum between stocks sharing an analyst. If so, links without a shared broker carry nothing; if information needs a carrier, they should lag *more*.
- **Origin:** Ali & Hirshleifer (2020) (checked by the links agent).
- **Type · horizon:** drift · weeks
- **Inputs:** co-coverage graph `COCOV`: pairs with at least one common broker key in the trailing 252 sessions (weight = number of common brokers; approximate keys); `CUST`, `TXT`; 21-session `CAR` of peers. Mostly half L.
- **Construction:** `A` = `PM(CAR_21; (CUST ∪ TXT) ∩ COCOV)`; `B` = `PM(CAR_21; (CUST ∪ TXT) \ COCOV)`; `C` = `PM(CAR_21; COCOV \ (CUST ∪ TXT))`. Score = `zs(B)`.
- **Variants:** `A`, `B`, `C` as three series; 5-session `CAR`. Expect `B` at 21 sessions if a carrier is needed, `C` if the paper is right.
- **Predictions:** written both ways: `B` > `A` (slow where no analyst links the pair) against `C` ≥ `A` > `B` ≈ 0 (shared coverage is the channel). Either result is informative.
- **Closest known factor / old idea:** `dx_analyst_coaction_graph` (0.57); AN85, LE45.
- **Priority:** B.

#### XS95 · `corporate_toehold_linked` — a 5% stake held by a customer, supplier or rival
- **Thesis:** A corporation (not a fund) that files a 13D or 13G on a firm it trades with or competes with is far likelier to bid than a financial holder.
- **Origin:** new; rests on Betton, Eckbo & Thorburn (2009) on toeholds (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** first 13D/13G filings whose filer is itself one of our companies or has `person_types` CO and is not an adviser (OW74), `known` = `s`; a link between filer and subject in `CUST`, `SUPP`, `COMP`, `PART` or `TXT`. A few dozen a year.
- **Construction:** score = `HOLD(1 + rk(percent) + 1[13D], s, 252)` for linked filers; unlinked corporate filers 0.5.
- **Variants:** (a) as above; (b) 13D only; (c) increases in an existing corporate stake. Expect (a).
- **Predictions:** positive, skewed. Doubt it if linked and unlinked corporate stakes do the same.
- **Closest known factor / old idea:** OW74.
- **Priority:** C.

#### XS96 · `topic_words_spreading` — demand and pricing language at linked firms
- **Thesis:** When a firm's customers and rivals start writing about soft demand, pricing pressure or shortages, the firm's own next report will say the same.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** change in demand-softness, pricing and supply-constraint word rates in linked firms' latest 10-Q/10-K (FT50, FT51, FT54; filing `known`); `CUST`, `COMP`; the firm's own latest filing date. Text coverage: 91% L, 42% S.
- **Construction:** `TW_i` = `PM`(Δ softness rate; `CUST` ∪ `COMP`) over linked filings known after the firm's own latest filing. Score = −`zs(TW_i)`, held until the firm's next periodic filing.
- **Variants:** (a) softness; (b) pricing pressure; (c) supply constraints for `SUPP` links (sign reversed: a supplier's shortage is the firm's cost). Expect (a).
- **Predictions:** negative for firms whose neighbours turned cautious. Doubt it if the firm's own text already moved.
- **Closest known factor / old idea:** FT51; LE48.
- **Priority:** C.

#### XS97 · `linked_fundamentals_nowcast` — customers' spending as the supplier's next revenue
- **Thesis:** Customers' cost of goods, inventory build and capex are the suppliers' sales. They are reported weeks before many suppliers report.
- **Origin:** adapted from Cohen & Frazzini (2008); the statement inputs are new.
- **Type · horizon:** event · weeks
- **Inputs:** year-on-year growth of customers' `cogs_q`, `inventory` and `capex_q` (10-Q `avail`); `CUST` weights; the supplier's `X`, `a`.
- **Construction:** `NC_i` = `PM`(mean of the three growth rates, each as `zs` within `sic2` of the customer; `CUST`), using customer filings available after the supplier's last release. Score = `zs(NC_i)` from the first such filing to the supplier's `a`.
- **Variants:** (a) as above; (b) capex only, for capital-goods suppliers (SIC 35-38); (c) rivals' operating-margin surprise `PM`(FC2; `COMP`) as a negative warning. Expect (a).
- **Predictions:** positive; predicts the supplier's `revenue_sue`. Doubt it if not.
- **Closest known factor / old idea:** FC82, FC87, LE8.
- **Priority:** B.

#### XS98 · `short_interest_along_holder_links` — shorts building across a holder's book [2018-2023]
- **Thesis:** When short interest rises across a fund's positions, the fund's book is being targeted or hedged against; its other holdings feel the selling.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `u_j` of each position (short-interest `known`); 13F books (`SNAP`).
- **Construction:** `HS_i` = the holder-pressure form with `x_j` = `u_j`. Score = −`zs(HS_i)`, net of own `u_i`.
- **Variants:** (a) as above; (b) concentrated holders; (c) daily flow `M_10(a)` in place of `u`. Expect (a).
- **Predictions:** negative. Doubt it if own short interest explains it.
- **Closest known factor / old idea:** LC28.
- **Priority:** C.

#### XS99 · `insider_buying_after_fire_sale` — insiders confirm a forced fall
- **Thesis:** After a fall that a holder's distress explains, an insider purchase says the fall was not about the firm.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** fire-sale flags (LC29, LC31: 13F `SNAP` and returns); `EV_BUY` in the 21 sessions after the flag.
- **Construction:** score = (LC31 signal)·(1 + 1[`IB_21` ≥ 1]) + `DEC(LB, 40)` for buys inside the flagged window.
- **Variants:** (a) as above; (b) buys only where flagged; (c) abnormal selling inside the window as a veto. Expect (a).
- **Predictions:** rebounds larger and surer with insider buying. Doubt it if the insider term is flat.
- **Closest known factor / old idea:** LC31, IN10.
- **Priority:** B.

#### XS100 · `stale_analysts_after_macro_move` — a factor moved and the targets have not
- **Thesis:** After a large move in oil, the yield curve or credit, exposed firms' targets must change. Where no broker has yet published, the revision is still to come and the price waits for it.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** factor returns over 21 sessions to *t*−1; `β_i^F`; sessions since the last analyst item (ANC5); `NCOV` ≥ 2.
- **Construction:** `E_i` = Σ_F `β_i^F`·(21-session return of *F*)/(its std), for factors whose 21-session move exceeds 1.5 std. Score = `zs(E_i)`·1[no analyst item since the move began]; 0.3·`zs(E_i)` otherwise.
- **Variants:** (a) as above; (b) banks and the 10y−2y slope only; (c) energy and oil only. Expect (a).
- **Predictions:** positive; larger where analysts are stale. Doubt it if staleness does not matter.
- **Closest known factor / old idea:** MA1, MA5, MA56; AN41 (pending revision).
- **Priority:** B.

#### XS101 · `segment_weighted_industry_lag` — complicated firms, with reported segment weights [old top-1,000]
- **Thesis:** A firm in several industries is priced late because nobody sums the parts. Reported segment revenue gives the weights directly.
- **Origin:** Cohen & Lou (2012) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `BusinessSegments` revenue shares (first reported, 10-K `known`); a fixed keyword table from segment member names to 2-digit SIC, written in advance from SIC titles (unmapped segments dropped; keep firms with at least 60% of revenue mapped to 2 or more industries); returns of single-industry members by `sic2`. Perhaps 200-400 firms.
- **Construction:** `PC_i` = Σ_s share_s·(21-session return of industry(s), excluding *i*). Score = `zs(PC_i)` − `zs`(own 21-session return).
- **Variants:** (a) as above; (b) `PC_i` alone; (c) the text-based weights of LE51 as the comparison. Expect (b).
- **Predictions:** positive at one month. Doubt it if (c) does as well with no segment data.
- **Closest known factor / old idea:** `rx_sim_pc_other126` (0.81); LE51, FS13.
- **Priority:** C. The keyword map is crude; a language-model map is the proper build (open questions).


---

## E. Forced flows against information

*A price move explained by someone who had to trade should revert; one explained by information should not. These blocks size the forced trade with one source (passive ownership, short positions, fund calendars) and date it with another (index events, offerings, deals, dividends).*

#### XS102 · `sp500_change_x_passive_demand` — index additions scaled by what index funds must buy
- **Thesis:** The price effect of an S&P 500 change depends on how many shares index funds must trade against the stock's liquidity. Passive ownership of the stock before the event, set against the ownership typical of members, measures the shortfall.
- **Origin:** adapted from Shleifer (1986) and Greenwood & Sammon (2022, working paper) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `events_sp500` (`known` = session after the announcement; 30-60 rows a year; 91% with a citation date); `PASS_i` and the median `PASS` of the 100 largest members (13F `SNAP`); `mcap`, `dv63`. Trade timing: `last_before`, never `trade_day` (hindsight).
- **Construction:** `PD_i` = (median `PASS` of large members − `PASS_i`)·`mcap_i`/`dv63_i` (days of volume to buy; sign reversed for deletions, using `PASS_i` itself). Adds: `HOLD(+rk(PD), known, to last_before)`, then `HOLD(−rk(PD), last_before+1, 10)`. Deletes not in a deal spell: the mirror.
- **Variants:** (a) as above; (b) unscaled (FL85, FL86); (c) deletes only. Expect (a).
- **Predictions:** run-up and give-back both rise with `PD`; the delete rebound is the larger leg. Doubt it if scaling adds nothing. Sample is small (about 25 usable adds a year).
- **Closest known factor / old idea:** FL85, FL86; `dx_sp500_queue` (−0.22, a different idea).
- **Priority:** B.

#### XS103 · `russell_recon_x_passive_demand` — reconstitution movers, by liquidity and passive weight
- **Thesis:** A stock moving from the Russell 2000 to the 1000 is sold by 2000-trackers, whose weight in it was large, and barely bought by 1000-trackers. The pressure scales with passive ownership over liquidity.
- **Origin:** Chang, Hong & Liskovich (2015) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `events_russell` calendar (`rank_day`, `preliminary`, `effective`; 2017-2021 dates unverified); market-cap rank on `rank_day` among our companies as a proxy for the 1000 line (FL87; there is no membership list, so only this boundary is usable); `PASS`, `dv63`.
- **Construction:** `m_i` = FL87's signed distance to the line (positive = moving up into the 1000) for names within ±10% of the cut-off. Score = −`m_i`·`rk(PASS·mcap/dv63)` from `rank_day`+1 to `effective`; the opposite sign for 10 sessions after.
- **Variants:** (a) as above; (b) from `preliminary`+1 only; (c) unscaled. Expect (b).
- **Predictions:** movers up under-perform into the effective date and recover; movers down the reverse. Doubt it if the proxy line is too noisy to sort (check against the known 2022-2023 lists by hand, not in the backtest).
- **Closest known factor / old idea:** FL87, FL88, PM70.
- **Priority:** C. One event a year, proxied membership.

#### XS104 · `share_count_rebalance_flow` — index funds follow the share count each quarter
- **Thesis:** Index providers update share counts quarterly. A firm that issued shares is bought by index funds at the rebalance; one that bought back is sold. The trade is known in advance from the firm's own filings and the stock's passive ownership.
- **Origin:** rebuild of the old `dx_index_share_rebal` (0.46).
- **Type · horizon:** event · weeks
- **Inputs:** change in split-adjusted cover-page shares between the two latest filings (`avail`); `PASS` (13F); `dv63`; rebalance date `R` = third Friday of March, June, September, December.
- **Construction:** `F_i` = (Δshares/shares)·`PASS_i`·`mcap_i`/`dv63_i`, for |Δshares/shares| between 0.5% and 5%, using filings available by `R`−6. Score = +`zs(F)` in rows `R`−5 … `R`−1; −`zs(F)` in rows `R` … `R`+4.
- **Variants:** (a) both legs; (b) post leg only; (c) issuers only. Expect (a).
- **Predictions:** issuers rise into the rebalance and give back; repurchasers the reverse. Doubt it if the pre leg is flat (then the flow is spread out or pre-traded).
- **Closest known factor / old idea:** FS30, FS31, FLC11.
- **Priority:** B.

#### XS105 · `offering_arb_short_reversal` — the shorting at an offering is a hedge
- **Thesis:** Convertible buyers short the stock to hedge, and allocations in equity offerings are shorted against. That selling carries no view; the pressure it causes reverses.
- **Origin:** adapted from Choi, Getmansky & Tookes (2009) and Henry & Koski (2010) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** offerings at `t0` (`offering` events; convertibles flagged by FL19's item pattern); abnormal short turnover `asto` and the exempt share `xs` on `t0` and `t0`+1 (known `t0`+2); `z0`.
- **Construction:** `H` = `rk`(mean `asto`) + `rk`(Δ`xs`). Score = `HOLD(−min(z0, 0)·(0.5 + max(H, 0)), t0+2, 10)`.
- **Variants:** (a) convertibles only; (b) all offerings; (c) shorting in the 5 sessions *before* pricing as the weight. Expect (a).
- **Predictions:** rebound rises with the hedging footprint. Doubt it if high-`H` offerings keep falling (then the shorts were informed).
- **Closest known factor / old idea:** `dx_secondary_supply_recovery` (−0.06, no flow data); FL19, NW48, SH34.
- **Priority:** B.

#### XS106 · `acquirer_arb_pressure_release` — merger-arbitrage shorts in the acquirer
- **Thesis:** In a stock-financed deal arbitrageurs short the acquirer until closing. The size of that short is visible in flow and positions; it comes off at completion.
- **Origin:** Mitchell, Pulvino & Stafford (2004) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** acquirer spells (FLC2) and their end (`8k_2.01` or the target's Form 25); build in `PSI` (2012 on) or `sir` (2018 on) from spell start to end.
- **Construction:** `Bld` = change in `rk(PSI)` over the spell. Score = `HOLD(+max(Bld, 0), completion, 15)`; on a termination (FL70): `HOLD(+0.5·max(Bld, 0), termination, 10)`.
- **Variants:** (a) as above; (b) unscaled (FL61); (c) during the spell: −`max(Bld, 0)` while it is still rising. Expect (a).
- **Predictions:** post-completion rebound rises with the build. Doubt it if the build does not sort FL61.
- **Closest known factor / old idea:** FL61, FL66.
- **Priority:** B.

#### XS107 · `lockup_supply_who_holds` — how much stock unlocks, and whether it was sold
- **Thesis:** The fall around a lock-up expiry depends on how much pre-IPO holders own and whether they are funds that must exit. After the expiry, Form 4s show whether they sold; if they did not and shorts had piled in, the stock rebounds.
- **Origin:** Field & Hanka (2001); Brav & Gompers (2003) (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** `lockup_expiry` events (date `Xl`; the parsed length is public once the prospectus is); Form 3 holdings of officers, directors and 10% owners at the IPO (`insider_holdings`) over `shares_out` → `LK`; 1[an entity 10% owner]; mean `a` over `Xl`−10 … `Xl`−1; `EV_SELL` by `BLOCK` owners after `Xl`. Perhaps 30-60 events a year on members.
- **Construction:** rows `Xl`−10 … `Xl`: −`rk(LK)`·(1 + 1[entity owner]). Rows `Xl`+6 … `Xl`+25: +`rk(pre a)`·1[no `BLOCK` sale known by `Xl`+5] − 1[`BLOCK` sale known].
- **Variants:** (a) both phases; (b) pre phase; (c) post phase. Expect (b).
- **Predictions:** pre-expiry fall rises with `LK`; unsold expiries rebound. Doubt it if `LK` does not sort FL78.
- **Closest known factor / old idea:** FL78, FL79, SH81, IN38, IN39.
- **Priority:** C. Few events.

#### XS108 · `big_dividend_short_cover` — shorts step aside for a large dividend
- **Thesis:** A short seller owes the dividend. Before a special or unusually large payment in a heavily shorted stock, covering lifts the price; shorts return after the ex-date.
- **Origin:** rebuild of the old `dx_short_exdiv_cover` (−0.18), restricted to where the cost is material.
- **Type · horizon:** event · days
- **Inputs:** declared dividends (first session after `declaration_date`; 92-100% from 2013) with amount/price ≥ 1.5%; `SHT`, `CI`.
- **Construction:** score = +max(`SHT`, 0)·(amount/price) from the declaration's `known` to ex−1; −the same for 5 sessions from the ex-date.
- **Variants:** (a) as above; (b) pre leg only; (c) with `a` falling into the ex-date as confirmation. Expect (b).
- **Predictions:** small positive pre-ex, negative after. Doubt it given the old result; a flat test closes the idea.
- **Closest known factor / old idea:** SH83, FL92.
- **Priority:** C.

#### XS109 · `etf_flow_day_no_own_news` — moved with the basket, on a basket day, with no news
- **Thesis:** On a day of abnormal ETF volume, stocks with high passive ownership and thin liquidity are pushed further than their beta implies. With no news of their own, the excess reverts.
- **Origin:** Ben-David, Franzoni & Moussawi (2018) (from memory); extends the old basket-footprint ideas.
- **Type · horizon:** reversal · days
- **Inputs:** the stock's mapped sector or industry ETF (by return correlation, as in the macro catalogue), its volume shock and return on *t*−1 (closes lagged one session); `PASS`, `mcap`, `dv63`; `QUIET[t−1]`. From 2020, true ETF weights from N-PORT as a variant.
- **Construction:** `S` = 1[ETF `av` ≥ 2 on *t*−1]. `ex` = `ar_i[t−1]` − (`β_i`·ETF return − industry mean of the same). Score = −`ex`·`S`·`QUIET`·(0.5 + `rk(PASS·mcap/dv63)`)·1[sign(`ex`) = sign(ETF return)].
- **Variants:** (a) as above; (b) without the news gate; (c) SPY and IWM volume shocks for all stocks. Expect (a).
- **Predictions:** positive; larger for high passive share over liquidity. Doubt it if the gate or the scaling adds nothing to MA62.
- **Closest known factor / old idea:** `dx_footprint_rev` (0.84), `dx_basket_footprint_rev` (0.66); MA62, PA77, PS77.
- **Priority:** B.

#### XS110 · `hf_pressure_in_funding_stress` — levered holders' pressure when funding tightens
- **Thesis:** Holder-pressure reversals come from forced selling. Forced selling is strongest when the holders are levered hedge funds and funding conditions are worsening.
- **Origin:** Brunnermeier & Pedersen (2009); rebuild of `dx_own_press_stress` (1.40) and `dx_hf_crowding_unwind` (1.22).
- **Type · horizon:** reversal · weeks
- **Inputs:** `HP_i[HF, leverage-weighted, 21]` (OW46; 13F `SNAP`, ADV class); crowding (OWC5); market-wide stress `S_t` = mean of z-scores of the 21-session change in `BAA10Y`, the VIX level against its year, and VIX/VIX3M (all closes to *t*−1); the first-print NFCI as a variant.
- **Construction:** score = (OW46 signal)·(1 + max(`S_t`, 0)) − `rk`(OWC5)·max(`S_t` − 1, 0).
- **Variants:** (a) as above; (b) pressure term only; (c) crowding term only; (d) the rebound: +`rk`(OWC5) for 20 sessions after `S_t` falls back below 0.5. Expect (a).
- **Predictions:** the pressure signal pays more in stress; crowded names fall while stress rises and recover after. Doubt it if the stress scaling is flat.
- **Closest known factor / old idea:** OW46, LC40, LCc18.
- **Priority:** A.

#### XS111 · `shorted_names_macro_trend_break` — shorts built on a macro trend that has just broken
- **Thesis:** Some stocks are shorted because of a macro trend (falling oil, rising rates). When the trend breaks, those shorts cover at once and the stock overshoots its beta.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `SHT`; `β_i^F`; trend-break flag of factor *F* (MA13: a 5-session move against the 126-session trend of more than 2 std; closes to *t*−1).
- **Construction:** `brk_F` = sign of the break. Score = Σ_F max(`SHT`, 0)·`β_i^F`·`brk_F`·1[`β_i^F`·`brk_F` > 0], held 10 sessions from the flag.
- **Variants:** (a) as above; (b) `OIL` and `DUR` only; (c) with `dtc` as a second weight (2018 on). Expect (a).
- **Predictions:** positive beyond the stock's own beta response. Doubt it if shorted and unshorted exposed names respond alike.
- **Closest known factor / old idea:** MA13, SH72.
- **Priority:** C.

#### XS112 · `good_news_in_shorted_stock` — covering after unscheduled good news
- **Thesis:** After unexpected good news in a heavily shorted, hard-to-cover stock, shorts need days to buy back: a short continuation, then a partial give-back.
- **Origin:** new; the unscheduled-news cousin of XS20.
- **Type · horizon:** event · days
- **Inputs:** days *k* with `INFO_H[k]`, not `eREL2`, `z[k]` ≥ 1.5; `SHT`, `dtc` (2018 on) or `PSI` over volume; `CI`.
- **Construction:** `W` = max(`SHT`, 0)·(1 + `rk(dtc)`). Score = `HOLD(+z[k]·W, k+1, 3)` − `HOLD(0.5·z[k]·W, k+6, 15)`.
- **Variants:** (a) both legs; (b) first leg; (c) with `a[k]` < 0 (shorts already covering on the day) as a gate. Expect (b).
- **Predictions:** 3-session continuation rising with `W`; later give-back. Doubt it if shorted names show no extra continuation.
- **Closest known factor / old idea:** SH75, PS48.
- **Priority:** B.

#### XS113 · `tax_loss_by_owner` — year-end selling of losers, by who owns them
- **Thesis:** Individuals sell losers for tax reasons in December; many mutual funds do it before their 31 October year end. The rebound follows each group's deadline.
- **Origin:** Roll (1983); Gibson, Safieddine & Titman (2000) (from memory); rebuild of `dx_tax_loss_owner_calendar` (0.23).
- **Type · horizon:** reversal · weeks
- **Inputs:** year-to-date `CAR` (bars); `TotIO`, `IO[MF]` (13F `SNAP`).
- **Construction:** `Ls` = max(−year-to-date return − 0.15, 0). December rows to the 24th: −`Ls`·(0.5 − `rk(TotIO)`). Last three sessions of December to 15 January: +`Ls`·(0.5 − `rk(TotIO)`). October rows: −`Ls`·`rk(IO[MF])`; first ten sessions of November: +`Ls`·`rk(IO[MF])`.
- **Variants:** the retail legs; the fund legs; both. Expect the January rebound leg.
- **Predictions:** signs as written; stronger in half S and after down years. Doubt it if ownership does not sort the calendar effect.
- **Closest known factor / old idea:** PS74, PM65.
- **Priority:** C.

#### XS114 · `window_dressing_by_fund_ownership` — quarter-end marking-up where funds have the motive
- **Thesis:** Funds push up their largest holdings on the last day of a quarter; the gain is lost in the first days of the next.
- **Origin:** Carhart, Kaniel, Musto & Reed (2002) (from memory); rebuild of `dx_qend_window_dressing` (0.69).
- **Type · horizon:** reversal · days
- **Inputs:** `ar` on the last two sessions of the quarter; `IO[MF]` and the share held as top-10 positions of concentrated filers (13F `SNAP`); `dv63`.
- **Construction:** `Mk` = `rk(IO[MF])` + `rk`(top-10 share/`dv63`). Score in the first 5 sessions of the quarter = −`CAR`(last 2 sessions)·(0.5 + max(`Mk`, 0)).
- **Variants:** (a) as above; (b) year-ends only; (c) from 2020, month-ends weighted by the share of holders whose fiscal quarter ends then (N-PORT). Expect (a).
- **Predictions:** positive; stronger at year-end and in illiquid names. Doubt it if `Mk` does not sort PS66.
- **Closest known factor / old idea:** PS66, PS67, PM66, OW93.
- **Priority:** B.

#### XS115 · `paydate_reinvestment_flow` — dividend cash reinvested across the index
- **Thesis:** On days when a large amount of dividends is paid, index and mutual funds reinvest the cash across their whole portfolios. Stocks they hold most, relative to liquidity, get the buying.
- **Origin:** Hartzmark & Solomon (2022, working paper) (from memory).
- **Type · horizon:** event · days
- **Inputs:** aggregate dividend dollars by `pay_date` across all payers (shares × amount; each known from its declaration); `PASS` + `IO[MF]`; `dv63`.
- **Construction:** `AG[d]` = aggregate pay-date dollars on session *d*, as a percentile of the trailing year. On rows *t* with `AG[t+1]` ≥ 0.9 (enter the close before): score = `rk((PASS + IO[MF])·mcap/dv63)`; the opposite on row *t*+2.
- **Variants:** (a) as above; (b) excluding the payers themselves; (c) top 5% days only. Expect (b).
- **Predictions:** small positive on the pay day, reversed after. Doubt it if there is no cross-sectional sort (the published effect is mostly market-wide).
- **Closest known factor / old idea:** FL93, MA38.
- **Priority:** C.

#### XS116 · `spinoff_child_forced_selling` — a spun-off stock that the parent's holders must sell
- **Thesis:** Index funds and many institutions receive spin-off shares they cannot keep. The more of the parent they held, and the smaller the child, the deeper the early selling and the larger the recovery.
- **Origin:** Cusatis, Miles & Woolridge (1993) (from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `spinoff_listing` events and the parent link (FL81, FL83; a heuristic); parent's `PASS` and `TotIO` (13F before the spin); child and parent `mcap`. 9-20 events a year; the child is a member only after a monthly rebuild.
- **Construction:** `Fs` = parent `PASS`·`rk`(parent `mcap`/child `mcap`). Score = `HOLD(+Fs, first_date + 15 sessions, 100)` once the child is a member.
- **Variants:** (a) as above; (b) weighted by the child's fall over its first 15 sessions; (c) unscaled (FL81). Expect (b).
- **Predictions:** positive. Doubt it if scaling adds nothing; the sample is very small.
- **Closest known factor / old idea:** FL81.
- **Priority:** C.



---

## F. Capital, distress, macro and text crossed with statements and alternative data

*Slower combinations. The old library found most of these weaker than the fast ones, with exceptions; many are kept at low priority because they are cheap to test. Statement items are usable from `avail`; text from the filing's `known`; macro closes the session after.*

#### XS117 · `offering_hazard_composite` — who has to sell stock next
- **Thesis:** A firm sells equity when it has a shelf ready, little cash left, a price that has run up and, often, shorts already leaning on it. Each source sees one of these; the offering comes when they line up.
- **Origin:** rebuild of the old `dx_runway_offering_risk` (0.45) with filings, text and short data added.
- **Type · horizon:** event · 1-3 months
- **Inputs:** open shelf (FLC9; `shelf_registration` `known`); runway `RW` = (`cash` + `st_investments`)/max(−(`cfo_ttm` − `capex_ttm`)/4, small) in quarters (10-Q `avail`); need-for-capital words (FT44; text 91% L, 42% S, else omitted); `CAR` over 63 sessions; short build `M_21(a)`. Firms with negative free cash flow: perhaps 300-500 members, mostly half S.
- **Construction:** `Hz` = mean of `rk`(open shelf), `rk(−RW)`, `rk`(FT44), `rk(CAR_63)`, `rk(M_21(a))` among cash-burning firms. Score = −`Hz`; set to +0.5·`Hz` for 40 sessions after an `offering` event (the overhang is gone).
- **Variants:** (a) as above; (b) weights from a logistic regression of "offering within 63 sessions" on the components (expanding window from 2008); (c) without text. Expect (a).
- **Predictions:** negative before, relief after. Doubt it if `Hz` predicts offerings but not returns.
- **Closest known factor / old idea:** FL49, FS39, NW49.
- **Priority:** A.

#### XS118 · `approval_with_short_runway` — good regulatory news that will be used to raise money
- **Thesis:** A cash-poor firm that gets an approval or starts a pivotal trial issues stock into the rally. The pop fades faster than for funded firms.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** material FDA approvals, original PMAs (`known`) and Phase 3 registrations (exact dates); `RW` (XS117); open shelf. About 20-40 qualifying events a year.
- **Construction:** score = `HOLD(−max(z0, 0)·1[RW < 4]·(1 + 1[open shelf]), known+1, 30)`; for `RW` ≥ 8: `HOLD(+0.5·max(z0, 0), known+1, 30)`.
- **Variants:** both legs; short-runway leg only. Expect the first.
- **Predictions:** short-runway pops reverse; funded ones hold. Doubt it if runway does not sort the path.
- **Closest known factor / old idea:** AL2, AL3, NW55.
- **Priority:** C. Small sample.

#### XS119 · `words_lead_ratios` — trouble in the wording before it shows in the numbers
- **Thesis:** Management must write about liquidity, covenants, slow inventory or doubtful receivables before the ratios turn. Where the words have worsened and the matching ratio is still healthy, the market has not priced it.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** change in word rates at the filing's `known`: liquidity distress (FT41), covenants (FT43), inventory (FT52), receivables (FT53); matching ratios at `avail`: interest coverage (FQ37), inventory days and receivable days against a year earlier. Text: 91% L, 42% S.
- **Construction:** for each pair, `h` = 1 if the ratio is on the healthy side of its `sic2` median and has not worsened. Score = −Σ_pairs `zs`(Δwords)·(0.5 + `h`).
- **Variants:** (a) all four pairs; (b) liquidity and covenants only; (c) the `h` = 0 cases alone (comparison). Expect (b).
- **Predictions:** negative; stronger where `h` = 1. Doubt it if `h` = 0 cases drift as much (then the words add nothing to the ratio).
- **Closest known factor / old idea:** FT41-FT43, FT52, FT53, FQ37, FC49.
- **Priority:** B.

#### XS120 · `late_filing_x_quality` — a late filing by a firm with poor accounts
- **Thesis:** A late-filing notice is worse when the accounts already looked stretched and the finance officers had been selling.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `late_filing` events (`t0`; about 65 a year on members); accruals rank (FC52), chronic-reviser flag (FS81), abnormal selling by CFO- or accounting-titled persons (IN19) in the prior 126 sessions, `M_21(a)`.
- **Construction:** score = `HOLD(−(1 + rk(ACC) + FS81 + 1[finance-officer selling] + rk(M_21(a))), t0+1, 60)`.
- **Variants:** (a) as above; (b) accounting terms only; (c) unweighted (FL34). Expect (a).
- **Predictions:** negative, rising with the weight. Doubt it if the weights do not sort FL34.
- **Closest known factor / old idea:** FL34, FL35, EA58.
- **Priority:** C. Small sample.

#### XS121 · `amendment_with_or_without_8k` — restated numbers with no warning
- **Thesis:** When an amended report changes numbers and no item 4.02 or 4.01 8-K came first, the amendment itself is the news.
- **Origin:** new; extends the old `dx_stealth_restatement` (0.83).
- **Type · horizon:** event · 1-3 months
- **Inputs:** numeric amendments (FS83: values in a 10-K/A or 10-Q/A that differ from the first report, at `filed` + 1); `8k_4.02`, `8k_4.01` in the prior 126 sessions.
- **Construction:** `mag` = FS83's size of the change in net income or equity. Score = `HOLD(−mag·(1 + 1[no prior 4.02 or 4.01]), avail, 60)`.
- **Variants:** unwarned only; all; income-reducing changes only. Expect the last.
- **Predictions:** negative, larger unwarned. Doubt it if warned and unwarned look alike.
- **Closest known factor / old idea:** FS83, FS85, FL39.
- **Priority:** C.

#### XS122 · `impairment_anticipation` — a write-down that statements, price and wording all point to
- **Thesis:** Goodwill large against a market value below book, with impairment language growing in the text, predicts a write-down at the next annual test. The stock is weak into it and relieved after.
- **Origin:** adapted from Li & Sloan (2017) (from memory).
- **Type · horizon:** event · 3-12 months
- **Inputs:** `goodwill`/`mcap`, `mcap`/`equity` (statements at `avail`, price to *t*−1); impairment-talk change (FT45, filing `known`); `8k_2.06` events and tagged `goodwill_impairment`.
- **Construction:** `IM` = `rk`(goodwill/`mcap`) + `rk`(−`mcap`/`equity`) + `rk`(ΔFT45), for firms with goodwill above 10% of assets. Score = −`zs(IM)` until a write-down is known; then `HOLD(+0.5·zs(IM before), known+5, 60)`.
- **Variants:** (a) both phases; (b) pre phase; (c) without text. Expect (b).
- **Predictions:** negative before, mild relief after. Doubt it if `IM` is just a value trap signal with no event link.
- **Closest known factor / old idea:** FS69, FS70, FL4, FT45.
- **Priority:** C.

#### XS123 · `credit_shock_refi_wall` — credit moves and firms with debt coming due
- **Thesis:** When credit spreads move, the firms that must refinance soon are hit hardest, and equity prices in the smaller half respond with a lag.
- **Origin:** rebuild of the old `dx_credit_to_equity` (0.65) with statement inputs.
- **Type · horizon:** drift · days
- **Inputs:** `CRD` return over 5 sessions (HYG − IEF closes to *t*−1); near-debt gap (FQ42: debt due within two years minus cash, over `mcap`; maturity table annual, 44-49% of members) and coverage (FQ37) at `avail`.
- **Construction:** `RF` = `rk`(FQ42) − `rk`(FQ37). Score = `RF`·(`CRD_5`/its 252-session std) − 0.3·`zs`(own 5-session `CAR`)·|`RF`|.
- **Variants:** (a) as above; (b) first term only; (c) `[1530]`: add the same-day HYG move to 15:30 against TLT's. Expect (a).
- **Predictions:** positive; stronger for widening than tightening, and in half S. Doubt it if the statement exposure does no better than a return-based credit beta (MA4).
- **Closest known factor / old idea:** MA4, MA43.
- **Priority:** B.

#### XS124 · `duration_x_real_yield` — long-duration stocks after a real-yield move
- **Thesis:** A stock whose cash flows lie far ahead loses more when real yields rise. Statement-based duration identifies such stocks before their return betas show it.
- **Origin:** Dechow, Sloan & Soliman (2004) for the measure (from memory); the timed form is new.
- **Type · horizon:** drift · weeks
- **Inputs:** equity duration `ED` (FQ62; `avail`); change in `DFII10` over 10 sessions (close, known the next session); return-based rate beta `β^DUR`.
- **Construction:** score = −`zs(ED)`·(Δ`DFII10` over 10 sessions / its std).
- **Variants:** (a) as above; (b) on `resid(zs(ED) | β^DUR)` only (the part returns do not yet show); (c) nominal `DGS10`. Expect (b).
- **Predictions:** positive after yield moves above 1 std. Doubt it if (b) is flat.
- **Closest known factor / old idea:** MA1, MA3, MA42, FQ62.
- **Priority:** B.

#### XS125 · `net_cash_x_short_rate` — who earns and who pays when short rates move
- **Thesis:** Interest income on cash and interest cost on floating debt follow short rates with a lag of a quarter or two. The effect on earnings is computable from the balance sheet and is priced slowly.
- **Origin:** Ippolito, Ozdagli & Perez-Orive (2018) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** (`cash` + `st_investments`)/`mcap`; `lt_debt`/`mcap`; the firm's floating share proxy `fl_i` = slope of its implied-rate change (FS55) on the change in `DGS2` over the last 12 quarters, clipped to [0, 1]; change in `DGS2` over 126 sessions.
- **Construction:** `E_i` = cash term − `fl_i`·debt term. Score = `zs(E_i)`·(Δ`DGS2` over 126 sessions / its std), non-financials only.
- **Variants:** (a) as above; (b) cash term only; (c) only in rows `X`−10 … `a` (the earnings effect arrives with the release). Expect (a).
- **Predictions:** positive; strongest in 2015-2018 and 2022-2023. Doubt it if only the cash term works (then it is a cash-holding premium).
- **Closest known factor / old idea:** MA24, FS55, FQ40.
- **Priority:** B.

#### XS126 · `pricing_power_x_input_cost` — input-cost surprises and firms that cannot pass them on
- **Thesis:** After an upside surprise in producer prices, firms with unstable gross margins lose margin; stable-margin firms pass the cost on.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** gross-margin stability `GS` (FQ23; `avail`); input-cost surprise `IC` (MA32: first prints of PPI and survey prices-paid against their trend, by `asof`).
- **Construction:** score = `zs(GS)`·`IC`, held 21 sessions from each release, non-financials.
- **Variants:** (a) as above; (b) upside surprises only; (c) gross-margin level in place of stability. Expect (b).
- **Predictions:** positive. Doubt it if the sort is only a quality premium (same sign in both `IC` states).
- **Closest known factor / old idea:** MA32, FQ23.
- **Priority:** C.

#### XS127 · `inventory_x_commodity` — inventory holding gains before they are reported
- **Thesis:** In refining, metals and food processing a commodity move revalues inventory and shifts the next quarter's margin. Inventory over market value sizes it.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `inventory`/`mcap` (`avail`); change over the fiscal quarter in the matching commodity (USO for SIC 13 and 29; an equal mix of GLD and DBC for 10 and 33; DBC for 20), closes to *t*−1; `X`, `a`.
- **Construction:** score = `zs`(inventory/`mcap`·commodity change), within `sic2`, in rows `X`−10 … `a`+5.
- **Variants:** (a) as above; (b) raw-materials inventory only (`inv_raw`); (c) always on. Expect (a).
- **Predictions:** positive; predicts the gross-margin surprise. Doubt it if not.
- **Closest known factor / old idea:** MA5, MA18.
- **Priority:** C.

#### XS128 · `disclosed_exposure_x_shock` — exposures the 10-K names and returns do not yet show
- **Thesis:** Item 7A says which firms are exposed to rates, currencies or commodities. Where the text names an exposure and the stock's return beta is still small, the stock responds late to a shock.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** exposure flags from Item 7A words (CN10; 10-K `known`; text 91% L, 42% S); own `β_i^F` and the `sic2` mean beta (for the sign); factor returns over 10 sessions.
- **Construction:** for factor *F* with flag_F = 1 and |`β_i^F`| below the `sic2` median: score += sign(`sic2` mean `β^F`)·(10-session return of *F* / its std).
- **Variants:** (a) as above; (b) firms without hedging words only; (c) all flagged firms. Expect (b).
- **Predictions:** positive. Doubt it if flagged low-beta firms do not respond at all (then the low beta is real: they hedge).
- **Closest known factor / old idea:** MA69, MAC18.
- **Priority:** C.

#### XS129 · `operating_rigidity_x_activity_surprise` — fixed costs and news on activity
- **Thesis:** When activity data surprise upward, firms with high fixed costs gain most in earnings, and the gain is priced over weeks.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** operating leverage `OL` (FQ78; `avail`); activity surprise index `AS` (MA31, first prints through `asof`).
- **Construction:** score = `zs(OL)`·`AS`, held 21 sessions from each release.
- **Variants:** (a) as above; (b) with inflexibility (FQ79); (c) cyclical industries only. Expect (a).
- **Predictions:** positive. Doubt it if a return-based cyclicality beta does as well.
- **Closest known factor / old idea:** MA31, FC74.
- **Priority:** C.

#### XS130 · `quality_in_stress` — quality when stress rises, junk when it recedes
- **Thesis:** Quality is bid up as stress rises and gives some back when stress falls from a peak.
- **Origin:** Asness, Frazzini & Pedersen (2019) (from memory).
- **Type · horizon:** risk/quality · weeks
- **Inputs:** `QF` (FQ88; `avail`); stress `S_t` (XS110) and its 21-session change.
- **Construction:** score = `zs(QF)`·clip(Δ`S_t` over 21 sessions, −2, 2).
- **Variants:** (a) as above; (b) level form: `zs(QF)`·max(`S_t`, 0); (c) low-risk score (PR2) in place of quality, timed by the same state. Expect (a).
- **Predictions:** positive. Doubt it if quality is unrelated to the state.
- **Closest known factor / old idea:** quality; PR27, PR28, FQC14.
- **Priority:** B.

#### XS131 · `gov_dependence_x_policy_uncertainty` — government suppliers when Washington is in doubt
- **Thesis:** Firms that live on federal contracts lose when policy uncertainty spikes or a debt-ceiling fight threatens payments, and recover when it clears.
- **Origin:** new; old `dx_gov_dependency` (0.46) was the level alone.
- **Type · horizon:** drift · weeks
- **Inputs:** government share `GV` = trailing obligations/`revenue_ttm` (ALC11; contract data to 2021, last value held after); daily policy-uncertainty index against its year; bill kink `DGS1MO` − `DGS3MO`.
- **Construction:** `U_t` = max(z of the uncertainty index, 0) + 1[kink > 0.2]. Score = −`zs(GV)`·(`U_t` − its 21-session mean).
- **Variants:** (a) as above; (b) kink only; (c) defence against civilian share. Expect (a).
- **Predictions:** positive (suppliers fall as uncertainty rises, recover as it falls). Doubt it if exposure does not sort returns in either phase.
- **Closest known factor / old idea:** MA52, ALC11.
- **Priority:** C.

#### XS132 · `refi_stepup_x_market_rates` — debt coming due at a higher rate
- **Thesis:** A firm with debt maturing soon, paying an old low rate, faces a known step-up in interest cost when market yields are higher. It shows in earnings only after refinancing.
- **Origin:** new (FS56 with market yields).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `debt_due_1y`, `debt_due_2y`, total debt, implied rate (FS54) at `avail`; `DBAA` close.
- **Construction:** `ST` = (debt due within 2 years/`mcap`)·max(`DBAA` − implied rate, 0). Score = −`zs(ST)`.
- **Variants:** (a) as above; (b) due within 1 year; (c) Treasury 5-year yield plus `BAA10Y`. Expect (a).
- **Predictions:** negative for high `ST`; strongest from 2022. Doubt it if it only repeats leverage.
- **Closest known factor / old idea:** FS56, FQ42.
- **Priority:** B.

#### XS133 · `lobbying_vs_risk_text` — lobbying on an issue the 10-K does not mention
- **Thesis:** A firm that starts lobbying on a new issue faces something new. If its risk factors do not mention the area, investors have not been told.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** first appearance of an issue code for the firm (AL88; lobbying `known`); a fixed keyword table per code (e.g. TAX → tax; HCR → health care, Medicare, reimbursement; TRD → tariff, trade; ENV → environmental, emissions; DEF → defense, appropriations) applied to the latest Item 1A text. Text coverage applies.
- **Construction:** score = `HOLD(−1[new code and no keyword hit], known+1, 126)`.
- **Variants:** (a) as above; (b) new agency contacts (AL89); (c) with a keyword hit (comparison). Expect (a).
- **Predictions:** negative for unmentioned issues, zero for mentioned. Doubt it if both are flat.
- **Closest known factor / old idea:** AL88, AL89, FT59.
- **Priority:** C.

#### XS134 · `patents_per_rd_dollar` — innovative efficiency
- **Thesis:** Firms that get more patents, claims and citations per dollar of past R&D are better innovators than their spending suggests, and the market prices R&D by its size.
- **Origin:** Hirshleifer, Hsu & Li (2013) (from memory); old `dx_innov_efficiency` (0.55).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** claims-weighted grants in the trailing 252 sessions and citation inflow (AL51; known at grant); `rnd_ttm` of two years earlier (`avail`). R&D reporters: 24-40% of members.
- **Construction:** `IE` = ln(1 + claims-weighted grants) − ln(`rnd_ttm` two years back), and the same for citation inflow; score = mean of their `zs` within `sic2`.
- **Variants:** (a) as above; (b) grant-window value (AL48) per R&D dollar; (c) R&D capital over 5 years. Expect (a).
- **Predictions:** positive; stronger in half S. Doubt it if it is only the inverse of R&D intensity.
- **Closest known factor / old idea:** FQ19, AL49.
- **Priority:** B.

#### XS135 · `expiry_cliff_x_margin` — patents expiring where margins are fat
- **Thesis:** A patent cliff matters where the protected product earns a high margin.
- **Origin:** new.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** expiry-cliff measure (AL58: share of the patent stock reaching 20 years from filing within 2 years); gross margin against industry (FQ10).
- **Construction:** score = −`zs`(AL58)·max(`rk`(FQ10), 0)·2.
- **Variants:** (a) as above; (b) pharma and devices only (SIC 28, 38); (c) cliff alone. Expect (b).
- **Predictions:** negative in the joint tail. Doubt it if margin does not sort the cliff.
- **Closest known factor / old idea:** AL58, FQ27.
- **Priority:** C.

#### XS136 · `recall_x_short_interest` — a recall surge that shorts have not found
- **Thesis:** Repeated recalls are a quality problem. Where short interest is still low the problem is not priced; where shorts are crowded it is.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** recall surge (AL23; `known` after the weekly report); `SHT`. About 75-105 firms a year have recalls.
- **Construction:** score = −`zs`(AL23)·(0.5 − `SHT`).
- **Variants:** (a) as above; (b) Class I only; (c) unconditioned. Expect (a).
- **Predictions:** negative where lightly shorted. Doubt it if short interest does not sort it.
- **Closest known factor / old idea:** `dx_recall_cluster` (0.78); AL23.
- **Priority:** C.

#### XS137 · `wiki_attention_x_shorting` — attention with shorts arriving [old top-1,000]
- **Thesis:** Unexplained attention is bad when short sellers arrive with it and harmless when they leave.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** unexplained attention (AL104; `known_lag2`); `M_5(a)`.
- **Construction:** score = −max(AL104, 0)·`rk(M_5(a))`·2.
- **Variants:** (a) as above; (b) short turnover `asto`; (c) attention alone. Expect (a).
- **Predictions:** negative with shorting, flat without. Doubt it if (c) does as well.
- **Closest known factor / old idea:** AL104, SH31.
- **Priority:** C.

#### XS138 · `contract_news_vs_revenue` — announced contract value against the firm's sales
- **Thesis:** A contract matters in proportion to revenue, not market value, and a rising flow of announced contracts predicts the next revenue surprise.
- **Origin:** new scaling of NW53, NW54.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** dollar amounts in `contracts`-channel headlines (NW N7 `W_AMT`, `known_safe`); `revenue_ttm` (`avail`); `X`.
- **Construction:** `CF` = Σ amounts over 63 sessions/`revenue_ttm`, minus the same a year earlier. Score = `zs(CF)`, doubled in rows `X`−10 … `a`.
- **Variants:** (a) as above; (b) single large contracts (amount ≥ 5% of revenue) as events, `DECAY` 40; (c) scaled by `mcap` (NW53). Expect (a).
- **Predictions:** positive; predicts `revenue_sue`. Doubt it if not.
- **Closest known factor / old idea:** NW53, NW54, AL70.
- **Priority:** C.

#### XS139 · `announced_vs_executed_buyback` — firms that do what they announce
- **Thesis:** A buyback announcement is credible if the firm has a record of actually retiring shares. Later, the statements show whether it followed through.
- **Origin:** adapted from Bhattacharya & Jacobsen (2016) (from memory); old `dx_buyback_announce_cond` (0.28).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** announcement = a focused `buybacks`-channel article at *k*; execution record `EX` = share of the last 12 quarters with `buyback_q` > 0.5% of `mcap` (`avail`); later quarters' `buyback_q`.
- **Construction:** `HOLD(0.5 + rk(EX), k+1, 126)`; at the second 10-Q after *k*, if `buyback_q` was below 0.25% of `mcap` in both quarters: `HOLD(−1, avail, 63)`.
- **Variants:** (a) both; (b) announcement leg; (c) non-execution leg. Expect (a).
- **Predictions:** credible announcers drift up; non-executors give it back. Doubt it if `EX` does not sort the drift.
- **Closest known factor / old idea:** NW50, FS45, FS48.
- **Priority:** B.

#### XS140 · `rumor_confirm_or_fade` — takeover chatter checked against filings
- **Thesis:** Most takeover rumours go nowhere and the pop fades. A rumour is more credible when a 13D holder is already pushing for a sale or the firm's own filings speak of strategic alternatives; and a filing confirms or kills it.
- **Origin:** rebuild of the old `dx_rumor_fade` (1.49).
- **Type · horizon:** event · weeks
- **Inputs:** `rumors`-channel non-list articles at *k* with `z[k]` ≥ 1 (channel counts fall to 1.1k a year by 2023); confirmations: `fCAP` deal forms or an `8k_1.01` with a target-side event within the hold; credibility `Cr` = 1[live 13D with `flag_sale` or `flag_strategic`] + 1[FT57 phrase in the latest filing].
- **Construction:** score = `HOLD(−z[k]·(1 − 0.5·Cr), k+1, 15)`, set to 0 from the session a confirmation is known.
- **Variants:** (a) as above; (b) no credibility term; (c) repeated rumours within 21 sessions count once. Expect (a).
- **Predictions:** positive (the fade pays); credible rumours fade less. Doubt it if the fade has gone by *k*+1.
- **Closest known factor / old idea:** NW41-NW43.
- **Priority:** B.

#### XS141 · `abnormal_tone_vs_fundamentals` — tone that the numbers do not justify
- **Thesis:** Tone in MD&A beyond what profitability, growth and returns explain is management's spin; it precedes weaker results.
- **Origin:** Huang, Teoh & Zhang (2014) (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `tone` of the 10-K or 10-Q MD&A (`known`); return on assets, sales growth, accruals, ln `mcap`, book-to-price, 252-session return (all known by then).
- **Construction:** `AT` = `resid(tone | the controls)` among filings of the trailing 252 sessions. Score = −`zs(AT)`, carried to the next filing.
- **Variants:** (a) as above; (b) the opposite sign (the old release-based test, −0.28, suggests tone may be honest); (c) 10-K only. Expect (a) weakly.
- **Predictions:** negative for high `AT`. Doubt it if the sign is positive: then tone is information, not spin.
- **Closest known factor / old idea:** `dx_abtone_pr` (−0.28); FT27 (residual on price only).
- **Priority:** C.

#### XS142 · `tone_change_x_accruals` — worsening tone with high accruals
- **Thesis:** A turn in MD&A tone adds to what accruals and surprises say; the worst case is darkening tone with earnings still propped by accruals.
- **Origin:** Feldman, Govindaraj, Livnat & Segal (2010) (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** year-on-year tone change (FT23; `known`); accruals (FC52; same filing's `avail`); `SUE`.
- **Construction:** score = `zs`(Δtone) − `zs(ACC)` − 0.5·1[Δtone in bottom tercile and `ACC` in top tercile].
- **Variants:** (a) as above; (b) interaction only; (c) with `SUE` partialled out. Expect (a).
- **Predictions:** positive. Doubt it if tone change adds nothing to accruals.
- **Closest known factor / old idea:** FT23, FC33.
- **Priority:** C.

#### XS143 · `investigation_words_unreported` — an investigation first seen in a filing
- **Thesis:** When a filing first mentions an investigation or subpoena and no article reported one, the news is in the filing alone and is read slowly.
- **Origin:** new; replaces the LLM-based `dx_legal_shock_drift` (0.43).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** first mention of investigation words (FT40; filing `known`); `legal`-channel non-list articles tagging the firm in the prior 63 sessions.
- **Construction:** score = `HOLD(−(0.5 + 1[no article]), known+1, 60)`.
- **Variants:** (a) as above; (b) 10-Q mentions only; (c) with abnormal selling by legal- or accounting-titled insiders before the filing as a further weight (IN22). Expect (a).
- **Predictions:** negative, larger unreported. Doubt it if reported and unreported look alike.
- **Closest known factor / old idea:** FT39, FT40, NW57.
- **Priority:** B.

#### XS144 · `capex_words_vs_actual` — spending plans stated and spending done
- **Thesis:** Firms that say they will raise capital spending and then do are investing heavily (low returns follow); those that say so and do not have cut back quietly.
- **Origin:** new; old `dx_llm_capex_plan` (0.14) read the plan with a language model.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** capex-plan words (FT70; 10-K `known`); `capex_q` growth in the two quarters after (`avail`).
- **Construction:** `pl` = sign of FT70; `ac` = sign of year-on-year capex growth. Score = −1[`pl` > 0, `ac` > 0] + 0.5·1[`pl` > 0, `ac` ≤ 0] + 0.5·1[`pl` < 0, `ac` < 0], from the second 10-Q, held 126.
- **Variants:** as above; plan alone; actual alone. Expect the first, weakly.
- **Predictions:** signs as written. Doubt it if the plan adds nothing to realised investment.
- **Closest known factor / old idea:** investment; FT70, FC65.
- **Priority:** C.

#### XS145 · `bad_event_warning_composite` — warning signs from five sources
- **Thesis:** Restatements, late filings, delisting notices and impairments are preceded by stretched accounts, finance officers selling, shorts building, control-weakness wording and erratic filing habits. No single source is reliable; together they mark the firms at risk.
- **Origin:** new combination; replaces the LLM-based `dx_gov_distress_score` (0.95).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs (each as `rk`):** accruals (FC52) and receivables growth; abnormal selling by CFO-, accounting- or legal-titled persons (IN19, IN22) over 126 sessions; `PSI` change over 126 sessions; control-weakness words (FT47; text coverage applies, else omitted); deadline-hugging and late-8-K habits (FL38, FL25); auditor change or CFO departure in the last 252 sessions; the filings-only warning score (FL73).
- **Construction:** `Wn` = mean of available components (at least 4). Score = −`zs(Wn)`. Fitted form: logistic regression of "a bad event (items 2.04, 2.06, 3.01, 4.02, NT filing) in the next 126 sessions" on the components, expanding from 2008.
- **Variants:** (a) equal weights; (b) fitted; (c) without the filings score. Expect (a).
- **Predictions:** negative for high `Wn`; predicts the events. Doubt it if it is no better than FL73 alone.
- **Closest known factor / old idea:** FL73, FL74, FQ35.
- **Priority:** B.

#### XS146 · `default_distance_and_its_source` — distress from volatility and debt together
- **Thesis:** A falling distance to default is worse when it comes from rising equity volatility on top of high debt than from either alone.
- **Origin:** Merton (1974); Bharath & Shumway (2008); Campbell, Hilscher & Szilagyi (2008) (from memory).
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** `mcap` and 252-session volatility of `ret` (bars); face debt `Fd` = `debt_current` + 0.5·`lt_debt` (`avail`); `DGS1`.
- **Construction:** naive distance `DD` = [ln((`mcap` + `Fd`)/`Fd`) + (past-year return − 0.5·σ_V²)]/σ_V, σ_V = σ_E·`mcap`/(`mcap` + `Fd`) + (0.05 + 0.25·σ_E)·`Fd`/(`mcap` + `Fd`). Score = `zs(DD)` − 0.5·1[`DD` bottom quintile and 63-session volatility rising].
- **Variants:** (a) as above; (b) `DD` alone; (c) change in `DD` over 63 sessions. Expect (a).
- **Predictions:** low `DD` under-performs, most with rising volatility. Doubt it if it adds nothing to FQ36.
- **Closest known factor / old idea:** distress; FQ35, FQ36, PR5.
- **Priority:** C. Close to FQ36; kept for the volatility interaction.

#### XS147 · `press_release_without_8k` — the firm issued a release but filed nothing [short history: 2021-10 to 2023]
- **Thesis:** A press release that moves the price and is not followed by an 8-K was promotional by the firm's own legal standard. The move fades.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** Massive articles from the press-release publisher with the firm as the only ticker (`known` from `available_utc`); any 8-K accepted from the release to four business days after; `z` of the release session.
- **Construction:** for |`z[k]`| ≥ 1.5 and no 8-K by *k*+4: score = `HOLD(−z[k], k+5, 10)`.
- **Variants:** as above; positive moves only; half S only. Expect positive moves in half S.
- **Predictions:** reversal. Doubt it if nothing is left by *k*+5. Under three years of data.
- **Closest known factor / old idea:** NW91, NW92; XS11 (ii) is the Benzinga version.
- **Priority:** C.

#### XS148 · `risk_appetite_x_lottery_and_low_risk` — speculative stocks by funding and speculative climate
- **Thesis:** Lottery stocks are most overpriced when margin debt is growing and speculation is high; the low-risk premium is earned when funding is easy and lost when it tightens.
- **Origin:** Baker & Wurgler (2006); Frazzini & Pedersen (2014) (from memory).
- **Type · horizon:** risk/quality · 1-3 months
- **Inputs:** lottery composite `LOT` (PRC15) and low-risk score (PR2), bars; margin-debt growth over 12 months (FINRA, known after the 21st of the next month; one vintage only), equity put/call ratio (to 2019-10); funding state: 63-session change in `BAA10Y`.
- **Construction:** `Sp` = z of margin-debt growth against its 5 years. Score = −`zs(LOT)`·(1 + max(`Sp`, 0)) + `zs`(PR2)·(−clip(z of Δ`BAA10Y`, −1, 1)).
- **Variants:** the two terms apart; put/call in place of margin debt (to 2019). Expect the lottery term.
- **Predictions:** lottery discount larger in speculative states; low-risk premium larger when spreads fall. Doubt it if neither depends on the state.
- **Closest known factor / old idea:** MAC13, MAC14, PR2, PR37-PR48.
- **Priority:** C.

#### XS149 · `activism_vulnerability` — activists already inside, and a firm worth fixing
- **Thesis:** A firm held below 5% by funds with an activist record, and cheap, cash-rich, under-levered and under-earning its peers, is a likely campaign target.
- **Origin:** rebuild of the old `dx_activism_threat` (0.28) with point-in-time activists.
- **Type · horizon:** event · 3-12 months
- **Inputs:** ownership by point-in-time activists below 5% (OW80; 13F `ROLL`); value (FQ66), excess cash (FQ40), low leverage (FQ39), margin gap to peers (FQ82), all at `avail`.
- **Construction:** `Vu` = mean of the four `rk`s. Score = `rk`(OW80)·(1 + `Vu`) for firms with activist ownership > 0; 0.3·`Vu` otherwise.
- **Variants:** (a) as above; (b) activist ownership rising over the quarter; (c) fundamentals only. Expect (a).
- **Predictions:** positive, skewed. Doubt it if (c) does as well.
- **Closest known factor / old idea:** OW80, OW83.
- **Priority:** C.

#### XS150 · `issuance_absorbed_by_whom` — new shares taken by skilled or by unskilled holders
- **Thesis:** Share issuance predicts low returns because firms sell when overvalued. When proven managers absorb the issue they disagree; when it lands with new, unskilled holders the usual result holds.
- **Origin:** new.
- **Type · horizon:** risk/quality · 3-12 months
- **Inputs:** split-adjusted share growth over 4 quarters (`avail`); skill-weighted net buying over the same quarters and breadth growth among unskilled filers (13F `ROLL`).
- **Construction:** for share growth > 3%: score = −`zs`(share growth)·(1 − `rk(SKF)`·2 + `rk`(unskilled breadth growth)).
- **Variants:** as above; skilled term only; issuance alone. Expect the first.
- **Predictions:** issuance under-performance concentrated where skilled funds did not buy. Doubt it if absorption does not sort it.
- **Closest known factor / old idea:** net issuance; FS31, OW1.
- **Priority:** C.

#### XS151 · `fundamental_anchored_spread` — fade a peer spread only if the fundamentals did not move
- **Thesis:** A stock that has pulled away from its peers over one to three months is mispriced only if relative earnings news does not explain it.
- **Origin:** new; the slow counterpart of XS12.
- **Type · horizon:** relative value · weeks
- **Inputs:** 63-session `CAR` of the stock minus `PM(CAR_63; TXT or CORR)`; relative news over the same window: own minus peer mean of `SURP` and of `ANET_63`.
- **Construction:** each day regress the return spread on the relative-news terms across stocks; `Sx` = residual. Score = −`zs(Sx)`.
- **Variants:** (a) as above; (b) raw spread (comparison); (c) 21 sessions. Expect (a).
- **Predictions:** positive, above (b). Doubt it if the residual does no better than the raw spread.
- **Closest known factor / old idea:** PA42, FC88, LE74.
- **Priority:** B.

#### XS152 · `pairs_short_constraint` — the rich leg that cannot be shorted stays rich
- **Thesis:** Relative-value convergence needs someone to short the rich leg. Where that leg is constrained, the gap persists.
- **Origin:** new; rests on limits to arbitrage (Shleifer & Vishny 1997).
- **Type · horizon:** relative value · days
- **Inputs:** a residual-reversion score `Rv` (PA24 or PA25); `CI` (fails, 2-6 week lag) and `SHT`.
- **Construction:** score = `Rv`·(1 − max(`rk(CI)`, 0)·2·1[`Rv` < 0]).
- **Variants:** as above; with `SHT`; long leg untouched as the comparison. Expect the first.
- **Predictions:** the short side of reversion earns less where constrained; gating raises the Sharpe ratio. Doubt it if not.
- **Closest known factor / old idea:** PA23-PA40; SHC1.
- **Priority:** C.

#### XS153 · `science_officer_x_pipeline` — research heads buying with a late-stage trial running
- **Thesis:** A chief scientist or medical officer who buys stock while the firm has a recently started late-stage trial knows how it is going.
- **Origin:** new.
- **Type · horizon:** event · 3-12 months
- **Inputs:** `EV_BUY` by science-titled persons (IN20); a Phase 3 `registered` event in the last 756 sessions (exact dates; trial status and completion are not used). A handful of events a year.
- **Construction:** for each science-titled `EV_BUY` at session *K*: `DECAY(1 + 1[Phase 3 registered], K+1, 126)`; `EV_SELL` above `SEAS` by the same persons: the mirror at half weight.
- **Variants:** with and without the trial flag; sales as the mirror. Expect the buy leg.
- **Predictions:** positive, above other insider buys in SIC 28. Doubt it if the trial flag adds nothing.
- **Closest known factor / old idea:** IN20, AL32.
- **Priority:** C. Very thin.

#### XS154 · `resegmentation_x_text` — a segment change the text does not explain [old top-1,000]
- **Thesis:** A firm that redraws its segments while its business description barely changes is rearranging the presentation, often to hide a weak unit.
- **Origin:** new.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** resegmentation events (FS5, FS11; 10-K `known`); similarity of the Item 1 text to last year's (`cos_prev`).
- **Construction:** score = `HOLD(−1[resegmented and cos_prev above the firm's median], known+1, 126)`; explained cases (low similarity) 0.
- **Variants:** as above; with segment-profit disclosure withdrawn (FS11) only. Expect the second.
- **Predictions:** negative for silent changes. Doubt it if silent and explained cases look alike.
- **Closest known factor / old idea:** FS5, FS11, FS15.
- **Priority:** C.


---

## Conditioners

*Variables built from two or more sources that are not expected to predict returns alone. They scale other signals and are inputs for the later model. Each is one value per stock per day (XSC14-XSC16 are one value per day), known at the row's date under X0. No sign is predicted for the conditioner itself. The single-source conditioners (NWC, EAC, SHC, INC, OWC, FLC, FQC, FSC, ALC, MAC, LCc, PRC lists) stay in their catalogues and are not repeated.*

#### XSC1 · `info_clock` — sessions since the last hard information
- **What it measures:** how stale the market's information on the firm is, across every structured source.
- **Inputs:** `INFO_H` (X2): 8-K of a material item, earnings release, hard-news channel article, rating change, capital form. All members, 2012-2023.
- **Construction:** `IC1[t]` = sessions since the last *k* ≤ *t*−1 with `INFO_H[k]` = 1, capped at 126; `IC2` = number of `INFO_H` days in the last 63 sessions.
- **Strengthens / weakens:** long clock strengthens short-term reversal (XS1, XS2, PA and PR reversal blocks) and price-pressure signals (OW46, XS109); short clock strengthens drift signals (XS13, XS14, EA1). Weakens reversal right after hard information.
- **Closest:** NWC1, FLC7.

#### XSC2 · `explained_share` — how much of recent movement had a reason
- **What it measures:** whether the stock's recent return came on information days or quiet days.
- **Inputs:** `z`, `INFO_H`, `INFO_S`, `QUIET` (X2), `MAT` (X3).
- **Construction:** `ES_w` = Σ |`z[k]`|·1[`INFO_H[k]`] / Σ |`z[k]`| over the last *w* ∈ {21, 63} sessions; `UX_w` = mean of `UNX[k]` over the same window (X3).
- **Strengthens / weakens:** high `ES` strengthens momentum, 52-week-high and drift signals (PM blocks, XS14, XS43); low `ES` strengthens reversal and flow-fade signals. Also separates lottery names that are moving on news from those moving on trading.
- **Closest:** NWC3; Frazzini-style "news momentum" splits.

#### XSC3 · `source_count` — how many independent sources reported on the same day
- **What it measures:** breadth of confirmation of an event.
- **Inputs:** `NSRC[k]` (X2): count over {8-K, hard news, earnings release, analyst action, insider filing, capital form, alternative-data event}.
- **Construction:** `NSRC` on the event day, and its 5-session sum.
- **Strengthens / weakens:** strengthens event drift (XS3, XS41, FL event blocks); a single-source event (`NSRC` = 1) is where under-reaction ideas XS11, XS30, XS44, XS45 apply.
- **Closest:** NW16, FLC8.

#### XSC4 · `attention_composite` — attention from four sources
- **What it measures:** how many eyes are on the stock, without relying on one vendor.
- **Inputs:** article count over 63 sessions (non-list, de-duplicated; Benzinga); number of brokers with an action in 252 sessions (`NCOV`); number of 13F filers holding (`ROLL`); abnormal share turnover; Wikipedia views against the firm's own year (old top-1,000 only, else omitted).
- **Construction:** each input residualised on ln `mcap` and `sic2` that day, then `rk`; `ATT` = mean of the available ranks (at least 3).
- **Strengthens / weakens:** low `ATT` strengthens every slow-diffusion signal (XS17, XS18, XS30, XS45, XS46, XS79-XS86, LC lead-lag); high `ATT` strengthens over-reaction signals (XS9, XS10, XS137, lottery blocks).
- **Closest:** NWC2, ANC coverage conditioners, ALC attention.

#### XSC5 · `coverage_gap` — covered by the press but not by analysts, or the reverse
- **What it measures:** which kind of intermediary processes the firm's news.
- **Inputs:** `rk` of residual article count and `rk` of residual `NCOV` (as in XSC4).
- **Construction:** `CG` = `rk`(articles) − `rk(NCOV)`.
- **Strengthens / weakens:** positive `CG` (press without analysts) strengthens soft-news fades and weakens numeric-surprise drift less than analyst coverage does; negative `CG` strengthens drift after non-earnings filings (XS30, FL blocks), which analysts cover late.
- **Closest:** XS42.

#### XSC6 · `informed_disagreement` — how far informed groups disagree
- **What it measures:** dispersion of the votes of insiders, short sellers, skilled managers, analysts and activists.
- **Inputs:** the five votes of XS55 (each −1, 0, +1; slowest input 13F).
- **Construction:** `DIS` = number of opposing pairs among non-zero votes / number of pairs of non-zero votes (0 if fewer than two votes); `NV` = number of non-zero votes.
- **Strengthens / weakens:** high `DIS` weakens every single-group signal (IN, SH, AN, OW blocks) and strengthens event signals that resolve the disagreement (earnings: XS19-XS21). High `NV` with low `DIS` is XS55 itself.
- **Closest:** XS55; Diether, Malloy & Scherbina (2002) for dispersion in one group.

#### XSC7 · `constraint_x_disagreement` — expensive to short and disputed
- **What it measures:** the condition under which overpricing can persist (Miller 1977).
- **Inputs:** `CI` (fails; SH77) and `SHT`; analyst target dispersion (std of live targets over price; rebuilt analyst table); retail share of volume from sub-penny TRF prints is not available, so turnover stands in.
- **Construction:** `MC` = `rk(CI)` + `rk(SHT)` + `rk`(target dispersion), mean of available, scaled to [−0.5, 0.5].
- **Strengthens / weakens:** high `MC` strengthens negative signals on overpricing (lottery, issuance, accruals, XS69, XS78) and weakens the short leg of reversion signals (XS152, PA pairs). Marks where shorting returns are gross only: costs are unknown.
- **Closest:** SHC1, XS78.

#### XSC8 · `holder_base_type` — who would be the marginal seller
- **What it measures:** the composition of ownership across three filings.
- **Inputs:** 13F shares by filer group (`ROLL`): `TRANSIENT`, `PATIENT`, `HF`, `GIANT`; passive share `PASS` (N-PORT from 2020, 13F index-manager proxy before); insider ownership from Forms 3-5 holdings; residual (non-13F) share = 1 − `IOr`.
- **Construction:** five shares of shares outstanding; `RET` = residual share; `HHI` of 13F positions.
- **Strengthens / weakens:** high transient or hedge-fund share strengthens flow and stress signals (XS5, XS59, XS110, OW46) and speeds news response (weakens drift); high passive share strengthens index-flow signals (XS102-XS104, XS109); high residual share strengthens attention and lottery signals and slows drift (XS22, XS66).
- **Closest:** OWC1-OWC5.

#### XSC9 · `slowest_input_age` — age of the oldest input in a combined signal
- **What it measures:** how stale a combination is; a model can discount old combinations.
- **Inputs:** for each source the sessions since its last record became known: 10-Q/10-K `avail`, 13F `ROLL`, short-interest report, N-PORT, last analyst action, last filing text.
- **Construction:** one age per source, per stock; `AGEmax` = the largest among those a given signal uses; `PIT_GAP` = sessions from the period end of the oldest input to *t*.
- **Strengthens / weakens:** weakens section C and F signals as age grows; the first 10 sessions after a new 13F or 10-Q are where XS52, XS54, XS59, XS73 should be strongest.
- **Closest:** OWC staleness, FSC filing age.

#### XSC10 · `earnings_window_state` — where the stock is in its reporting cycle
- **What it measures:** the calendar state, from the SEC-timed release dates and the calendar.
- **Inputs:** `a` (release session, SEC-timed), expected next date `X` (EA S6), last 10-Q `avail`.
- **Construction:** sessions since `a`; sessions to `X`; flags `W(5)`, post-release (1-10), mid-quarter, blackout proxy (from 14 sessions before the fiscal-quarter end to `a`+2).
- **Strengthens / weakens:** insider and buyback signals weaken in the blackout (trades there are rare and pre-planned); reversal weakens in `W(5)` and the post window (`dx_rev_pending_mask`); link and macro nowcasts (XS34, XS79, XS97, XS127) strengthen in `W(10)`.
- **Closest:** EAC1, INC blackout, X4.

#### XSC11 · `link_visibility` — how visible a firm's links are
- **What it measures:** whether investors can see the link along which information travels.
- **Inputs:** for firm *i* and its linked set in graph *G*: share of linked firms in the same `sic2`; share with a common analyst (rebuilt analyst table); share co-mentioned in news in the last 252 sessions; overlap of 13F holders.
- **Construction:** `VIS_G` = mean of the four shares, per graph (`CUST`, `SUPP`, `TNIC`, `TXT`, `OWN`).
- **Strengthens / weakens:** low `VIS` strengthens all section D signals and LC lead-lag blocks; high `VIS` weakens them (the link is priced the same day). Matches the old result that business-relation alphas were weak where links are obvious.
- **Closest:** LCc3, XS80, XS94.

#### XSC12 · `deal_and_capital_spell` — the stock is in a corporate-action state
- **What it measures:** states in which ordinary signals misbehave.
- **Inputs:** open target or acquirer spell (FLC1, FLC2: deal forms and 8-K items); open shelf and days since the last offering; live tender offer; pending spin-off; `pLOCK`, `pIDX` (X4).
- **Construction:** six flags and `PEND` (X4); `SPELL` = any.
- **Strengthens / weakens:** in a target spell switch off momentum, reversal, value and short-interest signals (the price is pinned to deal terms); in an acquirer spell short-flow signals reflect arbitrage (XS106); after an offering, short-flow and reversal signals reflect the placement (XS105).
- **Closest:** FLC1-FLC9, `dx_rev_pending_mask`.

#### XSC13 · `short_flow_explained` — how much of today's short flow is mechanical
- **What it measures:** whether abnormal short flow is market-making and arbitrage or a view.
- **Inputs:** `a`, `asto` (off-exchange short files); index events, offerings, deal spells (XSC12), ETF volume-shock days of the stock's mapped ETF (as in XS109; closes lagged one session), `INFO_H`.
- **Construction:** `SFX[k]` = 1 if any of {offering within 5 sessions, acquirer spell, index event within 3 sessions, a volume-shock day of the mapped ETF, quarter-end ±1, market-wide short ratio in its top decile against its year}; `SFQ` = `a`·(1 − `SFX`).
- **Strengthens / weakens:** `SFX` = 1 weakens all SH flow signals; `SFQ` on `INFO_H` days is the informative part (XS19, XS48, XS68).
- **Closest:** SHC conditioners; XS7.

#### XSC14 · `market_information_load` — how much news the whole market must process today
- **What it measures:** market-wide distraction, from three calendars.
- **Inputs:** number of universe members with a release in the R-window (SEC-timed); macro release day flags (FOMC, payrolls, CPI); count of `INFO_H` flags across members.
- **Construction:** each count as a percentile against the same weekday-of-quarter history (expanding); `LOAD` = mean.
- **Strengthens / weakens:** high `LOAD` strengthens post-event drift for events on that day (XS25, XS31, EA Friday and busy-day blocks) and weakens same-day link propagation, strengthening lagged propagation (section D).
- **Closest:** EAC busy-day, MAC calendar; Hirshleifer, Lim & Teoh (2009).

#### XSC15 · `funding_stress_state` — stress in credit and volatility together
- **What it measures:** the state in which leveraged holders are forced to trade.
- **Inputs:** `S_t` (XS110): 21-session change in `BAA10Y`, VIX against its year, VIX/VIX3M; first-print NFCI weekly.
- **Construction:** `S_t`, its 21-session change, and a flag for `S_t` falling from above 1.
- **Strengthens / weakens:** high `S_t` strengthens holder-pressure, crowding, quality and constraint signals (XS5, XS59, XS110, XS130, XSC8) and weakens slow value and reversal-of-losers signals; the falling flag strengthens rebounds in crowded and lottery names.
- **Closest:** MAC1-MAC6, OWC5.

#### XSC16 · `aggregate_informed_sentiment` — insiders, buybacks and issuance across the market
- **What it measures:** whether corporate insiders and firms as a group are buying or selling equity.
- **Inputs:** market-wide `IB_21` minus its seasonal mean (INC6); count of buyback-channel announcements and of offerings and shelf take-downs over 63 sessions; aggregate short ratio.
- **Construction:** `AIS` = z(insider net buying) + z(buybacks) − z(offerings), each against its own 3 years.
- **Strengthens / weakens:** high `AIS` (corporate buying, usually after a fall) strengthens value, loser-rebound and insider-buy signals; low `AIS` (heavy issuance) strengthens negative signals on issuers, lottery and high-`MC` names. One value per day: it enters only through interactions.
- **Closest:** INC6, MAC13; Seyhun (1988); Baker & Wurgler (2000).

---

## Cross-source ideas that need data not on any card

*The single-source agents sent their cross-source ideas here; those that could be built are sections A-F. These could not, because a field is missing. Each is one build away.*

1. **Model against consensus before the release.** A statement-based, link-based or alternative-data forecast of the quarter minus the consensus as it stood the day before. Needs a point-in-time consensus history; the Benzinga consensus is the latest version and may have been edited after the release. XS32, XS34, XS79 and XS97 use the forecast alone, which loses the comparison.
2. **Revision breadth and walk-down from estimate changes.** Analyst signals here rest on ratings and targets. Estimate revisions by date and broker would sharpen XS17, XS27, XS28 and XS82.
3. **Language-model materiality for every member.** The old library's best reversal masks used LLM article scores. Sections A and B replace them with source flags (X2) and expected moves (X3). Scoring the 2012-2023 headlines for the new names would allow a direct comparison and a combined mask.
4. **Informed against uninformed within the day.** Whether a move came in the first half hour after an 8-K or drifted in through the day separates information from flow far better than daily bars. Needs minute bars for stocks (no intraday card exists) and a stock-level 15:30 price.
5. **Lending market.** Fee, utilisation and recalls would turn XS75, XS78, XS107, XS108, XS152 and XSC7 from proxies (fails) into measurements, and give net-of-cost returns on every short leg.
6. **Options.** Implied volatility before events (expected move against XS-type realised moves), skew against short interest, and volume in options against stock on quiet days. No options data.
7. **Index membership.** Exact S&P 500 and Russell constituents by date, for XS102-XS104 (now inferred from 8-K and news mentions), for slot-opening ideas when a member is acquired, and for a clean passive-demand measure before 2020.
8. **ETF holdings and fund assets.** Daily baskets would turn XS109 from an ownership proxy into the actual flow per stock, and allow leveraged-ETF rebalancing pressure at 15:30.
9. **Underwriter and adviser names.** Offering and deal filings name banks; parsed, they give conflicted-analyst signals (initiations and ratings by the underwriter against others) and bank-level deal completion records.
10. **Proxy record and meeting dates.** For share recall around votes (short supply falls before the record date) crossed with short interest and activist filings.
11. **8-K body text.** Sections C and F use item numbers only. Body text would give contract sizes, named counterparties (fresh links for XS88), departure reasons (XS71) and guidance numbers (XS37).
12. **Trial outcomes with history.** Results, stop and completion dates as known at the time, to cross with insider trades and short interest before readouts. Current records reflect today's knowledge and are excluded.
13. **Bond prices and ratings.** Firm-level credit spreads for XS123, XS132 and XS146 in place of index spreads and statement proxies; rating changes as a fifth informed group in XS55.
14. **Retail flow.** Sub-penny off-exchange prints or broker popularity data, to name the residual holder in XS69, XS76 and XSC8.
15. **Segment-to-industry map.** XS101 and XS93 use keywords and country names. A mapped segment table (segment name → industry and country codes) for all members would widen both to rank 1,001-2,000.

---

## Open questions and data we lack

1. **No intraday card.** The macro card refers to one and the brief says some ideas are intraday, but the cards cover daily data only, plus the six ETFs with 15:30 prices. Ideas tagged `[1530]` here use those six and nothing else. Does a stock-level `last_1530` exist for 2012-2023?
2. **Consensus is not point-in-time.** Several catalogues ask for pre-release comparisons against consensus. This catalogue treats consensus as usable only from the release onward, with SEC timing for the date. If an archived consensus exists, about ten theses can be upgraded.
3. **Analyst table.** The cached table ends in 2019 and predates the new universe. Every thesis that uses `RC`, `dT`, `NCOV` or `ANET` assumes it is rebuilt through 2023 for all members with exact timestamps. Until then those theses can only be tested to 2019 on the old universe.
4. **Time of day for alternative sources.** FDA, recall, patent, lobbying and contract records carry dates, not times. `xALT` is placed at the next session, which may be a day late for morning postings. Publication logs would settle it.
5. **Timestamp of off-exchange short files.** Taken as known before the next open. If a same-day file is reliably available before 15:30 this never matters (it is not), but a late file would shift XS19, XS48 and XS112 by a session.
6. **13F filer classification.** `ACT`, `HF`, `TRANSIENT` and the skill measure are taken from the holdings catalogue's definitions. A point-in-time check that none uses later filings (for example a fund labelled activist from a campaign that came later) is needed before XS54, XS55 and XS149 are trusted.
7. **Coverage of text and segments.** Filing text covers 91% of half L and 42% of half S; segments and Wikipedia cover the old top-1,000. Signals that need them are biased towards firms that were once large. Extending the three tables to all members removes the bias.
8. **Contracts after 2021.** DoD announcements and federal awards end in 2021; XS35, XS89 and XS131 lose their last two years.
9. **Massive news fields.** Its `sentiment` field is empty in the research window and the feed starts in 2021-04, so it serves only as a second timestamp and press-release source (XS147).
10. **Expected-move table (X3).** The materiality score depends on an expanding-window table of mean |`z`| by flag type. It should be built once, frozen as a shared input and reviewed for thin cells (fewer than 200 past events fall back to the group mean).
11. **Overlap between gates.** XS1, XS2, XS4, XS7 and XS16 mask the same reversal with related flags. They should be tested as a nested family (base, each gate, all gates) so the marginal value of each source is visible, and reported together.
12. **Neutralisation and industry-timed ideas.** Some catalogue suggestions (for example trial registrations as demand for research-services firms) act at industry level and vanish under industry neutralisation; macro ideas here are written as firm-level exposure within industry for the same reason. If an industry-timing sleeve is ever wanted, the one removed for this reason is in the record below.

---

## Second-pass record

**First pass:** 192 ideas. **Second pass:** 154 theses kept, 13 merged into kept blocks, 25 removed; 16 conditioners listed separately. Nothing was cut for being doubtful: doubtful but testable ideas are priority C. Some removed entries stand for a small group of ideas (options, minute bars, language-model scores).

**Merged into another block (13).** Holder exit before earnings, insider silence before earnings and short-interest surprise timing → XS32. Release completeness (statements missing from the release) → XS30. Analyst response to an 8-K → XS41. Rivals' margins as a nowcast → XS97. Earnings jumps against other jumps → XS86. N-PORT flow against fundamentals → XS59. Congressional trades with each other informed group → one block, XS62 (private research only). Refinancing-wall variants → XS123, XS132. Segment-beat variants → XS93. Margin change explained by input costs → XS126. Low-risk premium by funding state → XS148.

**Removed (25), with the reason.**
- *No data (11):* Form 144 follow-through (one year of filings); conflicted-underwriter initiations (no underwriter names); S&P 500 slot openings, and the profit-threshold screen for additions (no membership list); leveraged-ETF rebalancing pressure (no fund assets); options-based ideas; share-class terms and voting premia; pension funded status against yields; tax-note text against statements (the note is not parsed); proxy record-date recall (no record dates); minute-bar ideas (no intraday card).
- *Look-ahead (2):* anything built on trial stop or completion dates or collaborator lists; model against consensus before the release (consensus is not point-in-time; EA26 and EA27 cover what can be done).
- *Unavailable for the new universe (1):* language-model scores, including the Massive `sentiment` field (empty in the window).
- *Too thin to test (4):* adverse-event reports against segment sales; dark-pool share before earnings (two years of data, 3-5 week lag); quiet-period initiations after an IPO (new listings are not yet members); bills mapped to industries (no map, and the effect is industry-level).
- *Removed by neutralisation (1):* trial registrations as demand for research-services firms.
- *Duplicates of single-source alphas (6):* price state with insider trades (IN10, IN91); price-only momentum and reversal splits (PM, PR blocks); split-announcement dating (NW64); beta on macro days (MA26); fundamental-twin valuation gap (FQ83, FQ54); economic against price links (LC58, LC59).

**Priorities of the 154 kept.** A: 24. B: 74. C: 56.
