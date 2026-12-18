# r2_ma15_overnight_macro_gap__usd

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term alone (joint exposure), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.58 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.48 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.36 |
| Sharpe, net, traded one session later | -1.05 |
| Sharpe, net of the cost model ($100M) | -3.36 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 14.6% |
| cost-model cost a year | 5.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.56 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.35 |
| residual Sharpe after momentum and reversal | 0.58 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.49 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.42 | 0.52 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.15 |
| Sharpe, gross, best-net half-life | 0.52 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.03 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.58** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.52 | -0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.01 | 0.02 | -0.01 | 0.08 | -0.01 | -0.03 | 0.10 | -0.04 | -0.03 | -0.11 | -0.10 | -0.11 | 0.00 | 0.05 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.00 | 0.48 | -12.88% | 13.30% | 105.5% |
| 2 | -5.42 | 0.54 | -8.72% | 9.27% | 73.6% |
| 5 | -4.20 | 0.24 | -6.42% | 6.51% | 51.7% |
| 10 | -2.90 | 0.43 | -4.55% | 4.96% | 39.3% |
| 20 | -2.29 | 0.45 | -3.40% | 3.81% | 30.2% |
| 40 | -1.36 | 0.56 | -1.89% | 2.42% | 19.2% |
| 60 | -1.03 | 0.52 | -1.40% | 1.85% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.08 | -0.08 | 0.07 | -0.12 | -0.07 | 0.12 | 0.07 | 0.07 | -0.01 | -0.09 | -0.03 | -0.02 | 0.02 | -0.02 | -0.01 | 0.00 | -0.11 | -0.10 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.16 | -1.07 | 0.17 | -10.75 | -0.07 | -0.84 |
| 2013 | -0.22 | 0.70 | -1.81 | -0.60 | -12.04 | 0.84 | -0.75 |
| 2014 | -0.04 | 1.60 | -1.70 | 0.15 | -11.24 | 1.29 | -1.26 |
| 2015 | 0.22 | 1.29 | -0.62 | 1.23 | -10.17 | 1.56 | 0.05 |
| 2016 | -0.10 | 0.05 | -2.11 | 0.78 | -9.05 | -0.41 | -2.13 |
| 2017 | -0.17 | -0.41 | -3.51 | -0.45 | -11.73 | -0.44 | -2.47 |
| 2018 | 0.29 | 0.63 | -1.82 | 0.99 | -8.18 | 0.43 | -1.77 |
| 2019 | 0.58 | 0.36 | -2.81 | 2.05 | -4.97 | 0.32 | -2.41 |
| 2020 | -0.23 | 0.46 | -0.27 | -0.15 | -4.61 | 0.46 | -0.18 |
| 2021 | 0.07 | 1.41 | -0.18 | 0.64 | -7.79 | 1.42 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.65% against 0.78%).
- Against the market: long side 0.98% a year (Sharpe 0.85), short side -0.20% (Sharpe -0.18; positive = its names lagged the market); long share 125%. Raw: long 8.84%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.34% | -0.36 | 0.31 |
| mid | 100% | 0.77% | 0.92 | 0.33 |
| high | 44% | 0.34% | 0.42 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGRX@2014-02-12 | EGRX | 0.063% | 8.2% | 1362 |
| ICHR@2016-12-09 | ICHR | 0.041% | 5.3% | 711 |
| BETR@2015-08-05 |  | -0.039% | -5.0% | 40 |
| SPWRA@2008-09-30 | SPWR | -0.037% | -4.7% | 2331 |
| TRUE@2014-05-16 | TRUE | 0.036% | 4.6% | 774 |
| RTRX@2014-01-10 | TVTX | -0.034% | -4.4% | 1341 |
| COWN@2006-07-13 | COWN | 0.032% | 4.1% | 442 |
| VSMw@2016-09-19 |  | 0.032% | 4.1% | 229 |
| GME@2004-01-02 | GME | 0.031% | 4.0% | 2285 |
| LPI@2011-12-15 | LPI | 0.031% | 4.0% | 1281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-09 | EGRX@2014-02-12 | EGRX | 0.03162 | 14.6% | 0.4623% | 6.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00765 | 37.8% | 0.2890% | 3.7% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | -0.02566 | -10.8% | 0.2777% | 3.6% |  |
| 2021-08-04 | BGFV@2004-01-02 | BGFV | 0.02907 | -9.4% | -0.2737% | -3.5% |  |
| 2021-05-10 | CVETV@2019-02-05 | CVET | 0.02622 | -9.4% | -0.2465% | -3.2% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01072 | 22.5% | 0.2417% | 3.1% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | -0.00857 | 27.5% | -0.2357% | -3.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00347 | -62.9% | 0.2181% | 2.8% |  |
| 2016-09-06 | CBPO@2009-12-02 | CBPO | -0.02943 | 7.0% | -0.2065% | -2.7% |  |
| 2018-12-24 | DVMT@2016-09-07 | DVMT | -0.00953 | -21.6% | 0.2063% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.57% against 0.67%).
- Against the market: long side 0.93% a year (Sharpe 0.77), short side -0.26% (Sharpe -0.23; positive = its names lagged the market); long share 139%. Raw: long 8.82%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.14% | 0.16 | 0.31 |
| mid | 48% | 0.32% | 0.42 | 0.33 |
| high | 32% | 0.21% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | 0.029% | 4.4% | 2516 |
| PDX@2004-01-02 | MD | 0.026% | 3.9% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.026% | 3.8% | 1257 |
| OSK@2004-01-02 | OSK | 0.025% | 3.8% | 2517 |
| ROG@2004-01-02 | ROG | 0.025% | 3.7% | 2517 |
| SABR@2014-04-17 | SABR | -0.024% | -3.6% | 1383 |
| AMG@2004-01-02 | AMG | 0.024% | 3.6% | 2517 |
| FFIV@2004-01-02 | FFIV | -0.024% | -3.5% | 2517 |
| CREE@2004-01-02 | WOLF | -0.024% | -3.5% | 2517 |
| AXE@2004-01-02 |  | 0.023% | 3.5% | 2132 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1782% | 2.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1341% | 2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00137 | 95.2% | 0.1304% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00134 | 92.7% | -0.1244% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00068 | 171.6% | 0.1159% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00065 | 170.8% | 0.1112% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0956% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00079 | 112.4% | 0.0886% | 1.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00088 | 92.6% | 0.0812% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00041 | 193.5% | -0.0800% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.03 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **23,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
