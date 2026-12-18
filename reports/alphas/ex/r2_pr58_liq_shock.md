# r2_pr58_liq_shock

LIQU: minus the 21-session Amihud ratio standardised against the 12 blocks before.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 14% / 23% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.76% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.41 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.26 | 0.26 |
| residual Sharpe after momentum and reversal | 0.47 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.41 |
| rank IC x 100 | 0.43 | 0.56 |
| IC t-stat | 2.95 | 3.15 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.85 |
| Sharpe, gross, best-net half-life | 0.50 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.47** | 0.79 | -0.03 | 0.86 |
| unsmoothed (h0) | 0.26 | 0.13 | 0.55 | -0.13 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | 0.22 | 0.02 | -0.05 | 0.10 | 0.85 | 0.02 | 0.38 | 0.23 | -0.38 | -0.39 | -0.33 | -0.32 | 0.31 | 0.85 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.26 | -1.53% | 2.08% | 16.5% |
| 2 | -0.08 | 0.33 | -0.27% | 1.05% | 8.3% |
| 5 | 0.06 | 0.38 | 0.20% | 0.79% | 6.2% |
| 10 | 0.18 | 0.44 | 0.60% | 0.63% | 5.0% |
| 20 | 0.27 | 0.48 | 0.95% | 0.50% | 4.0% |
| 40 | 0.31 | 0.49 | 1.16% | 0.42% | 3.3% |
| 60 | 0.33 | 0.50 | 1.28% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.45 | 0.45 | 0.47 | 0.48 | 0.48 | 0.47 | 0.48 | 0.50 | 0.50 | 0.52 | 0.52 | 0.54 | 0.54 | 0.55 | 0.55 | 0.56 | 0.56 | 0.57 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.13 | -0.09 | -0.11 | -1.09 | 0.13 | -0.09 |
| 2013 | 0.15 | 0.68 | 0.38 | -0.22 | -1.89 | 0.68 | 0.38 |
| 2014 | 0.70 | 0.83 | 0.51 | 1.22 | -0.22 | 0.83 | 0.51 |
| 2015 | 1.12 | 1.42 | 1.27 | 1.12 | 0.41 | 1.42 | 1.27 |
| 2016 | -0.37 | -1.48 | -1.65 | -1.49 | -2.38 | -1.48 | -1.65 |
| 2017 | 0.25 | 1.35 | 1.11 | 0.95 | -0.30 | 1.35 | 1.11 |
| 2018 | 0.38 | 0.53 | 0.33 | 0.36 | -0.78 | 0.53 | 0.33 |
| 2019 | -0.14 | -0.13 | -0.27 | -0.68 | -1.35 | -0.13 | -0.27 |
| 2020 | 0.99 | 0.88 | 0.78 | 0.41 | 0.06 | 0.88 | 0.78 |
| 2021 | 0.91 | 1.25 | 1.04 | 1.50 | 0.52 | 1.25 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -27% of the gross P&L (14% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.77% against 1.92%).
- Against the market: long side 1.20% a year (Sharpe 0.52), short side 0.76% (Sharpe 0.41; positive = its names lagged the market); long share 61%. Raw: long 9.03%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.44% | -0.26 | 0.35 |
| mid | 71% | 1.35% | 0.73 | 0.35 |
| high | 53% | 1.01% | 0.71 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.061% | 3.2% | 2285 |
| STRP@2013-08-01 |  | 0.050% | 2.6% | 565 |
| TSLA@2010-06-29 | TSLA | 0.049% | 2.6% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.046% | 2.4% | 903 |
| AXSM@2015-11-19 | AXSM | 0.046% | 2.4% | 695 |
| AVII@2004-01-02 | SRPT | 0.041% | 2.2% | 2328 |
| FLGT@2016-09-29 | FLGT | 0.039% | 2.0% | 442 |
| AMD@2004-01-02 | AMD | 0.039% | 2.0% | 1532 |
| ENPH@2012-03-30 | ENPH | 0.039% | 2.0% | 989 |
| TDOC@2015-07-01 | TDOC | 0.038% | 2.0% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00193 | 199.7% | 0.3859% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00227 | 140.1% | 0.3184% | 1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00306 | 68.6% | 0.2103% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00138 | 151.2% | 0.2081% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1811% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00134 | 130.0% | -0.1740% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00181 | 95.2% | 0.1724% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00097 | 168.1% | -0.1636% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1619% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1590% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -88% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.74% against 0.80%).
- Against the market: long side 0.31% a year (Sharpe 0.18), short side 0.52% (Sharpe 0.34; positive = its names lagged the market); long share 37%. Raw: long 8.16%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.33% | -0.21 | 0.34 |
| mid | 63% | 0.50% | 0.38 | 0.34 |
| high | 78% | 0.62% | 0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.054% | 6.8% | 2285 |
| STRP@2013-08-01 |  | 0.034% | 4.3% | 565 |
| PENN@2004-01-02 | PENN | 0.033% | 4.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.032% | 4.0% | 2517 |
| AMC@2013-12-18 | AMC | 0.027% | 3.4% | 1491 |
| RDUS@2014-06-06 | RDUS | -0.027% | -3.4% | 1660 |
| MDRX@2004-01-02 | MDRX | -0.027% | -3.4% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.025% | 3.2% | 1579 |
| ASPS@2009-08-10 | ASPS | -0.025% | -3.1% | 2223 |
| COUP@2016-10-06 | COUP | 0.024% | 3.0% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00114 | 199.7% | 0.2269% | 2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00128 | 151.2% | 0.1937% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00129 | 140.1% | 0.1814% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1768% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1743% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1354% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00141 | 95.2% | 0.1347% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00087 | 130.0% | -0.1137% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1122% | 1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00153 | 68.6% | 0.1049% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.33 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **35,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
