# r2_ma15_overnight_macro_gap__mkt

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: main with the un-demeaned exposures B, market (and style) neutral, so industries that load on the factors can lag too.

Family MA, catalogue idea MA15; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 14% / 22% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.25% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.85.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.29 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.00 | -0.03 |
| residual Sharpe after momentum and reversal | 0.12 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.25 |
| rank IC x 100 | -0.16 | -0.19 |
| IC t-stat | -1.05 | -0.95 |
| P&L t-stat, gross, unsmoothed | -0.00 | -0.09 |
| Sharpe, gross, best-net half-life | 0.33 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.12** | 0.28 | -0.02 | 0.28 |
| unsmoothed (h0) | -0.00 | -0.01 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | 0.10 | 0.00 | 0.04 | 0.05 | 0.41 | 0.04 | 0.29 | 0.03 | -0.28 | -0.33 | -0.30 | -0.24 | 0.24 | 0.30 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.61 | -0.00 | -16.06% | 15.80% | 125.4% |
| 2 | -3.57 | -0.00 | -10.29% | 10.03% | 79.6% |
| 5 | -2.22 | 0.18 | -6.42% | 6.70% | 53.2% |
| 10 | -1.39 | 0.33 | -4.02% | 4.72% | 37.4% |
| 20 | -0.90 | 0.30 | -2.63% | 3.25% | 25.8% |
| 40 | -0.55 | 0.28 | -1.62% | 2.21% | 17.5% |
| 60 | -0.34 | 0.33 | -1.05% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | 0.03 | 0.01 | 0.10 | -0.01 | 0.04 | 0.22 | -0.11 | 0.06 | 0.01 | -0.21 | 0.07 | -0.04 | -0.05 | 0.03 | 0.13 | -0.02 | 0.03 | -0.06 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.48 | -0.44 | 0.35 | -7.94 | 0.48 | -0.44 |
| 2013 | 0.01 | 1.87 | 1.01 | 0.77 | -9.09 | 1.87 | 1.01 |
| 2014 | -0.32 | 1.56 | 0.78 | -0.15 | -6.38 | 1.56 | 0.78 |
| 2015 | -0.57 | 1.26 | 0.82 | -0.56 | -5.41 | 1.26 | 0.82 |
| 2016 | -0.29 | -1.53 | -2.14 | 0.09 | -4.59 | -1.53 | -2.14 |
| 2017 | -0.88 | -3.75 | -4.93 | -1.69 | -8.92 | -3.75 | -4.93 |
| 2018 | -0.25 | 1.18 | 0.27 | -0.77 | -7.19 | 1.18 | 0.27 |
| 2019 | 0.35 | 0.25 | -0.36 | 0.56 | -4.48 | 0.25 | -0.36 |
| 2020 | 0.20 | 1.39 | 1.12 | 0.50 | -3.32 | 1.39 | 1.12 |
| 2021 | 0.01 | -0.27 | -1.53 | 0.58 | -4.81 | -0.27 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 55% of the gross P&L (14% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.82% against 0.99%).
- Against the market: long side 0.73% a year (Sharpe 0.46), short side 0.25% (Sharpe 0.14; positive = its names lagged the market); long share 75%. Raw: long 8.61%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.31 |
| mid | 64% | 0.64% | 0.48 | 0.33 |
| high | 35% | 0.34% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLF@2004-01-02 | CLF | -0.066% | -6.6% | 2223 |
| GME@2004-01-02 | GME | 0.052% | 5.2% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.043% | 4.3% | 291 |
| AR@2013-10-10 | AR | 0.042% | 4.2% | 1150 |
| CYH@2004-01-02 | CYH | 0.041% | 4.2% | 1699 |
| EXEL@2004-01-02 | EXEL | 0.038% | 3.9% | 1659 |
| ISIS@2004-01-02 | IONS | 0.035% | 3.6% | 2517 |
| HA@2004-01-02 | HA | 0.035% | 3.5% | 2370 |
| CTRN@2005-05-18 | CTRN | -0.033% | -3.4% | 2517 |
| AVII@2004-01-02 | SRPT | 0.033% | 3.3% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01437 | 21.9% | 0.3140% | 3.2% |  |
| 2016-05-03 | CLF@2004-01-02 | CLF | 0.02489 | -11.9% | -0.2970% | -3.0% |  |
| 2012-02-03 | STRI@2009-11-06 | STRI | 0.01407 | -20.1% | -0.2826% | -2.9% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.01249 | 20.1% | -0.2506% | -2.5% |  |
| 2016-05-09 | CLF@2004-01-02 | CLF | 0.01507 | -14.0% | -0.2104% | -2.1% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01015 | 20.0% | -0.2030% | -2.1% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00669 | 30.3% | 0.2030% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00132 | 151.2% | 0.1989% | 2.0% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.00635 | 30.8% | 0.1955% | 2.0% |  |
| 2016-05-05 | CLF@2004-01-02 | CLF | 0.01468 | -12.7% | -0.1870% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: -28917% of the gross P&L (11% of the absolute contributions); top 10 names: -5438%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.05% against -0.00%).
- Against the market: long side 0.24% a year (Sharpe 0.15), short side -0.24% (Sharpe -0.15; positive = its names lagged the market); long share 15158%. Raw: long 8.12%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10468% | -0.24% | -0.24 | 0.31 |
| mid | -4428% | 0.10% | 0.08 | 0.33 |
| high | -5940% | 0.13% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.044% | 1931.8% | 2411 |
| FCX@2004-01-02 | FCX | 0.036% | -1589.1% | 2497 |
| LCC@2005-09-27 | AAL | 0.036% | -1572.4% | 2516 |
| X@2004-01-02 | X | 0.034% | -1509.3% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.032% | -1428.6% | 985 |
| INSP@2004-01-02 | BCOR | -0.030% | 1341.7% | 2517 |
| CCw@2015-06-19 | CC | 0.030% | -1304.8% | 1068 |
| ROG@2004-01-02 | ROG | 0.029% | -1284.0% | 2517 |
| GT@2004-01-02 | GT | 0.028% | -1223.6% | 2517 |
| OAS@2010-06-17 | OAS | -0.027% | 1199.8% | 1739 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1969% | 870.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00100 | 151.2% | 0.1512% | -668.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1485% | -656.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00160 | -84.5% | 0.1353% | -598.1% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1331% | 588.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00113 | 114.4% | 0.1289% | -570.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1134% | -501.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1088% | -481.1% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00198 | -54.7% | -0.1084% | 479.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00102 | 103.9% | 0.1065% | -470.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.03 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **23,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
