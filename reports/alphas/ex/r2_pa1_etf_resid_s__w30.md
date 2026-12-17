# r2_pa1_etf_resid_s__w30

PA1 with a 30-session fit and OU window (plateau check).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.38 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.81 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 12.3% |
| cost-model cost a year | 3.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.56% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.59 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.60 | 0.51 |
| residual Sharpe after momentum and reversal | 0.38 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.66 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.15 | 1.13 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.29 |
| Sharpe, gross, best-net half-life | 0.74 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.74 | **0.38** | 0.01 | 0.32 | 0.32 |
| unsmoothed (h0) | 0.60 | -0.11 | 0.08 | 0.52 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.29 | 0.05 | -0.08 | 0.04 | 0.20 | 0.03 | -0.52 | 0.09 | -0.16 | 0.02 | 0.15 | 0.07 | 0.02 | 0.05 | 0.35 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 0.60 | -4.25% | 5.46% | 43.4% |
| 2 | -0.72 | 0.62 | -1.61% | 2.73% | 21.7% |
| 5 | -0.46 | 0.65 | -0.97% | 2.10% | 16.7% |
| 10 | -0.25 | 0.73 | -0.52% | 1.80% | 14.3% |
| 20 | -0.12 | 0.74 | -0.24% | 1.55% | 12.3% |
| 40 | -0.14 | 0.59 | -0.30% | 1.34% | 10.6% |
| 60 | -0.19 | 0.46 | -0.43% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.11 | 0.06 | 0.11 | 0.14 | 0.10 | 0.09 | 0.09 | 0.11 | 0.09 | 0.06 | 0.06 | 0.04 | 0.08 | 0.07 | 0.02 | -0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.21 | -0.04 | 0.56 | -4.32 | 1.21 | -0.04 |
| 2013 | 0.17 | -1.54 | -3.09 | 0.56 | -4.87 | -1.54 | -3.09 |
| 2014 | 0.10 | -0.13 | -1.16 | 0.63 | -3.26 | -0.13 | -1.16 |
| 2015 | 0.04 | 1.28 | 0.09 | 0.94 | -3.16 | 1.28 | 0.09 |
| 2016 | 0.15 | 1.87 | 0.72 | 0.78 | -3.26 | 1.87 | 0.72 |
| 2017 | 0.22 | 0.79 | -0.72 | -0.06 | -5.17 | 0.79 | -0.72 |
| 2018 | 0.09 | -0.23 | -1.50 | 1.01 | -3.21 | -0.23 | -1.50 |
| 2019 | -0.12 | 2.29 | 1.19 | -0.30 | -3.73 | 2.29 | 1.19 |
| 2020 | 0.29 | 1.10 | 0.67 | 1.31 | 0.34 | 1.10 | 0.67 |
| 2021 | 0.25 | 0.64 | -0.03 | 0.42 | -1.61 | 0.64 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.74

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.66% against 1.56%).
- Against the market: long side 1.01% a year (Sharpe 0.85), short side 0.56% (Sharpe 0.48; positive = its names lagged the market); long share 64%. Raw: long 8.85%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.26% | 0.26 | 0.34 |
| mid | 44% | 0.68% | 0.72 | 0.34 |
| high | 40% | 0.62% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.052% | -3.3% | 2014 |
| INHX@2004-06-04 |  | 0.044% | 2.8% | 40 |
| STRP@2013-08-01 |  | -0.036% | -2.3% | 565 |
| SM@2004-01-02 | SM | -0.035% | -2.3% | 2307 |
| OPK@2007-06-13 | OPK | -0.030% | -1.9% | 1321 |
| SGMS@2004-01-02 | SGMS | 0.030% | 1.9% | 2517 |
| SDRL@2010-04-15 | SDRL | -0.029% | -1.8% | 1151 |
| NVAX@2004-01-02 | NVAX | 0.028% | 1.8% | 985 |
| BTE@2006-03-27 | BTE | -0.027% | -1.7% | 984 |
| MARA@2014-07-28 | MARA | -0.026% | -1.7% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00163 | 281.1% | -0.4585% | -2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00313 | 140.1% | 0.4392% | 2.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00134 | 229.0% | -0.3075% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1801% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1798% | -1.2% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00418 | 41.2% | -0.1722% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00150 | 109.7% | 0.1649% | 1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00188 | 86.9% | 0.1635% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00144 | 110.5% | -0.1589% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1473% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.56% against 1.47%).
- Against the market: long side 0.63% a year (Sharpe 0.52), short side 0.83% (Sharpe 0.63; positive = its names lagged the market); long share 43%. Raw: long 8.49%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.25% | 0.24 | 0.33 |
| mid | 51% | 0.75% | 0.74 | 0.33 |
| high | 32% | 0.47% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | 0.028% | 1.9% | 2067 |
| Z@2011-07-20 | Z | 0.026% | 1.8% | 2339 |
| VECO@2004-01-02 | VECO | 0.025% | 1.7% | 2502 |
| MAXR@2017-10-10 | MAXR | 0.023% | 1.6% | 751 |
| NKTR@2004-01-02 | NKTR | -0.023% | -1.6% | 2485 |
| ATRA@2014-10-16 | ATRA | -0.023% | -1.6% | 1559 |
| PBYI@2012-10-19 | PBYI | 0.023% | 1.6% | 1936 |
| BZH@2004-01-02 | BZH | 0.023% | 1.6% | 2303 |
| ITG@2004-01-02 |  | -0.022% | -1.5% | 1798 |
| LSCC@2004-01-02 | LSCC | 0.022% | 1.5% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1521% | 1.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00079 | 188.8% | -0.1490% | -1.0% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00045 | 281.1% | -0.1263% | -0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1198% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1181% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00084 | 130.0% | -0.1097% | -0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00121 | 85.3% | -0.1030% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00073 | 140.1% | 0.1025% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00084 | 120.1% | -0.1013% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00087 | 112.2% | -0.0977% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.11 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **1,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
