# r2_ma31_homebuilt_surprise_index_cyclical__mkt_lab

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: ``__mkt`` with the labour-only index.

Family MA, catalogue idea MA31; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 12.5% |
| cost-model cost a year | 5.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.47.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.33 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.53 | 0.22 |
| residual Sharpe after momentum and reversal | 0.49 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.32 |
| rank IC x 100 | 0.19 | 0.09 |
| IC t-stat | 1.04 | 0.29 |
| P&L t-stat, gross, unsmoothed | 1.56 | 0.69 |
| Sharpe, gross, best-net half-life | 0.48 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.02 |
| best-net half-life | 2 | 5 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.49** | 0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.53 | 0.49 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.03 | -0.07 | 0.04 | 0.02 | 0.10 | 0.03 | -0.02 | 0.03 | 0.00 | -0.06 | -0.03 | -0.04 | -0.04 | 0.03 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.53 | -0.54% | 1.67% | 13.2% |
| 2 | -0.20 | 0.48 | -0.54% | 1.57% | 12.5% |
| 5 | -0.31 | 0.33 | -0.80% | 1.41% | 11.2% |
| 10 | -0.62 | -0.08 | -1.60% | 1.16% | 9.2% |
| 20 | -0.57 | -0.13 | -1.46% | 0.87% | 6.9% |
| 40 | -0.45 | -0.10 | -1.13% | 0.62% | 4.9% |
| 60 | -0.41 | -0.09 | -1.01% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.12 | 0.06 | 0.17 | 0.12 | 0.09 | -0.00 | 0.01 | 0.03 | -0.06 | 0.06 | 0.01 | 0.05 | -0.00 | -0.10 | -0.10 | -0.06 | -0.19 | -0.21 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.20 | 3.20 | 2.51 | 3.20 | 2.51 | 2.81 | 2.12 |
| 2013 | 0.22 | 0.90 | -0.12 | 0.90 | -0.12 | 0.75 | -0.43 |
| 2014 | 0.32 | 0.95 | 0.08 | 0.95 | 0.08 | 1.26 | 0.47 |
| 2015 | 0.05 | 0.11 | -1.20 | 0.11 | -1.20 | 0.36 | -0.77 |
| 2016 | 0.40 | 0.95 | 0.23 | 0.95 | 0.23 | 1.01 | 0.42 |
| 2017 | -0.63 | -1.06 | -1.63 | -1.06 | -1.63 | -1.33 | -1.95 |
| 2018 | 0.66 | 1.32 | 0.27 | 1.32 | 0.27 | -0.11 | -1.10 |
| 2019 | -0.03 | -0.20 | -0.74 | -0.20 | -0.74 | 0.02 | -0.54 |
| 2020 | 0.02 | 0.58 | 0.08 | 0.58 | 0.08 | 1.02 | 0.70 |
| 2021 | -0.34 | -0.79 | -1.19 | -0.79 | -1.19 | -0.74 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.26% against 1.38%).
- Against the market: long side 1.11% a year (Sharpe 0.77), short side 0.27% (Sharpe 0.18; positive = its names lagged the market); long share 80%. Raw: long 8.98%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.60% | 0.54 | 0.31 |
| mid | 23% | 0.31% | 0.28 | 0.33 |
| high | 34% | 0.47% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | 0.043% | 3.1% | 1824 |
| TPX@2004-01-02 | TPX | 0.042% | 3.1% | 2517 |
| GME@2004-01-02 | GME | 0.041% | 2.9% | 2285 |
| CHEF@2011-07-28 | CHEF | 0.038% | 2.7% | 480 |
| MGNX@2013-10-10 | MGNX | 0.035% | 2.6% | 1425 |
| PTCT@2013-06-20 | PTCT | 0.033% | 2.4% | 1509 |
| AVM@2004-01-02 |  | 0.033% | 2.4% | 2244 |
| MTDR@2012-02-02 | MTDR | 0.029% | 2.1% | 1677 |
| OSTK@2004-01-02 | OSTK | 0.028% | 2.0% | 2181 |
| CLF@2004-01-02 | CLF | 0.028% | 2.0% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2182% | 1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00197 | -84.5% | -0.1663% | -1.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1510% | -1.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00214 | -64.1% | 0.1375% | 1.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00157 | -86.4% | 0.1356% | 1.0% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00117 | 112.4% | 0.1313% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1303% | 0.9% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00224 | -54.7% | 0.1228% | 0.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00187 | 65.2% | 0.1217% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00101 | 119.6% | -0.1204% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.11 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **71,591**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
