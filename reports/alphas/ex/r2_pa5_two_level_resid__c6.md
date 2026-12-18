# r2_pa5_two_level_resid__c6

PA5 (lambda 0.5) with clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.22 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.34 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.80% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.05 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.20 | 1.01 |
| residual Sharpe after momentum and reversal | 1.22 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.07 |
| rank IC x 100 | -0.05 | -0.06 |
| IC t-stat | -0.48 | -0.54 |
| P&L t-stat, gross, unsmoothed | 2.65 | 2.23 |
| Sharpe, gross, best-net half-life | 0.87 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.30 | **1.22** | -0.10 | 0.34 | 0.47 |
| unsmoothed (h0) | 1.20 | 0.98 | -0.02 | 0.41 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | -0.03 | -0.08 | 0.06 | 0.23 | -0.47 | -0.43 | -0.12 | -0.26 | 0.20 | 0.31 | 0.19 | 0.24 | -0.08 | 0.53 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.79 | 1.20 | -5.40% | 7.48% | 59.3% |
| 2 | -0.99 | 1.29 | -1.93% | 4.21% | 33.4% |
| 5 | -0.37 | 1.30 | -0.73% | 3.05% | 24.2% |
| 10 | -0.08 | 1.20 | -0.17% | 2.35% | 18.6% |
| 20 | -0.01 | 0.87 | -0.03% | 1.60% | 12.7% |
| 40 | -0.15 | 0.52 | -0.34% | 1.23% | 9.8% |
| 60 | -0.10 | 0.43 | -0.25% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.02 | 0.01 | -0.04 | -0.04 | -0.04 | -0.01 | 0.03 | 0.04 | 0.03 | 0.05 | 0.04 | 0.03 | 0.04 | 0.01 | 0.01 | -0.10 | -0.20 | -0.17 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.42 | -0.03 | 3.37 | -3.51 | 2.83 | 1.77 |
| 2013 | -0.00 | 1.08 | -1.72 | 1.95 | -5.76 | -0.01 | -1.25 |
| 2014 | -0.22 | 1.38 | -1.20 | 0.24 | -5.98 | 0.39 | -0.90 |
| 2015 | 0.05 | 0.26 | -1.98 | 1.48 | -4.70 | -0.84 | -1.86 |
| 2016 | -0.58 | 1.89 | -0.45 | -0.78 | -6.98 | 2.29 | 1.23 |
| 2017 | 0.39 | 1.55 | -1.34 | 2.78 | -4.56 | 0.66 | -0.67 |
| 2018 | -0.03 | -0.26 | -2.75 | 0.85 | -5.29 | -1.01 | -2.13 |
| 2019 | -0.58 | 0.43 | -1.70 | -0.63 | -6.79 | 0.70 | -0.33 |
| 2020 | 0.19 | 2.13 | 1.38 | 2.26 | 0.56 | 1.83 | 1.39 |
| 2021 | -0.12 | 2.37 | 0.67 | 1.27 | -2.78 | 0.88 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.30

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.61% against 2.58%).
- Against the market: long side 1.53% a year (Sharpe 1.22), short side 1.05% (Sharpe 0.98; positive = its names lagged the market); long share 59%. Raw: long 9.40%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.65% | 0.74 | 0.32 |
| mid | 40% | 1.02% | 1.13 | 0.33 |
| high | 35% | 0.90% | 0.97 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.050% | 1.9% | 1157 |
| UAUA@2006-02-02 | UAL | 0.034% | 1.3% | 2517 |
| PCR@2004-01-02 | TPC | 0.033% | 1.3% | 2457 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.3% | 2221 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.2% | 2162 |
| ECPG@2004-01-02 | ECPG | 0.030% | 1.2% | 2237 |
| WLT@2004-01-02 | WLT | -0.028% | -1.1% | 627 |
| PBF@2012-12-13 | PBF | 0.026% | 1.0% | 1765 |
| SPLK@2012-04-19 | SPLK | 0.026% | 1.0% | 1761 |
| DRNA@2014-01-30 | DRNA | -0.025% | -1.0% | 458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00180 | 130.4% | 0.2345% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00168 | 112.4% | -0.1886% | -0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00210 | 74.6% | 0.1570% | 0.6% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00252 | 53.0% | 0.1335% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1315% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1290% | -0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00107 | 120.1% | -0.1283% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1263% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00128 | 95.1% | -0.1220% | -0.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00161 | 70.5% | -0.1138% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.20

- Top 1% of name-days: 77% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.25% against 2.32%).
- Against the market: long side 1.36% a year (Sharpe 1.14), short side 0.96% (Sharpe 0.85; positive = its names lagged the market); long share 59%. Raw: long 9.24%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.83% | 0.97 | 0.31 |
| mid | 26% | 0.61% | 0.63 | 0.33 |
| high | 38% | 0.88% | 1.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.050% | 2.2% | 1067 |
| GCO@2004-01-02 | GCO | 0.035% | 1.5% | 2164 |
| GLNG@2004-01-02 | GLNG | 0.034% | 1.5% | 2111 |
| CWEI@2004-01-02 |  | -0.034% | -1.5% | 1132 |
| BZH@2004-01-02 | BZH | 0.031% | 1.3% | 2159 |
| WLT@2004-01-02 | WLT | -0.030% | -1.3% | 627 |
| DB@2004-01-02 | DB | -0.029% | -1.2% | 2333 |
| UAUA@2006-02-02 | UAL | 0.028% | 1.2% | 2517 |
| LRN@2007-12-13 | LRN | -0.027% | -1.2% | 2193 |
| WATT@2014-03-28 | WATT | 0.027% | 1.2% | 345 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 230.9% | 0.2751% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1555% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1490% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00156 | 95.1% | -0.1482% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1227% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1169% | 0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00129 | -84.5% | 0.1095% | 0.5% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00103 | 99.8% | 0.1024% | 0.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00127 | 78.7% | -0.1000% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00088 | 112.4% | -0.0993% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **12,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
