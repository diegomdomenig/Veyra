# Relationship alphas: event spillovers (area `event`, ideas B13, B14)

Module `src/veyra/research/alphas/rx/event.py` (12 registered alphas); builders in
`src/veyra/research/alphas/rx/_event_build.py`. All numbers are in-sample (2012-01-03..2019-12-31).
Screens are logged in `data/research/screens.parquet` with `area = "event"` (426 screens).
Alphas are ranked by **gross** Sharpe, as the owner's update asks.

> **Update 2026-12-12.** `own13f` has since been rebuilt from 2004, so the own13f alphas now have 2012-13 P&L; their re-evaluated numbers are in `reports/relations.md` (Follow-ups). The numbers below are from this round.

## Summary

- **What works: peers' *earnings news* propagates slowly; peers' other returns do not.** Take each
  peer's market-adjusted return on its own earnings-announcement sessions, sum it over a season
  or a year, and average over news co-mention peers. Firms whose peers had good earnings news
  outperform over the next 1-4 weeks. The screens put the residual t-stat at 3-4 at 1, 5 and 21 days
  (`ric` after own reversal, momentum and industry momentum). The *non*-announcement-session
  returns of the same news and TNIC-3 peers have little predictive power: t ≤ 0.8 after the controls. With 13F peers they do, at 1 day: rt1 2.1. The effect
  grows with the window (63 → 252 sessions) and with the number of peers (10 → 25).
- Peer **EPS surprises** (TNIC-3 and SIC peers) and peer **guidance changes** (parsed from
  Benzinga headlines) carry the same information. A rank composite of the three
  (`rx_event_comp_news`) has gross Sharpe 1.19 (1.09 unsmoothed), net 0.65, turnover 0.04/day
  and IC t 5.1. Its highest library P&L correlation is 0.45 (hi52).
- **What fails:** B13(A), the Thomas-Zhang over-extrapolation fade, does not show up at all. An event
  study at the firm's own announcement finds |t| < 1.7 for every graph. B14 shock propagation is at
  most a 1-day, t ≈ 2 effect that does not survive into a portfolio. Peer insider clusters,
  short-interest changes and most 8-K events give nothing. The customer/supplier graph covers only
  about 1-6 names a day.

## What was built

**Event panels** (T × N, point in time; `_event_build.py`):

| panel | definition | known from | in-universe events per day (2012-19) |
|---|---|---|---|
| earnings announcement `ea_any` | union of SEC 8-K item 2.02 (`ctx.fund("earnings_ann")`) and Benzinga `known_best`; a Benzinga release within 2 sessions of an 8-K is the same release | 8-K accepted before 15:30 ET → that session, else next; Benzinga `known_best` (also a 15:30 rule) | 17.0-17.5 (≈ 4.4 per name-year) |
| EPS surprise `eps_s` | Benzinga (actual − consensus) EPS in the release's own share basis (`*_raw`), over the previous close, clipped ±0.2 | release session | 6.5 (2012), 14-15 (2013+) |
| expected announcement | announced in rows t−252−3 … t−252+13 a year earlier and not in the last 40 sessions | always known | 18% of the universe on a given day; 95% of them announce within 15 sessions |
| abnormal return | log return − log(1 + equal-weighted member market) | close of t | — |
| shock | market-model residual (beta through t−1) with \|resid\| > 3σ (60-session σ through t−1) and log dollar volume > its 60-session mean + log 2 | close of t | 10-13 |
| headlines | Benzinga titles (articles with ≤ 2 tickers) matching upgrade / downgrade / guidance raise / guidance cut / price-target raise / cut regexes | article `known` session | ratings 16-22, guidance 1.4-2.9, price targets about 6 |
| insider | Form 4 open-market P/S: distinct insiders and net $ over 21-day ADV | filing `known` | buys 4.4, sells 44 |
| 8-K events | counts of item types from `events.parquet` (takeover: tender offers and merger communications; negative: 4.02, 2.05, 2.06, 1.03, 3.01, late filing) | filing `known` | takeover 4.2, negative 0.6 |
| short interest | log change of short interest between FINRA reports | FINRA `known` | 24 reports a day (forward-filled 10 sessions) |

**Graphs** (`relations.from_links`, top-k by weight; names with peers per day and mean degree):

| graph | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| sic k10 | 914 / 8.9 | 919 / 9.0 | 927 / 9.0 | 936 / 9.1 | 938 / 9.1 | 940 / 9.1 | 946 / 9.1 | 940 / 9.1 |
| tnic3 k10 | 782 / 7.7 | 794 / 7.6 | 805 / 7.6 | 820 / 7.7 | 830 / 7.6 | 828 / 7.6 | 824 / 7.4 | 819 / 7.5 |
| tnic3 k25 | 782 / 14.3 | 794 / 14.1 | 805 / 14.1 | 820 / 14.2 | 830 / 14.2 | 828 / 13.9 | 824 / 13.6 | 819 / 13.8 |
| news_bz k10 | 961 / 8.2 | 951 / 7.7 | 972 / 8.7 | 974 / 8.7 | 935 / 7.6 | 915 / 7.5 | 890 / 7.1 | 796 / 6.3 |
| news_bz k25 | 961 / 13.8 | 951 / 12.4 | 972 / 16.0 | 974 / 15.9 | 935 / 12.6 | 915 / 12.6 | 890 / 11.4 | 796 / 9.4 |
| own13f k10 | 0 | 372 / 10.0 | 989 / 10.0 | 990 / 10.0 | 992 / 10.0 | 993 / 10.0 | 994 / 10.0 | 991 / 10.0 |
| customer k10 | 1.1 | 6.3 | 2.1 | 1.4 | 0.8 | 0.7 | 0.8 | 0.9 |

`own13f` starts in mid-2013, so own13f alphas have no 2012 P&L. `customer`/`supplier` is too
sparse to screen (fewer than 30 names a day), and `news_massive` is too short. Both were dropped.

**Expressions.** Each one is a peer mean (`relations.peer_mean`) of a per-name event quantity:
- *pre-release* (B13B): announcers' day-0 abnormal return, last W sessions, restricted to names
  expected to announce soon or that have not announced in 40 sessions;
- *induced response* (B13A): own abnormal return on sessions when peers announced, faded;
- *season news*: each peer's announcement-day abnormal return (or EPS surprise, or vol-scaled
  return) summed over W, with 0 for names without peer news ("fill0", so they sit mid-book);
- *shock* (B14): peer mean shock summed over D = 1-5 sessions, the peer-minus-own gap, positive or
  negative only, news or no-news shocks, and a *learned* version: Σ over graphs and lags of an
  expanding-window cross-sectional slope of the next-day residual on the lagged peer shock (past
  shocks only) × the peer shock;
- *other peer events*: peer counts and peer event-day returns.

Most screens use the default industry (SIC2) neutralisation; sparse signals were also screened
market-neutral and zero-filled.

## What worked and what didn't

1. **Peer earnings-news momentum (works, slow, low turnover).** The news co-mention graph is the
   cleanest. Here are the `rt` values at 1/5/21 days for the peer sum of announcement-day abnormal
   returns: W=42: 1.8/1.2/1.7; W=63: 2.1/1.8/2.1; W=126: 2.5/2.7/3.0; W=252: 2.9/3.5/3.7; k=25,
   W=252: 3.3/3.6/4.1. The control, the same peers' returns on *non*-announcement sessions,
   gives 0.0/−0.5/−0.1 (W=42) and 0.3/−0.2/0.4 (W=63). So, for news and text peers, the market under-reacts to
   *peers' earnings information* specifically, not to peers' returns in general; this is what
   makes it different from the peer-momentum alphas of other areas (P&L correlation ≤ 0.44 with
   the other `rx_` alphas). TNIC-3 works at shorter windows (W=42: 2.8/2.1/1.4) and fades by
   W=126. SIC peers give nothing or negative after industry neutralisation, because SIC peers
   *are* the neutralisation group. EPS surprises propagate through TNIC-3 (W=42: 3.5/2.7/2.2;
   k=25: 3.4/2.6/2.1) and SIC (W=63: 2.6/2.1/1.3), but not through news or 13F graphs; revenue
   surprises do not propagate. The full evaluations are weaker than the screens for the EPS legs:
   gross 0.29-0.40. They are noisy in 2012, when Benzinga consensus coverage was thin.
2. **Peer guidance changes** (headline regex): the 3-graph mean screens at 2.3/2.4/1.9 and
   evaluates at gross 0.64 (0.78 unsmoothed). It works as the third leg of the composite.
3. **Analyst actions through graphs**: SIC peers' net price-target raises (rt1 2.7, gross 0.71)
   and 13F peers' net upgrades over 63 days (rt21 2.2, gross 0.83, but IC t only 0.8, so the P&L
   is fragile). Both have near-zero correlation with everything else.
4. **B13(B) pre-release propagation**: names expected to report soon do respond to peers'
   announcement returns. TNIC-3 rt1 is 2.2-3.8 across W and weighting choices, and 13F peers give
   rt1 2.4. The effect is 1-day only, and the TNIC-3 version falls to rt1 1.0 under market
   neutralisation, because the subset is ~100 names and industry demeaning zeroes most of them. The
   event study shows that the effect is *not* concentrated on the firm's own announcement
   session: rank correlation of the peer signal with own AR0+1 is 0.003-0.011, |t| < 1.7. The
   13F version evaluates at gross 0.67 (0.78 unsmoothed) and is kept; the TNIC-3 version (gross
   0.23) is not.
5. **B13(A) induced-response fade (fails).** Fading the firm's own return on peer-announcement
   sessions has `ric` ≈ 0 for SIC, news and 13F peers. With TNIC-3 the sign is reversed:
   continuation, rt1 −2.6 for the fade. The evaluated continuation alpha has gross −0.23. In the
   event study, the induced response does not predict the own announcement return (|t| < 0.8).
   *The coordinator's lead (SIC peers' earnings-day returns predict with a negative sign, t ≈ −3)*:
   I see it in the screens. The *propagate* sign of SIC peers' last-5/21-day announcement
   returns (all SIC2 peers: `b13B_sic_ar0_w5`, `b13B_sic_ar0_w21`) has rt1 −2.3/−2.5, so fading
   works at 1 day. The W=5 version is gone by 5 days (rt5 −0.6, rt21 −0.1); the W=21 version keeps
   a weaker fade (rt5 −1.9, rt21 −1.6). As an alpha (minus the peer mean, all SIC2 peers, W = 5 or
   21) it has gross 0.25 and an unsmoothed gross of 0.07 / −0.09 (IC t 0.3-0.5), so I did not keep it.
   It is also close to the library's `ea_return` (corr 0.35-0.39): SIC peers' announcement
   returns are correlated with a firm's own.
6. **B14 shock propagation (weak).** About 12 shocks a day; 74% fall on a day with own Benzinga
   news. The best 1-day screens are the peer-shock-minus-own gap through TNIC-3 or news peers
   (rt1 2.4) and the news peer shock, market-neutral (rt1 2.5). 13F peers summed over 5 days give
   rt1 2.35. SIC peers are slightly negative. News-driven and no-news shocks behave the same. The
   learned propagation β is small and changes sign across lags. The expanding slope of the
   next-day residual on the peer-mean shock is at most 0.06 in absolute value for TNIC-3, news and
   13F peers. For SIC peers it is larger (up to 0.16) but alternates in sign. The learned combination has rt1 1.8. In
   full evaluation the best is `rx_event_shock_own13f_5` (gross 0.34, 0.69 unsmoothed). These shock
   alphas are kept only as low-correlation, weak sleeves.
7. **Other peer events (fail).** Peer insider buying is too sparse (4 events a day). Peer insider
   *selling* over 63 days screens *contrarian* (rt −2.4) and evaluates at gross 0.60, but it is a
   value/size proxy: P&L correlation 0.74 with `value_composite`, style R² 0.58. I dropped it.
   Peer negative 8-Ks: one 5-day screen at rt1 2.8, but the evaluation is inconsistent (gross 0.30,
   unsmoothed −0.55), so I dropped it. Peer takeover-day returns, peer short-interest changes and
   peer analyst rating counts over 5-21 days are all |t| < 2.

**Why I think it works where it does.** Earnings releases are the densest public
information about an industry's economics. Investors in a firm that has not reported read its
peers' releases slowly, all the more when the link is not a SIC code but a news co-mention or
product-text link. Plain peer return momentum is already arbitraged, or captured by industry
momentum; the information content of earnings days is not. The effect is slow (weeks), which
suits a low-turnover sleeve.

## Pitfalls and caveats

- **Benzinga table is a latest snapshot.** Actuals and consensus are final values. Release dates
  are revised to the actual date, so I never use Benzinga's *scheduled* dates: expected dates come
  from last year's announcements. Benzinga's consensus is the value at the release (known then).
  Pre-2013 consensus coverage is thin (≈ 6.5 surprises a day in 2012 against 14-15 later).
- **Announcement timing:** the 15:30 ET cutoff is conservative for a close-decision strategy.
  Pre-2015 Benzinga times are unreliable; `known_best` takes the 8-K session then.
- **Headline regexes** are crude: "raises … outlook" can be a third party's. They were not tuned
  on outcomes, but the class definitions were chosen after looking at titles.
- **own13f** starts mid-2013; the 2012 P&L of own13f alphas is empty.
- The industry-neutral screen zeroes sparse signals in singleton SIC2 groups. Pre-release signals
  (~100 names a day) are fragile for that reason; their market-neutral screens are weaker.
- `peer_mean` with zero-filled per-name sums gives every name with peers a value, which is
  intended (no news = 0). Names without any peers are NaN, and so out of the book.
- Toolkit: no bug found. A `relations` helper for "sum an event quantity over a window, per
  name" (`_event_build.event_window`) and a Graph union would be useful in the shared toolkit.
  For combos I averaged per-graph peer means instead.

## Ideas not done

- Weighting peer news by the peer's importance (market cap or analyst coverage) and by
  how recently the peer announced, instead of a box window.
- Using the full Benzinga news bodies to classify the *direction* of peer news beyond earnings,
  such as product recalls, FDA actions, contract wins and strikes.
- Peer guidance and EPS surprise from 8-K text (`filing_text` tone) for pre-2013 coverage.
- Conditioning B13 on ETF ownership (Bhojraj et al.): 13F/N-PORT data could give ETF ownership
  share, but N-PORT starts in 2019.

## Top 3 candidates

1. `rx_event_comp_news`: gross 1.19 (1.09 unsmoothed), net 0.65, turnover 0.039, IC t 5.1,
   max library corr 0.45 (hi52).
2. `rx_event_eanews_newsbz25_252`: gross 0.97 (0.88), net 0.53, turnover 0.025, max library
   corr 0.40 (mom_resid). It is the composite's main leg; keep both, or the composite alone.
3. `rx_event_eanewsz_newsbz_63`: gross 0.89 (0.92), net 0.31, turnover 0.036, max library corr
   0.21. It is the least correlated version (0.47 with #2), with stable years in 2018-19.

Independent weaker sleeves with near-zero correlation to everything else:
`rx_event_rating_own13f_63` (gross 0.83), `rx_event_pt_sic_21` (0.71) and
`rx_event_ea_own13f_pre` (0.67).

## Every fully evaluated alpha (sorted by gross Sharpe)

"kept" means still registered in `rx/event.py`. The dropped ones are duplicates (corr ≥ 0.7
with a kept one), a style proxy, or weak and inconsistent. Turnover is per day at the
chosen halflife. The correlations are those of net P&L.

| alpha | kept | sharpe_gross | gross h0 | sharpe_net | turnover | best hl | IC t (NW) | style_r2 | max lib corr | max corr, my kept alphas | net Sharpe by year 2012..2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rx_event_comp_news | yes | 1.19 | 1.09 | 0.65 | 0.039 | 10 | 5.12 | 0.20 | 0.45 (hi52) | 0.67 (rx_event_eanews_newsbz25_252) | 0.8 0.3 1.6 0.9 -0.3 0.9 1.0 0.2 |
| rx_event_eanews_newsbz25_252 | yes | 0.97 | 0.88 | 0.53 | 0.025 | 20 | 3.32 | 0.16 | 0.40 (mom_resid) | 0.67 (rx_event_comp_news) | 2.0 0.4 -0.5 1.0 -0.2 0.9 0.3 0.3 |
| rx_event_eanews_newsbz_126 | no | 0.96 | 0.70 | 0.47 | 0.029 | 20 | 2.59 | 0.08 | 0.26 (trade_size) | 0.72 (rx_event_eanews_newsbz25_252) | 1.3 1.9 -0.6 0.3 -0.1 0.0 0.4 1.0 |
| rx_event_eanewsz_newsbz_63 | yes | 0.89 | 0.92 | 0.31 | 0.036 | 20 | 2.53 | 0.04 | 0.21 (max5) | 0.47 (rx_event_eanews_newsbz25_252) | 0.8 0.3 -0.3 0.3 -0.3 0.1 0.7 0.9 |
| rx_event_rating_own13f_63 | yes | 0.83 | 0.42 | 0.33 | 0.029 | 20 | 0.77 | 0.02 | 0.12 (mom_ind_1m) | 0.10 (rx_event_guide_combo3_63) | nan 1.3 -1.0 1.7 0.1 -1.9 1.3 1.0 |
| rx_event_pt_sic_21 | yes | 0.71 | 0.55 | 0.36 | 0.050 | 20 | 1.80 | 0.01 | 0.13 (max5) | 0.12 (rx_event_eanews_tnic3_42) | 1.1 -1.1 0.9 0.9 1.7 -0.7 0.3 -1.2 |
| rx_event_ea_own13f_pre | yes | 0.67 | 0.78 | 0.13 | 0.046 | 2 | 2.57 | 0.01 | 0.09 (rev_1d) | 0.31 (rx_event_shock_own13f_5) | nan 1.5 -0.2 -1.0 0.4 -0.9 0.5 -1.2 |
| rx_event_guide_combo3_63 | yes | 0.64 | 0.78 | 0.09 | 0.040 | 10 | 3.46 | 0.15 | 0.36 (hi52) | 0.65 (rx_event_comp_news) | -0.5 -0.1 1.6 -0.2 -0.4 -0.7 1.5 -0.4 |
| rx_event_inssell_own13f_63 | no | 0.60 | 0.54 | 0.39 | 0.021 | 20 | 3.37 | 0.58 | 0.74 (value_composite) | 0.30 (rx_event_guide_combo3_63) | nan -0.1 0.5 1.1 -1.6 1.5 1.5 0.4 |
| rx_event_guide_tnic3_63 | no | 0.59 | 0.19 | 0.18 | 0.031 | 20 | 2.63 | 0.11 | 0.29 (hi52) | 0.63 (rx_event_guide_combo3_63) | -0.3 -0.0 0.4 -0.1 -0.7 1.1 2.1 -0.5 |
| rx_event_eps_tnic3k25_42 | yes | 0.40 | 0.24 | -0.04 | 0.039 | 20 | 3.49 | 0.04 | 0.21 (mom_ind_1m) | 0.33 (rx_event_comp_news) | -1.9 -0.9 0.8 0.3 -1.2 1.0 1.4 0.8 |
| rx_event_shock_own13f_5 | yes | 0.34 | 0.69 | -0.33 | 0.057 | 20 | 2.66 | 0.03 | 0.20 (max5) | 0.31 (rx_event_ea_own13f_pre) | nan 0.2 -0.0 -2.2 -0.5 0.8 0.5 -1.0 |
| rx_event_eps_tnic3_42 | no | 0.31 | 0.24 | -0.24 | 0.052 | 10 | 3.40 | 0.02 | 0.17 (mom_ind_1m) | 0.88 (rx_event_eps_tnic3k25_42) | -2.8 -0.5 0.8 0.1 -0.8 1.5 0.6 0.3 |
| rx_event_shock_tnic3_gap1 | yes | 0.31 | 0.24 | -0.50 | 0.076 | 2 | 4.21 | 0.09 | 0.34 (rev_5d) | 0.07 (rx_event_eanewsz_newsbz_63) | 1.6 0.0 -0.7 -3.4 -0.8 0.7 0.1 -1.0 |
| rx_event_k8neg_own13f_5 | no | 0.30 | -0.55 | -0.34 | 0.051 | 20 | 2.22 | 0.05 | 0.21 (value_composite) | 0.09 (rx_event_eanews_newsbz25_252) | nan -2.0 -1.9 -0.3 -0.2 1.2 -0.2 -0.1 |
| rx_event_eps_combo2_42 | no | 0.29 | 0.11 | -0.23 | 0.055 | 10 | 3.81 | 0.02 | 0.20 (mom_ind_1m) | 0.76 (rx_event_eps_tnic3k25_42) | -1.9 -0.8 1.1 -0.4 -0.4 0.9 -0.0 0.2 |
| rx_event_ea_sicall_fade5 | no | 0.25 | 0.07 | -0.41 | 0.072 | 20 | 0.46 | 0.11 | 0.35 (ea_return) | 0.14 (rx_event_eanews_tnic3_42) | -0.9 -0.1 -1.4 0.9 -0.6 -0.3 -0.7 -0.4 |
| rx_event_ea_sicall_fade21 | no | 0.25 | -0.09 | -0.29 | 0.057 | 20 | 0.30 | 0.14 | 0.39 (ea_return) | 0.17 (rx_event_eanews_tnic3_42) | -2.2 -1.0 -0.7 1.5 -1.0 0.9 0.8 -0.7 |
| rx_event_ea_tnic3_pre | no | 0.23 | -0.07 | -0.20 | 0.033 | 10 | 2.40 | 0.03 | 0.14 (ebit_ev) | 0.36 (rx_event_eanews_tnic3_42) | -1.2 -0.2 0.3 0.3 0.1 0.9 -1.2 -0.3 |
| rx_event_eps_sic_63 | no | 0.23 | -0.05 | -0.17 | 0.038 | 10 | 2.59 | 0.03 | 0.16 (mom_ind_1m) | 0.34 (rx_event_eps_tnic3k25_42) | -0.1 -1.9 1.3 -0.7 0.3 0.7 -0.4 -0.9 |
| rx_event_k8tk_newsbz_21 | no | 0.18 | 0.01 | -0.25 | 0.027 | 20 | 1.04 | 0.03 | 0.11 (abn_volume) | 0.14 (rx_event_guide_combo3_63) | 0.2 0.4 0.8 0.9 -1.2 -1.8 -1.0 -0.2 |
| rx_event_eanews_tnic3_42 | yes | 0.13 | 0.61 | -0.44 | 0.045 | 20 | 2.41 | 0.05 | 0.19 (value_composite) | 0.24 (rx_event_eanewsz_newsbz_63) | -1.5 0.3 -0.7 -0.1 -0.5 0.6 -1.5 0.0 |
| rx_event_ea_sic_fade | no | -0.02 | 0.29 | -0.59 | 0.053 | 20 | 1.44 | 0.02 | 0.13 (div_month) | 0.20 (rx_event_eanews_tnic3_42) | -0.5 -1.0 -1.4 -1.0 -0.2 0.5 -0.2 -1.1 |
| rx_event_shock_newsbz_gap1 | no | -0.05 | 0.19 | -0.57 | 0.052 | 10 | 3.41 | 0.19 | 0.42 (hi52) | 0.23 (rx_event_shock_tnic3_gap1) | 0.2 -0.0 -0.4 -0.9 -0.2 -0.5 -0.8 -1.3 |
| rx_event_shock_newsbz_1 | yes | -0.10 | 0.54 | -0.52 | 0.042 | 20 | 1.13 | 0.04 | 0.25 (rev_on_5d) | 0.22 (rx_event_eanewsz_newsbz_63) | -2.2 0.5 -0.3 0.2 -0.4 -2.4 -0.7 0.6 |
| rx_event_induced_tnic3 | no | -0.23 | -0.06 | -0.61 | 0.031 | 20 | -1.02 | 0.10 | 0.31 (frog) | 0.18 (rx_event_comp_news) | -0.6 -3.4 -0.5 0.8 -1.1 -0.3 0.4 -0.3 |

## Everything screened

The IC and residual IC (`ric`, after own 1/5/21-day reversal, 12-1 momentum, and industry 1- and 12-month momentum) are ×100, with overlap-corrected t in brackets. The neutral column is the screen's neutralisation. The signs are as traded: positive means the bet in the "bet" column works. "fill0" or "all names" signals give 0 to names without a peer event.

| # | screen | graph | bet | expression | params | neutral | names/day | ic1 (t) | ic5 (t) | ic21 (t) | ric1 (t) | ric5 (t) | ric21 (t) | corr rev1 | corr rev5 | autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | b13B_sic_ar0_w5 | sic | propagate | peer ann AR0 mean, all names | W=5,k=None | industry | 531 | -0.22 (-1.0) | -0.42 (-0.9) | -0.14 (-0.2) | -0.42 (-2.3) | -0.26 (-0.6) | -0.11 (-0.1) | 0.03 | 0.11 | 0.67 |
| 2 | b13B_sic_ar0_w5_exp | sic | propagate | peer ann AR0 mean, own expected in 10d | W=5,k=None | industry | 120 | 0.10 (0.3) | -0.38 (-0.5) | -0.86 (-0.6) | 0.23 (0.7) | -0.24 (-0.3) | -0.43 (-0.3) | -0.02 | -0.05 | 0.59 |
| 3 | b13B_sic_ar0_w5_nonann | sic | propagate | peer ann AR0 mean, own not announced 40d | W=5,k=None | industry | 188 | 0.19 (0.6) | -0.56 (-0.8) | -0.26 (-0.2) | 0.12 (0.4) | -0.06 (-0.1) | 0.18 (0.1) | -0.02 | -0.04 | 0.62 |
| 4 | b13A_sic_ind_w5_exp | sic | revert | minus own AR on peer-ann days, own expected | W=5,k=None | industry | 119 | 1.06 (3.1) | 0.45 (0.6) | 0.18 (0.1) | -0.14 (-0.5) | -0.73 (-1.1) | -0.61 (-0.5) | 0.29 | 0.62 | 0.77 |
| 5 | b13A_sic_ind_w5_nonann | sic | revert | minus own AR on peer-ann days, own not announced | W=5,k=None | industry | 188 | 1.02 (3.6) | 0.59 (0.9) | 0.07 (0.1) | 0.11 (0.5) | 0.14 (0.3) | -0.21 (-0.2) | 0.27 | 0.58 | 0.79 |
| 6 | b13B_sic_ar0_w10 | sic | propagate | peer ann AR0 mean, all names | W=10,k=None | industry | 662 | 0.14 (0.9) | -0.25 (-0.7) | -0.35 (-0.5) | -0.07 (-0.5) | -0.33 (-1.0) | -0.36 (-0.6) | 0.02 | 0.08 | 0.80 |
| 7 | b13B_sic_ar0_w10_exp | sic | propagate | peer ann AR0 mean, own expected in 10d | W=10,k=None | industry | 133 | 0.39 (1.1) | -0.52 (-0.7) | -1.38 (-1.0) | 0.26 (0.8) | -0.62 (-0.9) | -1.26 (-0.9) | -0.01 | -0.04 | 0.73 |
| 8 | b13B_sic_ar0_w10_nonann | sic | propagate | peer ann AR0 mean, own not announced 40d | W=10,k=None | industry | 223 | 0.19 (0.7) | -0.52 (-0.9) | -0.56 (-0.5) | 0.19 (0.8) | -0.57 (-1.0) | -0.27 (-0.3) | -0.01 | -0.02 | 0.76 |
| 9 | b13A_sic_ind_w10_exp | sic | revert | minus own AR on peer-ann days, own expected | W=10,k=None | industry | 133 | 0.47 (1.5) | 0.14 (0.2) | 0.23 (0.2) | -0.26 (-0.9) | -0.37 (-0.6) | -0.20 (-0.2) | 0.21 | 0.41 | 0.85 |
| 10 | b13A_sic_ind_w10_nonann | sic | revert | minus own AR on peer-ann days, own not announced | W=10,k=None | industry | 222 | 0.54 (2.2) | 0.45 (0.8) | 0.53 (0.5) | 0.04 (0.2) | -0.08 (-0.2) | 0.08 (0.1) | 0.17 | 0.36 | 0.87 |
| 11 | b13B_sic_eps_w10 | sic | propagate | peer ann EPS surprise/price mean | W=10,k=None | industry | 546 | -0.17 (-0.8) | 0.21 (0.5) | -0.33 (-0.5) | 0.01 (0.0) | 0.35 (0.9) | -0.37 (-0.5) | 0.01 | 0.03 | 0.80 |
| 12 | b13B_sic_eps_w10_nonann | sic | propagate | peer EPS surprise, own not announced | W=10,k=None | industry | 172 | 0.32 (1.0) | 0.90 (1.4) | 1.04 (0.8) | 0.39 (1.4) | 0.93 (1.6) | 0.56 (0.5) | -0.00 | -0.00 | 0.75 |
| 13 | b13AB_sic_gap_w10_nonann | sic | propagate | peer ann AR minus own induced AR, own not announced | W=10,k=None | industry | 222 | 0.71 (2.9) | 0.47 (0.9) | 0.30 (0.3) | 0.15 (0.7) | -0.15 (-0.3) | -0.12 (-0.1) | 0.16 | 0.34 | 0.86 |
| 14 | b13B_sic_ar0_w21 | sic | propagate | peer ann AR0 mean, all names | W=21,k=None | industry | 805 | -0.08 (-0.6) | -0.36 (-1.4) | -0.67 (-1.3) | -0.32 (-2.5) | -0.53 (-1.9) | -0.87 (-1.6) | 0.02 | 0.06 | 0.88 |
| 15 | b13B_sic_ar0_w21_exp | sic | propagate | peer ann AR0 mean, own expected in 10d | W=21,k=None | industry | 147 | -0.08 (-0.3) | -0.87 (-1.3) | -0.93 (-0.7) | 0.28 (1.0) | -0.67 (-1.0) | -0.65 (-0.5) | -0.01 | -0.02 | 0.80 |
| 16 | b13B_sic_ar0_w21_nonann | sic | propagate | peer ann AR0 mean, own not announced 40d | W=21,k=None | industry | 262 | -0.20 (-0.9) | -0.25 (-0.5) | -0.34 (-0.3) | 0.15 (0.6) | -0.33 (-0.6) | -0.33 (-0.3) | -0.01 | -0.02 | 0.83 |
| 17 | b13A_sic_ind_w21_exp | sic | revert | minus own AR on peer-ann days, own expected | W=21,k=None | industry | 147 | 1.07 (3.6) | 0.66 (1.0) | 0.84 (0.6) | 0.36 (1.4) | 0.12 (0.2) | 0.16 (0.1) | 0.13 | 0.28 | 0.91 |
| 18 | b13A_sic_ind_w21_nonann | sic | revert | minus own AR on peer-ann days, own not announced | W=21,k=None | industry | 261 | 0.59 (2.6) | 0.68 (1.3) | 0.76 (0.7) | 0.20 (1.0) | 0.22 (0.5) | 0.33 (0.4) | 0.12 | 0.24 | 0.92 |
| 19 | b13B_sic_ar0_w5 | sic | propagate | peer ann AR0 mean, all names | W=5,k=10 | industry | 347 | -0.07 (-0.2) | -0.19 (-0.3) | -0.36 (-0.3) | -0.37 (-1.7) | -0.40 (-0.8) | -0.43 (-0.4) | 0.01 | 0.04 | 0.71 |
| 20 | b13B_sic_ar0_w5_exp | sic | propagate | peer ann AR0 mean, own expected in 10d | W=5,k=10 | industry | 86 | 0.44 (1.1) | 0.07 (0.1) | -0.64 (-0.4) | 0.40 (1.2) | 0.02 (0.0) | -0.86 (-0.5) | -0.02 | -0.04 | 0.71 |
| 21 | b13B_sic_ar0_w5_nonann | sic | propagate | peer ann AR0 mean, own not announced 40d | W=5,k=10 | industry | 122 | -0.31 (-0.8) | -0.39 (-0.5) | -1.20 (-0.7) | -0.27 (-0.8) | -0.43 (-0.6) | -0.81 (-0.6) | -0.01 | -0.03 | 0.72 |
| 22 | b13A_sic_ind_w5_exp | sic | revert | minus own AR on peer-ann days, own expected | W=5,k=10 | industry | 85 | 0.96 (2.8) | 0.61 (0.8) | -0.25 (-0.2) | 0.02 (0.1) | -0.53 (-0.7) | -0.91 (-0.6) | 0.25 | 0.46 | 0.81 |
| 23 | b13A_sic_ind_w5_nonann | sic | revert | minus own AR on peer-ann days, own not announced | W=5,k=10 | industry | 121 | 0.66 (2.1) | 0.70 (1.0) | -0.29 (-0.2) | -0.15 (-0.5) | 0.03 (0.0) | -0.83 (-0.7) | 0.23 | 0.45 | 0.85 |
| 24 | b13B_sic_ar0_w10 | sic | propagate | peer ann AR0 mean, all names | W=10,k=10 | industry | 490 | -0.08 (-0.4) | 0.07 (0.2) | -0.37 (-0.4) | -0.21 (-1.2) | -0.16 (-0.4) | -0.40 (-0.5) | 0.01 | 0.03 | 0.85 |
| 25 | b13B_sic_ar0_w10_exp | sic | propagate | peer ann AR0 mean, own expected in 10d | W=10,k=10 | industry | 102 | 0.10 (0.3) | -0.81 (-1.0) | -1.73 (-1.1) | 0.37 (1.1) | -0.78 (-1.1) | -1.62 (-1.1) | -0.02 | -0.03 | 0.82 |
| 26 | b13B_sic_ar0_w10_nonann | sic | propagate | peer ann AR0 mean, own not announced 40d | W=10,k=10 | industry | 155 | 0.07 (0.2) | 0.01 (0.0) | -1.08 (-0.9) | 0.19 (0.7) | -0.29 (-0.5) | -0.86 (-0.7) | -0.01 | -0.02 | 0.83 |
| 27 | b13A_sic_ind_w10_exp | sic | revert | minus own AR on peer-ann days, own expected | W=10,k=10 | industry | 102 | 0.58 (1.9) | 0.82 (1.2) | 0.35 (0.2) | 0.06 (0.2) | 0.19 (0.3) | -0.22 (-0.2) | 0.17 | 0.31 | 0.88 |
| 28 | b13A_sic_ind_w10_nonann | sic | revert | minus own AR on peer-ann days, own not announced | W=10,k=10 | industry | 154 | 0.62 (2.4) | 0.60 (1.0) | 0.09 (0.1) | 0.18 (0.8) | 0.25 (0.5) | -0.13 (-0.1) | 0.14 | 0.28 | 0.90 |
| 29 | b13B_sic_eps_w10 | sic | propagate | peer ann EPS surprise/price mean | W=10,k=10 | industry | 405 | 0.04 (0.2) | 0.00 (0.0) | 0.17 (0.2) | -0.18 (-0.8) | 0.01 (0.0) | 0.15 (0.2) | 0.01 | 0.01 | 0.84 |
| 30 | b13B_sic_eps_w10_nonann | sic | propagate | peer EPS surprise, own not announced | W=10,k=10 | industry | 117 | -0.02 (-0.1) | 0.23 (0.3) | 0.22 (0.1) | 0.12 (0.4) | 0.27 (0.4) | -0.06 (-0.0) | 0.00 | -0.01 | 0.81 |
| 31 | b13AB_sic_gap_w10_nonann | sic | propagate | peer ann AR minus own induced AR, own not announced | W=10,k=10 | industry | 154 | 0.42 (1.6) | 0.06 (0.1) | -0.19 (-0.2) | 0.19 (0.8) | -0.31 (-0.6) | -0.43 (-0.4) | 0.10 | 0.19 | 0.87 |
| 32 | b13B_sic_ar0_w21 | sic | propagate | peer ann AR0 mean, all names | W=21,k=10 | industry | 685 | -0.21 (-1.6) | -0.36 (-1.2) | -0.05 (-0.1) | -0.21 (-1.6) | -0.24 (-0.8) | -0.01 (-0.0) | 0.00 | 0.02 | 0.92 |
| 33 | b13B_sic_ar0_w21_exp | sic | propagate | peer ann AR0 mean, own expected in 10d | W=21,k=10 | industry | 120 | -0.14 (-0.5) | -0.82 (-1.1) | -0.81 (-0.6) | 0.16 (0.5) | -0.90 (-1.3) | -0.95 (-0.7) | -0.01 | -0.02 | 0.88 |
| 34 | b13B_sic_ar0_w21_nonann | sic | propagate | peer ann AR0 mean, own not announced 40d | W=21,k=10 | industry | 199 | -0.33 (-1.4) | -0.52 (-1.0) | 0.21 (0.2) | -0.07 (-0.3) | -0.36 (-0.7) | -0.05 (-0.0) | -0.00 | -0.01 | 0.90 |
| 35 | b13A_sic_ind_w21_exp | sic | revert | minus own AR on peer-ann days, own expected | W=21,k=10 | industry | 120 | 0.85 (2.9) | 0.96 (1.5) | 0.36 (0.3) | 0.36 (1.3) | 0.24 (0.4) | -0.33 (-0.3) | 0.11 | 0.22 | 0.92 |
| 36 | b13A_sic_ind_w21_nonann | sic | revert | minus own AR on peer-ann days, own not announced | W=21,k=10 | industry | 199 | 0.46 (2.0) | 0.42 (0.8) | -0.53 (-0.5) | 0.09 (0.4) | 0.23 (0.5) | -0.75 (-0.8) | 0.09 | 0.17 | 0.93 |
| 37 | b13B_tnic3_ar0_w5 | tnic3 | propagate | peer ann AR0 mean, all names | W=5,k=10 | industry | 262 | -0.12 (-0.6) | -0.31 (-0.6) | -0.33 (-0.3) | 0.00 (0.0) | -0.36 (-0.8) | -0.30 (-0.3) | -0.02 | -0.02 | 0.79 |
| 38 | b13B_tnic3_ar0_w5_exp | tnic3 | propagate | peer ann AR0 mean, own expected in 10d | W=5,k=10 | industry | 68 | 0.37 (1.0) | -0.19 (-0.3) | -0.75 (-0.5) | 0.78 (2.2) | 0.33 (0.4) | -0.15 (-0.1) | -0.05 | -0.09 | 0.77 |
| 39 | b13B_tnic3_ar0_w5_nonann | tnic3 | propagate | peer ann AR0 mean, own not announced 40d | W=5,k=10 | industry | 93 | 0.09 (0.2) | -0.29 (-0.4) | -0.65 (-0.5) | 0.26 (0.8) | 0.17 (0.3) | -0.15 (-0.1) | -0.04 | -0.07 | 0.79 |
| 40 | b13A_tnic3_ind_w5_exp | tnic3 | revert | minus own AR on peer-ann days, own expected | W=5,k=10 | industry | 67 | 0.27 (0.8) | 0.65 (0.8) | 1.09 (0.6) | -0.90 (-2.6) | -0.63 (-0.8) | 0.37 (0.2) | 0.26 | 0.44 | 0.80 |
| 41 | b13A_tnic3_ind_w5_nonann | tnic3 | revert | minus own AR on peer-ann days, own not announced | W=5,k=10 | industry | 92 | 0.43 (1.3) | 0.38 (0.5) | 0.23 (0.1) | -0.35 (-1.1) | -0.38 (-0.5) | -0.34 (-0.2) | 0.23 | 0.42 | 0.83 |
| 42 | b13B_tnic3_ar0_w10 | tnic3 | propagate | peer ann AR0 mean, all names | W=10,k=10 | industry | 379 | 0.19 (1.2) | 0.03 (0.1) | 0.22 (0.3) | 0.17 (1.1) | -0.07 (-0.2) | 0.07 (0.1) | -0.01 | -0.02 | 0.89 |
| 43 | b13B_tnic3_ar0_w10_exp | tnic3 | propagate | peer ann AR0 mean, own expected in 10d | W=10,k=10 | industry | 81 | 0.29 (0.9) | -0.21 (-0.3) | -0.52 (-0.4) | 0.74 (2.4) | 0.37 (0.5) | 0.05 (0.0) | -0.03 | -0.06 | 0.85 |
| 44 | b13B_tnic3_ar0_w10_nonann | tnic3 | propagate | peer ann AR0 mean, own not announced 40d | W=10,k=10 | industry | 119 | 0.47 (1.6) | 0.20 (0.3) | -0.05 (-0.0) | 0.48 (1.7) | 0.44 (0.7) | 0.22 (0.2) | -0.03 | -0.05 | 0.87 |
| 45 | b13A_tnic3_ind_w10_exp | tnic3 | revert | minus own AR on peer-ann days, own expected | W=10,k=10 | industry | 81 | 0.37 (1.1) | 0.47 (0.7) | 0.49 (0.3) | -0.46 (-1.5) | -0.42 (-0.6) | -0.38 (-0.3) | 0.18 | 0.31 | 0.87 |
| 46 | b13A_tnic3_ind_w10_nonann | tnic3 | revert | minus own AR on peer-ann days, own not announced | W=10,k=10 | industry | 118 | 0.19 (0.7) | 0.40 (0.6) | 0.36 (0.3) | 0.14 (0.5) | 0.04 (0.1) | -0.08 (-0.1) | 0.15 | 0.26 | 0.89 |
| 47 | b13B_tnic3_eps_w10 | tnic3 | propagate | peer ann EPS surprise/price mean | W=10,k=10 | industry | 307 | -0.11 (-0.6) | -0.06 (-0.1) | -0.21 (-0.2) | 0.07 (0.4) | -0.02 (-0.1) | -0.45 (-0.5) | -0.00 | 0.00 | 0.88 |
| 48 | b13B_tnic3_eps_w10_nonann | tnic3 | propagate | peer EPS surprise, own not announced | W=10,k=10 | industry | 87 | 0.00 (0.0) | 0.17 (0.2) | -0.03 (-0.0) | 0.30 (0.9) | 0.39 (0.5) | 0.16 (0.1) | -0.00 | -0.01 | 0.86 |
| 49 | b13AB_tnic3_gap_w10_nonann | tnic3 | propagate | peer ann AR minus own induced AR, own not announced | W=10,k=10 | industry | 118 | 0.36 (1.3) | 0.19 (0.3) | 0.21 (0.2) | 0.34 (1.2) | 0.37 (0.6) | -0.01 (-0.0) | 0.05 | 0.10 | 0.87 |
| 50 | b13B_tnic3_ar0_w21 | tnic3 | propagate | peer ann AR0 mean, all names | W=21,k=10 | industry | 547 | 0.18 (1.5) | 0.13 (0.5) | 0.51 (0.9) | 0.16 (1.4) | 0.06 (0.2) | 0.33 (0.6) | -0.01 | -0.01 | 0.93 |
| 51 | b13B_tnic3_ar0_w21_exp | tnic3 | propagate | peer ann AR0 mean, own expected in 10d | W=21,k=10 | industry | 96 | 0.77 (2.5) | 0.15 (0.2) | 0.07 (0.0) | 1.11 (3.8) | 0.62 (1.0) | 0.33 (0.2) | -0.02 | -0.05 | 0.90 |
| 52 | b13B_tnic3_ar0_w21_nonann | tnic3 | propagate | peer ann AR0 mean, own not announced 40d | W=21,k=10 | industry | 152 | 0.21 (0.9) | 0.25 (0.5) | 0.43 (0.4) | 0.44 (1.9) | 0.46 (0.9) | 0.73 (0.7) | -0.02 | -0.04 | 0.91 |
| 53 | b13A_tnic3_ind_w21_exp | tnic3 | revert | minus own AR on peer-ann days, own expected | W=21,k=10 | industry | 96 | 0.40 (1.3) | 1.01 (1.5) | 0.60 (0.4) | -0.20 (-0.7) | 0.13 (0.2) | -0.09 (-0.1) | 0.12 | 0.22 | 0.91 |
| 54 | b13A_tnic3_ind_w21_nonann | tnic3 | revert | minus own AR on peer-ann days, own not announced | W=21,k=10 | industry | 151 | 0.17 (0.7) | 0.12 (0.2) | 0.15 (0.1) | -0.29 (-1.3) | -0.34 (-0.7) | 0.04 (0.0) | 0.09 | 0.17 | 0.92 |
| 55 | b13B_news_bz_ar0_w5 | news_bz | propagate | peer ann AR0 mean, all names | W=5,k=10 | industry | 342 | 0.06 (0.4) | 0.17 (0.4) | -0.06 (-0.1) | 0.11 (0.7) | 0.24 (0.7) | 0.07 (0.1) | -0.01 | -0.02 | 0.83 |
| 56 | b13B_news_bz_ar0_w5_exp | news_bz | propagate | peer ann AR0 mean, own expected in 10d | W=5,k=10 | industry | 86 | 0.58 (2.1) | -0.25 (-0.4) | -0.86 (-0.6) | 0.50 (1.7) | -0.26 (-0.4) | -0.31 (-0.2) | -0.04 | -0.07 | 0.79 |
| 57 | b13B_news_bz_ar0_w5_nonann | news_bz | propagate | peer ann AR0 mean, own not announced 40d | W=5,k=10 | industry | 129 | 0.19 (0.8) | -0.25 (-0.4) | -0.30 (-0.2) | 0.20 (0.8) | -0.40 (-0.7) | -0.01 (-0.0) | -0.03 | -0.05 | 0.81 |
| 58 | b13A_news_bz_ind_w5_exp | news_bz | revert | minus own AR on peer-ann days, own expected | W=5,k=10 | industry | 85 | 0.68 (2.1) | 0.72 (1.0) | 0.34 (0.2) | -0.26 (-0.8) | -0.07 (-0.1) | 0.06 (0.0) | 0.22 | 0.41 | 0.80 |
| 59 | b13A_news_bz_ind_w5_nonann | news_bz | revert | minus own AR on peer-ann days, own not announced | W=5,k=10 | industry | 128 | 0.31 (1.1) | 0.28 (0.5) | 0.22 (0.2) | -0.02 (-0.1) | 0.05 (0.1) | 0.10 (0.1) | 0.20 | 0.40 | 0.83 |
| 60 | b13B_news_bz_ar0_w10 | news_bz | propagate | peer ann AR0 mean, all names | W=10,k=10 | industry | 493 | 0.13 (1.1) | 0.36 (1.3) | 0.04 (0.1) | 0.22 (1.8) | 0.50 (1.8) | 0.18 (0.3) | -0.01 | -0.02 | 0.90 |
| 61 | b13B_news_bz_ar0_w10_exp | news_bz | propagate | peer ann AR0 mean, own expected in 10d | W=10,k=10 | industry | 105 | 0.64 (2.4) | -0.43 (-0.7) | -0.17 (-0.1) | 0.47 (1.7) | -0.59 (-1.0) | 0.09 (0.1) | -0.03 | -0.05 | 0.86 |
| 62 | b13B_news_bz_ar0_w10_nonann | news_bz | propagate | peer ann AR0 mean, own not announced 40d | W=10,k=10 | industry | 166 | 0.25 (1.1) | -0.07 (-0.1) | -0.11 (-0.1) | 0.28 (1.3) | -0.20 (-0.4) | 0.02 (0.0) | -0.02 | -0.04 | 0.88 |
| 63 | b13A_news_bz_ind_w10_exp | news_bz | revert | minus own AR on peer-ann days, own expected | W=10,k=10 | industry | 104 | 0.41 (1.4) | 0.58 (0.9) | -0.09 (-0.1) | -0.13 (-0.5) | 0.18 (0.3) | -0.40 (-0.3) | 0.15 | 0.27 | 0.87 |
| 64 | b13A_news_bz_ind_w10_nonann | news_bz | revert | minus own AR on peer-ann days, own not announced | W=10,k=10 | industry | 166 | 0.07 (0.3) | 0.14 (0.3) | 0.71 (0.7) | -0.16 (-0.7) | -0.14 (-0.3) | 0.54 (0.5) | 0.13 | 0.25 | 0.89 |
| 65 | b13B_news_bz_eps_w10 | news_bz | propagate | peer ann EPS surprise/price mean | W=10,k=10 | industry | 414 | 0.05 (0.3) | 0.31 (1.0) | 0.22 (0.3) | 0.02 (0.1) | 0.38 (1.2) | 0.22 (0.3) | -0.00 | -0.01 | 0.90 |
| 66 | b13B_news_bz_eps_w10_nonann | news_bz | propagate | peer EPS surprise, own not announced | W=10,k=10 | industry | 130 | -0.12 (-0.5) | 0.08 (0.1) | -0.09 (-0.1) | -0.06 (-0.2) | 0.13 (0.2) | 0.23 (0.2) | -0.00 | -0.01 | 0.88 |
| 67 | b13AB_news_bz_gap_w10_nonann | news_bz | propagate | peer ann AR minus own induced AR, own not announced | W=10,k=10 | industry | 166 | 0.42 (1.9) | -0.05 (-0.1) | 0.28 (0.3) | 0.25 (1.1) | -0.31 (-0.6) | 0.23 (0.2) | 0.04 | 0.09 | 0.88 |
| 68 | b13B_news_bz_ar0_w21 | news_bz | propagate | peer ann AR0 mean, all names | W=21,k=10 | industry | 687 | 0.02 (0.2) | -0.11 (-0.6) | 0.12 (0.3) | 0.07 (0.8) | -0.04 (-0.2) | 0.29 (0.7) | -0.01 | -0.02 | 0.94 |
| 69 | b13B_news_bz_ar0_w21_exp | news_bz | propagate | peer ann AR0 mean, own expected in 10d | W=21,k=10 | industry | 122 | 0.00 (0.0) | -0.43 (-0.7) | 0.52 (0.4) | 0.07 (0.3) | -0.53 (-0.9) | 0.59 (0.4) | -0.02 | -0.04 | 0.91 |
| 70 | b13B_news_bz_ar0_w21_nonann | news_bz | propagate | peer ann AR0 mean, own not announced 40d | W=21,k=10 | industry | 208 | -0.10 (-0.5) | -0.37 (-0.9) | -0.21 (-0.2) | -0.26 (-1.3) | -0.44 (-1.0) | 0.22 (0.2) | -0.01 | -0.03 | 0.92 |
| 71 | b13A_news_bz_ind_w21_exp | news_bz | revert | minus own AR on peer-ann days, own expected | W=21,k=10 | industry | 121 | 0.74 (2.7) | 1.15 (1.8) | 0.47 (0.4) | 0.50 (1.9) | 0.59 (1.0) | -0.45 (-0.4) | 0.09 | 0.18 | 0.91 |
| 72 | b13A_news_bz_ind_w21_nonann | news_bz | revert | minus own AR on peer-ann days, own not announced | W=21,k=10 | industry | 207 | 0.37 (1.8) | 0.26 (0.5) | 0.69 (0.7) | 0.31 (1.5) | 0.31 (0.7) | 0.43 (0.5) | 0.08 | 0.16 | 0.93 |
| 73 | b13B_own13f_ar0_w5 | own13f | propagate | peer ann AR0 mean, all names | W=5,k=10 | industry | 326 | 0.18 (1.0) | -0.00 (-0.0) | 0.04 (0.0) | -0.09 (-0.5) | -0.30 (-0.7) | -0.07 (-0.1) | -0.01 | -0.01 | 0.83 |
| 74 | b13B_own13f_ar0_w5_exp | own13f | propagate | peer ann AR0 mean, own expected in 10d | W=5,k=10 | industry | 79 | 0.31 (1.0) | 0.43 (0.6) | -0.42 (-0.3) | 0.42 (1.4) | 0.32 (0.5) | -0.29 (-0.2) | -0.02 | -0.03 | 0.79 |
| 75 | b13B_own13f_ar0_w5_nonann | own13f | propagate | peer ann AR0 mean, own not announced 40d | W=5,k=10 | industry | 115 | -0.01 (-0.0) | -0.06 (-0.1) | -0.35 (-0.2) | 0.03 (0.1) | -0.15 (-0.2) | -0.73 (-0.5) | -0.01 | -0.03 | 0.81 |
| 76 | b13A_own13f_ind_w5_exp | own13f | revert | minus own AR on peer-ann days, own expected | W=5,k=10 | industry | 79 | 0.54 (1.4) | 0.10 (0.1) | 0.31 (0.2) | 0.08 (0.2) | -0.23 (-0.3) | -0.76 (-0.5) | 0.22 | 0.42 | 0.80 |
| 77 | b13A_own13f_ind_w5_nonann | own13f | revert | minus own AR on peer-ann days, own not announced | W=5,k=10 | industry | 114 | 0.92 (2.7) | 0.45 (0.7) | 0.80 (0.6) | 0.34 (1.2) | -0.05 (-0.1) | 0.04 (0.0) | 0.20 | 0.39 | 0.83 |
| 78 | b13B_own13f_ar0_w10 | own13f | propagate | peer ann AR0 mean, all names | W=10,k=10 | industry | 462 | 0.12 (0.8) | -0.00 (-0.0) | 0.00 (0.0) | 0.17 (1.2) | 0.05 (0.2) | 0.08 (0.1) | -0.01 | -0.01 | 0.90 |
| 79 | b13B_own13f_ar0_w10_exp | own13f | propagate | peer ann AR0 mean, own expected in 10d | W=10,k=10 | industry | 93 | 0.61 (2.0) | 0.81 (1.2) | -0.67 (-0.5) | 0.73 (2.4) | 0.53 (0.7) | -0.83 (-0.6) | -0.02 | -0.03 | 0.85 |
| 80 | b13B_own13f_ar0_w10_nonann | own13f | propagate | peer ann AR0 mean, own not announced 40d | W=10,k=10 | industry | 144 | 0.22 (0.9) | 0.33 (0.6) | -0.02 (-0.0) | 0.31 (1.3) | 0.43 (0.8) | 0.04 (0.0) | -0.01 | -0.02 | 0.88 |
| 81 | b13A_own13f_ind_w10_exp | own13f | revert | minus own AR on peer-ann days, own expected | W=10,k=10 | industry | 93 | 0.45 (1.4) | 0.31 (0.4) | 0.31 (0.2) | 0.38 (1.2) | 0.01 (0.0) | -0.83 (-0.6) | 0.15 | 0.27 | 0.87 |
| 82 | b13A_own13f_ind_w10_nonann | own13f | revert | minus own AR on peer-ann days, own not announced | W=10,k=10 | industry | 143 | 0.12 (0.4) | 0.02 (0.0) | 0.14 (0.1) | 0.05 (0.2) | -0.28 (-0.6) | -0.47 (-0.4) | 0.12 | 0.23 | 0.89 |
| 83 | b13B_own13f_eps_w10 | own13f | propagate | peer ann EPS surprise/price mean | W=10,k=10 | industry | 420 | 0.00 (0.0) | -0.32 (-0.9) | 0.36 (0.5) | -0.07 (-0.4) | -0.55 (-1.5) | 0.06 (0.1) | 0.00 | 0.00 | 0.90 |
| 84 | b13B_own13f_eps_w10_nonann | own13f | propagate | peer EPS surprise, own not announced | W=10,k=10 | industry | 121 | 0.00 (0.0) | -0.97 (-1.5) | 0.60 (0.5) | -0.02 (-0.1) | -0.70 (-1.1) | 0.63 (0.4) | -0.00 | -0.01 | 0.88 |
| 85 | b13AB_own13f_gap_w10_nonann | own13f | propagate | peer ann AR minus own induced AR, own not announced | W=10,k=10 | industry | 143 | 0.18 (0.7) | 0.04 (0.1) | -0.00 (-0.0) | 0.29 (1.2) | 0.09 (0.2) | -0.08 (-0.1) | 0.05 | 0.11 | 0.88 |
| 86 | b13B_own13f_ar0_w21 | own13f | propagate | peer ann AR0 mean, all names | W=21,k=10 | industry | 640 | 0.14 (1.3) | 0.25 (1.0) | 0.48 (1.0) | 0.09 (0.9) | 0.19 (0.8) | 0.41 (0.9) | -0.00 | -0.01 | 0.93 |
| 87 | b13B_own13f_ar0_w21_exp | own13f | propagate | peer ann AR0 mean, own expected in 10d | W=21,k=10 | industry | 110 | 0.61 (2.2) | 0.36 (0.5) | 0.13 (0.1) | 0.41 (1.4) | 0.31 (0.5) | -0.17 (-0.1) | -0.01 | -0.02 | 0.90 |
| 88 | b13B_own13f_ar0_w21_nonann | own13f | propagate | peer ann AR0 mean, own not announced 40d | W=21,k=10 | industry | 191 | 0.20 (1.0) | 0.20 (0.4) | 0.51 (0.5) | 0.30 (1.3) | 0.51 (1.0) | 0.66 (0.6) | -0.01 | -0.02 | 0.92 |
| 89 | b13A_own13f_ind_w21_exp | own13f | revert | minus own AR on peer-ann days, own expected | W=21,k=10 | industry | 109 | 0.22 (0.7) | -0.25 (-0.4) | -0.46 (-0.3) | 0.31 (1.1) | -0.02 (-0.0) | -1.34 (-1.0) | 0.10 | 0.18 | 0.91 |
| 90 | b13A_own13f_ind_w21_nonann | own13f | revert | minus own AR on peer-ann days, own not announced | W=21,k=10 | industry | 190 | 0.13 (0.6) | -0.21 (-0.4) | -0.05 (-0.1) | 0.11 (0.5) | -0.26 (-0.5) | -0.76 (-0.8) | 0.08 | 0.15 | 0.92 |
| 91 | b14_sic_peer_shock_d1 | sic | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=1,k=10 | industry | 91 | -0.61 (-1.6) | 0.10 (0.1) | -0.22 (-0.1) | -0.54 (-1.6) | 0.12 (0.2) | 0.19 (0.1) | -0.04 | -0.01 | -0.00 |
| 92 | b14_sic_gap_d1 | sic | propagate | peer shock minus own resid over D (event-day spread) | D=1,k=10 | industry | 91 | 0.56 (1.5) | 0.63 (0.8) | 0.57 (0.4) | -0.28 (-0.7) | -0.65 (-0.8) | 0.12 (0.1) | 0.84 | 0.39 | -0.00 |
| 93 | b14_sic_peer_shock_d1_noown | sic | propagate | peer shock, own no shock | D=1,k=10 | industry | 88 | -0.57 (-1.5) | 0.11 (0.1) | -0.18 (-0.1) | -0.36 (-1.0) | 0.19 (0.2) | 0.08 (0.1) | -0.06 | -0.03 | 0.01 |
| 94 | b14_sic_peer_shock_d1_neg | sic | propagate | peer negative shocks only | D=1,k=10 | industry | 91 | -0.23 (-0.6) | 0.29 (0.3) | 0.12 (0.1) | -0.54 (-1.5) | 0.38 (0.5) | 0.51 (0.3) | -0.03 | -0.01 | 0.03 |
| 95 | b14_sic_peer_shock_d1_pos | sic | propagate | peer positive shocks only | D=1,k=10 | industry | 91 | -0.27 (-0.7) | -0.05 (-0.1) | -0.01 (-0.0) | -0.05 (-0.2) | 0.18 (0.2) | 0.45 (0.3) | -0.03 | -0.00 | 0.04 |
| 96 | b14_sic_peer_shock_d3 | sic | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=3,k=10 | industry | 229 | 0.08 (0.4) | 0.04 (0.1) | -0.09 (-0.1) | -0.05 (-0.2) | 0.03 (0.1) | -0.14 (-0.1) | -0.01 | 0.00 | 0.68 |
| 97 | b14_sic_gap_d3 | sic | propagate | peer shock minus own resid over D (event-day spread) | D=3,k=10 | industry | 229 | 0.69 (2.8) | 0.40 (0.7) | 0.70 (0.7) | 0.07 (0.3) | -0.30 (-0.6) | -0.04 (-0.0) | 0.46 | 0.67 | 0.63 |
| 98 | b14_sic_peer_shock_d5 | sic | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=5,k=10 | industry | 335 | -0.07 (-0.3) | -0.04 (-0.1) | -0.33 (-0.4) | -0.14 (-0.8) | -0.12 (-0.3) | -0.38 (-0.4) | -0.01 | 0.01 | 0.79 |
| 99 | b14_sic_gap_d5 | sic | propagate | peer shock minus own resid over D (event-day spread) | D=5,k=10 | industry | 334 | 0.34 (1.5) | 0.27 (0.6) | 0.75 (0.8) | -0.44 (-2.1) | -0.97 (-2.1) | -0.48 (-0.5) | 0.35 | 0.90 | 0.77 |
| 100 | b14_tnic3_peer_shock_d1 | tnic3 | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=1,k=10 | industry | 64 | 0.53 (1.4) | 0.19 (0.2) | 0.34 (0.2) | 0.51 (1.5) | 0.76 (0.9) | 0.92 (0.5) | -0.09 | -0.05 | 0.04 |
| 101 | b14_tnic3_gap_d1 | tnic3 | propagate | peer shock minus own resid over D (event-day spread) | D=1,k=10 | industry | 64 | 1.86 (4.7) | 1.07 (1.2) | 0.68 (0.4) | 0.88 (2.4) | 0.63 (0.8) | 0.87 (0.5) | 0.64 | 0.30 | 0.00 |
| 102 | b14_tnic3_peer_shock_d1_noown | tnic3 | propagate | peer shock, own no shock | D=1,k=10 | industry | 61 | 0.47 (1.2) | 0.09 (0.1) | 0.55 (0.3) | 0.56 (1.5) | 0.75 (0.9) | 0.92 (0.5) | -0.11 | -0.06 | 0.05 |
| 103 | b14_tnic3_peer_shock_d1_neg | tnic3 | propagate | peer negative shocks only | D=1,k=10 | industry | 64 | 0.46 (1.1) | 0.36 (0.4) | 0.77 (0.4) | 0.57 (1.5) | 0.72 (0.9) | 1.30 (0.7) | -0.09 | -0.05 | 0.06 |
| 104 | b14_tnic3_peer_shock_d1_pos | tnic3 | propagate | peer positive shocks only | D=1,k=10 | industry | 64 | 0.18 (0.4) | -0.13 (-0.1) | 0.03 (0.0) | 0.33 (0.9) | 0.50 (0.6) | 0.55 (0.3) | -0.08 | -0.05 | 0.04 |
| 105 | b14_tnic3_peer_shock_d3 | tnic3 | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=3,k=10 | industry | 164 | 0.46 (2.0) | 0.08 (0.2) | -0.30 (-0.3) | 0.40 (1.9) | 0.07 (0.1) | -0.10 (-0.1) | -0.04 | -0.06 | 0.75 |
| 106 | b14_tnic3_gap_d3 | tnic3 | propagate | peer shock minus own resid over D (event-day spread) | D=3,k=10 | industry | 163 | 0.80 (3.2) | 0.14 (0.3) | 0.23 (0.2) | 0.27 (1.3) | -0.27 (-0.6) | -0.12 (-0.1) | 0.38 | 0.56 | 0.64 |
| 107 | b14_tnic3_peer_shock_d5 | tnic3 | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=5,k=10 | industry | 242 | 0.34 (1.8) | -0.06 (-0.1) | -0.29 (-0.3) | 0.31 (1.7) | 0.08 (0.2) | -0.09 (-0.1) | -0.03 | -0.07 | 0.85 |
| 108 | b14_tnic3_gap_d5 | tnic3 | propagate | peer shock minus own resid over D (event-day spread) | D=5,k=10 | industry | 242 | 0.41 (1.9) | 0.13 (0.3) | 0.11 (0.1) | -0.11 (-0.6) | -0.55 (-1.2) | -0.56 (-0.6) | 0.31 | 0.78 | 0.77 |
| 109 | b14_news_bz_peer_shock_d1 | news_bz | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=1,k=10 | industry | 82 | 0.36 (1.1) | -0.23 (-0.3) | -0.83 (-0.6) | 0.48 (1.6) | -0.26 (-0.4) | -0.78 (-0.5) | -0.08 | -0.05 | 0.02 |
| 110 | b14_news_bz_gap_d1 | news_bz | propagate | peer shock minus own resid over D (event-day spread) | D=1,k=10 | industry | 82 | 1.05 (3.1) | 0.35 (0.5) | -0.01 (-0.0) | 0.80 (2.4) | -0.21 (-0.3) | -0.56 (-0.4) | 0.57 | 0.27 | 0.01 |
| 111 | b14_news_bz_peer_shock_d1_noown | news_bz | propagate | peer shock, own no shock | D=1,k=10 | industry | 79 | 0.50 (1.6) | -0.22 (-0.3) | -0.84 (-0.6) | 0.66 (2.1) | -0.19 (-0.3) | -0.77 (-0.5) | -0.09 | -0.05 | 0.03 |
| 112 | b14_news_bz_peer_shock_d1_neg | news_bz | propagate | peer negative shocks only | D=1,k=10 | industry | 82 | 0.61 (1.9) | -0.09 (-0.1) | -0.67 (-0.5) | 0.70 (2.1) | 0.05 (0.1) | -0.31 (-0.2) | -0.08 | -0.04 | 0.06 |
| 113 | b14_news_bz_peer_shock_d1_pos | news_bz | propagate | peer positive shocks only | D=1,k=10 | industry | 82 | 0.30 (0.9) | -0.32 (-0.5) | -0.86 (-0.6) | 0.51 (1.6) | -0.19 (-0.3) | -0.76 (-0.5) | -0.08 | -0.04 | 0.02 |
| 114 | b14_news_bz_peer_shock_d3 | news_bz | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=3,k=10 | industry | 211 | -0.03 (-0.2) | -0.32 (-0.8) | -0.84 (-1.0) | 0.07 (0.4) | -0.30 (-0.7) | -0.70 (-0.8) | -0.04 | -0.06 | 0.79 |
| 115 | b14_news_bz_gap_d3 | news_bz | propagate | peer shock minus own resid over D (event-day spread) | D=3,k=10 | industry | 211 | 0.57 (2.6) | 0.20 (0.4) | 0.59 (0.6) | 0.43 (2.2) | -0.09 (-0.2) | 0.08 (0.1) | 0.37 | 0.54 | 0.64 |
| 116 | b14_news_bz_peer_shock_d5 | news_bz | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=5,k=10 | industry | 312 | 0.08 (0.6) | -0.23 (-0.7) | -0.75 (-1.2) | 0.11 (0.7) | -0.26 (-0.8) | -0.64 (-1.0) | -0.03 | -0.06 | 0.88 |
| 117 | b14_news_bz_gap_d5 | news_bz | propagate | peer shock minus own resid over D (event-day spread) | D=5,k=10 | industry | 312 | 0.45 (2.2) | 0.33 (0.8) | 0.49 (0.6) | 0.04 (0.2) | -0.44 (-1.1) | -0.23 (-0.3) | 0.31 | 0.78 | 0.77 |
| 118 | b14_own13f_peer_shock_d1 | own13f | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=1,k=10 | industry | 86 | 0.13 (0.4) | 0.66 (0.9) | 0.25 (0.2) | 0.20 (0.7) | 0.35 (0.5) | 0.28 (0.2) | -0.04 | -0.02 | 0.03 |
| 119 | b14_own13f_gap_d1 | own13f | propagate | peer shock minus own resid over D (event-day spread) | D=1,k=10 | industry | 86 | 1.00 (2.8) | 0.83 (1.1) | 0.26 (0.2) | 0.45 (1.4) | 0.48 (0.6) | -0.33 (-0.2) | 0.66 | 0.28 | -0.01 |
| 120 | b14_own13f_peer_shock_d1_noown | own13f | propagate | peer shock, own no shock | D=1,k=10 | industry | 84 | 0.17 (0.5) | 0.66 (0.9) | 0.23 (0.2) | 0.31 (1.0) | 0.51 (0.7) | 0.35 (0.2) | -0.04 | -0.02 | 0.03 |
| 121 | b14_own13f_peer_shock_d1_neg | own13f | propagate | peer negative shocks only | D=1,k=10 | industry | 86 | 0.43 (1.3) | 0.79 (1.1) | 0.39 (0.3) | 0.26 (0.8) | 0.53 (0.7) | 0.51 (0.3) | -0.04 | -0.02 | 0.04 |
| 122 | b14_own13f_peer_shock_d1_pos | own13f | propagate | peer positive shocks only | D=1,k=10 | industry | 86 | -0.01 (-0.0) | 0.66 (0.9) | -0.05 (-0.0) | -0.00 (-0.0) | 0.26 (0.3) | 0.18 (0.1) | -0.04 | -0.01 | 0.03 |
| 123 | b14_own13f_peer_shock_d3 | own13f | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=3,k=10 | industry | 218 | 0.35 (1.8) | 0.49 (1.1) | 0.23 (0.3) | 0.33 (1.8) | 0.33 (0.8) | 0.45 (0.5) | -0.02 | -0.03 | 0.76 |
| 124 | b14_own13f_gap_d3 | own13f | propagate | peer shock minus own resid over D (event-day spread) | D=3,k=10 | industry | 218 | 0.47 (1.9) | 0.69 (1.3) | 0.27 (0.3) | 0.09 (0.4) | 0.06 (0.1) | -0.23 (-0.2) | 0.41 | 0.59 | 0.61 |
| 125 | b14_own13f_peer_shock_d5 | own13f | propagate | sum of peer mean shock (resid on 3sd/2xdv days) over D | D=5,k=10 | industry | 319 | 0.45 (2.8) | 0.39 (1.1) | 0.30 (0.4) | 0.35 (2.3) | 0.37 (1.1) | 0.47 (0.6) | -0.01 | -0.03 | 0.85 |
| 126 | b14_own13f_gap_d5 | own13f | propagate | peer shock minus own resid over D (event-day spread) | D=5,k=10 | industry | 318 | 0.45 (1.9) | 0.66 (1.3) | 0.44 (0.5) | -0.01 (-0.0) | -0.23 (-0.5) | -0.42 (-0.5) | 0.33 | 0.85 | 0.75 |
| 127 | b13B_tnic310_ar0_w21_exp5 | tnic3 | propagate | peer ann ar0 mean, own expected in 5d | W=21,k=10,ahead=5 | industry | 66 | 0.50 (1.5) | -0.60 (-0.8) | -0.94 (-0.6) | 0.92 (2.6) | -0.14 (-0.2) | -0.47 (-0.3) | -0.03 | -0.06 | 0.87 |
| 128 | b13B_tnic310_ar0_w21_exp10 | tnic3 | propagate | peer ann ar0 mean, own expected in 10d | W=21,k=10,ahead=10 | industry | 96 | 0.77 (2.5) | 0.15 (0.2) | 0.07 (0.0) | 1.11 (3.8) | 0.62 (1.0) | 0.33 (0.2) | -0.02 | -0.05 | 0.90 |
| 129 | b13B_tnic310_ar0_w21_exp20 | tnic3 | propagate | peer ann ar0 mean, own expected in 20d | W=21,k=10,ahead=20 | industry | 136 | 0.15 (0.6) | 0.08 (0.1) | 0.35 (0.3) | 0.38 (1.6) | 0.52 (1.0) | 0.64 (0.6) | -0.02 | -0.04 | 0.91 |
| 130 | b13B_tnic310_car01_w21_exp10 | tnic3 | propagate | peer ann car01 mean, own expected in 10d | W=21,k=10,ahead=10 | industry | 91 | 0.49 (1.6) | -0.02 (-0.0) | 0.28 (0.2) | 0.87 (2.8) | 0.53 (0.8) | 0.68 (0.5) | -0.01 | -0.04 | 0.90 |
| 131 | b13B_tnic310_since_w21_exp10 | tnic3 | propagate | peer ann since mean, own expected in 10d | W=21,k=10,ahead=10 | industry | 96 | 0.29 (0.9) | -0.02 (-0.0) | -0.02 (-0.0) | 0.66 (2.2) | 0.53 (0.8) | 0.48 (0.3) | -0.04 | -0.08 | 0.86 |
| 132 | b13B_tnic310_ar0_w42_exp5 | tnic3 | propagate | peer ann ar0 mean, own expected in 5d | W=42,k=10,ahead=5 | industry | 78 | 0.77 (2.4) | 0.62 (0.8) | 0.51 (0.3) | 0.97 (3.0) | 0.90 (1.2) | 0.63 (0.4) | -0.03 | -0.04 | 0.88 |
| 133 | b13B_tnic310_ar0_w42_exp10 | tnic3 | propagate | peer ann ar0 mean, own expected in 10d | W=42,k=10,ahead=10 | industry | 120 | 0.06 (0.2) | 0.03 (0.1) | 0.87 (0.7) | 0.27 (1.0) | 0.34 (0.5) | 0.89 (0.7) | -0.02 | -0.03 | 0.90 |
| 134 | b13B_tnic310_ar0_w42_exp20 | tnic3 | propagate | peer ann ar0 mean, own expected in 20d | W=42,k=10,ahead=20 | industry | 196 | 0.21 (1.1) | 0.16 (0.3) | 0.35 (0.3) | 0.32 (1.6) | 0.43 (0.9) | 0.64 (0.7) | -0.02 | -0.03 | 0.92 |
| 135 | b13B_tnic310_car01_w42_exp10 | tnic3 | propagate | peer ann car01 mean, own expected in 10d | W=42,k=10,ahead=10 | industry | 118 | 0.09 (0.3) | 0.32 (0.5) | 1.17 (0.9) | 0.30 (1.2) | 0.62 (1.0) | 1.34 (1.1) | -0.01 | -0.03 | 0.90 |
| 136 | b13B_tnic310_since_w42_exp10 | tnic3 | propagate | peer ann since mean, own expected in 10d | W=42,k=10,ahead=10 | industry | 120 | -0.19 (-0.7) | -0.06 (-0.1) | 0.56 (0.4) | 0.01 (0.0) | 0.32 (0.5) | 0.91 (0.7) | -0.03 | -0.07 | 0.88 |
| 137 | b13B_tnic310_ar0_w63_exp5 | tnic3 | propagate | peer ann ar0 mean, own expected in 5d | W=63,k=10,ahead=5 | industry | 92 | 0.29 (1.0) | -0.08 (-0.1) | -0.53 (-0.4) | 0.69 (2.3) | 0.14 (0.2) | -0.37 (-0.3) | -0.01 | -0.03 | 0.92 |
| 138 | b13B_tnic310_ar0_w63_exp10 | tnic3 | propagate | peer ann ar0 mean, own expected in 10d | W=63,k=10,ahead=10 | industry | 150 | -0.00 (-0.0) | -0.51 (-0.9) | -0.40 (-0.4) | 0.22 (0.9) | -0.33 (-0.6) | -0.26 (-0.2) | -0.01 | -0.02 | 0.94 |
| 139 | b13B_tnic310_ar0_w63_exp20 | tnic3 | propagate | peer ann ar0 mean, own expected in 20d | W=63,k=10,ahead=20 | industry | 246 | -0.02 (-0.1) | -0.40 (-0.9) | -0.12 (-0.1) | 0.20 (1.0) | -0.22 (-0.5) | -0.00 (-0.0) | -0.01 | -0.02 | 0.96 |
| 140 | b13B_tnic310_car01_w63_exp10 | tnic3 | propagate | peer ann car01 mean, own expected in 10d | W=63,k=10,ahead=10 | industry | 150 | 0.00 (0.0) | -0.44 (-0.8) | -0.02 (-0.0) | 0.18 (0.7) | -0.33 (-0.6) | -0.03 (-0.0) | -0.00 | -0.02 | 0.94 |
| 141 | b13B_tnic310_since_w63_exp10 | tnic3 | propagate | peer ann since mean, own expected in 10d | W=63,k=10,ahead=10 | industry | 150 | 0.37 (1.4) | 0.07 (0.1) | 0.59 (0.5) | 0.71 (2.8) | 0.48 (0.9) | 0.80 (0.7) | -0.03 | -0.07 | 0.92 |
| 142 | b13B_tnic3eq_ar0_w21_exp10 | tnic3 | propagate | peer ann AR0 mean, equal weight, own expected 10d | W=21,k=10 | industry | 96 | 0.61 (2.0) | -0.02 (-0.0) | -0.12 (-0.1) | 0.93 (3.1) | 0.46 (0.7) | 0.12 (0.1) | -0.02 | -0.05 | 0.90 |
| 143 | b13B_tnic3_ar0_w21_afterown | tnic3 | propagate | peer ann AR0 mean, own announced in last 21d | W=21,k=10 | industry | 262 | -0.18 (-0.9) | -0.62 (-1.4) | -0.15 (-0.2) | -0.18 (-0.9) | -0.67 (-1.5) | -0.31 (-0.3) | 0.01 | 0.03 | 0.93 |
| 144 | b13B_tnic325_ar0_w21_exp10 | tnic3 | propagate | peer ann ar0 mean, own expected in 10d | W=21,k=25,ahead=10 | industry | 106 | 0.46 (1.6) | -0.03 (-0.1) | -0.19 (-0.1) | 0.89 (3.2) | 0.25 (0.4) | -0.03 (-0.0) | -0.03 | -0.05 | 0.89 |
| 145 | b13B_tnic325_ar0_w42_exp10 | tnic3 | propagate | peer ann ar0 mean, own expected in 10d | W=42,k=25,ahead=10 | industry | 126 | 0.04 (0.2) | -0.31 (-0.5) | 0.10 (0.1) | 0.41 (1.6) | 0.12 (0.2) | 0.41 (0.4) | -0.02 | -0.04 | 0.90 |
| 146 | b13B_tnic325_ar0_w63_exp10 | tnic3 | propagate | peer ann ar0 mean, own expected in 10d | W=63,k=25,ahead=10 | industry | 150 | -0.00 (-0.0) | -0.54 (-1.0) | -0.41 (-0.4) | 0.31 (1.3) | -0.25 (-0.5) | -0.18 (-0.2) | -0.01 | -0.02 | 0.94 |
| 147 | b13B_news_bz10_ar0_w21_exp10 | news_bz | propagate | peer ann ar0 mean, own expected in 10d | W=21,k=10,ahead=10 | industry | 122 | 0.00 (0.0) | -0.43 (-0.7) | 0.52 (0.4) | 0.07 (0.3) | -0.53 (-0.9) | 0.59 (0.4) | -0.02 | -0.04 | 0.91 |
| 148 | b13B_news_bz10_ar0_w42_exp10 | news_bz | propagate | peer ann ar0 mean, own expected in 10d | W=42,k=10,ahead=10 | industry | 146 | 0.19 (0.8) | -0.31 (-0.6) | 0.62 (0.5) | -0.01 (-0.0) | -0.41 (-0.8) | 0.67 (0.6) | -0.01 | -0.03 | 0.91 |
| 149 | b13B_news_bz10_ar0_w63_exp10 | news_bz | propagate | peer ann ar0 mean, own expected in 10d | W=63,k=10,ahead=10 | industry | 167 | -0.04 (-0.2) | -0.33 (-0.6) | 0.49 (0.5) | -0.20 (-0.9) | -0.19 (-0.4) | 0.87 (0.8) | -0.01 | -0.01 | 0.94 |
| 150 | b13B_own13f10_ar0_w21_exp10 | own13f | propagate | peer ann ar0 mean, own expected in 10d | W=21,k=10,ahead=10 | industry | 110 | 0.61 (2.2) | 0.36 (0.5) | 0.13 (0.1) | 0.41 (1.4) | 0.31 (0.5) | -0.17 (-0.1) | -0.01 | -0.02 | 0.90 |
| 151 | b13B_own13f10_ar0_w42_exp10 | own13f | propagate | peer ann ar0 mean, own expected in 10d | W=42,k=10,ahead=10 | industry | 139 | 0.70 (2.8) | 0.67 (1.2) | 0.25 (0.2) | 0.48 (1.8) | 0.42 (0.8) | -0.10 (-0.1) | -0.01 | -0.02 | 0.92 |
| 152 | b13B_own13f10_ar0_w63_exp10 | own13f | propagate | peer ann ar0 mean, own expected in 10d | W=63,k=10,ahead=10 | industry | 146 | 0.75 (2.9) | 0.85 (1.5) | 0.41 (0.3) | 0.53 (2.0) | 0.66 (1.2) | 0.22 (0.2) | -0.01 | -0.02 | 0.94 |
| 153 | b13B_sic10_ar0_w21_exp10 | sic | propagate | peer ann ar0 mean, own expected in 10d | W=21,k=10,ahead=10 | industry | 120 | -0.14 (-0.5) | -0.82 (-1.1) | -0.81 (-0.6) | 0.16 (0.5) | -0.90 (-1.3) | -0.95 (-0.7) | -0.01 | -0.02 | 0.88 |
| 154 | b13B_sic10_ar0_w42_exp10 | sic | propagate | peer ann ar0 mean, own expected in 10d | W=42,k=10,ahead=10 | industry | 148 | -0.21 (-0.8) | -0.40 (-0.6) | -0.82 (-0.6) | -0.12 (-0.4) | -0.65 (-1.1) | -1.06 (-0.9) | -0.01 | -0.02 | 0.89 |
| 155 | b13B_sic10_ar0_w63_exp10 | sic | propagate | peer ann ar0 mean, own expected in 10d | W=63,k=10,ahead=10 | industry | 171 | -0.09 (-0.4) | -0.88 (-1.7) | -1.28 (-1.1) | 0.09 (0.4) | -0.81 (-1.6) | -1.02 (-0.9) | -0.01 | -0.01 | 0.94 |
| 156 | b13B_combo3_ar0_w21_exp10 | tnic3+news_bz+own13f | propagate | mean rank of peer ann AR0 over 3 graphs, own expected | W=21 | industry | 160 | 0.48 (2.1) | 0.19 (0.3) | 0.57 (0.5) | 0.40 (1.7) | 0.06 (0.1) | 0.61 (0.5) | -0.02 | -0.04 | 0.88 |
| 157 | b13B_combo4_ar0_w21_exp10 | tnic3+news_bz+own13f+sic | propagate | mean rank of peer ann AR0 over 4 graphs, own expected | W=21 | industry | 166 | 0.37 (1.6) | 0.06 (0.1) | 0.34 (0.3) | 0.27 (1.1) | 0.02 (0.0) | 0.55 (0.5) | -0.02 | -0.04 | 0.88 |
| 158 | ins_sic_peer_buyers_w21 | sic | propagate | peer mean # insiders buying over W | W=21 | industry | 933 | -0.13 (-1.0) | -0.23 (-0.9) | -0.23 (-0.5) | -0.14 (-1.3) | -0.19 (-0.8) | -0.06 (-0.1) | 0.00 | 0.00 | 0.96 |
| 159 | ins_sic_peer_sellers_w21 | sic | propagate | minus peer mean # insiders selling over W | W=21 | industry | 933 | 0.03 (0.2) | 0.07 (0.2) | -0.21 (-0.4) | 0.06 (0.5) | 0.15 (0.6) | -0.18 (-0.4) | 0.00 | 0.00 | 0.97 |
| 160 | ins_sic_peer_net_w21 | sic | propagate | peer mean net insider $ / ADV over W | W=21 | industry | 933 | 0.12 (1.0) | 0.17 (0.7) | 0.11 (0.2) | 0.09 (0.8) | 0.11 (0.5) | 0.06 (0.1) | 0.00 | 0.00 | 0.96 |
| 161 | ins_sic_peer_buyers_w63 | sic | propagate | peer mean # insiders buying over W | W=63 | industry | 933 | -0.16 (-1.5) | -0.18 (-0.8) | 0.06 (0.1) | -0.15 (-1.5) | -0.17 (-0.8) | 0.11 (0.3) | 0.00 | 0.00 | 0.99 |
| 162 | ins_sic_peer_sellers_w63 | sic | propagate | minus peer mean # insiders selling over W | W=63 | industry | 933 | -0.16 (-1.3) | -0.30 (-1.1) | -0.58 (-1.1) | -0.12 (-1.1) | -0.19 (-0.7) | -0.58 (-1.1) | 0.00 | 0.00 | 0.99 |
| 163 | ins_sic_peer_net_w63 | sic | propagate | peer mean net insider $ / ADV over W | W=63 | industry | 933 | 0.07 (0.6) | 0.19 (0.8) | 0.12 (0.3) | 0.06 (0.5) | 0.18 (0.8) | 0.02 (0.1) | 0.00 | 0.00 | 0.99 |
| 164 | k8_sic_tk_ar_w5 | sic | propagate | peer AR on 8-K tk event days, mean over W | W=5 | industry | 98 | 0.50 (1.1) | -0.01 (-0.0) | -0.51 (-0.3) | 0.06 (0.2) | 0.95 (1.2) | -0.17 (-0.1) | -0.00 | 0.00 | 0.64 |
| 165 | k8_sic_tk_cnt_w5 | sic | propagate | peer tk event count over W (sign: tk +, neg -) | W=5 | industry | 933 | 0.07 (0.4) | 0.09 (0.2) | -0.27 (-0.3) | -0.03 (-0.2) | 0.20 (0.6) | 0.22 (0.3) | 0.00 | 0.00 | 0.87 |
| 166 | k8_sic_neg_ar_w5 | sic | propagate | peer AR on 8-K neg event days, mean over W | W=5 | industry | 25 | -0.75 (-0.5) | 1.86 (0.6) | 2.75 (0.4) | -0.41 (-0.3) | -0.08 (-0.0) | 1.35 (0.2) | -0.01 | 0.00 | 0.66 |
| 167 | k8_sic_neg_cnt_w5 | sic | propagate | peer neg event count over W (sign: tk +, neg -) | W=5 | industry | 933 | 0.14 (0.7) | 0.24 (0.6) | 0.17 (0.2) | 0.13 (0.7) | 0.26 (0.6) | 0.28 (0.4) | 0.00 | 0.01 | 0.80 |
| 168 | k8_sic_all_ar_w5 | sic | propagate | peer AR on 8-K all event days, mean over W | W=5 | industry | 704 | -0.03 (-0.2) | -0.02 (-0.1) | -0.26 (-0.4) | -0.04 (-0.3) | -0.04 (-0.1) | -0.09 (-0.2) | -0.00 | 0.00 | 0.75 |
| 169 | k8_sic_tk_ar_w21 | sic | propagate | peer AR on 8-K tk event days, mean over W | W=21 | industry | 188 | -0.09 (-0.3) | -0.64 (-1.0) | -1.19 (-0.9) | -0.16 (-0.7) | -0.23 (-0.4) | -0.44 (-0.4) | -0.00 | -0.00 | 0.88 |
| 170 | k8_sic_tk_cnt_w21 | sic | propagate | peer tk event count over W (sign: tk +, neg -) | W=21 | industry | 933 | -0.05 (-0.3) | -0.28 (-0.8) | -0.50 (-0.7) | -0.06 (-0.4) | -0.19 (-0.6) | 0.02 (0.0) | 0.00 | 0.00 | 0.98 |
| 171 | k8_sic_neg_ar_w21 | sic | propagate | peer AR on 8-K neg event days, mean over W | W=21 | industry | 97 | 0.52 (1.2) | 0.81 (0.8) | 2.16 (1.1) | -0.05 (-0.1) | 0.22 (0.3) | 1.37 (0.9) | -0.00 | -0.00 | 0.89 |
| 172 | k8_sic_neg_cnt_w21 | sic | propagate | peer neg event count over W (sign: tk +, neg -) | W=21 | industry | 933 | 0.11 (0.6) | 0.06 (0.2) | 0.74 (1.0) | 0.07 (0.4) | 0.05 (0.2) | 0.48 (0.7) | 0.00 | 0.00 | 0.95 |
| 173 | k8_sic_all_ar_w21 | sic | propagate | peer AR on 8-K all event days, mean over W | W=21 | industry | 914 | 0.08 (0.7) | -0.09 (-0.4) | 0.00 (0.0) | 0.05 (0.5) | -0.08 (-0.3) | 0.08 (0.2) | 0.00 | 0.01 | 0.92 |
| 174 | si_sic_peer_dsi | sic | propagate | minus peer mean latest SI log change (within 10 sessions) | ffill10 | industry | 230 | -0.01 (-0.1) | 0.21 (0.5) | 0.16 (0.2) | 0.08 (0.4) | 0.37 (0.8) | -0.00 (-0.0) | -0.00 | -0.00 | 0.91 |
| 175 | si_sic_own_minus_peer_dsi | sic | propagate | minus own-minus-peer SI change | ffill10 | industry | 230 | 0.38 (2.5) | 0.40 (1.1) | -0.07 (-0.1) | 0.26 (1.8) | 0.23 (0.7) | 0.10 (0.2) | -0.01 | -0.02 | 0.91 |
| 176 | ins_tnic3_peer_buyers_w21 | tnic3 | propagate | peer mean # insiders buying over W | W=21 | industry | 813 | -0.09 (-0.9) | -0.06 (-0.3) | 0.06 (0.1) | -0.01 (-0.1) | 0.02 (0.1) | 0.18 (0.4) | 0.00 | -0.00 | 0.95 |
| 177 | ins_tnic3_peer_sellers_w21 | tnic3 | propagate | minus peer mean # insiders selling over W | W=21 | industry | 813 | -0.14 (-0.8) | -0.18 (-0.5) | -0.10 (-0.2) | -0.02 (-0.1) | 0.08 (0.3) | 0.04 (0.1) | 0.00 | 0.00 | 0.98 |
| 178 | ins_tnic3_peer_net_w21 | tnic3 | propagate | peer mean net insider $ / ADV over W | W=21 | industry | 813 | -0.00 (-0.0) | 0.06 (0.2) | 0.20 (0.4) | 0.07 (0.6) | 0.25 (1.0) | 0.36 (0.8) | -0.00 | 0.00 | 0.96 |
| 179 | ins_tnic3_peer_buyers_w63 | tnic3 | propagate | peer mean # insiders buying over W | W=63 | industry | 813 | -0.11 (-1.1) | 0.02 (0.1) | 0.17 (0.4) | -0.09 (-1.0) | 0.02 (0.1) | 0.23 (0.6) | 0.00 | -0.00 | 0.99 |
| 180 | ins_tnic3_peer_sellers_w63 | tnic3 | propagate | minus peer mean # insiders selling over W | W=63 | industry | 813 | -0.25 (-1.4) | -0.42 (-1.1) | -0.56 (-0.8) | -0.10 (-0.7) | -0.15 (-0.5) | -0.41 (-0.6) | 0.00 | 0.00 | 0.99 |
| 181 | ins_tnic3_peer_net_w63 | tnic3 | propagate | peer mean net insider $ / ADV over W | W=63 | industry | 813 | -0.10 (-0.8) | -0.06 (-0.2) | -0.00 (-0.0) | 0.01 (0.1) | 0.13 (0.5) | 0.22 (0.4) | 0.00 | 0.00 | 0.99 |
| 182 | k8_tnic3_tk_ar_w5 | tnic3 | propagate | peer AR on 8-K tk event days, mean over W | W=5 | industry | 76 | -0.08 (-0.2) | -0.13 (-0.2) | 0.12 (0.1) | -0.32 (-1.0) | -0.14 (-0.2) | -0.08 (-0.1) | -0.01 | -0.03 | 0.72 |
| 183 | k8_tnic3_tk_cnt_w5 | tnic3 | propagate | peer tk event count over W (sign: tk +, neg -) | W=5 | industry | 813 | 0.31 (1.8) | 0.40 (1.0) | -0.04 (-0.1) | 0.01 (0.1) | 0.09 (0.3) | -0.12 (-0.2) | -0.00 | -0.00 | 0.88 |
| 184 | k8_tnic3_neg_ar_w5 | tnic3 | propagate | peer AR on 8-K neg event days, mean over W | W=5 | industry | 17 | 1.34 (0.8) | 1.52 (0.4) | 1.08 (0.1) | 0.35 (0.2) | 0.65 (0.2) | 1.25 (0.2) | -0.02 | -0.02 | 0.88 |
| 185 | k8_tnic3_neg_cnt_w5 | tnic3 | propagate | peer neg event count over W (sign: tk +, neg -) | W=5 | industry | 813 | 0.14 (0.7) | 0.07 (0.2) | -0.08 (-0.1) | 0.23 (1.1) | 0.05 (0.1) | -0.04 (-0.0) | 0.00 | 0.00 | 0.81 |
| 186 | k8_tnic3_all_ar_w5 | tnic3 | propagate | peer AR on 8-K all event days, mean over W | W=5 | industry | 553 | 0.06 (0.5) | 0.27 (1.0) | 0.32 (0.6) | 0.07 (0.6) | 0.25 (1.0) | 0.37 (0.7) | -0.02 | -0.05 | 0.79 |
| 187 | k8_tnic3_tk_ar_w21 | tnic3 | propagate | peer AR on 8-K tk event days, mean over W | W=21 | industry | 147 | 0.19 (0.8) | 0.46 (0.9) | -0.33 (-0.3) | 0.13 (0.6) | 0.53 (1.1) | 0.06 (0.1) | -0.00 | -0.01 | 0.92 |
| 188 | k8_tnic3_tk_cnt_w21 | tnic3 | propagate | peer tk event count over W (sign: tk +, neg -) | W=21 | industry | 813 | 0.01 (0.1) | -0.04 (-0.1) | -0.24 (-0.4) | -0.05 (-0.4) | -0.12 (-0.4) | -0.39 (-0.7) | -0.00 | -0.00 | 0.98 |
| 189 | k8_tnic3_neg_ar_w21 | tnic3 | propagate | peer AR on 8-K neg event days, mean over W | W=21 | industry | 64 | 0.26 (0.6) | 0.55 (0.6) | 0.15 (0.1) | 0.04 (0.1) | 0.49 (0.6) | 0.66 (0.4) | -0.00 | -0.01 | 0.95 |
| 190 | k8_tnic3_neg_cnt_w21 | tnic3 | propagate | peer neg event count over W (sign: tk +, neg -) | W=21 | industry | 813 | -0.09 (-0.5) | -0.13 (-0.4) | 0.26 (0.4) | 0.04 (0.2) | -0.26 (-0.8) | -0.14 (-0.2) | 0.00 | 0.00 | 0.95 |
| 191 | k8_tnic3_all_ar_w21 | tnic3 | propagate | peer AR on 8-K all event days, mean over W | W=21 | industry | 758 | 0.12 (1.2) | 0.15 (0.7) | 0.14 (0.3) | 0.15 (1.5) | 0.18 (0.9) | 0.25 (0.6) | -0.01 | -0.02 | 0.93 |
| 192 | si_tnic3_peer_dsi | tnic3 | propagate | minus peer mean latest SI log change (within 10 sessions) | ffill10 | industry | 200 | 0.21 (1.1) | 0.55 (1.3) | 0.50 (0.6) | 0.27 (1.5) | 0.63 (1.5) | 0.28 (0.3) | -0.00 | -0.00 | 0.91 |
| 193 | si_tnic3_own_minus_peer_dsi | tnic3 | propagate | minus own-minus-peer SI change | ffill10 | industry | 200 | 0.26 (1.8) | 0.09 (0.3) | -0.30 (-0.5) | 0.15 (1.1) | -0.03 (-0.1) | -0.15 (-0.3) | -0.01 | -0.02 | 0.91 |
| 194 | ins_news_bz_peer_buyers_w21 | news_bz | propagate | peer mean # insiders buying over W | W=21 | industry | 924 | -0.01 (-0.1) | 0.04 (0.2) | 0.07 (0.2) | 0.07 (0.8) | 0.17 (0.8) | 0.30 (0.8) | 0.00 | 0.00 | 0.95 |
| 195 | ins_news_bz_peer_sellers_w21 | news_bz | propagate | minus peer mean # insiders selling over W | W=21 | industry | 924 | -0.25 (-2.0) | -0.45 (-1.6) | -0.87 (-1.7) | -0.08 (-0.8) | -0.18 (-0.8) | -0.50 (-1.2) | 0.00 | 0.01 | 0.98 |
| 196 | ins_news_bz_peer_net_w21 | news_bz | propagate | peer mean net insider $ / ADV over W | W=21 | industry | 924 | -0.18 (-1.7) | -0.33 (-1.4) | -0.72 (-1.5) | 0.02 (0.2) | -0.04 (-0.2) | -0.24 (-0.6) | 0.00 | 0.00 | 0.96 |
| 197 | ins_news_bz_peer_buyers_w63 | news_bz | propagate | peer mean # insiders buying over W | W=63 | industry | 924 | -0.11 (-1.4) | -0.11 (-0.6) | -0.16 (-0.5) | -0.03 (-0.4) | -0.01 (-0.1) | -0.12 (-0.3) | 0.00 | 0.00 | 0.98 |
| 198 | ins_news_bz_peer_sellers_w63 | news_bz | propagate | minus peer mean # insiders selling over W | W=63 | industry | 924 | -0.52 (-3.7) | -0.87 (-2.8) | -1.49 (-2.5) | -0.26 (-2.3) | -0.42 (-1.7) | -0.94 (-2.0) | 0.01 | 0.01 | 0.99 |
| 199 | ins_news_bz_peer_net_w63 | news_bz | propagate | peer mean net insider $ / ADV over W | W=63 | industry | 924 | -0.46 (-4.2) | -0.68 (-2.8) | -1.18 (-2.4) | -0.20 (-2.3) | -0.26 (-1.3) | -0.64 (-1.6) | 0.00 | 0.01 | 0.99 |
| 200 | k8_news_bz_tk_ar_w5 | news_bz | propagate | peer AR on 8-K tk event days, mean over W | W=5 | industry | 94 | -0.19 (-0.7) | 0.55 (0.9) | 0.51 (0.4) | 0.07 (0.2) | 0.49 (0.8) | 0.56 (0.4) | -0.01 | -0.03 | 0.75 |
| 201 | k8_news_bz_tk_cnt_w5 | news_bz | propagate | peer tk event count over W (sign: tk +, neg -) | W=5 | industry | 924 | 0.23 (1.6) | 0.34 (1.1) | 0.36 (0.5) | 0.08 (0.5) | 0.24 (0.8) | 0.24 (0.4) | 0.00 | -0.00 | 0.88 |
| 202 | k8_news_bz_neg_ar_w5 | news_bz | propagate | peer AR on 8-K neg event days, mean over W | W=5 | industry | 24 | 0.10 (0.1) | 1.03 (0.6) | 1.03 (0.3) | 0.13 (0.2) | 1.41 (0.7) | 1.09 (0.3) | -0.01 | -0.01 | 0.88 |
| 203 | k8_news_bz_neg_cnt_w5 | news_bz | propagate | peer neg event count over W (sign: tk +, neg -) | W=5 | industry | 924 | 0.13 (0.7) | 0.25 (0.6) | 0.18 (0.2) | -0.07 (-0.3) | -0.16 (-0.4) | -0.05 (-0.1) | 0.00 | 0.00 | 0.80 |
| 204 | k8_news_bz_all_ar_w5 | news_bz | propagate | peer AR on 8-K all event days, mean over W | W=5 | industry | 645 | 0.00 (0.0) | -0.10 (-0.5) | 0.17 (0.4) | 0.05 (0.5) | -0.01 (-0.0) | 0.24 (0.5) | -0.02 | -0.04 | 0.80 |
| 205 | k8_news_bz_tk_ar_w21 | news_bz | propagate | peer AR on 8-K tk event days, mean over W | W=21 | industry | 174 | 0.20 (1.1) | 0.37 (0.9) | 0.04 (0.0) | 0.43 (2.2) | 0.66 (1.5) | 0.27 (0.3) | -0.00 | -0.01 | 0.93 |
| 206 | k8_news_bz_tk_cnt_w21 | news_bz | propagate | peer tk event count over W (sign: tk +, neg -) | W=21 | industry | 924 | 0.10 (0.8) | 0.16 (0.6) | 0.41 (0.8) | 0.08 (0.6) | 0.20 (0.7) | 0.49 (0.9) | 0.00 | -0.00 | 0.97 |
| 207 | k8_news_bz_neg_ar_w21 | news_bz | propagate | peer AR on 8-K neg event days, mean over W | W=21 | industry | 94 | 0.31 (1.2) | 0.73 (1.2) | 1.35 (1.1) | 0.17 (0.7) | 0.27 (0.5) | 1.09 (0.9) | -0.00 | -0.01 | 0.96 |
| 208 | k8_news_bz_neg_cnt_w21 | news_bz | propagate | peer neg event count over W (sign: tk +, neg -) | W=21 | industry | 924 | -0.11 (-0.8) | -0.25 (-0.8) | 0.25 (0.4) | -0.15 (-1.0) | -0.36 (-1.1) | 0.11 (0.2) | -0.00 | -0.00 | 0.94 |
| 209 | k8_news_bz_all_ar_w21 | news_bz | propagate | peer AR on 8-K all event days, mean over W | W=21 | industry | 874 | -0.05 (-0.7) | -0.04 (-0.2) | 0.07 (0.2) | -0.05 (-0.7) | -0.07 (-0.4) | 0.08 (0.2) | -0.01 | -0.02 | 0.93 |
| 210 | si_news_bz_peer_dsi | news_bz | propagate | minus peer mean latest SI log change (within 10 sessions) | ffill10 | industry | 205 | 0.24 (1.6) | 0.62 (2.0) | 0.72 (1.1) | 0.15 (0.9) | 0.48 (1.5) | 0.55 (0.8) | -0.00 | -0.00 | 0.91 |
| 211 | si_news_bz_own_minus_peer_dsi | news_bz | propagate | minus own-minus-peer SI change | ffill10 | industry | 205 | 0.27 (1.8) | 0.12 (0.3) | -0.59 (-0.9) | 0.27 (1.8) | 0.14 (0.4) | -0.27 (-0.4) | -0.01 | -0.02 | 0.91 |
| 212 | ins_own13f_peer_buyers_w21 | own13f | propagate | peer mean # insiders buying over W | W=21 | industry | 791 | 0.02 (0.2) | 0.11 (0.5) | -0.44 (-0.9) | 0.12 (1.2) | 0.22 (0.9) | -0.16 (-0.3) | 0.00 | 0.00 | 0.95 |
| 213 | ins_own13f_peer_sellers_w21 | own13f | propagate | minus peer mean # insiders selling over W | W=21 | industry | 791 | -0.39 (-2.4) | -0.66 (-1.9) | -0.89 (-1.2) | -0.22 (-1.8) | -0.33 (-1.3) | -0.43 (-0.8) | 0.00 | 0.01 | 0.98 |
| 214 | ins_own13f_peer_net_w21 | own13f | propagate | peer mean net insider $ / ADV over W | W=21 | industry | 791 | -0.23 (-1.8) | -0.35 (-1.3) | -0.21 (-0.4) | -0.10 (-0.9) | -0.13 (-0.6) | 0.10 (0.2) | 0.00 | 0.00 | 0.96 |
| 215 | ins_own13f_peer_buyers_w63 | own13f | propagate | peer mean # insiders buying over W | W=63 | industry | 791 | -0.21 (-2.1) | -0.31 (-1.4) | -0.42 (-0.9) | -0.10 (-1.1) | -0.19 (-1.0) | -0.17 (-0.4) | 0.00 | 0.00 | 0.98 |
| 216 | ins_own13f_peer_sellers_w63 | own13f | propagate | minus peer mean # insiders selling over W | W=63 | industry | 791 | -0.55 (-3.2) | -0.93 (-2.5) | -1.16 (-1.6) | -0.31 (-2.4) | -0.47 (-1.7) | -0.50 (-0.9) | 0.01 | 0.01 | 0.99 |
| 217 | ins_own13f_peer_net_w63 | own13f | propagate | peer mean net insider $ / ADV over W | W=63 | industry | 791 | -0.21 (-1.7) | -0.29 (-1.1) | 0.25 (0.4) | -0.03 (-0.3) | 0.01 (0.1) | 0.82 (1.7) | 0.00 | 0.00 | 0.99 |
| 218 | k8_own13f_tk_ar_w5 | own13f | propagate | peer AR on 8-K tk event days, mean over W | W=5 | industry | 103 | 0.20 (0.7) | 0.41 (0.7) | 0.79 (0.6) | 0.22 (0.8) | 0.60 (1.0) | 0.78 (0.6) | -0.01 | -0.02 | 0.75 |
| 219 | k8_own13f_tk_cnt_w5 | own13f | propagate | peer tk event count over W (sign: tk +, neg -) | W=5 | industry | 791 | 0.14 (0.9) | 0.32 (1.0) | 0.47 (0.8) | -0.02 (-0.1) | 0.14 (0.4) | 0.16 (0.2) | -0.00 | -0.00 | 0.87 |
| 220 | k8_own13f_neg_ar_w5 | own13f | propagate | peer AR on 8-K neg event days, mean over W | W=5 | industry | 21 | -1.13 (-1.4) | -2.01 (-1.1) | -2.50 (-0.7) | -0.95 (-1.2) | -2.21 (-1.3) | -1.40 (-0.4) | 0.01 | -0.00 | 0.91 |
| 221 | k8_own13f_neg_cnt_w5 | own13f | propagate | peer neg event count over W (sign: tk +, neg -) | W=5 | industry | 791 | 0.42 (1.9) | 0.01 (0.0) | 0.36 (0.4) | 0.62 (2.8) | 0.34 (0.7) | 0.37 (0.4) | 0.00 | -0.00 | 0.80 |
| 222 | k8_own13f_all_ar_w5 | own13f | propagate | peer AR on 8-K all event days, mean over W | W=5 | industry | 616 | 0.09 (0.8) | 0.44 (1.9) | 0.54 (1.1) | 0.01 (0.1) | 0.34 (1.5) | 0.46 (1.0) | -0.01 | -0.02 | 0.80 |
| 223 | k8_own13f_tk_ar_w21 | own13f | propagate | peer AR on 8-K tk event days, mean over W | W=21 | industry | 205 | 0.09 (0.5) | 0.59 (1.3) | 0.53 (0.6) | 0.11 (0.6) | 0.63 (1.5) | 0.59 (0.7) | -0.00 | -0.01 | 0.92 |
| 224 | k8_own13f_tk_cnt_w21 | own13f | propagate | peer tk event count over W (sign: tk +, neg -) | W=21 | industry | 791 | 0.13 (1.1) | 0.32 (1.3) | 0.67 (1.5) | 0.02 (0.1) | 0.11 (0.4) | 0.40 (0.8) | -0.00 | -0.00 | 0.97 |
| 225 | k8_own13f_neg_ar_w21 | own13f | propagate | peer AR on 8-K neg event days, mean over W | W=21 | industry | 81 | -0.05 (-0.1) | -0.07 (-0.1) | 0.16 (0.1) | 0.21 (0.7) | 0.32 (0.5) | 0.41 (0.3) | 0.00 | 0.00 | 0.96 |
| 226 | k8_own13f_neg_cnt_w21 | own13f | propagate | peer neg event count over W (sign: tk +, neg -) | W=21 | industry | 791 | 0.21 (1.3) | 0.42 (1.2) | 0.90 (1.2) | 0.15 (0.9) | 0.17 (0.4) | 0.54 (0.7) | 0.00 | 0.00 | 0.94 |
| 227 | k8_own13f_all_ar_w21 | own13f | propagate | peer AR on 8-K all event days, mean over W | W=21 | industry | 776 | 0.15 (1.6) | 0.34 (1.6) | 0.24 (0.5) | 0.16 (1.7) | 0.34 (1.7) | 0.20 (0.5) | -0.01 | -0.01 | 0.93 |
| 228 | si_own13f_peer_dsi | own13f | propagate | minus peer mean latest SI log change (within 10 sessions) | ffill10 | industry | 242 | 0.08 (0.4) | 0.31 (0.8) | 0.37 (0.4) | 0.04 (0.2) | 0.29 (0.7) | 0.15 (0.2) | -0.00 | -0.00 | 0.91 |
| 229 | si_own13f_own_minus_peer_dsi | own13f | propagate | minus own-minus-peer SI change | ffill10 | industry | 242 | 0.21 (1.4) | 0.13 (0.4) | -0.41 (-0.6) | 0.17 (1.2) | 0.01 (0.0) | -0.14 (-0.2) | -0.01 | -0.02 | 0.91 |
| 230 | b13B_tnic3_ar0_w21_exp10_mkt | tnic3 | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=21 | market | 96 | 0.04 (0.1) | -0.89 (-1.1) | -1.11 (-0.6) | 0.34 (1.0) | -0.52 (-0.7) | -0.59 (-0.4) | -0.04 | -0.08 | 0.93 |
| 231 | b13B_tnic3_ar0_w21_exp10_fill0 | tnic3 | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=21 | industry | 989 | 0.13 (0.9) | -0.31 (-0.9) | -0.06 (-0.1) | 0.17 (1.1) | -0.18 (-0.5) | 0.05 (0.1) | -0.01 | -0.01 | 0.80 |
| 232 | b13B_tnic3_ar0_w21_all_fill0 | tnic3 | propagate | peer ann AR0 mean all names, 0 when no peer ann | W=21 | industry | 989 | 0.04 (0.5) | -0.04 (-0.2) | 0.23 (0.6) | 0.01 (0.1) | -0.06 (-0.3) | 0.26 (0.7) | -0.01 | -0.01 | 0.90 |
| 233 | b13B_tnic3_ar0_w42_exp10_mkt | tnic3 | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=42 | market | 120 | -0.10 (-0.3) | -0.22 (-0.3) | 0.46 (0.3) | 0.12 (0.4) | 0.16 (0.2) | 0.92 (0.7) | -0.03 | -0.06 | 0.93 |
| 234 | b13B_tnic3_ar0_w42_exp10_fill0 | tnic3 | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=42 | industry | 989 | 0.02 (0.2) | 0.02 (0.1) | -0.04 (-0.1) | -0.03 (-0.2) | -0.01 (-0.0) | 0.03 (0.0) | -0.01 | -0.01 | 0.82 |
| 235 | b13B_tnic3_ar0_w42_all_fill0 | tnic3 | propagate | peer ann AR0 mean all names, 0 when no peer ann | W=42 | industry | 989 | 0.28 (3.1) | 0.48 (2.5) | 0.60 (1.6) | 0.26 (2.9) | 0.45 (2.3) | 0.54 (1.4) | -0.01 | -0.01 | 0.94 |
| 236 | b14_tnic3_peer_shock_d1_mkt | tnic3 | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=1 | market | 64 | 0.40 (0.6) | -0.44 (-0.3) | -0.11 (-0.0) | 0.10 (0.2) | 0.24 (0.2) | 0.40 (0.2) | -0.27 | -0.15 | 0.05 |
| 237 | b14_tnic3_peer_shock_d3_mkt | tnic3 | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=3 | market | 164 | 0.27 (0.7) | -0.30 (-0.4) | -0.57 (-0.4) | 0.25 (0.9) | -0.25 (-0.4) | -0.39 (-0.3) | -0.11 | -0.18 | 0.86 |
| 238 | b13B_own13f_ar0_w21_exp10_mkt | own13f | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=21 | market | 110 | 0.67 (2.0) | 0.58 (0.8) | 0.07 (0.0) | 0.37 (1.2) | 0.26 (0.4) | -0.21 (-0.1) | -0.01 | -0.03 | 0.93 |
| 239 | b13B_own13f_ar0_w21_exp10_fill0 | own13f | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=21 | industry | 989 | -0.10 (-0.6) | -0.12 (-0.3) | 0.31 (0.4) | -0.15 (-0.9) | -0.26 (-0.7) | 0.37 (0.5) | -0.00 | -0.01 | 0.79 |
| 240 | b13B_own13f_ar0_w42_exp10_mkt | own13f | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=42 | market | 139 | 0.70 (2.3) | 0.82 (1.2) | 0.28 (0.2) | 0.40 (1.4) | 0.24 (0.4) | -0.25 (-0.2) | -0.01 | -0.02 | 0.94 |
| 241 | b13B_own13f_ar0_w42_exp10_fill0 | own13f | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=42 | industry | 989 | -0.16 (-1.0) | -0.19 (-0.5) | 0.00 (0.0) | -0.21 (-1.3) | -0.35 (-1.0) | -0.24 (-0.4) | -0.00 | -0.01 | 0.83 |
| 242 | b14_own13f_peer_shock_d1_mkt | own13f | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=1 | market | 86 | 0.31 (0.8) | 0.87 (1.0) | 0.45 (0.3) | 0.44 (1.3) | 0.23 (0.3) | 0.57 (0.3) | -0.07 | -0.04 | 0.04 |
| 243 | b14_own13f_peer_shock_d3_mkt | own13f | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=3 | market | 218 | 0.41 (1.7) | 0.43 (0.8) | 0.31 (0.3) | 0.38 (1.8) | 0.29 (0.6) | 0.58 (0.6) | -0.03 | -0.05 | 0.82 |
| 244 | b13B_news_bz_ar0_w21_exp10_mkt | news_bz | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=21 | market | 122 | 0.01 (0.0) | -1.06 (-1.6) | -0.48 (-0.3) | 0.18 (0.6) | -0.87 (-1.3) | -0.22 (-0.2) | -0.03 | -0.06 | 0.93 |
| 245 | b13B_news_bz_ar0_w21_exp10_fill0 | news_bz | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=21 | industry | 989 | 0.07 (0.5) | -0.22 (-0.7) | 0.19 (0.3) | -0.11 (-0.7) | -0.37 (-1.1) | 0.06 (0.1) | -0.00 | -0.01 | 0.80 |
| 246 | b13B_news_bz_ar0_w42_exp10_mkt | news_bz | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=42 | market | 146 | 0.08 (0.3) | -0.63 (-1.0) | 0.04 (0.0) | -0.10 (-0.4) | -0.69 (-1.1) | 0.05 (0.0) | -0.02 | -0.04 | 0.94 |
| 247 | b13B_news_bz_ar0_w42_exp10_fill0 | news_bz | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=42 | industry | 989 | 0.14 (1.0) | 0.07 (0.2) | 0.57 (0.9) | -0.05 (-0.4) | -0.02 (-0.1) | 0.35 (0.6) | -0.00 | -0.01 | 0.82 |
| 248 | b14_news_bz_peer_shock_d1_mkt | news_bz | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=1 | market | 82 | 0.83 (2.0) | 0.48 (0.5) | -0.32 (-0.2) | 0.90 (2.5) | 0.22 (0.3) | -0.26 (-0.2) | -0.19 | -0.12 | 0.04 |
| 249 | b14_news_bz_peer_shock_d3_mkt | news_bz | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=3 | market | 211 | 0.22 (0.9) | -0.07 (-0.1) | -0.70 (-0.7) | 0.17 (0.8) | -0.12 (-0.2) | -0.36 (-0.4) | -0.08 | -0.13 | 0.87 |
| 250 | b13B_sic_ar0_w21_exp10_mkt | sic | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=21 | market | 120 | -0.09 (-0.2) | -0.19 (-0.2) | -1.25 (-0.8) | 0.22 (0.6) | -0.33 (-0.4) | -1.14 (-0.8) | -0.03 | -0.06 | 0.93 |
| 251 | b13B_sic_ar0_w21_exp10_fill0 | sic | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=21 | industry | 989 | 0.11 (0.8) | -0.31 (-1.0) | 0.12 (0.2) | -0.05 (-0.3) | -0.46 (-1.4) | -0.00 (-0.0) | 0.00 | 0.00 | 0.79 |
| 252 | b13B_sic_ar0_w42_exp10_mkt | sic | propagate | peer ann AR0 mean, own expected 10d, market-neutral | W=42 | market | 148 | -0.07 (-0.2) | 0.25 (0.3) | -0.46 (-0.3) | 0.01 (0.0) | -0.09 (-0.1) | -0.34 (-0.3) | -0.02 | -0.04 | 0.93 |
| 253 | b13B_sic_ar0_w42_exp10_fill0 | sic | propagate | peer ann AR0 mean on expected names, 0 elsewhere | W=42 | industry | 989 | -0.10 (-0.7) | -0.31 (-1.0) | 0.04 (0.1) | -0.08 (-0.6) | -0.32 (-1.1) | 0.17 (0.3) | -0.00 | 0.00 | 0.81 |
| 254 | b14_sic_peer_shock_d1_mkt | sic | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=1 | market | 91 | -0.12 (-0.2) | 0.59 (0.5) | -0.28 (-0.1) | 0.09 (0.2) | 0.63 (0.7) | 0.05 (0.0) | -0.20 | -0.11 | 0.05 |
| 255 | b14_sic_peer_shock_d3_mkt | sic | propagate | peer mean shock over D, names with a peer shock, market-neutral | D=3 | market | 229 | 0.32 (0.9) | 0.43 (0.5) | -0.34 (-0.2) | 0.47 (1.7) | 0.47 (0.8) | -0.36 (-0.3) | -0.08 | -0.14 | 0.84 |
| 256 | b14_tnic3_newsshock_d3_all | tnic3 | propagate | peer shocks with own-news that day, sum 3d, all names | k=3,m=2 | industry | 813 | -0.26 (-1.7) | -0.05 (-0.2) | -0.19 (-0.3) | -0.13 (-0.9) | 0.10 (0.3) | 0.08 (0.1) | -0.02 | -0.02 | 0.63 |
| 257 | b14_tnic3_nonewsshock_d3_all | tnic3 | propagate | peer shocks without news, sum 3d, all names | k=3,m=2 | industry | 813 | 0.18 (1.0) | 0.21 (0.5) | 0.29 (0.4) | 0.01 (0.1) | 0.19 (0.5) | 0.33 (0.5) | -0.02 | -0.03 | 0.64 |
| 258 | b14_tnic3_zshock_d3_all | tnic3 | propagate | peer shock in sigma units, sum 3d, all names | k=3,m=2 | industry | 813 | -0.10 (-0.8) | 0.13 (0.5) | 0.04 (0.1) | -0.09 (-0.7) | 0.18 (0.6) | 0.13 (0.2) | -0.02 | -0.03 | 0.62 |
| 259 | b14_tnic3_s3_d1_all | tnic3 | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s3 | industry | 813 | -0.14 (-0.8) | -0.07 (-0.2) | 0.09 (0.1) | -0.08 (-0.5) | 0.15 (0.4) | 0.24 (0.3) | -0.04 | -0.02 | 0.01 |
| 260 | b14_tnic3_s3_d3_all | tnic3 | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s3 | industry | 813 | -0.12 (-0.9) | 0.09 (0.3) | 0.03 (0.1) | -0.10 (-0.8) | 0.19 (0.7) | 0.13 (0.2) | -0.03 | -0.03 | 0.62 |
| 261 | b14_tnic3_s3_d5_all | tnic3 | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s3 | industry | 813 | -0.09 (-0.8) | -0.16 (-0.6) | -0.14 (-0.3) | -0.02 (-0.2) | -0.07 (-0.3) | -0.07 (-0.2) | -0.02 | -0.04 | 0.76 |
| 262 | b14_tnic3_s2_d1_all | tnic3 | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s2 | industry | 813 | 0.15 (1.1) | 0.19 (0.6) | 0.11 (0.2) | 0.18 (1.4) | 0.32 (1.1) | 0.20 (0.4) | -0.07 | -0.03 | 0.01 |
| 263 | b14_tnic3_s2_d3_all | tnic3 | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s2 | industry | 813 | 0.06 (0.5) | 0.06 (0.2) | -0.00 (-0.0) | 0.10 (0.9) | 0.20 (0.8) | 0.09 (0.2) | -0.04 | -0.06 | 0.61 |
| 264 | b14_tnic3_s2_d5_all | tnic3 | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s2 | industry | 813 | 0.16 (1.4) | -0.02 (-0.1) | -0.15 (-0.3) | 0.19 (1.9) | 0.10 (0.4) | -0.08 (-0.2) | -0.03 | -0.07 | 0.75 |
| 265 | b14_news_bz_newsshock_d3_all | news_bz | propagate | peer shocks with own-news that day, sum 3d, all names | k=3,m=2 | industry | 925 | -0.08 (-0.6) | -0.30 (-1.1) | -0.15 (-0.3) | 0.01 (0.0) | -0.31 (-1.1) | -0.13 (-0.2) | -0.02 | -0.02 | 0.63 |
| 266 | b14_news_bz_nonewsshock_d3_all | news_bz | propagate | peer shocks without news, sum 3d, all names | k=3,m=2 | industry | 925 | 0.02 (0.1) | 0.38 (1.0) | 0.10 (0.1) | 0.10 (0.6) | 0.26 (0.7) | 0.11 (0.1) | -0.01 | -0.03 | 0.64 |
| 267 | b14_news_bz_zshock_d3_all | news_bz | propagate | peer shock in sigma units, sum 3d, all names | k=3,m=2 | industry | 925 | 0.02 (0.2) | -0.16 (-0.6) | -0.04 (-0.1) | 0.07 (0.6) | -0.15 (-0.6) | -0.00 (-0.0) | -0.02 | -0.03 | 0.63 |
| 268 | b14_news_bz_s3_d1_all | news_bz | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s3 | industry | 924 | -0.14 (-0.9) | -0.32 (-0.9) | -0.13 (-0.2) | 0.03 (0.2) | -0.13 (-0.4) | -0.11 (-0.2) | -0.03 | -0.02 | 0.01 |
| 269 | b14_news_bz_s3_d3_all | news_bz | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s3 | industry | 925 | -0.02 (-0.2) | -0.17 (-0.7) | -0.10 (-0.2) | 0.05 (0.4) | -0.17 (-0.6) | -0.03 (-0.1) | -0.02 | -0.03 | 0.63 |
| 270 | b14_news_bz_s3_d5_all | news_bz | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s3 | industry | 926 | -0.00 (-0.0) | -0.15 (-0.7) | -0.16 (-0.4) | 0.11 (1.1) | -0.09 (-0.4) | -0.04 (-0.1) | -0.02 | -0.04 | 0.77 |
| 271 | b14_news_bz_s2_d1_all | news_bz | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s2 | industry | 924 | -0.04 (-0.3) | -0.12 (-0.4) | 0.02 (0.0) | 0.08 (0.6) | 0.02 (0.1) | -0.00 (-0.0) | -0.06 | -0.03 | 0.01 |
| 272 | b14_news_bz_s2_d3_all | news_bz | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s2 | industry | 925 | 0.05 (0.5) | -0.18 (-0.9) | -0.08 (-0.2) | 0.06 (0.7) | -0.15 (-0.7) | -0.04 (-0.1) | -0.03 | -0.05 | 0.61 |
| 273 | b14_news_bz_s2_d5_all | news_bz | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s2 | industry | 926 | 0.09 (1.0) | -0.18 (-0.9) | -0.19 (-0.5) | 0.11 (1.3) | -0.13 (-0.7) | -0.10 (-0.3) | -0.03 | -0.07 | 0.75 |
| 274 | b14_own13f_newsshock_d3_all | own13f | propagate | peer shocks with own-news that day, sum 3d, all names | k=3,m=2 | industry | 791 | 0.06 (0.4) | 0.24 (0.8) | 0.38 (0.6) | 0.03 (0.2) | 0.26 (0.8) | 0.47 (0.8) | -0.01 | -0.01 | 0.63 |
| 275 | b14_own13f_nonewsshock_d3_all | own13f | propagate | peer shocks without news, sum 3d, all names | k=3,m=2 | industry | 791 | -0.03 (-0.2) | 0.11 (0.3) | 0.55 (0.7) | -0.02 (-0.1) | 0.15 (0.4) | 0.57 (0.7) | -0.01 | -0.01 | 0.63 |
| 276 | b14_own13f_zshock_d3_all | own13f | propagate | peer shock in sigma units, sum 3d, all names | k=3,m=2 | industry | 791 | 0.17 (1.3) | 0.25 (0.9) | 0.47 (0.8) | 0.15 (1.2) | 0.39 (1.3) | 0.50 (0.9) | -0.01 | -0.01 | 0.63 |
| 277 | b14_own13f_s3_d1_all | own13f | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s3 | industry | 791 | -0.24 (-1.4) | -0.00 (-0.0) | 0.18 (0.2) | -0.14 (-0.8) | 0.13 (0.3) | 0.26 (0.3) | -0.02 | -0.01 | 0.01 |
| 278 | b14_own13f_s3_d3_all | own13f | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s3 | industry | 791 | 0.18 (1.4) | 0.22 (0.8) | 0.52 (0.9) | 0.14 (1.1) | 0.40 (1.4) | 0.53 (0.9) | -0.01 | -0.02 | 0.62 |
| 279 | b14_own13f_s3_d5_all | own13f | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s3 | industry | 791 | 0.22 (2.0) | 0.31 (1.3) | 0.50 (1.0) | 0.17 (1.5) | 0.45 (1.9) | 0.49 (1.0) | -0.01 | -0.02 | 0.77 |
| 280 | b14_own13f_s2_d1_all | own13f | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s2 | industry | 791 | 0.03 (0.2) | 0.00 (0.0) | 0.20 (0.4) | 0.03 (0.3) | 0.10 (0.3) | 0.23 (0.4) | -0.03 | -0.01 | 0.01 |
| 281 | b14_own13f_s2_d3_all | own13f | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s2 | industry | 791 | 0.12 (1.2) | 0.17 (0.8) | 0.37 (0.8) | 0.13 (1.3) | 0.26 (1.2) | 0.40 (0.9) | -0.02 | -0.03 | 0.62 |
| 282 | b14_own13f_s2_d5_all | own13f | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s2 | industry | 791 | 0.16 (1.6) | 0.26 (1.2) | 0.37 (0.8) | 0.16 (1.8) | 0.33 (1.6) | 0.38 (0.9) | -0.02 | -0.04 | 0.77 |
| 283 | b14_sic_newsshock_d3_all | sic | propagate | peer shocks with own-news that day, sum 3d, all names | k=3,m=2 | industry | 933 | -0.14 (-0.9) | 0.18 (0.5) | -0.31 (-0.5) | -0.18 (-1.3) | -0.24 (-0.8) | -0.30 (-0.5) | 0.00 | 0.03 | 0.62 |
| 284 | b14_sic_nonewsshock_d3_all | sic | propagate | peer shocks without news, sum 3d, all names | k=3,m=2 | industry | 933 | -0.31 (-1.8) | -0.03 (-0.1) | 0.37 (0.5) | -0.09 (-0.6) | -0.37 (-1.1) | -0.06 (-0.1) | -0.00 | 0.00 | 0.63 |
| 285 | b14_sic_zshock_d3_all | sic | propagate | peer shock in sigma units, sum 3d, all names | k=3,m=2 | industry | 933 | -0.18 (-1.3) | 0.20 (0.6) | -0.11 (-0.2) | -0.18 (-1.4) | -0.17 (-0.6) | -0.08 (-0.1) | 0.00 | 0.02 | 0.62 |
| 286 | b14_sic_s3_d1_all | sic | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s3 | industry | 933 | -0.11 (-0.7) | -0.18 (-0.5) | -0.12 (-0.2) | -0.13 (-0.8) | -0.25 (-0.7) | -0.19 (-0.3) | 0.01 | 0.02 | 0.01 |
| 287 | b14_sic_s3_d3_all | sic | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s3 | industry | 933 | -0.14 (-1.0) | 0.25 (0.8) | -0.10 (-0.2) | -0.12 (-0.9) | -0.10 (-0.3) | -0.07 (-0.1) | 0.00 | 0.02 | 0.62 |
| 288 | b14_sic_s3_d5_all | sic | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s3 | industry | 933 | -0.04 (-0.3) | 0.30 (1.0) | -0.10 (-0.2) | -0.10 (-0.8) | 0.08 (0.3) | -0.01 (-0.0) | 0.00 | 0.03 | 0.76 |
| 289 | b14_sic_s2_d1_all | sic | propagate | peer mean shock, sum over D, all names (0 = none) | D=1,s2 | industry | 933 | -0.19 (-1.2) | -0.12 (-0.4) | -0.06 (-0.1) | -0.16 (-1.2) | -0.17 (-0.6) | -0.13 (-0.2) | 0.00 | 0.01 | 0.01 |
| 290 | b14_sic_s2_d3_all | sic | propagate | peer mean shock, sum over D, all names (0 = none) | D=3,s2 | industry | 933 | -0.03 (-0.2) | 0.19 (0.7) | -0.11 (-0.2) | -0.07 (-0.6) | 0.03 (0.1) | -0.05 (-0.1) | 0.00 | 0.02 | 0.59 |
| 291 | b14_sic_s2_d5_all | sic | propagate | peer mean shock, sum over D, all names (0 = none) | D=5,s2 | industry | 933 | 0.06 (0.5) | 0.22 (0.8) | -0.16 (-0.3) | 0.05 (0.5) | 0.20 (0.8) | -0.08 (-0.2) | 0.00 | 0.03 | 0.74 |
| 292 | b14_learned_4g_5lag | tnic3+news_bz+own13f+sic | learned | sum over graphs and lags 0-4 of expanding-beta x peer shock | k=3,m=2 | industry | 989 | 0.16 (1.6) | -0.08 (-0.4) | -0.11 (-0.3) | 0.17 (1.8) | -0.04 (-0.2) | -0.07 (-0.2) | -0.01 | -0.01 | -0.24 |
| 293 | own_rating_net_w5 | none | own | own upgrades minus downgrades over W (reference) | W=5 | industry | 989 | -0.12 (-0.8) | -0.03 (-0.1) | 0.01 (0.0) | 0.19 (1.3) | 0.37 (1.1) | 0.41 (0.6) | -0.05 | -0.14 | 0.80 |
| 294 | own_rating_net_w21 | none | own | own upgrades minus downgrades over W (reference) | W=21 | industry | 989 | 0.08 (0.8) | 0.06 (0.3) | 0.24 (0.5) | 0.20 (2.0) | 0.39 (1.7) | 0.53 (1.2) | -0.02 | -0.07 | 0.95 |
| 295 | own_guide_net_w63 | none | own | own guidance raises minus cuts over 63 (reference) | W=63 | industry | 989 | -0.03 (-0.2) | 0.04 (0.1) | -0.20 (-0.4) | -0.25 (-1.4) | -0.21 (-0.5) | -0.43 (-0.6) | -0.01 | -0.02 | 0.98 |
| 296 | an_tnic3_peer_rating_w5 | tnic3 | propagate | peer mean net upgrades over W | W=5 | industry | 989 | 0.04 (0.4) | -0.10 (-0.4) | -0.32 (-0.7) | 0.03 (0.3) | -0.03 (-0.2) | -0.18 (-0.4) | -0.00 | -0.01 | 0.76 |
| 297 | an_tnic3_peer_rating_w21 | tnic3 | propagate | peer mean net upgrades over W | W=21 | industry | 989 | -0.02 (-0.2) | -0.22 (-1.1) | -0.34 (-0.8) | 0.00 (0.0) | -0.14 (-0.7) | -0.21 (-0.5) | -0.00 | -0.00 | 0.94 |
| 298 | an_tnic3_peer_guide_w21 | tnic3 | propagate | peer mean net guidance raises over W | W=21 | industry | 989 | 0.00 (0.0) | 0.18 (0.6) | 0.09 (0.2) | 0.06 (0.5) | 0.25 (0.9) | 0.13 (0.2) | -0.00 | -0.01 | 0.94 |
| 299 | an_tnic3_peer_pt_w21 | tnic3 | propagate | peer mean net price-target raises over W | W=21 | industry | 989 | 0.21 (1.4) | 0.29 (0.9) | 1.05 (1.7) | 0.12 (0.7) | 0.52 (1.6) | 1.06 (1.7) | -0.00 | -0.01 | 0.95 |
| 300 | an_tnic3_peer_ratingdayAR_w21 | tnic3 | propagate | peer mean AR on rating-change days over W | W=21 | industry | 989 | 0.05 (0.5) | -0.10 (-0.5) | 0.02 (0.0) | 0.05 (0.6) | -0.06 (-0.3) | 0.05 (0.1) | -0.01 | -0.01 | 0.93 |
| 301 | an_tnic3_peer_rating_w63 | tnic3 | propagate | peer mean net upgrades over W | W=63 | industry | 989 | 0.01 (0.1) | 0.04 (0.2) | -0.01 (-0.0) | 0.01 (0.1) | 0.06 (0.3) | 0.03 (0.1) | -0.00 | -0.00 | 0.98 |
| 302 | an_tnic3_peer_guide_w63 | tnic3 | propagate | peer mean net guidance raises over W | W=63 | industry | 989 | 0.15 (1.6) | 0.43 (2.1) | 0.46 (1.1) | 0.18 (1.9) | 0.46 (2.2) | 0.49 (1.2) | -0.00 | -0.01 | 0.98 |
| 303 | an_news_bz_peer_rating_w5 | news_bz | propagate | peer mean net upgrades over W | W=5 | industry | 989 | -0.03 (-0.4) | 0.06 (0.3) | -0.17 (-0.5) | 0.02 (0.2) | 0.10 (0.6) | -0.07 (-0.2) | -0.00 | -0.01 | 0.77 |
| 304 | an_news_bz_peer_rating_w21 | news_bz | propagate | peer mean net upgrades over W | W=21 | industry | 989 | -0.01 (-0.1) | -0.09 (-0.5) | -0.28 (-0.8) | 0.02 (0.2) | 0.01 (0.1) | -0.19 (-0.5) | -0.00 | -0.00 | 0.94 |
| 305 | an_news_bz_peer_guide_w21 | news_bz | propagate | peer mean net guidance raises over W | W=21 | industry | 989 | 0.12 (1.1) | 0.23 (1.0) | 0.10 (0.2) | 0.09 (0.8) | 0.15 (0.6) | 0.11 (0.2) | -0.00 | -0.00 | 0.94 |
| 306 | an_news_bz_peer_pt_w21 | news_bz | propagate | peer mean net price-target raises over W | W=21 | industry | 989 | 0.05 (0.4) | 0.23 (0.8) | 0.34 (0.6) | 0.06 (0.4) | 0.15 (0.5) | 0.60 (1.0) | -0.00 | -0.01 | 0.95 |
| 307 | an_news_bz_peer_ratingdayAR_w21 | news_bz | propagate | peer mean AR on rating-change days over W | W=21 | industry | 989 | -0.11 (-1.5) | -0.29 (-1.7) | -0.43 (-1.3) | -0.07 (-1.0) | -0.17 (-1.0) | -0.24 (-0.7) | -0.00 | -0.01 | 0.93 |
| 308 | an_news_bz_peer_rating_w63 | news_bz | propagate | peer mean net upgrades over W | W=63 | industry | 989 | 0.01 (0.1) | -0.05 (-0.3) | -0.11 (-0.3) | 0.00 (0.0) | -0.07 (-0.4) | -0.09 (-0.3) | -0.00 | -0.00 | 0.98 |
| 309 | an_news_bz_peer_guide_w63 | news_bz | propagate | peer mean net guidance raises over W | W=63 | industry | 989 | 0.17 (1.9) | 0.30 (1.6) | 0.56 (1.5) | 0.09 (1.1) | 0.23 (1.3) | 0.50 (1.4) | -0.00 | -0.00 | 0.98 |
| 310 | an_own13f_peer_rating_w5 | own13f | propagate | peer mean net upgrades over W | W=5 | industry | 989 | -0.07 (-0.7) | 0.12 (0.6) | 0.03 (0.1) | -0.09 (-0.9) | 0.09 (0.4) | 0.06 (0.1) | -0.00 | -0.00 | 0.78 |
| 311 | an_own13f_peer_rating_w21 | own13f | propagate | peer mean net upgrades over W | W=21 | industry | 989 | -0.02 (-0.2) | 0.01 (0.1) | 0.09 (0.2) | -0.00 (-0.0) | 0.10 (0.5) | 0.30 (0.7) | 0.00 | 0.00 | 0.95 |
| 312 | an_own13f_peer_guide_w21 | own13f | propagate | peer mean net guidance raises over W | W=21 | industry | 989 | 0.18 (1.4) | 0.54 (1.9) | 0.89 (1.6) | 0.07 (0.5) | 0.01 (0.0) | 0.50 (0.9) | -0.00 | -0.00 | 0.93 |
| 313 | an_own13f_peer_pt_w21 | own13f | propagate | peer mean net price-target raises over W | W=21 | industry | 989 | 0.09 (0.5) | 0.15 (0.4) | 0.22 (0.3) | -0.22 (-1.3) | -0.21 (-0.6) | -0.21 (-0.3) | -0.00 | -0.00 | 0.95 |
| 314 | an_own13f_peer_ratingdayAR_w21 | own13f | propagate | peer mean AR on rating-change days over W | W=21 | industry | 989 | 0.02 (0.2) | 0.01 (0.0) | 0.25 (0.6) | 0.03 (0.3) | 0.10 (0.5) | 0.48 (1.1) | -0.00 | -0.01 | 0.93 |
| 315 | an_own13f_peer_rating_w63 | own13f | propagate | peer mean net upgrades over W | W=63 | industry | 989 | 0.13 (1.3) | 0.35 (1.6) | 0.93 (2.0) | 0.11 (1.2) | 0.38 (1.8) | 0.94 (2.2) | -0.00 | -0.00 | 0.98 |
| 316 | an_own13f_peer_guide_w63 | own13f | propagate | peer mean net guidance raises over W | W=63 | industry | 989 | 0.27 (2.5) | 0.52 (2.2) | 0.84 (1.9) | 0.12 (1.2) | 0.25 (1.2) | 0.48 (1.1) | -0.00 | -0.01 | 0.98 |
| 317 | an_sic_peer_rating_w5 | sic | propagate | peer mean net upgrades over W | W=5 | industry | 989 | 0.05 (0.4) | 0.02 (0.1) | -0.07 (-0.1) | 0.10 (0.9) | 0.01 (0.0) | -0.09 (-0.2) | 0.00 | 0.02 | 0.77 |
| 318 | an_sic_peer_rating_w21 | sic | propagate | peer mean net upgrades over W | W=21 | industry | 989 | -0.07 (-0.7) | -0.15 (-0.7) | -0.64 (-1.4) | -0.06 (-0.6) | -0.18 (-0.8) | -0.64 (-1.4) | 0.00 | 0.01 | 0.94 |
| 319 | an_sic_peer_guide_w21 | sic | propagate | peer mean net guidance raises over W | W=21 | industry | 989 | -0.22 (-1.6) | -0.32 (-1.0) | -0.33 (-0.6) | -0.11 (-0.9) | -0.18 (-0.6) | -0.21 (-0.4) | 0.00 | 0.00 | 0.94 |
| 320 | an_sic_peer_pt_w21 | sic | propagate | peer mean net price-target raises over W | W=21 | industry | 989 | 0.19 (1.2) | 0.24 (0.7) | 0.48 (0.6) | 0.43 (2.7) | 0.41 (1.2) | 0.53 (0.7) | -0.00 | -0.00 | 0.95 |
| 321 | an_sic_peer_ratingdayAR_w21 | sic | propagate | peer mean AR on rating-change days over W | W=21 | industry | 989 | -0.14 (-1.3) | -0.25 (-1.1) | -0.65 (-1.4) | -0.15 (-1.4) | -0.27 (-1.2) | -0.74 (-1.6) | 0.00 | 0.01 | 0.93 |
| 322 | an_sic_peer_rating_w63 | sic | propagate | peer mean net upgrades over W | W=63 | industry | 989 | -0.21 (-2.0) | -0.35 (-1.6) | -0.93 (-2.0) | -0.19 (-1.9) | -0.38 (-1.7) | -0.97 (-2.1) | 0.00 | 0.01 | 0.98 |
| 323 | an_sic_peer_guide_w63 | sic | propagate | peer mean net guidance raises over W | W=63 | industry | 989 | -0.09 (-0.8) | -0.09 (-0.4) | -0.17 (-0.3) | -0.11 (-1.1) | -0.17 (-0.7) | -0.34 (-0.7) | 0.00 | 0.00 | 0.98 |
| 324 | b13N_tnic3_annAR_w21 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=21 | industry | 989 | 0.06 (0.7) | -0.04 (-0.2) | 0.24 (0.6) | 0.03 (0.3) | -0.05 (-0.2) | 0.27 (0.7) | -0.01 | -0.01 | 0.91 |
| 325 | b13N_tnic3_annAR_w42 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=42 | industry | 989 | 0.27 (3.0) | 0.44 (2.2) | 0.59 (1.5) | 0.25 (2.8) | 0.42 (2.1) | 0.55 (1.4) | -0.01 | -0.02 | 0.95 |
| 326 | b13N_tnic3_nonannAR_w42 | tnic3 | propagate | peer mean of non-announcement-day AR over W (control) | W=42 | industry | 989 | 0.07 (0.4) | 0.12 (0.4) | 0.33 (0.5) | 0.05 (0.3) | 0.19 (0.7) | 0.40 (0.8) | -0.03 | -0.06 | 0.95 |
| 327 | b13N_tnic3_annARz_w42 | tnic3 | propagate | peer mean of vol-scaled announcement-day AR over W | W=42 | industry | 989 | 0.24 (2.7) | 0.38 (2.0) | 0.59 (1.5) | 0.21 (2.4) | 0.35 (1.8) | 0.51 (1.3) | -0.01 | -0.01 | 0.95 |
| 328 | b13N_tnic3_eps_w42 | tnic3 | propagate | peer mean EPS surprise/price over W | W=42 | industry | 989 | 0.23 (2.3) | 0.36 (1.7) | 0.65 (1.4) | 0.36 (3.5) | 0.59 (2.7) | 1.02 (2.2) | -0.00 | -0.00 | 0.95 |
| 329 | b13N_tnic3_rev_w42 | tnic3 | propagate | peer mean revenue surprise % over W | W=42 | industry | 989 | 0.22 (2.0) | 0.19 (0.8) | 0.35 (0.7) | 0.10 (0.9) | -0.04 (-0.1) | 0.07 (0.1) | -0.00 | -0.00 | 0.95 |
| 330 | b13N_tnic3_annAR_w63 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=63 | industry | 989 | 0.15 (1.7) | 0.19 (0.9) | 0.09 (0.2) | 0.16 (1.8) | 0.20 (1.0) | 0.04 (0.1) | -0.01 | -0.01 | 0.98 |
| 331 | b13N_tnic3_nonannAR_w63 | tnic3 | propagate | peer mean of non-announcement-day AR over W (control) | W=63 | industry | 989 | 0.13 (0.8) | 0.23 (0.7) | 0.50 (0.7) | 0.06 (0.4) | 0.20 (0.7) | 0.62 (1.1) | -0.02 | -0.05 | 0.96 |
| 332 | b13N_tnic3_annARz_w63 | tnic3 | propagate | peer mean of vol-scaled announcement-day AR over W | W=63 | industry | 989 | 0.19 (2.3) | 0.25 (1.3) | 0.22 (0.6) | 0.18 (2.2) | 0.23 (1.2) | 0.11 (0.3) | -0.01 | -0.01 | 0.98 |
| 333 | b13N_tnic3_eps_w63 | tnic3 | propagate | peer mean EPS surprise/price over W | W=63 | industry | 989 | 0.12 (1.2) | 0.16 (0.8) | 0.24 (0.5) | 0.15 (1.5) | 0.24 (1.1) | 0.50 (1.1) | -0.00 | -0.00 | 0.98 |
| 334 | b13N_tnic3_rev_w63 | tnic3 | propagate | peer mean revenue surprise % over W | W=63 | industry | 989 | 0.12 (1.0) | 0.10 (0.4) | 0.20 (0.4) | -0.08 (-0.7) | -0.22 (-0.9) | -0.15 (-0.3) | -0.00 | -0.00 | 0.98 |
| 335 | b13N_tnic3_annAR_w126 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=126 | industry | 989 | 0.11 (1.3) | 0.20 (1.0) | 0.42 (1.0) | 0.10 (1.1) | 0.17 (0.9) | 0.33 (0.8) | -0.00 | -0.01 | 0.99 |
| 336 | b13N_news_bz_annAR_w21 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=21 | industry | 989 | 0.06 (0.8) | -0.04 (-0.2) | 0.25 (0.7) | 0.06 (0.7) | -0.06 (-0.4) | 0.28 (0.8) | -0.01 | -0.01 | 0.92 |
| 337 | b13N_news_bz_annAR_w42 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=42 | industry | 989 | 0.11 (1.4) | 0.11 (0.7) | 0.43 (1.3) | 0.13 (1.8) | 0.19 (1.2) | 0.61 (1.7) | -0.01 | -0.01 | 0.96 |
| 338 | b13N_news_bz_nonannAR_w42 | news_bz | propagate | peer mean of non-announcement-day AR over W (control) | W=42 | industry | 989 | 0.07 (0.5) | -0.08 (-0.3) | 0.02 (0.0) | 0.00 (0.0) | -0.10 (-0.5) | -0.06 (-0.1) | -0.03 | -0.06 | 0.96 |
| 339 | b13N_news_bz_annARz_w42 | news_bz | propagate | peer mean of vol-scaled announcement-day AR over W | W=42 | industry | 989 | 0.15 (2.1) | 0.24 (1.4) | 0.52 (1.5) | 0.17 (2.2) | 0.27 (1.6) | 0.63 (1.7) | -0.01 | -0.01 | 0.96 |
| 340 | b13N_news_bz_eps_w42 | news_bz | propagate | peer mean EPS surprise/price over W | W=42 | industry | 989 | 0.11 (1.2) | 0.21 (1.1) | 0.41 (1.0) | 0.08 (0.9) | 0.14 (0.7) | 0.27 (0.6) | -0.00 | -0.01 | 0.95 |
| 341 | b13N_news_bz_rev_w42 | news_bz | propagate | peer mean revenue surprise % over W | W=42 | industry | 989 | 0.09 (1.0) | -0.02 (-0.1) | 0.25 (0.5) | 0.00 (0.0) | -0.14 (-0.7) | -0.00 (-0.0) | -0.00 | -0.00 | 0.95 |
| 342 | b13N_news_bz_annAR_w63 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=63 | industry | 989 | 0.16 (2.1) | 0.23 (1.4) | 0.49 (1.4) | 0.16 (2.1) | 0.32 (1.8) | 0.73 (2.1) | -0.01 | -0.01 | 0.98 |
| 343 | b13N_news_bz_nonannAR_w63 | news_bz | propagate | peer mean of non-announcement-day AR over W (control) | W=63 | industry | 989 | 0.13 (0.9) | 0.05 (0.2) | 0.29 (0.5) | 0.03 (0.3) | -0.04 (-0.2) | 0.19 (0.4) | -0.02 | -0.05 | 0.97 |
| 344 | b13N_news_bz_annARz_w63 | news_bz | propagate | peer mean of vol-scaled announcement-day AR over W | W=63 | industry | 989 | 0.20 (2.6) | 0.38 (2.2) | 0.66 (1.9) | 0.18 (2.4) | 0.40 (2.3) | 0.83 (2.3) | -0.01 | -0.01 | 0.98 |
| 345 | b13N_news_bz_eps_w63 | news_bz | propagate | peer mean EPS surprise/price over W | W=63 | industry | 989 | 0.07 (0.8) | 0.19 (1.0) | 0.32 (0.8) | 0.04 (0.4) | 0.04 (0.2) | 0.00 (0.0) | -0.00 | -0.01 | 0.98 |
| 346 | b13N_news_bz_rev_w63 | news_bz | propagate | peer mean revenue surprise % over W | W=63 | industry | 989 | 0.09 (1.0) | 0.10 (0.5) | 0.21 (0.5) | -0.02 (-0.2) | -0.05 (-0.3) | -0.06 (-0.1) | -0.00 | -0.00 | 0.98 |
| 347 | b13N_news_bz_annAR_w126 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=126 | industry | 989 | 0.21 (2.7) | 0.42 (2.3) | 0.90 (2.6) | 0.20 (2.5) | 0.49 (2.7) | 1.06 (3.0) | -0.01 | -0.01 | 0.99 |
| 348 | b13N_own13f_annAR_w21 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=21 | industry | 989 | 0.15 (1.6) | 0.31 (1.4) | 0.77 (1.9) | 0.11 (1.2) | 0.25 (1.2) | 0.71 (1.8) | -0.00 | -0.01 | 0.92 |
| 349 | b13N_own13f_annAR_w42 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=42 | industry | 989 | 0.17 (1.7) | 0.35 (1.5) | 0.47 (1.1) | 0.04 (0.5) | 0.17 (0.8) | 0.27 (0.7) | -0.00 | -0.01 | 0.96 |
| 350 | b13N_own13f_nonannAR_w42 | own13f | propagate | peer mean of non-announcement-day AR over W (control) | W=42 | industry | 989 | 0.22 (1.4) | 0.42 (1.1) | 0.33 (0.5) | 0.27 (2.1) | 0.51 (1.8) | 0.37 (0.7) | -0.02 | -0.04 | 0.96 |
| 351 | b13N_own13f_annARz_w42 | own13f | propagate | peer mean of vol-scaled announcement-day AR over W | W=42 | industry | 989 | 0.16 (1.8) | 0.35 (1.6) | 0.52 (1.3) | 0.08 (0.9) | 0.22 (1.1) | 0.37 (0.9) | -0.00 | -0.01 | 0.96 |
| 352 | b13N_own13f_eps_w42 | own13f | propagate | peer mean EPS surprise/price over W | W=42 | industry | 989 | 0.12 (1.2) | 0.09 (0.4) | 0.35 (0.8) | 0.10 (1.1) | 0.09 (0.4) | 0.22 (0.5) | -0.00 | -0.00 | 0.95 |
| 353 | b13N_own13f_rev_w42 | own13f | propagate | peer mean revenue surprise % over W | W=42 | industry | 989 | 0.18 (1.7) | 0.20 (0.9) | 0.43 (0.9) | 0.10 (1.1) | 0.08 (0.4) | 0.15 (0.3) | -0.00 | -0.00 | 0.95 |
| 354 | b13N_own13f_annAR_w63 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=63 | industry | 989 | 0.13 (1.3) | 0.24 (1.0) | 0.25 (0.6) | 0.02 (0.2) | 0.07 (0.3) | 0.13 (0.3) | -0.00 | -0.01 | 0.98 |
| 355 | b13N_own13f_nonannAR_w63 | own13f | propagate | peer mean of non-announcement-day AR over W (control) | W=63 | industry | 989 | 0.18 (1.1) | 0.35 (1.0) | 0.30 (0.4) | 0.16 (1.2) | 0.33 (1.2) | 0.12 (0.2) | -0.02 | -0.04 | 0.97 |
| 356 | b13N_own13f_annARz_w63 | own13f | propagate | peer mean of vol-scaled announcement-day AR over W | W=63 | industry | 989 | 0.12 (1.3) | 0.20 (0.9) | 0.26 (0.6) | 0.06 (0.7) | 0.12 (0.6) | 0.21 (0.5) | -0.00 | -0.01 | 0.98 |
| 357 | b13N_own13f_eps_w63 | own13f | propagate | peer mean EPS surprise/price over W | W=63 | industry | 989 | 0.17 (1.7) | 0.13 (0.6) | 0.33 (0.7) | 0.10 (1.0) | 0.03 (0.1) | 0.15 (0.4) | -0.00 | -0.00 | 0.98 |
| 358 | b13N_own13f_rev_w63 | own13f | propagate | peer mean revenue surprise % over W | W=63 | industry | 989 | 0.21 (2.0) | 0.26 (1.1) | 0.18 (0.4) | 0.10 (1.1) | 0.09 (0.4) | -0.07 (-0.2) | -0.00 | -0.00 | 0.98 |
| 359 | b13N_own13f_annAR_w126 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=126 | industry | 989 | 0.17 (1.7) | 0.21 (0.9) | -0.02 (-0.0) | 0.04 (0.4) | 0.05 (0.3) | -0.15 (-0.4) | -0.00 | -0.00 | 0.98 |
| 360 | b13N_sic_annAR_w21 | sic | propagate | peer mean of announcement-day AR summed over W (all names) | W=21 | industry | 989 | -0.16 (-1.4) | -0.05 (-0.2) | -0.13 (-0.3) | -0.19 (-1.8) | -0.13 (-0.6) | -0.20 (-0.4) | 0.00 | 0.02 | 0.91 |
| 361 | b13N_sic_annAR_w42 | sic | propagate | peer mean of announcement-day AR summed over W (all names) | W=42 | industry | 989 | -0.07 (-0.6) | -0.05 (-0.2) | -0.33 (-0.7) | -0.06 (-0.6) | -0.09 (-0.4) | -0.30 (-0.7) | 0.00 | 0.01 | 0.95 |
| 362 | b13N_sic_nonannAR_w42 | sic | propagate | peer mean of non-announcement-day AR over W (control) | W=42 | industry | 989 | -0.14 (-1.2) | -0.30 (-1.1) | -0.88 (-1.6) | -0.22 (-1.9) | -0.40 (-1.5) | -0.97 (-1.8) | 0.00 | 0.00 | 0.95 |
| 363 | b13N_sic_annARz_w42 | sic | propagate | peer mean of vol-scaled announcement-day AR over W | W=42 | industry | 989 | -0.07 (-0.7) | -0.09 (-0.4) | -0.26 (-0.6) | -0.09 (-0.9) | -0.12 (-0.6) | -0.18 (-0.4) | 0.00 | 0.01 | 0.95 |
| 364 | b13N_sic_eps_w42 | sic | propagate | peer mean EPS surprise/price over W | W=42 | industry | 989 | 0.40 (3.5) | 0.80 (3.3) | 1.01 (2.1) | 0.21 (1.8) | 0.42 (1.7) | 0.44 (0.9) | -0.00 | 0.00 | 0.94 |
| 365 | b13N_sic_rev_w42 | sic | propagate | peer mean revenue surprise % over W | W=42 | industry | 989 | 0.23 (2.0) | 0.32 (1.3) | 0.28 (0.5) | 0.07 (0.6) | 0.17 (0.7) | -0.14 (-0.3) | -0.00 | 0.00 | 0.94 |
| 366 | b13N_sic_annAR_w63 | sic | propagate | peer mean of announcement-day AR summed over W (all names) | W=63 | industry | 989 | -0.11 (-1.1) | -0.25 (-1.1) | -0.51 (-1.2) | -0.09 (-0.9) | -0.24 (-1.1) | -0.45 (-1.1) | 0.00 | 0.01 | 0.98 |
| 367 | b13N_sic_nonannAR_w63 | sic | propagate | peer mean of non-announcement-day AR over W (control) | W=63 | industry | 989 | -0.14 (-1.1) | -0.23 (-0.9) | -0.55 (-1.0) | -0.19 (-1.6) | -0.34 (-1.3) | -0.68 (-1.3) | 0.00 | 0.00 | 0.97 |
| 368 | b13N_sic_annARz_w63 | sic | propagate | peer mean of vol-scaled announcement-day AR over W | W=63 | industry | 989 | -0.08 (-0.8) | -0.23 (-1.1) | -0.25 (-0.7) | -0.06 (-0.7) | -0.21 (-1.0) | -0.16 (-0.4) | 0.00 | 0.01 | 0.98 |
| 369 | b13N_sic_eps_w63 | sic | propagate | peer mean EPS surprise/price over W | W=63 | industry | 989 | 0.36 (3.0) | 0.65 (2.7) | 1.01 (2.1) | 0.30 (2.6) | 0.52 (2.1) | 0.62 (1.3) | -0.00 | 0.00 | 0.98 |
| 370 | b13N_sic_rev_w63 | sic | propagate | peer mean revenue surprise % over W | W=63 | industry | 989 | 0.11 (0.9) | 0.11 (0.4) | -0.08 (-0.2) | -0.09 (-0.8) | -0.12 (-0.5) | -0.69 (-1.3) | -0.00 | 0.00 | 0.98 |
| 371 | b13N_sic_annAR_w126 | sic | propagate | peer mean of announcement-day AR summed over W (all names) | W=126 | industry | 989 | -0.09 (-0.9) | -0.03 (-0.2) | -0.03 (-0.1) | 0.01 (0.1) | 0.08 (0.4) | 0.18 (0.4) | 0.00 | 0.01 | 0.99 |
| 372 | b13E_tnic310_eps_w21 | tnic3 | propagate | peer mean EPS surprise/price summed over W | W=21,k=10 | industry | 989 | -0.05 (-0.5) | -0.35 (-1.5) | -0.24 (-0.5) | -0.04 (-0.4) | -0.14 (-0.6) | 0.23 (0.5) | -0.00 | -0.00 | 0.92 |
| 373 | b13E_tnic310_eps_w126 | tnic3 | propagate | peer mean EPS surprise/price summed over W | W=126,k=10 | industry | 989 | 0.06 (0.6) | 0.01 (0.1) | 0.13 (0.3) | 0.06 (0.7) | 0.01 (0.0) | 0.30 (0.7) | -0.00 | 0.00 | 0.99 |
| 374 | b13E_tnic310_eps_w63_gap | tnic3 | propagate | peer EPS surprise minus 0.5 own, 63 | W=63,k=10 | industry | 989 | -0.15 (-1.7) | -0.14 (-0.8) | -0.02 (-0.0) | 0.06 (0.7) | 0.16 (0.9) | 0.52 (1.4) | 0.00 | 0.02 | 0.98 |
| 375 | b13E_tnic310_eps_w63_pre | tnic3 | propagate | peer EPS surprise 63, own expected in 10d | W=63,k=10 | industry | 151 | 0.10 (0.4) | 0.19 (0.3) | -1.92 (-1.7) | 0.04 (0.2) | 0.12 (0.2) | -1.49 (-1.3) | -0.00 | 0.00 | 0.94 |
| 376 | b13E_news_bz10_eps_w21 | news_bz | propagate | peer mean EPS surprise/price summed over W | W=21,k=10 | industry | 989 | 0.04 (0.5) | 0.15 (0.7) | 0.36 (1.0) | -0.04 (-0.4) | -0.02 (-0.1) | 0.24 (0.6) | -0.00 | -0.01 | 0.92 |
| 377 | b13E_news_bz10_eps_w42 | news_bz | propagate | peer mean EPS surprise/price summed over W | W=42,k=10 | industry | 989 | 0.11 (1.2) | 0.21 (1.1) | 0.41 (1.0) | 0.08 (0.9) | 0.14 (0.7) | 0.27 (0.6) | -0.00 | -0.01 | 0.95 |
| 378 | b13E_news_bz10_eps_w63 | news_bz | propagate | peer mean EPS surprise/price summed over W | W=63,k=10 | industry | 989 | 0.07 (0.8) | 0.19 (1.0) | 0.32 (0.8) | 0.04 (0.4) | 0.04 (0.2) | 0.00 (0.0) | -0.00 | -0.01 | 0.98 |
| 379 | b13E_news_bz10_eps_w126 | news_bz | propagate | peer mean EPS surprise/price summed over W | W=126,k=10 | industry | 989 | 0.09 (1.0) | 0.21 (1.1) | 0.47 (1.1) | 0.06 (0.7) | 0.10 (0.5) | 0.26 (0.6) | -0.00 | -0.00 | 0.99 |
| 380 | b13E_news_bz10_eps_w63_gap | news_bz | propagate | peer EPS surprise minus 0.5 own, 63 | W=63,k=10 | industry | 989 | -0.12 (-1.6) | -0.01 (-0.1) | 0.13 (0.4) | -0.03 (-0.3) | 0.01 (0.1) | 0.14 (0.3) | 0.00 | 0.01 | 0.98 |
| 381 | b13E_news_bz10_eps_w63_pre | news_bz | propagate | peer EPS surprise 63, own expected in 10d | W=63,k=10 | industry | 168 | 0.14 (0.6) | 0.12 (0.2) | -0.79 (-0.8) | 0.05 (0.2) | -0.06 (-0.1) | -0.86 (-0.8) | -0.00 | 0.00 | 0.94 |
| 382 | b13E_own13f10_eps_w21 | own13f | propagate | peer mean EPS surprise/price summed over W | W=21,k=10 | industry | 989 | 0.03 (0.3) | 0.02 (0.1) | 0.07 (0.2) | -0.00 (-0.0) | 0.01 (0.0) | 0.06 (0.1) | -0.00 | -0.00 | 0.91 |
| 383 | b13E_own13f10_eps_w42 | own13f | propagate | peer mean EPS surprise/price summed over W | W=42,k=10 | industry | 989 | 0.12 (1.2) | 0.09 (0.4) | 0.35 (0.8) | 0.10 (1.1) | 0.09 (0.4) | 0.22 (0.5) | -0.00 | -0.00 | 0.95 |
| 384 | b13E_own13f10_eps_w63 | own13f | propagate | peer mean EPS surprise/price summed over W | W=63,k=10 | industry | 989 | 0.17 (1.7) | 0.13 (0.6) | 0.33 (0.7) | 0.10 (1.0) | 0.03 (0.1) | 0.15 (0.4) | -0.00 | -0.00 | 0.98 |
| 385 | b13E_own13f10_eps_w126 | own13f | propagate | peer mean EPS surprise/price summed over W | W=126,k=10 | industry | 989 | 0.20 (2.0) | 0.20 (0.9) | 0.27 (0.6) | 0.09 (1.0) | 0.06 (0.3) | -0.04 (-0.1) | -0.00 | -0.00 | 0.99 |
| 386 | b13E_own13f10_eps_w63_gap | own13f | propagate | peer EPS surprise minus 0.5 own, 63 | W=63,k=10 | industry | 989 | 0.03 (0.3) | 0.17 (0.9) | 0.60 (1.5) | 0.03 (0.4) | -0.02 (-0.1) | 0.30 (0.8) | 0.00 | 0.02 | 0.98 |
| 387 | b13E_own13f10_eps_w63_pre | own13f | propagate | peer EPS surprise 63, own expected in 10d | W=63,k=10 | industry | 146 | 0.55 (2.2) | 1.18 (2.1) | 0.41 (0.4) | 0.24 (0.9) | 1.04 (1.8) | 0.48 (0.4) | -0.00 | -0.01 | 0.94 |
| 388 | b13E_sic10_eps_w21 | sic | propagate | peer mean EPS surprise/price summed over W | W=21,k=10 | industry | 989 | 0.27 (2.2) | 0.20 (0.7) | 0.48 (0.9) | 0.04 (0.3) | -0.05 (-0.2) | 0.11 (0.2) | 0.00 | 0.01 | 0.90 |
| 389 | b13E_sic10_eps_w126 | sic | propagate | peer mean EPS surprise/price summed over W | W=126,k=10 | industry | 989 | 0.33 (2.8) | 0.58 (2.3) | 0.86 (1.6) | 0.22 (2.0) | 0.31 (1.3) | 0.31 (0.6) | -0.00 | 0.00 | 0.99 |
| 390 | b13E_sic10_eps_w63_gap | sic | propagate | peer EPS surprise minus 0.5 own, 63 | W=63,k=10 | industry | 989 | 0.01 (0.1) | 0.20 (0.9) | 0.60 (1.3) | 0.12 (1.3) | 0.29 (1.4) | 0.59 (1.4) | 0.01 | 0.02 | 0.98 |
| 391 | b13E_sic10_eps_w63_pre | sic | propagate | peer EPS surprise 63, own expected in 10d | W=63,k=10 | industry | 172 | 0.39 (1.5) | 0.14 (0.3) | -0.49 (-0.4) | 0.32 (1.2) | 0.18 (0.3) | -0.21 (-0.2) | -0.01 | -0.00 | 0.93 |
| 392 | b13E_sicNone_eps_w21 | sic | propagate | peer mean EPS surprise/price summed over W | W=21,k=None | industry | 989 | 0.09 (0.7) | 0.07 (0.3) | 0.33 (0.6) | 0.07 (0.6) | -0.11 (-0.4) | -0.07 (-0.1) | 0.01 | 0.02 | 0.89 |
| 393 | b13E_sicNone_eps_w42 | sic | propagate | peer mean EPS surprise/price summed over W | W=42,k=None | industry | 989 | 0.28 (2.6) | 0.54 (2.3) | 0.68 (1.4) | 0.13 (1.2) | 0.20 (0.9) | 0.05 (0.1) | 0.00 | 0.01 | 0.94 |
| 394 | b13E_sicNone_eps_w63 | sic | propagate | peer mean EPS surprise/price summed over W | W=63,k=None | industry | 989 | 0.23 (2.2) | 0.35 (1.5) | 0.77 (1.7) | 0.11 (1.1) | 0.05 (0.2) | 0.10 (0.2) | 0.00 | 0.01 | 0.97 |
| 395 | b13E_sicNone_eps_w126 | sic | propagate | peer mean EPS surprise/price summed over W | W=126,k=None | industry | 989 | 0.23 (2.1) | 0.35 (1.5) | 0.55 (1.1) | 0.10 (1.0) | -0.04 (-0.2) | -0.15 (-0.3) | 0.00 | 0.01 | 0.99 |
| 396 | b13E_sicNone_eps_w63_gap | sic | propagate | peer EPS surprise minus 0.5 own, 63 | W=63,k=None | industry | 989 | -0.08 (-0.9) | -0.01 (-0.0) | 0.27 (0.6) | -0.01 (-0.1) | -0.09 (-0.4) | 0.06 (0.1) | 0.01 | 0.02 | 0.98 |
| 397 | b13E_sicNone_eps_w63_pre | sic | propagate | peer EPS surprise 63, own expected in 10d | W=63,k=None | industry | 172 | -0.14 (-0.6) | 0.12 (0.2) | -0.04 (-0.0) | -0.32 (-1.3) | -0.14 (-0.2) | 0.21 (0.2) | 0.00 | 0.01 | 0.91 |
| 398 | b13E_tnic325_eps_w21 | tnic3 | propagate | peer mean EPS surprise/price summed over W | W=21,k=25 | industry | 989 | -0.11 (-1.0) | -0.37 (-1.5) | -0.35 (-0.7) | 0.04 (0.3) | -0.13 (-0.5) | 0.19 (0.4) | -0.00 | -0.00 | 0.91 |
| 399 | b13E_tnic325_eps_w42 | tnic3 | propagate | peer mean EPS surprise/price summed over W | W=42,k=25 | industry | 989 | 0.24 (2.2) | 0.31 (1.3) | 0.54 (1.0) | 0.36 (3.4) | 0.59 (2.6) | 1.02 (2.1) | -0.00 | -0.00 | 0.95 |
| 400 | b13E_tnic325_eps_w63 | tnic3 | propagate | peer mean EPS surprise/price summed over W | W=63,k=25 | industry | 989 | 0.13 (1.2) | 0.19 (0.8) | 0.28 (0.5) | 0.20 (2.0) | 0.36 (1.6) | 0.62 (1.3) | -0.00 | -0.00 | 0.98 |
| 401 | b13E_tnic325_eps_w126 | tnic3 | propagate | peer mean EPS surprise/price summed over W | W=126,k=25 | industry | 989 | 0.05 (0.5) | 0.02 (0.1) | 0.18 (0.4) | 0.09 (0.9) | 0.11 (0.5) | 0.36 (0.8) | -0.00 | -0.00 | 0.99 |
| 402 | b13E_tnic325_eps_w63_gap | tnic3 | propagate | peer EPS surprise minus 0.5 own, 63 | W=63,k=25 | industry | 989 | -0.14 (-1.7) | -0.19 (-1.0) | -0.18 (-0.4) | 0.10 (1.2) | 0.26 (1.4) | 0.58 (1.6) | 0.01 | 0.02 | 0.98 |
| 403 | b13E_tnic325_eps_w63_pre | tnic3 | propagate | peer EPS surprise 63, own expected in 10d | W=63,k=25 | industry | 151 | 0.38 (1.5) | 0.33 (0.6) | -1.54 (-1.3) | 0.36 (1.4) | 0.21 (0.4) | -1.04 (-0.9) | -0.00 | -0.00 | 0.94 |
| 404 | b13E_combo4_eps_w42 | tnic3+news_bz+own13f+sic | propagate | mean over 4 graphs of peer EPS surprise | W=42 | industry | 989 | 0.29 (2.9) | 0.41 (1.9) | 0.83 (1.9) | 0.24 (2.4) | 0.34 (1.6) | 0.66 (1.4) | -0.00 | -0.00 | 0.95 |
| 405 | b13E_combo2_eps_w42 | tnic3+sic | propagate | mean of tnic3 and sic peer EPS surprise | W=42 | industry | 989 | 0.36 (3.3) | 0.64 (2.8) | 1.19 (2.6) | 0.34 (3.1) | 0.58 (2.5) | 1.05 (2.3) | -0.00 | -0.00 | 0.95 |
| 406 | b13E_combo4_eps_w63 | tnic3+news_bz+own13f+sic | propagate | mean over 4 graphs of peer EPS surprise | W=63 | industry | 989 | 0.25 (2.5) | 0.38 (1.7) | 0.60 (1.4) | 0.19 (1.9) | 0.18 (0.8) | 0.24 (0.5) | -0.00 | -0.00 | 0.98 |
| 407 | b13E_combo2_eps_w63 | tnic3+sic | propagate | mean of tnic3 and sic peer EPS surprise | W=63 | industry | 989 | 0.31 (2.8) | 0.51 (2.2) | 0.73 (1.5) | 0.25 (2.3) | 0.39 (1.7) | 0.52 (1.1) | -0.00 | -0.00 | 0.98 |
| 408 | b13N_news_bz10_annAR_w189 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=189,k=10 | industry | 989 | 0.21 (2.6) | 0.45 (2.5) | 0.87 (2.4) | 0.17 (2.3) | 0.50 (2.8) | 1.06 (3.0) | -0.00 | -0.01 | 0.99 |
| 409 | b13N_news_bz10_annAR_w252 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=252,k=10 | industry | 989 | 0.27 (3.4) | 0.59 (3.1) | 1.12 (3.2) | 0.22 (2.9) | 0.60 (3.5) | 1.27 (3.7) | -0.00 | -0.01 | 0.99 |
| 410 | b13N_news_bz25_annAR_w63 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=63,k=25 | industry | 989 | 0.15 (1.9) | 0.17 (1.0) | 0.41 (1.2) | 0.15 (2.0) | 0.27 (1.5) | 0.65 (1.8) | -0.01 | -0.01 | 0.98 |
| 411 | b13N_news_bz25_annAR_w126 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=126,k=25 | industry | 989 | 0.24 (3.0) | 0.49 (2.7) | 1.01 (2.9) | 0.22 (2.8) | 0.55 (3.0) | 1.16 (3.3) | -0.01 | -0.01 | 0.99 |
| 412 | b13N_news_bz25_annAR_w189 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=189,k=25 | industry | 989 | 0.26 (3.2) | 0.54 (2.9) | 1.00 (2.7) | 0.22 (2.8) | 0.57 (3.2) | 1.19 (3.4) | -0.00 | -0.01 | 0.99 |
| 413 | b13N_news_bz25_annAR_w252 | news_bz | propagate | peer mean of announcement-day AR summed over W (all names) | W=252,k=25 | industry | 989 | 0.32 (3.9) | 0.66 (3.4) | 1.27 (3.4) | 0.25 (3.3) | 0.65 (3.6) | 1.40 (4.1) | -0.01 | -0.01 | 0.99 |
| 414 | b13N_own13f10_annAR_w126 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=126,k=10 | industry | 989 | 0.17 (1.7) | 0.21 (0.9) | -0.02 (-0.0) | 0.04 (0.4) | 0.05 (0.3) | -0.15 (-0.4) | -0.00 | -0.00 | 0.98 |
| 415 | b13N_own13f10_annAR_w189 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=189,k=10 | industry | 989 | 0.20 (2.0) | 0.29 (1.3) | 0.13 (0.3) | 0.04 (0.4) | 0.09 (0.5) | -0.08 (-0.2) | -0.00 | -0.01 | 0.99 |
| 416 | b13N_own13f10_annAR_w252 | own13f | propagate | peer mean of announcement-day AR summed over W (all names) | W=252,k=10 | industry | 989 | 0.35 (3.3) | 0.61 (2.6) | 0.64 (1.4) | 0.18 (2.0) | 0.40 (2.0) | 0.42 (1.0) | -0.00 | -0.01 | 0.99 |
| 417 | b13N_tnic310_annAR_w126 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=126,k=10 | industry | 989 | 0.11 (1.3) | 0.20 (1.0) | 0.42 (1.0) | 0.10 (1.1) | 0.17 (0.9) | 0.33 (0.8) | -0.00 | -0.01 | 0.99 |
| 418 | b13N_tnic310_annAR_w189 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=189,k=10 | industry | 989 | 0.08 (0.8) | 0.11 (0.5) | 0.08 (0.2) | 0.07 (0.8) | 0.09 (0.5) | -0.00 (-0.0) | -0.00 | -0.01 | 0.99 |
| 419 | b13N_tnic310_annAR_w252 | tnic3 | propagate | peer mean of announcement-day AR summed over W (all names) | W=252,k=10 | industry | 989 | 0.13 (1.4) | 0.22 (1.1) | 0.33 (0.9) | 0.11 (1.3) | 0.19 (1.0) | 0.21 (0.6) | -0.00 | -0.01 | 0.99 |
| 420 | b13N_news_massive10_annAR_w63 | news_massive | propagate | peer mean of announcement-day AR summed over W (all names) | W=63,k=10 | industry | 989 | 0.17 (0.5) | 0.63 (0.9) | 1.13 (0.8) | 0.29 (1.0) | 0.68 (1.1) | 0.93 (0.8) | 0.00 | -0.00 | 0.97 |
| 421 | b13N_news_massive10_annAR_w126 | news_massive | propagate | peer mean of announcement-day AR summed over W (all names) | W=126,k=10 | industry | 989 | -0.04 (-0.1) | 0.17 (0.3) | -0.26 (-0.2) | -0.15 (-0.6) | -0.51 (-0.9) | -1.19 (-1.0) | -0.00 | -0.00 | 0.97 |
| 422 | b13N_news_massive10_annAR_w189 | news_massive | propagate | peer mean of announcement-day AR summed over W (all names) | W=189,k=10 | industry | 989 | 0.31 (1.0) | 0.64 (0.9) | 0.75 (0.5) | -0.15 (-0.5) | -0.18 (-0.3) | -0.32 (-0.2) | -0.00 | -0.00 | 0.98 |
| 423 | b13N_news_massive10_annAR_w252 | news_massive | propagate | peer mean of announcement-day AR summed over W (all names) | W=252,k=10 | industry | 989 | 0.13 (0.4) | 0.07 (0.1) | -0.54 (-0.4) | -0.40 (-1.4) | -0.73 (-1.0) | -2.07 (-1.5) | -0.00 | -0.00 | 0.98 |
| 424 | b13C_comp4_news_eps | news_bz+tnic3+own13f+sic | propagate | rank mean: newsbz annAR126, tnic3 eps63, own13f annAR126, sic eps63 |  | industry | 989 | 0.37 (4.0) | 0.63 (3.1) | 1.04 (2.8) | 0.26 (3.0) | 0.52 (2.7) | 0.92 (2.5) | -0.01 | -0.01 | 0.98 |
| 425 | b13G_combo3_guide_w63 | tnic3+news_bz+own13f | propagate | mean over 3 graphs of peer net guidance raises 63 | W=63 | industry | 989 | 0.31 (3.3) | 0.61 (2.9) | 0.95 (2.3) | 0.21 (2.3) | 0.47 (2.4) | 0.75 (1.9) | -0.00 | -0.01 | 0.98 |
| 426 | b13C_comp5_news_eps_guide | news_bz+tnic3+own13f+sic | propagate | comp4 + 3-graph guidance (rank mean) |  | industry | 989 | 0.42 (4.4) | 0.73 (3.5) | 1.20 (3.0) | 0.29 (3.3) | 0.58 (3.1) | 1.01 (2.7) | -0.01 | -0.01 | 0.98 |
