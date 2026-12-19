# r2_an33_pt_rev_net_of_price__w21

As main over the last 21 sessions.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.16 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 41% / 39% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.84 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 2.75% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 1.82% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 1.21 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 1.04 | 0.96 |
| residual Sharpe after momentum and reversal | 1.16 | 1.32 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 1.28 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.79 | 1.30 |
| P&L t-stat, gross, unsmoothed | 3.41 | 3.10 |
| Sharpe, gross, best-net half-life | 1.10 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 | 1.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.13 | **1.16** | -0.12 | 0.04 | 0.01 |
| unsmoothed (h0) | 1.04 | 1.03 | -0.12 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.12 | 0.01 | -0.01 | 0.02 | -0.01 | -0.21 | -0.06 | -0.08 | -0.11 | 0.04 | 0.11 | 0.07 | 0.08 | -0.03 | 0.07 | 0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 1.04 | 2.39% | 2.84% | 22.5% |
| 2 | 0.71 | 1.13 | 3.40% | 1.81% | 14.4% |
| 5 | 0.76 | 1.13 | 3.30% | 1.37% | 10.9% |
| 10 | 0.64 | 0.97 | 2.50% | 1.05% | 8.3% |
| 20 | 0.79 | 1.08 | 2.73% | 0.76% | 6.0% |
| 40 | 0.85 | 1.10 | 2.75% | 0.59% | 4.7% |
| 60 | 0.52 | 0.80 | 1.45% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.09 | 0.09 | 0.06 | 0.07 | 0.09 | 0.05 | 0.06 | 0.06 | 0.03 | 0.02 | 0.03 | -0.00 | 0.01 | 0.03 | 0.03 | 0.04 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.91 | 1.44 | 1.81 | 1.12 | -0.17 | -0.46 |
| 2013 | 0.16 | 0.44 | -0.39 | 0.56 | -0.56 | -0.29 | -0.81 |
| 2014 | 0.02 | 1.50 | 1.16 | 1.29 | 0.81 | 1.18 | 0.92 |
| 2015 | 0.18 | 1.00 | 0.61 | 0.89 | 0.37 | -0.02 | -0.30 |
| 2016 | 0.02 | 0.94 | 0.56 | 1.03 | 0.51 | 0.48 | 0.23 |
| 2017 | 0.13 | 1.65 | 1.41 | 0.84 | 0.49 | 3.03 | 2.88 |
| 2018 | 0.06 | 0.49 | 0.02 | 0.37 | -0.31 | 2.71 | 2.52 |
| 2019 | 0.07 | 0.49 | -0.09 | 0.77 | -0.06 | 0.49 | 0.14 |
| 2020 | -0.06 | 1.94 | 1.31 | 2.47 | 1.71 | 0.01 | -0.32 |
| 2021 | 0.09 | 0.93 | 0.35 | 0.75 | -0.04 | 1.16 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.13

- Top 1% of name-days: 96% of the gross P&L (41% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 4.99% against 5.45%).
- Against the market: long side 1.98% a year (Sharpe 0.47), short side 3.47% (Sharpe 0.85; positive = its names lagged the market); long share 36%. Raw: long 9.27%, short -3.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.43% | 0.64 | 0.13 |
| mid | 5% | 0.26% | 0.08 | 0.28 |
| high | 69% | 3.76% | 1.15 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.332% | 6.1% | 1743 |
| CLVS@2011-11-16 | CLVS | 0.329% | 6.0% | 1041 |
| SOLR@2008-07-24 |  | 0.300% | 5.5% | 388 |
| NKTR@2004-01-02 | NKTR | 0.273% | 5.0% | 1615 |
| ACOR@2006-02-10 | ACOR | -0.249% | -4.6% | 856 |
| ZONA@2004-01-02 | RPRX | 0.248% | 4.6% | 510 |
| AUXL@2004-07-23 |  | 0.243% | 4.5% | 775 |
| MW@2004-01-02 | TLRD | 0.225% | 4.1% | 716 |
| HDP@2014-12-12 | HDP | 0.224% | 4.1% | 367 |
| FOSL@2004-01-02 | FOSL | 0.212% | 3.9% | 1128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03157 | -92.8% | 2.9284% | 5.4% | yes |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.05666 | 44.9% | 2.5433% | 4.7% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.12139 | 16.2% | 1.9662% | 3.6% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.03981 | -48.7% | 1.9390% | 3.6% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.05689 | -32.2% | 1.8331% | 3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02029 | 87.0% | 1.7654% | 3.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.03224 | 51.2% | -1.6523% | -3.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01862 | 81.6% | -1.5185% | -2.8% |  |
| 2016-11-04 | HDP@2014-12-12 | HDP | 0.06070 | 22.1% | 1.3397% | 2.5% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.04403 | 27.6% | -1.2145% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 71% of the gross P&L (24% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 4.94% against 5.47%).
- Against the market: long side 2.25% a year (Sharpe 0.50), short side 3.22% (Sharpe 0.74; positive = its names lagged the market); long share 41%. Raw: long 9.55%, short -4.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.37% | 0.56 | 0.13 |
| mid | 11% | 0.59% | 0.16 | 0.28 |
| high | 64% | 3.51% | 0.99 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.385% | 7.0% | 182 |
| VRX@2004-01-02 | BHC | 0.322% | 5.9% | 534 |
| MW@2004-01-02 | TLRD | 0.313% | 5.7% | 57 |
| ACOR@2006-02-10 | ACOR | -0.287% | -5.3% | 84 |
| AUXL@2004-07-23 | AUXL | 0.273% | 5.0% | 129 |
| ZONA@2004-01-02 | RPRX | 0.269% | 4.9% | 42 |
| AVII@2004-01-02 | SRPT | 0.249% | 4.6% | 750 |
| ATW@2004-01-02 | ATW | -0.248% | -4.5% | 211 |
| HDP@2014-12-12 | HDP | 0.247% | 4.5% | 42 |
| NKTR@2004-01-02 | NKTR | 0.245% | 4.5% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03503 | -92.8% | 3.2491% | 6.0% | yes |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.05545 | 44.9% | 2.4890% | 4.6% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.07377 | -32.2% | 2.3771% | 4.4% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.04218 | -48.7% | 2.0540% | 3.8% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.11643 | 16.2% | 1.8859% | 3.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.03338 | 51.2% | -1.7107% | -3.1% |  |
| 2016-11-04 | HDP@2014-12-12 | HDP | 0.06824 | 22.1% | 1.5061% | 2.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01634 | 87.0% | 1.4216% | 2.6% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.04786 | 27.6% | -1.3203% | -2.4% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.04310 | 28.7% | -1.2371% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.09 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **91,695**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
