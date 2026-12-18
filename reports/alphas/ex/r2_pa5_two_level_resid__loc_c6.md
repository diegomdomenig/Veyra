# r2_pa5_two_level_resid__loc_c6

The local leg alone with clusters of about 6 names (tighter themes).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.03 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1875% / 13% / 123% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.71 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -2.30 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.16 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.30 |
| residual Sharpe after momentum and reversal | 0.45 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.20 |
| rank IC x 100 | -0.09 | -0.14 |
| IC t-stat | -1.17 | -1.64 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.79 |
| Sharpe, gross, best-net half-life | -0.10 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.87 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.01 | **0.45** | -0.02 | -0.21 | 0.22 |
| unsmoothed (h0) | -0.03 | 0.49 | -0.03 | -0.23 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.03 | 0.03 | -0.06 | -0.05 | 0.30 | 0.11 | 0.11 | 0.14 | -0.17 | -0.17 | -0.14 | -0.08 | 0.14 | 0.14 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.73 | -0.03 | -7.92% | 7.63% | 60.6% |
| 2 | -2.71 | 0.01 | -4.50% | 4.28% | 33.9% |
| 5 | -2.15 | -0.11 | -3.54% | 3.10% | 24.6% |
| 10 | -1.92 | -0.30 | -3.11% | 2.38% | 18.9% |
| 20 | -1.51 | -0.34 | -2.51% | 1.69% | 13.4% |
| 40 | -1.35 | -0.41 | -2.24% | 1.31% | 10.4% |
| 60 | -0.91 | -0.10 | -1.53% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.07 | -0.07 | -0.07 | -0.04 | -0.03 | -0.07 | -0.07 | -0.11 | -0.04 | -0.00 | 0.05 | 0.04 | 0.06 | 0.03 | -0.02 | -0.08 | -0.10 | -0.13 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.36 | -3.43 | 0.45 | -6.20 | 1.27 | 0.19 |
| 2013 | -0.09 | 1.00 | -2.94 | 0.14 | -7.04 | -0.19 | -1.35 |
| 2014 | -0.30 | -1.06 | -4.66 | -0.26 | -6.29 | -0.75 | -1.89 |
| 2015 | 0.28 | 0.91 | -2.29 | 1.77 | -3.98 | 0.69 | -0.20 |
| 2016 | -0.32 | -1.61 | -4.45 | -1.57 | -6.40 | -0.15 | -1.06 |
| 2017 | 0.12 | 0.88 | -2.45 | 1.22 | -4.64 | 0.55 | -0.26 |
| 2018 | -0.23 | -0.97 | -4.05 | -1.37 | -6.86 | -0.10 | -0.97 |
| 2019 | -0.27 | -0.15 | -3.57 | 0.15 | -5.95 | -0.59 | -1.42 |
| 2020 | -0.08 | 0.30 | -1.20 | -0.18 | -2.72 | 0.37 | -0.14 |
| 2021 | -0.20 | 0.40 | -2.01 | 0.05 | -4.45 | -1.79 | -2.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.01

- Top 1% of name-days: 1875% of the gross P&L (13% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.05% against 0.02%).
- Against the market: long side 0.28% a year (Sharpe 0.24), short side -0.25% (Sharpe -0.22; positive = its names lagged the market); long share 1117%. Raw: long 8.15%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1120% | 0.26% | 0.31 | 0.29 |
| mid | 180% | 0.04% | 0.05 | 0.33 |
| high | -1200% | -0.28% | -0.29 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.052% | 221.6% | 790 |
| TLRY@2018-07-19 | TLRY | 0.036% | 152.4% | 414 |
| ARVN@2018-09-27 | ARVN | -0.032% | -137.7% | 70 |
| EHTH@2006-10-13 | EHTH | 0.032% | 137.6% | 608 |
| IMPV@2011-11-09 | IMPV | 0.031% | 133.9% | 1274 |
| NAV@2004-01-02 | NAV | -0.031% | -130.5% | 1501 |
| AAWW@2006-05-31 | AAWW | -0.031% | -130.4% | 1848 |
| BOOT@2014-10-30 | BOOT | 0.030% | 129.6% | 810 |
| MOH@2004-01-02 | MOH | -0.030% | -126.6% | 2517 |
| OMER@2009-10-08 | OMER | -0.030% | -126.6% | 593 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 230.9% | 0.2667% | 113.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00203 | 121.7% | 0.2472% | 105.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00247 | 95.1% | -0.2352% | -100.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00128 | 170.8% | -0.2183% | -92.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00254 | 85.2% | 0.2168% | 92.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00164 | 130.4% | 0.2139% | 91.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00240 | -86.4% | -0.2070% | -88.1% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1873% | -79.7% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00280 | -62.3% | 0.1741% | 74.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00234 | -73.9% | -0.1731% | -73.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -982% of the gross P&L (12% of the absolute contributions); top 10 names: -240%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.15% against -0.04%).
- Against the market: long side 0.24% a year (Sharpe 0.20), short side -0.28% (Sharpe -0.24; positive = its names lagged the market); long share -507%. Raw: long 8.12%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1424% | 0.61% | 0.73 | 0.29 |
| mid | 812% | -0.35% | -0.38 | 0.33 |
| high | 712% | -0.31% | -0.31 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.059% | -137.2% | 722 |
| SA@2004-04-20 | SA | 0.041% | -96.4% | 1700 |
| SIG@2004-11-16 | SIG | -0.039% | 89.8% | 1149 |
| ERI@2014-09-22 | CZR | 0.037% | -85.0% | 1029 |
| BOOT@2014-10-30 | BOOT | 0.035% | -82.4% | 790 |
| SGMS@2004-01-02 | SGMS | 0.035% | -80.6% | 2309 |
| NAV@2004-01-02 | NAV | -0.034% | 80.2% | 1419 |
| SSYS@2004-01-02 | SSYS | 0.033% | -76.7% | 2155 |
| KSS@2004-01-02 | KSS | -0.032% | 74.5% | 2385 |
| Z@2011-07-20 | Z | -0.032% | 74.2% | 1220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 230.9% | 0.3845% | -89.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00218 | 95.1% | -0.2071% | 48.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00158 | 130.4% | 0.2057% | -47.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00195 | -86.4% | -0.1687% | 39.3% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00185 | 84.2% | 0.1554% | -36.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00221 | 69.2% | 0.1531% | -35.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00175 | 87.0% | -0.1523% | 35.5% |  |
| 2020-05-13 | UNFI@2004-01-02 | UNFI | 0.00326 | 45.6% | 0.1487% | -34.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1477% | 34.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00179 | 78.7% | -0.1409% | 32.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.09 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **11,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
