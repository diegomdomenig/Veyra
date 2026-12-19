# r2_ma63_subindustry_etf_momentum__oos_w252

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over rows t-252 .. t-1 (no skip), fit over 470 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / -13% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.17 |
| residual Sharpe after momentum and reversal | 0.39 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.25 |
| rank IC x 100 | 0.02 | 0.08 |
| IC t-stat | 0.24 | 0.69 |
| P&L t-stat, gross, unsmoothed | 1.38 | 0.55 |
| Sharpe, gross, best-net half-life | 0.49 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.39** | 0.14 | -0.02 | 0.24 |
| unsmoothed (h0) | 0.44 | 0.41 | 0.13 | -0.04 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.03 | -0.02 | 0.06 | -0.06 | 0.44 | 0.06 | 0.18 | 0.10 | -0.23 | -0.24 | -0.13 | -0.18 | 0.18 | 0.25 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.44 | -1.07% | 1.44% | 11.4% |
| 2 | -0.29 | 0.39 | -0.40% | 0.71% | 5.6% |
| 5 | -0.22 | 0.33 | -0.31% | 0.51% | 4.1% |
| 10 | -0.17 | 0.31 | -0.24% | 0.41% | 3.2% |
| 20 | -0.08 | 0.35 | -0.11% | 0.33% | 2.7% |
| 40 | 0.03 | 0.43 | 0.04% | 0.29% | 2.3% |
| 60 | 0.10 | 0.49 | 0.13% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | -0.01 | -0.00 | -0.00 | -0.01 | -0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.23 | -0.66 | -0.67 | -1.99 | -0.23 | -0.66 |
| 2013 | -0.19 | 0.78 | 0.26 | -0.84 | -2.55 | 0.78 | 0.26 |
| 2014 | 0.10 | 0.64 | 0.21 | 0.75 | -0.87 | 0.64 | 0.21 |
| 2015 | 0.47 | 1.37 | 1.05 | 1.65 | 0.64 | 1.37 | 1.05 |
| 2016 | -0.15 | -0.42 | -0.80 | -0.63 | -1.92 | -0.42 | -0.80 |
| 2017 | 0.28 | 1.24 | 0.79 | 1.99 | 0.14 | 1.24 | 0.79 |
| 2018 | -0.14 | 0.29 | -0.13 | -0.43 | -1.62 | 0.29 | -0.13 |
| 2019 | -0.09 | 0.24 | -0.20 | -0.23 | -1.80 | 0.24 | -0.20 |
| 2020 | 0.26 | 0.66 | 0.32 | 1.46 | 0.73 | 0.66 | 0.32 |
| 2021 | -0.11 | 0.38 | 0.03 | 0.28 | -0.74 | 0.38 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.69% against 0.65%).
- Against the market: long side 0.69% a year (Sharpe 0.53), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 106%. Raw: long 8.56%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.44% | 0.47 | 0.28 |
| mid | 16% | 0.11% | 0.11 | 0.32 |
| high | 16% | 0.10% | 0.13 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.044% | -6.7% | 1044 |
| MANH@2004-01-02 | MANH | -0.040% | -6.2% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.039% | 6.0% | 2517 |
| PKw@2016-12-13 | PK | -0.038% | -5.7% | 480 |
| AAPL@2004-01-02 | AAPL | -0.036% | -5.4% | 2517 |
| BYD@2004-01-02 | BYD | 0.034% | 5.2% | 2517 |
| LULU@2007-07-30 | LULU | -0.030% | -4.5% | 2517 |
| HBAN@2004-01-02 | HBAN | 0.029% | 4.4% | 2517 |
| OXY@2004-01-02 | OXY | -0.028% | -4.3% | 2517 |
| WLP@2004-01-02 | ANTM | 0.027% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00161 | 92.6% | -0.1493% | -2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00144 | 87.7% | -0.1263% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1081% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00059 | 170.8% | -0.1011% | -1.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00102 | 92.8% | -0.0947% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00111 | -84.5% | -0.0935% | -1.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00074 | 124.5% | 0.0925% | 1.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00111 | 78.7% | -0.0875% | -1.3% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00224 | 37.9% | -0.0851% | -1.3% |  |
| 2020-11-09 | VVI@2004-01-02 | VVI | -0.00226 | 37.4% | -0.0847% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.63% against 0.62%).
- Against the market: long side 0.92% a year (Sharpe 0.68), short side -0.31% (Sharpe -0.22; positive = its names lagged the market); long share 152%. Raw: long 8.79%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.06% | 0.07 | 0.28 |
| mid | 41% | 0.25% | 0.32 | 0.32 |
| high | 50% | 0.31% | 0.37 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.040% | 6.6% | 2517 |
| AIR@2004-01-02 | AIR | -0.040% | -6.5% | 2517 |
| BYD@2004-01-02 | BYD | 0.038% | 6.2% | 2517 |
| WXS@2005-02-16 | WEX | 0.037% | 5.9% | 2517 |
| XHR@2015-02-04 | XHR | -0.031% | -5.1% | 942 |
| CLR@2007-05-15 | CLR | -0.031% | -5.0% | 2517 |
| BCEI@2011-12-15 |  | -0.030% | -4.9% | 1044 |
| MELI@2007-08-10 | MELI | 0.030% | 4.8% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.030% | -4.8% | 2517 |
| PKw@2016-12-13 | PK | -0.029% | -4.8% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00148 | -84.5% | -0.1250% | -2.0% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00127 | 92.8% | -0.1176% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1171% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 130.4% | -0.1015% | -1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00106 | 92.6% | -0.0982% | -1.6% |  |
| 2021-04-19 | HAE@2004-01-02 | HAE | -0.00271 | -36.2% | 0.0979% | 1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00097 | -92.8% | 0.0897% | 1.5% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00131 | -66.0% | -0.0863% | -1.4% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.00190 | 45.4% | -0.0863% | -1.4% |  |
| 2021-07-16 | FGEN@2014-11-14 | FGEN | -0.00200 | -42.2% | 0.0843% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.01 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **85,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
