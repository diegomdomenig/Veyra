# r2_ma63_subindustry_etf_momentum__oos_w252s21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over rows t-252 .. t-22; the fit window is 470 sessions so the look-back stays inside the cap.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 12% / -13% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.09 |
| residual Sharpe after momentum and reversal | 0.38 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.26 |
| rank IC x 100 | 0.02 | 0.08 |
| IC t-stat | 0.21 | 0.73 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.28 |
| Sharpe, gross, best-net half-life | 0.49 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.38** | 0.14 | -0.01 | 0.22 |
| unsmoothed (h0) | 0.32 | 0.18 | 0.13 | -0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.03 | -0.02 | 0.06 | -0.06 | 0.42 | 0.03 | 0.18 | 0.08 | -0.21 | -0.23 | -0.11 | -0.16 | 0.17 | 0.22 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.32 | -1.30% | 1.50% | 11.9% |
| 2 | -0.34 | 0.36 | -0.47% | 0.72% | 5.7% |
| 5 | -0.19 | 0.38 | -0.26% | 0.52% | 4.2% |
| 10 | -0.11 | 0.38 | -0.15% | 0.42% | 3.3% |
| 20 | -0.05 | 0.39 | -0.06% | 0.34% | 2.7% |
| 40 | 0.03 | 0.44 | 0.04% | 0.29% | 2.3% |
| 60 | 0.10 | 0.49 | 0.13% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.03 | 0.02 | 0.04 | 0.04 | 0.05 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.12 | -0.55 | -0.82 | -2.20 | -0.12 | -0.55 |
| 2013 | -0.17 | 0.89 | 0.37 | -0.52 | -2.28 | 0.89 | 0.37 |
| 2014 | -0.03 | 0.53 | 0.08 | 0.26 | -1.49 | 0.53 | 0.08 |
| 2015 | 0.48 | 1.29 | 0.95 | 1.65 | 0.57 | 1.29 | 0.95 |
| 2016 | -0.11 | -0.28 | -0.65 | -0.75 | -1.97 | -0.28 | -0.65 |
| 2017 | 0.36 | 1.25 | 0.79 | 2.40 | 0.40 | 1.25 | 0.79 |
| 2018 | -0.10 | 0.28 | -0.15 | -0.23 | -1.46 | 0.28 | -0.15 |
| 2019 | -0.10 | 0.31 | -0.13 | -0.46 | -2.08 | 0.31 | -0.13 |
| 2020 | 0.14 | 0.59 | 0.24 | 0.83 | 0.04 | 0.59 | 0.24 |
| 2021 | -0.05 | 0.37 | 0.02 | 0.37 | -0.69 | 0.37 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.70% against 0.65%).
- Against the market: long side 0.68% a year (Sharpe 0.52), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.55%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.48% | 0.50 | 0.28 |
| mid | 9% | 0.06% | 0.06 | 0.32 |
| high | 17% | 0.11% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.042% | -6.5% | 1044 |
| MANH@2004-01-02 | MANH | -0.040% | -6.2% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.038% | 5.9% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.036% | -5.5% | 2517 |
| PKw@2016-12-13 | PK | -0.035% | -5.3% | 480 |
| BYD@2004-01-02 | BYD | 0.031% | 4.8% | 2517 |
| LULU@2007-07-30 | LULU | -0.029% | -4.4% | 2517 |
| HBAN@2004-01-02 | HBAN | 0.028% | 4.3% | 2517 |
| OXY@2004-01-02 | OXY | -0.027% | -4.2% | 2517 |
| WLP@2004-01-02 | ANTM | 0.027% | 4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00154 | 92.6% | -0.1423% | -2.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00158 | 87.7% | -0.1389% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00044 | 230.9% | -0.1026% | -1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00120 | -84.5% | -0.1017% | -1.6% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00060 | 170.8% | -0.1016% | -1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00078 | 124.5% | 0.0966% | 1.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00100 | 92.8% | -0.0932% | -1.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00113 | 78.7% | -0.0892% | -1.4% |  |
| 2020-11-09 | VVI@2004-01-02 | VVI | -0.00229 | 37.4% | -0.0859% | -1.3% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.00176 | -48.5% | 0.0851% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.46% against 0.44%).
- Against the market: long side 0.81% a year (Sharpe 0.59), short side -0.37% (Sharpe -0.25; positive = its names lagged the market); long share 186%. Raw: long 8.67%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.11% | 0.13 | 0.28 |
| mid | 26% | 0.11% | 0.14 | 0.32 |
| high | 50% | 0.22% | 0.27 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYD@2004-01-02 | BYD | 0.037% | 8.3% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.033% | -7.5% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.033% | 7.5% | 2517 |
| AIR@2004-01-02 | AIR | -0.032% | -7.3% | 2517 |
| SPN@2004-01-02 | SPN | 0.031% | 7.0% | 1761 |
| WXS@2005-02-16 | WEX | 0.030% | 6.8% | 2517 |
| PKw@2016-12-13 | PK | -0.030% | -6.8% | 480 |
| XHR@2015-02-04 | XHR | -0.029% | -6.6% | 942 |
| BCEI@2011-12-15 |  | -0.029% | -6.6% | 1044 |
| RUBI@2014-04-02 | MGNI | 0.029% | 6.5% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00160 | -84.5% | -0.1351% | -3.1% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00076 | 170.8% | -0.1306% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1187% | 2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 130.4% | -0.1165% | -2.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00118 | 92.8% | -0.1093% | -2.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00108 | 92.6% | -0.1002% | -2.3% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00244 | 37.9% | -0.0927% | -2.1% |  |
| 2021-04-19 | HAE@2004-01-02 | HAE | -0.00240 | -36.2% | 0.0866% | 2.0% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00126 | -66.0% | -0.0834% | -1.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00120 | -69.2% | -0.0832% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.02 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **85,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
