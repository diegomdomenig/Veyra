# r2_pa59_ll_overnight_peer_gap__1530_bal

PA59 at 15:30 with the two legs at equal weight (robust z of each, summed).

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.16 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.48 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.22 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -2.70 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.66% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.26 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 1.26 |
| residual Sharpe after momentum and reversal | 1.16 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.30 |
| rank IC x 100 | 0.30 | 0.29 |
| IC t-stat | 3.66 | 3.33 |
| P&L t-stat, gross, unsmoothed | 3.73 | 3.41 |
| Sharpe, gross, best-net half-life | 0.83 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.41 | **1.16** | 0.01 | 0.31 | 0.39 |
| unsmoothed (h0) | 1.40 | 1.17 | 0.02 | 0.16 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.17 | -0.05 | -0.11 | 0.08 | 0.14 | -0.35 | -0.32 | -0.08 | -0.25 | 0.14 | 0.17 | 0.12 | 0.15 | -0.06 | 0.31 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.93 | 1.40 | -14.86% | 16.71% | 132.6% |
| 2 | -4.22 | 1.41 | -7.76% | 10.10% | 80.2% |
| 5 | -2.51 | 1.37 | -4.61% | 6.88% | 54.6% |
| 10 | -1.65 | 1.32 | -2.92% | 5.00% | 39.6% |
| 20 | -1.07 | 1.18 | -1.83% | 3.59% | 28.5% |
| 40 | -0.68 | 0.98 | -1.16% | 2.60% | 20.6% |
| 60 | -0.56 | 0.83 | -0.98% | 2.18% | 17.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.07 | -0.09 | -0.03 | -0.07 | -0.14 | 0.05 | 0.09 | 0.01 | -0.10 | -0.05 | 0.03 | 0.14 | -0.07 | 0.05 | -0.03 | 0.04 | 0.00 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 2.13 | -7.49 | 0.07 | -17.05 | 2.57 | 0.70 |
| 2013 | 0.63 | 2.49 | -7.67 | 1.65 | -14.97 | 1.60 | -0.36 |
| 2014 | 0.51 | 1.22 | -6.99 | 2.10 | -13.04 | 1.02 | -0.76 |
| 2015 | 0.45 | 1.58 | -6.43 | 2.32 | -12.30 | -0.42 | -1.98 |
| 2016 | 0.67 | 1.34 | -6.01 | 2.74 | -10.47 | 1.69 | 0.00 |
| 2017 | 0.25 | 1.85 | -7.50 | 1.70 | -15.52 | 0.78 | -1.00 |
| 2018 | 0.04 | 1.80 | -6.27 | 1.55 | -13.73 | -0.88 | -2.33 |
| 2019 | 0.37 | -0.06 | -8.59 | 0.68 | -16.25 | 0.13 | -1.08 |
| 2020 | 0.41 | 2.41 | -0.12 | 2.29 | -3.32 | 2.09 | 1.22 |
| 2021 | -0.18 | 0.57 | -4.17 | -0.24 | -9.44 | -0.12 | -1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.41

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.58% against 2.59%).
- Against the market: long side 1.54% a year (Sharpe 1.44), short side 1.06% (Sharpe 0.98; positive = its names lagged the market); long share 59%. Raw: long 9.42%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.02% | 0.97 | 0.30 |
| mid | 37% | 0.97% | 1.07 | 0.33 |
| high | 23% | 0.60% | 0.76 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.038% | -1.5% | 942 |
| MBI@2004-01-02 | MBI | -0.035% | -1.4% | 2517 |
| CWEI@2004-01-02 |  | -0.030% | -1.2% | 1340 |
| MOH@2004-01-02 | MOH | -0.028% | -1.1% | 2517 |
| HNI@2004-01-02 | HNI | 0.028% | 1.1% | 2517 |
| TDSC@2004-01-02 | DDD | 0.028% | 1.1% | 2430 |
| HEES@2006-01-31 | HEES | 0.027% | 1.0% | 2265 |
| RAD@2004-01-02 | RAD | -0.027% | -1.0% | 1190 |
| JLL@2004-01-02 | JLL | 0.026% | 1.0% | 2517 |
| MOV@2004-01-02 | MOV | 0.026% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00151 | 103.9% | -0.1566% | -0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00160 | -87.3% | -0.1396% | -0.5% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00135 | 99.8% | 0.1346% | 0.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00212 | 60.8% | 0.1287% | 0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00175 | 73.1% | 0.1281% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1252% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1229% | -0.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00134 | 86.9% | 0.1165% | 0.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00166 | -69.2% | -0.1151% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1141% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.40

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.08% against 2.10%).
- Against the market: long side 0.98% a year (Sharpe 1.08), short side 1.11% (Sharpe 1.26; positive = its names lagged the market); long share 47%. Raw: long 8.87%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.29% | 1.44 | 0.30 |
| mid | 28% | 0.58% | 0.72 | 0.33 |
| high | 11% | 0.23% | 0.33 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HNI@2004-01-02 | HNI | 0.035% | 1.7% | 2517 |
| MBI@2004-01-02 | MBI | -0.035% | -1.7% | 2517 |
| CHUY@2012-07-24 | CHUY | 0.029% | 1.4% | 1955 |
| CWEI@2004-01-02 |  | -0.028% | -1.3% | 1336 |
| CWH@2016-10-07 | CWH | -0.027% | -1.3% | 942 |
| SA@2004-04-20 | SA | -0.026% | -1.3% | 2389 |
| AG@2010-12-15 | AG | -0.025% | -1.2% | 1986 |
| AVAV@2007-01-23 | AVAV | 0.025% | 1.2% | 2517 |
| NNBR@2004-02-06 | NNBR | -0.024% | -1.1% | 1025 |
| Z@2011-07-20 | Z | -0.024% | -1.1% | 2192 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1858% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1761% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00130 | 108.0% | 0.1407% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00093 | 130.0% | -0.1207% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00120 | -89.9% | 0.1075% | 0.5% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00104 | 101.1% | -0.1054% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00087 | 119.6% | 0.1041% | 0.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00167 | 60.8% | 0.1015% | 0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00131 | 76.2% | 0.1001% | 0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00109 | 89.7% | -0.0975% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.27 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **88,615**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
