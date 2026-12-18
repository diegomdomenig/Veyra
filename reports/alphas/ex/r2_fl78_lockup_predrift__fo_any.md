# r2_fl78_lockup_predrift__fo_any

FL78 follow-on lock-up (adapted to members): -1 on the 10 sessions before X' = the offering's known date + 60 or 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN; either window.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.01 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.12 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 624% / 40% / 167% |
| rank IC (1 session ahead), mean | -0.0066 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -3.35 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0042 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.12 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.55 | -0.45 |
| residual Sharpe after momentum and reversal | -0.01 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.04 |
| rank IC x 100 | -0.66 | -0.34 |
| IC t-stat | -3.35 | -2.05 |
| P&L t-stat, gross, unsmoothed | -1.71 | -1.44 |
| Sharpe, gross, best-net half-life | -0.19 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.17 | **-0.01** | -0.32 | -0.02 | 0.14 |
| unsmoothed (h0) | -0.55 | -0.49 | -0.29 | 0.04 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.32 | 0.07 | -0.01 | -0.21 | -0.47 | 0.08 | -0.25 | 0.02 | 0.21 | 0.25 | 0.36 | 0.24 | -0.18 | 0.35 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | -0.55 | -6.10% | 3.19% | 25.3% |
| 2 | -0.78 | -0.25 | -3.43% | 2.07% | 16.4% |
| 5 | -0.58 | -0.17 | -2.32% | 1.38% | 11.0% |
| 10 | -0.51 | -0.19 | -1.94% | 0.95% | 7.6% |
| 20 | -0.48 | -0.23 | -1.76% | 0.68% | 5.4% |
| 40 | -0.44 | -0.21 | -1.54% | 0.54% | 4.3% |
| 60 | -0.40 | -0.19 | -1.40% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.66 | -0.73 | -0.70 | -0.62 | -0.60 | -0.61 | -0.74 | -0.67 | -0.65 | -0.65 | -0.66 | -0.55 | -0.56 | -0.51 | -0.52 | -0.53 | -0.52 | -0.54 | -0.53 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.14 | -0.34 | -0.74 | -0.87 | -1.52 | -0.44 | -0.66 |
| 2013 | -0.50 | -0.12 | -0.69 | 0.55 | -0.48 | 0.08 | -0.21 |
| 2014 | -1.51 | -0.39 | -0.93 | -1.03 | -1.88 | -0.70 | -0.97 |
| 2015 | -0.36 | 0.00 | -0.40 | 0.80 | 0.09 | -0.57 | -0.78 |
| 2016 | 0.13 | 0.55 | 0.11 | -0.28 | -1.03 | 1.31 | 1.05 |
| 2017 | -0.58 | 0.25 | -0.19 | -0.22 | -1.08 | -0.16 | -0.41 |
| 2018 | -0.60 | 0.84 | 0.43 | 0.01 | -0.68 | 0.66 | 0.43 |
| 2019 | 0.26 | -0.99 | -1.40 | -1.14 | -1.78 | -0.70 | -0.93 |
| 2020 | -0.36 | -1.33 | -1.63 | -2.07 | -2.64 | -1.41 | -1.58 |
| 2021 | -1.96 | 0.24 | -0.11 | -0.49 | -1.10 | 0.71 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.17

- Top 1% of name-days: 624% of the gross P&L (40% of the absolute contributions); top 10 names: 167%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.46% against -0.68%).
- Against the market: long side -0.77% a year (Sharpe -0.33), short side 0.09% (Sharpe 0.02; positive = its names lagged the market); long share 113%. Raw: long 7.09%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -117% | 0.80% | 0.36 | 0.27 |
| mid | 104% | -0.71% | -0.26 | 0.38 |
| high | 113% | -0.77% | -0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IDIX@2004-07-22 |  | -0.271% | 39.8% | 229 |
| NVAX@2004-01-02 | NVAX | -0.197% | 29.0% | 985 |
| FANG@2012-10-12 | FANG | -0.182% | 26.7% | 2078 |
| CODX@2017-07-12 | CODX | -0.172% | 25.3% | 442 |
| EPZM@2013-05-31 | EPZM | -0.172% | 25.2% | 1784 |
| HTI@2004-11-01 | HALO | 0.170% | -25.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.166% | 24.4% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.142% | 20.9% | 2245 |
| BHVN@2017-05-04 | BHVN | -0.140% | 20.6% | 925 |
| EXEL@2004-01-02 | EXEL | 0.137% | -20.1% | 1659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.03974 | 37.0% | -1.4711% | 21.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.01208 | 101.1% | -1.2208% | 17.9% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.03537 | 34.5% | -1.2189% | 17.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.01371 | 86.9% | -1.1910% | 17.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01433 | 81.6% | -1.1689% | 17.2% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | -0.04091 | 24.2% | -0.9910% | 14.6% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.01473 | 55.4% | -0.8155% | 12.0% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | -0.01575 | -45.8% | 0.7220% | -10.6% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.01813 | -39.4% | 0.7135% | -10.5% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | -0.01604 | 43.7% | -0.7005% | 10.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 271% of the gross P&L (49% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -2.06% against -2.67%).
- Against the market: long side -0.13% a year (Sharpe -0.05), short side -2.54% (Sharpe -0.44; positive = its names lagged the market); long share 5%. Raw: long 7.74%, short -10.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.11% | -0.04 | 0.27 |
| mid | 55% | -1.46% | -0.44 | 0.38 |
| high | 41% | -1.10% | -0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XON@2013-08-08 |  | -0.315% | 11.8% | 1343 |
| RARX@2016-10-26 |  | -0.302% | 11.3% | 274 |
| BHVN@2017-05-04 | BHVN | -0.292% | 11.0% | 925 |
| GME@2004-01-02 | GME | -0.278% | 10.4% | 2285 |
| HNR@2004-01-02 | HNR | -0.231% | 8.7% | 311 |
| CODX@2017-07-12 | CODX | -0.209% | 7.9% | 442 |
| CVM@2004-01-02 | CVM | -0.204% | 7.7% | 588 |
| NVAX@2004-01-02 | NVAX | -0.200% | 7.5% | 985 |
| ENPH@2012-03-30 | ENPH | 0.194% | -7.3% | 989 |
| MCP@2010-07-29 | MCP | 0.191% | -7.2% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.02983 | 101.1% | -3.0160% | 11.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.02935 | 86.9% | -2.5504% | 9.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.02329 | 81.6% | -1.8995% | 7.1% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.05430 | 34.5% | -1.8712% | 7.0% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.03616 | 37.0% | -1.3388% | 5.0% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | -0.04975 | 24.2% | -1.2051% | 4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00864 | 134.8% | -1.1644% | 4.4% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | -0.04611 | 24.8% | -1.1436% | 4.3% |  |
| 2016-03-17 | OAS@2010-06-17 | OAS | -0.11280 | 10.1% | -1.1430% | 4.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.01627 | 61.9% | -1.0073% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.63 | -0.60 | -0.79 |

## Trials

Trials in this window, every evaluation counted: **69,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
