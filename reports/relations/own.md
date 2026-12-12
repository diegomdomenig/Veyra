# Relations research: common ownership (`own`, idea B12)

Area owner: rx agent "own". Module `src/veyra/research/alphas/rx/own.py`, builders in
`src/veyra/research/alphas/rx/_own_build.py`. Every screen is logged in `data/research/screens.parquet` (area = "own").
All numbers are in-sample, 2012-01-03 to 2019-12-31.

## Top 3 candidates

| alpha | gross Sharpe (chosen h) | gross h0 | net Sharpe | turnover/day | max \|corr\| library (net P&L) |
|---|---|---|---|---|---|
| `rx_own_press_peer21_orth` | **1.40** (h=20) | **1.67** | **0.85** | 0.063 | 0.39 (`mom_ind_1m`) |
| `rx_own_press_peer1_orth` | **1.55** (h=20) | 1.25 | -0.22 | 0.269 | 0.36 (`rev_5d.vol`) |
| `rx_own_press_rel_peer1` | 1.14 (h=20) | 1.45 | -0.68 | 0.276 | 0.45 (`rev_5d`) |

All three are **propagation through common holders**, not the Antón-Polk reversal. `rx_own_press_peer21_orth` is
positive in 7 of 8 years on a net basis.

## Relationships built

**Data.**
- **13F positions.** Text-era 13F (`holdings13f_text`) covers report quarters 2003-Q4 to 2013-Q1. The XML data
  sets (`holdings13f`) cover 2013-Q2 to 2021-Q3. The two eras are split by period (see pitfalls).
- **Point in time.** Each quarter is taken as public on `ownership.snapshot_date(q)`: the second session after the
  45-day deadline. That means each filer's latest full report plus NEW HOLDINGS amendments known by then. The
  quarter-end date is never used.
- **Row filters.** Option rows and `suspect` rows are dropped; the suspect flag removes the text era's ~3.7% bad
  rows. I also drop any position worth more than the company's market cap.
- **Cache.** The result is written to `data/research/rx_own/positions.parquet`. Per filer and quarter,
  `filers.parquet` holds the number of positions, AUM, HHI and turnover (half the sum of absolute weight changes).
- **Market caps.** Quarter-end company caps come from `ownership.quarter_mcaps()`. Where no XBRL cap exists (before
  about 2010), the cap is 13F value / 0.7.

**Filer classes per quarter (sampled every 4 quarters).**

| period | all filers | active (≤500 positions) | passive (>1000) | median active turnover |
|---|---|---|---|---|
| 2011-09 | 2798 | 2569 | 83 | 0.157 |
| 2013-09 | 3107 | 2830 | 96 | 0.116 |
| 2015-09 | 3727 | 3414 | 103 | 0.130 |
| 2017-09 | 3955 | 3630 | 108 | 0.099 |
| 2019-09 | 4579 | 4221 | 117 | 0.093 |

Other classes: `hiturn` and `loturn` split the active filers at the median turnover; `conc` and `diffuse` split
them at the median HHI.

**Relation matrices.** All are stock × stock, per quarter, over the month's universe members. Same-company pairs
are removed, and `exsic` also removes same-SIC2 pairs.
- `fcap`: Antón-Polk connectedness, Σ_f (V_fi + V_fj) / (MC_i + MC_j) over common holders.
- `cos`: cosine of the stocks' ownership vectors (V_fi / MC_i).
- `ncom`: number of common holders.
- **`press`** (the holder-portfolio graph): A_ij = Σ_f (V_fi / MC_i) · (V_fj / AUM_f). Peer j's weight is how much
  of i each holder owns times j's weight in that holder's portfolio. The peer mean is therefore the return of i's
  holders' *other* positions (leave-one-out), weighted by ownership.
- **Holder level** (`holder_agg`): a filer's portfolio return, transformed across filers (cross-holder rank, or a
  bottom-decile "distress" indicator), then ownership-weighted back to the stocks.
- **13D/13G blocks** (`stake_edges`): monthly; two stocks are linked when they share a live ≥5% blockholder (latest
  filing ≥5% and ≤400 days old). Filers with more than 100 live blocks are excluded. The weight is
  Σ sqrt(pct_i · pct_j) / n_blocks.

**Coverage and density.**
- Active-filer co-holding graphs (fcap/cos/ncom/press) cover **≈990 of the 1000 members per session** in-sample.
  Density is **≈0.99**: almost every pair of top-1000 stocks shares at least one active 13F holder. Weighted means
  over the full graph are therefore close to the market, and the top-k variants (k = 10/25/50) change little.
- The stored `own13f` graph (top 10) covers ≈790 names per session and **starts 2013-08-16**, so it misses
  2012–mid-2013 of the in-sample window. My build covers it through the text era.
- The 13D/13G block graph is sparse: ≈570 names per session have a peer, with mean degree 32.

## Everything screened

Columns: graph | bet | expression | params | ic1 (t) | ric1 (rt) | ic5 (t) | ric5 (rt) | ic21 (t) | ric21 (rt) |
corr with rev1 / rev5 / rev21 | rank autocorr | names per session.

Signal sign conventions:
- `neg_spread` = −(own − peer) cumulative w-session return.
- `peer_mean` = peer w-session return; a positive IC means propagation.
- `_rel` = returns relative to the SIC2 mean.
- `hedged_resid_cum` = −cumulative residual of own on peer with a 126-day rolling beta.
- `ou_sscore` = minus the OU s-score.
- Graph names ending `_all` or without a `_k` are dense (all peers, weighted).
- `holder_ret_distress` is the ownership-weighted share of holders in the bottom decile (not negated in the screen).

| graph | bet | expr | params | ic1 (t) | ric1 (rt) | ic5 (t) | ric5 (rt) | ic21 (t) | ric21 (rt) | corr rev1/5/21 | autocorr | names |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fcap_active_all | revert | neg_spread | w=1 | 0.010 (4.8) | 0.003 (2.4) | 0.008 (2.0) | 0.002 (0.8) | 0.006 (0.8) | 0.003 (0.6) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| fcap_active_all | propagate | peer_mean | w=1 | 0.002 (0.7) | 0.002 (1.3) | 0.000 (0.0) | 0.002 (0.5) | 0.002 (0.2) | 0.003 (0.4) | -0.15 / -0.06 / -0.03 | 0.00 | 991 |
| fcap_active_all | revert | neg_spread | w=5 | 0.006 (3.2) | 0.001 (0.8) | 0.009 (2.1) | 0.004 (1.2) | 0.009 (1.1) | 0.008 (1.3) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| fcap_active_all | propagate | peer_mean | w=5 | -0.001 (-0.5) | 0.000 (0.1) | 0.001 (0.2) | 0.003 (0.8) | 0.004 (0.4) | 0.006 (0.9) | -0.06 / -0.14 / -0.07 | 0.74 | 991 |
| fcap_active_all | revert | neg_spread | w=21 | 0.005 (2.2) | 0.003 (2.2) | 0.009 (1.8) | 0.007 (2.1) | 0.006 (0.6) | 0.008 (1.4) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| fcap_active_all | propagate | peer_mean | w=21 | 0.002 (0.7) | 0.003 (1.7) | 0.004 (0.9) | 0.006 (1.7) | 0.007 (0.7) | 0.007 (1.0) | -0.03 / -0.07 / -0.14 | 0.93 | 991 |
| fcap_active_k10 | revert | neg_spread | w=1 | 0.009 (5.5) | 0.003 (2.9) | 0.008 (2.3) | 0.002 (1.0) | 0.006 (1.0) | 0.002 (0.5) | 0.86 / 0.34 / 0.16 | -0.01 | 989 |
| fcap_active_k10 | propagate | peer_mean | w=1 | 0.001 (0.5) | 0.002 (1.5) | 0.001 (0.3) | 0.002 (0.9) | 0.001 (0.2) | 0.002 (0.4) | -0.12 / -0.05 / -0.02 | -0.00 | 991 |
| fcap_active_k10 | revert | neg_spread | w=5 | 0.007 (3.9) | 0.002 (1.8) | 0.010 (2.8) | 0.004 (2.2) | 0.009 (1.4) | 0.004 (1.1) | 0.34 / 0.87 / 0.38 | 0.76 | 989 |
| fcap_active_k10 | propagate | peer_mean | w=5 | 0.001 (0.7) | 0.001 (1.3) | 0.004 (1.2) | 0.004 (1.9) | 0.003 (0.6) | 0.003 (0.8) | -0.05 / -0.11 / -0.05 | 0.76 | 991 |
| fcap_active_k10 | revert | neg_spread | w=21 | 0.005 (2.8) | 0.002 (2.8) | 0.009 (2.3) | 0.004 (2.3) | 0.007 (0.9) | 0.004 (1.0) | 0.16 / 0.38 / 0.88 | 0.94 | 990 |
| fcap_active_k10 | propagate | peer_mean | w=21 | 0.002 (1.1) | 0.002 (1.8) | 0.004 (1.2) | 0.004 (1.7) | 0.005 (0.8) | 0.003 (0.7) | -0.02 / -0.06 / -0.12 | 0.94 | 991 |
| fcap_active_k50 | revert | neg_spread | w=1 | 0.010 (5.5) | 0.003 (3.0) | 0.008 (2.2) | 0.002 (0.8) | 0.006 (0.9) | 0.002 (0.5) | 0.95 / 0.37 / 0.17 | -0.01 | 989 |
| fcap_active_k50 | propagate | peer_mean | w=1 | 0.000 (0.2) | 0.001 (1.1) | -0.000 (-0.0) | 0.001 (0.5) | 0.001 (0.2) | 0.002 (0.4) | -0.14 / -0.06 / -0.03 | -0.00 | 991 |
| fcap_active_k50 | revert | neg_spread | w=5 | 0.007 (3.5) | 0.001 (1.3) | 0.009 (2.3) | 0.003 (1.4) | 0.009 (1.2) | 0.006 (1.2) | 0.37 / 0.95 / 0.41 | 0.75 | 989 |
| fcap_active_k50 | propagate | peer_mean | w=5 | -0.000 (-0.1) | 0.001 (0.4) | 0.002 (0.5) | 0.003 (1.0) | 0.004 (0.5) | 0.005 (0.9) | -0.06 / -0.14 / -0.06 | 0.76 | 991 |
| fcap_active_k50 | revert | neg_spread | w=21 | 0.005 (2.4) | 0.003 (2.7) | 0.009 (2.1) | 0.006 (2.3) | 0.007 (0.8) | 0.005 (1.1) | 0.17 / 0.42 / 0.96 | 0.94 | 990 |
| fcap_active_k50 | propagate | peer_mean | w=21 | 0.002 (1.1) | 0.003 (2.1) | 0.004 (1.1) | 0.006 (1.9) | 0.005 (0.7) | 0.004 (0.7) | -0.03 / -0.07 / -0.14 | 0.94 | 991 |
| own13f_stored_k10 | revert | neg_spread | w=1 | 0.011 (6.0) | 0.003 (3.0) | 0.007 (1.9) | 0.002 (0.9) | 0.006 (0.9) | 0.002 (0.4) | 0.85 / 0.34 / 0.16 | -0.01 | 789 |
| own13f_stored_k10 | propagate | peer_mean | w=1 | 0.000 (0.3) | 0.002 (1.5) | 0.001 (0.2) | 0.002 (0.9) | 0.001 (0.1) | 0.002 (0.3) | -0.12 / -0.05 / -0.02 | -0.00 | 791 |
| own13f_stored_k10 | revert | neg_spread | w=5 | 0.007 (3.5) | 0.002 (1.6) | 0.009 (2.1) | 0.003 (1.6) | 0.009 (1.2) | 0.004 (0.8) | 0.34 / 0.86 / 0.38 | 0.76 | 789 |
| own13f_stored_k10 | propagate | peer_mean | w=5 | 0.001 (0.4) | 0.001 (1.3) | 0.003 (1.0) | 0.004 (1.7) | 0.002 (0.4) | 0.003 (0.6) | -0.05 / -0.12 / -0.06 | 0.76 | 791 |
| own13f_stored_k10 | revert | neg_spread | w=21 | 0.005 (2.6) | 0.002 (2.2) | 0.008 (1.8) | 0.003 (1.6) | 0.005 (0.5) | 0.004 (1.0) | 0.16 / 0.38 / 0.88 | 0.94 | 790 |
| own13f_stored_k10 | propagate | peer_mean | w=21 | 0.001 (0.7) | 0.002 (1.6) | 0.002 (0.7) | 0.003 (1.3) | 0.004 (0.6) | 0.004 (0.7) | -0.03 / -0.06 / -0.12 | 0.93 | 791 |
| cos_active | revert | neg_spread | w=1 | 0.010 (4.9) | 0.003 (3.4) | 0.008 (2.0) | 0.002 (0.7) | 0.006 (0.8) | 0.003 (0.6) | 0.99 / 0.39 / 0.18 | -0.01 | 989 |
| cos_active | propagate | peer_mean | w=1 | 0.001 (0.6) | 0.002 (1.5) | -0.000 (-0.1) | 0.001 (0.4) | 0.002 (0.3) | 0.003 (0.6) | -0.12 / -0.05 / -0.02 | 0.00 | 991 |
| cos_active | revert | neg_spread | w=5 | 0.007 (3.2) | 0.002 (1.7) | 0.009 (2.1) | 0.002 (1.0) | 0.009 (1.1) | 0.006 (1.4) | 0.39 / 0.99 / 0.43 | 0.75 | 989 |
| cos_active | propagate | peer_mean | w=5 | -0.000 (-0.0) | 0.001 (0.6) | 0.002 (0.5) | 0.003 (1.0) | 0.004 (0.6) | 0.006 (1.2) | -0.05 / -0.11 / -0.05 | 0.75 | 991 |
| cos_active | revert | neg_spread | w=21 | 0.005 (2.2) | 0.002 (2.2) | 0.009 (1.8) | 0.005 (2.3) | 0.006 (0.7) | 0.009 (2.1) | 0.18 / 0.43 / 0.99 | 0.94 | 990 |
| cos_active | propagate | peer_mean | w=21 | 0.001 (0.3) | 0.002 (1.4) | 0.002 (0.6) | 0.005 (1.7) | 0.007 (1.1) | 0.009 (1.8) | -0.02 / -0.06 / -0.11 | 0.93 | 991 |
| ncom_active | revert | neg_spread | w=1 | 0.009 (4.6) | 0.002 (1.5) | 0.008 (1.9) | 0.002 (0.6) | 0.006 (0.7) | 0.003 (0.5) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| ncom_active | propagate | peer_mean | w=1 | 0.002 (0.7) | 0.002 (1.1) | 0.001 (0.1) | 0.002 (0.5) | 0.002 (0.2) | 0.003 (0.3) | -0.16 / -0.06 / -0.03 | -0.01 | 991 |
| ncom_active | revert | neg_spread | w=5 | 0.006 (3.1) | 0.001 (0.5) | 0.009 (2.0) | 0.003 (0.9) | 0.009 (1.0) | 0.006 (0.9) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| ncom_active | propagate | peer_mean | w=5 | -0.000 (-0.2) | 0.001 (0.3) | 0.001 (0.1) | 0.003 (0.7) | 0.003 (0.2) | 0.005 (0.6) | -0.07 / -0.16 / -0.07 | 0.71 | 991 |
| ncom_active | revert | neg_spread | w=21 | 0.005 (2.1) | 0.003 (1.9) | 0.009 (1.7) | 0.007 (2.0) | 0.006 (0.6) | 0.009 (1.3) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| ncom_active | propagate | peer_mean | w=21 | 0.002 (0.6) | 0.003 (1.5) | 0.004 (0.6) | 0.007 (1.4) | 0.008 (0.7) | 0.009 (1.1) | -0.03 / -0.07 / -0.15 | 0.92 | 991 |
| fcap_all | revert | neg_spread | w=1 | 0.009 (4.5) | 0.001 (0.6) | 0.008 (1.8) | 0.001 (0.2) | 0.006 (0.7) | 0.002 (0.4) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| fcap_all | propagate | peer_mean | w=1 | 0.002 (0.8) | 0.001 (0.4) | 0.000 (0.0) | 0.000 (0.1) | 0.002 (0.3) | 0.002 (0.3) | -0.01 / 0.00 / 0.01 | -0.00 | 991 |
| fcap_all | revert | neg_spread | w=5 | 0.006 (3.0) | -0.001 (-0.5) | 0.009 (2.0) | 0.001 (0.3) | 0.008 (1.0) | 0.005 (0.9) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| fcap_all | propagate | peer_mean | w=5 | -0.001 (-0.7) | -0.002 (-1.0) | 0.000 (0.1) | 0.001 (0.4) | 0.005 (0.6) | 0.006 (0.8) | -0.00 / 0.00 / 0.01 | 0.71 | 991 |
| fcap_all | revert | neg_spread | w=21 | 0.005 (2.1) | 0.001 (0.9) | 0.009 (1.7) | 0.004 (1.5) | 0.005 (0.6) | 0.004 (0.8) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| fcap_all | propagate | peer_mean | w=21 | 0.001 (0.7) | 0.002 (1.1) | 0.004 (0.9) | 0.005 (1.4) | 0.004 (0.5) | 0.004 (0.5) | -0.00 / -0.00 / 0.01 | 0.91 | 991 |
| fcap_passive | revert | neg_spread | w=1 | 0.009 (4.4) | -0.001 (-0.9) | 0.008 (1.8) | -0.000 (-0.1) | 0.006 (0.7) | 0.001 (0.2) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| fcap_passive | propagate | peer_mean | w=1 | 0.002 (1.3) | -0.000 (-0.1) | 0.001 (0.2) | -0.001 (-0.3) | 0.003 (0.5) | 0.001 (0.3) | 0.13 / 0.06 / 0.03 | 0.00 | 991 |
| fcap_passive | revert | neg_spread | w=5 | 0.006 (3.0) | -0.002 (-1.7) | 0.009 (1.9) | -0.001 (-0.4) | 0.008 (1.0) | 0.002 (0.4) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| fcap_passive | propagate | peer_mean | w=5 | 0.001 (0.4) | -0.001 (-1.1) | 0.002 (0.6) | 0.000 (0.1) | 0.005 (0.8) | 0.003 (0.6) | 0.05 / 0.14 / 0.07 | 0.72 | 991 |
| fcap_passive | revert | neg_spread | w=21 | 0.005 (2.1) | 0.000 (0.3) | 0.008 (1.7) | 0.002 (0.8) | 0.005 (0.6) | 0.001 (0.1) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| fcap_passive | propagate | peer_mean | w=21 | 0.002 (1.5) | 0.001 (0.9) | 0.005 (1.6) | 0.003 (1.2) | 0.002 (0.4) | 0.002 (0.3) | 0.02 / 0.06 / 0.14 | 0.91 | 991 |
| fcap_hiturn | revert | neg_spread | w=1 | 0.010 (4.9) | 0.003 (2.2) | 0.008 (2.0) | 0.002 (0.7) | 0.006 (0.8) | 0.003 (0.5) | 0.99 / 0.39 / 0.18 | -0.01 | 989 |
| fcap_hiturn | propagate | peer_mean | w=1 | 0.001 (0.6) | 0.002 (1.1) | -0.000 (-0.0) | 0.002 (0.5) | 0.002 (0.2) | 0.003 (0.5) | -0.15 / -0.06 / -0.03 | -0.00 | 991 |
| fcap_hiturn | revert | neg_spread | w=5 | 0.006 (3.2) | 0.000 (0.2) | 0.009 (2.1) | 0.004 (1.3) | 0.009 (1.1) | 0.008 (1.3) | 0.39 / 0.99 / 0.43 | 0.75 | 989 |
| fcap_hiturn | propagate | peer_mean | w=5 | -0.001 (-0.6) | -0.000 (-0.1) | 0.002 (0.4) | 0.004 (1.1) | 0.004 (0.5) | 0.007 (0.9) | -0.06 / -0.15 / -0.06 | 0.74 | 991 |
| fcap_hiturn | revert | neg_spread | w=21 | 0.005 (2.2) | 0.003 (1.9) | 0.009 (1.8) | 0.007 (2.2) | 0.006 (0.6) | 0.007 (1.1) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| fcap_hiturn | propagate | peer_mean | w=21 | 0.002 (0.9) | 0.003 (1.6) | 0.006 (1.1) | 0.007 (1.8) | 0.006 (0.6) | 0.005 (0.7) | -0.03 / -0.07 / -0.14 | 0.93 | 991 |
| fcap_loturn | revert | neg_spread | w=1 | 0.009 (4.7) | 0.002 (1.7) | 0.008 (2.0) | 0.002 (0.6) | 0.006 (0.8) | 0.003 (0.5) | 0.99 / 0.39 / 0.18 | -0.01 | 988 |
| fcap_loturn | propagate | peer_mean | w=1 | 0.000 (0.1) | 0.001 (0.7) | -0.000 (-0.1) | 0.001 (0.4) | 0.001 (0.2) | 0.002 (0.4) | -0.11 / -0.04 / -0.02 | 0.00 | 991 |
| fcap_loturn | revert | neg_spread | w=5 | 0.007 (3.2) | 0.001 (1.1) | 0.009 (2.1) | 0.003 (1.2) | 0.009 (1.1) | 0.005 (1.0) | 0.39 / 0.99 / 0.43 | 0.75 | 989 |
| fcap_loturn | propagate | peer_mean | w=5 | -0.001 (-0.5) | -0.000 (-0.1) | 0.001 (0.1) | 0.002 (0.7) | 0.002 (0.2) | 0.004 (0.7) | -0.04 / -0.10 / -0.05 | 0.74 | 991 |
| fcap_loturn | revert | neg_spread | w=21 | 0.005 (2.2) | 0.002 (1.7) | 0.009 (1.8) | 0.004 (1.6) | 0.006 (0.7) | 0.007 (1.3) | 0.18 / 0.43 / 0.99 | 0.94 | 990 |
| fcap_loturn | propagate | peer_mean | w=21 | 0.001 (0.5) | 0.002 (1.4) | 0.003 (0.8) | 0.005 (1.5) | 0.006 (0.9) | 0.007 (1.2) | -0.02 / -0.05 / -0.10 | 0.93 | 991 |
| fcap_conc | revert | neg_spread | w=1 | 0.009 (5.0) | 0.002 (2.0) | 0.008 (2.2) | 0.002 (1.0) | 0.006 (0.9) | 0.002 (0.4) | 0.95 / 0.38 / 0.17 | -0.01 | 989 |
| fcap_conc | propagate | peer_mean | w=1 | -0.000 (-0.1) | 0.001 (0.4) | 0.001 (0.2) | 0.002 (0.7) | 0.001 (0.2) | 0.002 (0.4) | -0.12 / -0.05 / -0.02 | 0.01 | 991 |
| fcap_conc | revert | neg_spread | w=5 | 0.006 (3.4) | 0.001 (1.1) | 0.010 (2.4) | 0.004 (1.6) | 0.009 (1.2) | 0.004 (0.9) | 0.38 / 0.96 / 0.42 | 0.76 | 989 |
| fcap_conc | propagate | peer_mean | w=5 | -0.000 (-0.1) | 0.001 (0.5) | 0.003 (0.7) | 0.004 (1.5) | 0.003 (0.4) | 0.005 (0.8) | -0.05 / -0.12 / -0.05 | 0.75 | 991 |
| fcap_conc | revert | neg_spread | w=21 | 0.005 (2.3) | 0.002 (1.9) | 0.009 (2.0) | 0.005 (2.3) | 0.005 (0.6) | 0.003 (0.7) | 0.17 / 0.42 / 0.96 | 0.94 | 990 |
| fcap_conc | propagate | peer_mean | w=21 | 0.001 (0.5) | 0.002 (1.6) | 0.004 (1.0) | 0.006 (2.0) | 0.002 (0.2) | 0.003 (0.5) | -0.02 / -0.06 / -0.12 | 0.93 | 991 |
| fcap_diffuse | revert | neg_spread | w=1 | 0.010 (4.8) | 0.003 (2.3) | 0.008 (1.9) | 0.002 (0.6) | 0.006 (0.8) | 0.003 (0.6) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| fcap_diffuse | propagate | peer_mean | w=1 | 0.001 (0.7) | 0.002 (1.3) | -0.001 (-0.1) | 0.001 (0.3) | 0.002 (0.2) | 0.003 (0.4) | -0.14 / -0.05 / -0.02 | 0.00 | 991 |
| fcap_diffuse | revert | neg_spread | w=5 | 0.006 (3.1) | 0.000 (0.2) | 0.009 (2.1) | 0.003 (0.9) | 0.009 (1.1) | 0.007 (1.2) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| fcap_diffuse | propagate | peer_mean | w=5 | -0.001 (-0.6) | -0.000 (-0.1) | -0.000 (-0.0) | 0.002 (0.5) | 0.003 (0.4) | 0.006 (0.8) | -0.06 / -0.13 / -0.06 | 0.74 | 991 |
| fcap_diffuse | revert | neg_spread | w=21 | 0.005 (2.2) | 0.003 (2.1) | 0.009 (1.8) | 0.006 (2.1) | 0.006 (0.6) | 0.008 (1.4) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| fcap_diffuse | propagate | peer_mean | w=21 | 0.001 (0.7) | 0.003 (1.6) | 0.004 (0.8) | 0.006 (1.6) | 0.006 (0.7) | 0.007 (1.0) | -0.03 / -0.06 / -0.13 | 0.93 | 991 |
| fcap_active_exsic | revert | neg_spread | w=1 | 0.010 (4.8) | 0.003 (2.3) | 0.008 (1.9) | 0.002 (0.6) | 0.006 (0.8) | 0.003 (0.5) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| fcap_active_exsic | propagate | peer_mean | w=1 | 0.001 (0.7) | 0.002 (1.3) | -0.001 (-0.1) | 0.001 (0.3) | 0.002 (0.3) | 0.004 (0.5) | -0.15 / -0.06 / -0.03 | 0.00 | 991 |
| fcap_active_exsic | revert | neg_spread | w=5 | 0.006 (3.2) | 0.001 (0.5) | 0.009 (2.1) | 0.003 (1.1) | 0.009 (1.1) | 0.007 (1.2) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| fcap_active_exsic | propagate | peer_mean | w=5 | -0.001 (-0.5) | 0.000 (0.1) | 0.001 (0.2) | 0.003 (0.8) | 0.005 (0.5) | 0.007 (1.0) | -0.06 / -0.14 / -0.07 | 0.74 | 991 |
| fcap_active_exsic | revert | neg_spread | w=21 | 0.005 (2.2) | 0.003 (2.3) | 0.009 (1.8) | 0.007 (2.2) | 0.006 (0.6) | 0.008 (1.4) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| fcap_active_exsic | propagate | peer_mean | w=21 | 0.002 (1.0) | 0.003 (2.1) | 0.005 (1.2) | 0.007 (2.0) | 0.008 (1.0) | 0.009 (1.3) | -0.03 / -0.07 / -0.14 | 0.93 | 991 |
| press_active | revert | neg_spread | w=1 | 0.010 (5.2) | 0.006 (4.9) | 0.008 (2.1) | 0.004 (1.6) | 0.006 (0.9) | 0.005 (0.9) | 0.99 / 0.39 / 0.18 | -0.01 | 989 |
| press_active | propagate | peer_mean | w=1 | 0.003 (1.6) | 0.005 (3.0) | 0.002 (0.4) | 0.003 (1.0) | 0.003 (0.4) | 0.005 (0.7) | -0.17 / -0.07 / -0.03 | 0.01 | 991 |
| press_active | revert | neg_spread | w=5 | 0.007 (3.4) | 0.003 (2.3) | 0.010 (2.2) | 0.005 (2.0) | 0.009 (1.2) | 0.009 (1.7) | 0.39 / 0.99 / 0.43 | 0.75 | 989 |
| press_active | propagate | peer_mean | w=5 | 0.001 (0.3) | 0.002 (1.0) | 0.004 (0.9) | 0.006 (1.8) | 0.006 (0.8) | 0.010 (1.4) | -0.07 / -0.17 / -0.08 | 0.75 | 991 |
| press_active | revert | neg_spread | w=21 | 0.005 (2.3) | 0.004 (3.1) | 0.009 (1.9) | 0.009 (3.2) | 0.007 (0.8) | 0.012 (2.1) | 0.18 / 0.43 / 0.99 | 0.94 | 990 |
| press_active | propagate | peer_mean | w=21 | 0.002 (0.8) | 0.004 (2.2) | 0.006 (1.3) | 0.009 (2.6) | 0.010 (1.2) | 0.013 (1.9) | -0.04 / -0.08 / -0.17 | 0.93 | 991 |
| press_all | revert | neg_spread | w=1 | 0.010 (4.7) | 0.005 (4.2) | 0.008 (1.9) | 0.004 (1.4) | 0.006 (0.8) | 0.005 (0.9) | 1.00 / 0.39 / 0.18 | -0.01 | 989 |
| press_all | propagate | peer_mean | w=1 | 0.003 (1.7) | 0.005 (3.0) | 0.002 (0.5) | 0.004 (1.1) | 0.004 (0.4) | 0.005 (0.7) | -0.16 / -0.06 / -0.03 | 0.01 | 991 |
| press_all | revert | neg_spread | w=5 | 0.007 (3.2) | 0.003 (2.3) | 0.009 (2.1) | 0.005 (2.0) | 0.009 (1.1) | 0.010 (1.8) | 0.39 / 1.00 / 0.43 | 0.75 | 989 |
| press_all | propagate | peer_mean | w=5 | 0.001 (0.5) | 0.002 (1.2) | 0.004 (0.9) | 0.007 (1.8) | 0.007 (0.8) | 0.011 (1.5) | -0.07 / -0.16 / -0.07 | 0.74 | 991 |
| press_all | revert | neg_spread | w=21 | 0.005 (2.2) | 0.004 (3.2) | 0.009 (1.8) | 0.009 (3.2) | 0.006 (0.7) | 0.011 (1.9) | 0.18 / 0.43 / 1.00 | 0.94 | 990 |
| press_all | propagate | peer_mean | w=21 | 0.003 (1.2) | 0.005 (2.7) | 0.008 (1.5) | 0.011 (2.9) | 0.011 (1.2) | 0.013 (1.9) | -0.03 / -0.08 / -0.16 | 0.93 | 991 |
| press_active | propagate | neg_spread_lr | w=10 | 0.006 (3.0) | 0.003 (2.3) | 0.010 (2.2) | 0.004 (1.7) | 0.010 (1.2) | 0.006 (1.0) | 0.26 / 0.64 / 0.63 | 0.87 | 989 |
| press_active | propagate | peer_mean_lr | w=10 | 0.003 (1.5) | 0.004 (2.8) | 0.006 (1.4) | 0.009 (2.5) | 0.010 (1.2) | 0.013 (1.9) | -0.05 / -0.12 / -0.11 | 0.87 | 991 |
| press_active | propagate | neg_spread_lr | w=63 | -0.002 (-1.0) | -0.000 (-0.2) | -0.001 (-0.2) | -0.000 (-0.0) | -0.002 (-0.2) | -0.003 (-0.4) | 0.10 / 0.23 / 0.52 | 0.98 | 991 |
| press_active | propagate | peer_mean_lr | w=63 | 0.002 (1.2) | 0.002 (1.3) | 0.007 (1.4) | 0.006 (1.8) | 0.010 (1.1) | 0.009 (1.3) | -0.02 / -0.05 / -0.10 | 0.98 | 991 |
| press_active | revert | hedged_resid_cum | w=1,beta=126 | 0.008 (5.0) | 0.002 (0.9) | 0.006 (1.7) | -0.001 (-0.2) | 0.005 (0.8) | 0.002 (0.3) | 0.94 / 0.37 / 0.17 | -0.01 | 963 |
| press_active | revert | hedged_resid_cum | w=5,beta=126 | 0.004 (2.3) | -0.002 (-0.9) | 0.007 (1.9) | -0.000 (-0.0) | 0.007 (1.0) | 0.003 (0.3) | 0.37 / 0.95 / 0.41 | 0.75 | 963 |
| press_active | revert | hedged_resid_cum | w=21,beta=126 | 0.003 (1.8) | -0.000 (-0.1) | 0.007 (1.6) | 0.001 (0.3) | 0.003 (0.4) | -0.002 (-0.2) | 0.17 / 0.42 / 0.96 | 0.94 | 961 |
| press_active | revert | ou_sscore | window=60 | 0.002 (1.7) | -0.001 (-1.1) | 0.003 (1.3) | -0.001 (-0.5) | 0.004 (0.8) | -0.001 (-0.1) | 0.14 / 0.31 / 0.41 | 0.90 | 899 |
| press_active | propagate | peer_mean_skip | w=21,skip=5 | 0.001 (0.7) | 0.002 (1.4) | 0.004 (0.8) | 0.005 (1.4) | 0.007 (0.9) | 0.008 (1.2) | -0.00 / -0.01 / -0.13 | 0.93 | 991 |
| press_active | revert | neg_spread_rel | w=1 | 0.009 (4.9) | 0.002 (1.9) | 0.008 (2.2) | 0.002 (1.0) | 0.006 (0.9) | 0.003 (0.7) | 0.95 / 0.39 / 0.18 | -0.01 | 904 |
| press_active | propagate | peer_mean_rel | w=1 | 0.005 (2.6) | 0.005 (3.7) | 0.002 (0.5) | 0.003 (1.0) | 0.002 (0.3) | 0.004 (0.6) | -0.14 / -0.06 / -0.02 | 0.01 | 991 |
| press_active | revert | neg_spread_rel | w=5 | 0.006 (3.4) | -0.000 (-0.3) | 0.009 (2.2) | 0.001 (0.5) | 0.009 (1.3) | 0.004 (1.0) | 0.38 / 0.95 / 0.42 | 0.76 | 904 |
| press_active | propagate | peer_mean_rel | w=5 | 0.001 (0.5) | 0.002 (1.2) | 0.003 (0.7) | 0.005 (1.6) | 0.004 (0.5) | 0.007 (1.1) | -0.06 / -0.13 / -0.06 | 0.75 | 991 |
| press_active | propagate | neg_spread_rel | w=21 | 0.005 (2.5) | 0.001 (1.3) | 0.009 (2.0) | 0.003 (1.4) | 0.007 (0.8) | 0.004 (0.9) | 0.18 / 0.42 / 0.96 | 0.94 | 903 |
| press_active | propagate | peer_mean_rel | w=21 | 0.001 (0.3) | 0.003 (1.7) | 0.003 (0.8) | 0.007 (2.1) | 0.005 (0.6) | 0.009 (1.4) | -0.03 / -0.07 / -0.13 | 0.93 | 991 |
| press_active_exsic | revert | neg_spread_lr | w=1 | 0.010 (5.2) | 0.006 (4.6) | 0.008 (2.1) | 0.003 (1.3) | 0.006 (0.9) | 0.005 (0.9) | 0.99 / 0.39 / 0.18 | -0.01 | 989 |
| press_active_exsic | propagate | peer_mean_lr | w=1 | 0.003 (1.7) | 0.004 (2.9) | 0.001 (0.3) | 0.003 (0.9) | 0.003 (0.4) | 0.005 (0.8) | -0.16 / -0.06 / -0.03 | 0.01 | 991 |
| press_active_exsic | revert | neg_spread_lr | w=5 | 0.007 (3.4) | 0.002 (2.1) | 0.010 (2.2) | 0.005 (2.0) | 0.010 (1.2) | 0.009 (1.8) | 0.39 / 0.99 / 0.43 | 0.75 | 989 |
| press_active_exsic | propagate | peer_mean_lr | w=5 | 0.001 (0.3) | 0.002 (1.0) | 0.003 (0.8) | 0.006 (1.8) | 0.007 (0.9) | 0.010 (1.6) | -0.07 / -0.15 / -0.07 | 0.75 | 991 |
| press_active_exsic | propagate | neg_spread_lr | w=21 | 0.005 (2.4) | 0.004 (3.3) | 0.010 (2.0) | 0.010 (3.5) | 0.007 (0.8) | 0.013 (2.4) | 0.18 / 0.43 / 0.99 | 0.94 | 990 |
| press_active_exsic | propagate | peer_mean_lr | w=21 | 0.002 (1.2) | 0.004 (2.7) | 0.007 (1.6) | 0.010 (3.0) | 0.011 (1.4) | 0.013 (2.2) | -0.03 / -0.08 / -0.15 | 0.93 | 991 |
| press_hiturn | revert | neg_spread_lr | w=5 | 0.007 (3.4) | 0.002 (1.8) | 0.010 (2.2) | 0.004 (1.8) | 0.010 (1.2) | 0.009 (1.8) | 0.38 / 0.98 / 0.43 | 0.75 | 989 |
| press_hiturn | propagate | peer_mean_lr | w=5 | 0.000 (0.2) | 0.001 (0.8) | 0.003 (0.8) | 0.005 (1.6) | 0.007 (0.9) | 0.010 (1.6) | -0.07 / -0.16 / -0.07 | 0.75 | 991 |
| press_hiturn | propagate | neg_spread_lr | w=21 | 0.005 (2.4) | 0.004 (3.1) | 0.010 (2.0) | 0.010 (3.7) | 0.007 (0.8) | 0.010 (2.0) | 0.18 / 0.43 / 0.99 | 0.94 | 990 |
| press_hiturn | propagate | peer_mean_lr | w=21 | 0.002 (0.9) | 0.003 (1.9) | 0.007 (1.5) | 0.009 (2.6) | 0.009 (1.2) | 0.011 (1.7) | -0.03 / -0.08 / -0.16 | 0.93 | 991 |
| press_loturn | revert | neg_spread_lr | w=5 | 0.007 (3.4) | 0.003 (2.9) | 0.009 (2.2) | 0.004 (1.7) | 0.009 (1.1) | 0.005 (1.1) | 0.38 / 0.98 / 0.42 | 0.75 | 989 |
| press_loturn | propagate | peer_mean_lr | w=5 | 0.000 (0.3) | 0.001 (0.9) | 0.003 (0.9) | 0.004 (1.4) | 0.003 (0.4) | 0.005 (0.9) | -0.05 / -0.12 / -0.05 | 0.75 | 991 |
| press_loturn | propagate | neg_spread_lr | w=21 | 0.005 (2.2) | 0.002 (1.5) | 0.009 (1.8) | 0.003 (1.2) | 0.007 (0.7) | 0.006 (1.2) | 0.18 / 0.42 / 0.98 | 0.94 | 990 |
| press_loturn | propagate | peer_mean_lr | w=21 | 0.000 (0.1) | 0.002 (1.3) | 0.002 (0.4) | 0.004 (1.5) | 0.005 (0.8) | 0.007 (1.3) | -0.02 / -0.06 / -0.12 | 0.93 | 991 |
| press_conc | revert | neg_spread_lr | w=5 | 0.007 (3.6) | 0.002 (2.3) | 0.010 (2.4) | 0.003 (1.6) | 0.009 (1.3) | 0.006 (1.5) | 0.37 / 0.94 / 0.41 | 0.76 | 989 |
| press_conc | propagate | peer_mean_lr | w=5 | 0.000 (0.3) | 0.001 (1.0) | 0.003 (0.8) | 0.004 (1.7) | 0.005 (0.8) | 0.008 (1.4) | -0.06 / -0.14 / -0.06 | 0.75 | 991 |
| press_conc | propagate | neg_spread_lr | w=21 | 0.005 (2.5) | 0.003 (2.9) | 0.009 (2.1) | 0.007 (3.2) | 0.007 (0.9) | 0.009 (2.1) | 0.17 / 0.41 / 0.95 | 0.94 | 990 |
| press_conc | propagate | peer_mean_lr | w=21 | 0.001 (0.5) | 0.002 (1.8) | 0.004 (1.1) | 0.007 (2.4) | 0.008 (1.2) | 0.009 (1.8) | -0.03 / -0.07 / -0.13 | 0.93 | 991 |
| press_diffuse | revert | neg_spread_lr | w=5 | 0.007 (3.2) | 0.002 (1.6) | 0.009 (2.1) | 0.005 (1.9) | 0.009 (1.2) | 0.010 (1.8) | 0.39 / 0.99 / 0.43 | 0.75 | 989 |
| press_diffuse | propagate | peer_mean_lr | w=5 | 0.000 (0.0) | 0.001 (0.8) | 0.003 (0.6) | 0.004 (1.3) | 0.006 (0.7) | 0.009 (1.3) | -0.07 / -0.15 / -0.07 | 0.75 | 991 |
| press_diffuse | propagate | neg_spread_lr | w=21 | 0.005 (2.3) | 0.003 (2.6) | 0.009 (1.9) | 0.008 (2.7) | 0.006 (0.7) | 0.010 (1.8) | 0.18 / 0.43 / 0.99 | 0.94 | 990 |
| press_diffuse | propagate | peer_mean_lr | w=21 | 0.001 (0.7) | 0.003 (1.9) | 0.005 (1.1) | 0.008 (2.2) | 0.008 (0.9) | 0.010 (1.5) | -0.03 / -0.08 / -0.15 | 0.94 | 991 |
| stakes_block | revert | neg_spread | w=1 | 0.006 (3.7) | 0.002 (1.7) | 0.005 (1.5) | 0.000 (0.0) | 0.005 (0.8) | 0.000 (0.1) | 0.82 / 0.33 / 0.15 | -0.01 | 569 |
| stakes_block | propagate | peer_mean | w=1 | -0.000 (-0.3) | 0.000 (0.3) | 0.000 (0.2) | 0.000 (0.1) | 0.001 (0.3) | 0.001 (0.3) | -0.05 / -0.02 / -0.01 | -0.00 | 570 |
| stakes_block | revert | neg_spread | w=5 | 0.004 (2.3) | 0.000 (0.2) | 0.007 (1.8) | -0.002 (-0.8) | 0.010 (1.4) | 0.002 (0.3) | 0.33 / 0.83 / 0.37 | 0.76 | 569 |
| stakes_block | propagate | peer_mean | w=5 | 0.000 (0.2) | 0.000 (0.0) | 0.002 (0.9) | 0.002 (0.8) | 0.003 (0.6) | 0.003 (0.6) | -0.02 / -0.05 / -0.02 | 0.75 | 570 |
| stakes_block | revert | neg_spread | w=21 | 0.004 (2.1) | 0.000 (0.3) | 0.009 (2.2) | 0.001 (0.3) | 0.009 (1.2) | 0.003 (0.7) | 0.15 / 0.37 / 0.84 | 0.94 | 570 |
| stakes_block | propagate | peer_mean | w=21 | 0.000 (0.3) | 0.000 (0.2) | 0.002 (0.8) | 0.001 (0.5) | 0.004 (0.7) | 0.002 (0.4) | -0.01 / -0.03 / -0.05 | 0.93 | 570 |
| cos_active_k10 | revert | neg_spread_rel | w=1 | 0.008 (4.8) | 0.000 (0.1) | 0.007 (2.1) | 0.001 (0.5) | 0.005 (0.9) | 0.001 (0.3) | 0.86 / 0.35 / 0.16 | -0.01 | 903 |
| cos_active_k10 | propagate | peer_mean_rel | w=1 | 0.000 (0.4) | 0.001 (0.9) | 0.001 (0.4) | 0.002 (1.0) | 0.000 (0.0) | 0.001 (0.3) | -0.07 / -0.03 / -0.01 | -0.01 | 986 |
| cos_active_k10 | revert | neg_spread_rel | w=5 | 0.006 (3.4) | -0.001 (-0.7) | 0.009 (2.4) | 0.001 (0.9) | 0.008 (1.2) | 0.002 (0.4) | 0.35 / 0.87 / 0.39 | 0.76 | 904 |
| cos_active_k10 | propagate | peer_mean_rel | w=5 | 0.000 (0.3) | 0.001 (0.9) | 0.002 (0.8) | 0.004 (2.0) | -0.000 (-0.0) | 0.002 (0.5) | -0.03 / -0.07 / -0.03 | 0.76 | 986 |
| cos_active_k10 | revert | neg_spread_rel | w=21 | 0.004 (2.4) | -0.000 (-0.3) | 0.008 (2.0) | 0.001 (0.4) | 0.007 (0.8) | 0.002 (0.6) | 0.16 / 0.39 / 0.88 | 0.94 | 902 |
| cos_active_k10 | propagate | peer_mean_rel | w=21 | -0.001 (-1.1) | -0.000 (-0.3) | -0.000 (-0.2) | 0.002 (0.8) | 0.002 (0.5) | 0.004 (0.9) | -0.01 / -0.03 / -0.07 | 0.94 | 986 |
| cos_active_k10 | revert | hedged_resid_cum | w=5,beta=126 | 0.005 (2.9) | -0.001 (-0.8) | 0.008 (2.3) | 0.001 (0.6) | 0.007 (1.1) | 0.002 (0.4) | 0.35 / 0.88 / 0.39 | 0.76 | 963 |
| cos_active_k10 | revert | ou_sscore | window=60 | 0.002 (1.6) | -0.001 (-1.7) | 0.003 (1.2) | -0.001 (-0.6) | 0.004 (0.9) | 0.001 (0.3) | 0.14 / 0.30 / 0.38 | 0.90 | 899 |
| holder_active | propagate | holder_ret_rank | w=5 | -0.001 (-0.4) | 0.002 (1.3) | 0.001 (0.3) | 0.006 (1.7) | 0.004 (0.5) | 0.010 (1.5) | -0.18 / -0.45 / -0.21 | 0.73 | 991 |
| holder_active | propagate | holder_ret_rank | w=21 | 0.001 (0.3) | 0.004 (2.3) | 0.004 (0.7) | 0.009 (2.7) | 0.007 (0.8) | 0.012 (1.9) | -0.09 / -0.20 / -0.46 | 0.93 | 991 |
| holder_active | propagate | holder_ret_distress | w=5 | -0.002 (-1.1) | -0.004 (-2.7) | -0.002 (-0.4) | -0.005 (-1.5) | -0.005 (-0.6) | -0.008 (-1.4) | 0.14 / 0.33 / 0.15 | 0.62 | 991 |
| holder_active | propagate | holder_ret_distress | w=21 | -0.002 (-1.2) | -0.004 (-2.9) | -0.003 (-0.8) | -0.007 (-2.2) | -0.007 (-0.8) | -0.008 (-1.3) | 0.06 / 0.15 / 0.33 | 0.82 | 991 |
## Fully evaluated alphas (sorted by gross Sharpe)

Costs are 5 bps a side plus 50 bps a year of borrow. "h" is the smoothing halflife the evaluator picked. Correlations
are between daily net P&L series (`net_best`) in-sample. "Kept" means the alpha is still registered in `rx/own.py`;
removed alphas keep their registry rows.

| alpha | kept | gross (h) | gross h0 | net | turnover | style R² | resid net | max \|corr\| library | max \|corr\| own alphas | corr mom_id_12m / mom_ind_1m / mom_ind_12_1 | net Sharpe by year 2012…2019 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `rx_own_press_peer1_orth` | yes | 1.55 (20) | 1.25 | -0.22 | 0.269 | 0.08 | -0.16 | 0.36 rev_5d.vol | 0.86 press_peer1 | 0.17 / 0.35 / 0.23 | -0.3 -0.7 +0.8 -0.2 -1.5 -1.0 +0.4 +0.6 |
| `rx_own_press_peer21_orth` | yes | 1.40 (20) | 1.67 | **0.85** | 0.063 | 0.04 | 0.85 | 0.39 mom_ind_1m | 0.87 press_peer21 | 0.07 / 0.39 / 0.16 | +1.1 +1.2 +1.6 -0.7 +1.2 +1.0 +1.2 +0.5 |
| `rx_own_press_rel_peer1` | yes | 1.14 (20) | 1.45 | -0.68 | 0.276 | 0.12 | -0.61 | 0.45 rev_5d | 0.83 press_peer1 | 0.15 / 0.27 / 0.17 | -1.0 -0.5 +0.3 -0.3 -1.0 -1.5 -0.4 -1.1 |
| `rx_own_press_hiturn_spread21` | yes (flag: reversal) | 1.10 (2) | 1.12 | 0.34 | 0.136 | 0.39 | 0.19 | **0.96 rev_21d** | 0.97 xs_spread21 (removed); about 0.5 to the kept peer alphas | -0.32 / -0.57 / -0.28 | +1.8 +0.5 -1.4 -0.8 +1.7 +0.1 -0.8 +1.6 |
| `rx_own_press_peer1` | yes | 1.09 (20) | 0.87 | -0.36 | 0.264 | 0.23 | -0.32 | 0.58 rev_1d.vol | 0.86 peer1_orth | 0.28 / 0.47 / 0.31 | -1.1 -0.1 +0.9 -0.2 -2.2 -0.9 +0.2 +0.4 |
| `rx_own_press_spread1_sm` | removed (dup) | 1.08 (10) | 1.05 | 0.12 | 0.197 | 0.55 | -0.14 | **0.98 rev_5d** | 0.92 spread1 | -0.37 / -0.55 / -0.31 | +1.6 +0.6 -1.3 -0.9 +1.2 +0.4 -0.6 +0.5 |
| `rx_own_press_peer21` | yes | 1.08 (20) | 1.01 | 0.62 | 0.062 | 0.15 | 0.59 | 0.57 rev_21d | 0.96 xs_peer21 (removed); 0.87 peer21_orth | 0.28 / **0.56** / 0.32 | +0.0 +1.5 +1.2 +0.3 +0.1 +0.6 +1.3 +0.0 |
| `rx_own_press_xs_peer21` | removed (dup) | 1.07 (20) | 0.94 | 0.60 | 0.062 | 0.14 | 0.59 | 0.54 rev_21d | 0.96 peer21 | 0.27 / 0.53 / 0.30 | +0.1 +1.4 +1.3 +0.6 -0.1 +0.5 +1.2 -0.0 |
| `rx_own_press_spread21` | removed (dup) | 0.88 (5) | 1.09 | 0.32 | 0.100 | 0.39 | 0.33 | **1.00 rev_21d** | 1.00 xs_spread21 | -0.40 / -0.63 / -0.35 | +1.9 +0.4 -1.4 -1.0 +1.7 +0.2 -0.7 +1.6 |
| `rx_own_press_xs_spread21` | removed (dup) | 0.88 (5) | 1.08 | 0.32 | 0.100 | 0.38 | 0.33 | **1.00 rev_21d** | 1.00 spread21 | -0.40 / -0.63 / -0.35 | +1.9 +0.4 -1.5 -1.0 +1.7 +0.2 -0.6 +1.5 |
| `rx_own_press_hiturn_peer21` | removed (dup) | 0.88 (20) | 1.03 | 0.40 | 0.063 | 0.16 | 0.34 | 0.58 rev_21d.vol | 0.92 peer21 | 0.29 / 0.57 / 0.34 | +0.0 +1.9 +0.1 +0.7 -0.1 -0.1 +0.7 +0.2 |
| `rx_own_press_spread1` | removed (dup) | 0.84 (20) | 1.23 | -0.40 | 0.288 | 0.58 | -0.72 | **0.99 rev_1d** | 0.92 spread1_sm | -0.51 / -0.60 / -0.42 | +1.0 -0.2 -1.6 -1.3 +0.7 -0.5 -1.2 +0.3 |
| `rx_own_holder_rank21` | removed (dup) | 0.76 (20) | 0.45 | 0.36 | 0.063 | 0.33 | 0.30 | 0.76 rev_21d | 0.90 peer21 | 0.48 / 0.66 / 0.44 | -1.0 +1.1 +1.2 +0.8 -0.7 +0.5 +1.2 -0.3 |
| `rx_own_holder_distress21` | removed (weak) | 0.42 (20) | 0.13 | -0.07 | 0.059 | 0.27 | -0.26 | 0.63 rev_21d | 0.77 holder_rank21 | 0.28 / 0.52 / 0.23 | -1.2 -0.1 +0.8 +0.2 -0.2 -0.8 +1.3 -0.8 |

Kept: `rx_own_press_peer21_orth`, `rx_own_press_peer1_orth`, `rx_own_press_rel_peer1`, `rx_own_press_peer1`,
`rx_own_press_peer21` and `rx_own_press_hiturn_spread21`. `press_peer21` is kept as the plain, unorthogonalised
reference for `peer21_orth`. `hiturn_spread21` is kept only as the one representative of the spread family. Its
residual IC is real (screen ric5 t = 3.7), but its P&L is 0.96 correlated with `rev_21d`. Expect the combiner to
treat it as reversal.

## What worked, what didn't, and why

**Worked: holder-portfolio propagation (`press`).**
- **The finding.** When the other stocks held by a stock's active 13F holders rise (ownership-weighted), the stock
  tends to rise over the next 1–21 sessions. In-sample t-stats on the residual IC (rt) are ≈3 at 1 day and ≈2.6–3 at
  5 days (21-day peer window). The effect is about the *peer* leg.
- **Hedging kills it.** Spreads hedged against the holder basket with a rolling beta (`hedged_resid_cum`, OU) are
  ≈0, so a beta of 1 is not what matters.
- **Orthogonalising helps.** Cross-sectionally residualising the peer return on the stock's own and SIC2 returns
  raises gross Sharpe (1.08 → 1.40 at 21 days; 1.09 → 1.55 at 1 day) and cuts library correlation from 0.56–0.58 to
  0.36–0.39.
- **Industry momentum is part of the raw signal, not all of it.** Raw `press_peer21` has corr 0.56 with
  `mom_ind_1m` and −0.57 with `rev_21d`. Holders cluster in industries, and the stock's own recent loss relative to
  its holders' book is reversal. The cross-SIC version (peers outside own SIC2) is as strong (screen ric5 t 3.0 vs
  2.6), and the orthogonalised version keeps only 0.39 to `mom_ind_1m`.
- **Active managers matter.**

  | holder class | spread21 ric5 t | peer21 ric5 t |
  |---|---|---|
  | high-turnover | 3.7 | 2.6 |
  | low-turnover | 1.2 | 1.5 |
  | passive (fcap screens) | ≈0 | ≈0 |
  | all filers | flat | flat |

  This fits flow pressure and slow information diffusion through active portfolios.

**Didn't work.**
- **Antón-Polk reversal ("−connected return") on co-holding graphs** (fcap, cosine, common-holder count; dense or
  top-10/25/50; active, passive, turnover- or concentration-split; cross-SIC): none showed it. The 21-day
  connected-return IC is slightly *positive* (ric21 0.003–0.009, t ≤ 1.8). The peer spreads correlate 0.85–1.0 with
  own reversal and their residual IC is mostly t < 2.5. The likely reason: in the top-1000 universe every pair shares
  active holders (density ≈ 0.99), so the "connected portfolio" is close to the market. Antón-Polk's effect comes
  from active mutual funds (not all 13F filers) and a broader cross-section, mostly in 1980–2008.
- **13D/13G shared-blockholder graph:** nothing (all ric t ≤ 0.8). It is sparse, and blocks in large caps are mostly
  passive 13G filings.
- **Hedged residual and OU s-scores** on the cosine and press baskets: ≈0 or slightly negative.
- **Fire-sale distress indicator** (share of holders whose 21-day portfolio return is in the bottom decile): the sign
  is as expected (distressed holders → the stock lags; screen ric1 t −2.9). But it is weak after costs (gross 0.42,
  h0 0.13) and it is 0.77 correlated with the holder-rank version. No reversal of that pressure showed up within
  21 days.
- **Longer windows:** a 63-day peer window is weaker (ric5 t 1.8), and skipping the most recent week hurts (t 1.4).
  The information is recent.

## Ideas not done

- **Holder-level flow (Lou 2012 FIT).** Implied quarterly flows, AUM change minus portfolio return, propagated as
  expected flow-induced trading. Possible with the current cache; needs care with the 45-day lag.
- **Weighting by holder skill or holder conviction.** Position weight relative to the benchmark weight.
- **Excess connectedness à la Antón-Polk.** Regress fcap on size, style and industry similarity and use the
  residual as the edge weight. This is the closest faithful replication. Given the null on raw fcap, I gave it low
  priority.
- **Peer windows 2–10 days with orthogonalisation.** `peer10` was rt5 2.5 raw, and orthogonalising helped a lot
  elsewhere.
- **Combining `peer21_orth` and `peer1_orth`** into one score, and conditioning on holder concentration in the stock.

## Pitfalls and data notes

- **N-PORT starts in 2019-Q4**, so it is useless in-sample; I did not use it.
- **`veyra.links.ownership.holdings_sources` drops the text era.** It stacks the XML and text tables and lets the
  first table (XML) win whole periods. The XML table holds a few dozen late-filer rows for 2004–2013 periods, so a
  rebuild of `own13f` through that function would silently discard almost the whole text era. `_own_build` splits
  the eras by period instead (text ≤ 2013-03-31, XML after). Worth fixing in `links/ownership.py`.
- **The stored `own13f` graph starts 2013-08-16** (first XML quarter), so 2012–mid-2013 of the in-sample window has
  no stored ownership graph.
- **Market caps before about 2010.** Where no XBRL caps exist, `ownership.with_mcap` finds no ratio and every edge is
  dropped (zero edges in 2005–2009 in my first build). `_own_build.with_mcap` falls back to 13F value / 0.7. This
  affects warm-up years only, not the in-sample window.
- **Look-ahead.**
  - Graphs apply from the snapshot session (deadline + 2 sessions), and a graph older than 130 sessions is dropped.
  - Late filers and later amendments are not back-filled.
  - The CUSIP-to-security map uses hindsight (catalog note); holdings and dates do not.
  - Filer classes (active, turnover) use only the current and previous quarter as of the snapshot.
  - In-quarter holder portfolio weights are frozen at the quarter end. This is a staleness, not a look-ahead.
- **Self-inclusion.** `press` / `dense_mean` is leave-one-out. `holder_agg` (rank, distress) includes the stock
  itself in its holders' portfolio returns.
- **Memory.** Each quarter's dense matrix is about 15 MB; only one is cached at a time.
- **Toolkit.** `rx/news.py` (another agent) fails to import with a circular import of `Graph` from
  `veyra.research.relations` while the alpha library loads. My module imports `_own_build` (which imports
  `relations`) lazily inside functions to avoid the same problem.
