# r2_fs78_opinc_reclass_shift__t50

As the main score, event threshold 0.5% of revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 50% / -13% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | 0.01 |
| residual Sharpe after momentum and reversal | 0.21 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.24 |
| rank IC x 100 | 0.08 | 0.25 |
| IC t-stat | 0.41 | 1.32 |
| P&L t-stat, gross, unsmoothed | -0.23 | 0.02 |
| Sharpe, gross, best-net half-life | 0.23 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.21** | 0.05 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.07 | -0.10 | 0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.08 | -0.05 | -0.02 | 0.07 | 0.06 | 0.02 | 0.07 | -0.01 | -0.00 | -0.05 | -0.06 | -0.01 | 0.08 | 0.02 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.07 | -1.05% | 0.50% | 4.0% |
| 2 | -0.19 | -0.03 | -0.81% | 0.43% | 3.4% |
| 5 | -0.20 | -0.05 | -0.85% | 0.40% | 3.2% |
| 10 | -0.14 | 0.01 | -0.60% | 0.39% | 3.1% |
| 20 | -0.07 | 0.08 | -0.30% | 0.38% | 3.0% |
| 40 | 0.02 | 0.17 | 0.10% | 0.35% | 2.8% |
| 60 | 0.08 | 0.23 | 0.31% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.03 | 0.06 | 0.05 | 0.03 | -0.02 | -0.01 | -0.03 | -0.05 | -0.06 | -0.05 | -0.05 | -0.02 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -0.71 | -0.90 | -0.70 | -0.91 | -0.71 | -0.90 |
| 2013 | 0.03 | -0.08 | -0.28 | -0.88 | -1.13 | -0.08 | -0.28 |
| 2014 | 0.26 | 0.39 | 0.23 | 0.19 | -0.01 | 0.39 | 0.23 |
| 2015 | 0.03 | 1.57 | 1.41 | 1.22 | 1.03 | 1.57 | 1.41 |
| 2016 | 0.60 | 0.69 | 0.53 | -0.42 | -0.61 | 0.69 | 0.53 |
| 2017 | -0.51 | 1.21 | 1.07 | 2.15 | 1.97 | 1.21 | 1.07 |
| 2018 | -0.21 | 0.70 | 0.53 | 0.32 | 0.12 | 0.70 | 0.53 |
| 2019 | 1.24 | -0.59 | -0.77 | -0.87 | -1.03 | -0.59 | -0.77 |
| 2020 | -0.08 | 0.16 | 0.04 | -1.12 | -1.26 | 0.16 | 0.04 |
| 2021 | 0.08 | -1.13 | -1.27 | -0.11 | -0.25 | -1.13 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -28% of the gross P&L (50% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.86% against 0.89%).
- Against the market: long side 0.21% a year (Sharpe 0.08), short side 0.67% (Sharpe 0.21; positive = its names lagged the market); long share 24%. Raw: long 7.55%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.23% | -0.09 | 0.30 |
| mid | 76% | 0.68% | 0.24 | 0.35 |
| high | 50% | 0.44% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.547% | 61.2% | 336 |
| BCEI@2011-12-15 |  | -0.418% | -46.8% | 1379 |
| REGI@2012-01-19 | REGI | -0.396% | -44.3% | 2098 |
| DAR@2004-01-02 | DAR | -0.395% | -44.2% | 2477 |
| SGMS@2004-01-02 | SGMS | 0.326% | 36.4% | 2477 |
| TLRY@2018-07-19 | TLRY | -0.279% | -31.2% | 588 |
| ENDP@2004-01-02 | ENDP | 0.268% | 29.9% | 1887 |
| PH@2004-01-02 | PH | 0.246% | 27.5% | 2477 |
| AXK@2004-01-02 | AXDX | -0.244% | -27.3% | 1302 |
| SAM@2004-01-02 | SAM | 0.232% | 26.0% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.02045 | 74.6% | -1.5252% | -17.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03179 | 46.8% | -1.4887% | -16.7% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.03457 | -39.0% | 1.3473% | 15.1% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.03376 | 38.3% | -1.2934% | -14.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.02546 | 48.3% | 1.2298% | 13.8% |  |
| 2020-03-18 | COHU@2004-01-02 | COHU | -0.03725 | -25.5% | 0.9509% | 10.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00514 | 172.2% | -0.8856% | -9.9% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.03242 | -26.6% | 0.8622% | 9.7% |  |
| 2020-04-02 | PE@2014-05-23 | PE | -0.03511 | 24.5% | -0.8603% | -9.6% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02440 | 34.7% | -0.8466% | -9.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 482% of the gross P&L (55% of the absolute contributions); top 10 names: 235%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.33% against -0.31%).
- Against the market: long side -0.16% a year (Sharpe -0.05), short side -0.17% (Sharpe -0.05; positive = its names lagged the market); long share 48%. Raw: long 7.27%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | 0.18% | 0.06 | 0.29 |
| mid | 70% | -0.22% | -0.07 | 0.35 |
| high | 86% | -0.27% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.464% | 147.7% | 2398 |
| EB@2018-09-20 | EB | 0.429% | -136.6% | 531 |
| REGI@2012-01-19 | REGI | -0.381% | 121.1% | 2019 |
| MDR@2004-01-02 | MDR | -0.355% | 113.0% | 1494 |
| SGMS@2004-01-02 | SGMS | 0.300% | -95.3% | 2398 |
| CELH@2017-05-24 | CELH | 0.294% | -93.7% | 256 |
| BCEI@2011-12-15 | BCEI | -0.288% | 91.7% | 1217 |
| LEN@2004-01-02 | LEN | -0.281% | 89.4% | 2398 |
| NBR@2004-01-02 | NBR | 0.268% | -85.2% | 2000 |
| DVN@2004-01-02 | DVN | -0.260% | 82.6% | 1247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.06052 | -35.3% | -2.1374% | 68.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.02135 | 74.6% | -1.5927% | 50.7% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04350 | -33.3% | 1.4469% | -46.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03008 | 46.8% | -1.4085% | 44.9% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02972 | -45.8% | -1.3624% | 43.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03491 | 37.1% | 1.2962% | -41.3% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.03080 | 38.3% | -1.1798% | 37.6% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.04609 | 25.5% | 1.1752% | -37.4% |  |
| 2019-08-01 | CXO@2007-08-03 | CXO | 0.05228 | -22.2% | -1.1619% | 37.0% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.03085 | 37.4% | 1.1550% | -36.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.02 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **38,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
