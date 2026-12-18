# r2_ps3_rev_open_to_open__v2o_k3

__v2o plus __k3 (both in sigma units): fresh pressure and the 3-day open-to-open move.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.07 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 18.1% |
| cost-model cost a year | 5.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 0.98% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.63 |
| residual Sharpe after momentum and reversal | 1.07 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.87 |
| rank IC x 100 | 0.28 | 0.36 |
| IC t-stat | 1.95 | 2.00 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.02 |
| Sharpe, gross, best-net half-life | 0.61 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **1.07** | -0.05 | 0.94 | 0.91 |
| unsmoothed (h0) | 1.03 | 0.68 | -0.01 | 0.68 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.01 | -0.10 | 0.07 | 0.24 | -0.48 | -0.55 | -0.15 | -0.33 | 0.23 | 0.33 | 0.24 | 0.23 | -0.10 | 0.67 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 1.03 | -8.54% | 11.58% | 91.9% |
| 2 | -0.70 | 1.05 | -2.61% | 6.25% | 49.6% |
| 5 | -0.23 | 0.95 | -0.87% | 4.29% | 34.1% |
| 10 | -0.02 | 0.84 | -0.07% | 3.14% | 25.0% |
| 20 | -0.01 | 0.61 | -0.03% | 2.29% | 18.1% |
| 40 | -0.12 | 0.31 | -0.54% | 1.68% | 13.3% |
| 60 | -0.21 | 0.16 | -0.96% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.14 | 0.05 | -0.05 | -0.10 | 0.04 | -0.21 | -0.13 | -0.11 | 0.04 | 0.12 | 0.09 | -0.01 | -0.04 | -0.14 | -0.01 | -0.05 | 0.06 | -0.12 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 1.84 | -1.81 | 2.34 | -5.09 | 2.08 | 1.13 |
| 2013 | 0.26 | 1.72 | -2.69 | 1.41 | -7.98 | -0.03 | -1.21 |
| 2014 | 0.21 | 0.19 | -2.43 | -0.07 | -5.65 | -0.53 | -1.31 |
| 2015 | 0.66 | 0.65 | -1.72 | 1.32 | -3.96 | -0.99 | -1.60 |
| 2016 | -0.06 | 0.28 | -2.43 | 0.87 | -4.43 | 1.29 | 0.38 |
| 2017 | 0.58 | 1.15 | -1.91 | 1.55 | -4.83 | 0.62 | -0.30 |
| 2018 | 0.39 | 1.60 | -1.41 | 1.80 | -3.95 | 0.22 | -0.66 |
| 2019 | -0.66 | -0.24 | -2.84 | -1.11 | -6.66 | 1.83 | 0.95 |
| 2020 | 1.11 | 2.45 | 1.68 | 2.47 | 0.83 | 1.10 | 0.80 |
| 2021 | -0.26 | 0.77 | -0.67 | 0.08 | -2.91 | 0.88 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.92% against 3.88%).
- Against the market: long side 2.19% a year (Sharpe 1.10), short side 1.69% (Sharpe 0.93; positive = its names lagged the market); long share 57%. Raw: long 10.07%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.90% | 0.66 | 0.34 |
| mid | 44% | 1.71% | 1.14 | 0.34 |
| high | 33% | 1.27% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | -1.0% | 2285 |
| AVII@2004-01-02 | SRPT | -0.032% | -0.8% | 2328 |
| INSM@2004-01-02 | INSM | 0.030% | 0.8% | 2055 |
| CVI@2007-10-23 | CVI | -0.030% | -0.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.8% | 545 |
| SPPI@2004-01-02 | SPPI | 0.028% | 0.7% | 1592 |
| CWEI@2004-01-02 |  | -0.028% | -0.7% | 1340 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.7% | 901 |
| BAS@2005-12-09 | BAS | 0.026% | 0.7% | 1383 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.7% | 1702 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2285% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00107 | 199.7% | -0.2141% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2087% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2053% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00214 | 95.2% | -0.2034% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00111 | 172.2% | 0.1916% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1675% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00119 | 140.1% | 0.1665% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1644% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00206 | 67.9% | -0.1395% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.30% against 3.29%).
- Against the market: long side 1.66% a year (Sharpe 0.97), short side 1.63% (Sharpe 1.03; positive = its names lagged the market); long share 50%. Raw: long 9.54%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.99% | 0.82 | 0.34 |
| mid | 46% | 1.51% | 1.11 | 0.34 |
| high | 24% | 0.79% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -1.6% | 2285 |
| WATT@2014-03-28 | WATT | 0.032% | 1.0% | 669 |
| OMER@2009-10-08 | OMER | -0.030% | -0.9% | 1742 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1337 |
| GIII@2004-01-02 | GIII | 0.029% | 0.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.028% | 0.8% | 1951 |
| BAS@2005-12-09 | BAS | 0.026% | 0.8% | 1383 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 0.8% | 1087 |
| SLCA@2012-02-01 | SLCA | 0.025% | 0.8% | 1740 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2663% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00089 | 295.4% | 0.2627% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00112 | 172.2% | 0.1934% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00196 | 95.2% | -0.1866% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00137 | 134.8% | -0.1847% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1597% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1578% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1566% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1528% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1405% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.32 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **7,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
