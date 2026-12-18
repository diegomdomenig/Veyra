# r2_nw1_nonews_reversal__small_z1

Main, small half and |z| >= 1 (the catalogue's expected best).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.65 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.05 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 17% / -3% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 12.4% |
| cost-model cost a year | 8.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 0.89% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.78 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.45 | 0.23 |
| residual Sharpe after momentum and reversal | 0.65 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.84 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.77 | -0.22 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.74 |
| Sharpe, gross, best-net half-life | 0.76 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.11 |
| best-net half-life | 40 | 20 |
| style R² | 0.42 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.98 | **0.65** | -0.05 | 0.60 | 0.50 |
| unsmoothed (h0) | 0.45 | 0.11 | 0.07 | 0.63 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.25 | 0.05 | -0.10 | 0.05 | 0.22 | -0.31 | -0.48 | -0.04 | -0.27 | 0.15 | 0.21 | 0.15 | 0.13 | 0.02 | 0.42 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.73 | 0.45 | -21.06% | 23.36% | 185.4% |
| 2 | -1.35 | 0.85 | -5.14% | 8.13% | 64.6% |
| 5 | -0.45 | 0.94 | -1.51% | 4.47% | 35.5% |
| 10 | -0.01 | 0.98 | -0.03% | 2.93% | 23.3% |
| 20 | 0.19 | 0.92 | 0.58% | 2.05% | 16.2% |
| 40 | 0.19 | 0.76 | 0.59% | 1.57% | 12.4% |
| 60 | 0.14 | 0.65 | 0.45% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.00 | 0.06 | -0.02 | -0.04 | 0.04 | 0.00 | 0.04 | -0.12 | -0.03 | -0.04 | 0.10 | 0.12 | -0.01 | 0.00 | 0.06 | 0.03 | 0.02 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.95 | 1.33 | 2.30 | -3.46 | 2.69 | 1.81 |
| 2013 | -0.07 | 0.04 | -1.76 | 0.41 | -6.00 | 0.01 | -0.89 |
| 2014 | -0.45 | -0.18 | -1.38 | -1.13 | -6.45 | -0.24 | -0.85 |
| 2015 | -0.04 | 1.08 | -0.03 | 0.86 | -3.73 | -0.06 | -0.60 |
| 2016 | -0.05 | -0.33 | -1.57 | 0.14 | -4.58 | 0.01 | -0.73 |
| 2017 | 0.14 | 1.60 | 0.25 | 1.37 | -3.68 | 1.52 | 0.79 |
| 2018 | 0.21 | 0.94 | -0.41 | 2.63 | -2.26 | 0.34 | -0.38 |
| 2019 | -0.24 | 0.20 | -1.03 | -1.38 | -5.47 | 1.19 | 0.61 |
| 2020 | 0.07 | 1.93 | 1.44 | 0.13 | -2.32 | 1.40 | 1.07 |
| 2021 | -0.28 | 1.31 | 0.39 | 0.33 | -3.22 | 0.97 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.98

- Top 1% of name-days: 85% of the gross P&L (17% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.18% against 3.15%).
- Against the market: long side 1.91% a year (Sharpe 0.64), short side 1.27% (Sharpe 0.52; positive = its names lagged the market); long share 60%. Raw: long 9.77%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.43% | 0.63 | 0.65 |
| mid | 55% | 1.74% | 1.02 | 0.32 |
| high | -1% | -0.02% | -0.05 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.132% | 4.2% | 609 |
| ICPT@2012-10-11 | ICPT | -0.093% | -3.0% | 2010 |
| WVE@2015-11-11 | WVE | 0.082% | 2.6% | 632 |
| PBYI@2012-10-19 | PBYI | -0.074% | -2.4% | 1884 |
| CWEI@2004-01-02 |  | -0.069% | -2.2% | 1340 |
| SCHN@2004-01-02 | SCHN | -0.068% | -2.2% | 2517 |
| AMKR@2004-01-02 | AMKR | -0.067% | -2.1% | 1897 |
| INSM@2004-01-02 | INSM | 0.067% | 2.1% | 2033 |
| MCRB@2015-06-26 | MCRB | 0.064% | 2.0% | 644 |
| ARVN@2018-09-27 | ARVN | -0.061% | -1.9% | 509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.01038 | 110.5% | 1.1467% | 3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00264 | 281.1% | -0.7407% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00358 | 171.6% | 0.6142% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00197 | 230.9% | -0.4560% | -1.4% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | 0.02089 | 20.1% | 0.4190% | 1.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00528 | -75.9% | 0.4007% | 1.3% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.01673 | 23.1% | -0.3866% | -1.2% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00613 | -61.8% | 0.3789% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00250 | 145.0% | 0.3631% | 1.2% |  |
| 2017-02-02 | EGOV@2004-01-02 | EGOV | 0.03955 | -9.0% | -0.3543% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 33% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.15% against 2.54%).
- Against the market: long side 1.60% a year (Sharpe 0.36), short side 0.95% (Sharpe 0.23; positive = its names lagged the market); long share 63%. Raw: long 9.48%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.53% | 0.36 | 0.68 |
| mid | 38% | 0.97% | 0.30 | 0.30 |
| high | 2% | 0.05% | 0.05 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.255% | 10.0% | 240 |
| BAS@2005-12-09 | BAS | 0.213% | 8.4% | 257 |
| CWEI@2004-01-02 | CWEI | -0.197% | -7.8% | 266 |
| HAYN@2007-03-20 | HAYN | -0.162% | -6.4% | 482 |
| IBTX@2013-04-03 | IBTX | -0.155% | -6.1% | 187 |
| OYOG@2004-01-02 | GEOS | -0.154% | -6.1% | 274 |
| QDEL@2004-01-02 | QDEL | -0.143% | -5.6% | 390 |
| MBI@2004-01-02 | MBI | -0.141% | -5.6% | 411 |
| WATT@2014-03-28 | WATT | 0.136% | 5.4% | 83 |
| GHQ@2008-03-20 | IRDM | 0.136% | 5.4% | 387 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.01347 | 193.5% | 2.6055% | 10.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.02180 | 84.4% | 1.8388% | 7.2% |  |
| 2020-05-27 | GBX@2004-01-02 | GBX | -0.11457 | 10.2% | -1.1636% | -4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00392 | 281.1% | -1.1007% | -4.3% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.02229 | -46.8% | -1.0438% | -4.1% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.01630 | -60.4% | 0.9839% | 3.9% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.01465 | -65.9% | -0.9649% | -3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00557 | 168.1% | 0.9370% | 3.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.01327 | 69.6% | -0.9244% | -3.6% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01549 | 58.7% | 0.9083% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.09 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **15,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
