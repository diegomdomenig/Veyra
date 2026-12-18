# r2_ma16_foreign_overnight_gap__o1530

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: main orthogonal to the stock's residual move from the close to 15:30 (what it has done by the decision) instead of e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.42 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.15 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -1.81% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.39 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.39 |
| residual Sharpe after momentum and reversal | 0.47 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.38 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.24 | 1.09 |
| P&L t-stat, gross, unsmoothed | 1.18 | 1.32 |
| Sharpe, gross, best-net half-life | 0.12 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.04 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.43 | **0.47** | 0.00 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.36 | 0.36 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | 0.11 | 0.02 | -0.01 | 0.03 | 0.20 | 0.13 | 0.12 | 0.03 | -0.12 | -0.18 | -0.22 | -0.17 | 0.10 | 0.11 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.22 | 0.36 | -15.60% | 15.88% | 126.1% |
| 2 | -6.15 | 0.43 | -9.60% | 10.00% | 79.3% |
| 5 | -4.11 | 0.36 | -6.37% | 6.67% | 53.0% |
| 10 | -3.02 | 0.17 | -4.65% | 4.66% | 37.0% |
| 20 | -2.06 | 0.10 | -3.28% | 3.19% | 25.3% |
| 40 | -1.32 | 0.12 | -2.23% | 2.19% | 17.3% |
| 60 | -1.04 | 0.12 | -1.81% | 1.77% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.22 | 0.02 | 0.02 | -0.06 | 0.05 | 0.05 | 0.09 | -0.01 | 0.10 | 0.07 | -0.02 | 0.01 | -0.14 | -0.00 | 0.07 | 0.07 | -0.07 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.17 | -8.65 | 0.13 | -14.28 | -0.51 | -2.18 |
| 2013 | 0.08 | 0.27 | -10.09 | 0.80 | -17.23 | 0.13 | -2.17 |
| 2014 | -0.14 | 0.09 | -8.97 | -0.41 | -16.44 | -0.43 | -2.33 |
| 2015 | -0.20 | -1.12 | -8.36 | -0.89 | -11.85 | -0.05 | -1.42 |
| 2016 | 0.06 | -0.57 | -6.70 | 0.30 | -8.87 | -1.67 | -3.43 |
| 2017 | 0.12 | 0.35 | -8.03 | 0.15 | -12.59 | -1.79 | -3.29 |
| 2018 | 0.45 | 1.17 | -6.43 | 1.69 | -11.39 | 1.07 | -0.16 |
| 2019 | 0.83 | 1.35 | -5.02 | 1.89 | -8.56 | -0.97 | -2.13 |
| 2020 | 0.15 | 0.92 | -3.34 | 0.69 | -6.03 | 1.78 | 1.20 |
| 2021 | -0.33 | 1.12 | -3.89 | -0.66 | -8.79 | 0.99 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.43

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.63% against 0.65%).
- Against the market: long side 0.80% a year (Sharpe 0.69), short side -0.16% (Sharpe -0.13; positive = its names lagged the market); long share 124%. Raw: long 8.68%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.12% | 0.15 | 0.30 |
| mid | 41% | 0.27% | 0.31 | 0.33 |
| high | 41% | 0.26% | 0.30 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.030% | 4.6% | 1136 |
| CVI@2007-10-23 | CVI | 0.030% | 4.6% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.030% | 4.6% | 2517 |
| AL@2011-04-19 | AL | 0.030% | 4.6% | 2139 |
| IIVI@2004-01-02 | IIVI | 0.029% | 4.5% | 2517 |
| FANG@2012-10-12 | FANG | -0.028% | -4.3% | 1761 |
| CLVS@2011-11-16 | CLVS | 0.028% | 4.2% | 1595 |
| WLL@2004-01-02 | WLL | -0.026% | -4.1% | 2077 |
| EXPE@2005-08-09 | EXPE | -0.026% | -4.0% | 2202 |
| WD@2010-12-15 | WD | 0.025% | 3.8% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1211% | 1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1192% | -1.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00156 | 69.6% | -0.1086% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00078 | 134.8% | 0.1049% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00055 | 171.6% | 0.0946% | 1.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00103 | 89.7% | 0.0923% | 1.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00142 | -64.1% | 0.0913% | 1.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00143 | -61.3% | 0.0876% | 1.3% |  |
| 2020-03-13 | CVI@2007-10-23 | CVI | 0.00238 | 36.5% | 0.0869% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00067 | 130.0% | -0.0866% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.49% against 0.53%).
- Against the market: long side 0.81% a year (Sharpe 0.70), short side -0.27% (Sharpe -0.24; positive = its names lagged the market); long share 151%. Raw: long 8.69%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.12% | -0.15 | 0.30 |
| mid | 87% | 0.46% | 0.56 | 0.33 |
| high | 36% | 0.19% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.033% | 6.3% | 1136 |
| PVAC@2016-12-28 | PVAC | -0.030% | -5.6% | 122 |
| BKE@2004-01-02 | BKE | 0.029% | 5.5% | 2517 |
| AIR@2004-01-02 | AIR | -0.029% | -5.4% | 2517 |
| NAV@2004-01-02 |  | 0.028% | 5.3% | 2390 |
| WD@2010-12-15 | WD | 0.028% | 5.2% | 1299 |
| IIVI@2004-01-02 | IIVI | 0.028% | 5.2% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.027% | 5.1% | 2517 |
| LE@2014-04-07 | LE | -0.026% | -4.9% | 1383 |
| STGS@2004-01-02 | SSI | -0.025% | -4.7% | 1132 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00118 | 171.6% | 0.2031% | 3.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00103 | 146.0% | -0.1499% | -2.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1336% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00075 | 120.1% | -0.0907% | -1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00075 | 119.6% | 0.0900% | 1.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00139 | -64.1% | 0.0893% | 1.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00137 | 65.0% | -0.0890% | -1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00080 | 108.0% | -0.0859% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00063 | 134.8% | 0.0854% | 1.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00131 | 65.2% | 0.0853% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **32,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
