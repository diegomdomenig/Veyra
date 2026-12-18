# r2_ma15_overnight_macro_gap__fin_o1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR, CRD and USD terms, orthogonal to the stock's residual move to 15:30.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.82 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / -0.11% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.08 |
| residual Sharpe after momentum and reversal | 0.47 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.48 |
| rank IC x 100 | 0.01 | -0.06 |
| IC t-stat | 0.08 | -0.43 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.25 |
| Sharpe, gross, best-net half-life | 0.57 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.47** | 0.17 | -0.01 | 0.18 |
| unsmoothed (h0) | 0.24 | 0.24 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.07 | 0.04 | 0.03 | -0.00 | 0.33 | -0.00 | 0.24 | 0.06 | -0.25 | -0.28 | -0.25 | -0.24 | 0.24 | 0.23 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.42 | 0.24 | -15.40% | 15.57% | 123.6% |
| 2 | -5.73 | 0.11 | -10.27% | 10.22% | 81.1% |
| 5 | -3.83 | 0.21 | -6.71% | 6.82% | 54.2% |
| 10 | -2.54 | 0.27 | -4.44% | 4.66% | 37.0% |
| 20 | -1.48 | 0.39 | -2.59% | 3.02% | 23.9% |
| 40 | -0.74 | 0.53 | -1.30% | 1.97% | 15.7% |
| 60 | -0.48 | 0.57 | -0.85% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.05 | -0.00 | -0.01 | 0.00 | 0.05 | 0.01 | -0.05 | 0.12 | 0.03 | 0.00 | 0.03 | -0.04 | -0.06 | 0.02 | 0.11 | 0.07 | 0.08 | 0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.15 | -1.13 | 0.49 | -13.36 | 0.15 | -1.13 |
| 2013 | -0.10 | 0.56 | -1.63 | -0.15 | -16.09 | 0.56 | -1.63 |
| 2014 | 0.32 | 1.82 | 0.26 | 1.75 | -14.73 | 1.82 | 0.26 |
| 2015 | 0.21 | 2.03 | 1.03 | 0.68 | -10.19 | 2.03 | 1.03 |
| 2016 | -0.65 | -1.06 | -2.20 | -0.66 | -10.90 | -1.06 | -2.20 |
| 2017 | -0.55 | -0.82 | -3.10 | -1.79 | -15.29 | -0.82 | -3.10 |
| 2018 | -0.06 | 1.09 | -0.13 | -0.73 | -11.86 | 1.09 | -0.13 |
| 2019 | 0.20 | 0.33 | -0.30 | 0.09 | -7.65 | 0.33 | -0.30 |
| 2020 | 0.63 | 1.75 | 1.34 | 1.26 | -3.36 | 1.75 | 1.34 |
| 2021 | -0.05 | -0.21 | -1.47 | 0.34 | -5.61 | -0.21 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.01% against 1.00%).
- Against the market: long side 1.11% a year (Sharpe 1.02), short side -0.11% (Sharpe -0.09; positive = its names lagged the market); long share 111%. Raw: long 8.98%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.29% | -0.34 | 0.30 |
| mid | 80% | 0.80% | 0.85 | 0.33 |
| high | 50% | 0.50% | 0.47 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.054% | -5.4% | 2077 |
| CLNE@2007-05-25 | CLNE | 0.047% | 4.7% | 1136 |
| AR@2013-10-10 | AR | 0.043% | 4.3% | 1150 |
| TLRY@2018-07-19 | TLRY | 0.043% | 4.3% | 291 |
| CYH@2004-01-02 | CYH | 0.037% | 3.7% | 1699 |
| PTIE@2004-01-02 | SAVA | 0.031% | 3.1% | 212 |
| REGI@2012-01-19 | REGI | -0.031% | -3.1% | 1782 |
| LTRPA@2014-08-28 | LTRPA | -0.030% | -3.0% | 520 |
| RRGB@2004-01-02 | RRGB | -0.029% | -2.8% | 2517 |
| PHM@2004-01-02 | PHM | 0.028% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00993 | 37.8% | 0.3753% | 3.7% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01604 | 20.0% | -0.3208% | -3.2% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01404 | 22.5% | 0.3164% | 3.2% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01165 | 21.9% | 0.2546% | 2.5% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00674 | 30.3% | 0.2044% | 2.0% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | -0.01882 | -10.8% | 0.2037% | 2.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00461 | -41.2% | -0.1899% | -1.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00245 | -73.9% | -0.1814% | -1.8% |  |
| 2017-08-02 | CZN@2004-01-02 | FTR | -0.02414 | 7.3% | -0.1762% | -1.8% |  |
| 2021-11-10 | CRK@2004-01-02 | CRK | -0.01775 | -9.6% | 0.1697% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.41% against 0.42%).
- Against the market: long side 0.86% a year (Sharpe 0.70), short side -0.43% (Sharpe -0.35; positive = its names lagged the market); long share 202%. Raw: long 8.74%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -86% | -0.36% | -0.45 | 0.30 |
| mid | 79% | 0.33% | 0.40 | 0.33 |
| high | 106% | 0.45% | 0.44 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWN@2004-01-02 | JWN | 0.033% | 7.9% | 2517 |
| FD@2004-01-02 | M | 0.033% | 7.8% | 2496 |
| LCC@2005-09-27 | AAL | 0.032% | 7.6% | 2516 |
| CAKE@2004-01-02 | CAKE | 0.031% | 7.4% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.031% | 7.3% | 2496 |
| EQT@2004-01-02 | EQT | 0.031% | 7.3% | 2517 |
| CRS@2004-01-02 | CRS | -0.030% | -7.0% | 2517 |
| GLW@2004-01-02 | GLW | 0.029% | 6.9% | 2517 |
| STT@2004-01-02 | STT | 0.029% | 6.9% | 2517 |
| GT@2004-01-02 | GT | 0.028% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1341% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1308% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00088 | 130.0% | 0.1141% | 2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1086% | 2.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00113 | 92.5% | 0.1045% | 2.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00112 | 88.3% | 0.0989% | 2.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00157 | -61.3% | -0.0964% | -2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00096 | 98.0% | -0.0937% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00063 | 146.0% | 0.0924% | 2.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00117 | 78.7% | -0.0920% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.15 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **25,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
