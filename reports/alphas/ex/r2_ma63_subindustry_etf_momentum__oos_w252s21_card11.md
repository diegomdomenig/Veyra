# r2_ma63_subindustry_etf_momentum__oos_w252s21_card11

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_w252s21, the card's eleven industry ETFs only.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.08 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.14 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 12% / 199% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.16 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.07 | 0.14 |
| residual Sharpe after momentum and reversal | 0.08 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.21 |
| rank IC x 100 | 0.03 | 0.12 |
| IC t-stat | 0.33 | 0.92 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.44 |
| Sharpe, gross, best-net half-life | 0.00 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.09 | **0.08** | 0.07 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.07 | 0.05 | 0.07 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.00 | -0.02 | 0.07 | -0.05 | 0.22 | 0.02 | -0.05 | 0.10 | -0.09 | -0.06 | -0.08 | -0.00 | 0.05 | 0.09 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.07 | -1.65% | 1.51% | 12.0% |
| 2 | -0.53 | 0.09 | -0.82% | 0.71% | 5.6% |
| 5 | -0.41 | 0.08 | -0.63% | 0.51% | 4.0% |
| 10 | -0.39 | 0.04 | -0.59% | 0.40% | 3.2% |
| 20 | -0.41 | -0.01 | -0.60% | 0.33% | 2.7% |
| 40 | -0.40 | -0.02 | -0.57% | 0.29% | 2.3% |
| 60 | -0.37 | 0.00 | -0.52% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.04 | 0.05 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.05 | 0.04 | 0.05 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.39 | -1.18 | -0.40 | -1.88 | -0.42 | -0.82 |
| 2013 | -0.04 | 0.07 | -0.85 | -0.01 | -1.69 | 1.30 | 0.78 |
| 2014 | -0.20 | -1.05 | -1.92 | -0.94 | -2.61 | -0.14 | -0.60 |
| 2015 | -0.01 | 0.35 | -0.39 | 0.46 | -1.00 | -0.58 | -0.96 |
| 2016 | -0.08 | -0.76 | -1.22 | -0.92 | -1.74 | 0.19 | -0.13 |
| 2017 | 0.54 | 2.58 | 1.74 | 2.76 | 1.12 | 1.14 | 0.73 |
| 2018 | 0.14 | 0.45 | -0.37 | 0.18 | -1.32 | -0.07 | -0.51 |
| 2019 | -0.14 | 0.05 | -0.65 | -0.04 | -1.24 | -0.36 | -0.81 |
| 2020 | -0.16 | -0.65 | -1.11 | -0.77 | -1.57 | -0.47 | -0.81 |
| 2021 | 0.30 | 1.08 | 0.64 | 1.25 | 0.48 | -0.01 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.09

- Top 1% of name-days: 92% of the gross P&L (12% of the absolute contributions); top 10 names: 199%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.22% against 0.14%).
- Against the market: long side 0.47% a year (Sharpe 0.34), short side -0.33% (Sharpe -0.24; positive = its names lagged the market); long share 334%. Raw: long 8.33%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.03% | 0.03 | 0.29 |
| mid | -35% | -0.05% | -0.05 | 0.32 |
| high | 115% | 0.16% | 0.18 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| C@2004-01-02 | C | 0.039% | 27.2% | 2517 |
| NOI@2004-01-02 | NOV | 0.037% | 26.3% | 2517 |
| CLB@2004-01-02 | CLB | 0.037% | 26.2% | 2517 |
| SPN@2004-01-02 | SPN | 0.037% | 26.1% | 1761 |
| TRGP@2010-12-07 | TRGP | 0.035% | 24.9% | 1992 |
| CWEI@2004-01-02 |  | 0.034% | 24.0% | 1340 |
| CNMD@2004-01-02 | CNMD | 0.034% | 23.6% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.032% | -22.6% | 2517 |
| SKYW@2004-01-02 | SKYW | 0.032% | 22.4% | 2517 |
| MOS@2004-10-25 | MOS | 0.030% | 21.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1551% | -10.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00148 | 84.2% | -0.1243% | -8.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 130.4% | -0.1085% | -7.6% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | -0.00232 | -43.3% | 0.1006% | 7.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00199 | 47.9% | 0.0954% | 6.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00109 | 87.7% | -0.0954% | -6.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00101 | 92.6% | -0.0938% | -6.6% |  |
| 2020-03-24 | RGLD@2004-01-02 | RGLD | 0.00389 | 23.9% | 0.0929% | 6.5% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.00169 | 52.6% | -0.0889% | -6.3% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.00182 | -48.5% | 0.0880% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 253%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.17% against 0.11%).
- Against the market: long side 0.41% a year (Sharpe 0.30), short side -0.30% (Sharpe -0.22; positive = its names lagged the market); long share 388%. Raw: long 8.28%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.04% | 0.04 | 0.29 |
| mid | -75% | -0.08% | -0.09 | 0.32 |
| high | 141% | 0.15% | 0.17 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLB@2004-01-02 | CLB | 0.039% | 35.7% | 2517 |
| NOI@2004-01-02 | NOV | 0.038% | 34.4% | 2517 |
| SPN@2004-01-02 | SPN | 0.037% | 34.1% | 1761 |
| TRGP@2010-12-07 | TRGP | 0.036% | 32.5% | 1992 |
| C@2004-01-02 | C | 0.035% | 31.9% | 2517 |
| CNMD@2004-01-02 | CNMD | 0.033% | 29.8% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.032% | -29.1% | 2517 |
| SKYW@2004-01-02 | SKYW | 0.031% | 28.5% | 2517 |
| BYD@2004-01-02 | BYD | 0.030% | 27.8% | 2517 |
| MOS@2004-10-25 | MOS | 0.030% | 27.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00087 | 170.8% | -0.1491% | -13.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00143 | 84.2% | -0.1204% | -11.0% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | 0.00192 | 51.8% | 0.0997% | 9.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00207 | 47.9% | 0.0994% | 9.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00104 | 92.6% | -0.0961% | -8.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 130.4% | -0.0959% | -8.8% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.00178 | 52.6% | -0.0938% | -8.6% |  |
| 2020-03-24 | RGLD@2004-01-02 | RGLD | 0.00382 | 23.9% | 0.0912% | 8.3% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00111 | 78.7% | -0.0873% | -8.0% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | -0.00196 | -43.3% | 0.0849% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.08 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **86,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
