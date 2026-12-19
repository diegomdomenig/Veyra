# r2_an79_sr_confirmed_move__dn

As main on down moves only (z[d] <= -2.5).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.04 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.12 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 39% / 64% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.05 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.05 | -0.04 |
| residual Sharpe after momentum and reversal | 0.04 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | -0.04 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 1.10 | 1.73 |
| P&L t-stat, gross, unsmoothed | 0.16 | -0.12 |
| Sharpe, gross, best-net half-life | 0.20 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.32 |
| best-net half-life | 5 | 20 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.20 | **0.04** | 0.14 | 0.13 | 0.04 |
| unsmoothed (h0) | 0.05 | -0.10 | 0.14 | 0.17 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.12 | 0.13 | -0.05 | 0.01 | 0.04 | 0.16 | -0.12 | 0.07 | -0.00 | -0.08 | -0.04 | -0.04 | -0.04 | 0.14 | 0.07 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.05 | -3.92% | 3.91% | 31.0% |
| 2 | -0.43 | 0.18 | -1.91% | 2.45% | 19.5% |
| 5 | -0.29 | 0.20 | -1.17% | 1.72% | 13.7% |
| 10 | -0.31 | 0.11 | -1.06% | 1.20% | 9.5% |
| 20 | -0.32 | 0.04 | -0.93% | 0.81% | 6.4% |
| 40 | -0.41 | -0.07 | -1.00% | 0.57% | 4.5% |
| 60 | -0.51 | -0.19 | -1.16% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.07 | 0.08 | 0.11 | 0.11 | 0.06 | 0.09 | 0.07 | 0.11 | 0.08 | 0.10 | 0.07 | 0.07 | 0.01 | 0.05 | 0.02 | 0.04 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.50 | -1.06 | 0.75 | -0.23 | -0.50 | -1.06 |
| 2013 | -0.10 | 0.67 | 0.11 | -0.75 | -1.74 | 0.67 | 0.11 |
| 2014 | -0.21 | 0.70 | 0.39 | -0.91 | -1.63 | 0.70 | 0.39 |
| 2015 | -0.08 | 0.08 | -0.51 | -0.19 | -1.14 | 0.08 | -0.51 |
| 2016 | 0.43 | 0.04 | -0.41 | 0.39 | -0.34 | 0.04 | -0.41 |
| 2017 | 0.14 | 1.64 | 0.89 | 1.36 | 0.17 | 1.64 | 0.89 |
| 2018 | 0.00 | -0.24 | -0.83 | -0.55 | -1.56 | -0.24 | -0.83 |
| 2019 | 0.08 | -0.13 | -0.69 | 0.29 | -0.63 | -0.13 | -0.69 |
| 2020 | 0.14 | -0.35 | -0.76 | -0.87 | -1.57 | -0.35 | -0.76 |
| 2021 | 0.28 | 0.11 | -0.36 | 1.40 | 0.62 | 0.11 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.20

- Top 1% of name-days: -32% of the gross P&L (39% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.43% against 0.81%).
- Against the market: long side 0.38% a year (Sharpe 0.10), short side 0.41% (Sharpe 0.10; positive = its names lagged the market); long share 48%. Raw: long 8.24%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.19% | -0.10 | 0.15 |
| mid | 46% | 0.37% | 0.15 | 0.33 |
| high | 77% | 0.62% | 0.20 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.604% | 75.0% | 286 |
| BLUE@2013-06-19 | BLUE | 0.158% | 19.6% | 1579 |
| SPWRA@2008-09-30 | SPWR | 0.142% | 17.6% | 2159 |
| TK@2004-01-02 | TK | 0.140% | 17.4% | 1742 |
| RHAT@2004-01-02 |  | -0.135% | -16.7% | 1907 |
| CWEI@2004-01-02 |  | -0.134% | -16.6% | 1177 |
| LBIO@2015-02-26 | IOVA | -0.132% | -16.4% | 897 |
| MNK@2013-07-01 | MNK | -0.129% | -16.0% | 453 |
| MRTX@2013-07-15 | MRTX | 0.124% | 15.4% | 945 |
| ALEC@2019-02-07 | ALEC | -0.122% | -15.2% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.04701 | -92.8% | 4.3603% | 54.2% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.04819 | 51.2% | -2.4697% | -30.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.03388 | -51.9% | 1.7567% | 21.8% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.03783 | -37.2% | 1.4076% | 17.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02915 | -44.4% | 1.2955% | 16.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02048 | -55.0% | 1.1267% | 14.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02322 | -40.7% | 0.9441% | 11.7% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.02469 | 36.2% | 0.8944% | 11.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01149 | 74.6% | -0.8573% | -10.7% |  |
| 2020-07-28 | LRW@2004-01-02 | TBI | 0.03641 | 23.3% | 0.8496% | 10.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -652% of the gross P&L (17% of the absolute contributions); top 10 names: 288%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.07% against 0.23%).
- Against the market: long side -0.43% a year (Sharpe -0.10), short side 0.65% (Sharpe 0.14; positive = its names lagged the market); long share -193%. Raw: long 7.42%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -274% | -0.63% | -0.25 | 0.15 |
| mid | -17% | -0.04% | -0.01 | 0.33 |
| high | 391% | 0.90% | 0.27 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.386% | 167.3% | 84 |
| MRTX@2013-07-15 | MRTX | 0.281% | 121.9% | 226 |
| ATRA@2014-10-16 | ATRA | -0.258% | -111.5% | 244 |
| PRVB@2018-07-24 | PRVB | 0.230% | 99.4% | 126 |
| SPWRA@2008-09-30 | SPWR | 0.186% | 80.5% | 336 |
| TK@2004-01-02 | TK | 0.182% | 78.9% | 129 |
| KOD@2018-10-04 | KOD | -0.177% | -76.5% | 53 |
| FXCM@2010-12-02 | FXCM | -0.163% | -70.6% | 30 |
| LBIO@2015-02-26 | IOVA | -0.160% | -69.2% | 126 |
| ACAD@2004-05-27 | ACAD | 0.156% | 67.6% | 382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.04030 | -92.8% | 3.7387% | 162.0% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.03993 | 51.2% | -2.0466% | -88.7% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.04564 | -40.7% | 1.8560% | 80.4% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.03778 | 45.6% | -1.7238% | -74.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01850 | 74.6% | -1.3800% | -59.8% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.03367 | 35.7% | -1.2024% | -52.1% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.04503 | 26.3% | -1.1837% | -51.3% |  |
| 2020-06-26 | KOD@2018-10-04 | KOD | 0.14423 | -7.3% | -1.0480% | -45.4% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.03974 | -26.3% | 1.0451% | 45.3% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.02973 | 33.0% | -0.9825% | -42.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.02 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **94,677**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
