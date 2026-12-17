# r2_pr3_ivol_term_structure__rise

Main score, only where the 21-session residual return is positive.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.34 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.33 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / 26% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.59 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.59 |
| residual Sharpe after momentum and reversal | 0.34 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.53 |
| rank IC x 100 | 0.32 | 0.42 |
| IC t-stat | 3.51 | 4.68 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.79 |
| Sharpe, gross, best-net half-life | 0.20 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.32 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.48 | **0.34** | 0.08 | 0.04 | 0.06 |
| unsmoothed (h0) | 0.39 | 0.24 | 0.07 | 0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.37 | -0.12 | -0.01 | 0.35 | 0.34 | -0.06 | 0.23 | -0.20 | -0.22 | -0.28 | -0.32 | -0.20 | 0.29 | 0.40 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.27 | 0.39 | -4.15% | 4.62% | 36.7% |
| 2 | -1.02 | 0.38 | -1.74% | 2.14% | 17.0% |
| 5 | -0.56 | 0.48 | -0.93% | 1.48% | 11.7% |
| 10 | -0.51 | 0.27 | -0.87% | 1.08% | 8.5% |
| 20 | -0.26 | 0.23 | -0.47% | 0.63% | 5.0% |
| 40 | -0.17 | 0.20 | -0.32% | 0.43% | 3.4% |
| 60 | -0.20 | 0.14 | -0.38% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.23 | 0.27 | 0.23 | 0.20 | 0.17 | 0.17 | 0.14 | 0.14 | 0.14 | 0.06 | 0.10 | 0.10 | 0.09 | 0.07 | 0.05 | 0.07 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.39 | -1.07 | 0.51 | -2.91 | -0.38 | -0.91 |
| 2013 | 0.05 | -0.35 | -1.93 | -1.72 | -5.44 | -0.37 | -0.93 |
| 2014 | 0.36 | 1.20 | -0.20 | 0.88 | -2.42 | 0.99 | 0.46 |
| 2015 | 0.31 | 0.23 | -0.96 | 0.46 | -2.54 | 1.10 | 0.73 |
| 2016 | 0.39 | -0.66 | -1.85 | -0.69 | -3.83 | -1.45 | -1.81 |
| 2017 | 0.27 | -0.34 | -1.75 | 0.47 | -3.30 | -0.71 | -1.23 |
| 2018 | 0.38 | 1.28 | -0.03 | 0.54 | -2.98 | 1.28 | 0.83 |
| 2019 | 0.22 | -0.57 | -1.91 | -0.42 | -3.32 | -0.62 | -1.14 |
| 2020 | 1.07 | 2.34 | 1.75 | 2.26 | 0.67 | 1.61 | 1.38 |
| 2021 | -0.15 | -0.35 | -1.15 | -0.19 | -2.38 | -0.71 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.48

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.54% against 0.80%).
- Against the market: long side 0.63% a year (Sharpe 0.49), short side 0.22% (Sharpe 0.18; positive = its names lagged the market); long share 74%. Raw: long 8.43%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.06% | 0.06 | 0.32 |
| mid | 55% | 0.43% | 0.46 | 0.33 |
| high | 38% | 0.30% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.075% | 9.4% | 814 |
| AVII@2004-01-02 | SRPT | 0.058% | 7.3% | 1883 |
| ENPH@2012-03-30 | ENPH | 0.053% | 6.7% | 634 |
| OSTK@2004-01-02 | OSTK | -0.051% | -6.4% | 1462 |
| GME@2004-01-02 | GME | -0.048% | -6.1% | 1720 |
| MGNX@2013-10-10 | MGNX | -0.045% | -5.7% | 975 |
| OMI@2004-01-02 | OMI | 0.045% | 5.6% | 1812 |
| STRP@2013-08-01 |  | 0.044% | 5.5% | 235 |
| ECYT@2011-02-04 |  | 0.040% | 5.1% | 568 |
| GEB@2004-01-02 | INO | 0.036% | 4.5% | 821 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00174 | 199.7% | 0.3484% | 4.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00218 | 151.2% | 0.3289% | 4.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00140 | 229.0% | 0.3216% | 4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00200 | 145.0% | 0.2892% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2214% | -2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00208 | 98.0% | 0.2042% | 2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00153 | 121.7% | -0.1861% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00153 | 112.4% | 0.1723% | 2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00203 | -84.5% | 0.1719% | 2.2% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1594% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.55% against 0.72%).
- Against the market: long side 0.11% a year (Sharpe 0.06), short side 0.65% (Sharpe 0.34; positive = its names lagged the market); long share 15%. Raw: long 7.93%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.05% | 0.05 | 0.32 |
| mid | 66% | 0.48% | 0.43 | 0.34 |
| high | 27% | 0.19% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.097% | 13.5% | 590 |
| AVII@2004-01-02 | SRPT | 0.081% | 11.3% | 1320 |
| MGNX@2013-10-10 | MGNX | -0.076% | -10.5% | 601 |
| NVDA@2004-01-02 | NVDA | 0.057% | 8.0% | 1542 |
| OSTK@2004-01-02 | OSTK | -0.052% | -7.2% | 991 |
| ENPH@2012-03-30 | ENPH | 0.051% | 7.1% | 491 |
| PTCT@2013-06-20 | PTCT | 0.050% | 6.9% | 978 |
| LSCC@2004-01-02 | LSCC | 0.048% | 6.7% | 1008 |
| QDEL@2004-01-02 | QDEL | -0.047% | -6.6% | 1447 |
| ANF@2004-01-02 | ANF | -0.044% | -6.1% | 1215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00287 | 230.9% | -0.6627% | -9.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00269 | 199.7% | 0.5381% | 7.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00226 | 151.2% | 0.3425% | 4.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00147 | 229.0% | 0.3376% | 4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00170 | 193.5% | -0.3298% | -4.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00482 | 64.9% | 0.3128% | 4.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00309 | 98.0% | 0.3032% | 4.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00225 | 112.4% | 0.2532% | 3.5% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00374 | -64.7% | -0.2421% | -3.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00297 | 81.4% | 0.2418% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.45 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
