# r2_pa59_ll_overnight_peer_gap__1530_peer_xo

PA59's peer leg at 15:30 net of the own move to 15:30 (each day's cross-sectional OLS residual).

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.34 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.33 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -2.90 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.07 |
| best-gross half-life | 5 | 40 |
| Sharpe, gross, unsmoothed | 1.16 | 0.97 |
| residual Sharpe after momentum and reversal | 1.05 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.07 |
| rank IC x 100 | 0.17 | 0.14 |
| IC t-stat | 2.28 | 1.71 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.63 |
| Sharpe, gross, best-net half-life | 0.98 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.28 | **1.05** | 0.02 | 0.16 | 0.14 |
| unsmoothed (h0) | 1.16 | 0.94 | 0.02 | 0.11 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.01 | -0.01 | -0.05 | 0.02 | 0.09 | 0.04 | -0.15 | 0.10 | -0.09 | -0.07 | -0.05 | -0.04 | 0.01 | 0.07 | 0.07 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.98 | 1.16 | -15.08% | 16.41% | 130.3% |
| 2 | -5.30 | 1.28 | -8.38% | 10.16% | 80.6% |
| 5 | -3.33 | 1.28 | -5.18% | 6.94% | 55.1% |
| 10 | -2.26 | 1.23 | -3.41% | 5.03% | 39.9% |
| 20 | -1.45 | 1.15 | -2.16% | 3.61% | 28.7% |
| 40 | -0.81 | 1.09 | -1.22% | 2.61% | 20.7% |
| 60 | -0.59 | 0.98 | -0.91% | 2.18% | 17.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | -0.05 | -0.07 | -0.05 | -0.01 | -0.10 | 0.06 | 0.12 | 0.02 | -0.08 | 0.01 | -0.01 | 0.15 | -0.11 | 0.11 | -0.03 | 0.05 | -0.01 | -0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.57 | -5.40 | 0.18 | -16.65 | 2.36 | 0.28 |
| 2013 | 0.63 | 2.20 | -4.70 | 1.66 | -14.27 | 1.99 | 0.03 |
| 2014 | 0.42 | 1.39 | -4.94 | 2.10 | -12.86 | 1.45 | -0.52 |
| 2015 | 0.18 | 0.49 | -4.86 | 1.74 | -11.17 | 0.26 | -1.31 |
| 2016 | 0.32 | 0.65 | -4.63 | 1.15 | -11.77 | 1.08 | -0.75 |
| 2017 | -0.08 | 1.15 | -5.42 | 0.65 | -15.85 | 1.21 | -0.78 |
| 2018 | -0.08 | 0.63 | -5.11 | 1.27 | -13.79 | -0.66 | -2.39 |
| 2019 | 0.30 | 0.38 | -5.45 | 0.89 | -15.86 | 0.19 | -1.30 |
| 2020 | 0.35 | 2.75 | 0.42 | 2.50 | -4.35 | 2.59 | 1.52 |
| 2021 | -0.28 | 1.07 | -3.06 | -0.74 | -10.84 | -0.32 | -1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.28

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 1.99% against 2.00%).
- Against the market: long side 1.25% a year (Sharpe 1.24), short side 0.76% (Sharpe 0.75; positive = its names lagged the market); long share 62%. Raw: long 9.12%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.56% | 0.55 | 0.30 |
| mid | 39% | 0.79% | 0.95 | 0.33 |
| high | 33% | 0.65% | 0.73 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.038% | -1.9% | 942 |
| HLF@2004-12-16 | HLF | 0.036% | 1.8% | 2515 |
| ECA@2004-01-02 | ECA | 0.036% | 1.8% | 1862 |
| MOV@2004-01-02 | MOV | 0.031% | 1.5% | 2517 |
| CRC@2014-12-01 | CRC | -0.029% | -1.4% | 815 |
| PLUG@2004-01-02 | PLUG | 0.028% | 1.4% | 249 |
| MOH@2004-01-02 | MOH | -0.027% | -1.4% | 2517 |
| TESOF@2004-01-02 | TESO | -0.027% | -1.3% | 1362 |
| JLL@2004-01-02 | JLL | 0.026% | 1.3% | 2517 |
| MRC@2012-04-12 | MRC | -0.025% | -1.3% | 1634 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00221 | 103.9% | -0.2299% | -1.1% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | 0.00393 | 35.1% | 0.1380% | 0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00135 | 97.6% | 0.1314% | 0.7% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00239 | 53.0% | 0.1267% | 0.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00187 | 65.2% | 0.1221% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00140 | -87.3% | -0.1219% | -0.6% | yes |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00197 | 60.8% | 0.1196% | 0.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00134 | 86.9% | 0.1164% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1141% | 0.6% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00193 | -58.4% | -0.1130% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.56% against 1.58%).
- Against the market: long side 0.57% a year (Sharpe 0.62), short side 1.01% (Sharpe 1.16; positive = its names lagged the market); long share 36%. Raw: long 8.45%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.91% | 1.12 | 0.29 |
| mid | 27% | 0.43% | 0.57 | 0.33 |
| high | 15% | 0.24% | 0.29 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AG@2010-12-15 | AG | -0.033% | -2.1% | 1986 |
| CWEI@2004-01-02 |  | -0.030% | -1.9% | 1336 |
| HNI@2004-01-02 | HNI | 0.030% | 1.9% | 2517 |
| MBI@2004-01-02 | MBI | -0.028% | -1.8% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.028% | -1.7% | 1409 |
| SA@2004-04-20 | SA | -0.027% | -1.7% | 2389 |
| AEM@2004-01-02 | AEM | -0.026% | -1.6% | 2517 |
| CRC@2014-12-01 | CRC | -0.026% | -1.6% | 815 |
| CHUY@2012-07-24 | CHUY | 0.025% | 1.6% | 1955 |
| CWH@2016-10-07 | CWH | -0.025% | -1.6% | 942 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1680% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1485% | -0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00123 | 92.6% | -0.1137% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00097 | 108.0% | 0.1045% | 0.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00118 | 86.9% | 0.1028% | 0.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00166 | 60.8% | 0.1007% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00077 | 130.0% | -0.0999% | -0.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00128 | 76.2% | 0.0978% | 0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00109 | -89.9% | 0.0977% | 0.6% | yes |
| 2012-05-31 | END@2004-06-15 | END | 0.00130 | 70.5% | 0.0917% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.19 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **88,713**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
