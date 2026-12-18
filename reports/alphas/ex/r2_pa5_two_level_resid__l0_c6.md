# r2_pa5_two_level_resid__l0_c6

__l0 (specific leg alone) with clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.16 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.29 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 1.11% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.00 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.11 | 0.97 |
| residual Sharpe after momentum and reversal | 1.16 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.04 |
| rank IC x 100 | -0.01 | 0.00 |
| IC t-stat | -0.07 | 0.02 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.10 |
| Sharpe, gross, best-net half-life | 0.91 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.25 | **1.16** | -0.12 | 0.47 | 0.56 |
| unsmoothed (h0) | 1.11 | 0.88 | -0.01 | 0.56 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | -0.04 | -0.10 | 0.07 | 0.24 | -0.49 | -0.46 | -0.13 | -0.29 | 0.22 | 0.32 | 0.22 | 0.24 | -0.10 | 0.60 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 1.11 | -5.02% | 7.46% | 59.2% |
| 2 | -0.62 | 1.22 | -1.50% | 4.20% | 33.3% |
| 5 | -0.09 | 1.25 | -0.21% | 3.05% | 24.2% |
| 10 | 0.14 | 1.17 | 0.36% | 2.35% | 18.6% |
| 20 | 0.20 | 0.91 | 0.54% | 1.60% | 12.7% |
| 40 | 0.04 | 0.58 | 0.12% | 1.23% | 9.8% |
| 60 | 0.04 | 0.47 | 0.11% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.05 | -0.01 | -0.01 | -0.02 | 0.02 | 0.07 | 0.10 | 0.05 | 0.06 | 0.04 | 0.02 | 0.00 | -0.00 | 0.03 | -0.07 | -0.18 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.18 | 0.05 | 3.13 | -2.78 | 2.75 | 1.84 |
| 2013 | 0.02 | 0.84 | -1.66 | 1.85 | -5.18 | 0.17 | -0.90 |
| 2014 | -0.11 | 1.94 | -0.17 | 0.57 | -4.56 | 0.69 | -0.39 |
| 2015 | 0.02 | 0.17 | -1.72 | 1.02 | -4.31 | -1.06 | -1.89 |
| 2016 | -0.52 | 2.37 | 0.35 | -0.07 | -5.04 | 2.71 | 1.78 |
| 2017 | 0.43 | 1.58 | -0.92 | 2.54 | -4.24 | 0.82 | -0.30 |
| 2018 | 0.06 | 0.04 | -2.09 | 1.41 | -3.95 | -0.95 | -1.84 |
| 2019 | -0.61 | 0.59 | -1.34 | -1.10 | -6.52 | 0.90 | 0.02 |
| 2020 | 0.25 | 1.78 | 1.21 | 2.05 | 0.76 | 1.54 | 1.20 |
| 2021 | -0.06 | 2.19 | 0.84 | 1.09 | -2.18 | 1.40 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.25

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 3.16% against 3.08%).
- Against the market: long side 1.74% a year (Sharpe 1.18), short side 1.35% (Sharpe 1.05; positive = its names lagged the market); long share 56%. Raw: long 9.61%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.60% | 0.63 | 0.32 |
| mid | 42% | 1.29% | 1.20 | 0.33 |
| high | 39% | 1.19% | 1.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.045% | 1.5% | 1157 |
| GLNG@2004-01-02 | GLNG | 0.042% | 1.3% | 2221 |
| UAUA@2006-02-02 | UAL | 0.035% | 1.1% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.030% | -1.0% | 1333 |
| X@2004-01-02 | X | -0.028% | -0.9% | 2517 |
| PCR@2004-01-02 | TPC | 0.028% | 0.9% | 2457 |
| INSM@2004-01-02 | INSM | 0.028% | 0.9% | 1355 |
| DSW@2005-06-29 | DBI | 0.027% | 0.9% | 1986 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 0.9% | 2162 |
| WLT@2004-01-02 | WLT | -0.026% | -0.8% | 627 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00158 | 130.4% | 0.2056% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00164 | 112.4% | -0.1848% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00241 | 74.6% | 0.1794% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1461% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00130 | 112.2% | -0.1458% | -0.5% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00201 | 71.6% | -0.1441% | -0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1405% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1384% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00143 | 95.1% | -0.1358% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1351% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.11

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.67% against 2.69%).
- Against the market: long side 1.53% a year (Sharpe 1.07), short side 1.17% (Sharpe 0.88; positive = its names lagged the market); long share 57%. Raw: long 9.40%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.65% | 0.67 | 0.31 |
| mid | 35% | 0.93% | 0.83 | 0.33 |
| high | 41% | 1.11% | 1.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.040% | 1.5% | 1067 |
| CWEI@2004-01-02 |  | -0.036% | -1.3% | 1132 |
| GCO@2004-01-02 | GCO | 0.032% | 1.2% | 2164 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.2% | 2111 |
| DB@2004-01-02 | DB | -0.030% | -1.1% | 2333 |
| W@2014-10-02 | W | -0.030% | -1.1% | 1306 |
| WLT@2004-01-02 | WLT | -0.028% | -1.0% | 627 |
| BAS@2005-12-09 | BAS | 0.027% | 1.0% | 1197 |
| BZH@2004-01-02 | BZH | 0.027% | 1.0% | 2159 |
| SGMS@2004-01-02 | SGMS | -0.027% | -1.0% | 2356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2344% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1586% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00147 | 95.1% | -0.1400% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1394% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1230% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1194% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1172% | 0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00136 | -84.5% | 0.1146% | 0.4% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1053% | -0.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00201 | -52.4% | -0.1052% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.05 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **11,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
