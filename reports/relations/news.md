# News co-mention relationships (B8, B7 proxy)

Area: **news**. Module `src/veyra/research/alphas/rx/news.py` (builders in `rx/_news_build.py`).
In-sample only (2012-01-03 .. 2019-12-31). Alphas ranked on **gross** Sharpe (owner's update).

## Relationships built

**Source.** Benzinga article-ticker table (`data/clean/benzinga/news_tickers.parquet`), with
articles counted from their `known` session (the first session a 15:30 decision can use them,
so anything after 15:30 belongs to the next session). **Massive news is unusable in-sample**:
its archive holds 22, 5, 14 and 45 articles in 2016-2019 (dense only from 2021-04), so the
stored `news_massive` graph is empty before 2020 and was not screened.

**Graphs** (all monthly, used from the first session after the month end, `max_age_days`=45):

- `news_bz` (stored, `veyra.links.news`): articles with 2-5 mapped tickers, pair weight
  sum of 1/(n-1), trailing 12 months, top 100 kept; used at top k = 3..10.
- Own co-mention graphs (`_news_build.edges`): windows 3/6/12/24 months; weights `w`
  (1/(n-1)-weighted count), `n` (raw count), `pmi` (log observed/expected, pairs with >= 2
  articles), `jacc` (co-articles / articles naming either firm), recency-weighted (24 m,
  half-life 3 months); ticker caps <= 2, 3, 5, 10.
- Filters: drop same-SIC2 pairs (`xsic`), same-SIC2 only (`isic`), intersection with TNIC-3,
  transpose (followers: names that list i as a peer), symmetric, equal weights, top k 3/5/10/20.
- **Default graph** of the alphas: 24-month window, articles with <= 3 tickers, weight `w`,
  top 10 (k = 3 or 5 for the slow peer-return variants).

**Coverage** (sessions at June 30 of each year, 2012 .. 2019; names = universe names with >= 1 peer):

| graph | edges per session | names with peers | screen coverage |
|---|---|---|---|
| news_bz k10 (stored, 12 m, <=5 tk) | 8035 7429 8781 8711 7087 6826 6655 5023 | 975 960 988 991 944 920 919 798 | 922 |
| own 12 m <=5 tk, k10 | same as stored | same | 922 |
| own 12 m PMI (>=2 art), k10 | 3792 2814 4849 4042 3033 2827 2677 1810 | 760 695 851 822 662 609 603 453 | 661 |
| own 3 m <=5 tk | 3698 3874 7301 4174 3651 3328 2967 2442 | 752 753 943 776 705 626 611 534 | 693 |
| own 6 m <=5 tk | 5614 5566 7983 6420 5333 4813 4557 3393 | 886 892 971 919 846 775 781 648 | 828 |
| own 24 m <=5 tk | 9498 9136 9418 9696 9324 8395 8165 7597 | 998 997 997 998 995 977 966 945 | 972 |
| own 12 m <=2 tk | 1980 1589 1614 1916 2099 2068 1843 1582 | 684 566 583 630 677 655 636 580 | 617 |
| own 12 m <=3 tk | 3585 2634 3235 3734 3608 3471 3249 2672 | 819 691 750 793 787 778 781 670 | 743 |
| own 12 m <=10 tk | 9233 8648 9330 9502 9368 9443 8869 8413 | 985 979 994 997 991 985 969 941 | 967 |
| **own 24 m <=3 tk, k10 (default)** | 6409 4657 4420 4988 5144 4903 4729 4261 | 957 895 858 886 900 889 878 838 | 874 |
| default, k3 / k5 / k20 | 2672.. / 4077.. / 8533.. (2012) | same as default | 874 |
| default minus same-SIC2 | 5099 3545 3233 3616 3679 3549 3518 3146 | 910 811 771 787 795 789 779 742 | 786 |
| default, same-SIC2 only | 2555 1699 1737 2139 2294 2167 2024 1790 | 748 633 606 659 690 673 642 604 | 645 |
| default intersect TNIC-3 | 1909 1339 1295 1592 1738 1740 1496 1215 | 616 524 477 542 586 591 536 465 | 536 |
| sic k10 (baseline) | ~8200 .. 8700 | 924 .. 951 | 931 |

Density thins after 2015 (fewer multi-ticker articles per name, and 12-month graphs lose 20%
of names by 2019); the 24-month window keeps coverage near 900 names. About 6% of
name-sessions have an article with <= 3 tickers. Most links cross industries: dropping
same-SIC2 pairs still leaves 740-910 names with a peer, against 600-750 for same-SIC2-only.

## Fully evaluated alphas (sorted by gross Sharpe)

`veyra alpha eval`, 5 bps a side + borrow; `hl` = the smoothing half-life the evaluator picked
(by net); **turnover is at that half-life**: at h0 (unsmoothed) the 1-day signals turn over
almost the whole book daily (rank autocorrelation ~0), so treat their `gross h0` as a
high-turnover (> 0.6) number. Correlations are of daily net P&L, 2012-2019.

| alpha | gross | gross h0 | net | turnover | hl | style R² | IC t (NW) | max \|corr\| library | max \|corr\| mine | net by year 2012..2019 |
|---|---|---|---|---|---|---|---|---|---|---|
| rx_news_rev1 | 1.16 | 1.82 | -0.49 | 0.273 | 20 | 0.51 | 6.4 | 0.89 rev_1d | 0.92 rx_news_rev1_xsic | +1.0 -0.1 -1.5 -1.8 +1.4 -1.2 -1.3 -0.3 |
| rx_news_rev1_nonews | 1.06 | 1.92 | -0.43 | 0.225 | 20 | 0.40 | 6.2 | 0.80 rev_1d | 0.91 rx_news_rev1 | +0.6 +0.9 -2.1 -1.5 +0.9 -1.0 -0.8 +0.0 |
| rx_news_rev1_peerrev | 1.00 | 1.60 | -0.12 | 0.124 | 10 | 0.23 | 6.4 | 0.66 rev_21d | 0.89 rx_news_peerrev21 | +0.8 -0.8 -0.2 -1.0 -0.0 +0.9 -0.1 -0.4 |
| rx_news_rev1_xsic | 0.96 | 1.67 | -0.60 | 0.247 | 20 | 0.49 | 6.5 | 0.87 rev_1d | 0.92 rx_news_rev1 | +0.7 -0.2 -1.9 -1.6 +1.0 -1.8 -1.2 -0.0 |
| rx_news_rev1_tnic | 0.90 | 1.63 | -0.65 | 0.232 | 20 | 0.34 | 6.2 | 0.71 rev_1d | 0.79 rx_news_rev1 | +1.1 +0.8 -1.9 -2.6 +1.1 -1.4 -1.0 -1.3 |
| rx_news_rev2 (removed) | 0.90 | 1.49 | -0.31 | 0.197 | 20 | 0.52 | 5.0 | 0.88 rev_vwap_5d | 0.96 rx_news_rev1 | +1.3 +0.5 -1.7 -1.6 +1.7 -1.2 -1.0 -0.1 |
| rx_news_rev1_pmi | 0.83 | 1.82 | -0.67 | 0.218 | 20 | 0.42 | 7.3 | 0.80 rev_1d | 0.81 rx_news_rev1 | +0.5 +0.1 -2.0 -2.0 +0.7 -0.9 -1.0 -0.3 |
| rx_news_peerrev21 | 0.77 | 0.50 | -0.23 | 0.092 | 5 | 0.06 | 2.1 | 0.46 rev_21d | 0.89 rx_news_rev1_peerrev | +0.1 -1.7 +0.3 -0.8 -0.5 +0.9 -0.2 +0.2 |
| rx_news_rev1_attn | 0.75 | 1.90 | -0.09 | 0.063 | 20 | 0.16 | 7.7 | 0.25 asset_growth | 0.14 rx_news_rev1 | +0.8 -1.3 -0.4 +0.8 -1.2 +0.4 -1.0 +1.0 |
| rx_news_peerrev21_skip1 | 0.74 | 0.71 | -0.18 | 0.096 | 5 | 0.10 | 1.8 | 0.58 rev_21d | 0.85 rx_news_peerrev21 | +0.4 -1.9 -0.9 -0.8 +0.5 +0.6 +0.1 +0.7 |
| rx_news_rev1_ewm2 | 0.68 | 1.55 | -0.07 | 0.097 | 20 | 0.41 | 4.6 | 0.81 rev_vwap_5d | 0.86 rx_news_rev1 | +2.0 +1.0 -2.1 -1.5 +1.6 -1.8 -0.1 +0.1 |
| rx_news_peer1_big | 0.48 | 1.08 | -1.52 | 0.206 | 20 | 0.12 | 2.2 | 0.39 rev_5d | 0.54 rx_news_peer1 | -1.9 -0.9 -1.0 -0.9 -1.9 -2.1 -0.5 -3.2 |
| rx_news_attn_gap21 (removed) | 0.39 | 0.49 | -0.15 | 0.038 | 20 | 0.23 | 4.8 | 0.36 gross_prof | 0.94 rx_news_rev1_attn | +0.2 -1.4 -0.2 +1.1 -1.7 +0.5 -0.7 +0.9 |
| rx_news_peer1_id (removed) | 0.26 | 1.09 | -1.70 | 0.250 | 20 | 0.16 | 1.6 | 0.52 rev_id_5d | 0.89 rx_news_peer1 | -0.9 -1.2 -1.0 -2.3 -0.9 -2.5 -1.4 -3.9 |
| rx_news_peer1 | 0.22 | 1.01 | -1.75 | 0.260 | 20 | 0.22 | 1.6 | 0.59 rev_1d | 0.69 rx_news_peerrev21_skip1 | -1.9 -0.4 -1.6 -1.1 -1.7 -2.4 -1.5 -3.6 |
| rx_news_rev1_tail (removed) | 0.08 | 0.70 | -1.24 | 0.161 | 20 | 0.33 | 0.8 | 0.66 rev_5d | 0.67 rx_news_rev1_ewm2 | -0.5 -1.0 -1.0 -2.9 +0.7 -1.6 -2.2 -1.2 |

**Incremental to the library** (OLS of daily gross P&L on rev_1d alone, and on every base
library alpha; annualised Sharpe of the residual):

| alpha | gross h0 | resid vs rev_1d | resid vs all library | gross (best hl) | resid vs rev_1d | resid vs all library |
|---|---|---|---|---|---|---|
| rx_news_rev1 | 1.82 | 1.76 | 1.57 | 1.16 | 1.32 | 1.31 |
| rx_news_rev1_nonews | 1.92 | 1.72 | 1.25 | 1.06 | 0.93 | 1.30 |
| rx_news_rev1_pmi | 1.82 | 1.56 | 1.57 | 0.83 | 0.55 | 0.56 |
| rx_news_rev1_xsic | 1.67 | 1.46 | 1.11 | 0.96 | 0.83 | 0.81 |
| rx_news_rev1_tnic | 1.63 | 1.25 | 1.37 | 0.90 | 0.65 | 0.55 |
| rx_news_rev1_ewm2 | 1.55 | 1.16 | 1.47 | 0.68 | 0.30 | 0.64 |
| rx_news_rev1_attn | 1.90 | 1.64 | 1.01 | 0.75 | 0.69 | 0.23 |
| rx_news_rev1_peerrev | 1.60 | 1.22 | 0.51 | 1.00 | 0.78 | 0.37 |
| rx_news_peer1 | 1.01 | 2.01 | 1.69 | 0.22 | 0.74 | 0.73 |
| rx_news_peer1_big | 1.08 | 1.58 | 1.50 | 0.48 | 0.77 | 0.91 |
| rx_news_peerrev21_skip1 | 0.71 | 0.64 | -0.07 | 0.74 | 0.51 | 0.42 |
| rx_news_peerrev21 | 0.50 | 0.37 | -0.37 | 0.77 | 0.58 | 0.22 |

(The all-library regression has ~40 in-sample regressors, so it flatters slightly.)

Removed as duplicates or failures (registry rows stay): `rx_news_rev2` (0.96 with rev1, lower
gross), `rx_news_peer1_id` (0.89 with peer1, no better), `rx_news_rev1_tail` (sparse tails
only: gross 0.08, failed), `rx_news_attn_gap21` (0.94 with rx_news_rev1_attn; its signal is
the name's own news count, see below).

## What worked, what did not, and why

1. **The 1-day news-peer spread reverts beyond own reversal.** `-peer_spread(lr, G, 1)` has
   residual IC t of 4.3 on the stored graph, and 5.5-5.8 on graphs of articles with <= 3
   tickers (specific links). The graph's measure barely matters (w, n, Jaccard, PMI all give
   rt1 4.0-4.9), longer windows help through coverage (24 m: 4.9), and short ticker lists help
   most (<= 2: 5.3, <= 3: 5.8, <= 10: 4.7). Industry + style neutralisation raises the raw t
   from 6.5 to 8.4 (rt1 5.5). Cross-industry links carry it too (xsic rt1 4.6; same-SIC2 only
   3.8; TNIC overlap 3.1), so this is not industry reversal in disguise.
2. **It is a one-day lead-lag.** The incremental part is the peer leg: peers' last-day
   return predicts the name's next day (`peer_mean(lr)` rt1 2.8-3.4), mostly from peers'
   open-to-close move (2.8; overnight 1.2) and from big peer moves (3.5). Peers' return lagged
   one more day has zero IC (rt1 0.8), the 2-day spread is weaker (rt1 3.0), and every
   smoothing gives it up (EWM hl 2: rt1 3.8 but rt5 1.0; hl 5: rt1 1.6). Hedged residuals
   (rolling beta to the peer basket) and OU s-scores on them are worse (rt1 3.6, s-score
   negative). Whether the name had its own news that day matters little: no-news days give
   rt1 5.4 and most of the coverage; own-news days (about 116 names a session) carry none.
3. **Gross is good, net is not.** `rx_news_rev1` has gross 1.82 unsmoothed and 1.16 at the
   evaluator's half-life 20, against rev_1d's 1.04 / 0.63, and keeps 1.3-1.6 Sharpe after
   regressing on the whole library. But 5 bps a side on an almost fully rotating book costs
   more than that: every variant is net negative (-0.07 .. -0.67). **Answer to the
   coordinator's question: no slower or smoothed version survives costs on its own.** EWM
   (hl 2) and the 2-day spread lower turnover but lose the gross with it; combining with a
   slow leg (peer 21-day reversal or attention) gets net to -0.1 because the slow leg
   carries the book. Its value is as a fast input to a cost-aware combiner, next to rev_1d.
4. **No linked-firm momentum (B8's main claim) at 1-4 weeks.** Peers' 5/21-day returns
   (raw, industry-relative, news-day-only "event" returns, no-news returns, EWM) have IC t
   between -2 and +1 on every graph; the stored graph's peer 21-day momentum is -0.4. If
   anything it reverts: minus the peers' 21-day industry-relative return on the top 3-5
   peers has rt5 3.1, rt21 2.0 (ac 0.94), but it is fragile (the stored 12-month graph gives
   rt5 0.8) and its full evaluation is gross 0.77, net -0.23, partly rev_21d (0.46-0.58).
   The event variant (propagate only peers' news-day abnormal returns, <= 3 tickers) has
   rt1 1.8 and nothing at 5/21 days.
5. **Attention spillover is not relational.** "Peers in the news, the name not" (peer minus
   own log article count) has rt1 3.7-4.8, but all of it is the name's *own* news count
   (`-log1p(own count, 21d)` alone: rt1 5.6 with style neutralisation); peer attention
   orthogonalised to own attention has rt1 0.1-1.2. Low own news coverage predicting higher
   next-day returns is an own-attention (family F) effect worth a separate look; it is not
   a relationship alpha.

## Suspected pitfalls

- `known` is the 15:30 cutoff session, so the news-count panel and graph are point in time;
  graphs are lagged to the first session after the month end. No look-ahead found.
- `ops.ewm` carries values through NaN rows, so EWM signals have slightly larger coverage than
  the raw spread (names that lost their peers keep a stale value for a few days).
- Ticker mapping: Benzinga tickers map to security_ids through ticker history; ~5% of rows
  unmapped. Large-ticker-list articles (ETF/market wraps) are excluded by the ticker cap.
- Graph density falls after 2015 (fewer co-mentions); in-sample net Sharpe by year is driven
  by the 2014-2015 and 2017-2018 reversal drawdowns common to all 1-day reversal signals.
- Several other agents' 1-day peer-spread alphas (`rx_own_press_spread1`,
  `rx_fund_rev1_sic_k10`, `rx_sim_txt_rev1_vs`) correlate 0.75-0.89 with `rx_news_rev1`: the
  family of 1-day peer spreads is largely one factor; pick one or combine.

## Ideas not done

- Massive news from 2021 (sentiment from 2024-07) can only be used out of sample.
- Directed links by *who is the subject* (headline ticker vs body ticker) need the article
  bodies; the ticker list has no ordering.
- Intraday propagation: the lead-lag is in peers' open-to-close move; a 15:30 decision using
  peers' move up to 15:30 might capture more of it.
- Search-based peers (EDGAR co-search logs, B7) would be a better co-coverage proxy than news.

## Top 3

1. **rx_news_rev1** - gross 1.16 (h0 1.82), net -0.49, turnover 0.27 at hl 20; 0.89 with rev_1d
   but 1.3-1.6 residual Sharpe on the whole library. The cleanest form of the effect.
2. **rx_news_peer1_big** - gross 0.48 (h0 1.08), net -1.52, turnover 0.21; only 0.39 with any
   library alpha, residual Sharpe 0.9-1.5. The propagation leg alone: the most orthogonal.
3. **rx_news_rev1_peerrev** - gross 1.00 (h0 1.60), net -0.12, turnover 0.12 at hl 10; 0.66 with
   rev_21d. The fast spread plus the slow linked-firm reversal: the closest to net-neutral.

## Everything screened

`ric`/`rt`: IC and t of the part not explained by own 1/5/21-day reversal, 12-1 momentum and
industry 1/12-month momentum. IC in %. t-stats overlap-corrected. Screens use industry
neutralisation unless params say `neutral=industry+style`. Graph names: `own_m{months}_{measure}_t{max tickers}`,
`m24t3` = the default graph; `_xsic` without same-SIC2 pairs, `_isic` same-SIC2 only,
`&tnic3` intersected with TNIC-3, `_T` transposed, `_eq` equal weights, `_k{k}` top k.

| # | graph | bet | expression | params | cov | corr rev1 | ic1 (t) | ric1 (rt) | ic5 (t) | ric5 (rt) | ic21 (t) | ric21 (rt) | autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | news_bz_k10 | revert | `-peer_spread(lr)` | w=1 | 922 | +0.77 | +0.92 (+6.3) | +0.36 (+4.3) | +0.76 (+2.6) | +0.30 (+1.6) | +0.52 (+0.9) | +0.14 (+0.4) | -0.01 |
| 2 | news_bz_k10 | revert | `-peer_spread(lr)` | w=2 | 922 | +0.51 | +0.73 (+5.0) | +0.30 (+3.0) | +0.68 (+2.2) | +0.17 (+0.8) | +0.55 (+0.9) | +0.14 (+0.3) | 0.45 |
| 3 | news_bz_k10 | revert | `-peer_spread(lr)` | w=5 | 923 | +0.31 | +0.54 (+3.6) | +0.10 (+1.2) | +0.61 (+1.9) | -0.06 (-0.4) | +0.59 (+0.9) | +0.01 (+0.0) | 0.76 |
| 4 | news_bz_k10 | revert | `-peer_spread(lr)` | w=10 | 923 | +0.21 | +0.42 (+2.7) | +0.13 (+1.4) | +0.61 (+1.9) | +0.08 (+0.4) | +0.54 (+0.8) | +0.13 (+0.3) | 0.87 |
| 5 | news_bz_k10 | revert | `-peer_spread(lr)` | w=21 | 924 | +0.14 | +0.37 (+2.3) | +0.10 (+1.2) | +0.58 (+1.6) | -0.03 (-0.2) | +0.30 (+0.4) | +0.05 (+0.1) | 0.94 |
| 6 | news_bz_k10 | propagate | `peer_mean(ts_sum(lr))` | w=1 | 924 | -0.18 | +0.13 (+1.0) | +0.30 (+2.8) | +0.13 (+0.5) | +0.26 (+1.2) | +0.02 (+0.0) | +0.09 (+0.2) | -0.00 |
| 7 | news_bz_k10 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 924 | -0.08 | +0.03 (+0.2) | +0.12 (+1.2) | -0.13 (-0.5) | +0.04 (+0.2) | -0.24 (-0.5) | -0.08 (-0.2) | 0.76 |
| 8 | news_bz_k10 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 924 | -0.04 | -0.10 (-0.7) | -0.03 (-0.3) | -0.35 (-1.2) | -0.22 (-1.0) | -0.20 (-0.4) | -0.24 (-0.6) | 0.94 |
| 9 | news_bz_k10 | propagate | `peer_mean(ts_sum(rel_lr))` | w=5 | 921 | -0.06 | +0.02 (+0.2) | +0.08 (+0.9) | -0.28 (-1.3) | -0.10 (-0.5) | -0.48 (-1.1) | -0.23 (-0.6) | 0.76 |
| 10 | news_bz_k10 | propagate | `peer_mean(ts_sum(rel_lr))` | w=21 | 921 | -0.03 | -0.15 (-1.5) | -0.06 (-0.6) | -0.49 (-2.2) | -0.28 (-1.5) | -0.59 (-1.5) | -0.32 (-0.9) | 0.94 |
| 11 | sic_k10 | revert | `-peer_spread(lr)` | w=1 baseline | 931 | +0.88 | +0.82 (+4.9) | +0.05 (+0.6) | +0.71 (+2.1) | +0.04 (+0.2) | +0.52 (+0.8) | +0.03 (+0.1) | -0.01 |
| 12 | sic_k10 | propagate | `peer_mean(ts_sum(lr))` | w=21 baseline | 933 | +0.01 | -0.21 (-1.7) | -0.24 (-2.0) | -0.49 (-1.8) | -0.46 (-1.7) | -0.71 (-1.4) | -0.72 (-1.4) | 0.93 |
| 13 | own_m12_w_t5 | revert | `-peer_spread(lr)` | w=1 | 922 | +0.77 | +0.92 (+6.4) | +0.38 (+4.6) | +0.77 (+2.6) | +0.31 (+1.7) | +0.53 (+0.9) | +0.15 (+0.4) | -0.01 |
| 14 | own_m12_w_t5 | revert | `-peer_spread(lr)` | w=5 | 923 | +0.31 | +0.54 (+3.6) | +0.11 (+1.4) | +0.62 (+1.9) | -0.07 (-0.4) | +0.58 (+0.9) | -0.00 (-0.0) | 0.76 |
| 15 | own_m12_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 924 | -0.08 | +0.03 (+0.2) | +0.13 (+1.2) | -0.14 (-0.5) | +0.04 (+0.2) | -0.25 (-0.5) | -0.09 (-0.2) | 0.76 |
| 16 | own_m12_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 924 | -0.04 | -0.09 (-0.7) | -0.03 (-0.3) | -0.35 (-1.2) | -0.22 (-1.0) | -0.21 (-0.4) | -0.25 (-0.6) | 0.94 |
| 17 | own_m12_pmi_t5 | revert | `-peer_spread(lr)` | w=1 | 661 | +0.71 | +1.03 (+7.5) | +0.41 (+4.2) | +0.79 (+2.8) | +0.29 (+1.3) | +0.45 (+0.8) | +0.14 (+0.3) | -0.01 |
| 18 | own_m12_pmi_t5 | revert | `-peer_spread(lr)` | w=5 | 662 | +0.29 | +0.54 (+3.8) | +0.09 (+0.9) | +0.57 (+1.8) | +0.06 (+0.3) | +0.53 (+0.9) | +0.08 (+0.2) | 0.76 |
| 19 | own_m12_pmi_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 663 | -0.08 | +0.00 (+0.0) | +0.09 (+0.7) | -0.09 (-0.3) | +0.08 (+0.3) | -0.02 (-0.0) | +0.11 (+0.2) | 0.75 |
| 20 | own_m12_pmi_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 663 | -0.04 | -0.04 (-0.2) | -0.02 (-0.1) | -0.19 (-0.6) | -0.10 (-0.4) | +0.28 (+0.5) | +0.30 (+0.6) | 0.93 |
| 21 | own_m12_jacc_t5 | revert | `-peer_spread(lr)` | w=1 | 922 | +0.77 | +0.89 (+6.2) | +0.32 (+4.0) | +0.77 (+2.6) | +0.29 (+1.6) | +0.48 (+0.9) | +0.10 (+0.3) | -0.01 |
| 22 | own_m12_jacc_t5 | revert | `-peer_spread(lr)` | w=5 | 923 | +0.31 | +0.53 (+3.6) | +0.07 (+0.9) | +0.64 (+2.0) | -0.04 (-0.2) | +0.48 (+0.8) | -0.10 (-0.3) | 0.76 |
| 23 | own_m12_jacc_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 924 | -0.08 | -0.00 (-0.0) | +0.10 (+1.0) | -0.16 (-0.5) | +0.02 (+0.1) | -0.35 (-0.6) | -0.19 (-0.4) | 0.76 |
| 24 | own_m12_jacc_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 924 | -0.04 | -0.13 (-0.9) | -0.06 (-0.5) | -0.48 (-1.6) | -0.33 (-1.6) | -0.26 (-0.5) | -0.32 (-0.8) | 0.94 |
| 25 | own_m12_n_t5 | revert | `-peer_spread(lr)` | w=1 | 922 | +0.78 | +0.93 (+6.3) | +0.35 (+4.3) | +0.78 (+2.6) | +0.30 (+1.7) | +0.53 (+0.9) | +0.15 (+0.4) | -0.01 |
| 26 | own_m12_n_t5 | revert | `-peer_spread(lr)` | w=5 | 923 | +0.31 | +0.55 (+3.6) | +0.10 (+1.2) | +0.64 (+1.9) | -0.01 (-0.1) | +0.58 (+0.9) | -0.00 (-0.0) | 0.76 |
| 27 | own_m12_n_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 924 | -0.08 | +0.02 (+0.2) | +0.12 (+1.1) | -0.14 (-0.5) | +0.04 (+0.2) | -0.28 (-0.5) | -0.12 (-0.3) | 0.76 |
| 28 | own_m12_n_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 924 | -0.04 | -0.09 (-0.7) | -0.03 (-0.3) | -0.37 (-1.3) | -0.23 (-1.1) | -0.31 (-0.6) | -0.37 (-0.9) | 0.94 |
| 29 | own_m3_w_t5 | revert | `-peer_spread(lr)` | w=1 | 693 | +0.72 | +0.93 (+6.4) | +0.28 (+3.1) | +0.70 (+2.3) | +0.22 (+1.1) | +0.43 (+0.7) | +0.12 (+0.3) | -0.01 |
| 30 | own_m3_w_t5 | revert | `-peer_spread(lr)` | w=5 | 693 | +0.29 | +0.59 (+4.0) | +0.17 (+1.9) | +0.73 (+2.3) | +0.33 (+1.7) | +0.53 (+0.9) | +0.11 (+0.3) | 0.75 |
| 31 | own_m3_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 694 | -0.06 | +0.05 (+0.4) | +0.14 (+1.3) | +0.16 (+0.6) | +0.30 (+1.3) | -0.18 (-0.4) | -0.06 (-0.1) | 0.75 |
| 32 | own_m3_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 695 | -0.03 | +0.02 (+0.2) | +0.08 (+0.7) | -0.24 (-0.9) | -0.13 (-0.6) | -0.13 (-0.3) | -0.29 (-0.7) | 0.93 |
| 33 | own_m6_w_t5 | revert | `-peer_spread(lr)` | w=1 | 828 | +0.74 | +0.92 (+6.4) | +0.31 (+3.7) | +0.70 (+2.3) | +0.23 (+1.3) | +0.48 (+0.9) | +0.18 (+0.5) | -0.01 |
| 34 | own_m6_w_t5 | revert | `-peer_spread(lr)` | w=5 | 829 | +0.30 | +0.55 (+3.7) | +0.15 (+1.8) | +0.63 (+2.0) | +0.13 (+0.7) | +0.57 (+0.9) | +0.10 (+0.3) | 0.76 |
| 35 | own_m6_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 830 | -0.07 | +0.02 (+0.2) | +0.10 (+1.0) | -0.00 (-0.0) | +0.11 (+0.5) | -0.14 (-0.3) | -0.07 (-0.2) | 0.76 |
| 36 | own_m6_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 830 | -0.03 | -0.03 (-0.2) | +0.01 (+0.1) | -0.30 (-1.1) | -0.22 (-1.0) | -0.03 (-0.1) | -0.24 (-0.6) | 0.93 |
| 37 | own_m24_w_t5 | revert | `-peer_spread(lr)` | w=1 | 972 | +0.79 | +0.92 (+6.3) | +0.40 (+4.9) | +0.80 (+2.7) | +0.36 (+2.0) | +0.53 (+0.9) | +0.15 (+0.4) | -0.01 |
| 38 | own_m24_w_t5 | revert | `-peer_spread(lr)` | w=5 | 972 | +0.32 | +0.58 (+3.8) | +0.11 (+1.4) | +0.67 (+2.1) | -0.08 (-0.5) | +0.60 (+1.0) | -0.10 (-0.3) | 0.76 |
| 39 | own_m24_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 974 | -0.09 | +0.03 (+0.2) | +0.14 (+1.3) | -0.18 (-0.6) | -0.03 (-0.1) | -0.30 (-0.5) | -0.23 (-0.5) | 0.76 |
| 40 | own_m24_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 974 | -0.04 | -0.12 (-0.8) | -0.11 (-1.0) | -0.47 (-1.5) | -0.43 (-1.9) | -0.37 (-0.6) | -0.50 (-1.1) | 0.94 |
| 41 | own_m24hl3_w_t5 | revert | `-peer_spread(lr)` | w=1 | 972 | +0.77 | +0.88 (+6.1) | +0.31 (+3.9) | +0.77 (+2.6) | +0.32 (+1.8) | +0.53 (+0.9) | +0.17 (+0.5) | -0.01 |
| 42 | own_m24hl3_w_t5 | revert | `-peer_spread(lr)` | w=5 | 972 | +0.31 | +0.58 (+3.9) | +0.16 (+2.0) | +0.68 (+2.1) | +0.09 (+0.5) | +0.58 (+0.9) | -0.00 (-0.0) | 0.76 |
| 43 | own_m24hl3_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 974 | -0.08 | +0.06 (+0.5) | +0.17 (+1.7) | -0.01 (-0.0) | +0.15 (+0.7) | -0.16 (-0.3) | -0.07 (-0.2) | 0.76 |
| 44 | own_m24hl3_w_t5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 974 | -0.04 | -0.05 (-0.4) | -0.00 (-0.0) | -0.31 (-1.1) | -0.22 (-1.0) | -0.12 (-0.2) | -0.23 (-0.6) | 0.93 |
| 45 | own_m12_w_t3 | revert | `-peer_spread(lr)` | w=1 | 743 | +0.70 | +0.95 (+6.9) | +0.50 (+5.8) | +0.75 (+2.6) | +0.32 (+1.6) | +0.48 (+0.9) | +0.16 (+0.4) | -0.01 |
| 46 | own_m12_w_t3 | revert | `-peer_spread(lr)` | w=5 | 744 | +0.28 | +0.51 (+3.5) | +0.17 (+1.9) | +0.57 (+1.9) | -0.04 (-0.2) | +0.49 (+0.8) | -0.04 (-0.1) | 0.76 |
| 47 | own_m12_w_t3 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 745 | -0.07 | +0.04 (+0.3) | +0.15 (+1.6) | -0.14 (-0.5) | +0.02 (+0.1) | -0.24 (-0.5) | -0.11 (-0.3) | 0.76 |
| 48 | own_m12_w_t3 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 746 | -0.03 | -0.10 (-0.8) | -0.04 (-0.4) | -0.40 (-1.5) | -0.29 (-1.3) | -0.26 (-0.5) | -0.26 (-0.6) | 0.94 |
| 49 | own_m12_w_t2 | revert | `-peer_spread(lr)` | w=1 | 617 | +0.67 | +0.92 (+6.6) | +0.49 (+5.3) | +0.72 (+2.5) | +0.34 (+1.7) | +0.38 (+0.7) | +0.08 (+0.2) | -0.01 |
| 50 | own_m12_w_t2 | revert | `-peer_spread(lr)` | w=5 | 618 | +0.27 | +0.52 (+3.6) | +0.24 (+2.6) | +0.54 (+1.8) | +0.01 (+0.1) | +0.33 (+0.6) | -0.14 (-0.3) | 0.76 |
| 51 | own_m12_w_t2 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 619 | -0.06 | +0.12 (+1.0) | +0.23 (+2.3) | -0.06 (-0.2) | +0.09 (+0.4) | -0.31 (-0.6) | -0.23 (-0.5) | 0.76 |
| 52 | own_m12_w_t2 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 619 | -0.03 | -0.05 (-0.4) | -0.01 (-0.1) | -0.35 (-1.3) | -0.26 (-1.2) | -0.29 (-0.6) | -0.31 (-0.7) | 0.93 |
| 53 | own_m12_w_t10 | revert | `-peer_spread(lr)` | w=1 | 967 | +0.80 | +0.90 (+6.1) | +0.37 (+4.7) | +0.79 (+2.6) | +0.28 (+1.6) | +0.53 (+0.9) | +0.12 (+0.3) | -0.01 |
| 54 | own_m12_w_t10 | revert | `-peer_spread(lr)` | w=5 | 967 | +0.32 | +0.55 (+3.6) | +0.09 (+1.2) | +0.65 (+1.9) | -0.07 (-0.4) | +0.58 (+0.9) | -0.07 (-0.2) | 0.76 |
| 55 | own_m12_w_t10 | propagate | `peer_mean(ts_sum(lr))` | w=5 | 969 | -0.08 | +0.01 (+0.1) | +0.10 (+0.9) | -0.15 (-0.5) | +0.01 (+0.1) | -0.34 (-0.6) | -0.15 (-0.3) | 0.76 |
| 56 | own_m12_w_t10 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 969 | -0.04 | -0.15 (-1.1) | -0.07 (-0.6) | -0.49 (-1.6) | -0.34 (-1.5) | -0.45 (-0.8) | -0.45 (-1.1) | 0.94 |
| 57 | own_m24_w_t3_k10 | revert | `-peer_spread(lr)` | w=1 | 874 | +0.73 | +0.90 (+6.5) | +0.45 (+5.5) | +0.77 (+2.7) | +0.34 (+1.9) | +0.48 (+0.9) | +0.11 (+0.3) | -0.01 |
| 58 | own_m24_w_t3_k10 | revert | `-ewm(lr - peer_mean(lr))` | hl=2 | 960 | +0.43 | +0.70 (+5.2) | +0.31 (+3.8) | +0.72 (+2.5) | +0.17 (+1.0) | +0.52 (+0.9) | +0.07 (+0.2) | 0.72 |
| 59 | own_m24_w_t3_k10 | revert | `-ewm(lr - peer_mean(lr))` | hl=5 | 960 | +0.28 | +0.47 (+3.4) | +0.13 (+1.6) | +0.56 (+1.8) | -0.02 (-0.1) | +0.32 (+0.5) | -0.09 (-0.3) | 0.87 |
| 60 | own_m24_w_t3_k10 | revert | `-ewm(lr - peer_mean(lr))` | hl=10 | 960 | +0.20 | +0.27 (+1.9) | +0.02 (+0.3) | +0.37 (+1.1) | -0.11 (-0.7) | +0.08 (+0.1) | -0.22 (-0.6) | 0.93 |
| 61 | own_m24_w_t3_k10 | propagate | `ewm(peer_mean(lr))` | hl=2 | 960 | -0.11 | +0.03 (+0.3) | +0.17 (+1.8) | -0.10 (-0.4) | +0.06 (+0.3) | -0.39 (-0.8) | -0.27 (-0.7) | 0.72 |
| 62 | own_m24_w_t3_k10 | propagate | `ewm(peer_mean(lr))` | hl=5 | 960 | -0.07 | -0.06 (-0.5) | +0.01 (+0.1) | -0.32 (-1.2) | -0.23 (-1.1) | -0.55 (-1.1) | -0.50 (-1.2) | 0.87 |
| 63 | own_m24_w_t3_k10 | revert | `-ts_sum(hedged_residual)` | w=1,beta126 | 844 | +0.80 | +0.83 (+6.0) | +0.34 (+3.6) | +0.69 (+2.4) | +0.19 (+0.9) | +0.51 (+1.0) | +0.09 (+0.2) | -0.01 |
| 64 | own_m24_w_t3_k10 | revert | `-ts_sum(hedged_residual)` | w=5,beta126 | 844 | +0.33 | +0.43 (+2.9) | -0.05 (-0.5) | +0.65 (+2.0) | -0.15 (-0.8) | +0.60 (+1.0) | -0.27 (-0.6) | 0.76 |
| 65 | own_m24_w_t3_k10 | revert | `-ou_sscore(hedged_resid)` | window=60 | 778 | +0.13 | +0.17 (+1.7) | -0.12 (-1.5) | +0.23 (+1.1) | -0.13 (-0.7) | +0.20 (+0.5) | -0.09 (-0.2) | 0.90 |
| 66 | own_m24_w_t3_k10 | revert | `-ou_sscore(hedged_resid)` | window=60,maxhl=10 | 434 | +0.19 | +0.28 (+2.1) | +0.04 (+0.3) | +0.46 (+1.5) | +0.08 (+0.3) | +0.49 (+0.8) | +0.05 (+0.1) | 0.90 |
| 67 | own_m24_w_t3_k10 | revert | `-ts_zscore(spread5,63)` |  | 858 | +0.28 | +0.63 (+4.6) | +0.12 (+1.5) | +0.70 (+2.4) | +0.00 (+0.0) | +0.54 (+1.0) | -0.26 (-0.7) | 0.77 |
| 68 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(ar*newsday<=3tk))` | w=1 | 876 | -0.07 | +0.09 (+1.0) | +0.16 (+1.8) | +0.15 (+0.7) | +0.19 (+1.0) | +0.11 (+0.3) | +0.12 (+0.3) | 0.00 |
| 69 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(ar*newsday<=3tk))` | w=5 | 876 | -0.03 | +0.02 (+0.3) | +0.05 (+0.6) | +0.07 (+0.4) | +0.08 (+0.4) | -0.20 (-0.5) | -0.17 (-0.5) | 0.75 |
| 70 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(ar*newsday<=3tk))` | w=21 | 877 | -0.01 | -0.06 (-0.7) | -0.04 (-0.5) | -0.32 (-1.6) | -0.25 (-1.3) | -0.49 (-1.3) | -0.41 (-1.1) | 0.94 |
| 71 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(ar*~newsday))` | w=1 | 876 | -0.17 | +0.17 (+1.3) | +0.30 (+2.9) | +0.06 (+0.2) | +0.15 (+0.7) | -0.06 (-0.1) | -0.03 (-0.1) | -0.01 |
| 72 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(ar*~newsday))` | w=5 | 876 | -0.08 | -0.03 (-0.2) | +0.06 (+0.6) | -0.28 (-1.0) | -0.14 (-0.6) | -0.34 (-0.7) | -0.35 (-0.8) | 0.75 |
| 73 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(ar*~newsday))` | w=21 | 877 | -0.03 | -0.13 (-1.0) | -0.12 (-1.2) | -0.35 (-1.2) | -0.36 (-1.6) | -0.07 (-0.1) | -0.22 (-0.5) | 0.93 |
| 74 | own_m24_w_t3_k10 | revert | `-peer_spread(lr,1) own no-news` | w=1 | 758 | +0.70 | +0.92 (+6.5) | +0.47 (+5.4) | +0.87 (+2.9) | +0.33 (+1.7) | +0.57 (+1.0) | +0.13 (+0.3) | -0.01 |
| 75 | own_m24_w_t3_k10 | revert | `-peer_spread(lr,1) own news day` | w=1 | 116 | +0.72 | +0.53 (+2.3) | -0.09 (-0.4) | +0.06 (+0.1) | -0.09 (-0.2) | -0.08 (-0.1) | -0.12 (-0.1) | 0.01 |
| 76 | own_m24_w_t3_k10 | propagate | `peer_attn5 - own_attn5` | log1p counts | 877 | +0.00 | +0.29 (+3.4) | +0.26 (+3.1) | +0.29 (+1.6) | +0.21 (+1.2) | +0.29 (+0.8) | +0.08 (+0.2) | 0.86 |
| 77 | own_m24_w_t3_k10 | propagate | `peer_attn5` | log1p counts | 877 | +0.00 | -0.05 (-0.5) | -0.13 (-1.3) | +0.12 (+0.5) | -0.04 (-0.2) | +0.20 (+0.5) | -0.05 (-0.1) | 0.92 |
| 78 | own_m24_w_t3_k10 | propagate | `peer_attn21 - own_attn21` |  | 877 | -0.00 | +0.35 (+3.8) | +0.34 (+3.7) | +0.31 (+1.6) | +0.29 (+1.5) | +0.33 (+0.8) | +0.14 (+0.3) | 0.97 |
| 79 | own_m24_w_t3_k10 | propagate | `peer abn attn - own abn attn` | 5 vs 63 | 877 | +0.00 | +0.25 (+3.5) | +0.22 (+3.0) | +0.27 (+1.8) | +0.22 (+1.4) | +0.20 (+0.6) | +0.17 (+0.5) | 0.82 |
| 80 | none | attention | `-log1p(own news count)` | w=5,neutral=industry | 991 | +0.00 | +0.38 (+3.9) | +0.38 (+3.8) | +0.35 (+1.6) | +0.34 (+1.6) | +0.22 (+0.5) | +0.23 (+0.5) | 0.85 |
| 81 | own_m24_w_t3_k10 | attention | `peer_attn - own_attn` | w=5,neutral=industry | 877 | +0.00 | +0.29 (+3.4) | +0.26 (+3.1) | +0.29 (+1.6) | +0.21 (+1.2) | +0.29 (+0.8) | +0.08 (+0.2) | 0.86 |
| 82 | none | attention | `-log1p(own news count)` | w=5,neutral=industry+style | 991 | +0.00 | +0.38 (+4.4) | +0.40 (+4.7) | +0.40 (+2.1) | +0.43 (+2.3) | +0.35 (+1.0) | +0.43 (+1.1) | 0.83 |
| 83 | own_m24_w_t3_k10 | attention | `peer_attn - own_attn` | w=5,neutral=industry+style | 877 | +0.00 | +0.32 (+4.2) | +0.29 (+3.8) | +0.39 (+2.4) | +0.31 (+1.9) | +0.43 (+1.2) | +0.25 (+0.7) | 0.86 |
| 84 | own_m24_w_t3_k10 | attention | `resid(peer_attn|own_attn)` | w=5,neutral=industry+style | 877 | +0.00 | +0.08 (+1.0) | +0.01 (+0.1) | +0.19 (+1.0) | +0.04 (+0.2) | +0.30 (+0.8) | +0.04 (+0.1) | 0.90 |
| 85 | none | attention | `-log1p(own news count)` | w=21,neutral=industry | 991 | -0.00 | +0.44 (+3.8) | +0.51 (+4.3) | +0.31 (+1.3) | +0.45 (+1.8) | +0.24 (+0.5) | +0.38 (+0.7) | 0.97 |
| 86 | own_m24_w_t3_k10 | attention | `peer_attn - own_attn` | w=21,neutral=industry | 877 | -0.00 | +0.35 (+3.8) | +0.34 (+3.7) | +0.31 (+1.6) | +0.29 (+1.5) | +0.33 (+0.8) | +0.14 (+0.3) | 0.97 |
| 87 | none | attention | `-log1p(own news count)` | w=21,neutral=industry+style | 991 | -0.01 | +0.43 (+4.5) | +0.52 (+5.6) | +0.42 (+2.0) | +0.59 (+2.8) | +0.36 (+0.8) | +0.61 (+1.3) | 0.96 |
| 88 | own_m24_w_t3_k10 | attention | `peer_attn - own_attn` | w=21,neutral=industry+style | 877 | -0.00 | +0.38 (+4.8) | +0.36 (+4.7) | +0.42 (+2.4) | +0.39 (+2.3) | +0.51 (+1.4) | +0.36 (+1.0) | 0.97 |
| 89 | own_m24_w_t3_k10 | attention | `resid(peer_attn|own_attn)` | w=21,neutral=industry+style | 877 | +0.00 | +0.16 (+1.7) | +0.10 (+1.2) | +0.25 (+1.3) | +0.15 (+0.8) | +0.33 (+0.8) | +0.09 (+0.3) | 0.98 |
| 90 | none | attention | `-log1p(own news count)` | w=63,neutral=industry | 991 | -0.00 | +0.21 (+1.6) | +0.28 (+2.1) | -0.05 (-0.2) | +0.09 (+0.3) | -0.24 (-0.4) | -0.14 (-0.2) | 0.99 |
| 91 | own_m24_w_t3_k10 | attention | `peer_attn - own_attn` | w=63,neutral=industry | 877 | -0.00 | +0.15 (+1.6) | +0.14 (+1.5) | +0.06 (+0.3) | +0.04 (+0.2) | +0.03 (+0.1) | -0.16 (-0.4) | 0.99 |
| 92 | none | attention | `-log1p(own news count)` | w=63,neutral=industry+style | 991 | -0.01 | +0.16 (+1.5) | +0.28 (+2.7) | +0.07 (+0.3) | +0.25 (+1.1) | -0.11 (-0.2) | +0.11 (+0.2) | 0.99 |
| 93 | own_m24_w_t3_k10 | attention | `peer_attn - own_attn` | w=63,neutral=industry+style | 877 | -0.00 | +0.18 (+2.2) | +0.17 (+2.2) | +0.20 (+1.1) | +0.19 (+1.1) | +0.26 (+0.6) | +0.13 (+0.3) | 0.99 |
| 94 | own_m24_w_t3_k10 | attention | `resid(peer_attn|own_attn)` | w=63,neutral=industry+style | 877 | -0.00 | +0.10 (+1.1) | +0.04 (+0.5) | +0.23 (+1.1) | +0.13 (+0.7) | +0.40 (+1.0) | +0.14 (+0.4) | 0.99 |
| 95 | own_m24_w_t3_k10 | propagate | `peer_mean(lr) lagged 1d` | lag=1,neutral=industry | 876 | -0.00 | -0.01 (-0.1) | +0.08 (+0.8) | -0.06 (-0.2) | +0.03 (+0.1) | -0.17 (-0.3) | -0.16 (-0.4) | -0.00 |
| 96 | own_m24_w_t3_k10 | propagate | `peer_mean(ts_sum(lr,3))` | w=3,neutral=industry | 876 | -0.10 | +0.09 (+0.7) | +0.23 (+2.2) | -0.06 (-0.2) | +0.08 (+0.3) | -0.28 (-0.5) | -0.25 (-0.6) | 0.62 |
| 97 | own_m24_w_t3_k10 | propagate | `peer_mean(lr_id)` | w=1,neutral=industry | 876 | -0.16 | +0.18 (+1.4) | +0.28 (+2.8) | +0.17 (+0.6) | +0.25 (+1.1) | +0.06 (+0.1) | +0.05 (+0.1) | -0.00 |
| 98 | own_m24_w_t3_k10 | propagate | `peer_mean(lr_on)` | w=1,neutral=industry | 876 | -0.07 | -0.01 (-0.1) | +0.12 (+1.2) | +0.08 (+0.3) | +0.11 (+0.5) | -0.08 (-0.1) | +0.01 (+0.0) | 0.02 |
| 99 | own_m24_w_t3_k10 | revert | `-peer_spread(rel_lr,1)` | w=1,neutral=industry | 796 | +0.75 | +0.90 (+6.2) | +0.35 (+4.3) | +0.74 (+2.5) | +0.28 (+1.5) | +0.45 (+0.8) | +0.05 (+0.1) | -0.01 |
| 100 | own_m24_w_t3_k10 | propagate | `peer_mean(lr)` | w=1,neutral=industry+style | 876 | -0.16 | +0.19 (+1.6) | +0.32 (+3.3) | +0.22 (+0.9) | +0.29 (+1.4) | -0.04 (-0.1) | +0.01 (+0.0) | -0.00 |
| 101 | own_m24_w_t3_k10 | revert | `-peer_spread(lr,1)` | w=1,neutral=industry+style | 874 | +0.72 | +0.91 (+8.4) | +0.44 (+5.5) | +0.71 (+3.2) | +0.36 (+2.0) | +0.47 (+1.1) | +0.11 (+0.3) | -0.01 |
| 102 | own_m24_w_t3_k10 | propagate | `peer_mean(lr) where own dv < peer dv` | w=1,neutral=industry | 655 | -0.17 | +0.20 (+1.5) | +0.31 (+2.8) | +0.11 (+0.4) | +0.17 (+0.7) | -0.10 (-0.2) | -0.07 (-0.2) | -0.01 |
| 103 | own_m24_w_t3_k10 | propagate | `peer_mean(lr) where own dv >= peer dv` | w=1,neutral=industry | 220 | -0.22 | +0.08 (+0.4) | +0.46 (+2.8) | +0.29 (+0.7) | +0.48 (+1.3) | +0.09 (+0.1) | +0.22 (+0.3) | -0.00 |
| 104 | own_m24_w_t3_k10 | propagate | `peer_mean(lr) if |z|>1 else 0` | w=1,neutral=industry | 991 | -0.07 | +0.41 (+2.9) | +0.51 (+3.5) | +0.03 (+0.1) | +0.22 (+0.7) | -0.16 (-0.3) | -0.06 (-0.1) | 0.00 |
| 105 | own_m24_w_t3_k10 | combo | `rank(-spread1)+rank(attn_gap21)` | eq,neutral=industry | 874 | +0.51 | +0.88 (+7.5) | +0.50 (+5.7) | +0.74 (+3.0) | +0.39 (+2.0) | +0.53 (+1.1) | +0.13 (+0.3) | 0.47 |
| 106 | m24t3_xsic_k10 | revert | `-peer_spread(lr)` | w=1 | 786 | +0.72 | +0.94 (+6.3) | +0.40 (+4.6) | +0.71 (+2.3) | +0.19 (+1.0) | +0.47 (+0.8) | +0.04 (+0.1) | -0.01 |
| 107 | m24t3_xsic_k10 | propagate | `peer_mean(lr)` | w=1 | 788 | -0.11 | +0.20 (+1.9) | +0.25 (+2.7) | +0.11 (+0.5) | +0.11 (+0.6) | +0.04 (+0.1) | +0.02 (+0.1) | -0.00 |
| 108 | m24t3_xsic_k10 | revert | `-peer_spread(lr)` | w=5 | 786 | +0.29 | +0.60 (+3.9) | +0.12 (+1.4) | +0.64 (+1.9) | -0.01 (-0.0) | +0.58 (+0.9) | -0.05 (-0.1) | 0.76 |
| 109 | m24t3_xsic_k10 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 788 | -0.02 | -0.08 (-0.7) | -0.08 (-0.9) | -0.31 (-1.3) | -0.29 (-1.5) | -0.12 (-0.3) | -0.15 (-0.4) | 0.94 |
| 110 | m24t3_isic_k10 | revert | `-peer_spread(lr)` | w=1 | 645 | +0.69 | +0.85 (+6.5) | +0.37 (+3.8) | +0.65 (+2.4) | +0.27 (+1.3) | +0.42 (+0.8) | +0.17 (+0.4) | -0.01 |
| 111 | m24t3_isic_k10 | propagate | `peer_mean(lr)` | w=1 | 646 | -0.15 | +0.15 (+1.1) | +0.35 (+3.1) | +0.11 (+0.4) | +0.28 (+1.1) | -0.04 (-0.1) | +0.07 (+0.1) | -0.01 |
| 112 | m24t3_isic_k10 | revert | `-peer_spread(lr)` | w=5 | 645 | +0.28 | +0.38 (+2.8) | -0.02 (-0.2) | +0.39 (+1.4) | -0.15 (-0.8) | +0.42 (+0.7) | -0.10 (-0.2) | 0.76 |
| 113 | m24t3_isic_k10 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 646 | -0.03 | -0.17 (-1.3) | -0.10 (-0.9) | -0.50 (-1.7) | -0.34 (-1.4) | -0.58 (-1.1) | -0.51 (-1.1) | 0.93 |
| 114 | m24t3&tnic3_k10 | revert | `-peer_spread(lr)` | w=1 | 536 | +0.65 | +0.78 (+6.2) | +0.31 (+3.1) | +0.69 (+2.6) | +0.31 (+1.4) | +0.58 (+1.1) | +0.22 (+0.5) | -0.01 |
| 115 | m24t3&tnic3_k10 | propagate | `peer_mean(lr)` | w=1 | 537 | -0.17 | +0.13 (+0.9) | +0.24 (+2.0) | +0.16 (+0.5) | +0.27 (+1.0) | +0.09 (+0.2) | +0.20 (+0.4) | -0.01 |
| 116 | m24t3&tnic3_k10 | revert | `-peer_spread(lr)` | w=5 | 536 | +0.26 | +0.39 (+3.0) | -0.01 (-0.1) | +0.38 (+1.4) | -0.11 (-0.5) | +0.67 (+1.2) | +0.07 (+0.2) | 0.76 |
| 117 | m24t3&tnic3_k10 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 537 | -0.04 | -0.07 (-0.5) | +0.00 (+0.0) | -0.33 (-1.1) | -0.10 (-0.4) | -0.45 (-0.8) | -0.20 (-0.4) | 0.93 |
| 118 | m24t3_k10_T | revert | `-peer_spread(lr)` | w=1 | 833 | +0.69 | +0.86 (+6.5) | +0.41 (+5.0) | +0.71 (+2.6) | +0.30 (+1.6) | +0.43 (+0.8) | +0.09 (+0.2) | -0.01 |
| 119 | m24t3_k10_T | propagate | `peer_mean(lr)` | w=1 | 835 | -0.19 | +0.14 (+1.1) | +0.28 (+2.7) | +0.13 (+0.5) | +0.24 (+1.1) | -0.08 (-0.2) | -0.02 (-0.0) | -0.01 |
| 120 | m24t3_k10_T | revert | `-peer_spread(lr)` | w=5 | 834 | +0.28 | +0.49 (+3.6) | +0.06 (+0.8) | +0.46 (+1.6) | -0.14 (-0.8) | +0.45 (+0.8) | -0.21 (-0.6) | 0.76 |
| 121 | m24t3_k10_T | propagate | `peer_mean(ts_sum(lr))` | w=21 | 835 | -0.04 | -0.25 (-1.9) | -0.22 (-2.2) | -0.64 (-2.2) | -0.58 (-2.7) | -0.38 (-0.7) | -0.46 (-1.1) | 0.94 |
| 122 | m24t3_k10_eq | revert | `-peer_spread(lr)` | w=1 | 874 | +0.76 | +0.90 (+6.2) | +0.41 (+5.0) | +0.75 (+2.5) | +0.26 (+1.4) | +0.53 (+0.9) | +0.14 (+0.4) | -0.01 |
| 123 | m24t3_k10_eq | propagate | `peer_mean(lr)` | w=1 | 876 | -0.16 | +0.16 (+1.3) | +0.28 (+2.8) | +0.10 (+0.4) | +0.18 (+0.8) | +0.02 (+0.0) | +0.06 (+0.1) | -0.00 |
| 124 | m24t3_k10_eq | revert | `-peer_spread(lr)` | w=5 | 875 | +0.31 | +0.53 (+3.5) | +0.04 (+0.5) | +0.68 (+2.1) | -0.04 (-0.2) | +0.62 (+1.0) | -0.05 (-0.1) | 0.76 |
| 125 | m24t3_k10_eq | propagate | `peer_mean(ts_sum(lr))` | w=21 | 877 | -0.03 | -0.20 (-1.6) | -0.18 (-1.9) | -0.45 (-1.6) | -0.36 (-1.6) | -0.22 (-0.4) | -0.19 (-0.5) | 0.94 |
| 126 | m24t3_k3 | revert | `-peer_spread(lr)` | w=1 | 874 | +0.69 | +0.86 (+6.5) | +0.39 (+4.9) | +0.74 (+2.7) | +0.32 (+1.8) | +0.45 (+0.8) | +0.06 (+0.2) | -0.01 |
| 127 | m24t3_k3 | propagate | `peer_mean(lr)` | w=1 | 876 | -0.17 | +0.18 (+1.4) | +0.32 (+3.3) | +0.15 (+0.6) | +0.25 (+1.2) | -0.09 (-0.2) | -0.05 (-0.1) | -0.01 |
| 128 | m24t3_k3 | revert | `-peer_spread(lr)` | w=5 | 875 | +0.28 | +0.53 (+3.8) | +0.11 (+1.4) | +0.58 (+2.0) | -0.03 (-0.2) | +0.41 (+0.7) | -0.25 (-0.7) | 0.76 |
| 129 | m24t3_k3 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 877 | -0.03 | -0.19 (-1.5) | -0.19 (-2.0) | -0.63 (-2.3) | -0.60 (-2.9) | -0.58 (-1.2) | -0.67 (-1.7) | 0.94 |
| 130 | m24t3_k5 | revert | `-peer_spread(lr)` | w=1 | 874 | +0.71 | +0.89 (+6.6) | +0.42 (+5.3) | +0.78 (+2.8) | +0.37 (+2.1) | +0.48 (+0.9) | +0.11 (+0.3) | -0.01 |
| 131 | m24t3_k5 | propagate | `peer_mean(lr)` | w=1 | 876 | -0.18 | +0.20 (+1.6) | +0.34 (+3.4) | +0.19 (+0.7) | +0.29 (+1.3) | -0.05 (-0.1) | -0.01 (-0.0) | -0.00 |
| 132 | m24t3_k5 | revert | `-peer_spread(lr)` | w=5 | 875 | +0.29 | +0.53 (+3.8) | +0.10 (+1.3) | +0.62 (+2.1) | +0.01 (+0.0) | +0.45 (+0.8) | -0.22 (-0.6) | 0.76 |
| 133 | m24t3_k5 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 877 | -0.03 | -0.19 (-1.5) | -0.18 (-1.8) | -0.62 (-2.2) | -0.56 (-2.6) | -0.58 (-1.1) | -0.62 (-1.5) | 0.94 |
| 134 | m24t3_k20 | revert | `-peer_spread(lr)` | w=1 | 874 | +0.73 | +0.90 (+6.5) | +0.44 (+5.5) | +0.78 (+2.7) | +0.34 (+1.9) | +0.48 (+0.9) | +0.11 (+0.3) | -0.01 |
| 135 | m24t3_k20 | propagate | `peer_mean(lr)` | w=1 | 876 | -0.18 | +0.18 (+1.4) | +0.34 (+3.3) | +0.15 (+0.6) | +0.25 (+1.1) | -0.06 (-0.1) | -0.01 (-0.0) | -0.00 |
| 136 | m24t3_k20 | revert | `-peer_spread(lr)` | w=5 | 875 | +0.29 | +0.54 (+3.7) | +0.10 (+1.2) | +0.61 (+2.0) | -0.05 (-0.3) | +0.48 (+0.8) | -0.21 (-0.6) | 0.76 |
| 137 | m24t3_k20 | propagate | `peer_mean(ts_sum(lr))` | w=21 | 877 | -0.03 | -0.19 (-1.5) | -0.18 (-1.8) | -0.60 (-2.1) | -0.56 (-2.6) | -0.48 (-0.9) | -0.53 (-1.3) | 0.94 |
| 138 | m24t3_k3 | revert | `-peer_mean(ts_sum(lr))` | w=10,neutral=industry | 877 | +0.05 | +0.05 (+0.4) | -0.01 (-0.1) | +0.30 (+1.1) | +0.22 (+1.0) | +0.63 (+1.3) | +0.66 (+1.6) | 0.87 |
| 139 | m24t3_k3 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry | 877 | +0.03 | +0.19 (+1.5) | +0.19 (+2.0) | +0.63 (+2.3) | +0.60 (+2.9) | +0.58 (+1.2) | +0.67 (+1.7) | 0.94 |
| 140 | m24t3_k3 | revert | `-peer_mean(ts_sum(lr))` | w=63,neutral=industry | 877 | +0.02 | -0.10 (-0.8) | -0.04 (-0.4) | +0.07 (+0.3) | +0.09 (+0.4) | -0.17 (-0.3) | -0.14 (-0.3) | 0.98 |
| 141 | m24t3_k3 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry+style | 877 | +0.03 | +0.13 (+1.2) | +0.16 (+1.8) | +0.59 (+2.4) | +0.57 (+2.9) | +0.56 (+1.2) | +0.58 (+1.5) | 0.94 |
| 142 | m24t3_k3 | revert | `-peer_mean(ts_sum(lr,20) lag1)` | w=20,skip=1,neutral=industry | 877 | -0.00 | +0.25 (+2.0) | +0.25 (+2.7) | +0.69 (+2.5) | +0.66 (+3.2) | +0.58 (+1.2) | +0.66 (+1.6) | 0.93 |
| 143 | m24t3_k3 | revert | `-peer_mean(ts_sum(rel_lr))` | w=21,neutral=industry | 867 | +0.02 | +0.22 (+2.3) | +0.16 (+1.8) | +0.72 (+3.3) | +0.59 (+3.1) | +0.91 (+2.2) | +0.75 (+2.0) | 0.94 |
| 144 | m24t3_k3 | propagate | `+peer_spread(lr,21) (own minus peer)` | w=21,neutral=industry | 876 | -0.13 | -0.26 (-1.8) | +0.08 (+1.0) | -0.37 (-1.1) | +0.34 (+1.9) | -0.14 (-0.2) | +0.31 (+0.9) | 0.94 |
| 145 | m24t3_k5 | revert | `-peer_mean(ts_sum(lr))` | w=10,neutral=industry | 877 | +0.05 | +0.08 (+0.6) | +0.02 (+0.2) | +0.31 (+1.1) | +0.23 (+1.0) | +0.61 (+1.2) | +0.61 (+1.4) | 0.87 |
| 146 | m24t3_k5 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry | 877 | +0.03 | +0.19 (+1.5) | +0.18 (+1.8) | +0.62 (+2.2) | +0.56 (+2.6) | +0.58 (+1.1) | +0.62 (+1.5) | 0.94 |
| 147 | m24t3_k5 | revert | `-peer_mean(ts_sum(lr))` | w=63,neutral=industry | 877 | +0.02 | -0.10 (-0.8) | -0.05 (-0.5) | +0.06 (+0.2) | +0.04 (+0.2) | -0.17 (-0.3) | -0.18 (-0.4) | 0.98 |
| 148 | m24t3_k5 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry+style | 877 | +0.03 | +0.14 (+1.3) | +0.16 (+1.7) | +0.59 (+2.4) | +0.54 (+2.7) | +0.55 (+1.2) | +0.52 (+1.3) | 0.94 |
| 149 | m24t3_k5 | revert | `-peer_mean(ts_sum(lr,20) lag1)` | w=20,skip=1,neutral=industry | 877 | -0.00 | +0.25 (+2.0) | +0.25 (+2.5) | +0.69 (+2.5) | +0.63 (+3.0) | +0.59 (+1.1) | +0.63 (+1.5) | 0.93 |
| 150 | m24t3_k5 | revert | `-peer_mean(ts_sum(rel_lr))` | w=21,neutral=industry | 868 | +0.02 | +0.23 (+2.3) | +0.16 (+1.9) | +0.74 (+3.3) | +0.59 (+3.1) | +0.94 (+2.2) | +0.72 (+1.9) | 0.94 |
| 151 | m24t3_k5 | propagate | `+peer_spread(lr,21) (own minus peer)` | w=21,neutral=industry | 876 | -0.13 | -0.28 (-1.8) | +0.06 (+0.7) | -0.39 (-1.1) | +0.29 (+1.6) | -0.16 (-0.2) | +0.29 (+0.8) | 0.94 |
| 152 | m24t3_xsic_k3 | revert | `-peer_mean(ts_sum(lr))` | w=10,neutral=industry | 788 | +0.03 | -0.01 (-0.1) | -0.01 (-0.1) | +0.07 (+0.3) | +0.07 (+0.4) | +0.29 (+0.7) | +0.31 (+0.8) | 0.87 |
| 153 | m24t3_xsic_k3 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry | 788 | +0.02 | +0.11 (+1.1) | +0.13 (+1.4) | +0.37 (+1.7) | +0.36 (+1.9) | +0.22 (+0.5) | +0.29 (+0.7) | 0.94 |
| 154 | m24t3_xsic_k3 | revert | `-peer_mean(ts_sum(lr))` | w=63,neutral=industry | 788 | +0.01 | -0.14 (-1.4) | -0.03 (-0.3) | -0.04 (-0.2) | +0.08 (+0.4) | -0.31 (-0.7) | -0.11 (-0.3) | 0.98 |
| 155 | m24t3_xsic_k3 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry+style | 788 | +0.02 | +0.07 (+0.8) | +0.10 (+1.2) | +0.35 (+1.7) | +0.33 (+1.7) | +0.20 (+0.5) | +0.18 (+0.5) | 0.94 |
| 156 | m24t3_xsic_k3 | revert | `-peer_mean(ts_sum(lr,20) lag1)` | w=20,skip=1,neutral=industry | 788 | -0.00 | +0.19 (+1.9) | +0.19 (+2.2) | +0.42 (+1.9) | +0.40 (+2.1) | +0.21 (+0.5) | +0.26 (+0.7) | 0.93 |
| 157 | m24t3_xsic_k3 | revert | `-peer_mean(ts_sum(rel_lr))` | w=21,neutral=industry | 769 | +0.01 | +0.07 (+0.9) | +0.10 (+1.2) | +0.39 (+2.0) | +0.37 (+1.9) | +0.59 (+1.5) | +0.51 (+1.3) | 0.94 |
| 158 | m24t3_xsic_k3 | propagate | `+peer_spread(lr,21) (own minus peer)` | w=21,neutral=industry | 787 | -0.13 | -0.30 (-1.9) | +0.05 (+0.5) | -0.47 (-1.3) | +0.17 (+0.9) | -0.38 (-0.6) | +0.17 (+0.4) | 0.94 |
| 159 | news_bz_k3 | revert | `-peer_mean(ts_sum(lr))` | w=10,neutral=industry | 924 | +0.05 | -0.03 (-0.3) | -0.10 (-1.0) | +0.09 (+0.3) | +0.01 (+0.1) | +0.31 (+0.6) | +0.20 (+0.5) | 0.87 |
| 160 | news_bz_k3 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry | 924 | +0.03 | +0.05 (+0.4) | -0.02 (-0.2) | +0.29 (+1.1) | +0.16 (+0.8) | +0.23 (+0.5) | +0.22 (+0.5) | 0.94 |
| 161 | news_bz_k3 | revert | `-peer_mean(ts_sum(lr))` | w=63,neutral=industry | 924 | +0.02 | -0.19 (-1.5) | -0.15 (-1.5) | -0.18 (-0.7) | -0.22 (-1.1) | -0.58 (-1.1) | -0.67 (-1.5) | 0.98 |
| 162 | news_bz_k3 | revert | `-peer_mean(ts_sum(lr))` | w=21,neutral=industry+style | 924 | +0.03 | +0.02 (+0.2) | -0.02 (-0.2) | +0.32 (+1.4) | +0.21 (+1.1) | +0.34 (+0.8) | +0.26 (+0.7) | 0.94 |
| 163 | news_bz_k3 | revert | `-peer_mean(ts_sum(lr,20) lag1)` | w=20,skip=1,neutral=industry | 924 | -0.00 | +0.10 (+0.8) | +0.04 (+0.5) | +0.33 (+1.2) | +0.21 (+1.0) | +0.25 (+0.5) | +0.23 (+0.6) | 0.93 |
| 164 | news_bz_k3 | revert | `-peer_mean(ts_sum(rel_lr))` | w=21,neutral=industry | 919 | +0.03 | +0.10 (+1.0) | -0.00 (-0.0) | +0.44 (+2.0) | +0.24 (+1.3) | +0.63 (+1.6) | +0.36 (+1.0) | 0.94 |
| 165 | news_bz_k3 | propagate | `+peer_spread(lr,21) (own minus peer)` | w=21,neutral=industry | 924 | -0.13 | -0.35 (-2.4) | -0.12 (-1.6) | -0.53 (-1.6) | +0.02 (+0.1) | -0.28 (-0.4) | -0.01 (-0.0) | 0.94 |