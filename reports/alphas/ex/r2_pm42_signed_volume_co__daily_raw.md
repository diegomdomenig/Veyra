# r2_pm42_signed_volume_co__daily_raw

Daily form with the sign of the plain daily return.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.10 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.31 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 14% / 33% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.27 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.32 | 0.23 |
| residual Sharpe after momentum and reversal | 0.10 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.24 |
| rank IC x 100 | 0.54 | 0.62 |
| IC t-stat | 3.78 | 3.59 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.76 |
| Sharpe, gross, best-net half-life | 0.37 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.37 | **0.10** | 0.70 | -0.02 | 0.88 |
| unsmoothed (h0) | 0.32 | -0.03 | 0.69 | -0.02 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.24 | -0.01 | -0.04 | 0.05 | 0.90 | -0.03 | 0.36 | 0.14 | -0.33 | -0.37 | -0.29 | -0.31 | 0.28 | 0.86 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.32 | -0.50% | 1.33% | 10.6% |
| 2 | 0.08 | 0.34 | 0.26% | 0.64% | 5.1% |
| 5 | 0.15 | 0.36 | 0.49% | 0.49% | 3.9% |
| 10 | 0.18 | 0.37 | 0.60% | 0.41% | 3.3% |
| 20 | 0.18 | 0.36 | 0.63% | 0.36% | 2.9% |
| 40 | 0.19 | 0.36 | 0.67% | 0.33% | 2.6% |
| 60 | 0.21 | 0.37 | 0.73% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.53 | 0.54 | 0.54 | 0.55 | 0.55 | 0.56 | 0.57 | 0.56 | 0.56 | 0.55 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.03 | -0.23 | -0.17 | -0.78 | 0.18 | -0.04 |
| 2013 | 0.35 | 0.35 | 0.03 | 0.30 | -0.49 | 0.67 | 0.42 |
| 2014 | 0.33 | 0.17 | -0.13 | 0.51 | -0.25 | 0.16 | -0.10 |
| 2015 | 1.41 | 1.42 | 1.25 | 1.43 | 1.01 | 1.44 | 1.30 |
| 2016 | 0.19 | -0.99 | -1.22 | -0.90 | -1.44 | -1.33 | -1.50 |
| 2017 | 0.52 | 0.74 | 0.51 | 0.55 | -0.03 | 1.01 | 0.82 |
| 2018 | 0.91 | 1.20 | 0.97 | 1.13 | 0.56 | 0.75 | 0.56 |
| 2019 | 0.08 | -0.66 | -0.85 | -0.66 | -1.13 | -0.49 | -0.64 |
| 2020 | 0.88 | 0.44 | 0.32 | 0.40 | 0.14 | 0.43 | 0.32 |
| 2021 | 0.64 | 0.91 | 0.72 | 0.59 | 0.12 | 0.96 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.37

- Top 1% of name-days: -17% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.05% against 1.26%).
- Against the market: long side 0.85% a year (Sharpe 0.42), short side 0.46% (Sharpe 0.29; positive = its names lagged the market); long share 65%. Raw: long 8.67%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.17% | -0.14 | 0.34 |
| mid | 56% | 0.70% | 0.48 | 0.35 |
| high | 58% | 0.72% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.054% | 4.3% | 985 |
| AXSM@2015-11-19 | AXSM | 0.047% | 3.8% | 695 |
| BLNK@2018-02-14 | BLNK | 0.043% | 3.4% | 336 |
| AEGR@2010-10-22 | AEGR | 0.042% | 3.3% | 817 |
| IMMU@2004-01-02 |  | 0.039% | 3.1% | 926 |
| BLUE@2013-06-19 | BLUE | 0.038% | 3.0% | 1868 |
| GPAC@2015-10-29 | PRPL | 0.038% | 3.0% | 442 |
| RUN@2015-08-05 | RUN | 0.036% | 2.9% | 1300 |
| TSRO@2012-06-28 |  | 0.036% | 2.8% | 1407 |
| INHX@2004-06-04 |  | 0.036% | 2.8% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00187 | 199.7% | 0.3741% | 3.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00240 | 140.1% | 0.3369% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00166 | 193.5% | -0.3208% | -2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00180 | 130.0% | -0.2340% | -1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00221 | 103.9% | 0.2299% | 1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00222 | 98.0% | 0.2175% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1626% | -1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00166 | 95.1% | -0.1582% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 130.4% | -0.1574% | -1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00153 | 101.1% | 0.1545% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -29% of the gross P&L (14% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.91% against 1.08%).
- Against the market: long side 0.78% a year (Sharpe 0.39), short side 0.35% (Sharpe 0.23; positive = its names lagged the market); long share 69%. Raw: long 8.61%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.23% | -0.19 | 0.33 |
| mid | 59% | 0.63% | 0.44 | 0.35 |
| high | 63% | 0.68% | 0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.047% | 4.3% | 985 |
| BLNK@2018-02-14 | BLNK | 0.042% | 3.9% | 336 |
| IMMU@2004-01-02 |  | 0.040% | 3.7% | 926 |
| GME@2004-01-02 | GME | 0.039% | 3.7% | 2285 |
| AEGR@2010-10-22 | AEGR | 0.039% | 3.6% | 817 |
| AXSM@2015-11-19 | AXSM | 0.039% | 3.6% | 695 |
| ITCI@2014-01-31 | ITCI | -0.036% | -3.4% | 1595 |
| MAXR@2017-10-10 | MAXR | 0.036% | 3.3% | 756 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 3.3% | 2331 |
| GPAC@2015-10-29 | PRPL | 0.034% | 3.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00182 | 199.7% | 0.3628% | 3.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00230 | 140.1% | 0.3217% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00156 | 193.5% | -0.3026% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00189 | 130.0% | -0.2455% | -2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00206 | 103.9% | 0.2144% | 2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00204 | 98.0% | 0.1996% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 130.4% | -0.1802% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00251 | 68.6% | 0.1724% | 1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00160 | 95.1% | -0.1518% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1467% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.49 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **37,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
