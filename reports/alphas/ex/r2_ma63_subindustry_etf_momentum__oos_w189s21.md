# r2_ma63_subindustry_etf_momentum__oos_w189s21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over rows t-189 .. t-22 (9-1).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / -3% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.06 |
| residual Sharpe after momentum and reversal | 0.35 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.26 |
| rank IC x 100 | -0.01 | 0.07 |
| IC t-stat | -0.18 | 0.57 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.21 |
| Sharpe, gross, best-net half-life | 0.44 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.35** | 0.15 | -0.02 | 0.23 |
| unsmoothed (h0) | -0.11 | -0.31 | 0.13 | 0.01 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.01 | 0.01 | 0.02 | -0.07 | 0.42 | 0.07 | 0.13 | 0.08 | -0.21 | -0.22 | -0.11 | -0.14 | 0.13 | 0.22 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | -0.11 | -2.10% | 1.70% | 13.5% |
| 2 | -0.74 | -0.00 | -1.05% | 0.80% | 6.3% |
| 5 | -0.53 | 0.05 | -0.74% | 0.57% | 4.5% |
| 10 | -0.40 | 0.09 | -0.56% | 0.45% | 3.5% |
| 20 | -0.24 | 0.19 | -0.34% | 0.36% | 2.9% |
| 40 | -0.05 | 0.35 | -0.07% | 0.31% | 2.4% |
| 60 | 0.06 | 0.44 | 0.08% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.00 | 0.02 | 0.03 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.06 | 0.03 | 0.03 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.45 | -0.88 | -1.02 | -2.63 | -0.45 | -0.88 |
| 2013 | -0.36 | 0.61 | 0.09 | -0.84 | -2.56 | 0.61 | 0.09 |
| 2014 | -0.12 | 0.44 | -0.05 | -1.12 | -3.28 | 0.44 | -0.05 |
| 2015 | 0.56 | 1.48 | 1.19 | 1.38 | 0.30 | 1.48 | 1.19 |
| 2016 | -0.20 | -0.39 | -0.76 | -1.76 | -3.13 | -0.39 | -0.76 |
| 2017 | 0.08 | 1.57 | 1.08 | 0.33 | -1.53 | 1.57 | 1.08 |
| 2018 | 0.05 | 0.10 | -0.30 | 0.06 | -1.30 | 0.10 | -0.30 |
| 2019 | -0.03 | -0.25 | -0.70 | -0.90 | -2.69 | -0.25 | -0.70 |
| 2020 | 0.16 | 1.03 | 0.68 | 0.95 | -0.02 | 1.03 | 0.68 |
| 2021 | -0.11 | 0.08 | -0.23 | 0.25 | -0.88 | 0.08 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.65% against 0.62%).
- Against the market: long side 0.75% a year (Sharpe 0.58), short side -0.14% (Sharpe -0.11; positive = its names lagged the market); long share 124%. Raw: long 8.62%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.34% | 0.36 | 0.28 |
| mid | 22% | 0.14% | 0.14 | 0.32 |
| high | 23% | 0.14% | 0.17 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAPL@2004-01-02 | AAPL | -0.042% | -6.8% | 2517 |
| MANH@2004-01-02 | MANH | -0.038% | -6.2% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.037% | 6.0% | 2517 |
| BCEI@2011-12-15 |  | -0.035% | -5.7% | 1086 |
| HBAN@2004-01-02 | HBAN | 0.031% | 5.1% | 2517 |
| GME@2004-01-02 | GME | -0.030% | -4.9% | 2285 |
| MELI@2007-08-10 | MELI | 0.030% | 4.8% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.029% | 4.6% | 483 |
| XHR@2015-02-04 | XHR | -0.027% | -4.3% | 984 |
| CWEI@2004-01-02 |  | 0.026% | 4.3% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00082 | 170.8% | -0.1401% | -2.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00143 | 92.6% | -0.1327% | -2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00135 | -84.5% | -0.1143% | -1.9% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00130 | 87.7% | -0.1141% | -1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00120 | 92.8% | -0.1110% | -1.8% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00253 | 37.9% | -0.0960% | -1.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00131 | -69.2% | -0.0908% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00072 | 124.5% | 0.0899% | 1.5% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.00183 | -48.5% | 0.0888% | 1.4% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00133 | 62.4% | -0.0827% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.15% against -0.15%).
- Against the market: long side 0.46% a year (Sharpe 0.36), short side -0.63% (Sharpe -0.45; positive = its names lagged the market); long share -261%. Raw: long 8.33%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | -0.19% | -0.22 | 0.29 |
| mid | -3% | 0.00% | 0.01 | 0.32 |
| high | -17% | 0.03% | 0.03 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIR@2004-01-02 | AIR | -0.040% | 26.1% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.032% | -20.6% | 483 |
| AAPL@2004-01-02 | AAPL | -0.030% | 19.2% | 2517 |
| DHC@2004-01-02 |  | -0.029% | 18.8% | 2496 |
| TAL@2005-10-12 |  | 0.028% | -18.3% | 1152 |
| HXL@2004-01-02 | HXL | -0.028% | 18.2% | 2517 |
| LEA@2009-11-20 | LEA | 0.027% | -17.5% | 2286 |
| MELI@2007-08-10 | MELI | 0.027% | -17.4% | 2517 |
| HBAN@2004-01-02 | HBAN | 0.026% | -17.1% | 2517 |
| CDIS@2004-01-02 | HLX | -0.026% | 16.8% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00133 | 114.4% | 0.1524% | -9.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00071 | 170.8% | -0.1218% | 7.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00127 | 92.6% | -0.1173% | 7.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00121 | 92.8% | -0.1127% | 7.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00156 | -69.2% | -0.1082% | 7.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00111 | 84.2% | -0.0937% | 6.1% |  |
| 2016-06-01 | DWRE@2012-03-15 | DWRE | -0.00142 | 55.9% | -0.0796% | 5.2% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00201 | 37.9% | -0.0764% | 5.0% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00129 | 59.0% | -0.0760% | 4.9% |  |
| 2020-03-16 | NCR@2004-01-02 | NCR | -0.00258 | -29.3% | 0.0756% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.03 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **85,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
