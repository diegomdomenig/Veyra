# r2_ma16_foreign_overnight_gap__plain

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: IMPon of the six countries, not orthogonalised (benchmark).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.51 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.41 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.11 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -2.51 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.43 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.43 |
| residual Sharpe after momentum and reversal | 0.51 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.42 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.22 | 1.11 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.42 |
| Sharpe, gross, best-net half-life | 0.16 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.43 | **0.51** | 0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.41 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.15 | 0.11 | 0.03 | -0.01 | 0.03 | 0.19 | 0.14 | 0.11 | 0.04 | -0.12 | -0.18 | -0.22 | -0.18 | 0.10 | 0.12 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.08 | 0.40 | -15.53% | 15.87% | 126.0% |
| 2 | -6.11 | 0.43 | -9.59% | 10.00% | 79.4% |
| 5 | -4.07 | 0.35 | -6.38% | 6.68% | 53.0% |
| 10 | -2.97 | 0.17 | -4.65% | 4.67% | 37.0% |
| 20 | -2.01 | 0.12 | -3.25% | 3.20% | 25.4% |
| 40 | -1.28 | 0.15 | -2.19% | 2.19% | 17.3% |
| 60 | -0.99 | 0.16 | -1.73% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.22 | -0.00 | 0.03 | -0.06 | 0.05 | 0.04 | 0.09 | -0.01 | 0.11 | 0.06 | -0.03 | 0.03 | -0.15 | -0.01 | 0.08 | 0.07 | -0.07 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.12 | -8.65 | 0.23 | -14.12 | -0.30 | -1.98 |
| 2013 | 0.10 | 0.17 | -10.19 | 0.94 | -17.28 | 0.20 | -2.06 |
| 2014 | -0.16 | -0.06 | -9.33 | -0.51 | -16.48 | -0.41 | -2.33 |
| 2015 | -0.21 | -1.02 | -8.18 | -0.90 | -11.74 | -0.02 | -1.38 |
| 2016 | 0.06 | -0.52 | -6.71 | 0.25 | -8.85 | -1.60 | -3.35 |
| 2017 | 0.12 | 0.59 | -7.83 | 0.17 | -12.60 | -1.63 | -3.13 |
| 2018 | 0.41 | 0.98 | -6.57 | 1.58 | -11.51 | 1.18 | -0.04 |
| 2019 | 0.83 | 1.40 | -4.98 | 1.95 | -8.44 | -1.07 | -2.23 |
| 2020 | 0.18 | 1.07 | -3.16 | 1.00 | -5.64 | 1.82 | 1.26 |
| 2021 | -0.34 | 0.92 | -3.92 | -0.71 | -8.64 | 0.88 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.43

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.63% against 0.66%).
- Against the market: long side 0.80% a year (Sharpe 0.68), short side -0.14% (Sharpe -0.12; positive = its names lagged the market); long share 122%. Raw: long 8.67%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.12% | 0.14 | 0.30 |
| mid | 39% | 0.26% | 0.31 | 0.32 |
| high | 43% | 0.28% | 0.32 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.031% | 4.6% | 1136 |
| SGMS@2004-01-02 | SGMS | 0.030% | 4.5% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.030% | 4.5% | 1595 |
| AL@2011-04-19 | AL | 0.030% | 4.5% | 2139 |
| CVI@2007-10-23 | CVI | 0.029% | 4.4% | 2517 |
| IIVI@2004-01-02 | IIVI | 0.028% | 4.2% | 2517 |
| FANG@2012-10-12 | FANG | -0.027% | -4.1% | 1761 |
| EXPE@2005-08-09 | EXPE | -0.025% | -3.7% | 2202 |
| PENN@2004-01-02 | PENN | 0.024% | 3.6% | 2517 |
| AIR@2004-01-02 | AIR | -0.023% | -3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00098 | 120.1% | -0.1174% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1103% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1079% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00082 | 130.0% | -0.1065% | -1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00151 | 69.6% | -0.1054% | -1.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00147 | -64.1% | 0.0943% | 1.4% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00175 | -52.9% | 0.0928% | 1.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00151 | -61.3% | 0.0925% | 1.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00101 | 89.7% | 0.0910% | 1.4% |  |
| 2020-03-13 | CVI@2007-10-23 | CVI | 0.00239 | 36.5% | 0.0874% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.55% against 0.59%).
- Against the market: long side 0.79% a year (Sharpe 0.69), short side -0.20% (Sharpe -0.17; positive = its names lagged the market); long share 134%. Raw: long 8.66%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.11% | -0.14 | 0.30 |
| mid | 82% | 0.49% | 0.59 | 0.32 |
| high | 37% | 0.22% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.032% | 5.4% | 1136 |
| BKE@2004-01-02 | BKE | 0.029% | 4.9% | 2517 |
| PVAC@2016-12-28 | PVAC | -0.029% | -4.8% | 122 |
| AIR@2004-01-02 | AIR | -0.028% | -4.8% | 2517 |
| IIVI@2004-01-02 | IIVI | 0.027% | 4.6% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.027% | 4.5% | 2517 |
| WD@2010-12-15 | WD | 0.026% | 4.5% | 1299 |
| LE@2014-04-07 | LE | -0.026% | -4.4% | 1383 |
| NAV@2004-01-02 |  | 0.026% | 4.4% | 2411 |
| PVH@2004-01-02 | PVH | 0.025% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2074% | 3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00093 | 146.0% | -0.1356% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1184% | -2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00143 | -64.1% | 0.0919% | 1.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00137 | 65.0% | -0.0890% | -1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00074 | 120.1% | -0.0888% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 130.4% | -0.0872% | -1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00070 | 119.6% | 0.0831% | 1.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00109 | -73.9% | 0.0805% | 1.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00120 | 65.2% | 0.0780% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **33,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
