# r2_fs78_opinc_reclass_shift__mfall

The main score only for event firms whose operating margin fell over the last 252 sessions (first-reported basis); other event names 0.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.09 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.07 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 275% / 56% / -106% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.18 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | 0.03 |
| residual Sharpe after momentum and reversal | 0.09 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.20 |
| rank IC x 100 | -0.04 | 0.25 |
| IC t-stat | -0.22 | 1.32 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.09 |
| Sharpe, gross, best-net half-life | 0.07 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.05 |
| best-net half-life | 20 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.07 | **0.09** | -0.04 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.02 | 0.04 | -0.05 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | -0.02 | -0.01 | 0.01 | -0.04 | -0.05 | -0.02 | -0.02 | -0.02 | 0.00 | 0.02 | -0.01 | 0.05 | -0.04 | 0.01 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.02 | -0.71% | 0.60% | 4.8% |
| 2 | -0.19 | -0.01 | -0.72% | 0.47% | 3.7% |
| 5 | -0.17 | -0.01 | -0.66% | 0.41% | 3.3% |
| 10 | -0.19 | -0.03 | -0.73% | 0.40% | 3.1% |
| 20 | -0.08 | 0.07 | -0.31% | 0.38% | 3.0% |
| 40 | -0.16 | -0.01 | -0.62% | 0.36% | 2.8% |
| 60 | -0.10 | 0.06 | -0.35% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.07 | -0.09 | -0.11 | -0.12 | -0.17 | -0.22 | -0.17 | -0.12 | -0.12 | -0.11 | -0.11 | -0.08 | -0.17 | -0.16 | -0.18 | -0.16 | -0.19 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 5.23 | 0.80 | 0.71 | 0.99 | 0.86 | 0.80 | 0.71 |
| 2013 | -0.52 | -0.26 | -0.47 | -0.55 | -0.84 | -0.26 | -0.47 |
| 2014 | -1.10 | 0.73 | 0.52 | 0.72 | 0.42 | 0.73 | 0.52 |
| 2015 | 0.23 | 0.28 | 0.07 | 0.46 | 0.20 | 0.28 | 0.07 |
| 2016 | 0.86 | 0.86 | 0.71 | 0.41 | 0.21 | 0.86 | 0.71 |
| 2017 | -1.02 | 2.49 | 2.31 | 2.09 | 1.80 | 2.49 | 2.31 |
| 2018 | 0.33 | -0.89 | -1.12 | -0.32 | -0.63 | -0.89 | -1.12 |
| 2019 | 0.92 | -1.71 | -1.85 | -0.36 | -0.62 | -1.71 | -1.85 |
| 2020 | 0.18 | -0.43 | -0.56 | -0.60 | -0.74 | -0.43 | -0.56 |
| 2021 | -0.74 | 0.01 | -0.13 | -1.15 | -1.27 | 0.01 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.07

- Top 1% of name-days: 275% of the gross P&L (56% of the absolute contributions); top 10 names: -106%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.26% against 0.29%).
- Against the market: long side 1.38% a year (Sharpe 0.44), short side -1.09% (Sharpe -0.32; positive = its names lagged the market); long share 476%. Raw: long 8.19%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 198% | 0.57% | 0.20 | 0.29 |
| mid | -98% | -0.28% | -0.11 | 0.29 |
| high | -0% | -0.00% | -0.00 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.500% | 173.9% | 464 |
| NBR@2004-01-02 | NBR | 0.441% | 153.3% | 1748 |
| EGHT@2004-01-02 | EGHT | -0.373% | -129.7% | 2132 |
| JOYG@2004-01-02 |  | -0.329% | -114.4% | 1102 |
| JBLU@2004-01-02 | JBLU | 0.305% | 106.0% | 2158 |
| REGI@2012-01-19 | REGI | -0.298% | -103.8% | 1994 |
| PE@2014-05-23 |  | -0.279% | -97.1% | 1416 |
| COH@2004-01-02 | TPR | -0.264% | -91.7% | 2175 |
| HHCw@2010-11-05 | HHC | -0.236% | -82.1% | 2175 |
| IILG@2008-08-21 |  | 0.229% | 79.7% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.05215 | 38.3% | -1.9976% | -69.6% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.04427 | 34.7% | -1.5360% | -53.5% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.04189 | -35.3% | -1.4793% | -51.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03117 | 46.8% | -1.4596% | -50.8% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | -0.05133 | 26.9% | -1.3819% | -48.1% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.04060 | 32.2% | 1.3079% | 45.6% |  |
| 2020-11-09 | FANG@2012-10-12 | FANG | -0.03634 | 31.0% | -1.1252% | -39.2% |  |
| 2020-03-18 | AQUA@2017-11-02 | AQUA | 0.03834 | -28.9% | -1.1078% | -38.6% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.03223 | 33.2% | -1.0687% | -37.2% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02415 | -42.6% | 1.0287% | 35.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 488% of the gross P&L (58% of the absolute contributions); top 10 names: -175%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.09%).
- Against the market: long side 0.28% a year (Sharpe 0.09), short side -0.18% (Sharpe -0.05; positive = its names lagged the market); long share 287%. Raw: long 6.09%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 760% | 0.69% | 0.25 | 0.27 |
| mid | -801% | -0.73% | -0.29 | 0.26 |
| high | 141% | 0.13% | 0.06 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBR@2004-01-02 | NBR | 0.692% | 758.2% | 1619 |
| EGHT@2004-01-02 | EGHT | -0.448% | -491.2% | 1986 |
| EB@2018-09-20 | EB | 0.392% | 429.6% | 338 |
| JOYG@2004-01-02 |  | -0.319% | -349.3% | 1053 |
| DVN@2004-01-02 | DVN | -0.268% | -293.8% | 1989 |
| RATE@2011-06-17 |  | 0.265% | 290.8% | 1203 |
| HHCw@2010-11-05 | HHC | -0.247% | -270.3% | 1989 |
| COH@2004-01-02 | TPR | -0.241% | -264.2% | 1989 |
| JBLU@2004-01-02 | JBLU | 0.221% | 242.7% | 1989 |
| CBIZ@2004-01-02 | CBZ | -0.208% | -227.4% | 1989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EB@2018-09-20 | EB | 0.05115 | 32.2% | 1.6477% | 180.8% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.04637 | -35.3% | -1.6377% | -179.7% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.04699 | 34.7% | -1.6303% | -178.8% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03151 | -45.8% | -1.4448% | -158.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02967 | -44.6% | 1.3245% | 145.3% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.03345 | 36.0% | 1.2028% | 131.9% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.02983 | -39.0% | 1.1627% | 127.5% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.03090 | 37.4% | 1.1571% | 126.9% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02656 | -42.6% | 1.1310% | 124.1% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.02792 | -37.3% | 1.0416% | 114.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.02 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **39,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
