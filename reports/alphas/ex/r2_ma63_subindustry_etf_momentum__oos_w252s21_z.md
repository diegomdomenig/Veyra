# r2_ma63_subindustry_etf_momentum__oos_w252s21_z

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_w252s21, each spread's sum over its 252-session sd x sqrt 231.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.02 |
| residual Sharpe after momentum and reversal | 0.38 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.26 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.58 | 0.66 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.07 |
| Sharpe, gross, best-net half-life | 0.48 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.38** | 0.13 | -0.01 | 0.20 |
| unsmoothed (h0) | 0.29 | 0.17 | 0.13 | -0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.05 | 0.03 | 0.00 | 0.02 | -0.07 | 0.41 | 0.05 | 0.16 | 0.07 | -0.19 | -0.21 | -0.09 | -0.14 | 0.15 | 0.20 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.29 | -1.40% | 1.56% | 12.4% |
| 2 | -0.42 | 0.29 | -0.59% | 0.75% | 5.9% |
| 5 | -0.28 | 0.28 | -0.40% | 0.54% | 4.3% |
| 10 | -0.21 | 0.27 | -0.29% | 0.42% | 3.4% |
| 20 | -0.12 | 0.31 | -0.16% | 0.34% | 2.7% |
| 40 | -0.00 | 0.40 | -0.00% | 0.29% | 2.3% |
| 60 | 0.08 | 0.48 | 0.11% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.07 | 0.08 | 0.08 | 0.06 | 0.06 | 0.07 | 0.08 | 0.07 | 0.08 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.03 | -0.46 | -1.03 | -2.50 | -0.03 | -0.46 |
| 2013 | -0.22 | 0.50 | -0.01 | -0.47 | -2.28 | 0.50 | -0.01 |
| 2014 | 0.05 | 0.44 | -0.03 | 0.12 | -1.67 | 0.44 | -0.03 |
| 2015 | 0.36 | 1.01 | 0.70 | 1.03 | -0.11 | 1.01 | 0.70 |
| 2016 | -0.05 | -0.50 | -0.86 | -0.55 | -1.76 | -0.50 | -0.86 |
| 2017 | 0.45 | 1.97 | 1.51 | 2.83 | 0.85 | 1.97 | 1.51 |
| 2018 | -0.20 | 0.08 | -0.33 | -0.86 | -2.07 | 0.08 | -0.33 |
| 2019 | 0.02 | 0.55 | 0.10 | 0.17 | -1.45 | 0.55 | 0.10 |
| 2020 | 0.27 | 0.14 | -0.21 | 1.02 | 0.26 | 0.14 | -0.21 |
| 2021 | 0.06 | 0.98 | 0.62 | 0.42 | -0.78 | 0.98 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.69% against 0.63%).
- Against the market: long side 0.80% a year (Sharpe 0.60), short side -0.16% (Sharpe -0.12; positive = its names lagged the market); long share 126%. Raw: long 8.67%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.48% | 0.53 | 0.28 |
| mid | -5% | -0.03% | -0.03 | 0.32 |
| high | 29% | 0.18% | 0.22 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.047% | -7.4% | 1044 |
| MSTR@2004-01-02 | MSTR | 0.039% | 6.2% | 2517 |
| MANH@2004-01-02 | MANH | -0.039% | -6.1% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.031% | -4.9% | 2517 |
| CWEI@2004-01-02 |  | 0.029% | 4.5% | 1340 |
| MED@2004-01-02 | MED | 0.029% | 4.5% | 2517 |
| MU@2004-01-02 | MU | -0.028% | -4.4% | 2517 |
| DHC@2004-01-02 |  | -0.028% | -4.4% | 2496 |
| HBAN@2004-01-02 | HBAN | 0.027% | 4.2% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.026% | 4.2% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00199 | 92.6% | -0.1840% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00145 | 87.7% | -0.1272% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1238% | -2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1142% | 1.8% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00165 | 65.8% | -0.1083% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00063 | 170.8% | -0.1082% | -1.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00183 | -51.5% | -0.0940% | -1.5% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00235 | 37.9% | -0.0892% | -1.4% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00133 | 62.4% | -0.0832% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00086 | 91.1% | -0.0783% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 15% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.45% against 0.41%).
- Against the market: long side 0.80% a year (Sharpe 0.58), short side -0.39% (Sharpe -0.27; positive = its names lagged the market); long share 195%. Raw: long 8.66%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.10% | 0.11 | 0.28 |
| mid | 14% | 0.06% | 0.07 | 0.32 |
| high | 62% | 0.26% | 0.31 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAPL@2004-01-02 | AAPL | -0.035% | -8.6% | 2517 |
| AIR@2004-01-02 | AIR | -0.031% | -7.5% | 2517 |
| WAL@2005-06-30 | WAL | -0.030% | -7.3% | 2517 |
| SPN@2004-01-02 | SPN | 0.030% | 7.2% | 1761 |
| MED@2004-01-02 | MED | 0.030% | 7.2% | 2517 |
| DBD@2004-01-02 | DBD | 0.030% | 7.2% | 1932 |
| SIVB@2004-01-02 | SIVB | -0.029% | -7.1% | 2517 |
| NUE@2004-01-02 | NUE | 0.028% | 6.9% | 2517 |
| CLR@2007-05-15 | CLR | -0.028% | -6.7% | 2517 |
| CLB@2004-01-02 | CLB | 0.028% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00158 | 92.6% | -0.1466% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1295% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00075 | 170.8% | -0.1274% | -3.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00132 | 84.2% | -0.1110% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 130.4% | -0.1037% | -2.5% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00231 | 37.9% | -0.0876% | -2.1% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00169 | 50.4% | -0.0855% | -2.1% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00121 | -69.2% | -0.0835% | -2.0% |  |
| 2021-02-05 | TDCw@2007-09-12 | TDC | 0.00213 | 37.1% | 0.0790% | 1.9% |  |
| 2015-10-26 | PNY@2004-01-02 | PNY | -0.00206 | 36.9% | -0.0762% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.04 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **85,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
