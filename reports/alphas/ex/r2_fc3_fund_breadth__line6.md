# r2_fc3_fund_breadth__line6

Diagnostic: signal 6 alone as a magnitude (asset turnover change), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.35 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.35 |
| residual Sharpe after momentum and reversal | 0.36 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.33 |
| rank IC x 100 | 0.39 | 0.41 |
| IC t-stat | 4.69 | 4.44 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.07 |
| Sharpe, gross, best-net half-life | 0.47 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.03 |
| best-net half-life | 60 | 40 |
| style R² | 0.35 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.36** | 0.18 | -0.02 | 0.21 |
| unsmoothed (h0) | 0.46 | 0.37 | 0.20 | -0.03 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.16 | -0.01 | -0.00 | -0.01 | -0.04 | 0.39 | 0.03 | 0.04 | 0.16 | -0.14 | -0.16 | -0.05 | -0.04 | 0.42 | 0.35 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.46 | 0.07% | 0.49% | 3.9% |
| 2 | 0.04 | 0.41 | 0.06% | 0.42% | 3.3% |
| 5 | 0.01 | 0.37 | 0.02% | 0.39% | 3.1% |
| 10 | 0.02 | 0.37 | 0.04% | 0.37% | 2.9% |
| 20 | 0.08 | 0.41 | 0.14% | 0.35% | 2.7% |
| 40 | 0.13 | 0.45 | 0.23% | 0.32% | 2.5% |
| 60 | 0.15 | 0.47 | 0.26% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.39 | 0.37 | 0.37 | 0.35 | 0.34 | 0.35 | 0.34 | 0.34 | 0.33 | 0.34 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.33 | 0.33 | 0.32 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 2.00 | 1.59 | 1.71 | 1.19 | 2.00 | 1.59 |
| 2013 | 0.37 | 0.64 | 0.20 | 1.05 | 0.44 | 0.64 | 0.20 |
| 2014 | 0.49 | 1.84 | 1.39 | 1.25 | 0.60 | 1.84 | 1.39 |
| 2015 | 0.66 | 0.86 | 0.53 | 0.86 | 0.42 | 0.86 | 0.53 |
| 2016 | 0.22 | -0.57 | -0.87 | -0.76 | -1.19 | -0.57 | -0.87 |
| 2017 | 0.89 | 1.38 | 1.08 | 2.33 | 1.87 | 1.38 | 1.08 |
| 2018 | 0.16 | 0.28 | -0.10 | -0.40 | -0.94 | 0.28 | -0.10 |
| 2019 | -0.22 | -2.04 | -2.46 | -0.20 | -0.78 | -2.04 | -2.46 |
| 2020 | -0.15 | -1.17 | -1.42 | -1.17 | -1.45 | -1.17 | -1.42 |
| 2021 | 0.76 | 2.16 | 1.92 | 1.73 | 1.38 | 2.16 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 11% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.73% against 0.82%).
- Against the market: long side 0.67% a year (Sharpe 0.44), short side 0.14% (Sharpe 0.11; positive = its names lagged the market); long share 83%. Raw: long 8.54%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.05% | 0.05 | 0.34 |
| mid | 50% | 0.41% | 0.45 | 0.34 |
| high | 44% | 0.36% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.051% | -6.2% | 565 |
| SPWRA@2008-09-30 | SPWR | 0.046% | 5.6% | 2331 |
| CLVS@2011-11-16 | CLVS | -0.045% | -5.5% | 739 |
| NBIX@2004-01-02 | NBIX | -0.044% | -5.4% | 2095 |
| IMGN@2004-01-02 | IMGN | 0.042% | 5.2% | 1298 |
| ITMN@2004-01-02 |  | 0.042% | 5.2% | 600 |
| NVCR@2015-10-02 | NVCR | 0.042% | 5.1% | 1113 |
| NVAX@2004-01-02 | NVAX | 0.039% | 4.7% | 985 |
| RVNC@2014-02-06 | RVNC | -0.038% | -4.7% | 1510 |
| HZNP@2011-07-28 | HZNP | 0.038% | 4.7% | 2016 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00130 | 170.8% | 0.2219% | 2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00123 | 172.2% | 0.2119% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00155 | 130.0% | 0.2011% | 2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 130.4% | 0.1924% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1804% | -2.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00211 | 80.4% | -0.1698% | -2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00183 | 92.5% | 0.1691% | 2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00150 | 112.2% | -0.1680% | -2.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00195 | 85.8% | -0.1669% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00137 | 120.1% | 0.1643% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -70% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.74% against 0.80%).
- Against the market: long side 0.69% a year (Sharpe 0.47), short side 0.11% (Sharpe 0.09; positive = its names lagged the market); long share 86%. Raw: long 8.56%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.23% | 0.26 | 0.33 |
| mid | 32% | 0.25% | 0.29 | 0.34 |
| high | 39% | 0.32% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.049% | 6.1% | 985 |
| TSLA@2010-06-29 | TSLA | 0.046% | 5.7% | 2360 |
| IMGN@2004-01-02 | IMGN | 0.041% | 5.1% | 1298 |
| ITMN@2004-01-02 |  | 0.039% | 4.8% | 536 |
| NVCR@2015-10-02 | NVCR | 0.038% | 4.7% | 1113 |
| ARNA@2004-01-02 | ARNA | -0.037% | -4.6% | 1487 |
| YELL@2004-01-02 | YRCW | -0.036% | -4.5% | 1213 |
| DVN@2004-01-02 | DVN | 0.035% | 4.4% | 2517 |
| RVNC@2014-02-06 | RVNC | -0.035% | -4.3% | 1444 |
| WTW@2004-01-02 | WW | 0.035% | 4.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2767% | 3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00144 | 172.2% | 0.2487% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1818% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 130.4% | 0.1763% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1544% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1542% | -1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00128 | 120.1% | 0.1535% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00113 | 130.0% | 0.1476% | 1.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00145 | 95.1% | -0.1381% | -1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00128 | 103.9% | -0.1331% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.41 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **21,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
