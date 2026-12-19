# r2_pa60_ll_dimson_multilag__short

PA60's shortcut: (beta on 5-session sums - daily beta) x the aggregate's last 3 daily moves, industry + cluster.

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.10 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.19 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 15% / -25% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.28 |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -2.78 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.07 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.29 | -0.49 |
| residual Sharpe after momentum and reversal | 0.10 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | -0.00 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.27 | -0.28 |
| P&L t-stat, gross, unsmoothed | -0.94 | -1.63 |
| Sharpe, gross, best-net half-life | 0.11 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.05 | -1.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.11 | **0.10** | 0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | -0.29 | -0.26 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | 0.03 | -0.02 | 0.02 | -0.02 | 0.20 | 0.05 | 0.10 | 0.07 | -0.11 | -0.17 | -0.10 | -0.15 | 0.09 | 0.07 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.59 | -0.29 | -9.98% | 9.39% | 74.5% |
| 2 | -5.58 | -0.59 | -6.77% | 5.80% | 46.0% |
| 5 | -4.19 | -0.58 | -5.01% | 4.07% | 32.3% |
| 10 | -3.04 | -0.35 | -3.67% | 3.00% | 23.8% |
| 20 | -2.03 | -0.08 | -2.52% | 2.18% | 17.3% |
| 40 | -1.28 | 0.11 | -1.70% | 1.60% | 12.7% |
| 60 | -1.05 | 0.11 | -1.47% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.05 | -0.11 | -0.11 | -0.11 | -0.05 | -0.05 | -0.04 | 0.02 | 0.06 | 0.05 | -0.03 | -0.03 | 0.09 | 0.11 | 0.03 | 0.01 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.60 | 0.09 | -1.62 | -11.58 | 1.51 | 0.27 |
| 2013 | -0.29 | -0.39 | -2.25 | -0.80 | -12.10 | 0.02 | -1.51 |
| 2014 | 0.11 | -0.50 | -1.83 | 1.00 | -9.03 | -0.67 | -1.75 |
| 2015 | 0.12 | 1.33 | 0.30 | 0.80 | -8.06 | 1.20 | 0.38 |
| 2016 | 0.05 | -0.43 | -1.86 | -0.60 | -9.87 | -0.54 | -1.74 |
| 2017 | 0.06 | -0.50 | -2.11 | -1.12 | -10.89 | -0.24 | -1.61 |
| 2018 | 0.19 | 1.02 | -0.66 | 0.56 | -8.05 | 1.14 | -0.29 |
| 2019 | 0.11 | -0.57 | -1.99 | 0.59 | -7.98 | -0.55 | -1.73 |
| 2020 | 0.18 | -0.51 | -1.63 | -0.11 | -5.48 | -0.59 | -1.54 |
| 2021 | -0.31 | 0.04 | -1.42 | -1.82 | -9.27 | -0.09 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.11

- Top 1% of name-days: -73% of the gross P&L (15% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.24% against 0.15%).
- Against the market: long side 0.61% a year (Sharpe 0.62), short side -0.45% (Sharpe -0.47; positive = its names lagged the market); long share 387%. Raw: long 8.47%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.03% | 0.04 | 0.33 |
| mid | -114% | -0.17% | -0.20 | 0.33 |
| high | 192% | 0.29% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.066% | -44.1% | 1820 |
| SM@2004-01-02 | SM | -0.056% | -37.2% | 2173 |
| ANAC@2010-11-24 |  | 0.045% | 29.8% | 435 |
| RUBI@2014-04-02 | MGNI | 0.043% | 28.7% | 679 |
| INSM@2004-01-02 | INSM | 0.042% | 28.3% | 1904 |
| TSLA@2010-06-29 | TSLA | -0.042% | -28.0% | 2492 |
| CVT@2013-08-09 |  | -0.041% | -27.4% | 163 |
| LPSN@2004-01-02 | LPSN | 0.041% | 27.1% | 2517 |
| GBX@2004-01-02 | GBX | -0.039% | -26.0% | 2517 |
| WFR@2004-01-02 | SUNE | 0.037% | 24.4% | 538 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00261 | 295.4% | -0.7704% | -51.4% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00573 | 65.4% | -0.3750% | -25.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00137 | 193.5% | 0.2658% | 17.7% |  |
| 2014-06-18 | INSM@2004-01-02 | INSM | 0.00594 | 42.6% | 0.2532% | 16.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | -0.00468 | -49.8% | 0.2330% | 15.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00335 | 67.1% | 0.2248% | 15.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00152 | 146.0% | 0.2214% | 14.8% |  |
| 2020-03-16 | PARR@2014-07-22 | PARR | -0.00560 | -34.5% | 0.1931% | 12.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00124 | 151.2% | 0.1876% | 12.5% |  |
| 2013-11-08 | WFR@2004-01-02 | SUNE | 0.01030 | 17.6% | 0.1815% | 12.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 106% of the gross P&L (12% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.35% against -0.34%).
- Against the market: long side 0.19% a year (Sharpe 0.23), short side -0.53% (Sharpe -0.63; positive = its names lagged the market); long share -57%. Raw: long 8.08%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | -0.15% | -0.20 | 0.33 |
| mid | 39% | -0.13% | -0.17 | 0.33 |
| high | 17% | -0.06% | -0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XON@2013-08-08 |  | -0.035% | 10.5% | 1203 |
| NVAX@2004-01-02 | NVAX | 0.035% | -10.4% | 632 |
| KPTI@2013-11-06 | KPTI | 0.034% | -10.2% | 1552 |
| UIS@2004-01-02 | UIS | -0.034% | 10.1% | 2517 |
| NUS@2004-01-02 | NUS | 0.031% | -9.2% | 2517 |
| VNDA@2006-04-12 | VNDA | -0.030% | 8.9% | 1916 |
| TTMI@2004-01-02 | TTMI | 0.030% | -8.8% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.029% | -8.7% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.029% | -8.7% | 2508 |
| RDUS@2014-06-06 | RDUS | 0.029% | -8.6% | 1503 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00146 | 151.2% | 0.2210% | -6.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1971% | 5.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00163 | 85.2% | 0.1390% | -4.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00107 | 130.0% | 0.1390% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00079 | 172.2% | -0.1365% | 4.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00143 | 95.1% | 0.1358% | -4.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1351% | -4.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00135 | -92.8% | 0.1252% | -3.7% | yes |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00188 | 66.0% | 0.1244% | -3.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00185 | 64.9% | 0.1201% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.01 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **90,645**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
